import Mathlib

/-!
YM-COARSE-001 scalar Schur-complement formalization.

This module proves the one-dimensional quadratic completion identity.
It is a scalar algebraic lemma, not a formalization of the full matrix
Schur-complement theorem and not a Yang–Mills estimate.
-/

namespace YMCoarse001

/-- Scalar completion of the square for a nonzero fine-block coefficient. -/
theorem scalar_schur_completion
    (a b c x y : ℝ) (ha : a ≠ 0) :
    a * x ^ 2 + 2 * b * x * y + c * y ^ 2 =
      a * (x + (b / a) * y) ^ 2 +
        (c - b ^ 2 / a) * y ^ 2 := by
  field_simp
  <;> ring

/-- The scalar Schur complement is exactly the residual coarse coefficient. -/
theorem scalar_schur_coefficient
    (a b c : ℝ) (ha : a ≠ 0) :
    c - b ^ 2 / a = (a * c - b ^ 2) / a := by
  field_simp [ha]

end YMCoarse001
