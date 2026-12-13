# Ignorance Extraction Engine — Round 11: Vector-Indexed Null-Direction Compatibility

**Date:** 2026-12-13  
**Status:** LEAN SOURCE COMMITTED; CI NOT YET CONFIRMED  
**Programme:** IEE / YM-COARSE-001

## Abstract

Round 11 generalizes the null-direction cross-term argument from a single scalar slice to arbitrary vector-indexed coefficient functions. For each fine index (u) and coarse index (v), the block quadratic expression is nonnegative for every real displacement parameter. Whenever the fine quadratic coefficient at (u) is zero, the corresponding cross coefficient must vanish.

This is a useful abstraction of the pointwise kernel-compatibility argument. It is not yet a theorem about matrices, linear maps, adjoints, or kernels: the coefficient functions are unconstrained and no algebraic structure is imposed on the index types.

## Formal statement

For arbitrary types (U,V), coefficient functions

[
q_A:U	omathbb R,quad
b:U	o V	omathbb R,quad
q_C:V	omathbb R,
]

assume

[
orall uin U, vin V, tinmathbb R,quad
0le t^2q_A(u)+2t,b(u,v)+q_C(v).
]

Then for any fixed (u,v), if (q_A(u)=0), it follows that (b(u,v)=0).

The theorem `YMCoarse001.block_quadratic_slice_forces_cross_zero` proves this by instantiating the Round 10 scalar theorem at each pair ((u,v)).

## Source and commits

- Lean module: [formal/efmw-local-repair/YMCoarse001.lean](formal/efmw-local-repair/YMCoarse001.lean)
- Latest source commit: [9149544](https://github.com/enuminous/papers/commit/9149544a706de11eefcece224889160ac7d1712c)
- Round 10 scalar-slice theorem: [23fda44](https://github.com/enuminous/papers/commit/23fda44d419dbba1c2a25545b89ff1cd0a86d1f1)
- CI for the Round 10 source was still in progress when Round 11 was prepared. The Round 11 commit's workflow run was not yet returned. Neither theorem should be called newly CI-verified until the relevant workflow completes.

## What this does and does not establish

**Established at the level of the stated formal implication:** vector-indexed coefficient functions inherit the scalar null-direction conclusion pointwise.

**Not established:** that (q_A(u)=0) follows from (Au=0) for a positive-semidefinite operator; that (b(u,v)=langle u,Bvangle); that vanishing for every (v) implies (B^*u=0); or that the resulting relation is (ker Asubseteqker B^*).

These are separate obligations. In particular, the connection between (Au=0) and the fine quadratic coefficient must be made with explicit symmetry/self-adjointness and inner-product assumptions. The adjoint convention must also be stated rather than inferred.

## Next tranche

1. Confirm CI for the Round 10 and Round 11 commits.
2. Define a finite-dimensional real inner-product space and linear maps (A,B,C), with (A) self-adjoint and positive semidefinite.
3. Prove the null-vector quadratic identity (Au=0Rightarrowlangle u,Auangle=0).
4. Apply the vector-indexed slice theorem to derive (langle u,Bvangle=0) for all (v).
5. Prove the adjoint consequence (B^*u=0).
6. Only after that, establish the kernel/range orthogonality identity for self-adjoint (A).

## Research boundary

This round advances the proof architecture but does not establish the generalized Schur-complement theorem. No Moore–Penrose pseudoinverse identity, coarse spectral estimate, or Yang–Mills mass-gap conclusion is proved here.
