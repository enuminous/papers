# NN-003 Computational Pilot: Synthetic Calibration

**Date:** 12 December 2026  
**Status:** COMPUTATIONAL PILOT COMPLETE — SYNTHETIC DATA ONLY  
**Parent protocol:** NN-003, *Cross-Scale Resilience Signature*

## Abstract

This pilot tests whether a normalized response-surface comparison can distinguish a shared response function from domain-specific functions under controlled synthetic conditions. No nuclear or neural measurements were used. The simulation cannot establish a biological, nuclear, or physical correspondence.

For each synthetic observation, normalized dose (u\sim U(0,3)), normalized time \(\tau\sim U(0,2)\), and binary retention \(Y\) were generated from a logistic response surface:
\[
P(Y=1)=\operatorname{logit}^{-1}(\beta_{0d}+\beta_{1d}u+\beta_{2d}\tau+\beta_{3d}u\tau).
\]
Under the shared-function condition, both domains used coefficients \((2.20,-1.05,-0.45,-0.18)\). Under one heterogeneous alternative, domain 0 retained those coefficients and domain 1 used \((2.00,-0.55,-0.85,-0.05)\).

## Method

The restricted logistic model pooled domains and estimated four coefficients. The unrestricted model added four domain interactions, allowing domain-specific intercept, dose slope, time slope, and dose-by-time interaction. A likelihood-ratio statistic was compared with \(\chi^2_4\) at \(\alpha=0.05\). Maximum-likelihood fits used Newton/IRLS. NumPy pseudorandom seed: **20261212**.

This test concerns coefficient equality within the selected logistic family. It does not establish equivalence, validate the family, or test arbitrary shared curve forms.

## Results

| Condition | N per domain | Replicates | Rejection rate |
|---|---:|---:|---:|
| Shared coefficients (null) | 250 | 1,000 | 0.055 |
| Heterogeneous coefficients | 250 | 1,000 | 0.765 |
| Heterogeneous coefficients | 500 | 500 | 0.978 |

Approximate Monte Carlo standard errors: 0.007, 0.013, and 0.006, respectively.

The null rejection rate was close to nominal in this synthetic setting. Detection of the selected heterogeneous alternative improved with sample size. These figures are not empirical sample-size recommendations: real studies may have clustering, repeated measures, measurement error, censoring, missingness, overdispersion, and unequal sampling.

## Interpretation and limitations

**Computational pilot: PASS, narrowly.** The selected test behaved plausibly for this selected data-generating process and alternative.

The pilot does not establish that nuclear and neural systems share normalized resilience signatures; that normalization is justified; that logistic curves suit either domain; or that a shared mechanism or ontology exists.

Before empirical work, NN-003 needs domain-specific measurement models, normalization sensitivity analysis, competing curve-family checks, a practical equivalence margin (non-significance is not equivalence), power analysis across a grid of alternatives and noise conditions, and independent nuclear, neuroscience, and statistical review.

## Decision

**NN-003 empirical hypothesis: UNTESTED.** No nuclear or neural observations were collected. No empirical cross-scale signature, shared mechanism, or neutron–neuron correspondence has been demonstrated.

## Provenance

All observations are synthetic and generated for this computational methods pilot. Do not represent these results as empirical nuclear, neuroscience, or cross-domain findings.
