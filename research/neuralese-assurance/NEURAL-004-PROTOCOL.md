# NEURAL-004 — Causal Intervention on Latent Representations

**Status:** Executable synthetic experiment; interpret results only for this controlled task.  
**Question:** Does an internal latent representation causally mediate a model's task performance, rather than merely correlate with its inputs or outputs?

## Design

A small feed-forward classifier learns six-bit parity. Its eight-dimensional bottleneck is the intervention target. The dataset is exhaustively enumerated, then deterministically split into training and test sets. Training, architecture, optimizer, and random seed are fixed in the runner.

## Interventions

1. **Intact:** normal forward pass.
2. **Zero latent:** replace every latent vector with zero.
3. **Batch permutation:** exchange latent vectors across examples.
4. **Single-coordinate ablation:** set one latent coordinate to zero at a time.
5. **Noise sweep:** add Gaussian noise at predeclared standard deviations.
6. **Sham control:** run the intact path twice and verify deterministic agreement.

## Primary measurements

- Test accuracy and loss under each condition.
- Prediction-flip rate relative to intact predictions.
- Mean absolute logit displacement from intact output.
- Coordinate-ablation effects, reported individually.

## Decision rules

- A latent pathway has a **causal task contribution in this synthetic model** if interventions on the bottleneck materially alter predictions or reduce test accuracy relative to intact inference.
- The sham control must reproduce the intact predictions.
- If the model does not reach the minimum intact accuracy threshold (0.90), the experiment is **UNRESOLVED** as a failed model setup.
- This experiment does not identify human cognition, establish semantic meaning of individual dimensions, or show that a language model reasons in its latent space.

## Reproducibility

Run: `python run_neural004.py --seed 41 --epochs 500 --output NEURAL-004-RESULTS.json`

The runner writes a machine-readable result file with configuration, metrics, and dispositions. Record exact runtime and source commit when reporting a run.
