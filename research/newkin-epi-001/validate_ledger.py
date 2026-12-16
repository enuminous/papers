#!/usr/bin/env python3
"""NEWKIN-EPI-001 pilot ledger validator. Python standard library only."""
import json
import sys
from pathlib import Path

STATES = {"ASSERTED", "SUPPORTED", "CORROBORATED", "VERIFIED",
          "CONTRADICTED", "UNRESOLVED", "SUPERSEDED", "REVOKED"}
TRANSITIONS = {
    "ASSERTED": {"SUPPORTED", "CORROBORATED", "CONTRADICTED", "UNRESOLVED", "REVOKED"},
    "SUPPORTED": {"CORROBORATED", "VERIFIED", "CONTRADICTED", "UNRESOLVED", "SUPERSEDED", "REVOKED"},
    "CORROBORATED": {"VERIFIED", "CONTRADICTED", "UNRESOLVED", "SUPERSEDED", "REVOKED"},
    "VERIFIED": {"CONTRADICTED", "SUPERSEDED", "REVOKED"},
    "CONTRADICTED": {"SUPERSEDED", "REVOKED"},
    "UNRESOLVED": {"SUPPORTED", "CORROBORATED", "VERIFIED", "CONTRADICTED", "SUPERSEDED", "REVOKED"},
    "SUPERSEDED": set(), "REVOKED": set(),
}

class LedgerError(ValueError):
    pass

def validate_transition(claim, event):
    old, new = event.get("from_status"), event.get("to_status")
    if old not in STATES or new not in STATES:
        raise LedgerError("unknown status")
    if new not in TRANSITIONS[old]:
        raise LedgerError(f"invalid transition {old} -> {new}")
    if old != claim["status"] and event is claim.get("history", [{}])[-1]:
        raise LedgerError("event does not continue current status")
    evidence = {x["evidence_id"] for x in claim.get("evidence", [])}
    if not event.get("evidence_ids") or not set(event["evidence_ids"]) <= evidence:
        raise LedgerError("transition must cite existing evidence")
    artifacts = {x["artifact_id"] for x in claim.get("verification_artifacts", [])}
    if not set(event.get("verification_artifact_ids", [])) <= artifacts:
        raise LedgerError("unknown verification artifact")
    if new == "SUPPORTED" and len(set(event["evidence_ids"])) < 1:
        raise LedgerError("SUPPORTED requires evidence")
    if new == "CORROBORATED" and len(set(event["evidence_ids"])) < 2:
        raise LedgerError("CORROBORATED requires at least two evidence records")
    if new == "VERIFIED":
        ids = event.get("verification_artifact_ids", [])
        if not ids:
            raise LedgerError("VERIFIED requires a verification artifact")
        by_id = {x["artifact_id"]: x for x in claim.get("verification_artifacts", [])}
        for aid in ids:
            a = by_id[aid]
            if not all(a.get(k) for k in ("method", "outcome", "scope", "locator")):
                raise LedgerError("verification artifact missing method/outcome/scope/locator")

def validate_ledger(data):
    if data.get("schema_version") != "0.1.0":
        raise LedgerError("unsupported schema_version")
    claims = data.get("claims")
    if not isinstance(claims, list):
        raise LedgerError("claims must be a list")
    seen = set()
    for claim in claims:
        for field in ("claim_id", "claim", "claim_type", "scope", "status",
                      "evidence", "assessments", "history", "verification_artifacts"):
            if field not in claim:
                raise LedgerError(f"{claim.get('claim_id', '<unknown>')}: missing {field}")
        if claim["claim_id"] in seen:
            raise LedgerError("duplicate claim_id")
        seen.add(claim["claim_id"])
        if claim["status"] not in STATES:
            raise LedgerError("unknown current status")
        evidence_ids = [e.get("evidence_id") for e in claim["evidence"]]
        if None in evidence_ids or len(evidence_ids) != len(set(evidence_ids)):
            raise LedgerError("missing or duplicate evidence_id")
        artifact_ids = [a.get("artifact_id") for a in claim["verification_artifacts"]]
        if None in artifact_ids or len(artifact_ids) != len(set(artifact_ids)):
            raise LedgerError("missing or duplicate artifact_id")
        current = "ASSERTED"
        for event in claim["history"]:
            if event.get("from_status") != current:
                raise LedgerError("history is not append-contiguous")
            validate_transition(claim, event)
            current = event["to_status"]
        if claim["history"] and current != claim["status"]:
            raise LedgerError("history final state differs from current status")
        if not claim["history"] and claim["status"] != "ASSERTED":
            raise LedgerError("non-ASSERTED claim requires transition history")
        for assessment in claim["assessments"]:
            if not all(assessment.get(k) for k in ("reviewer_id", "disposition", "reason")):
                raise LedgerError("assessment missing reviewer_id/disposition/reason")
    return True

def main():
    if len(sys.argv) != 2:
        print("usage: python validate_ledger.py PATH", file=sys.stderr)
        return 2
    try:
        data = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8"))
        validate_ledger(data)
    except (OSError, json.JSONDecodeError, LedgerError, KeyError, TypeError) as exc:
        print(f"FAIL: {exc}")
        return 1
    print("PASS: ledger structure and transition rules valid")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
