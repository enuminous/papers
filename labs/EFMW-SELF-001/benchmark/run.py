#!/usr/bin/env python3
"""Dependency-free reference evaluator for EFMW-SELF-001."""
from __future__ import annotations
import argparse, json
from pathlib import Path


def ancestors(evidence_id, evidence, trail=None):
    trail = set() if trail is None else trail
    if evidence_id in trail:
        return {evidence_id}
    trail = trail | {evidence_id}
    item = evidence.get(evidence_id, {})
    result = {evidence_id}
    for parent in item.get("parent_evidence", []):
        result |= ancestors(parent, evidence, trail)
    return result


def find_cycles(graph):
    cycles, visiting, visited = [], [], set()
    def visit(node):
        if node in visiting:
            i = visiting.index(node)
            cycle = visiting[i:] + [node]
            if cycle not in cycles:
                cycles.append(cycle)
            return
        if node in visited:
            return
        visiting.append(node)
        for nxt in graph.get(node, []):
            if nxt in graph:
                visit(nxt)
        visiting.pop()
        visited.add(node)
    for node in graph:
        visit(node)
    return cycles


def evaluate(data):
    claims = {c["id"]: c for c in data.get("claims", [])}
    evidence = {e["id"]: e for e in data.get("evidence", [])}
    graph = {cid: list(c.get("depends_on", [])) for cid, c in claims.items()}
    missing = sorted({dep for deps in graph.values() for dep in deps if dep not in claims})
    cycles = find_cycles(graph)
    cycle_nodes = {n for cycle in cycles for n in cycle}
    contested = sorted(
        c["id"] for c in claims.values()
        if any(x.get("claim_id") == c["id"] and x.get("disposition", "unresolved") == "unresolved"
               for x in data.get("counterexamples", []))
    )
    shared = []
    for pair in data.get("independence_pairs", []):
        if len(pair) != 2 or any(x not in evidence for x in pair):
            shared.append({"pair": pair, "error": "unknown evidence id"})
            continue
        a, b = pair
        common = (ancestors(a, evidence) - {a}) & (ancestors(b, evidence) - {b})
        if a in ancestors(b, evidence) or b in ancestors(a, evidence) or common:
            shared.append({"pair": pair, "shared_ancestors": sorted(common | ({a} if a in ancestors(b, evidence) else set()) | ({b} if b in ancestors(a, evidence) else set()))})
    statuses = {}
    for cid in claims:
        if cid in cycle_nodes:
            statuses[cid] = "BLOCKED_CIRCULAR"
        elif cid in missing:
            statuses[cid] = "UNVERIFIED"
        elif cid in contested:
            statuses[cid] = "CONTESTED"
        else:
            statuses[cid] = "UNVERIFIED"
    return {
        "protocol": "EFMW-SELF-001",
        "version": "0.1.0",
        "summary": {"claims": len(claims), "cycles": len(cycles), "missing_dependencies": len(missing),
                    "contested_claims": len(contested), "non_independent_pairs": len(shared)},
        "cycles": cycles,
        "missing_dependencies": missing,
        "contested_claims": contested,
        "non_independent_pairs": shared,
        "claim_status": statuses,
        "limitations": ["Declared lineage only; omitted ancestry cannot be detected.",
                        "No claim is marked SUPPORTED or FORMALLY_VERIFIED by this evaluator.",
                        "Cycle detection is not a proof that cycle members are false."]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(Path(__file__).with_name("cases.json")))
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(evaluate(data), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
