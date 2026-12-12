import Mathlib

/-!
YM-004 diagnostic models.

These theorems are elementary mathematical countermodels. They are NOT a
Yang–Mills construction and do not model the Yang–Mills Hamiltonian. Their
purpose is to formalize two logical obstructions to common shortcuts:

* positive gaps at every finite cutoff do not imply a positive limiting gap;
* a selected observable channel can miss low-energy spectrum elsewhere.

No axiom or sorry is used.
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

/-- The toy limiting spectral set: zero together with a sequence
of positive energies accumulating at zero. -/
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

/-- A selected visible channel can have a unit threshold even while the
full toy spectrum has no positive gap. This is set-theoretic, not a
claim about a Yang–Mills observable. -/
def visibleChannel : Set ℝ := {1}

theorem visible_channel_has_unit_threshold :
    ∀ E : ℝ, E ∈ visibleChannel → E = 1 := by
  intro E hE
  simpa [visibleChannel] using hE

theorem visible_channel_does_not_certify_full_gap
    (δ : ℝ) (hδ : 0 < δ) :
    ∃ E : ℝ, E ∈ toySpectrum ∧ 0 < E ∧ E < δ := by
  exact toySpectrum_has_positive_values_arbitrarily_near_zero δ hδ

end YM004
