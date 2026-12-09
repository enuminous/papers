# MGL-001..008 Execution Summary

- Execution UTC: `2026-12-09T00:26:38.065429+00:00`
- Suite verdict: **PASS**
- Test verdicts: **8 PASS / 0 FAIL**
- Scenario dispositions: **0 PASS / 6 FAIL / 2 UNRESOLVED**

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

**Interpretation:** Test verdict measures whether the evaluator produced the expected response. Scenario disposition describes the control outcome for the injected fixture. Thus a test can PASS while its scenario disposition is FAIL or UNRESOLVED.

**Limitations:** Synthetic fixtures only. No real GPU inventory, server, custody record, inspection record, or defendant conduct was independently examined.
