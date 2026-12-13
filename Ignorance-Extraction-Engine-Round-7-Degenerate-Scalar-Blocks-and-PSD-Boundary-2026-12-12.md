# Ignorance Extraction Engine — Round 7: Degenerate Scalar Blocks and the Full 2×2 PSD Boundary

**Date:** 12 December 2026  
**Programme:** Ignorance Extraction Engine  
**Status:** Mathematical derivation completed and branch-complete theorem added to the Lean source. First Round 7 build failed in the singular-branch contradiction proof (run [49044327121](https://github.com/enuminous/papers/actions/runs/49044327121)); the failure was traced to an incomplete simplification of a rational expression, not a counterexample to the theorem. The proof was repaired by explicitly proving the denominator-cancellation identity. Corrected source commit `523a00ec3c72e6a19b294d2f02f6006fb89f603d` is under CI in [run 49044443103](https://github.com/enuminous/papers/actions/runs/49044443103); final build and axiom-audit status are pending. Round 6 CI completed successfully.

## 1. Question

Round 6 established, for (a>0), the exact equivalence
[
orall x,yinmathbb R,quad ax^2+2bxy+cy^2ge0
iff c-b^2/age0.
]
That statement excludes the singular boundary (a=0). The next question is whether the entire positive-semidefinite (PSD) criterion for a real symmetric 2×2 quadratic form can be stated without dividing by a coefficient.

## 2. Result: complete scalar 2×2 PSD criterion

For all real (a,b,c),
[
oxed{ orall x,yinmathbb R, ax^2+2bxy+cy^2ge0
iff age0, cge0, ac-b^2ge0. }
]

This is the exact PSD criterion for the symmetric matrix
[
M=\begin{pmatrix}a&b\\b&c\end{pmatrix}.
]

### Necessity

Set ((x,y)=(1,0)) and ((0,1)). Nonnegativity gives (age0) and (cge0).

If (a>0), evaluate at (x=-b/a, y=1). The value is (c-b^2/a), hence it is nonnegative. Multiplication by (a>0) gives (ac-b^2ge0).

If (a=0), the form at (y=1) is (2bx+c). It must be nonnegative for every real (x), which forces (b=0). Thus (ac-b^2=0).

### Sufficiency

Assume (age0, cge0, ac-b^2ge0).

If (a>0), the completed-square identity gives
[
ax^2+2bxy+cy^2
=a(x+(b/a)y)^2+(c-b^2/a)y^2.
]
The determinant condition and (a>0) imply (c-b^2/age0), so both terms are nonnegative.

If (a=0), then (-b^2=ac-b^2ge0), forcing (b=0). The form reduces to (cy^2ge0).

The proof covers the singular boundary rather than silently excluding it.

## 3. Schur-complement interpretation

For (a>0), the scalar Schur complement is (c-b^2/a), and its nonnegativity is equivalent to PSD of the full 2×2 block.

At (a=0), the ordinary Schur-complement expression is undefined. The PSD conditions instead force the cross-coupling (b) to vanish. This is a genuine boundary branch, not a limit that licenses division by zero.

For block-matrix generalizations, this distinction is important: positive-definite fine blocks permit the usual inverse-based Schur complement; singular positive-semidefinite fine blocks require range/kernel compatibility conditions. The scalar boundary calculation illustrates that obstruction but does not prove the general matrix theorem.

## 4. Lean formalization added\n\nThe theorem `YMCoarse001.scalar_block_form_psd_iff` has been added to [`formal/efmw-local-repair/YMCoarse001.lean`](formal/efmw-local-repair/YMCoarse001.lean). It states the branch-complete equivalence and handles the singular branch explicitly. Source commit: `33e98748b986efa21ccf6b3c352b73736bd01a28`. The corresponding [Lean verification run](https://github.com/enuminous/papers/actions/runs/49044327121) was in progress at the time of this update.\n\n## 5. Evidence and verification status

| Item | Status |
|---|---|
| Round 6 scalar completion identity | Source present; Lean build step completed in run [49044054613](https://github.com/enuminous/papers/actions/runs/49044054613) |
| Round 6 scalar positivity iff for (a>0) | Source present; Lean build step completed; full workflow still in progress at time of this report |
| Round 7 full 2×2 PSD criterion, including (a=0) | Analytic derivation in this report; not yet added as a Lean theorem |
| General finite-dimensional matrix Schur-complement theorem | UNRESOLVED |
| Yang–Mills coarse spectral lower bound | UNRESOLVED |
| Yang–Mills existence or mass gap | Not established by this work |

The Lean action step is recorded as completed, but the workflow's axiom-audit test step was still running when checked. No overall CI PASS is claimed.

## 6. What this does and does not establish

This is an elementary exact theorem about real symmetric 2×2 quadratic forms. It closes the singular scalar boundary omitted by the positive-(a) formulation. It does not establish a nontrivial estimate for a Yang–Mills operator, a uniform coarse-scale lower bound, a continuum spectral gap, or a mass gap.

## 7. Next proof obligation

Formalize the branch-complete criterion in Lean, including the (a=0) case, then generalize to finite-dimensional symmetric block operators with explicit kernel/range compatibility. Only after that should the result be connected to any Yang–Mills coarse-field estimate.
