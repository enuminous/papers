import Mathlib

/-!
ORION formalization companion.
MMP-002, Theorem 3: exact recovery through a representation is equivalent
to constancy on representation fibers.

The decoder is defined on the subtype of represented observations.
-/

namespace ORION

theorem fiber_factorization
    {X Y Z : Type*} (R : X → Y) (f : X → Z) :
    (∃ g : {y : Y // y ∈ Set.range R} → Z,
      ∀ x : X, g ⟨R x, ⟨x, rfl⟩⟩ = f x) ↔
    (∀ x x' : X, R x = R x' → f x = f x') := by
  constructor
  · rintro ⟨g, hg⟩ x x' h
    calc
      f x = g ⟨R x, ⟨x, rfl⟩⟩ := (hg x).symm
      _ = g ⟨R x', ⟨x', rfl⟩⟩ := by
        apply congrArg g
        apply Subtype.ext
        exact h
      _ = f x' := hg x'
  · intro h
    classical
    refine ⟨fun y => f (Classical.choose (show ∃ x : X, R x = y.1 from y.2)), ?_⟩
    intro x
    let hs : ∃ x' : X, R x' = R x := ⟨x, rfl⟩
    have hR : R (Classical.choose hs) = R x := Classical.choose_spec hs
    change f (Classical.choose (show ∃ x' : X, R x' = R x from ⟨x, rfl⟩)) = f x
    exact h _ _ hR

end ORION
