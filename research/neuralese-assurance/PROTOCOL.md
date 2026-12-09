# NEURAL-001 — Continuous Emergent Referential Communication

**Protocol version:** 0.1-draft  
**Date:** 2026-12-09  
**Status:** DRAFT / NOT FROZEN / NOT RUN

## 1. Objective

Test whether a sender and receiver trained jointly on a simple referential task can establish a continuous communication channel that carries information about a target object and causally improves receiver decisions, including on held-out combinations of known attributes.

## 2. Task

Each object is a binary feature vector of length six. The sender observes only the target object and emits an eight-dimensional continuous message. The receiver observes four candidate objects and the message, and selects one candidate. The target index is randomized. The agents share no explicit symbolic vocabulary or message labels.

Training excludes objects with exactly three active attributes. Evaluation reports both seen-combination and held-out-combination performance. The test distribution is generated separately from training and is never used for optimization.

## 3. Model

- Sender: multilayer perceptron, six input features, eight continuous outputs.
- Receiver: shared candidate-scoring multilayer perceptron over candidate features concatenated with the sender message.
- Objective: cross-entropy over the four candidate scores.
- Optimizer: Adam; fixed training budget and deterministic seeds.
- Communication channel: optional additive Gaussian noise at evaluation.

The first version is a minimal proof-of-method environment. It is not a model of human language or a frontier LLM's hidden reasoning.

## 4. Conditions

For each trained seed, evaluate:

1. intact message channel;
2. zero-message intervention;
3. batch-permuted messages (break sender-target correspondence);
4. Gaussian-noise sweep (standard deviations 0.1, 0.25, 0.5, 1.0).

The same trained receiver and candidate sets are used across conditions. No retraining occurs between interventions.

## 5. Outcomes

Primary outcome: target-selection accuracy.

Secondary outcomes:
- train-distribution accuracy;
- held-out-combination accuracy;
- accuracy under each intervention;
- accuracy versus noise level;
- per-seed variation.

A linear attribute probe may be added in a later frozen version. Probe results are descriptive and must not be called explanations or causal evidence.

## 6. Falsification and interpretation

The channel has demonstrated task-relevant causal influence only if intact-channel performance exceeds both zero-message and permuted-message controls on the same evaluation cases. A strong train score with poor held-out accuracy is evidence against compositional generalization.

Noise sensitivity is measured rather than assumed. A lack of degradation at low noise is not a failure; the noise range may simply be below the learned channel's tolerance.

No universal numeric pass threshold is frozen in this draft. A confirmatory version must set a minimum effect size, confidence interval procedure, seed count, and stopping rule before execution.

## 7. Threats to validity

- A small binary-feature task may favor simple coding strategies.
- Joint training can exploit idiosyncratic sender-receiver conventions.
- The receiver may learn shortcuts from candidate-set construction.
- Held-out combinations test a narrow form of generalization, not open-world semantics.
- Linear decodability does not establish causal use.
- Synthetic success does not establish safety or interpretability of deployed models.

## 8. Evidence custody

Every run should preserve:
- exact source commit;
- Python and dependency versions;
- command line and random seeds;
- model initialization and optimizer settings;
- per-seed metrics and raw logs;
- SHA-256 hashes of source and result files.

Missing or unreproducible artifacts must be recorded as UNRESOLVED. The experiment must not be described as run until execution artifacts exist.
