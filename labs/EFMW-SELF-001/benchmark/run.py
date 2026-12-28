#!/usr/bin/env python3
"""Adversarially hardened reference evaluator for EFMW-SELF-001."""
from __future__ import annotations
import argparse
import json
from pathlib import Path


def _unique_index(records, kind):
    index = {}
    duplicates = []
    for record in records:
        ident = record.get("id")
        if not isinstance(ident, str) or not ident:
            raise ValueError(f"{kind} record has missing or invalid id")
        if ident in index:
            duplicates.append(ident)
        else:
            index[ident] = record
    if duplicates:
        raise ValueError(f"duplicate {kind} ids: {sorted(set(duplicates))}")
    return index


def _cycles(graph):
    """Return deterministic directed cycles, including self-loops."""
    state, stack, positions, found = {}, [], {}, []
    def visit(node):
        state[node] = 1
        positions[node] = len(stack)
        stack.append(node)
        for nxt in sorted(graph.get(node, [])):
            if nxt not in graph:
                continue
            if state.get(nxt, 0) == 0:
                visit(nxt)
            elif state.get(nxt) == 1:
                cycle = stack[positions[nxt]:] + [nxt]
                canonical = cycle
                found.append(canonical)
        stack.pop()
        positions.pop(node, None)
        state[node] = 2
    for node in sorted(graph):
        if state.get(node, 0) == 0:
            visit(node)
    unique = []
    seen = set()
    for cycle in found:
        key = tuple(cycle)
        if key not in seen:
            seen.add(key)
            unique.append(cycle)
    return unique


def _ancestors(eid, evidence, memo, active):
    if eid in active:
        return set(), True
    if eid in memo:
        return memo[eid], False
    active = active | {eid}
    result, cyclic = {eid}, False
    for parent in evidence[eid].get("parent_evidence", []):
        if parent not in evidence:
            continue
        branch, has_cycle = _ancestors(parent, evidence, memo, active)
        result |= branch
        cyclic = cyclic or has_cycle
    memo[eid] = result
    return result, cyclic


def evaluate(data):
    claims_list = data.get("claims", [])
    evidence_list = data.get("evidence", [])
    claims = _unique_index(claims_list, "claim")
    evidence = _unique_index(evidence_list, "evidence")

    claim_graph = {cid: list(c.get("depends_on", [])) for cid, c in claims.items()}
    missing_dependencies = [
        {"claim_id": cid, "dependency_id": dep}
        for cid, deps in sorted(claim_graph.items())
        for dep in sorted(deps) if dep not in claims
    ]
    claim_cycles = _cycles(claim_graph)
    claim_cycle_nodes = {n for cycle in claim_cycles for n in cycle}

    missing_claim_evidence = [
        {"claim_id": cid, "evidence_id": eid}
        for cid, claim in sorted(claims.items())
        for eid in sorted(claim.get("evidence", [])) if eid not in evidence
    ]
    missing_parent_evidence = [
        {"evidence_id": eid, "parent_id": parent}
        for eid, item in sorted(evidence.items())
        for parent in sorted(item.get("parent_evidence", [])) if parent not in evidence
    ]

    evidence_graph = {eid: [p for p in item.get("parent_evidence", []) if p in evidence]
                      for eid, item in evidence.items()}
    evidence_cycles = _cycles(evidence_graph)
    memo = {}
    non_independent = []
    for pair in data.get("independence_pairs", []):
        if not isinstance(pair, list) or len(pair) != 2 or any(x not in evidence for x in pair):
            non_independent.append({"pair": pair, "error": "unknown or malformed evidence id"})
            continue
        a, b = pair
        aa, ca = _ancestors(a, evidence, memo, set())
        bb, cb = _ancestors(b, evidence, memo, set())
        common = (aa - {a}) & (bb - {b})
        if a in bb or b in aa or common:
            non_independent.append({"pair": pair, "shared_ancestors":
                sorted(common | ({a} if a in bb else set()) | ({b} if b in aa else set()))})

    counterexample_records = []
    contested = set()
    for item in data.get("counterexamples", []):
        disposition = item.get("disposition", "unresolved")
        valid_rejection = (
            disposition == "rejected"
            and all(isinstance(item.get(k), str) and item[k].strip()
                    for k in ("rationale", "reviewer", "timestamp"))
            and isinstance(item.get("supporting_evidence", []), list)
            and bool(item.get("supporting_evidence", []))
            and all(eid in evidence for eid in item.get("supporting_evidence", []))
        )
        record = dict(item)
        if disposition == "rejected" and not valid_rejection:
            record["audit_error"] = "rejection lacks rationale, reviewer, timestamp, or valid supporting evidence"
            contested.add(item.get("claim_id"))
        elif disposition != "rejected":
            contested.add(item.get("claim_id"))
        counterexample_records.append(record)

    statuses = {}
    for cid in claims:
        if cid in claim_cycle_nodes:
            status = "BLOCKED_CIRCULAR"
        elif cid in contested:
            status = "CONTESTED"
        elif any(x["claim_id"] == cid for x in missing_dependencies + missing_claim_evidence):
            status = "UNVERIFIED"
        else:
            status = "UNVERIFIED"
        statuses[cid] = status

    return {
        "protocol": "EFMW-SELF-001", "version": "0.2.0",
        "summary": {
            "claims": len(claims), "claim_cycles": len(claim_cycles),
            "evidence_cycles": len(evidence_cycles),
            "missing_dependencies": len(missing_dependencies),
            "missing_claim_evidence": len(missing_claim_evidence),
            "missing_parent_evidence": len(missing_parent_evidence),
            "contested_claims": len(contested),
            "non_independent_pairs": len(non_independent)
        },
        "claim_cycles": claim_cycles, "evidence_cycles": evidence_cycles,
        "missing_dependencies": missing_dependencies,
        "missing_claim_evidence": missing_claim_evidence,
        "missing_parent_evidence": missing_parent_evidence,
        "non_independent_pairs": non_independent,
        "counterexamples": counterexample_records,
        "contested_claims": sorted(x for x in contested if x is not None),
        "claim_status": statuses,
        "limitations": [
            "Declared lineage only; omitted ancestry cannot be inferred.",
            "A valid rejection record is an auditable declaration, not proof that the rationale is correct.",
            "No claim is marked SUPPORTED or FORMALLY_VERIFIED by this evaluator.",
            "Source independence requires external inspection and attestation."
        ]
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", nargs="?", default=str(Path(__file__).with_name("cases.json")))
    args = parser.parse_args()
    data = json.loads(Path(args.input).read_text(encoding="utf-8"))
    print(json.dumps(evaluate(data), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
