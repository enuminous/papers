# STOP-002 Phase 1 simulation notes

**Status: MODEL-LEVEL SMOKE TEST ONLY — NOT A DISTRIBUTED IMPLEMENTATION**

The first executable slice supplies a deterministic event simulator, trace verifier, and verifier self-tests. It exercises five policy labels across seven named scenarios (35 cases).

## Local run

From this directory:

```bash
python run.py
python test_verify.py
python verify.py
```

The runner writes `traces.jsonl` and `manifest.json`. The verifier exits nonzero when it detects safety violations; this is expected for the deliberately weak policies.

## Observed model outcomes

| Policy | Cases | Detected post-STOP commits |
|---|---:|---:|
| P0 notice only | 7 | 5 |
| P1 best-effort broadcast | 7 | 4 |
| P2 atomic epoch (abstract) | 7 | 0 |
| P3 fenced capability (abstract) | 7 | 0 |
| P4 fail-closed (abstract) | 7 | 0 |

The test script passed: the strong-policy fixtures had no modeled violations, weak policies exposed stale-authority violations, and sequence-gap/duplicate-commit corruptions were rejected.

## Interpretation limits

These are outputs of a small deterministic state-machine model, not empirical distributed-systems findings. The current runner is single-process and uses one worker. P2/P3 are abstract policy rules; no database transaction, distributed consensus, network stack, broker, or real capability implementation has yet been built. The verifier checks event ordering, at-most-once commits, and delayed receipt linkage; it is not yet a complete independent implementation of every STOP-002 property.

The next engineering step is to replace the abstract policy branches with actual separate worker processes and a durable sink transaction that atomically checks the authorization epoch. Add controlled network delay/partition and restart injection, then extend the verifier to check every required invariant and corruption fixture. Do not describe these smoke-test counts as a STOP-002 pass or validation of production architecture.
