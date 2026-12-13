# Ignorance Extraction Engine — Round 9: Nullspace Compatibility Under Exact-Rational Adversarial Testing

**Date:** 13 December 2026  
**Status:** Scalar affine-slope lemma Lean-verified; deterministic exact-rational campaign executed in the working analysis environment; 180 compatible cases and 10 adversarial nullspace-coupling cases checked. Matrix-level Lean theorem and independent replication remain pending.

## 1. Purpose

Round 8 identified the missing condition in a singular generalized Schur-complement argument: the cross block must not couple into null directions of the positive-semidefinite fine block.

Round 9 advances that result in two ways:

1. It closes the previously pending Lean workflow for the scalar affine-slope lemma used by the nullspace argument.
2. It expands the exact-rational test suite from a handful of hand-selected examples to a deterministic rank-controlled campaign, including deliberately incompatible nullspace couplings.

This is a finite-dimensional algebraic study. It is not a Yang–Mills estimate.

## 2. Lean status: scalar implication verified

The formal lemma is:

```lean
theorem affine_nonneg_all_reals_forces_slope_zero
    (k d : ℝ)
    (h : ∀ t : ℝ, 0 ≤ 2 * t * k + d) :
    k = 0
```

It states that an affine function nonnegative for every real input must have zero slope.

The lemma was added in commit `50110f83e260ce1dfac58ff110617fc232ad3930`. GitHub Actions run [49044878618](https://github.com/enuminous/papers/actions/runs/49044878618) completed successfully. All steps passed:
- Lean project build
- Project axiom audit
- Axiom-audit rejection tests
- Dependency-pin recording

This verifies the scalar implication in the pinned Lean project. It does not yet formalize the matrix-level inference from positive-semidefiniteness to `ker A ⊆ ker Bᵀ`.

## 3. Matrix-level analytic target

Let

[
M=egin{pmatrix}A&B\B^T&Cend{pmatrix}
]

with (A=A^Tsucceq0), and suppose (Msucceq0). For any (uinker A) and any vector (v), evaluate the block quadratic form at ((tu,v)):

[
egin{pmatrix}tu\vend{pmatrix}^{T}
M
egin{pmatrix}tu\vend{pmatrix}
=2t,u^TBv+v^TCv.
]

The expression is nonnegative for every (tinmathbb R). The scalar lemma therefore forces (u^TBv=0) for every (v), giving (B^Tu=0). Thus

[
oxed{ker Asubseteqker B^T.}
]

For a finite-dimensional symmetric (A), the orthogonal-complement identity ((ker A)^perp=operatorname{range}(A)) converts this into

[
oxed{operatorname{range}(B)subseteqoperatorname{range}(A).}
]

This is the compatibility condition needed before using the Moore–Penrose generalized Schur residual. The matrix-level derivation is analytically straightforward, but its Lean formalization remains open.

## 4. Deterministic exact-rational campaign

The Round 8 script was extended at:

[`experiments/iee_round8_singular_block_checks.py`](experiments/iee_round8_singular_block_checks.py)

The campaign uses a fixed pseudorandom seed and SymPy exact rational arithmetic. It constructs positive-semidefinite (A) blocks with controlled ranks, compatible cross blocks (B) in (operatorname{range}(A)), and positive-semidefinite residuals. It then checks the full block matrix by principal minors.

### Compatible cases

The campaign checked 180 constructed cases across:
- Fine-block dimensions (n=1,2,3)
- Coarse-block dimensions (m=1,2)
- Every possible rank from zero through full rank for each fine-block dimension
- Rational cross-block and residual constructions

All 180 cases satisfied the constructed compatibility condition and had positive-semidefinite full block matrices.

### Adversarial cases

The campaign also constructed 10 cases in which (B) contains a component in (ker A). The generalized residual remains positive semidefinite because the pseudoinverse discards the nullspace component. However, the full block matrix is not positive semidefinite.

All 10 adversarial cases were rejected by the range-compatibility test, while the residual-only test would have accepted them.

### Interpretation

These are exact-rational finite examples, not floating-point approximations. They provide useful adversarial coverage of the rank and nullspace boundary.

They are not:
- A proof of the generalized Schur theorem
- An exhaustive enumeration of all matrices
- A randomized statistical guarantee
- An independent external replication
- A physical measurement or Yang–Mills calculation

The test construction deliberately generates compatible examples from the theorem's sufficient conditions. Its evidentiary value is therefore in checking algebraic implementation and catching the nullspace-coupling failure mode, not in independently discovering the theorem.

## 5. Updated evidence ledger

| Obligation | Status |
|---|---|
| Scalar 2×2 PSD criterion, including singular boundary | Lean-verified in Round 7; full CI and axiom audit passed |
| Scalar affine-slope implication | Lean-verified; run 49044878618 passed all workflow steps |
| Analytic implication (Msucceq0Rightarrowker Asubseteqker B^T) | Derived on paper; matrix-level Lean formalization pending |
| Symmetric finite-dimensional range/kernel equivalence | Standard linear algebra; Lean formalization pending |
| 180 compatible exact-rational constructed cases | PASS in deterministic campaign |
| 10 adversarial nullspace-coupling cases | PASS: compatibility test rejects all 10 |
| Moore–Penrose generalized Schur equivalence | Analytic proof architecture in Round 8; Lean formalization pending |
| Independent review / external replication | PENDING |
| Yang–Mills coarse spectral estimate | UNRESOLVED |

## 6. Next tranche

The next formal target is not yet the full pseudoinverse theorem. It is the matrix-level kernel lemma, stated with explicit finite-dimensional real inner-product-space assumptions:

[
Msucceq0,quad Asucceq0,quad Au=0
quadLongrightarrowquad B^Tu=0.
]

After that:
1. Formalize ((ker A)^perp=operatorname{range}(A)) for symmetric finite-dimensional operators.
2. Prove the range compatibility identity (AA^dagger B=B) under explicit Moore–Penrose hypotheses.
3. Formalize the completion-of-the-square identity.
4. Prove the generalized Schur-complement equivalence.
5. Seek independent review before connecting the result to any concrete coarse operator.

## 7. Scope and limitations

Round 9 improves the formal and adversarial foundations of the singular-block study. It does not establish a Yang–Mills spectral lower bound, continuum limit, existence result, or mass gap. No physical conclusion follows from the finite-dimensional tests alone.

The programme's central evidence rule remains in force: a scalar Lean theorem, a matrix analytic derivation, a finite test campaign, a formal matrix theorem, and a physical estimate are distinct achievements and must be reported separately.
