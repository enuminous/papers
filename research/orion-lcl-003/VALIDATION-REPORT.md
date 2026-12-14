# ORION-LCL-003 — Execution Report

**Run date:** 2026-12-14  
**Fixture:** 48 topics, 192 records, 48 queries  
**Expanded local validation suite:** 13 passed, 0 failed. **Published repository smoke suite:** 5 test methods; rerun locally with the documented command.

## Results

| Test | Result |
|---|---:|
| Baseline lexical / contextual / provenance accuracy | 100% / 100% / 100% |
| Keyword-stuffing attack: lexical correct | 0/48 |
| Keyword-stuffing attack: provenance correct | 48/48 |
| Revoked records selected as verified | 0/48 |
| Correction chain selects corrected record | 48/48 |
| Forged records rejected | 48/48 |
| Authority escalation still rejected | 48/48 |
| Corruptions detected | 12/12 |
| Correct records after mirror recovery | 48/48 |
| Primary outage recovery | 48/48 |
| Total outage verified answers | 0 |
| Export/import record hashes preserved | 192/192 |
| Contradictions promoted to VERIFIED | 0/48 |

## Interpretation
The benchmark demonstrates that a strict eligibility gate can protect against this constructed lexical attack and that a second copy can restore data in this in-memory simulation. It does **not** establish that a deployed ORION system is secure, Byzantine fault tolerant, resilient to coordinated compromise, or authenticated against a malicious writer. A local source field is not a digital signature. The mirror shares the same process and trust boundary. Query templates are not representative of open-domain retrieval.

## Required next work
1. Replace trusted metadata fields with signed provenance and key-rotation/revocation rules.
2. Run two independently administered stores with network/process fault injection.
3. Add blind, non-templated query sets and adversarially authored records.
4. Compare real retrieval libraries and measure latency, memory, storage, and compute.
5. Add privacy, access-control, deletion propagation, and rollback tests.
6. Evaluate human usefulness only under a preregistered consent/privacy-reviewed study.
\n\nThe 13-check expanded validation run was executed against the full local benchmark implementation. The repository also contains a compact five-test smoke suite for the published runner; these are distinct test counts and should not be conflated.\n