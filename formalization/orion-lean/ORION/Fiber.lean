import Mathlib

/-!
ORION formalization companion.
MMP-002, Theorem 3: exact recovery through a representation is equivalent
to constancy on representation fibers.

This file uses the image subtype so the decoder's domain contains exactly
the represented observations. No choice is made outside the image.
-/

namespace ORION

theorem fiber_factorization
    {X Y Z : Type*} (R : X → Y) (f : X → Z) :
    (∃ g : Set.range R → Z,
      ∀ x : X, g ⟨R x, ⟨x, rfl⟩⟩ = f x) ↔
    (∀ x x' : X, R x = R x' → f x = f x') := by
  constructor
  · rintro ⟨g, hg⟩ x x' h
    calc
      f x = g ⟨R x, ⟨x, rfl⟩⟩ := (hg x).symm
      _ = g ⟨R x', ⟨x', rfl⟩⟩ := by congr
      _ = f x' := hg x'
  · intro h
    classical
    refine ⟨fun y => f (Classical.choose y.property), ?_⟩
    intro x
    apply h
    exact Classical.choose_spec ⟨R x, ⟨x, rfl⟩⟩

end ORION
