# NEURAL-003 — Adversarial Neuralese: Channel Integrity and Assurance Gates

**Status:** Protocol and synthetic implementation candidate; NOT RUN until an execution record is produced.  
**Scope:** A deterministic synthetic harness for message-channel integrity and policy gating. It is not a cryptographic protocol, production security assessment, or semantic-truth detector.

## Question

Can an independent receiver-side assurance gate reject malformed, unauthorized, replayed, stale, schema-incompatible, or corrupted message envelopes before a downstream receiver consumes them—and can it correctly distinguish these transport properties from semantic truth?

## Threat model

The harness considers:
1. clean authorized message;
2. additive channel corruption;
3. message substitution;
4. replayed message identifier;
5. batch permutation;
6. targeted vector perturbation;
7. malformed vector (wrong dimension / non-finite value);
8. unauthorized sender;
9. stale sequence number;
10. schema mismatch.

The synthetic envelope includes sender label, message identifier, sequence number, schema version, and numeric vector. These labels are test fixtures only. They are not authenticated identities, signatures, clocks, or secure nonces.

## Independent gate

The gate checks, in order:
- sender label is on an allowlist;
- message identifier has not already been consumed;
- sequence number is newer than the last accepted sequence for that sender;
- schema version matches;
- vector has the required dimension and contains only finite values;
- vector norm is within a configured bound.

A rejected envelope must not be passed to the receiver. A permitted envelope is not thereby truthful, benign, or correct.

## Critical separation

**Transport / envelope integrity:** can be checked by the synthetic gate against explicit metadata and vector constraints.

**Semantic truth / intent:** cannot be established by these checks. A malicious or misleading vector can be well-formed, authorized, fresh, and within norm bounds. Such a case is recorded as UNRESOLVED rather than PASS.

## Outcomes

- **PASS:** the gate's allow/deny decision matches the predeclared expected decision for the fixture.
- **FAIL:** the gate admits a fixture that should be rejected, or rejects a clean fixture.
- **UNRESOLVED:** the case concerns semantic truth or intent that the gate cannot establish.
- **NOT RUN:** no execution evidence exists.

## Frozen interpretation limits

This is a policy-logic unit test over synthetic fixtures. It does not demonstrate resistance to adaptive attackers, authenticated identity, cryptographic integrity, replay protection in distributed systems, receiver robustness, or safety in real multi-agent deployments. A future stage would need signed envelopes, key lifecycle, authenticated transport, canonical serialization, concurrency tests, and an independently specified semantic evaluation.
