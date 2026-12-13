import Mathlib

/-!
YM-COARSE-001 scalar Schur-complement formalization.

This module proves the one-dimensional quadratic completion identity,
the positive-fine-block criterion, and the branch-complete PSD criterion
for a real symmetric 2-by-2 quadratic form. It is not the full matrix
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

/-- Branch-complete PSD criterion for a real symmetric 2-by-2 quadratic form.
No division by the fine-block coefficient is used in the statement. -/
theorem scalar_block_form_psd_iff
    (a b c : ℝ) :
    (∀ x y : ℝ, 0 ≤ a * x ^ 2 + 2 * b * x * y + c * y ^ 2) ↔
      0 ≤ a ∧ 0 ≤ c ∧ 0 ≤ a * c - b ^ 2 := by
  constructor
  · intro h
    have ha : 0 ≤ a := by
      have := h 1 0
      nlinarith
    have hc : 0 ≤ c := by
      have := h 0 1
      nlinarith
    have hdet : 0 ≤ a * c - b ^ 2 := by
      by_cases hapos : 0 < a
      · have hs := (scalar_block_form_nonneg_iff a b c hapos).mp h
        have hmul := mul_nonneg (le_of_lt hapos) hs
        have hmul' : 0 ≤ a * (c - b ^ 2 / a) := hmul
        have hmul'' : 0 ≤ a * c - b ^ 2 := by
          have hne : a ≠ 0 := ne_of_gt hapos
          field_simp [hne] at hmul'
          nlinarith
        exact hmul''
      · have hazero : a = 0 := le_antisymm (not_lt.mp hapos) ha
        have hb : b = 0 := by
          by_contra hb
          have hbne : b ≠ 0 := hb
          have hbad := h (-(c + 1) / b) 1
          rw [hazero] at hbad
          have hval :
              0 * (-(c + 1) / b) ^ 2 +
                2 * b * (-(c + 1) / b) * 1 + c * 1 ^ 2 =
                -c - 2 := by
            field_simp [hbne]
            <;> ring
          rw [hval] at hbad
          linarith
        rw [hazero, hb]
        simp
    exact ⟨ha, hc, hdet⟩
  · rintro ⟨ha, hc, hdet⟩ x y
    by_cases hapos : 0 < a
    · have hschur : 0 ≤ c - b ^ 2 / a := by
        have hratio : 0 ≤ (a * c - b ^ 2) / a :=
          div_nonneg hdet (le_of_lt hapos)
        rw [scalar_schur_coefficient a b c (ne_of_gt hapos)]
        exact hratio
      exact (scalar_block_form_nonneg_iff a b c hapos).mpr hschur x y
    · have hazero : a = 0 := le_antisymm (not_lt.mp hapos) ha
      have hb : b = 0 := by
        have : 0 ≤ -(b ^ 2) := by simpa [hazero] using hdet
        nlinarith
      rw [hazero, hb]
      nlinarith [sq_nonneg y]


/-- An affine function with zero-or-positive values on all real inputs
cannot have a nonzero slope. This is the scalar core of the nullspace
compatibility argument for a positive-semidefinite block matrix. -/
theorem affine_nonneg_all_reals_forces_slope_zero
    (k d : ℝ)
    (h : ∀ t : ℝ, 0 ≤ 2 * t * k + d) :
    k = 0 := by
  by_contra hk
  have hbad := h (-(d + 1) / (2 * k))
  have heq : 2 * (-(d + 1) / (2 * k)) * k + d = -1 := by
    field_simp [hk]
    <;> ring
  rw [heq] at hbad
  linarith


/-- If a block quadratic form is nonnegative for every displacement along
a null direction of its fine block, its cross-term with every fixed coarse
direction must vanish. This is the scalar-to-block compatibility lift:
the assumption a = 0 represents the fine-block null direction. -/
theorem block_psd_forces_cross_zero
    (a k d : ℝ)
    (ha : a = 0)
    (h : ∀ t : ℝ, 0 ≤ t ^ 2 * a + 2 * t * k + d) :
    k = 0 := by
  apply affine_nonneg_all_reals_forces_slope_zero k d
  intro t
  simpa [ha] using h t


/-- Vector-indexed lift of the scalar null-direction argument.
The functions represent the fine quadratic coefficient, cross coefficient,
and coarse quadratic coefficient of a block form on arbitrary index types.
This theorem is still an abstract quadratic-slice result: it does not
instantiate these functions with matrices or prove an operator kernel
inclusion. -/
theorem block_quadratic_slice_forces_cross_zero
    {U V : Type*}
    (qA : U → ℝ)
    (cross : U → V → ℝ)
    (qC : V → ℝ)
    (hpsd : ∀ (u : U) (v : V) (t : ℝ),
      0 ≤ t ^ 2 * qA u + 2 * t * cross u v + qC v)
    (u : U) (v : V)
    (hu : qA u = 0) :
    cross u v = 0 := by
  apply block_psd_forces_cross_zero (qA u) (cross u v) (qC v) hu
  intro t
  exact hpsd u v t


/-- For a fixed fine direction with zero fine quadratic coefficient,
positivity of every coarse-direction slice forces the cross coefficient
to vanish for every coarse direction. This packages the universal-v
conclusion needed before introducing an adjoint. -/
theorem block_quadratic_slice_forces_all_cross_zero
    {U V : Type*}
    (qA : U → ℝ)
    (cross : U → V → ℝ)
    (qC : V → ℝ)
    (hpsd : ∀ (u : U) (v : V) (t : ℝ),
      0 ≤ t ^ 2 * qA u + 2 * t * cross u v + qC v)
    (u : U)
    (hu : qA u = 0) :
    ∀ v : V, cross u v = 0 := by
  intro v
  exact block_quadratic_slice_forces_cross_zero qA cross qC hpsd u v hu


/-- If a candidate adjoint vector is characterized by its pairing against
every coarse direction, universal vanishing of that pairing identifies the
candidate with zero. The pairing and adjoint characterization are explicit
parameters: this is the adjoint-uniqueness bridge, not yet an instantiation
with Mathlib's InnerProductSpace or LinearMap.adjoint. -/
theorem universally_zero_pairing_identifies_zero
    {V : Type*}
    (pairing : ℝ → V → ℝ)
    (z : ℝ)
    (hz : ∀ v : V, pairing z v = 0)
    (hseparates : ∀ z : ℝ, (∀ v : V, pairing z v = 0) → z = 0) :
    z = 0 :=
  hseparates z hz

/-- Abstract adjoint consequence: if the adjoint pairing is defined by
pairing (adjointValue u) v = cross u v, then vanishing of the cross term
for every coarse direction forces the adjoint value to vanish, provided
the pairing separates points. -/
theorem universal_cross_vanishing_forces_adjoint_zero
    {U V : Type*}
    (cross : U → V → ℝ)
    (pairing : ℝ → V → ℝ)
    (adjointValue : U → ℝ)
    (hAdjoint : ∀ u v, pairing (adjointValue u) v = cross u v)
    (hSeparates : ∀ z : ℝ, (∀ v : V, pairing z v = 0) → z = 0)
    (u : U)
    (hCross : ∀ v : V, cross u v = 0) :
    adjointValue u = 0 := by
  apply hSeparates
  intro v
  rw [hAdjoint u v]
  exact hCross v


/-! ## Finite-dimensional matrix nullspace compatibility -/

/-- The quadratic form of a real matrix on a finite coordinate space,
written explicitly as a finite sum. -/
def finiteMatrixQuadratic {n : ℕ}
    (A : Fin n → Fin n → ℝ) (x : Fin n → ℝ) : ℝ :=
  ∑ i, x i * (∑ j, A i j * x j)

/-- The cross term induced by a rectangular real matrix between two
finite coordinate spaces. -/
def finiteMatrixCross {n m : ℕ}
    (B : Fin n → Fin m → ℝ)
    (x : Fin n → ℝ) (y : Fin m → ℝ) : ℝ :=
  ∑ j, y j * (∑ i, x i * B i j)

/-- The coarse quadratic form of a real matrix on a finite coordinate space. -/
def finiteMatrixCoarseQuadratic {m : ℕ}
    (C : Fin m → Fin m → ℝ) (y : Fin m → ℝ) : ℝ :=
  ∑ i, y i * (∑ j, C i j * y j)

/-- First concrete finite-dimensional matrix theorem in the IEE Schur
programme.

Let A, B, C be real finite matrices. If the block quadratic form
associated with [[A,B],[Bᵀ,C]] is nonnegative for every pair of coordinate
vectors, then every vector in the coordinate kernel of A has zero B-cross
pairing with every coarse vector.

The kernel condition is stated row-by-row as A*x = 0. The conclusion is
the coordinate form of Bᵀ*x = 0. This theorem does not yet assert the
generalized Schur-complement equivalence or use a library PSD structure. -/
theorem finite_matrix_block_psd_forces_kernel_cross_zero
    {n m : ℕ}
    (A : Fin n → Fin n → ℝ)
    (B : Fin n → Fin m → ℝ)
    (C : Fin m → Fin m → ℝ)
    (hpsd : ∀ (x : Fin n → ℝ) (y : Fin m → ℝ) (t : ℝ),
      0 ≤ t ^ 2 * finiteMatrixQuadratic A x +
        2 * t * finiteMatrixCross B x y +
        finiteMatrixCoarseQuadratic C y)
    (x : Fin n → ℝ)
    (hx : ∀ i, (∑ j, A i j * x j) = 0) :
    ∀ y : Fin m, finiteMatrixCross B x y = 0 := by
  have hqA : finiteMatrixQuadratic A x = 0 := by
    simp [finiteMatrixQuadratic, hx]
  intro y
  apply block_quadratic_slice_forces_cross_zero
    (qA := finiteMatrixQuadratic A)
    (cross := finiteMatrixCross B)
    (qC := finiteMatrixCoarseQuadratic C)
    hpsd x y hqA


/-- The finite-dimensional block-positivity theorem in explicit transpose
kernel form. The conclusion says every coordinate of Bᵀ*x vanishes.
This is the concrete nullspace-compatibility statement, with the transpose
action defined by its finite coordinate sums. -/
theorem finite_matrix_block_psd_forces_transpose_kernel_zero
    {n m : ℕ}
    (A : Fin n → Fin n → ℝ)
    (B : Fin n → Fin m → ℝ)
    (C : Fin m → Fin m → ℝ)
    (hpsd : ∀ (x : Fin n → ℝ) (y : Fin m → ℝ) (t : ℝ),
      0 ≤ t ^ 2 * finiteMatrixQuadratic A x +
        2 * t * finiteMatrixCross B x y +
        finiteMatrixCoarseQuadratic C y)
    (x : Fin n → ℝ)
    (hx : ∀ i, (∑ j, A i j * x j) = 0) :
    ∀ j, (∑ i, x i * B i j) = 0 := by
  have hcross := finite_matrix_block_psd_forces_kernel_cross_zero
    A B C hpsd x hx
  intro j
  have h := hcross (fun k => if k = j then 1 else 0)
  simp [finiteMatrixCross] at h
  exact h


/-! ## Factorized finite-dimensional generalized Schur criterion -/

/-- A finite-coordinate linear shift, represented by a rectangular matrix X. -/
def finiteMatrixShift {n m : ℕ}
    (X : Fin n → Fin m → ℝ) (y : Fin m → ℝ) : Fin n → ℝ :=
  fun i => ∑ j, X i j * y j

/-- The residual quadratic form on the coarse coordinates. -/
def finiteResidualQuadratic {m : ℕ}
    (R : Fin m → Fin m → ℝ) (y : Fin m → ℝ) : ℝ :=
  ∑ i, y i * (∑ j, R i j * y j)

/-- If the block quadratic form admits an exact completed-square
factorization with a finite-matrix shift X and residual R, then its
nonnegativity is equivalent to nonnegativity of the fine and residual
quadratic forms separately.

This is the factorized finite-dimensional generalized Schur criterion.
The separate algebraic obligation is to establish the displayed
completion identity from Aᵀ=A and AX=B (or another valid factorization).
No pseudoinverse is assumed here. -/
theorem finite_block_psd_iff_fine_and_residual_psd
    {n m : ℕ}
    (A : Fin n → Fin n → ℝ)
    (B : Fin n → Fin m → ℝ)
    (C : Fin m → Fin m → ℝ)
    (X : Fin n → Fin m → ℝ)
    (R : Fin m → Fin m → ℝ)
    (hcompletion : ∀ (x : Fin n → ℝ) (y : Fin m → ℝ),
      finiteMatrixQuadratic A x +
        2 * finiteMatrixCross B x y +
        finiteMatrixCoarseQuadratic C y =
      finiteMatrixQuadratic A (fun i => x i + finiteMatrixShift X y i) +
        finiteResidualQuadratic R y) :
    (∀ (x : Fin n → ℝ) (y : Fin m → ℝ),
      0 ≤ finiteMatrixQuadratic A x +
        2 * finiteMatrixCross B x y +
        finiteMatrixCoarseQuadratic C y) ↔
    (∀ z : Fin n → ℝ, 0 ≤ finiteMatrixQuadratic A z) ∧
    (∀ y : Fin m, 0 ≤ finiteResidualQuadratic R y) := by
  constructor
  · intro h
    constructor
    · intro z
      have hz := h z (fun _ => 0)
      simp [finiteMatrixCross, finiteMatrixCoarseQuadratic] at hz
      simpa using hz
    · intro y
      have hy := h (fun i => - finiteMatrixShift X y i) y
      have hzero : (fun i => - finiteMatrixShift X y i + finiteMatrixShift X y i) = fun _ => 0 := by
        funext i
        ring
      rw [hcompletion] at hy
      have hcancel : (fun i => - finiteMatrixShift X y i + finiteMatrixShift X y i) = fun _ => 0 := hzero
      simpa [hcancel, finiteMatrixQuadratic] using hy
      simp [finiteMatrixQuadratic] at hy
      simpa using hy
  · rintro ⟨hA, hR⟩ x y
    rw [hcompletion]
    exact add_nonneg (hA (fun i => x i + finiteMatrixShift X y i)) (hR y)

end YMCoarse001
