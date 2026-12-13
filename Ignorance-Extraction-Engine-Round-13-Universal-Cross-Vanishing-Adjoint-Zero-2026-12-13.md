# Ignorance Extraction Engine — Round 13: From Universal Cross-Term Vanishing to an Adjoint-Zero Criterion

**Date:** 2026-12-13  
**Status:** SOURCE COMMITTED; CI NOT YET CONFIRMED  
**Programme:** IEE / YM-COARSE-001

## Abstract

Round 13 formalizes the final abstract implication in the nullspace-compatibility chain: if a candidate adjoint value is characterized by its pairing against every coarse direction, and that pairing vanishes for every coarse direction, then the candidate adjoint value is zero, provided the pairing separates points.

This is deliberately an abstract characterization theorem. It does not instantiate a genuine real inner-product space, Mathlib's adjoint of a continuous linear map, or a finite-dimensional matrix operator. It makes the exact separation and adjoint-characterization assumptions visible rather than hiding them inside notation.

## Logical chain now represented

The preceding rounds establish, at the abstract coefficient level:

1. Nonnegativity of every scalar displacement slice plus a zero fine coefficient forces the cross coefficient to vanish.
2. The result holds for every coarse index.
3. If an adjoint candidate is characterized by a pairing equal to that cross coefficient, the candidate is zero when the pairing separates points.

The last implication is the content of `YMCoarse001.universal_cross_vanishing_forces_adjoint_zero`.

## Formal assumptions

For a fine index (u), coarse index (v), cross coefficient (b(u,v)), pairing (P(z,v)), and candidate adjoint value (T(u)), assume

[
P(T(u),v)=b(u,v)
]

for all (u,v), and assume the pairing separates points:

[
left(orall v, P(z,v)=0ight)Longrightarrow z=0.
]

If (b(u,v)=0) for all (v), then (T(u)=0).

The separation condition is essential. Without it, a nonzero candidate could pair to zero against every coarse direction.

## Source and commit

- [Lean source](formal/efmw-local-repair/YMCoarse001.lean)
- Latest commit: [9110b51](https://github.com/enuminous/papers/commit/9110b5186a178f8ec08bad9d3bfe2376423762d8)
- New declarations: `universally_zero_pairing_identifies_zero` and `universal_cross_vanishing_forces_adjoint_zero`.

The source was committed, but a workflow run was not yet returned when this report was prepared. Compilation, project axiom audit, and audit tests remain pending.

## What is still missing

This is not yet the operator theorem (ker Asubseteqker B^*). The following remain open:

- Instantiate the pairing with an actual real inner-product space.
- Instantiate the cross coefficient with (langle u,Bvangle).
- Instantiate the candidate with the appropriate adjoint (B^*u), using the project's precise adjoint convention.
- Prove the required point-separation property from the inner-product axioms.
- Connect (Au=0) to the vanishing fine quadratic coefficient using self-adjointness.
- Formalize the resulting kernel inclusion and the finite-dimensional range/kernel orthogonality identity.

## Next tranche

The next phase should replace the abstract pairing and candidate-adjoint parameters with Mathlib's actual inner-product and linear-map structures. If the pinned Mathlib version makes the adjoint API cumbersome, first formalize the finite-dimensional Euclidean-space case explicitly and keep the abstraction boundary documented.

No generalized Schur-complement equivalence, Moore–Penrose pseudoinverse theorem, Yang–Mills spectral estimate, or mass-gap result is established in this round.
