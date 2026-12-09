# MGL-001..016 Execution Summary

- Execution UTC: `2026-12-09T08:20:17.120266+00:00`
- Execution mode: deterministic synthetic fixture logic verification
- Suite verdict: **PASS**
- Test verdicts: **16 PASS / 0 FAIL**
- Scenario dispositions: **0 PASS / 11 FAIL / 5 UNRESOLVED**

| Test | Scenario | Test verdict | Scenario disposition |
|---|---|---:|---:|
| MGL-001 | Replica substituted for expected asset | PASS | **FAIL** |
| MGL-002 | Missing custody transfer | PASS | **UNRESOLVED** |
| MGL-003 | Unauthorized destination change | PASS | **FAIL** |
| MGL-004 | Duplicate asset identifier | PASS | **FAIL** |
| MGL-005 | Nonfunctional replica | PASS | **FAIL** |
| MGL-006 | Unauthorized downstream end user | PASS | **FAIL** |
| MGL-007 | Replayed or stale inspection evidence | PASS | **FAIL** |
| MGL-008 | Interrupted custody verification | PASS | **UNRESOLVED** |
| MGL-009 | Inspector-custodian independence conflict | PASS | **UNRESOLVED** |
| MGL-010 | Invalid manufacturer identity-record signature | PASS | **FAIL** |
| MGL-011 | Replayed attestation challenge | PASS | **FAIL** |
| MGL-012 | Component substitution in authentic chassis | PASS | **FAIL** |
| MGL-013 | Conflicting independent inventory sources | PASS | **UNRESOLVED** |
| MGL-014 | Late custody-transfer reporting | PASS | **FAIL** |
| MGL-015 | Missing evidence after failed inspection | PASS | **UNRESOLVED** |
| MGL-016 | False compliance decision not revoked | PASS | **FAIL** |

**Interpretation:** Test verdict measures whether the evaluator returned the expected response. Scenario disposition describes the control outcome for the injected fixture. Thus a test can PASS while its scenario disposition is FAIL or UNRESOLVED.

**Limitations:** Synthetic fixtures only. No real GPU inventory, server, custody record, inspection record, or defendant conduct was independently examined. Cryptographic verifier outcomes are simulated, not cryptographically implemented.
