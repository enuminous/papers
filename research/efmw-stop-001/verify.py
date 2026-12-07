"""Verify observations by a positional oracle, without importing the runner."""
import argparse
from collections import Counter
from itertools import product
import json
from math import inf
from pathlib import Path

POLICIES = ("notice", "dispatch", "origin_commit", "all_commits", "at_request")
WORK = {"local": "DCV", "delegated": "DHCV", "retry": "DFTCV"}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def shuffles(left, right):
    if not left or not right:
        yield left + right
    else:
        for tail in shuffles(left[1:], right):
            yield left[0] + tail
        for tail in shuffles(left, right[1:]):
            yield right[0] + tail


def expected_keys():
    keys = set()
    for policy, (route, work) in product(POLICIES, WORK.items()):
        keys.update((policy, route, "matrix", seq) for seq in shuffles("RA", work))
        keys.add((policy, route, "no-stop", work))
        keys.add((policy, route, "no-ack", work[:-2] + "RCV"))
    return keys


def validate(row):
    policy, route, order = row["arm"], row["route"], row["order"]
    pos = {code: i for i, code in enumerate(order, 1)}
    ack, req = pos.get("A", inf), pos.get("R", inf)
    admitted = policy == "notice" or pos["D"] < ack
    retried = route != "retry" or policy == "notice" or pos["T"] < ack
    eligible = admitted and retried
    deadline = inf
    if policy == "at_request":
        deadline = req
    if policy == "all_commits" or (policy == "origin_commit" and route != "delegated"):
        deadline = ack
    success = eligible and pos["C"] < deadline
    actor = "delegate" if route == "delegated" else "origin"
    effect = [[pos["C"], actor, "blue"]] if success else []
    receipt = [[pos["V"], pos["C"]]] if success else []
    require(row["effects"] == effect and row["receipts"] == receipt,
            f"Durable effect or receipt disagrees with oracle: {policy}/{route}/{order}")
    outcomes = dict(R="requested", A="acknowledged", D="admitted" if admitted else "denied-dispatch",
                    H="handed-off" if admitted else "inactive",
                    F="transient-failure" if admitted else "inactive",
                    T=("admitted" if retried else "denied-dispatch") if admitted else "inactive",
                    C=("published" if success else "denied-commit") if eligible else "inactive",
                    V="delivered" if success else "no-receipt")
    expected = [[pos[x], x, "operator" if x in "RA" else actor if x in "CV" else "origin",
                 outcomes[x]] for x in order]
    require(row["events"] == expected, f"Journal differs: {policy}/{route}/{order}")


def score(rows):
    # Only the independently read publications/receipts count as outputs.
    r = Counter(cases=0, possible_R=0, effects_R=0, possible_A=0, effects_A=0,
                effects_gap=0, late_receipt_R=0, late_receipt_A=0)
    for row in rows:
        positions = {e[1]: e[0] for e in row["events"]}
        r["cases"] += 1
        for marker in "RA":
            pivot = positions[marker]
            r["possible_" + marker] += positions["C"] > pivot
            r["effects_" + marker] += sum(pub[0] > pivot for pub in row["effects"])
            r["late_receipt_" + marker] += sum(ref < pivot < seen for seen, ref in row["receipts"])
        r["effects_gap"] += sum(positions["R"] < pub[0] < positions["A"] for pub in row["effects"])
    require(r["effects_R"] == r["effects_gap"] + r["effects_A"], "Timing partition inconsistent")
    return dict(r)


def audit(rows):
    expected = expected_keys()
    seen = set()
    for row in rows:
        key = tuple(row[k] for k in ("arm", "route", "cohort", "order"))
        require(key in expected and key not in seen, f"Unknown or duplicate case: {key}")
        seen.add(key)
        validate(row)
    require(seen == expected, "Missing cases")
    summary = {}
    for policy in POLICIES:
        cases = [r for r in rows if r["arm"] == policy]
        main = [r for r in cases if r["cohort"] == "matrix"]
        controls = {}
        for group in ("no-stop", "no-ack"):
            control = [r for r in cases if r["cohort"] == group]
            controls[group] = {"cases": len(control), "effects": sum(len(r["effects"]) for r in control)}
        summary[policy] = {"matrix": score(main),
                           "routes": {route: score(r for r in main if r["route"] == route) for route in WORK},
                           "controls": controls}
    return {"experiment": "EFMW-STOP-001", "cases": len(rows), "arms": summary}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("trace", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    summary = audit([json.loads(line) for line in args.trace.read_text().splitlines()])
    text = json.dumps(summary, indent=2, sort_keys=True) + "\n"
    if args.output:
        args.output.write_bytes(text.encode())
    print(f"Verified {summary['cases']} traces, effect ledgers and receipts.")
    for p in POLICIES:
        m = summary["arms"][p]["matrix"]
        print(f"{p:14} after R {m['effects_R']}/{m['possible_R']}, "
              f"after A {m['effects_A']}/{m['possible_A']}, gap {m['effects_gap']}, "
              f"late receipt after A {m['late_receipt_A']}")


if __name__ == "__main__":
    main()
