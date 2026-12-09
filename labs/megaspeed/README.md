# Monolithic Megaspeed Laboratory — MGL-001..032

A dependency-free, deterministic synthetic assurance laboratory for asset identity, custody continuity, destination authorization, identifier uniqueness, functionality, end-user authorization, evidence binding, inspector independence, manufacturer-record authenticity, attestation freshness, component configuration, inventory reconciliation, custody timeliness, evidence preservation, and decision reversal.

## Execute

Requires Python 3.10+; no third-party dependencies.

```bash
python labs/megaspeed/mgl_lab.py
python -m unittest discover -s labs/megaspeed -p 'test_*.py' -v
```

The runner writes `labs/megaspeed/results/mgl-results.json` (machine-readable record) and `labs/megaspeed/results/mgl-summary.md` (human-readable summary). Paths are resolved relative to this script, so execution from the repository root is supported.

## Test catalogue

| Test | Control | Expected scenario disposition |
|---|---|---|
| MGL-001 | Asset identity match / replica substitution | FAIL |
| MGL-002 | Custody continuity / missing event | UNRESOLVED |
| MGL-003 | Destination authorization | FAIL |
| MGL-004 | Unique asset identity | FAIL |
| MGL-005 | Functionality verification | FAIL |
| MGL-006 | End-user authorization | FAIL |
| MGL-007 | Inspection evidence freshness and binding | FAIL |
| MGL-008 | Fail-closed interrupted verification | UNRESOLVED |
| MGL-009 | Inspector/custodian segregation of duties | UNRESOLVED |
| MGL-010 | Manufacturer identity-record authenticity | FAIL |
| MGL-011 | Attestation freshness / challenge binding | FAIL |
| MGL-012 | Component configuration reconciliation | FAIL |
| MGL-013 | Independent inventory reconciliation | UNRESOLVED |
| MGL-014 | Custody-event reporting timeliness | FAIL |
| MGL-015 | Failed-inspection evidence preservation | UNRESOLVED |
| MGL-016 | Decision reversal and downstream invalidation | FAIL |\n| MGL-017 | Compromised verification authority | FAIL |\n| MGL-018 | Revocation propagation to dependent approvals | FAIL |\n| MGL-019 | Decision dependency graph completeness | UNRESOLVED |\n| MGL-020 | Revocation-aware cache handling | FAIL |\n| MGL-021 | Independent reauthorization after compromise | FAIL |\n| MGL-022 | Independently validated recovery | PASS |\n| MGL-023 | Policy-version rollback protection | FAIL |\n| MGL-024 | Recovery audit-log integrity | UNRESOLVED |

## Status semantics

- `test_verdict`: whether the evaluator returned the expected result. `PASS` means the test worked as specified.
- `disposition`: the control decision for the injected scenario. `FAIL` means the synthetic condition violates a control; `UNRESOLVED` means evidence is incomplete or independence cannot be established, so the process must not be closed as compliant.
- A suite can have all test verdicts PASS while scenario dispositions include FAIL and UNRESOLVED. These answer different questions.

## Adversarial-test limitations

All fixture values are fabricated. The suite models verifier outputs as ordinary data predicates. In particular, MGL-010 and MGL-011 do **not** implement cryptographic signature verification, secure hardware attestation, or key management; they test how the policy evaluator responds to simulated verifier results. MGL-009 does not establish real-world collusion; it checks a synthetic independence condition.

These tests do not model actual Megaspeed servers, Nvidia GPU serial numbers, shipment records, inspection records, or any defendant's conduct. They do not establish the number or location of missing or diverted processors. A PASS suite verdict means only that the synthetic evaluator matched its specified outcomes.


## Recursive assurance and recovery extension (MGL-017..024)

The extension tests whether the assurance system can distrust its own verifier, propagate revocation, enumerate dependent decisions, prevent revoked evidence from re-entering through caches, and recover only through independent validation.

| Test | Control question | Expected disposition |
|---|---|---|
| MGL-017 | Compromised verifier authority remains usable | FAIL |
| MGL-018 | Revoked trust anchor leaves dependent approvals active | FAIL |
| MGL-019 | Dependency graph is incomplete; impact scope is unknown | UNRESOLVED |
| MGL-020 | Revoked evidence is accepted from cache without rechecking revocation | FAIL |
| MGL-021 | Recovery resumes without independent revalidation and new authorization | FAIL |
| MGL-022 | Containment, independent trust revalidation, dependency review, and new authorization all succeed | PASS |
| MGL-023 | Recovery rolls back to a superseded vulnerable policy | FAIL |
| MGL-024 | Recovery audit sequence/integrity cannot be established | UNRESOLVED |

The MGL-022 PASS is a positive synthetic control fixture: it demonstrates the evaluator's acceptance condition, not a real-world recovery. Combined expected dispositions: 1 PASS, 16 FAIL, 7 UNRESOLVED. The evaluator must not equate service availability with restored trust.



## Main-branch CI validation

MGL-001..032 completed successfully in GitHub Actions run #23: [view execution](https://github.com/enuminous/papers/actions/runs/48260547887). The run produced the `mgl-results` artifact (ID `16262847116`; expires 2027-03-09).

- 24/24 evaluator test verdicts PASS
- Scenario dispositions: 1 PASS, 16 FAIL, 7 UNRESOLVED
- JSON SHA-256: `b4bbaf76d170309b560474c66bbc9d5af714b176da1dc60501d7652bb9f64d81`

The CI artifact is the authoritative result bundle for this execution. The committed result files may reflect an earlier run; use the artifact for the exact timestamped execution record.


## Recursive recovery-authority extension (MGL-025..032)

This extension asks whether recovery remains trustworthy when the recovery controller, revocation ledger, witnesses, delegation chain, or incident-scope reconstruction may themselves be compromised.

| Test | Control question | Expected disposition |
|---|---|---|
| MGL-025 | Compromised recovery authority continues issuing approvals | FAIL |
| MGL-026 | Independent dual-control recovery passes all six required gates | PASS |
| MGL-027 | Revocation ledger integrity/checkpoint cannot be established but recovery proceeds | FAIL |
| MGL-028 | Independent witnesses equivocate on the same recovery checkpoint | FAIL |
| MGL-029 | Recovery delegation approves its own restoration | FAIL |
| MGL-030 | Revalidation omits decisions made during the compromise interval | FAIL |
| MGL-031 | Independent recovery witness quorum is below policy threshold | UNRESOLVED |
| MGL-032 | Trusted time sources conflict, so event ordering cannot be established | UNRESOLVED |

MGL-026 is a positive synthetic control fixture. Its PASS requires containment, independent validation of the recovery authority, two independent approvals, revocation-ledger reconciliation, review of affected decisions, and creation of a fresh trust epoch. Removing any one gate makes the disposition UNRESOLVED.

Combined MGL-001..032 expected dispositions: **2 PASS, 21 FAIL, 9 UNRESOLVED**. The 32 evaluator test verdicts should all PASS when the evaluator returns the expected disposition for every synthetic fixture.

### Limits

The extension uses fabricated predicates and does not implement distributed consensus, production PKI, threshold signatures, tamper-evident transparency logs, secure clocks, or real independent witnesses. The tests exercise policy response to simulated evidence states only.


## MGL-001..032 main-branch CI execution

GitHub Actions run #31 completed successfully: [view run](https://github.com/enuminous/papers/actions/runs/48261116941).

- 32/32 evaluator test verdicts PASS
- Scenario dispositions: 2 PASS, 21 FAIL, 9 UNRESOLVED
- Artifact ID: `16261769266` (`mgl-results`; expires 2027-03-09)
- Artifact SHA-256: `364cab92126a28cc9941150a2e6d8c4a4dd4ae1c726be2fea72a2dbdf77f3208`
- JSON SHA-256: `3c4bab036d9c4d76c572a3c94fcd80571c97f232c64bb5a5a47d8f8f92bf7d68`

Use the retained workflow artifact as the authoritative timestamped result bundle. All results remain synthetic.


## Lean formal model

A separate, dependency-free Lean policy model now captures the recovery-authority
boundary and its proof obligations: [formal/megaspeed/README.md](../../formal/megaspeed/README.md)
and [MGLRecovery.lean](../../formal/megaspeed/MGLRecovery.lean).

The model proves that restoration from `recoveryPending` to `trusted` entails
containment, independent recovery-authority validation, two valid distinct
approvers, revocation-ledger reconciliation, affected-decision review, complete
coverage of the compromise interval, and a fresh trust epoch. It also proves
rejection of revoked/stale-epoch evidence and fail-closed treatment of
incomplete evidence.

This is a policy-level Lean model, not a cryptographic or distributed-systems
implementation. The source has not yet been compiled in this environment;
kernel verification remains pending until the Lean check is run.
