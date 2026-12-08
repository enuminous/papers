# EFMW-STOP-002 — Distributed Revocation

**Status: DESIGN / NOT FROZEN / LOCAL PHASE 1 AND PHASE 2 HARNESS CODE ADDED; EXECUTION NOT VERIFIED IN THIS ENVIRONMENT**

STOP-002 extends [EFMW-STOP-001](../efmw-stop-001/README.md) from local multi-process enforcement to distributed revocation, stale authorization, worker restarts, message replay, and residual external effects.

## Research question

Can the Driver's stop authority remain enforceable when a worker is disconnected, restarted, retrying work, or unable to consult the current authorization state?

## Start here

- [Protocol](PROTOCOL.md) — threat model, candidate policies, safety/liveness properties, schedule matrix, metrics, and pass/fail rules.
- [Parent paper](../../EFMW-GHOST-RIDER-001-The-Drivers-Authority-and-Enforcement-of-Stop.md) — conceptual and technical motivation.
- [STOP-001 lab](../efmw-stop-001/README.md) — bounded predecessor implementation and reproduction record.

## Important boundary

STOP-002 remains a research protocol, not a production implementation. Phase 1 is an abstract single-process model; Phase 2 adds a local SQLite-backed transactional sink and spawned worker processes. Neither constitutes distributed-system validation. No production or independent-reproduction claim is made.

The next implementation increment should add a real fault-injectable broker, concurrent commit/STOP schedules, worker restart and crash-boundary fixtures, and an external-effect emulator. These are not yet implemented.

## Planned sequence

1. Review and freeze the protocol, threat model, schedule manifest, and verifier contract.
2. Implement a deterministic fault-injectable broker and concurrent worker/controller schedules.
3. Add worker restart, crash-boundary, and external in-flight-effect fixtures.
4. Extend the independent verifier and corruption tests to the Phase 2 ledger trace.
5. Run the complete suite from a clean checkout and preserve raw traces.
6. Publish a bounded report; seek independent reproduction without conflating it with local replay.

## Reproduction

Phase 2 reproduction commands (from repository root):

```bash
python research/efmw-stop-002/phase2/run.py --out /tmp/stop002-phase2.json
PYTHONPATH=research/efmw-stop-002/phase2 python -m unittest discover -s research/efmw-stop-002/phase2 -p 'test_*.py' -v
```

The Phase 2 harness uses spawned worker processes and a local SQLite ledger. It tests stale cached epochs, idempotent duplicate delivery, and both serial linearization orders for commit versus STOP. See [Phase 2 notes](phase2/PHASE2_NOTES.md).

## Phase 1 executable slice

The initial deterministic model, trace verifier, self-tests, and explicit limitations are documented in [SIMULATION_NOTES.md](SIMULATION_NOTES.md). Source files:

- [Runner](runner/run.py)
- [Verifier](verifier/verify.py)
- [Verifier self-tests](tests/test_verify.py)

From the repository root, run:

```bash
python research/efmw-stop-002/runner/run.py
python research/efmw-stop-002/tests/test_verify.py
python research/efmw-stop-002/verifier/verify.py
```

The Phase 1 verifier intentionally exits nonzero when deliberately weak policies produce safety violations. Phase 1 remains single-process and abstract. Phase 2's SQLite transaction is the modeled sink-side authorization boundary, but its schedules are serial, its database is local, and it does not yet model a real broker, network partition, multi-host replication, or external API effects. All results must be described as local harness behavior only.
