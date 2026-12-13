# Ignorance Extraction Engine — Round 8: Singular Block Compatibility and the Generalized Schur Boundary

**Date:** 13 December 2026  
**Programme:** Ignorance Extraction Engine  
**Status:** Analytic theorem and proof outline recorded. Exact-rational finite-example checks pass (six compatible cases plus one adversarial nullspace-coupling case). The scalar affine-slope lemma underlying nullspace compatibility is now formalized in Lean; its CI run is pending. Full matrix range/kernel equivalence, pseudoinverse completion, and independent review remain pending. This round is a finite-dimensional linear-algebra result, not a Yang–Mills estimate.

## 1. Question

Round 7 closed the scalar singular boundary for a real symmetric 2×2 form. The next obstruction appears for a symmetric block matrix
[
M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
]
where (A\) is positive semidefinite but may be singular.

The ordinary Schur complement (C-B^TA^{-1}B) is unavailable when (A^{-1}) does not exist. The correct boundary condition is compatibility between the cross block and the nullspace of (A).

## 2. Necessary kernel compatibility

Assume (M\succeq0) and (A\succeq0). Let (u\in\ker A), and let (v) be arbitrary in the coarse space. For every real (t),
[
\begin{pmatrix}tu\\v\end{pmatrix}^{T}
M
\begin{pmatrix}tu\\v\end{pmatrix}
=2t\,u^TBv+v^TCv,
]
because (u^TAu=0).

The left side must be nonnegative for every (t\in\mathbb R). An affine function of (t) can be nonnegative on all of (mathbb R) only if its linear coefficient is zero. Thus
[
u^TBv=0\quad\text{for every }v,
]
so (B^Tu=0). Therefore
[
\boxed{\ker A\subseteq\ker B^T.}
]

For a finite-dimensional real symmetric (A), the orthogonal-complement identity
((\ker A)^\perp=\operatorname{range}(A)) gives the equivalent condition
[
\boxed{\operatorname{range}(B)\subseteq\operatorname{range}(A).}
]
This is the compatibility condition absent from a naive singular inverse substitution.

## 3. Generalized Schur-complement criterion

Let (A=A^T\succeq0), (C=C^T), and let (A^\dagger) denote the Moore–Penrose pseudoinverse. In finite-dimensional real inner-product spaces, the branch-complete criterion is
[
\boxed{
M\succeq0
\iff
\left[
\operatorname{range}(B)\subseteq\operatorname{range}(A)
\quad\text{and}\quad
C-B^TA^\dagger B\succeq0
\right].
}
]

The range condition is essential. The residual inequality by itself is not sufficient when (A) is singular.

### Proof architecture

**Necessity.** The kernel argument in §2 gives range compatibility. Since (AA^\dagger B=B) under that compatibility, complete the square:
[
x^TAx+2x^TBy+y^TCy
=
(x+A^\dagger By)^TA(x+A^\dagger By)
+y^T(C-B^TA^\dagger B)y.
]
Set (x=-A^\dagger By). Positivity of (M) then implies the generalized Schur residual is PSD.

**Sufficiency.** Under range compatibility, the same identity holds. Both terms on the right are nonnegative when (A\succeq0) and the generalized residual is PSD. Hence (M\succeq0).

The identity uses the Moore–Penrose properties (A A^\dagger A=A), symmetry of (A^\dagger), and (AA^\dagger B=B). These properties must be made explicit in any formal proof; they are not licensed merely by writing (A^{-1}) in a singular case.

## 4. Scalar boundary as a consistency check

For (A=[a]), (B=[b]), and (C=[c]):
- If (a>0), (A^\dagger=[1/a]), the range condition is automatic, and the residual is (c-b^2/a\ge0).
- If (a=0), (A^\dagger=[0]), range compatibility forces (b=0), and the residual condition is (c\ge0).

This reproduces Round 7's singular scalar branch exactly.

## 5. Failure mode prevented

A tempting but invalid procedure is to apply the positive-definite Schur complement formula to a merely positive-semidefinite block by silently assuming (A^{-1}) exists. That erases null directions and can hide cross-couplings that make the full block form indefinite. Round 8 makes the missing condition explicit.

## 6. Verification plan

| Obligation | Status |
|---|---|
| Scalar affine-slope implication used in the kernel argument | Lean source added: `YMCoarse001.affine_nonneg_all_reals_forces_slope_zero`; CI pending |
| Kernel compatibility from PSD of the full block | Analytic derivation recorded; matrix-level Lean theorem pending |
| Equivalence of kernel and range compatibility in finite dimensions | Standard finite-dimensional linear algebra; formal proof pending |
| Generalized Schur criterion using Moore–Penrose pseudoinverse | Proof architecture recorded; formalization pending |
| Lean theorem with explicit pseudoinverse hypotheses | NOT YET FORMALIZED |
| Exact-rational finite-example checks including rank 0, 1, and 2 fine blocks | PASS: six compatible cases; adversarial residual-only case correctly rejected by range compatibility. Script: [`experiments/iee_round8_singular_block_checks.py`](experiments/iee_round8_singular_block_checks.py) |
| Application to a Yang–Mills coarse operator | UNRESOLVED; no operator estimate established |

## 7. Next implementation steps

1. Lift the verified scalar affine-slope lemma into a matrix-level kernel-compatibility theorem, without introducing pseudoinverses.
2. Formalize the orthogonal range/kernel equivalence for symmetric finite-dimensional operators.
3. Introduce the Moore–Penrose pseudoinverse and prove the completion identity under range compatibility.
4. Extend the exact-rational suite with randomized small dimensions and compare principal-minor PSD checks against the compatibility-plus-residual criterion.
5. Only then connect the theorem to a concrete coarse operator, with all domain, symmetry, and positivity hypotheses stated.

## 8. Scope

This round establishes no Yang–Mills spectral lower bound, continuum limit, existence result, or mass gap. It isolates the exact algebraic compatibility condition required before a singular coarse block can be eliminated. The finite-dimensional theorem is the next formalization target, not a physical conclusion.
