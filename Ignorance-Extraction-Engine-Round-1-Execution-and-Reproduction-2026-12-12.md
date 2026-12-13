# Ignorance Extraction Engine — Round 1 Execution and Reproduction Report

**Date:** 12 December 2026  
**Status:** Two bounded replays completed; one formal status check completed; broader programme remains in progress.  
**Scope:** Yang–Mills finite-volume SU(2) defect Hessian; ORION-MMP-003 explicit-input experiment; Yang–Mills official status check.

## Executive summary

Round 1 moved from inventory to execution. Two existing computational claims were re-run from the current repository source:

1. The YM-005 finite-volume SU(2) Hessian diagnostic was executed for L=3,4,5. All reported inertia counts and eigenvalue extrema reproduced to the displayed precision.
2. The ORION-MMP-003 deterministic experiment was re-executed from the retrieved JavaScript source in a clean JavaScript execution context. It completed 114,236 assertions with zero failures, covering 2,040 exhaustive targets, 87,360 full CNF valuation checks, and 108 larger seeded instances through n=4096.
3. GitHub Actions for the ORION-MMP-003 source commit reports both the Lean verification workflow and the ORION access-cost replay workflow completed successfully.

These are bounded reproduction results. They do not prove a Yang–Mills mass gap, solve P vs NP, establish physical hardware advantage, or constitute independent external replication.

## 1. YM-005 finite-volume Hessian reproduction

**Source script:** [formal/YM005_SU2_DefectRefinement.py](https://github.com/enuminous/papers/blob/main/formal/YM005_SU2_DefectRefinement.py)  
**Retrieved blob SHA:** `c4d6710921a798effc38f87956d916c55c642275`  
**Method:** NumPy double-precision symmetric eigensolve; sign tolerance (10^{-8}).

The script constructs the periodic cubic spatial complex, discrete curl matrix (B), central-defect plaquette signs (z_p), and Hessian
[
H_S=-2B^{mathsf T}operatorname{diag}(z_p)B.
]

### Reproduced output

| L | Links | Plaquettes | Negative | Zero | Positive | Largest negative | Smallest positive |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 81 | 81 | 49 | 29 | 3 | -0.3909768454 | 0.8212136004 |
| 4 | 192 | 192 | 123 | 66 | 3 | -0.7918891351 | 1.4137234152 |
| 5 | 375 | 375 | 245 | 127 | 3 | -0.8788097116 | 1.5390480174 |

The kernel formula check (N_0=L^3+2) passes at all three sizes. The one-link quadratic form (x^{mathsf T}H_Sx) equals (+8) in the script's unit-coordinate normalization at all three sizes. This is consistent with the analytic source convention (S''(0)=+4|X|^2) when (|X|^2=2).

**Disposition: REPRODUCED NUMERICAL DIAGNOSTIC.** The table is confirmed as a computation of this finite-dimensional Hessian. It remains a finite spatial slice and a particular defect configuration. It does not prove a nonlinear flow theorem, a Wilson-measure suppression estimate, a continuum limit, or a physical spectral gap. The eigenvalues are not particle masses.

## 2. ORION-MMP-003 experiment reproduction

**Source:** [ORION-MMP-003-evidence/run.mjs](https://github.com/enuminous/papers/blob/main/ORION-MMP-003-evidence/run.mjs)  
**Retrieved blob SHA:** `59a6e266583821e9c4998cf6df3a93bc298159d4`  
**Execution:** Exact retrieved experiment logic re-executed in a JavaScript runtime; no edits to the algorithm.

### Reproduction totals

| Measurement | Result |
|---|---:|
| Assertions/checks | 114,236 |
| Failures | 0 |
| Exhaustive targets | 2,040 |
| Membership-oracle calls across three public charts | 2,100,156 |
| Full CNF valuation checks | 87,360 |
| CNF assignments checked | 18,424 |
| Larger seeded targets | 108 |
| Largest n | 4,096 |

The three query-order variants each reproduced the exact worst-case (2^n-1) membership-query bound and the expected aggregate query count for the enumerated targets. For explicit-input CNF, unit propagation recovered the unique witness across the tested corpus. The larger seeded cases preserved the reported linear counts:
- clauses: (4n-6);
- indexed literals: (12n-22);
- inverse Boolean gates: (2(n-2));
- coordinate residual reads: (n).

At (n=4096), the maximum observed unit-propagation inspections across 12 seeded/special cases was 98,255, below the script's stated (9(4n-6)) bound.

### CI check

The source commit `2dec2d500e216e221ae8091f9b49879a837ecc88` has two associated GitHub Actions runs:
- **Lean verification:** completed, conclusion success.
- **ORION MMP-003 access-cost replay:** completed, conclusion success.

This confirms the workflow status for that commit, not independent mathematical review of every interpretation in the paper.

**Disposition: REPRODUCED BOUNDED EXPERIMENT.** The experiment demonstrates a distinction between a deliberately restricted one-bit membership-oracle interface and richer explicit-input access for this triangular bijection family. It is a negative control for a stronger hardness thesis. It does not establish a lower bound for general SAT, a universal representation theorem, quantum advantage, or P vs NP.

## 3. Yang–Mills status and scope control

The Clay Mathematics Institute's Yang–Mills page currently labels the problem **Unsolved** and states that no proof of the mass-gap property is known:
https://www.claymath.org/millennium/yang-mills-the-maths-gap/

The current YM-005 conditional bridge must therefore remain described as a conditional implication whose required uniform weak-coupling hypothesis and nontriviality conditions have not been proved in this research series. The finite-volume Hessian reproduction does not close those gaps.

The CMI's 4 December 2026 Millennium update discusses the Riemann-hypothesis announcement and its evaluation process; it is not a Yang–Mills mass-gap result:
https://www.claymath.org/news/millennium-prize-problems-update/

## 4. Round 1 disposition ledger

| Front | Work executed | Status | Remaining decisive gap |
|---|---|---|---|
| F1 Missing lemmas | Rechecked YM local Hessian evidence | PARTIAL | Full dependency graph and proof-source audit |
| F2 Theorem connections | No new bridge claimed | NOT STARTED THIS ROUND | Explicit maps and formal equivalence proofs |
| F3 Physics obstructions | YM Hessian L=3,4,5 replay | REPRODUCED FINITE-VOLUME DIAGNOSTIC | Nonlinear flow and uniform Wilson-measure estimates |
| F4 Complexity | ORION-MMP-003 replay and CI check | REPRODUCED BOUNDED RESULT | General lower-bound research remains open |
| F5 Anomalies | No new physical anomaly validated | NOT STARTED THIS ROUND | Provenance and independent-data register |
| F6 Formalization | Existing Lean CI success observed for ORION commit | PARTIAL | Inspect theorem statements, axioms, imports and exact project targets |
| F7 Cognition | No new human or cognitive benchmark run | NOT STARTED THIS ROUND | Preregistered controlled evaluation |
| F8 Negative knowledge | ORION hardness overreach boundary reaffirmed | PARTIAL | Structured failure/counterexample database |

## 5. Next round: highest-value actions

1. **YM-COARSE-001:** derive and test a minimal coarse-scale spectral criterion that is not implied by fine-fibre coercivity alone; seek exact counterexamples before proposing a theorem.
2. **MRPE-Q001:** reproduce the full saved simulation corpus using the exact committed `run.mjs` and `verify.mjs`, then compare generated JSON with the frozen `results.json`. No QPU or hardware claim is authorized by this step.
3. **SAM-EVAL-001:** formalize the signed-memory comparator and construct a blinded synthetic benchmark with matched EWMA baselines, preregistered outcomes and a clean held-out set.
4. **F6 formal audit:** inspect the precise Lean theorem statements and axiom/placeholder dependencies before promoting any formal CI pass into a mathematical claim.

## 6. Limits

The JavaScript re-execution was a fresh runtime replay of the retrieved source, but not a separate implementation by an independent researcher. The NumPy calculation uses the same published algorithm, not an independent derivation of the model. CI success is recorded only for the named source commit and workflows. The MRPE-Q001 full simulation was not rerun in this round.

**Conclusion:** Round 1 converts two existing computational claims from “reported in the papers” to “reproduced from the current source in this execution,” within their narrow stated scopes. The strongest outcome is improved evidence quality, not a new Millennium-problem solution.
