import Mathlib

/-!
YM-004 diagnostic models.

These elementary theorems are mathematical countermodels. They are NOT a
Yang–Mills construction and do not model the Yang–Mills Hamiltonian. They
formalize two logical obstructions:

* positive gaps at every finite cutoff do not imply a positive limiting gap;
* a selected observable channel can miss low-energy spectrum elsewhere.

No axiom or sorry is used. This file has not yet been compiled in the
pinned Lean/Mathlib toolchain; compilation is a separate pending check.
-/

namespace YM004

/-- A toy sequence of positive cutoff gaps. -/
def cutoffGap (N : ℕ) : ℝ := 1 / (N + 1)

/-- Every individual cutoff in the toy family has a strictly positive gap. -/
theorem cutoffGap_pos (N : ℕ) : 0 < cutoffGap N := by
  unfold cutoffGap
  positivity

/-- The toy cutoff gaps have no positive lower bound uniform in the cutoff. -/
theorem cutoffGap_has_no_uniform_positive_lower_bound
    (δ : ℝ) (hδ : 0 < δ) :
    ∃ N : ℕ, cutoffGap N < δ := by
  obtain ⟨N, hN⟩ := exists_nat_gt (1 / δ)
  refine ⟨N, ?_⟩
  unfold cutoffGap
  apply (div_lt_iff₀ (by positivity : (0 : ℝ) < (N : ℝ) + 1)).2
  have hmul : 1 < δ * (N : ℝ) := (div_lt_iff₀ hδ).mp hN
  nlinarith

/-- The toy limiting spectral set: zero together with positive energies
accumulating at zero. -/
def toySpectrum : Set ℝ :=
  {0} ∪ Set.range (fun n : ℕ => (1 : ℝ) / (n + 1))

/-- The toy spectrum contains positive energies below every positive threshold. -/
theorem toySpectrum_has_positive_values_arbitrarily_near_zero
    (δ : ℝ) (hδ : 0 < δ) :
    ∃ E : ℝ, E ∈ toySpectrum ∧ 0 < E ∧ E < δ := by
  obtain ⟨N, hN⟩ := cutoffGap_has_no_uniform_positive_lower_bound δ hδ
  refine ⟨cutoffGap N, ?_, ?_, hN⟩
  · unfold toySpectrum cutoffGap
    right
    exact ⟨N, rfl⟩
  · exact cutoffGap_pos N

/-- A selected visible channel has a unit threshold. -/
def visibleChannel : Set ℝ := {1}

theorem visible_channel_has_unit_threshold :
    ∀ E : ℝ, E ∈ visibleChannel → E = 1 := by
  intro E hE
  simpa [visibleChannel] using hE

/-- A unit-threshold visible channel can coexist with arbitrarily small
positive energies in the full toy spectrum. -/
theorem visible_channel_gap_does_not_imply_global_gap
    (δ : ℝ) (hδ : 0 < δ) :
    (∀ E : ℝ, E ∈ visibleChannel → E = 1) ∧
    (∃ E : ℝ, E ∈ toySpectrum ∧ 0 < E ∧ E < δ) := by
  exact ⟨visible_channel_has_unit_threshold,
    toySpectrum_has_positive_values_arbitrarily_near_zero δ hδ⟩

end YM004
