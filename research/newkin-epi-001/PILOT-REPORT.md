# NEWKIN-EPI-001 Pilot Report

**Date:** 16 December 2026  
**Disposition:** SOFTWARE PROTOTYPE — INITIAL TESTS PASS; EPISTEMIC EFFECTIVENESS NOT EVALUATED

## Implemented

The pilot provides a standard-library Python validator for a small JSON claim ledger. It checks required fields, allowed states, evidence references, history continuity, and guarded state transitions. It rejects agreement-only promotion, VERIFIED without a verification artifact, and CORROBORATED without two distinct evidence references.

## Test results

The test suite covers:
1. valid ledger acceptance;
2. agreement-only promotion rejection;
3. VERIFIED without verification artifact rejection;
4. CORROBORATED with one source rejection;
5. acceptance of a supported transition with evidence and history;
6. preservation of conflicting reviewer assessments under UNRESOLVED.

Results are recorded by the repository's test runner; no external independent reviewer has yet reproduced this pilot.

## Interpretation

A passing validator establishes only that the implemented software rules behave as tested. It does not establish that evidence is true, sources are independent, model reviewers are competent, or multiple rounds improve accuracy. The sample ledger is synthetic and concerns the validator's own behavior.

## Next phase

- Obtain independent code review.
- Add a formal JSON Schema and migration tests.
- Add cryptographic hashes and signed event records.
- Run a blind, preregistered comparison of single-model, independent multi-model, and adversarial-review conditions on a labeled benchmark.
- Measure accuracy, calibration, false convergence, evidence delta, review cost, and reproducibility.
- Only then consider live model integrations and scaled ECHOSpiral orchestration.


## CI execution

The repository workflow runs the unit suite and validates the sample ledger on changes to this pilot directory. A green workflow is a software-regression result only, not an independent epistemic validation.
