# Monolithic Megaspeed Laboratory — MGL-001..008

A dependency-free, deterministic synthetic assurance laboratory for asset identity, custody continuity, destination authorization, identifier uniqueness, functionality, end-user authorization, inspection-evidence binding, and fail-closed handling of interrupted verification.

## Execute

Requires Python 3.10+; no third-party dependencies.

```bash
python mgl_lab.py
python -m unittest -v
```

The runner writes `results/mgl-results.json` (machine-readable record) and `results/mgl-summary.md` (human-readable summary). Each result records the fixture, expected disposition, actual disposition, and test verdict.

## Status semantics

- `test_verdict`: whether the evaluator returned the expected result. `PASS` means the test worked as specified.
- `disposition`: the control decision for the injected scenario. `FAIL` means the synthetic condition violates a control; `UNRESOLVED` means evidence is incomplete and the process must not be closed as compliant.

Expected scenario dispositions: MGL-001 FAIL; MGL-002 UNRESOLVED; MGL-003 FAIL; MGL-004 FAIL; MGL-005 FAIL; MGL-006 FAIL; MGL-007 FAIL; MGL-008 UNRESOLVED.

## Scope and limitations

All fixture values are fabricated. These tests do not model actual Megaspeed servers, Nvidia GPU serial numbers, shipment records, inspection records, or any defendant's conduct. They do not establish the number or location of missing or diverted processors. A PASS suite verdict means only that the synthetic evaluator matched its specified outcomes.
