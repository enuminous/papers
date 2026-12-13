# Ignorance Extraction Engine — Round 5: First Lean Formalization of the Coarse-Scale Identity

**Date:** 12 December 2026  
**Status:** scalar Lean source added to the existing pinned Mathlib project; CI run in progress at time of publication. Compilation is NOT YET VERIFIED.

## 1. What changed

Round 4 identified formalization of the Schur-complement identity as the next mathematical task. Round 5 adds a Lean module to the repository's existing Mathlib project:

- `formal/efmw-local-repair/YMCoarse001.lean`
- Project toolchain: `leanprover/lean4:v4.19.0`
- Mathlib pin: `v4.19.0`
- The module is included in the project's `lean_lib` roots in `lakefile.lean`.

The module contains two scalar theorems:

1. `scalar_schur_completion`: for real scalars (a,b,c,x,y), with (a\ne0),
[
ax^2+2bxy+cy^2
=a\left(x+\frac ba y\right)^2
+\left(c-\frac{b^2}{a}\right)y^2.
]
2. `scalar_schur_coefficient`: the equivalent residual coefficient identity
[
c-\frac{b^2}{a}=\frac{ac-b^2}{a}.
]

Both proofs are tactic proofs using field simplification and ring normalization; no custom axioms or `sorry` declarations were introduced in this module.

## 2. Verification status

The repository's existing Lean CI was triggered after the module and project root list were committed.

- Lean CI run: [49043928872](https://github.com/enuminous/papers/actions/runs/49043928872)
- At report publication: job `verify` was in progress.
- Therefore compilation and the repository-wide axiom audit are **PENDING**, not PASS.
- The CI uses the pinned Lean 4.19.0 / Mathlib v4.19.0 project.

Do not treat source presence as proof of successful compilation. Update this status only after inspecting the completed job and logs.

## 3. Scope boundary

This is deliberately the scalar (1\times1) case. It is a genuine Lean formalization of the algebraic completion identity, but it is not yet:
- the full finite-dimensional matrix Schur-complement theorem;
- the equivalence between positive semidefiniteness of a block matrix and its matrix Schur complement;
- a uniform coarse-scale estimate;
- a gauge-theoretic estimate or Yang–Mills continuum result.

The general matrix theorem remains a next formalization target. Its proof should use the actual matrix/vector API of the pinned Mathlib version and should be checked by CI, not translated from informal notation and assumed correct.

## 4. Why the scalar theorem matters

It isolates the cancellation mechanism in a form the proof assistant can check. The residual coarse coefficient (c-b^2/a) is explicit. Positivity of (a) alone does not determine its sign; the coupling term (b^2/a) must be controlled against (c).

This is exactly the logical gap identified in YM-006: fine-block coercivity alone cannot be promoted to coarse-block coercivity without an additional estimate.

## 5. Updated evidence ledger

| Claim | Status |
|---|---|
| Scalar completion identity in Lean source | **FORMALIZED IN SOURCE; CI PENDING** |
| Scalar residual coefficient identity in Lean source | **FORMALIZED IN SOURCE; CI PENDING** |
| Lean compilation of new module | **PENDING** |
| Repository-wide axiom audit at new commit | **PENDING** |
| Full matrix Schur-complement theorem | **NOT FORMALIZED** |
| Uniform Yang–Mills coarse-scale lower bound | **UNRESOLVED** |
| Yang–Mills continuum mass gap | **UNRESOLVED** |

## 6. Next recursion

1. Inspect the exact CI result and logs for run 49043928872; fix any compilation failures and rerun.
2. Formalize the finite-dimensional matrix identity using Mathlib's matrix and finite-dimensional inner-product APIs.
3. Prove the PSD equivalence under (A\succ0), keeping all assumptions explicit.
4. Only then investigate quantitative sufficient bounds such as (C\succeq cI), (A\succeq aI), and (\|B\|\le b), which imply (C-B^TA^{-1}B\succeq(c-b^2/a)I) when (a>0).
5. Keep this abstract linear-algebra programme separate from the still-open gauge-theoretic uniform estimate.

**Round 5 bottom line:** the coarse-scale identity now has a first Lean formalization in the actual pinned project. It is a scalar theorem, and its compilation has not yet been confirmed. No Yang–Mills result has been upgraded.
