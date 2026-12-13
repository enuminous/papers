# Ignorance Extraction Engine — Round 12: Universal Coarse-Direction Null Compatibility

**Date:** 2026-12-13  
**Status:** LEAN SOURCE COMMITTED; CI NOT YET CONFIRMED  
**Programme:** IEE / YM-COARSE-001

## Abstract

Round 12 packages the pointwise null-direction implication into a universal statement over all coarse directions. Fix a fine direction whose fine quadratic coefficient is zero. If every two-direction quadratic slice is nonnegative for every real displacement parameter, then the cross coefficient vanishes for every coarse direction.

This closes the quantifier step between the vector-indexed scalar-slice lemma and the intended adjoint argument. It remains an abstract coefficient theorem: no inner-product space, linear map, adjoint, kernel, or matrix is defined.

## Formal result

Given types (U,V), coefficient functions (q_A:U	omathbb R), (b:U	o V	omathbb R), and (q_C:V	omathbb R), assume

[
orall u,v,t,quad
0le t^2q_A(u)+2t,b(u,v)+q_C(v).
]

For any fixed (u) with (q_A(u)=0), the new theorem proves

[
orall vin V,quad b(u,v)=0.
]

Lean declaration: `YMCoarse001.block_quadratic_slice_forces_all_cross_zero`.

The proof applies the previously established pointwise theorem for each arbitrary (v). It introduces no new mathematical assumption and does not yet interpret the coefficient function as an inner product.

## Source and evidence

- [Lean source](formal/efmw-local-repair/YMCoarse001.lean)
- Commit: [4629b17](https://github.com/enuminous/papers/commit/4629b170be973fd2fd654b5acaa51605fd9dc30f)
- Round 11 source commit: [9149544](https://github.com/enuminous/papers/commit/9149544a706de11eefcece224889160ac7d1712c)
- Round 11 CI run: [49063437888](https://github.com/enuminous/papers/actions/runs/49063437888), still in progress when checked.
- Round 12 workflow was not yet returned at publication. CI and axiom-audit success are therefore pending.

## Exact boundary

This proves a universal vanishing statement for an abstract cross coefficient. The intended operator interpretation requires further formal work:

1. Choose a real inner-product space and define (A,B,C) with explicit domains and codomains.
2. Define the block quadratic form from (langle x,Axangle), (langle x,Bvangle), and (langle v,Cvangle).
3. Use self-adjointness and (Au=0) to show the fine quadratic coefficient at (u) is zero.
4. Apply this universal theorem to obtain (langle u,Bvangle=0) for every (v).
5. Use the adjoint definition to conclude (B^*u=0).

Only after these steps will the kernel inclusion (ker Asubseteqker B^*) have been formally established in an operator setting.

## Next tranche

The next tranche should introduce the operator and inner-product abstractions, rather than add further layers of unstructured coefficient functions. The first target is the adjoint consequence under explicit assumptions. The subsequent target is the finite-dimensional identity ((ker A)^perp=operatorname{range}(A)) for self-adjoint (A).

No generalized Schur-complement equivalence, Moore–Penrose pseudoinverse result, coarse spectral estimate, or Yang–Mills mass-gap result is established by this round.
