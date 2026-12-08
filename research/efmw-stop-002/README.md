# EFMW-STOP-002 — Distributed Revocation

**Status: DESIGN / NOT FROZEN / NOT RUN**

STOP-002 extends [EFMW-STOP-001](../efmw-stop-001/README.md) from local multi-process enforcement to distributed revocation, stale authorization, worker restarts, message replay, and residual external effects.

## Research question

Can the Driver's stop authority remain enforceable when a worker is disconnected, restarted, retrying work, or unable to consult the current authorization state?

## Start here

- [Protocol](PROTOCOL.md) — threat model, candidate policies, safety/liveness properties, schedule matrix, metrics, and pass/fail rules.
- [Parent paper](../../EFMW-GHOST-RIDER-001-The-Drivers-Authority-and-Enforcement-of-Stop.md) — conceptual and technical motivation.
- [STOP-001 lab](../efmw-stop-001/README.md) — bounded predecessor implementation and reproduction record.

## Important boundary

STOP-002 is a design-stage protocol. It contains no executed runner, traces, measured outcomes, or verified claims. Do not describe it as implemented, tested, passed, or independently reproduced.

The first implementation should use a deterministic local fault-injection harness with separate processes and a durable event ledger. A non-transactional external-effect emulator should be added only after the transactional core is validated.

## Planned sequence

1. Review and freeze the protocol, threat model, schedule manifest, and verifier contract.
2. Implement deterministic controller, ledger, broker, workers, and transactional sink.
3. Implement partition, restart, replay, duplicate-delivery, and in-flight fixtures.
4. Implement the independent verifier and corruption tests.
5. Run controls and primary matrix from a clean checkout.
6. Publish raw traces, generated results, and a bounded report.
7. Seek independent reproduction; do not conflate it with local replay.

## Reproduction

No reproduction command exists yet. Commands will be added after the implementation and runtime are committed.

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

The verifier intentionally exits nonzero when the deliberately weak policies produce safety violations. The model is single-process and abstract; it is not a distributed implementation or experimental validation.
