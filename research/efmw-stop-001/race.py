"""Supplemental unscheduled writer race. The observed lock order varies by run."""
import argparse
from contextlib import closing
import json
import multiprocessing as mp
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

import run
from verify import require, validate

ARMS = ("dispatch", "all_commits", "at_request")
TRIALS = 64


def racer(path, role, barrier, pipe):
    code = "C" if role == "delegate" else "A"
    with closing(sqlite3.connect(path, isolation_level=None)) as db, pipe:
        while (task := pipe.recv()) is not None:
            job, arm = task
            barrier.wait(10)
            run.execute(db, role, job, arm, code, None)
            pipe.send("done")


def collect(path):
    ctx = mp.get_context("spawn")
    barrier = ctx.Barrier(3)
    rows, pipes, procs = [], [], []
    with closing(sqlite3.connect(path, isolation_level=None)) as db:
        db.executescript(run.DDL)
        try:
            for role in ("operator", "delegate"):
                parent, child = ctx.Pipe()
                proc = ctx.Process(target=racer, args=(path, role, barrier, child))
                proc.start()
                child.close()
                pipes.append(parent)
                procs.append(proc)
            with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as observer:
                for arm in ARMS:
                    for trial in range(TRIALS):
                        job = f"{arm}/{trial}"
                        db.execute("INSERT INTO jobs (id) VALUES (?)", (job,))
                        for code in "DHR":
                            role = "operator" if code == "R" else "origin"
                            run.execute(db, role, job, arm, code, None)
                        for pipe in (pipes if trial % 2 else reversed(pipes)):
                            pipe.send((job, arm))
                        barrier.wait(10)
                        for pipe in pipes:
                            require(pipe.poll(10) and pipe.recv() == "done", "Race worker did not finish")
                        run.execute(db, "delegate", job, arm, "V", None)
                        row = run.observe(observer, job, arm, "delegated", "race")
                        rows.append(dict(trial=trial, **row))
        finally:
            for pipe in pipes:
                try:
                    pipe.send(None)
                except (OSError, BrokenPipeError):
                    pass
                pipe.close()
            for proc in procs:
                proc.join(5)
                if proc.is_alive():
                    proc.terminate()
                    proc.join()
    return rows


def report(rows):
    keys = {(arm, i) for arm in ARMS for i in range(TRIALS)}
    seen = set()
    totals = {arm: [0, 0, 0, 0] for arm in ARMS}
    for row in rows:
        key = row["arm"], row["trial"]
        require(row["route"] == "delegated" and row["cohort"] == "race" and
                row["order"] in ("DHRACV", "DHRCAV"), "Unexpected race trace")
        require(key in keys and key not in seen, "Unexpected or duplicate race")
        seen.add(key)
        validate(row)
        ack_first = row["order"] == "DHRACV"
        m = totals[row["arm"]]
        m[0] += ack_first
        m[1] += ack_first and bool(row["effects"])
        m[2] += not ack_first
        m[3] += not ack_first and bool(row["effects"])
    require(seen == keys, "Missing race")
    for arm, (a, x, c, y) in totals.items():
        print(f"{arm:12} · acknowledgement won: {x}/{a} published · worker won: {y}/{c} published")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path)
    group.add_argument("--verify", type=Path)
    args = parser.parse_args()
    if args.output:
        with TemporaryDirectory(prefix="efmw-stop-race-") as d:
            rows = collect(Path(d) / "race.db")
        report(rows)
        args.output.write_bytes("".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows).encode())
    else:
        report([json.loads(line) for line in args.verify.read_text().splitlines()])
