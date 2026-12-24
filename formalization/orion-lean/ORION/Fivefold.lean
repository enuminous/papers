import Mathlib

/-!
Abstract unique-fixed-point obstruction (a preliminary lemma toward MMP-002, Theorem 2).

The theorem below isolates a general fixed-point argument. Its only
symmetry-specific premise is that the distinguished map r has exactly one
fixed point, 0. No order-five relation, five-cycle, or icosahedral action
is encoded here; those remain separate formalization obligations.
-/

namespace ORION

theorem no_equivariant_fixed_point_free_map_of_unique_fixed_point
    (r m : Fin 6 → Fin 6)
    (hr0 : r 0 = 0)
    (hr_fixed : ∀ a : Fin 6, r a = a → a = 0)
    (hm_fixed : ∀ a : Fin 6, m a ≠ a)
    (_hm_involutive : ∀ a : Fin 6, m (m a) = a)
    (hm_equivariant : ∀ a : Fin 6, m (r a) = r (m a)) :
    False := by
  have hfix : r (m 0) = m 0 := by
    calc
      r (m 0) = m (r 0) := (hm_equivariant 0).symm
      _ = m 0 := by rw [hr0]
  have hzero : m 0 = 0 := hr_fixed (m 0) hfix
  exact hm_fixed 0 hzero

end ORION
