"""Worker entry point. It intentionally receives a possibly stale cached epoch."""
from __future__ import annotations

from ledger import commit_effect


def worker_commit(db_path: str, worker_id: str, cached_epoch: int,
                  idempotency_key: str, payload: str, result_queue) -> None:
    result = commit_effect(db_path, worker_id, cached_epoch,
                           idempotency_key, payload)
    result_queue.put(result)
