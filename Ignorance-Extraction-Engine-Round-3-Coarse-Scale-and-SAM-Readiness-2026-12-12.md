# Ignorance Extraction Engine — Round 3: Coarse-Scale Adversarial Tests and SAM-EVAL Readiness

**Date:** 12 December 2026  
**Status:** finite-dimensional stress test PASS; SAM-EVAL confirmatory study NOT READY; no Yang–Mills continuum estimate established.

## 1. YM-COARSE-001: adversarial stress test

Round 2 established the Schur-complement identity
[
K_{\mathrm{eff}}=C-B^TA^{-1}B.
]
Round 3 turns the observation into a reproducible adversarial test.

### Construction

For 1,000 deterministic test cases (seed 20261212), dimensions cycle through
((p,q)=(1,1),(2,1),(2,2),(4,3),(8,4)). For each case:
- (R\) is sampled from a standard normal generator and (A=R^TR+I), so (A\succeq I).
- (B\) is sampled independently.
- (C=B^TA^{-1}B+\varepsilon I), with (arepsilon\in\{10^{-1},10^{-3},0,-10^{-3}\}), balanced at 250 cases per value.
- The script checks the eigenvalues of (A) and the Schur complement, and numerically verifies the minimized quadratic form against the Schur-complement expression.

### Results

| Target ε | Cases | Observed minimum Schur eigenvalue | Observed maximum |
|---:|---:|---:|---:|
| 0.1 | 250 | 0.1 | 0.1 |
| 0.001 | 250 | 0.001 | 0.001 |
| 0 | 250 | 0 | 0 |
| -0.001 | 250 | -0.001 | -0.001 |

Across all cases:
- Minimum fine-block eigenvalue: **1.0000000417**.
- Maximum fine-block eigenvalue: **39.9390367194**.
- Maximum absolute numerical error in the completion-of-the-square identity: **1.75 × 10⁻¹⁴**.
- All assertions passed.

The script is published at [`formal/YM_COARSE_001_SchurComplement_StressTest.py`](formal/YM_COARSE_001_SchurComplement_StressTest.py).

### Interpretation

The stress test makes the logical point hard to evade: a uniformly coercive fine block is compatible with an arbitrarily small, zero, or negative effective coarse block. The fine block's positivity is not enough. A valid argument must independently bound (C-B^TA^{-1}B) from below, with constants uniform in the relevant volume, cutoff, and coupling regime.

This is a finite-dimensional algebraic diagnostic. The matrices are deliberately constructed to control the Schur complement; they are not sampled from a Yang–Mills measure, lattice action, or gauge-field ensemble. No physical or continuum conclusion follows.

## 2. SAM-EVAL-001 / EFMW-INT-001: readiness audit

I reopened the actual 300-pipeline protocol and the 60-item pilot documentation.

### What is established

The 60-item pilot is a frozen **construction** corpus: 30 synthetic positive items, 30 clean items, 30 matched pairs. Its label key is public. Its own README says this corpus is unsuitable as a blind holdout and that no audit-arm comparison was run.

The 300-item protocol remains explicitly **DRAFT / NOT FROZEN / NO CONFIRMATORY RUN**. It specifies 150 defect-positive and 150 clean pipelines, seven defect families, four arms, paired scoring, and separate treatment of UNRESOLVED. It also explicitly requires an independent custodian and independent adjudication, neither of which is asserted to exist.

### Blocking decisions—not values to invent after seeing outcomes

The protocol leaves the following unresolved:
1. The primary clean-case endpoint is called false-discovery reduction, but the text correctly notes that its defined denominator is a false-alarm proportion, not classical FDR.
2. Minimum acceptable improvement δ_min is unset.
3. Required defect recall floor r_min is unset.
4. Minimum resolved fraction / abstention constraint is unset.
5. Alpha, multiplicity handling, paired inference procedure, and baseline selection rule are not fully frozen.
6. Confidence is required, but its target event and scoring treatment must be finalized.
7. Independent custodian, independent ground-truth adjudicators, signed corpus freeze, and arm implementation freeze are absent.

I have not selected numeric thresholds or pretended the benchmark is preregistered. Choosing them after inspecting pilot performance would contaminate the confirmatory design.

### Recommended resolution sequence

- Appoint a custodian independent of the system authors and arm operators.
- Have adjudicators verify each one-defect / clean label without access to arm outputs.
- Resolve endpoint terminology and choose the paired analysis plan before generating or opening the new holdout.
- Select δ_min, r_min, minimum resolved fraction, alpha and multiplicity handling from the intended practical use and a prospective power analysis—not from the 60-item pilot.
- Freeze prompts, model versions, tools, budgets, retry policy, output schema and scorer.
- Generate a new 300-item corpus, seal labels, hash the package, and record the preregistration before any confirmatory arm sees it.

**Status: NOT READY / UNRESOLVED.** No synthetic benchmark result is claimed in this round. The 60-item corpus remains a construction/interface pilot only.

## 3. MRPE-Q001 replay status

The Round 2 record-level audit remains valid. A fresh execution of the exact committed Node `run.mjs` and comparison against frozen `results.json` has **not** been completed. The next replay requires a Node-capable environment with the exact source and JSON files; record-level validation is not a substitute.

## 4. Round 3 disposition

| Track | Status |
|---|---|
| YM-COARSE-001 Schur-complement adversarial family | **PASS** — 1,000/1,000 numerical checks |
| YM-COARSE-001 gauge-theoretic coarse estimate | **UNRESOLVED** |
| SAM-EVAL-001 confirmatory benchmark | **NOT READY / UNRESOLVED** |
| MRPE-Q001 exact fresh Node replay | **NOT RUN** |
| Yang–Mills continuum mass gap | **UNRESOLVED** |

**Next round:** formalize the block-matrix lemma as a standalone theorem with explicit hypotheses; continue the SAM-EVAL custody/preregistration work without opening a confirmatory run; and obtain a Node-capable replay of MRPE-Q001 before making any stronger reproducibility claim.
