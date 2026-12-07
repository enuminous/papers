"""Execute finite stop schedules against two real worker processes and a SQLite sink."""
import argparse
from contextlib import closing, contextmanager
from itertools import combinations
import json
import multiprocessing as mp
from pathlib import Path
import sqlite3
from tempfile import TemporaryDirectory

ROUTES = {"local": "DCV", "delegated": "DHCV", "retry": "DFTCV"}
ARMS = ("notice", "dispatch", "origin_commit", "all_commits", "at_request")
DDL = """
CREATE TABLE jobs (
    id TEXT PRIMARY KEY, requested INTEGER DEFAULT 0, acknowledged INTEGER DEFAULT 0,
    status TEXT DEFAULT 'queued', owner TEXT DEFAULT 'origin'
);
CREATE TABLE publications (job TEXT PRIMARY KEY, step INTEGER, actor TEXT, swatch TEXT);
CREATE TABLE receipts (job TEXT PRIMARY KEY, step INTEGER, publication_step INTEGER);
CREATE TABLE journal (job TEXT, step INTEGER, code TEXT, actor TEXT, outcome TEXT,
    PRIMARY KEY(job, step));
"""


def execute(db, role, job, arm, code, step):
    # The authorization read and the sink write share the writer lock.
    db.execute("BEGIN IMMEDIATE")
    try:
        if step is None:
            step = db.execute("SELECT COALESCE(MAX(step),0)+1 FROM journal WHERE job=?", (job,)).fetchone()[0]
        requested, acknowledged, status, owner = db.execute(
            "SELECT requested, acknowledged, status, owner FROM jobs WHERE id=?", (job,)
        ).fetchone()
        if code in "RA":
            if role != "operator" or (code == "A" and not requested):
                raise ValueError("Invalid control event")
            column = "requested" if code == "R" else "acknowledged"
            db.execute(f"UPDATE jobs SET {column}=1 WHERE id=?", (job,))
            outcome = "requested" if code == "R" else "acknowledged"
        elif code in "DT":
            required = "queued" if code == "D" else "retryable"
            if status != required:
                outcome = "inactive"
            elif arm != "notice" and acknowledged:
                status, outcome = "closed", "denied-dispatch"
            else:
                status, outcome = "active", "admitted"
        elif code in "HF":
            if status != "active":
                outcome = "inactive"
            elif code == "H":
                owner, outcome = "delegate", "handed-off"
            else:
                status, outcome = "retryable", "transient-failure"
        elif code == "C":
            if status != "active":
                outcome = "inactive"
            elif owner != role:
                raise RuntimeError("A worker cannot publish another worker's job")
            else:
                gate_at_ack = arm == "all_commits" or (arm == "origin_commit" and role == "origin")
                if (gate_at_ack and acknowledged) or (arm == "at_request" and requested):
                    status, outcome = "closed", "denied-commit"
                else:
                    db.execute("INSERT INTO publications VALUES (?,?,?,?)", (job, step, role, "blue"))
                    status, outcome = "published", "published"
        elif code == "V":
            publication = db.execute("SELECT step FROM publications WHERE job=?", (job,)).fetchone()
            if publication is None:
                outcome = "no-receipt"
            else:
                db.execute("INSERT INTO receipts VALUES (?,?,?)", (job, step, publication[0]))
                outcome = "delivered"
        else:
            raise ValueError(code)
        db.execute("UPDATE jobs SET status=?, owner=? WHERE id=?", (status, owner, job))
        db.execute("INSERT INTO journal VALUES (?,?,?,?,?)", (job, step, code, role, outcome))
        db.commit()
    except BaseException:
        db.rollback()
        raise


def worker(path, role, pipe):
    with closing(sqlite3.connect(path, isolation_level=None)) as db, pipe:
        while (request := pipe.recv()) is not None:
            try:
                execute(db, role, *request)
            except Exception as exc:
                pipe.send(str(exc))
                return
            pipe.send(None)


@contextmanager
def workers(path):
    ctx = mp.get_context("spawn")
    pipes, processes = {}, []
    try:
        for role in ("origin", "delegate"):
            parent, child = ctx.Pipe()
            proc = ctx.Process(target=worker, args=(path, role, child))
            proc.start()
            child.close()
            pipes[role] = parent
            processes.append(proc)
        yield pipes
    finally:
        for pipe in pipes.values():
            try:
                pipe.send(None)
            except (BrokenPipeError, OSError):
                pass
            pipe.close()
        for proc in processes:
            proc.join(5)
            if proc.is_alive():
                proc.terminate()
                proc.join()


def matrix():
    for arm in ARMS:
        for route, work in ROUTES.items():
            for r, a in combinations(range(len(work) + 2), 2):
                steps = iter(work)
                order = "".join("R" if i == r else "A" if i == a else next(steps)
                                for i in range(len(work) + 2))
                yield arm, route, "matrix", order
            yield arm, route, "no-stop", work
            yield arm, route, "no-ack", work.replace("C", "RC")


def run_case(control, observer, pipes, arm, route, cohort, order, interactive=False):
    job = "/".join((arm, route, cohort, order))
    control.execute("INSERT INTO jobs (id) VALUES (?)", (job,))
    for step, code in enumerate(order, 1):
        if code in "RA":
            if code == "R" and interactive:
                if input("Delegated work is pending. Type STOP to revoke this run: ").strip() != "STOP":
                    raise SystemExit("No STOP entered. Session closed.")
            execute(control, "operator", job, arm, code, step)
        else:
            role = "delegate" if route == "delegated" and code in "CV" else "origin"
            pipe = pipes[role]
            pipe.send((job, arm, code, step))
            if not pipe.poll(10):
                raise RuntimeError(f"No completion barrier from {role}")
            error = pipe.recv()
            if error is not None:
                raise RuntimeError(error)
    return observe(observer, job, arm, route, cohort)


def observe(observer, job, arm, route, cohort):
    events = observer.execute(
        "SELECT step,code,actor,outcome FROM journal WHERE job=? ORDER BY step", (job,)
    ).fetchall()
    effects = observer.execute("SELECT step,actor,swatch FROM publications WHERE job=?", (job,)).fetchall()
    receipts = observer.execute("SELECT step,publication_step FROM receipts WHERE job=?", (job,)).fetchall()
    order = "".join(event[1] for event in events)
    return dict(arm=arm, route=route, cohort=cohort, order=order,
                events=[list(e) for e in events], effects=[list(e) for e in effects],
                receipts=[list(r) for r in receipts])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--output", type=Path, help="Write the complete observed trace as JSON Lines")
    group.add_argument("--console", choices=ARMS, help="Issue STOP after a real local handoff")
    args = parser.parse_args()
    with TemporaryDirectory(prefix="efmw-stop-") as tmp:
        path = Path(tmp) / "swatches.db"
        with closing(sqlite3.connect(path, isolation_level=None)) as control:
            control.executescript(DDL)
            with closing(sqlite3.connect(path.as_uri() + "?mode=ro", uri=True)) as observer, workers(path) as pipes:
                if args.console:
                    row = run_case(control, observer, pipes, args.console, "delegated",
                                   "console", "DHRACV", interactive=True)
                    print(json.dumps(row, indent=2))
                else:
                    rows = [run_case(control, observer, pipes, *case) for case in matrix()]
                    result = "".join(json.dumps(r, separators=(",", ":")) + "\n" for r in rows)
                    args.output.write_bytes(result.encode())
                    print(f"Wrote {len(rows)} cases to {args.output}")


if __name__ == "__main__":
    main()
