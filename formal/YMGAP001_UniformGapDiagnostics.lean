import Mathlib

/-!
YM-GAP-001 elementary logical diagnostics.

This file does not define a Wilson measure, Yang-Mills transfer operator,
continuum limit, or Osterwalder-Schrader reconstruction. It formalizes only
the elementary fact that positive cutoff gaps need not be uniformly positive.
Compilation is pending until run in the repository's pinned toolchain.
-/

namespace YMGAP001

def cutoffGap (n : ℕ) : ℝ := 1 / (n + 1)

theorem cutoffGap_pos (n : ℕ) : 0 < cutoffGap n := by
  unfold cutoffGap
  positivity

theorem cutoffGap_has_no_uniform_positive_lower_bound
    (δ : ℝ) (hδ : 0 < δ) :
    ∃ n : ℕ, cutoffGap n < δ := by
  obtain ⟨n, hn⟩ := exists_nat_gt (1 / δ)
  refine ⟨n, ?_⟩
  unfold cutoffGap
  apply (div_lt_iff₀ (by positivity : (0 : ℝ) < (n : ℝ) + 1)).2
  have hmul : 1 < δ * (n : ℝ) := (div_lt_iff₀ hδ).mp hn
  nlinarith

end YMGAP001
