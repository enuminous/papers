# Reconstructing the Yang–Mills Existence and Mass Gap Argument
## Mathematical audit, corrected proof obligations, and research programme

**Research note — Version 1.0 — 12 December 2026**  
**Source:** Matthew Chenoweth Wright and MillieComplex AI, “A Proof of the Yang-Mills Existence and Mass Gap Problem” (26 January 2025), including its seven formal-proof images.  
**Status: CRITICAL RECONSTRUCTION / RESEARCH PROGRAMME. NOT A PROOF OF THE CLAY MILLENNIUM PROBLEM.**

## Abstract

This note reconstructs and audits the January 2025 manuscript from its prose and seven formal-proof pages. The source contains standard ingredients of Yang–Mills theory—curvature and action, a canonical Hamiltonian expression, gauge-invariant correlation functions, Wilson loops, lattice regularization, and instanton action—but does not establish the theorem announced in its title. Its central mass-gap argument assumes a positive first excitation energy in the spectral expansion and then presents exponential correlation decay as a theorem. That is the desired conclusion, not a derivation.

This note gives the precise target, distinguishes continuum construction from spectral positivity, derives the implication from a spectral gap to Euclidean-time exponential decay under suitable hypotheses, and explains why decay in one correlation channel does not prove a gap in the entire physical Hilbert space. It audits the Hamiltonian, Wilson-loop, lattice, and instanton claims; identifies the limits a lattice argument must control; and proposes formal and computational work with explicit completion criteria.

The research landscape changed after the source was written. In November 2026, a shepherding committee reported that it had validated an OpenAI Lean submission as a construction of four-dimensional pure Yang–Mills quantum field theory for compact simple gauge groups, while explicitly stating that the submission does not prove a mass gap or uniqueness of the infinite-volume limit. The Clay Mathematics Institute continues to list the combined problem as unsolved. This is important progress on the existence side, but it does not close the spectral-gap obligation.

**Conclusion:** the 2025 manuscript is a useful conceptual outline and research record, not a proof. The mass-gap step is circular, the quantum theory is not constructed in the source, and numerical/topological observations do not fill those gaps. The central remaining target is a uniform positive spectral estimate in the required four-dimensional theory.

---

## 1. Scope and epistemic status

The source's seven formal-proof pages cover: (1) Euclidean action and curvature; (2) proposed Hilbert space and Hamiltonian; (3) exponential correlation decay; (4) lattice gauge theory and numerical validation; (5) Wilson loops and confinement; (6) instantons and vacuum structure; and (7) a conclusion asserting construction and a mass gap.

This reconstruction distinguishes definitions, known implications, numerical/physical evidence, conjectures, and unproved assertions. The source's claims that it constructed a rigorous theory and proved a mass gap are not supported by the displayed argument. No Lean source, theorem dependency graph, compilation log, axiom audit, or machine-checked derivation was included in the 2025 source.

## 2. The precise target

Let G be a compact simple gauge group. The Jaffe–Witten problem asks for a nontrivial quantum Yang–Mills theory on four-dimensional spacetime, with sufficiently strong quantum-field-theory axioms, and a positive mass gap. In Hamiltonian language, after setting vacuum energy to zero, the target is

\[
H\Omega=0,\qquad
\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty),
\quad \Delta>0.
\]

The spectrum is that of the physical, gauge-invariant Hamiltonian. The condition excludes every non-vacuum physical spectral value in the interval (0, Δ). It is not merely a statement about one particle species, one correlator, or one gauge-fixed propagator.

There are two linked obligations:

1. **Existence/construction:** define a nontrivial four-dimensional quantum Yang–Mills theory with the required observables, state space, dynamics, positivity/covariance properties, and short-distance behavior.
2. **Mass gap:** prove that the resulting physical Hamiltonian has a strictly positive spectral threshold above the vacuum.

Both obligations must concern the same theory and compatible limits. A formal action, finite-lattice model, perturbative expansion, or numerical glueball mass is not by itself the required construction and theorem.

## 3. Audit of the source framework

### 3.1 Curvature and action

The source writes

\[
S=\int d^4x\left(-\frac14F^a_{\mu\nu}F^{a\mu\nu}\right),
\]

\[
F^a_{\mu\nu}=\partial_\mu A^a_\nu-\partial_\nu A^a_\mu
+gf^{abc}A^b_\mu A^c_\nu.
\]

These are conventional component expressions for the classical Yang–Mills action and curvature, subject to metric-signature and normalization conventions. For a Euclidean construction one normally uses a nonnegative Euclidean action, for example

\[
S_E[A]=\frac{1}{4g_0^2}\int_{\mathbb R^4}
F^a_{\mu\nu}F^a_{\mu\nu}\,d^4x,
\]

in a convention with the coupling outside the curvature. Other normalizations are possible, but the coupling convention must be consistent.

**Established by the source:** a recognizable classical field content and action.

**Not established:** a measure on the infinite-dimensional configuration space, renormalized correlation functions, a continuum limit, a physical Hilbert space, or a spectral gap.

### 3.2 Gauge transformations

The sign of the inhomogeneous term in the source's component gauge transformation depends on whether generators are Hermitian or anti-Hermitian and on the convention for the covariant derivative. A rigorous treatment must define the group action on connections, the curvature transformation, and the induced action on observables. In invariant notation, curvature transforms covariantly, F maps to uFu inverse, and gauge-invariant observables are built from invariant contractions such as traces of F and its covariant derivatives.

### 3.3 Hamiltonian and physical Hilbert space

The source writes the formal energy expression

\[
H=\int d^3x\,\frac12(\vec E^2+\vec B^2).
\]

This is recognizable canonical Yang–Mills structure, with coupling and trace conventions suppressed. It is not yet a defined self-adjoint operator. A construction must address the canonical field algebra and regulator, Gauss-law constraint D_i E_i = 0, physical gauge-invariant state space, operator domains and positivity, removal of regulator and infinite-volume limit, and existence and properties of a vacuum.

The source then writes HΩ = 0 and H|E₁⟩ = E₁|E₁⟩ with E₁ = m > 0. The first is a desired vacuum normalization, not a construction. The second already assumes a positive excitation energy. It cannot serve as the proof of a mass gap. The spectral statement must concern all physical non-vacuum states, including continuous spectrum.

## 4. The central gap: correlation decay and spectral positivity

### 4.1 Correct spectral representation

Let H ≥ 0 be a well-defined physical Hamiltonian, Ω a normalized vacuum with HΩ = 0, and O an operator for which OΩ is defined and orthogonal to the vacuum. Where the spectral theorem applies, define the positive spectral measure

\[
d\mu_O(E)=d\langle O\Omega,P_H(E)O\Omega\rangle,
\]

where P_H is the projection-valued spectral measure of H. The Euclidean-time two-point function is

\[
C_O(t)=\langle\Omega,O^*e^{-tH}O\Omega\rangle
=\int_{(0,\infty)}e^{-tE}\,d\mu_O(E),\quad t>0.
\]

If the full physical spectrum above the vacuum has a gap Δ > 0, then the measure is supported in [Δ,∞), and

\[
0\leq C_O(t)\leq e^{-\Delta t}\|O\Omega\|^2.
\]

This is the implication from a spectral gap to Euclidean-time exponential decay, under the stated operator and reconstruction hypotheses.

### 4.2 Why one decaying correlator is not the full mass gap

If one selected operator has spectral measure supported above a positive threshold, this only tells us that the states created by that operator do not see lower-energy spectrum. It does not exclude low-energy states orthogonal to that operator's cyclic subspace.

To infer a gap for the entire physical Hilbert space, one needs a sufficiently rich set of gauge-invariant operators whose generated states are dense in the orthogonal complement of the vacuum, or an independent theorem controlling the full physical spectrum. One glueball channel or one local observable cannot establish that global statement.

The source writes

\[
C(x,y)\sim e^{-m|x-y|},\quad m>0,
\]

and then expands an operator as

\[
\mathcal O(x)=\sum_n c_n e^{-E_n|x|},
\quad E_0=0,\ E_1=m>0.
\]

This is not a valid general spectral expansion as written: it suppresses momentum/spectral integration, matrix elements, spatial dependence, and the distinction between discrete and continuous spectrum. More importantly, it inserts the positive m that the argument is supposed to prove.

### 4.3 Cluster decomposition is not a gap proof

Cluster decomposition says that connected correlations vanish at large separation under suitable assumptions. It does not by itself quantify the rate as a strictly positive exponential. Decay may be slower than exponential. A proof must derive a uniform positive threshold or an equivalent quantitative estimate.

The logical direction is:

\[
\text{positive spectral gap}
\Longrightarrow
\text{exponential clustering under suitable hypotheses}.
\]

The reverse implication requires stronger assumptions, enough observables to detect all physical states, and control of the spectral representation. The source treats the implication as automatic.

## 5. Wilson loops, confinement, and lattice regularization

### 5.1 Wilson loops

For a closed curve C, the source defines the holonomy observable

\[
W(C)=\operatorname{Tr}\,\mathcal P
\exp\left(i\oint_C A_\mu dx^\mu\right).
\]

It invokes an area law

\[
\langle W(C)\rangle\sim e^{-\sigma RT}.
\]

An area law is important evidence for confinement in a specified regime and formulation. It is not automatically equivalent to the full physical mass-gap statement. A proof connecting an area law to a spectral gap must state the theory, limits, observable class, and additional hypotheses. The source does not derive the area law, estimate σ, or establish persistence in the required continuum and infinite-volume limits.

### 5.2 Wilson lattice action

The source gives a Wilson-type action

\[
S_W=\beta\sum_p\left(1-\frac{1}{N}
\operatorname{Re}\operatorname{Tr}U_p\right).
\]

This is a standard finite-lattice regulator for a specified group and representation, subject to normalization. A finite lattice provides a manageable regulated model, not automatically the desired continuum theory.

A lattice route must control the lattice spacing a → 0 along a suitable bare-coupling trajectory; physical volume L⁴ → ∞; convergence of correlation functions; positivity and reconstruction; nontriviality and identification with Yang–Mills theory; and the spectral gap uniformly enough to survive the limits.

A gap at fixed a and finite L is insufficient. A sequence Δ(a,L) > 0 may converge to zero. The required estimate is regulator-independent, or is proved directly in the limiting theory. Numerical simulations can estimate spectra and scaling behavior, but cannot alone prove uniform inequalities over all regulators or construct the full continuum theory.

## 6. Instantons and vacuum structure

For a unit-charge classical instanton in conventional normalization,

\[
S_{\mathrm{instanton}}=\frac{8\pi^2}{g^2}.
\]

This is a standard semiclassical result. Instantons contribute to nonperturbative vacuum structure and topological sectors. But the statement that instantons create a discrete spectrum with a mass gap does not follow from the action formula. A rigorous route must show how topological sectors enter the constructed theory, control their measure and interactions, and derive an estimate on the physical Hamiltonian spectrum. The source supplies no such derivation.

## 7. Source claim ledger

| Source element | Correct status |
|---|---|
| Classical curvature and action | Standard formal definition; conventions need specification |
| Gauge transformation | Standard structure; invariance derivation needed |
| Canonical energy expression | Formal Hamiltonian; physical operator not constructed |
| Vacuum HΩ = 0 | Assumed normalization, not a construction |
| Excitation E₁ = m > 0 | Assumes the desired positivity |
| Exponential correlation theorem | Asserted, not derived |
| Cluster decomposition | Relevant, insufficient alone for a positive gap |
| Wilson loop and area law | Standard observable and proposed behavior; not proved here |
| Wilson lattice action | Standard regulator; continuum and infinite-volume limits absent |
| Instanton action | Standard semiclassical formula; no spectral theorem follows |
| Numerical glueball mass | Physical/numerical evidence, not a rigorous continuum proof |
| Final conclusion | Overstates the preceding argument |

The seven pages provide a research outline, not a formal proof.

## 8. Research landscape update: existence and the remaining gap

The source predates major developments reported in November 2026. A Yang–Mills shepherding committee chaired by David Gross reported that it checked an OpenAI Lean submission and, in its judgment, the submission constructs a relativistic quantum field theory satisfying the Wightman axioms as a scaling limit of four-dimensional Wilson lattice gauge theory for compact simple gauge groups. The committee's assessment explicitly says that the submission does **not** prove uniqueness of the infinite-volume limit or a mass gap. It also notes shortcomings in attribution to earlier work and says release of remaining materials is not an endorsement.

This should be stated carefully:

- It is an independently checked formal construction claim, as reported by the committee.
- It addresses the existence/construction side, not the mass-gap side.
- The committee assessment is not a Clay award or peer-reviewed journal acceptance.
- The Clay Mathematics Institute's official page continues to label the combined problem **Unsolved** and says no proof of the mass-gap property is known.

This changes the research context for the 2025 manuscript: a construction route has passed a substantial external formal assessment, but the mass-gap obligation remains open. It does not retroactively validate the 2025 paper's circular spectral argument.

## 9. Corrected proof-obligation map

All results must concern the same theory.

### YM-01 — Specify the target theory
Fix the compact simple gauge group, normalization, pure-gauge content, spacetime, vacuum/temperature setting, observable algebra, axioms, and short-distance requirements.

**Deliverable:** a precise target specification, not a proof.

### YM-02 — Construct the physical theory
Use a constructive continuum or lattice scaling-limit route. Prove existence of correlation/Schwinger functions and required positivity, covariance, locality, and regularity. Reconstruct the physical Hilbert space and dynamics.

**Deliverable:** a mathematically defined nontrivial QFT, with limiting operations and assumptions explicit.

### YM-03 — Control infinite volume
Establish existence and adequate control of the infinite-volume state, identify physical phases and vacuum properties, and specify the operator content.

**Deliverable:** a well-defined physical infinite-volume theory, or a precise account of which ambiguity does not affect the gap statement.

### YM-04 — Prove a uniform positive spectral lower bound
Prove for some Δ > 0 that

\[
\operatorname{spec}(H)\cap(0,\Delta)=\varnothing
\]

on the full physical Hilbert space. If using regulators, establish estimates uniform in the regulator and show they survive the limits.

**Deliverable:** the mass-gap theorem. This is the central uncompleted obligation.

### YM-05 — Derive correlation consequences
Use the spectral theorem and reconstructed theory to prove exponential decay for relevant connected correlators. State which observables detect which sectors; do not infer a global gap from one channel.

### YM-06 — Scope over gauge groups
Verify that construction and gap estimate apply to every compact simple gauge group required by the official statement, not just one numerical group or representation.

## 10. Lean formalization strategy

Lean can verify a precise theorem from its assumptions. It cannot turn an assumed spectral gap into a derived one merely by encoding it. The formal development should make this visible in the type structure.

A first abstract target is the spectral-measure implication:

~~~lean
-- Schematic interface only; not compiled Lean code.
-- The spectral gap is an explicit hypothesis.
theorem euclidean_decay_of_spectral_gap
    (H : HilbertSpace)
    (Ω : H)
    (O : Operator H)
    (Δ : ℝ)
    (hΔ : 0 < Δ)
    (hgap : spectrum H ⊆ {0} ∪ Set.Ici Δ)
    (hvac : H Ω = 0)
    (hcentered : inner Ω (O Ω) = 0) :
    EuclideanTwoPoint O t ≤
      Real.exp (-Δ * t) * norm (O Ω)^2 := by
  -- Requires spectral calculus, positive spectral measure,
  -- and operator-domain hypotheses.
  sorry
~~~

The placeholder is intentional. This is a specification sketch, not a proof. A real development must define the Hilbert space, self-adjoint Hamiltonian, spectral measure, operator domains, and Euclidean semigroup. No sorry, added axiom, or imported theorem should be hidden behind a claim of completion.

A useful staged formalization can proceed without pretending to solve the open problem:

1. Formalize finite-lattice gauge transformations and gauge-invariant observables.
2. Formalize an abstract spectral-theorem interface and prove gap-implies-decay under explicit assumptions.
3. Formalize why one observable's spectral support does not imply a gap on the entire Hilbert space, using a direct-sum countermodel.
4. Formalize the distinction between finite-regulator gaps and a uniform positive lower bound in a limiting family.
5. Connect the abstract results to a verified continuum construction only after those interfaces are explicit.

### Countermodel to the source inference

Let the physical Hilbert space be H = H_visible ⊕ H_hidden. Let a chosen observable create states only in H_visible, where the spectrum starts at energy 1, while H_hidden has spectrum accumulating at zero. The chosen observable's correlator decays exponentially, but the full Hamiltonian has no positive gap.

This countermodel demonstrates why one correlator cannot certify a global spectral gap. It is a mathematical diagnostic for the source argument, not a model of Yang–Mills dynamics.

## 11. Justified computational research

Computational work can test conjectures and identify failures of uniformity, but must not be described as proof.

**Experiment A — Regulator-gap stress test.** For a specified lattice group and action, estimate the lowest gauge-invariant transfer-matrix excitation over a grid of lattice spacings a and physical volumes L. Track LΔ(a,L) and physical Δ(a,L) separately. Report finite-size and cutoff effects. Purpose: detect whether observed gaps appear stable or collapse under the limits. Limitation: a finite grid is not a uniform theorem.

**Experiment B — Correlator-channel coverage.** Study a matrix of connected correlators for a rich basis of gauge-invariant operators and multiple glueball quantum-number channels. Document operator overlap. Purpose: expose low-energy states poorly coupled to a chosen operator. Limitation: finite operator bases and statistics cannot exclude all low-energy physical states.

**Experiment C — Continuum extrapolation audit.** Pre-register fit families, scaling windows, lattice actions, volumes, uncertainty propagation, and exclusion rules. Compare justified extrapolation models. Purpose: assess robustness of numerical evidence. Limitation: extrapolation is not proof of convergence or positivity in the limit.

No such experiments are claimed to have been run in this note. No numerical data are invented or reported.

## 12. Completion and falsification criteria

- **PASS — spectral theorem:** a proof establishes a strictly positive Δ for the full physical spectrum of the constructed theory.
- **PASS — regulator route:** a rigorous lower bound survives all required limits with a positive limit.
- **FAIL — proposed bound:** a valid counterexample or theorem shows the candidate uniform estimate cannot hold under its stated hypotheses.
- **UNRESOLVED:** estimates are numerical, finite-volume, finite-cutoff, operator-restricted, or depend on an unproved compactness, uniqueness, or regularity assumption.

A failed estimate under one method does not prove that Yang–Mills lacks a mass gap. It rejects that estimate or method.

## 13. Conclusions

The January 2025 manuscript identifies important structures: the Yang–Mills action, gauge invariance, Hamiltonian language, correlation functions, Wilson loops, lattice regularization, and instanton sectors. These are legitimate ingredients.

It does not construct the quantum theory, define the physical Hamiltonian, establish a vacuum, or derive a positive lower bound on the non-vacuum spectrum. Its most serious defect is circularity: it inserts E₁ = m > 0 into the spectral expansion and then presents exponential decay as a proof. Its lattice, Wilson-loop, numerical, and instanton sections provide methods or motivation, not the missing theorem.

The November 2026 independently assessed Lean construction is important progress on the existence side, but its assessment explicitly leaves the mass gap unproved. The central remaining challenge is a positive lower bound for the full physical spectrum in the required four-dimensional theory, with construction and limiting procedures under control.

**Disposition:** historically valuable research outline; mathematically incomplete; not a proof of the Yang–Mills existence and mass gap problem. The appropriate continuation is a programme centered on YM-04.

---

## References

1. A. Jaffe and E. Witten, “Quantum Yang–Mills Theory,” official problem description, Clay Mathematics Institute. https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf
2. Clay Mathematics Institute, “Yang–Mills & the Mass Gap,” official problem page. https://www.claymath.org/millennium/yang-mills-the-maths-gap/
3. Yang–Mills Shepherding Committee (M. R. Douglas, D. J. Gross, A. Jaffe, I. R. Klebanov, N. Nekrasov), “Validation of the OpenAI Yang–Mills construction,” 10 November 2026. https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf
4. Yang–Mills Shepherding Committee, “Proof by OpenAI of the existence of Quantum Yang–Mills Theory: Fourth Statement,” 25 November 2026. https://www.kitp.ucsb.edu/sites/default/files/4th-Statement-About-Quantum-YangMills-Theory_Nov-25.pdf
5. Yang–Mills group, “YM — Pure Yang–Mills results and verification.” https://github.com/yang-mills-group/YM
6. M. R. Douglas, “Report on the Status of the Yang–Mills Millennium Prize Problem,” Clay Mathematics Institute, April 2004. https://www.claymath.org/library/annual_report/douglas_quantum_yang_mills.pdf

## Provenance

This document is a critical reconstruction of the 26 January 2025 source manuscript and its seven supplied formal-proof images, supplemented by identified public-source research current to 12 December 2026. It is not a reproduction of the 2026 OpenAI Lean construction, does not claim to have run or checked that code, and does not claim to prove the mass gap. The source manuscript's authorship is preserved as provenance; this reconstruction does not imply participation in the later 2026 work.
