# NEURAL-002 — Independent Protocol Transfer and Compositional Generalization

**Protocol version:** 0.1-draft  
**Date:** 2026-12-09  
**Status:** DRAFT / NOT FROZEN / NOT RUN

## 1. Objective

Determine whether continuous sender–receiver protocols learned independently are interoperable, whether within-pair performance generalizes to held-out feature combinations, and whether any apparent cross-pair transfer is attributable to shared task structure rather than accidental compatibility.

NEURAL-001 studied one jointly trained pair. NEURAL-002 changes the unit of analysis: multiple sender–receiver pairs are trained independently, with separate random initializations and optimizer trajectories.

## 2. Core design

- Six binary object attributes.
- Four candidates per referential trial.
- Sender emits an eight-dimensional continuous vector.
- Receiver scores candidates using their features and the message.
- Training excludes objects with exactly three active attributes.
- Test evaluates both seen-combination and held-out-combination target pools.
- Train four independent sender–receiver pairs by default.
- Freeze all trained weights before transfer tests.

For each pair i, evaluate:
1. sender i → receiver i (matched);
2. sender i → receiver j for every i ≠ j (cross-pair);
3. receiver j with zero messages;
4. receiver j with batch-permuted messages.

Cross-pair evaluation must use identical target/candidate trials across senders to enable paired comparisons.

## 3. Primary outcomes

- Matched-pair held-out accuracy.
- Cross-pair held-out accuracy matrix.
- Matched-minus-cross-pair accuracy.
- Matched-minus-zero and matched-minus-permuted differences.
- Between-pair and between-seed variation.

Secondary outcomes:
- Seen-combination accuracy.
- Noise robustness.
- Message norm and covariance summaries.
- Linear probe decodability, only as descriptive diagnostics.

## 4. Hypotheses

- **H1:** Independently trained matched pairs achieve above-chance held-out accuracy.
- **H2:** Cross-pair compatibility is lower than matched-pair compatibility if learned codes are pair-specific.
- **H3:** Some cross-pair compatibility may emerge from shared inductive biases, but it must be measured rather than assumed.
- **H4:** Zero-message and permuted-message controls reduce performance relative to matched communication.
- **H5:** High matched-pair accuracy does not imply a shared universal protocol.

## 5. Interpretation rules

A successful matched pair demonstrates pair-specific communication, not interoperability.

A successful cross-pair cell demonstrates transfer for that sender/receiver combination under this task distribution. It does not establish general-purpose shared semantics.

If cross-pair accuracy is low, that is not a model failure by itself. It is evidence that independently learned protocols are not automatically interoperable.

If all pairs perform well with zero messages, the task may contain a shortcut or leakage and the communication claim is not supported.

## 6. Controls and freeze requirements

Before confirmatory execution, freeze:
- number of independent pairs and seeds;
- training steps, batch size, architecture and optimizer;
- object split and trial-generation seed;
- number of evaluation batches;
- minimum meaningful matched-vs-control and matched-vs-cross effect;
- confidence interval and multiple-comparison procedure;
- stopping rule.

Do not select favorable pairs or seeds. Publish the full cross-pair matrix.

## 7. Assurance extension

NEURAL-002 establishes the baseline transfer matrix. NEURAL-003 will introduce adversarially altered messages. NEURAL-004 will test causal interventions on internal representations. NEURAL-005 will test authority revocation and channel shutdown.

No model may certify its own protocol as safe. The evaluator must be independent of the sender and receiver training process.

## 8. Evidence status

This is a draft protocol. No NEURAL-002 execution or result is claimed until the executable run, full output matrix, environment, seeds, and source hash are preserved.
