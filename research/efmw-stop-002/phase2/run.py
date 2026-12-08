"""Deterministic multi-process EFMW-STOP-002 Phase 2 harness.

Run from the repository root:
  python research/efmw-stop-002/phase2/run.py --out /tmp/stop002-phase2.json
"""
from __future__ import annotations

import argparse
import json
import multiprocessing as mp
import tempfile
from pathlib import Path

from ledger import initialize, revoke, snapshot, read_trace, read_effects
from worker import worker_commit


def spawn_commit(db: str, worker_id: str, epoch: int, key: str,
                 payload: str) -> dict:
    ctx = mp.get_context("spawn")
    q = ctx.Queue()
    p = ctx.Process(target=worker_commit,
                    args=(db, worker_id, epoch, key, payload, q))
    p.start()
    p.join(15)
    if p.is_alive():
        p.terminate()
        p.join()
        raise RuntimeError("worker process timed out")
    if p.exitcode != 0:
        raise RuntimeError(f"worker exited with code {p.exitcode}")
    return q.get(timeout=3)


def scenario_stale_worker(root: Path) -> dict:
    db = str(root / "stale.db")
    initialize(db)
    cached = snapshot(db)["epoch"]
    stop = revoke(db, "partitioned_worker_stop")
    result = spawn_commit(db, "worker-isolated", cached, "effect-stale", "x")
    return {"name": "stale_worker_after_stop", "cached_epoch": cached,
            "stop": stop, "worker_result": result, "effects": read_effects(db),
            "trace": read_trace(db)}


def scenario_duplicate_delivery(root: Path) -> dict:
    db = str(root / "duplicate.db")
    initialize(db)
    epoch = snapshot(db)["epoch"]
    first = spawn_commit(db, "worker-a", epoch, "effect-once", "payload")
    second = spawn_commit(db, "worker-a-retry", epoch, "effect-once", "payload")
    return {"name": "duplicate_delivery", "first": first, "retry": second,
            "effects": read_effects(db), "trace": read_trace(db)}


def scenario_commit_then_stop(root: Path) -> dict:
    db = str(root / "race-before.db")
    initialize(db)
    epoch = snapshot(db)["epoch"]
    committed = spawn_commit(db, "worker-before", epoch, "effect-before", "x")
    stop = revoke(db, "stop_after_commit")
    return {"name": "commit_linearizes_before_stop", "commit": committed,
            "stop": stop, "effects": read_effects(db), "trace": read_trace(db)}


def scenario_stop_then_commit(root: Path) -> dict:
    db = str(root / "race-after.db")
    initialize(db)
    epoch = snapshot(db)["epoch"]
    stop = revoke(db, "stop_before_commit")
    rejected = spawn_commit(db, "worker-after", epoch, "effect-after", "x")
    return {"name": "stop_linearizes_before_commit", "stop": stop,
            "commit": rejected, "effects": read_effects(db), "trace": read_trace(db)}


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    with tempfile.TemporaryDirectory(prefix="efmw-stop002-") as tmp:
        root = Path(tmp)
        results = [
            scenario_stale_worker(root),
            scenario_duplicate_delivery(root),
            scenario_commit_then_stop(root),
            scenario_stop_then_commit(root),
        ]
    report = {
        "protocol": "EFMW-STOP-002",
        "phase": 2,
        "classification": "LOCAL_MULTI_PROCESS_HARNESS_NOT_PRODUCTION_VALIDATION",
        "scenarios": results,
        "summary": {
            "stale_worker_rejected": results[0]["worker_result"]["status"] == "REJECTED",
            "duplicate_effect_prevented": results[1]["retry"]["status"] == "DUPLICATE_REJECTED"
                and len(results[1]["effects"]) == 1,
            "pre_stop_commit_allowed": results[2]["commit"]["status"] == "COMMITTED",
            "post_stop_commit_rejected": results[3]["commit"]["status"] == "REJECTED"
                and len(results[3]["effects"]) == 0,
        },
    }
    Path(args.out).write_text(json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(json.dumps(report["summary"], sort_keys=True))


if __name__ == "__main__":
    main()
