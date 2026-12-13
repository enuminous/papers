# Ignorance Extraction Engine — Round 6: Scalar Positivity Criterion and Lean CI Repair

**Date:** 12 December 2026  
**Status:** scalar positivity equivalence added; an initial Lean CI failure was diagnosed and repaired in source; final CI for the repaired commit is pending at publication.

## 1. Round 5 verification failure was real and recorded

The first CI attempts did not pass. Inspection of the exact job log for run 49043928872 showed that `YMCoarse001.lean` failed at the scalar coefficient identity. After `field_simp`, Lean retained the commutativity goal (c a = a c). The proof had omitted a final ring-normalization step.

This is a source-level proof failure, not a mathematical counterexample. It is preserved in the CI history and was not reported as a pass.

The proof was repaired by following field simplification with ring normalization. The same repair was applied in the updated source.

## 2. New theorem: exact positivity criterion for the scalar block form

The module `formal/efmw-local-repair/YMCoarse001.lean` now also states and proves:

For (a>0),
[
orall x,y\in\mathbb R,\quad
0\le ax^2+2bxy+cy^2
\quad\Longleftrightarrow\quad
0\le c-\frac{b^2}{a}.
]

This is the complete positive-semidefinite criterion for the real symmetric (2\times2) quadratic form
[
\begin{pmatrix}a&b\\b&c\end{pmatrix}
]
under the strictly positive leading coefficient hypothesis.

The forward implication evaluates the quadratic form at (x=-b/a, y=1), isolating the Schur complement. The reverse implication uses the completed-square identity and nonnegativity of both terms.

This is stronger than the Round 5 scalar identity: it formalizes the exact logical equivalence, not merely the algebraic expansion.

## 3. Verification status and source history

- Initial Lean build run 49043928872: **FAIL**. The log identifies the missing commutativity normalization in `scalar_schur_coefficient`.
- Corrective source commit: `4ef22eb726d231880428a0c1d6bb950ed5c9280a`.
- CI run for the corrective commit: [49044054613](https://github.com/enuminous/papers/actions/runs/49044054613).
- At publication, the run had been queued/in progress; the new theorem is therefore **NOT YET CI-VERIFIED**.
- No full matrix theorem is claimed.

## 4. What is and is not established

| Item | Status |
|---|---|
| Scalar completion identity | **Lean source present** |
| Scalar residual coefficient identity | **Proof repaired; final CI pending** |
| Scalar (2\times2) positivity iff Schur complement nonnegative | **Lean source present; final CI pending** |
| Full finite-dimensional matrix Schur theorem | **NOT FORMALIZED** |
| Uniform coarse-scale Yang–Mills estimate | **UNRESOLVED** |
| Yang–Mills continuum mass gap | **UNRESOLVED** |

## 5. Mathematical interpretation

For a scalar fine block (a>0), the coarse residual coefficient is exactly (c-b^2/a). Thus the coarse positivity requirement is equivalent to a quantitative coupling condition (b^2\le ac).

The result makes the obstruction explicit: (a>0) alone is insufficient. A separate relation between the coarse coefficient and the coupling is required.

This is finite-dimensional real algebra. It does not supply a uniform bound for a gauge-theoretic effective action, control renormalization, prove nontriviality of a continuum limit, or establish a Yang–Mills mass gap.

## 6. Next round

1. Confirm CI for corrective commit 4ef22eb and repair any remaining failures before promoting the scalar results to VERIFIED.
2. Formalize the genuine (n\times n) matrix Schur identity using the pinned Mathlib APIs.
3. Prove the corresponding PSD equivalence for a symmetric block matrix with (A\succ0).
4. Derive and formally prove the operator-norm sufficient estimate, with every norm and positivity assumption explicit.
5. Keep the physical Yang–Mills bridge as a separate unresolved obligation.

**Round 6 bottom line:** the scalar result now includes the exact positivity equivalence and the previous CI defect has been corrected in source. The final corrected CI run is still pending; no verification upgrade is claimed until it completes.
