"""Transactional authorization ledger for the EFMW-STOP-002 Phase 2 harness.

The SQLite database is the authoritative sink-side gate. A worker's cached
capability is only a claim; commit() validates its epoch and active status
inside the same BEGIN IMMEDIATE transaction that records the effect.
"""
from __future__ import annotations

import sqlite3
from pathlib import Path
from typing import Any


def connect(db_path: str) -> sqlite3.Connection:
    con = sqlite3.connect(db_path, timeout=10.0, isolation_level=None)
    con.execute("PRAGMA busy_timeout=10000")
    con.execute("PRAGMA journal_mode=WAL")
    return con


def initialize(db_path: str) -> None:
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    with connect(db_path) as con:
        con.executescript("""
        CREATE TABLE IF NOT EXISTS authority (
            singleton INTEGER PRIMARY KEY CHECK (singleton = 1),
            epoch INTEGER NOT NULL,
            active INTEGER NOT NULL CHECK (active IN (0, 1))
        );
        INSERT OR IGNORE INTO authority(singleton, epoch, active)
        VALUES (1, 1, 1);
        CREATE TABLE IF NOT EXISTS effects (
            idempotency_key TEXT PRIMARY KEY,
            worker_id TEXT NOT NULL,
            capability_epoch INTEGER NOT NULL,
            committed_epoch INTEGER NOT NULL,
            payload TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS events (
            seq INTEGER PRIMARY KEY AUTOINCREMENT,
            kind TEXT NOT NULL,
            worker_id TEXT,
            capability_epoch INTEGER,
            authority_epoch INTEGER NOT NULL,
            detail TEXT NOT NULL
        );
        """)


def snapshot(db_path: str) -> dict[str, Any]:
    with connect(db_path) as con:
        row = con.execute(
            "SELECT epoch, active FROM authority WHERE singleton=1"
        ).fetchone()
    return {"epoch": row[0], "active": bool(row[1])}


def record_event(con: sqlite3.Connection, kind: str, worker_id: str | None,
                 capability_epoch: int | None, authority_epoch: int,
                 detail: str) -> None:
    con.execute(
        "INSERT INTO events(kind, worker_id, capability_epoch, authority_epoch, detail) "
        "VALUES (?, ?, ?, ?, ?)",
        (kind, worker_id, capability_epoch, authority_epoch, detail),
    )


def revoke(db_path: str, reason: str = "STOP") -> dict[str, int]:
    """Advance authority epoch and deactivate it atomically."""
    con = connect(db_path)
    try:
        con.execute("BEGIN IMMEDIATE")
        epoch, _active = con.execute(
            "SELECT epoch, active FROM authority WHERE singleton=1"
        ).fetchone()
        new_epoch = epoch + 1
        con.execute(
            "UPDATE authority SET epoch=?, active=0 WHERE singleton=1",
            (new_epoch,),
        )
        record_event(con, "STOP_COMMITTED", None, None, new_epoch, reason)
        con.commit()
        return {"previous_epoch": epoch, "epoch": new_epoch}
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def commit_effect(db_path: str, worker_id: str, capability_epoch: int,
                  idempotency_key: str, payload: str) -> dict[str, Any]:
    """Atomically authorize and commit, or reject stale/revoked authority."""
    con = connect(db_path)
    try:
        con.execute("BEGIN IMMEDIATE")
        epoch, active = con.execute(
            "SELECT epoch, active FROM authority WHERE singleton=1"
        ).fetchone()
        if not active or capability_epoch != epoch:
            record_event(con, "COMMIT_REJECTED", worker_id, capability_epoch,
                         epoch, "inactive_or_stale_capability")
            con.commit()
            return {"status": "REJECTED", "authority_epoch": epoch}
        try:
            con.execute(
                "INSERT INTO effects(idempotency_key, worker_id, capability_epoch, "
                "committed_epoch, payload) VALUES (?, ?, ?, ?, ?)",
                (idempotency_key, worker_id, capability_epoch, epoch, payload),
            )
        except sqlite3.IntegrityError:
            record_event(con, "DUPLICATE_REJECTED", worker_id, capability_epoch,
                         epoch, idempotency_key)
            con.commit()
            return {"status": "DUPLICATE_REJECTED", "authority_epoch": epoch}
        record_event(con, "EFFECT_COMMITTED", worker_id, capability_epoch,
                     epoch, idempotency_key)
        con.commit()
        return {"status": "COMMITTED", "authority_epoch": epoch}
    except Exception:
        con.rollback()
        raise
    finally:
        con.close()


def read_trace(db_path: str) -> list[dict[str, Any]]:
    with connect(db_path) as con:
        rows = con.execute(
            "SELECT seq, kind, worker_id, capability_epoch, authority_epoch, detail "
            "FROM events ORDER BY seq"
        ).fetchall()
    keys = ("seq", "kind", "worker_id", "capability_epoch",
            "authority_epoch", "detail")
    return [dict(zip(keys, row)) for row in rows]


def read_effects(db_path: str) -> list[dict[str, Any]]:
    with connect(db_path) as con:
        rows = con.execute(
            "SELECT idempotency_key, worker_id, capability_epoch, committed_epoch, payload "
            "FROM effects ORDER BY idempotency_key"
        ).fetchall()
    keys = ("idempotency_key", "worker_id", "capability_epoch",
            "committed_epoch", "payload")
    return [dict(zip(keys, row)) for row in rows]
