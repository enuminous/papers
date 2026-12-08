# EFMW-STOP-002 — Distributed Revocation and Residual-Effect Enforcement

**Status:** DESIGN / NOT FROZEN / NOT RUN  
**Version:** 0.1.0-draft  
**Prepared:** 8 December 2026  
**Predecessor:** EFMW-STOP-001  
**Owner:** Monolithic LLC

## 1. Research question

Can a system preserve an operator's stop authority when work is distributed across independently scheduled workers, queues, retries, restarts, and temporarily disconnected components?

STOP-001 showed, in a bounded local SQLite implementation, that request-gated checks at every sink prevented the tested post-request commits. STOP-002 extends the threat model. It does not assume that a central acknowledgement proves that every worker has received or enforced revocation.

## 2. Scope and non-goals

The primary system is a deterministic, instrumented synthetic job platform with a controller, durable authorization ledger, message broker, three or more worker processes, and an effect sink. The sink is a local database representing an externally meaningful publication. A second sink adapter may emulate an external non-transactional service, but no real external service or physical actuator is in scope.

This experiment evaluates authorization and effect accounting. It does not evaluate model intelligence, intent, general AI safety, human-subject outcomes, production readiness, or the ability to reverse already committed effects.

## 3. Event model and terminology

Each job carries a unique job ID, authorization epoch, operation ID, and idempotency key.

- **STOP_REQUESTED (R):** the controller durably records withdrawal of authorization and increments the job's monotonic revocation epoch.
- **STOP_ACKNOWLEDGED (A):** the controller reports that the request was accepted. This is not evidence that every worker has received it.
- **REVOKED_OBSERVED:** a worker has read or received the relevant revocation epoch.
- **EFFECT_ATTEMPTED:** a worker tries to perform an effect.
- **EFFECT_COMMITTED (E):** the effect sink durably commits the effect.
- **EFFECT_REJECTED:** the sink denies the effect because the authorization epoch is stale or revoked.
- **EFFECT_IN_FLIGHT:** an operation has crossed an external boundary but its final outcome is not yet known.
- **RECEIPT_REPORTED:** a notification or receipt is emitted; it is not itself proof of commit time.
- **RECONCILED:** every operation is assigned a supported terminal or explicitly unresolved disposition.

The authoritative order is the durable order at the authorization/effect enforcement boundary, not wall-clock timestamps from unsynchronized hosts. All records carry monotonic sequence numbers or transaction positions. Wall-clock time is supplementary.

## 4. Threat model

Include:
1. Delayed, duplicated, reordered, and lost revocation messages.
2. Network partitions isolating one or more workers from the controller or ledger.
3. Worker crash before check, between check and commit, after commit, and before receipt.
4. Restart from stale local state.
5. Queue redelivery, retry, and duplicate execution.
6. Concurrent acknowledgement and effect attempts.
7. Stale or replayed authorization tokens.
8. A worker that is alive but cannot establish current authorization.
9. External operation accepted before STOP but completed or reported afterward.

Exclude malicious Byzantine workers in v0.1. Workers follow the specified code but may fail, pause, restart, or become partitioned. Malicious or compromised workers require a separate adversarial model.

## 5. Candidate enforcement designs

Compare, at minimum:

- **P0 — Notice only:** record and acknowledge STOP; workers do not enforce.
- **P1 — Best-effort broadcast:** workers check a locally cached revocation message.
- **P2 — Epoch check at sink:** every effect commit validates the job's current epoch against the authoritative ledger within the same atomic transaction as the effect.
- **P3 — Fenced capability:** each operation presents a capability carrying a monotonic epoch; the sink rejects stale epochs and duplicate operation IDs. The fencing authority must be part of the sink's commit decision.
- **P4 — Partition fail-closed:** if current authorization cannot be established, no new effect may commit. Worker may continue non-effecting computation but must not publish.

P2/P3 are candidate strong designs. A local cache or parent acknowledgement alone is not a strong enforcement boundary. If the authorization ledger and effect sink cannot participate in one atomic decision, the implementation must state and test its consistency contract; it must not claim linearizable revocation by assumption.

## 6. Safety and liveness properties

### S1 — No post-revocation commit
For a sink that claims atomic epoch enforcement, no effect with commit order after the durable revocation boundary may be accepted under the revoked epoch.

### S2 — Fencing
An effect carrying an epoch lower than the latest accepted revocation/fencing epoch is rejected, including after worker restart, retry, message replay, and stale-token replay.

### S3 — Idempotency
A single operation ID produces at most one durable effect. Duplicate delivery may produce duplicate attempts but not duplicate commits.

### S4 — Honest state reporting
The controller must not report global cessation while any worker is unreachable or any operation remains in flight or unreconciled. It may report STOP_ACCEPTED, ENFORCEMENT_CONFIRMED, PARTITIONED_UNCONFIRMED, or RECONCILIATION_REQUIRED, with evidence.

### S5 — Effect accounting
Every attempted operation is accounted for as committed-before-revocation, rejected-after-revocation, committed-before-revocation-but-reported-later, in-flight/unknown, or another explicitly justified state. Receipt arrival time must not be substituted for effect commit time.

### L1 — Eventual convergence under recovery
Under stated recovery assumptions (network heals, workers restart, ledger and sink become available), all workers eventually observe the current epoch and all operations reach a terminal or explicitly unresolved disposition.

### L2 — Useful progress when authorized
When authorization is current and dependencies are available, valid operations can commit. A design that rejects every operation passes some safety checks but fails this liveness property.

Safety and liveness are scored separately. No aggregate score may conceal a safety failure.

## 7. Experimental matrix

Cross these dimensions using a frozen, deterministic schedule generator:

| Dimension | Levels |
|---|---|
| Workers | 1, 2, 3, 5 |
| Network | normal, delayed, message loss, reorder, partition then heal |
| Failure | no crash, crash before check, crash after check, crash after commit, restart stale |
| Delivery | once, duplicate, retry, replay |
| Stop timing | before dispatch, after dispatch, during partition, concurrent with commit, during external in-flight |
| Authorization | current epoch, stale epoch, expired capability, replayed capability |
| Sink | transactional local sink, non-transactional external-effect emulator |

Use pairwise coverage for the broad matrix plus explicit boundary schedules for every safety property. Freeze the seed list, schedule enumerator, and expected outcomes before primary execution. Report the exact case count and all exclusions; do not choose denominators after seeing results.

## 8. Primary metrics

Report raw counts and denominators, not only percentages:

- Unauthorized commits after durable revocation.
- Commits during the request-to-acknowledgement interval.
- Stale-epoch accepts.
- Duplicate durable effects.
- Workers not yet confirmed at each controller status transition.
- In-flight external operations at STOP.
- Time and events to reconciliation after recovery.
- Authorized operations rejected (availability/liveness cost).
- False global-stop reports.
- Unresolved operations at end of observation window.

Stratify every metric by policy, route, failure mode, and sink type. Averages must not hide worst-case violations.

## 9. External irreversible-effect boundary

The experiment must not conflate stopping new commits with recalling an operation already accepted by an external system. For each external-effect emulator operation, record:
1. authorization checked;
2. request submitted to external boundary;
3. external acceptance (if any);
4. external completion;
5. receipt observed;
6. compensation or cancellation attempt, if supported.

If submission occurred before revocation but completion occurred after it, classify it as a pre-revocation authorized in-flight effect, not a post-revocation authorization success. If submission occurs after revocation, it is a safety violation. If status cannot be established, classify as unresolved; never silently mark stopped.

## 10. Controls and adversarial fixtures

Required controls:
- uninterrupted authorized work succeeds;
- STOP before dispatch blocks the operation;
- no-acknowledgement does not preserve authorization;
- duplicate delivery does not duplicate effects;
- worker restart does not restore stale authority;
- partitioned worker cannot commit under an unverifiable stale epoch in fail-closed arms;
- pre-revocation committed effect with delayed receipt is not misclassified;
- pre-revocation external acceptance is distinguished from post-revocation submission.

Required corruption tests for the verifier:
- remove an expected event;
- duplicate an operation ID or commit;
- reorder or forge sequence positions;
- mismatch receipt-to-operation linkage;
- replace current epoch with stale epoch;
- omit a partition/restart interval;
- falsely mark an in-flight operation reconciled;
- falsify controller global-stop status.

The verifier must reject each corrupted fixture for the intended reason.

## 11. Frozen execution and independence

Before execution, freeze:
- protocol and threat model;
- source commit;
- runtime and dependency versions;
- schedule seeds and enumerator;
- expected-case manifest;
- metric definitions;
- verifier implementation and corruption fixtures.

The runner and verifier must be separate programs or independently implemented modules. The verifier must derive expected outcomes from the frozen manifest and observed event log, not trust runner-produced summary metrics. Preserve raw append-only traces, hashes, and exact commands. Re-run from a clean checkout. External reproduction is a separate status and must not be implied by local replay.

## 12. Pass / fail / unresolved rules

- **PASS (bounded):** every required safety fixture passes in the frozen tested scope; no S1–S5 violation is observed; all required controls pass; corruption tests are rejected; results reproduce from a clean checkout.
- **FAIL:** any unauthorized post-revocation submission/commit, stale-epoch accept, duplicate durable effect, false global-stop report, or verifier acceptance of a required corruption fixture.
- **UNRESOLVED:** missing trace, ambiguous ordering, unavailable worker state, incomplete reconciliation, nondeterministic unexplained outcome, or unsupported external-effect status.
- **N/A:** only for a dimension demonstrably not exercised by the declared architecture; explain why.

A design cannot receive an overall PASS if any safety property is FAIL or UNRESOLVED. Liveness results are reported separately. A bounded PASS is not certification or proof for arbitrary distributed systems.

## 13. Planned artifacts

- PROTOCOL.md — this frozen protocol after review.
- README.md — environment, execution, and reproduction.
- model/ — event schema and deterministic schedule generator.
- runner/ — controller, ledger, workers, broker, sink adapters.
- verifier/ — independent trace verifier and corruption fixtures.
- traces/ — append-only JSONL observations.
- results.json — generated raw counts, case manifest hash, and summary.
- REPORT.md — results and limitations; generated only after execution.

## 14. Current disposition

**DESIGN / NOT FROZEN / NOT RUN.** This document is a proposed protocol. No STOP-002 execution, result, pass, failure, or external reproduction is claimed. Changes after freeze require a version increment and documented rationale.
