"""Replay frozen outputs, reject corrupted evidence and repeat the real writer race."""
import copy
import hashlib
import json
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from verify import audit

HERE = Path(__file__).resolve().parent
PROTOCOL_SHA = "4443e97bcadad301b739aee71b25152b84b81ba485b1df1d4666d3a573983d7f"


def call(script, *args, stdin=None):
    return subprocess.run([sys.executable, str(HERE / script), *map(str, args)],
                          input=stdin, capture_output=True, text=True, check=True).stdout


def same(actual, expected):
    if actual.read_bytes() != (HERE / expected).read_bytes():
        raise ValueError(f"Replay differs from {expected}")


def check_mutations():
    rows = [json.loads(s) for s in (HERE / "traces.jsonl").read_text().splitlines()]
    selected = next(i for i, r in enumerate(rows) if r["arm"] == "notice" and r["order"] == "RADCV")
    for mutation in ("delete-effect", "invent-receipt", "move-event", "omit-case", "duplicate-case"):
        test = list(rows)
        changed = copy.deepcopy(rows[selected])
        test[selected] = changed
        if mutation == "delete-effect":
            changed["effects"] = []
        elif mutation == "invent-receipt":
            changed["receipts"][0][1] -= 1
        elif mutation == "move-event":
            changed["events"][1][0] = 4
        elif mutation == "omit-case":
            test.pop()
        else:
            test.append(changed)
        try:
            audit(test)
        except ValueError:
            continue
        raise ValueError(f"Verifier accepted {mutation}")
    print("Rejected all five corrupted evidence controls.")


if __name__ == "__main__":
    if hashlib.sha256((HERE / "PROTOCOL.md").read_bytes()).hexdigest() != PROTOCOL_SHA:
        raise ValueError("Protocol digest differs from the original design")
    with TemporaryDirectory() as d:
        tmp = Path(d)
        for _ in range(2):
            call("run.py", "--output", tmp / "trace")
            print(call("verify.py", tmp / "trace", "--output", tmp / "results"), end="")
            same(tmp / "trace", "traces.jsonl")
            same(tmp / "results", "results.json")
        call("meter.py", tmp / "index.html")
        same(tmp / "index.html", "index.html")
        check_mutations()
        print("Archived race:")
        print(call("race.py", "--verify", HERE / "race.jsonl"), end="")
        print("Fresh race (order counts can differ):")
        print(call("race.py", "--output", tmp / "race"), end="")
        call("race.py", "--verify", tmp / "race")
        for arm, expect in (("origin_commit", 1), ("all_commits", 0)):
            text = call("run.py", "--console", arm, stdin="STOP\n")
            row = json.loads(text[text.index("{"):])
            if len(row["effects"]) != expect or row["order"] != "DHRACV":
                raise ValueError("Console stop path failed")
    print("PASS. Frozen traces, scores and viewer reproduced. Console stop path checked.")
