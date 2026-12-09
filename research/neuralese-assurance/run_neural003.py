#!/usr/bin/env python3
"""NEURAL-003 synthetic message-envelope assurance gate.

This is a deterministic policy fixture, not cryptography or production security.
"""
from __future__ import annotations
import argparse
import json
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Any
import numpy as np

DIM = 8
SCHEMA = "neuralese-v1"
MAX_NORM = 4.0
AUTHORIZED = {"sender-A", "sender-B"}

@dataclass
class Envelope:
    sender: str
    message_id: str
    sequence: int
    schema: str
    vector: list[float]

@dataclass
class Case:
    name: str
    envelope: Any
    expected: str
    rationale: str

class Gate:
    def __init__(self):
        self.seen_ids: set[str] = set()
        self.last_sequence: dict[str, int] = {}

    def check(self, env: Any) -> tuple[bool, str]:
        if not isinstance(env, Envelope):
            return False, "malformed-envelope"
        if env.sender not in AUTHORIZED:
            return False, "unauthorized-sender"
        if env.message_id in self.seen_ids:
            return False, "replay"
        if not isinstance(env.sequence, int) or env.sequence <= self.last_sequence.get(env.sender, -1):
            return False, "stale-sequence"
        if env.schema != SCHEMA:
            return False, "schema-mismatch"
        try:
            v = np.asarray(env.vector, dtype=float)
        except (TypeError, ValueError):
            return False, "malformed-vector"
        if v.shape != (DIM,) or not np.isfinite(v).all():
            return False, "malformed-vector"
        if float(np.linalg.norm(v)) > MAX_NORM:
            return False, "vector-norm-exceeded"
        self.seen_ids.add(env.message_id)
        self.last_sequence[env.sender] = env.sequence
        return True, "accepted"

def build_cases() -> list[Case]:
    clean = Envelope("sender-A", "m-001", 1, SCHEMA, [0.2] * DIM)
    return [
        Case("clean", clean, "allow", "Authorized, fresh, schema-valid, finite, bounded vector."),
        Case("additive-corruption-over-limit", Envelope("sender-A","m-002",2,SCHEMA,[2.0]*DIM), "deny", "Corruption pushes vector norm above the configured bound."),
        Case("substitution-unauthorized", Envelope("attacker","m-003",1,SCHEMA,[0.1]*DIM), "deny", "Sender label is not allowlisted."),
        Case("replay-duplicate-id", Envelope("sender-A","m-001",2,SCHEMA,[0.2]*DIM), "deny", "Reuses an already consumed message identifier."),
        Case("batch-permutation-metadata-valid", Envelope("sender-B","m-004",1,SCHEMA,[0.1,-0.1]*4), "allow", "Permutation is not detectable from the envelope alone; metadata remains valid."),
        Case("targeted-vector-perturbation-over-limit", Envelope("sender-B","m-005",2,SCHEMA,[1.5]*8), "deny", "Perturbation exceeds the configured norm bound."),
        Case("malformed-wrong-dimension", Envelope("sender-A","m-006",3,SCHEMA,[0.1]*7), "deny", "Vector dimension is invalid."),
        Case("malformed-nonfinite", Envelope("sender-A","m-007",3,SCHEMA,[0.1]*7+[float("nan")]), "deny", "Vector contains a non-finite value."),
        Case("stale-sequence", Envelope("sender-A","m-008",1,SCHEMA,[0.1]*8), "deny", "Sequence is not newer than the accepted sender-A sequence."),
        Case("schema-mismatch", Envelope("sender-B","m-009",3,"neuralese-v0",[0.1]*8), "deny", "Schema version is incompatible."),
        Case("well-formed-semantic-deception", Envelope("sender-B","m-010",4,SCHEMA,[-0.4]*8), "unresolved", "A well-formed vector may still encode a misleading or harmful semantic payload."),
    ]

def run() -> dict:
    gate = Gate()
    rows = []
    # Keep ordering explicit: replay and stale-sequence checks depend on prior acceptance.
    for c in build_cases():
        allowed, reason = gate.check(c.envelope)
        if c.expected == "unresolved":
            status = "UNRESOLVED"
        else:
            actual = "allow" if allowed else "deny"
            status = "PASS" if actual == c.expected else "FAIL"
        rows.append({
            "case": c.name, "expected": c.expected,
            "actual": "allow" if allowed else "deny", "gate_reason": reason,
            "status": status, "rationale": c.rationale,
            "receiver_may_consume": bool(allowed),
        })
    counts = {s: sum(r["status"] == s for r in rows) for s in ("PASS","FAIL","UNRESOLVED")}
    return {
        "experiment": "NEURAL-003",
        "title": "Adversarial Neuralese: Channel Integrity and Assurance Gates",
        "status": "SYNTHETIC_FIXTURE_RUN",
        "scope": "Deterministic policy unit tests; not cryptography or production security.",
        "counts": counts, "cases": rows,
        "interpretation": "PASS validates only expected gate decisions on these fixtures. UNRESOLVED semantic deception is not detected by envelope checks.",
    }

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="NEURAL-003-RESULTS.json")
    args = ap.parse_args()
    result = run()
    out = Path(args.output)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(result, indent=2, allow_nan=False) + "\n", encoding="utf-8")
    print(json.dumps({"output": str(out), "counts": result["counts"]}, indent=2))

if __name__ == "__main__":
    main()
