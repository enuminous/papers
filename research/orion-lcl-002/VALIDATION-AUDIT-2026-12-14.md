# ORION-LCL-002 — Validation Audit

**Audit date:** 14 December 2026  
**Scope:** Published protocol, Python runner, and result JSON.  
**Classification:** Deterministic synthetic-fixture audit only. No deployed-system, human-subject, or production-storage test was performed.

## Executive result

The three published artifacts were retrieved successfully from `enuminous/papers`. The runner's stated baseline values and sensitivity pattern are internally consistent with its deterministic rules. A separate validation pass executed 15 checks: 13 behavioral/syntax checks passed; two checks identified limitations rather than passing capabilities (the seed is unused, and empty-input handling is absent).

This is a validation of the fixture's implementation and arithmetic, not evidence that a real ORION system improves memory, cognition, or resilience.

## Checks performed

| Check | Result | What it establishes |
|---|---|---|
| Python syntax compilation | PASS | Runner syntax is valid |
| Four arm names accepted | PASS | All declared arms dispatch |
| Unknown arm rejected | PASS | Invalid arm names raise `ValueError` |
| Internal-only hit rate | PASS | Exactly 60/240 answers are returned |
| Archive baseline | PASS | Exactly 80/240 are correct under the 2/3 contamination fixture |
| Contextual arm | PASS | Fixture returns the constructed current value and sets provenance/source-context flags |
| Distributed primary arm | PASS | Fixture returns the constructed current value |
| Distributed outage arithmetic | PASS | The programmed outage leaves 192/240 answers |
| Outage missingness pattern | PASS | Every fifth fact is omitted when primary_backend=False |
| Contamination sensitivity | PASS | Accuracy is 100, 75, 50, 25, 0% at 0, 25, 50, 75, 100% contamination |
| Hand-calculated summary | PASS | Summary metrics match a two-row reference case |
| No fabricated answer on outage omissions | PASS | Missing answers remain missing |
| Fixed cost proxy | PASS | Cost is constant per arm and task |
| Seed usage | FINDING | `SEED` is declared but no random generator or sampling uses it |
| Empty-input handling | FINDING | `summarize([])` divides by zero; no guard exists |

The published baseline table was independently checked against the runner's rule definitions. The result JSON is consistent with those definitions.

## Material limitations and untested claims

1. **No real retrieval implementations.** The four arms are branches of one deterministic function, not competing archive/search/vector/graph systems.
2. **Provenance is stipulated, not verified.** Contextual and distributed arms return `provenance=True` by construction. There is no signed source chain, hash validation, authority policy, or provenance tampering test.
3. **No actual mirror.** The outage branch uses `i % 5` to suppress 20% of answers. It does not read a second store, test replica independence, measure recovery time, or model correlated failure.
4. **No corruption or partition testing.** No byte corruption, partial writes, stale replicas, split-brain conflict, replay, deletion, or network partition is injected.
5. **No correction/revocation lifecycle.** There is no implementation of supersession, revocation, correction propagation, tombstones, or stale-cache invalidation.
6. **No adversarial retrieval test.** No prompt injection, malicious metadata, forged authority, poisoned ranking, duplicate conflict, or source spoofing is tested.
7. **No access-control or privacy test.** Authentication, authorization, tenant isolation, encryption, export, deletion, and audit-log confidentiality are outside this runner.
8. **No real costs or cognition.** Cost values are arbitrary constants. Latency, storage, energy, human workload, comprehension, delayed recall, and long-term retention are unmeasured.
9. **No statistical inference.** The 240 records are deterministic fixtures, not independent observations; the seed has no operational role.
10. **No open-ended reasoning.** The benchmark tests exact-value lookup only.

## Interpretation

The synthetic fixture supports a narrow software statement: under the programmed rules, selecting the constructed current value avoids the planted stale-value trap, while a keyword archive that selects the stale decoy degrades with contamination. The distributed branch's 80% outage result is simply its programmed missing-answer rule.

It does **not** establish that contextual retrieval or distributed memory outperforms real alternatives, nor that replication itself improves accuracy. A genuine comparison requires implemented competing systems, independently held-out questions, a frozen corpus, source-level provenance validation, actual replica stores, fault injection, and blinded scoring.

## Recommended next engineering test

Build ORION-LCL-003 as a software benchmark with:
- a frozen corpus containing authoritative, stale, duplicate, contradictory, and malicious records;
- actual keyword/BM25, contextual/reranked, and provenance-aware retrieval implementations;
- source IDs, timestamps, signatures or hashes, authority and supersession rules;
- two independently persisted replicas with measurable failover and recovery;
- correction, revocation, tombstone, stale-cache, corruption, partition, and conflict tests;
- deterministic held-out query sets and scoring rules frozen before evaluation;
- measured latency, resource use, coverage, exactness, abstention, and provenance-chain validity.

Human workload and delayed-retention studies should remain a separate later protocol, with consent and privacy review.
