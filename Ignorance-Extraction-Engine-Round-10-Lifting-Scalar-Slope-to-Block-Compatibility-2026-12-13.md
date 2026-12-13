# Ignorance Extraction Engine — Round 10: Lifting the Scalar Slope Argument to Block Compatibility

**Date:** 2026-12-13  
**Status:** FORMALIZATION STEP ADDED; CI STATUS NOT YET CONFIRMED  
**Programme:** IEE / YM-COARSE-001

## Abstract

Round 10 isolates the next logical bridge in the singular-block programme. If a quadratic form is nonnegative along every displacement in a direction whose fine-block quadratic coefficient vanishes, then the cross-term in that direction must vanish. This is the elementary null-direction compatibility mechanism behind the necessary condition in the generalized Schur-complement criterion.

A new Lean theorem, `YMCoarse001.block_psd_forces_cross_zero`, packages this implication at the scalar quadratic-slice level. It depends on the previously verified affine-slope lemma. The result is a genuine formalized implication, but it is not yet a matrix theorem: it does not quantify over vector spaces, define a positive-semidefinite linear operator, or establish a kernel/range inclusion.

## Mathematical step

Fix real numbers (a,k,d). Suppose

[
a=0,qquad
orall tinmathbb R,quad
0le t^2a+2tk+d.
]

Substituting (a=0) gives

[
orall tinmathbb R,quad 0le 2tk+d.
]

An affine function nonnegative on the entire real line cannot have nonzero slope. Therefore (k=0).

The Lean theorem records exactly this implication:

```lean
theorem block_psd_forces_cross_zero
    (a k d : ℝ)
    (ha : a = 0)
    (h : ∀ t : ℝ, 0 ≤ t ^ 2 * a + 2 * t * k + d) :
    k = 0
```

The proof reduces to `affine_nonneg_all_reals_forces_slope_zero`, which was added in the prior tranche.

## Connection to the block-matrix argument

For a symmetric block quadratic form

[
Q(x,y)=x^TAx+2x^TBy+y^TCy,
]

take a fixed (uinker A) and fixed (v). Along (x=tu), the quadratic term is

[
Q(tu,v)=t^2u^TAu+2t,u^TBv+v^TCv.
]

Since (Au=0), the first coefficient vanishes. If (Q) is nonnegative for every (t), Round 10's scalar implication forces (u^TBv=0).

This is the local algebraic heart of the standard necessity argument. To obtain (B^Tu=0), one must additionally establish that (u^TBv=0) for every (v) implies the vector equality. To obtain (ker Asubseteqker B^T), the formal development must also connect the operator equation (Au=0) to the vanishing quadratic coefficient and correctly handle the chosen inner-product and linear-map conventions.

## Evidence and status

- **Previously verified:** the scalar (2\times2) PSD criterion in Round 7 passed the Lean build and project axiom audit.
- **Previously verified:** the affine-slope lemma passed the complete Lean workflow in CI run [49044878618](https://github.com/enuminous/papers/actions/runs/49044878618).
- **Added in this round:** `block_psd_forces_cross_zero` in [YMCoarse001.lean](formal/efmw-local-repair/YMCoarse001.lean), commit [23fda44](https://github.com/enuminous/papers/commit/23fda44d419dbba1c2a25545b89ff1cd0a86d1f1).
- **CI:** a workflow run was not yet returned when this report was prepared. The new theorem must not be described as CI-verified until a run completes successfully.
- **Not established:** a general matrix-level kernel inclusion, the range/kernel orthogonality equivalence, Moore–Penrose pseudoinverse identities, or the generalized Schur-complement equivalence.
- **Not established:** any Yang–Mills coarse spectral lower bound or mass-gap result.

## Next formalization obligations

1. Obtain and record a successful CI run for the new scalar-slice theorem.
2. Define the finite-dimensional real inner-product/operator setting used by the block form.
3. Lift the scalar-slice implication over arbitrary (uinker A) and (v), proving (\langle u,Bv\rangle=0).
4. Prove that orthogonality against every (v) yields (B^Tu=0), with explicit adjoint conventions.
5. Formalize the finite-dimensional identity ((\ker A)^\perp=\operatorname{range}(A)) for symmetric (A).
6. Only then proceed to pseudoinverse range compatibility and the completion identity.

## Interpretation

Round 10 closes one small logical gap between the one-dimensional affine argument and the intended nullspace-compatibility proof. It does not close the matrix-level gap. The programme remains a sequence of explicit proof obligations, and the distinction between a scalar-slice lemma, a matrix theorem, and a physical estimate remains essential.
