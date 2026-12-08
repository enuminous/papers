# EFMW-STOP-002 — Phase 2 multi-process harness

**Status: LOCAL HARNESS / NOT A DISTRIBUTED-SYSTEM VALIDATION / NOT FROZEN**

## What is implemented

- Separate spawned worker processes receive cached authorization epochs.
- SQLite acts as a durable local authority ledger and effect sink.
- The sink performs epoch/active-state validation and effect insertion within one
  `BEGIN IMMEDIATE` transaction. This is the modeled linearization point.
- Idempotency keys are enforced by a primary-key constraint at the sink.
- STOP advances the authority epoch and marks the authority inactive in a
  transaction.
- The harness records ordered ledger events and resulting effects.

## Scenarios

1. **Stale worker after STOP:** worker retains the old epoch and attempts a
   commit after revocation. Expected: REJECTED; no effect row.
2. **Duplicate delivery:** same idempotency key is submitted twice by separate
   worker processes. Expected: one committed effect; retry rejected.
3. **Commit before STOP:** effect transaction linearizes first. Expected:
   COMMITTED; later STOP does not retroactively erase the effect.
4. **STOP before commit:** revocation transaction linearizes first. Expected:
   REJECTED; no effect row.

## Reproduction

From repository root:

```sh
python research/efmw-stop-002/phase2/run.py --out /tmp/stop002-phase2.json
python -m unittest discover -s research/efmw-stop-002/phase2 -p 'test_*.py' -v
```

The test file adjusts imports for direct discovery by adding its directory to
Python's import path only if run via the documented command? **Correction:** use
the following command, which supplies the phase directory explicitly:

```sh
PYTHONPATH=research/efmw-stop-002/phase2 python -m unittest discover -s research/efmw-stop-002/phase2 -p 'test_*.py' -v
```

## Interpretation

A passing result supports only this claim: in this local SQLite-backed harness,
the sink-side transaction rejects a worker whose cached epoch predates STOP,
and the idempotency constraint prevents a duplicate effect row. It does not
establish behavior across hosts, network partitions, independently replicated
databases, external APIs, non-transactional side effects, process crashes at
every instruction boundary, or production authorization services.

The commit/STOP race is tested in both serial linearization orders, not as a
probabilistic concurrent stress test. The worker process is isolated, but the
database remains a shared local SQLite file. Message broker delivery, dropped
acknowledgements, clock behavior, and cross-region replication are not modeled.

A pre-STOP operation accepted by an external system may complete or report after
STOP. Such completion is a residual in-flight effect, not evidence that a new
post-STOP submission was authorized. This harness has no external effect system
and makes no claim about cancellation or global cessation.
