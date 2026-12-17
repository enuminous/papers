# MGL formal recovery-authority model

This Lean 4 module formalizes the policy boundary behind the MGL-017..032
recursive compromise and recovery cases.

## Model

- Trust state is explicit: `trusted`, `suspended`, or `recoveryPending`.
- The only transition from `recoveryPending` to `trusted` requires all
  recovery predicates: incident containment, independent validation of the
  recovery authority, two valid approvals by distinct principals, revocation
  ledger reconciliation, affected-decision review, full compromise-interval
  coverage, and a fresh trust epoch.
- Evidence is accepted only when it is not revoked and is bound to the current
  trust epoch.
- Decisions made during the compromise interval cannot remain valid without
  review; reviewed decisions still require a revocation check.
- Incomplete evidence maps to `unresolved`, not `pass`.

## Theorems

The Lean source proves that restoration entails each required gate, that
self-authorization is impossible under the distinct-principal predicate,
that revoked or stale-epoch evidence is rejected, and that incomplete evidence
cannot be classified as a pass.

## Build

The module uses only Lean's standard library:

```sh
lean formal/megaspeed/MGLRecovery.lean
```

No `sorry`, `admit`, or project-specific axioms are used.

## Scope and limits

This is a mathematical model of policy predicates, not an implementation of
production cryptography, PKI, threshold signatures, distributed consensus,
tamper-evident logs, trusted clocks, or real-world identity independence.
The propositions in a `RecoveryRecord` are proof obligations supplied by
external verification systems. The model proves consequences *if those
obligations hold*; it does not establish that the evidence providers are honest
or that their claims are true. The MGL fixtures remain synthetic.
