# YM-GAP-001 — A Uniform Physical Spectral-Gap Criterion for Four-Dimensional Lattice Yang–Mills

**Research paper and theorem docket — 19 December 2026**  
**Authors:** Matthew Chenoweth Wright and MillieComplex AI  
**Programme:** EFMW / Monolithic LLC  
**Status: THEOREM SPECIFICATION AND CONDITIONAL ANALYSIS. THE REQUIRED YANG–MILLS ESTIMATE IS NOT PROVED. THE CLAY PROBLEM IS NOT CLAIMED SOLVED.**

## Abstract

We isolate one target in the four-dimensional pure Yang–Mills mass-gap problem: a positive lower bound on the physical transfer-Hamiltonian spectrum that remains positive in physical units as the lattice spacing tends to zero and spatial volume tends to infinity. For a fixed compact simple gauge group and Wilson lattice action, let T_{a,L} be the positive transfer operator on the gauge-invariant Hilbert space, normalized so that its vacuum eigenvalue is one. The target estimate is

\[
\left\|T_{a,L}\big|_{\Omega_{a,L}^{\perp}}\right\|
\leq e^{-a\Delta_*},\qquad \Delta_*>0,
\tag{1}
\]

uniformly along a specified continuum tuning and for sufficiently large physical volume. This is the direct full-sector formulation; it avoids inferring a global gap from one selected correlator.

We state the hypotheses needed to pass this estimate to a nontrivial Osterwalder–Schrader continuum reconstruction, explain the distinction between lattice-unit and physical-unit gaps, and identify the main missing analytic input. We also reproduce an exact Gaussian Schur-complement counterexample showing that uniform coercivity of fine conditional fibres does not imply a positive coarse gap. A small executable diagnostic checks that counterexample and the collapse of positive cutoff gaps. These computations validate logical examples only; they do not approximate or prove four-dimensional Yang–Mills dynamics.

The result is a sharply bounded research target and reproducible obstruction package, not a solution of the Clay Millennium problem.

## 1. Problem and scope

The Jaffe–Witten problem asks for a mathematically rigorous construction of a nontrivial four-dimensional quantum Yang–Mills theory for each required compact simple gauge group, together with a strictly positive mass gap in its physical spectrum. The desired reconstructed Hamiltonian H satisfies

\[
H\Omega=0,\qquad
\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty),
\qquad \Delta>0.
\]

Construction of the continuum theory and proof of the gap are distinct obligations. A finite-lattice gap, numerical glueball mass, area law in a restricted regime, or exponential decay in one operator channel does not alone establish the required theorem.

This paper fixes one compact simple group G and the Wilson lattice regulator as the initial setting. Generalization to all required groups is a later obligation. We do not claim that EFMW modifies the Yang–Mills action or supplies a new physical interaction.

## 2. Exact target theorem

Let a continuum tuning be a sequence (a_k, β_k, L_k), where a_k→0, β_k follows the required asymptotically-free scaling trajectory, and the physical spatial side L_k a_k tends to infinity. Let T_k be the positive, self-adjoint, gauge-invariant transfer operator for the Wilson measure at these parameters. Normalize its vacuum eigenvalue to one and write Ω_k for the normalized vacuum vector.

**Target YM-GAP-001.** Prove that there exist Δ_*>0, k_0, and a specified admissible volume regime such that for every k≥k_0,

\[
\sup\operatorname{spec}\left(
T_k\big|_{\Omega_k^\perp}
\right)\leq e^{-a_k\Delta_*}.
\tag{2}
\]

Equivalently, with H_k=−a_k^{-1}\log T_k on the physical sector,

\[
\operatorname{spec}(H_k|_{\Omega_k^\perp})
\subseteq[\Delta_*,\infty).
\tag{3}
\]

The same Δ_* must work along the continuum tuning and the infinite-volume limit. The lattice-unit gap is allowed to shrink like a_k; the physical-unit lower bound is not.

### Hypotheses that must be made explicit

- **H1 — Regulator and positivity:** the Wilson measure and transfer construction are specified, including boundary conditions and the gauge-invariant physical sector; reflection positivity and transfer positivity are proved or cited with exact scope.
- **H2 — Vacuum control:** the vacuum is normalized, isolated at each regulated stage where needed, and the orthogonal complement is defined consistently.
- **H3 — Uniform estimate:** (2) holds with one Δ_*>0 independent of k and the admissible large-volume sequence.
- **H4 — Nontrivial continuum limit:** a subsequential or unique continuum limit exists and is nontrivial; the limit is not a degenerate theory with no physical excitations.
- **H5 — Reconstruction and identification:** the limiting Schwinger functions satisfy the required OS axioms, and the limiting semigroup/Hamiltonian is the one associated with the physical gauge-invariant theory.

**Conditional conclusion.** If H1–H5 hold, and the transfer operators converge in a mode sufficient to preserve the spectral lower bound on the reconstructed physical sector, then the reconstructed Hamiltonian has a positive gap at least Δ_* (or a rigorously controlled lower semicontinuous bound derived from Δ_*).

H3 is the central missing estimate. H4 and H5 are not consequences of H3 and must not be silently assumed.

## 3. Why the full-sector formulation matters

For a physical observable A, a Euclidean two-point function has a spectral representation of the form

\[
C_A(t)=\langle\Omega,A^*e^{-tH}A\Omega\rangle
=\int_{(0,\infty)}e^{-tE}\,d\mu_A(E),
\]

under the relevant domain and reconstruction assumptions. A global gap implies exponential decay. The converse requires a sufficiently rich family of observables whose generated states are dense in the non-vacuum physical sector, with uniform bounds. One selected channel may be orthogonal to low-energy states in another sector.

For that reason, (2) is the primary target. Correlation inequalities are acceptable proof routes only when their observable family is shown to control the full physical sector.

## 4. Physical units and continuum scaling

If a lattice transfer eigenvalue is λ=e^{-aE}, then the corresponding physical energy is E=−a^{-1}\log λ. A bound λ≤e^{-aΔ_*} is therefore exactly a physical energy lower bound E≥Δ_*.

A fixed positive lattice-unit gap is not enough: if λ_k≤q<1 with q independent of a_k, then E_k≥−a_k^{-1}\log q diverges, while a gap of order a_k in the transfer exponent is the relevant scaling. Conversely, a sequence of positive physical cutoff gaps can collapse to zero. The elementary family Δ_k=1/(k+1) is a counterexample to any inference from pointwise positivity to a uniform positive lower bound.

## 5. Exact coarse-field obstruction

Let x∈R^N be fine variables and y∈R^M coarse variables with quadratic action

\[
S(x,y)=\tfrac12
\begin{pmatrix}x\\y\end{pmatrix}^{T}
\begin{pmatrix}A&B\\B^T&C\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix},
\qquad A\succ0.
\]

Integrating out x gives the effective coarse precision

\[
K_{\mathrm{eff}}=C-B^TA^{-1}B.
\]

The bound A⪰λI controls conditional fine fluctuations but does not imply K_eff⪰mI. In the one-dimensional example

\[
S(x,y)=\tfrac12(x+y)^2,
\]

we have A=B=C=1, so the fine conditional precision is one, while K_eff=1−1=0. The coarse direction remains massless.

This is an exact finite-dimensional obstruction to the implication “uniform fine-fibre coercivity ⇒ positive coarse gap.” It is not a model of the full non-Abelian Wilson measure. Its role is logical: any multiscale proof needs a separate coarse-field mass-generation estimate.

## 6. The missing analytic estimate

A candidate sufficient route is a uniform gauge-invariant Poincaré/transfer inequality on the coarse physical sector. For each scale k, let ν_k be the induced coarse measure, H_k^0 its gauge-invariant mean-zero sector, and E_k the Dirichlet or transfer form tied to physical dynamics. Seek

\[
\mathcal E_k(F)\geq \Delta_*\,
\|F\|_{L^2(\nu_k)}^2,
\qquad F\in H_k^0,
\tag{4}
\]

with Δ_*>0 in physical units, uniform in the scale, volume, and continuum tuning. The proof must show that E_k is the physical form, not an arbitrary norm introduced by the coarse-graining procedure.

A complete multiscale derivation must separately establish:

1. **Fibre control:** conditional Poincaré/Dirichlet estimates for fine variables, including the allowed large-field configurations and required boundary data.
2. **Split/upward control:** both terms in the conditional-variance decomposition are bounded with constants that compose across scales.
3. **Coarse mass generation:** (4), or a direct full-sector transfer estimate equivalent to it.
4. **Nontriviality:** the continuum limit retains a nonzero gauge-invariant physical sector.
5. **Limit stability:** all estimates survive the continuum and infinite-volume limits in the topology used for reconstruction.

The exact Gaussian example shows that items 1 and 2 cannot replace item 3.

## 7. Relation to the existing EFMW Yang–Mills series

This docket narrows, rather than supersedes, the existing series:

- YM-001 reconstructed the January 2025 manuscript and identified the circular spectral step.
- YM-004 developed a conditional route from a uniform fixed-physical-scale mixing estimate to a continuum spectral gap, while leaving the four-dimensional estimate open.
- YM-006 proved the exact Gaussian obstruction to deriving a coarse gap from fine-fibre coercivity alone.
- The integrated 12 December synthesis recorded the conditional one-cube route, the version-7 multiscale audit, the SU(2) central-defect sign correction and finite-volume Hessian diagnostics.

The present paper does not erase those findings. It makes the desired endpoint a single full-sector inequality and records the independent conditions needed to reach it. It does not claim that the earlier conditional one-cube route has been discharged.

## 8. Reproducible diagnostic package

The companion script `research/ym-gap-001/diagnostics.py` uses exact rational arithmetic to verify:

- the one-dimensional Schur complement is exactly zero although the fine block is strictly positive;
- positive cutoff gaps 1/(n+1) have no positive uniform lower bound;
- the transfer exponent conversion E=−log(λ)/a is dimensionally consistent for a chosen illustrative pair (a, λ).

These are mathematical/software checks of elementary examples. They do not simulate Yang–Mills, estimate a Wilson-measure probability, or provide evidence for H3.

Run:

```bash
python -m unittest discover -s research/ym-gap-001/tests -v
python research/ym-gap-001/diagnostics.py
```

## 9. Lean formalization boundary

The companion Lean file formalizes only elementary logical countermodels: positive cutoff gaps need not have a positive uniform lower bound, and a visible channel with a gap need not control a larger spectrum. It is not a formalization of the Wilson measure, reflection positivity, OS reconstruction, or the target theorem. Compilation must be performed in the repository's pinned Lean/Mathlib toolchain before any “Lean-verified” label is used.

## 10. Acceptance and stop criteria

YM-GAP-001 is not passed by a finite-lattice calculation, a fit to glueball data, a one-channel correlator, or a proof under an unstated weak-coupling assumption.

**PASS requires:** a peer-checkable derivation of (2) with every constant and quantifier explicit, plus a valid nontrivial continuum reconstruction satisfying the required axioms.

**FAIL for a proposed route:** an explicit counterexample to a claimed implication, loss of uniformity in a, volume, or blocking depth, or dependence on a nonphysical coarse norm.

**UNRESOLVED:** missing estimates, unverified source lemmas, uncompiled formalizations, or hypotheses not discharged.

## 11. Conclusion

The next Yang–Mills theorem target is no longer “show exponential decay somehow.” It is the full-sector, physical-unit transfer contraction (2), uniformly along the continuum and infinite-volume limits. The exact Gaussian obstruction establishes why fine-scale coercivity cannot substitute for coarse mass generation. The central mathematical task remains to prove a nonperturbative, gauge-invariant, scale-uniform coarse estimate and to carry it through a nontrivial OS reconstruction.

**Disposition: YM-GAP-001 SPECIFIED; ELEMENTARY OBSTRUCTIONS REPRODUCIBLE; FOUR-DIMENSIONAL YANG–MILLS ESTIMATE NOT PROVED; CLAY PROBLEM NOT SOLVED.**

## References

1. A. Jaffe and E. Witten, “Quantum Yang–Mills Theory,” Clay Mathematics Institute, official problem description: https://www.claymath.org/wp-content/uploads/2022/06/yangmills.pdf
2. K. G. Wilson, “Confinement of quarks,” *Physical Review D* 10 (1974), 2445–2459. https://doi.org/10.1103/PhysRevD.10.2445
3. K. Osterwalder and E. Seiler, “Gauge Field Theories on the Lattice,” *Annals of Physics* 110 (1978), 440–471. https://doi.org/10.1016/0003-4916(78)90039-8
4. M. Wright and MillieComplex AI, “Yang–Mills Existence and the Mass Gap: A Critical Reconstruction, Conditional Spectral Route, and Multiscale Obstruction Analysis,” 12 December 2026, https://github.com/enuminous/papers/blob/main/Yang-Mills-Existence-Mass-Gap-Integrated-Research-Series-2026-12-12.md
5. M. Wright and Monolithic research synthesis, “YM-006 — Coarse-Field Mass Generation: A Conditional Theorem and a Gaussian Obstruction,” 12 December 2026, https://github.com/enuminous/papers/blob/main/YM-006-Coarse-Field-Mass-Generation-Gaussian-Obstruction-2026-12-12.md
