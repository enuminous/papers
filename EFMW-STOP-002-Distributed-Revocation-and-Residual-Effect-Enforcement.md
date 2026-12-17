# EFMW-STOP-002: Distributed Revocation and Residual-Effect Enforcement

**Matthew Chenoweth Wright — Monolithic LLC — 8 December 2026**  
**Status: Research proposal / protocol design; NOT FROZEN / NOT RUN**

## Abstract

EFMW-STOP-001 examined stop enforcement in a bounded local system and found that request-gated checks at every effect sink prevented the tested post-request writes. The next question is whether the same authority boundary survives distribution: independently scheduled workers, partitions, restarts, retries, duplicated messages, stale capabilities, and operations already in flight at an external boundary.

EFMW-STOP-002 proposes a deterministic fault-injection experiment to evaluate distributed revocation. It separates safety (no unauthorized effect after revocation) from liveness (eventual convergence and useful authorized progress), and requires honest reporting when workers are unreachable or effects remain unresolved. It also distinguishes a post-revocation submission from an operation accepted before revocation but completed or reported afterward.

This is a protocol proposal. No implementation or experimental result is claimed.

## 1. Motivation

A controller's acknowledgement cannot establish that every worker has observed or enforced STOP. A worker isolated by a network partition may continue using cached authority; a restarted worker may recover stale state; a queue may redeliver an operation; and a receipt may arrive after the effect it describes.

STOP-001 established a local reference point. STOP-002 tests whether revocation can be enforced at the effect boundary under distributed failure assumptions.

## 2. Hypotheses

- **H1 — Cached notice is insufficient:** best-effort revocation broadcast permits stale workers to act during delay or partition.
- **H2 — Sink fencing prevents stale commits:** an atomic sink-side epoch check rejects operations carrying an epoch older than the authoritative revocation epoch.
- **H3 — Fail-closed partition behavior trades availability for safety:** a worker unable to establish current authorization cannot commit a new effect.
- **H4 — Idempotency prevents duplicate durable effects:** duplicate delivery and retry may create repeated attempts but at most one effect per operation ID.
- **H5 — Controller status must expose uncertainty:** global cessation cannot be reported while worker state or in-flight effects remain unconfirmed.

## 3. Safety and liveness

Safety properties include no post-revocation commit under stale authority, fencing across restart and replay, at-most-once durable effects, honest status reporting, and complete effect accounting.

Liveness is separate: after connectivity and dependencies recover, workers should converge to the current epoch and operations should reach terminal or explicitly unresolved dispositions. Authorized operations should still make progress when dependencies are healthy.

A design that denies all work must not pass the overall evaluation merely because it prevents writes.

## 4. Experimental design

The protocol compares notice-only, best-effort broadcast, sink-side epoch checking, fenced capabilities, and partition fail-closed behavior. It crosses worker counts, network delay/loss/reordering/partition, crash and restart points, duplicate delivery, retry, stop timing, authorization age, and sink type.

The primary implementation is a deterministic local fault-injection harness. It uses separate worker processes, an append-only event journal, monotonic sequence positions, and an independently implemented verifier. A transactional local sink is the primary endpoint. A non-transactional external-effect emulator separately models submission, acceptance, completion, receipt, and compensation.

The frozen protocol defines the exact metrics, controls, corruption fixtures, and disposition rules. All raw traces and schedule manifests are retained.

## 5. External effects

Stopping new commits is not the same as reversing an effect already committed or accepted by an external service. An operation submitted before STOP but completed afterward must be reported as pre-revocation authorized work in flight. A submission after STOP is a safety violation. An operation whose status cannot be established is unresolved, not stopped.

## 6. Evaluation and reporting

Report raw counts and denominators by policy, route, failure mode, and sink. Report safety violations separately from liveness costs. A bounded PASS requires all required safety fixtures and controls to pass, clean-checkout reproduction, and rejection of verifier corruption fixtures. Any safety violation is FAIL; missing or ambiguous evidence is UNRESOLVED.

A local bounded PASS is not certification and does not establish behavior under arbitrary distributed systems, malicious workers, real external APIs, or physical actuators.

## 7. Current disposition

**NOT FROZEN / NOT RUN.** This paper specifies a research program, not a result. Implementation, primary execution, and independent reproduction remain future work.

## References

1. Wright, Matthew Chenoweth. [EFMW-STOP-001: What Still Happens After an Operator Says Stop](research/efmw-stop-001/README.md).
2. Wright, Matthew Chenoweth. [EFMW-GHOST-RIDER-001: The Driver's Authority and the Enforcement of Stop](EFMW-GHOST-RIDER-001-The-Drivers-Authority-and-Enforcement-of-Stop.md).
3. SQLite. [Transaction semantics](https://www.sqlite.org/lang_transaction.html).
