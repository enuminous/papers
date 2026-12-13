import Mathlib

/-!
YM-COARSE-001 scalar Schur-complement formalization.

This module proves the one-dimensional quadratic completion identity
and the exact positivity criterion for the associated 2-by-2 symmetric
quadratic form. It is not the full matrix Schur-complement theorem and
not a Yang–Mills estimate.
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
  <;> ring

/-- For a positive fine coefficient, positivity of the 2-by-2
quadratic form is equivalent to positivity of its scalar Schur complement. -/
theorem scalar_block_form_nonneg_iff
    (a b c : ℝ) (ha : 0 < a) :
    (∀ x y : ℝ, 0 ≤ a * x ^ 2 + 2 * b * x * y + c * y ^ 2) ↔
      0 ≤ c - b ^ 2 / a := by
  constructor
  · intro h
    have h0 := h (-(b / a)) 1
    have hcancel : -(b / a) + (b / a) * 1 = 0 := by ring
    rw [scalar_schur_completion a b c (-(b / a)) 1 (ne_of_gt ha)] at h0
    rw [hcancel] at h0
    nlinarith
  · intro hs x y
    rw [scalar_schur_completion a b c x y (ne_of_gt ha)]
    exact add_nonneg
      (mul_nonneg (le_of_lt ha) (sq_nonneg _))
      (mul_nonneg hs (sq_nonneg _))

end YMCoarse001
