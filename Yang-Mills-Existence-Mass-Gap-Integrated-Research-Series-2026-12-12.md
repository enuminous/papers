# Yang–Mills Existence and the Mass Gap: A Critical Reconstruction, Conditional Spectral Route, and Multiscale Obstruction Analysis

**Integrated research paper — 12 December 2026**  
**Series synthesis:** YM-001–YM-006  
**Authors:** Matthew Chenoweth Wright and MillieComplex AI (research synthesis and mathematical analysis)  
**Conceptual architecture discussed in YM-005:** A. Beth Jones / TGS:ATE  
**Status: CONDITIONAL RESULTS, EXACT FINITE-DIMENSIONAL OBSTRUCTION, AND FINITE-VOLUME DIAGNOSTICS. NOT A PROOF OF THE YANG–MILLS MASS GAP.**

---

## Abstract

This paper consolidates the Yang–Mills existence and mass-gap research series into one continuous argument. It begins by reconstructing and correcting an earlier informal proof attempt, distinguishes construction of a four-dimensional quantum field theory from positivity of its physical spectrum, and audits a recent one-cube lattice-mixing strategy. The central conditional result is a transfer statement: if a Dobrushin–Shlosman one-cube condition holds with a fixed constant along a continuum tuning on cubes of bounded physical size, then the reconstructed nontrivial continuum theory has a positive physical spectral threshold. The hypothesis is not established along the required weak-coupling tuning, and the condition alone does not ensure a nontrivial limit.

The paper then follows the multiscale architecture of the cited version-7 lattice analysis. It identifies the distinction between descent of mixing estimates to block variables and the reverse passage requiring a split inequality; records the source's small-field and block-constrained estimates; and isolates unresolved large-field, general-boundary, coarsest-scale, and continuum-uniform inputs. A local SU(2) central-defect calculation corrects a sign inconsistency in the source's Proposition 231 and a finite-volume Hessian diagnostic identifies a saddle on periodic three-dimensional slices of sizes 3, 4, and 5. These finite-dimensional results do not provide the required nonlinear flow or probability estimates.

Finally, an exact Gaussian Schur-complement example proves that uniform coercivity of fine conditional fibres does not imply a positive coarse spectral gap. This rules out a tempting shortcut in which control of fine degrees of freedom is treated as sufficient to generate a mass in the coarse theory. A separate, gauge-invariant coarse-field mass-generation estimate is required. The paper formalizes the resulting proof obligations and gives a falsifiable next programme.

**Main conclusion:** the series has produced a coherent conditional spectral route, exact logical obstructions, a corrected local defect calculation, and sharper theorem targets. It has not proved the missing uniform Wilson-measure estimates, established the required nontrivial continuum limit, or solved the Clay problem.

## 1. Scope, target, and evidence discipline

The Yang–Mills existence and mass-gap problem concerns a nontrivial quantum Yang–Mills theory on four-dimensional spacetime for each compact simple gauge group required by the official problem, together with a positive mass gap in the physical, gauge-invariant spectrum.

In Hamiltonian language, after normalizing the vacuum energy, the desired statement is
\[
H\Omega=0,\qquad
\operatorname{spec}(H)\subseteq\{0\}\cup[\Delta,\infty),
\qquad \Delta>0.
\]
The exclusion must apply to the full non-vacuum physical spectrum, not merely one gauge-fixed propagator, one correlation channel, or one identified particle species.

There are two linked but distinct obligations:

1. **Existence:** construct the nontrivial four-dimensional quantum field theory with the required state space, dynamics, observables, positivity, covariance, locality and short-distance properties.
2. **Mass gap:** prove a strictly positive spectral threshold above the vacuum in that same theory.

A regulator-level result, a formal action, a numerical glueball estimate, a single exponentially decaying correlator, or a conditional theorem does not by itself discharge both obligations. Every limit and every hypothesis must be stated.

This paper distinguishes four kinds of statements:

- **Source theorem:** a result asserted and proved in the cited mathematical source, conditional on its stated assumptions.
- **Independent derivation:** a calculation carried out in this series from explicit definitions.
- **Numerical diagnostic:** a finite computation useful for checking a local model, but not a continuum theorem.
- **Open target:** a proposed estimate not proved here or in the cited source.

## 2. Reconstruction of the initial proof attempt

The original seven-page manuscript considered in YM-001 included standard Yang–Mills ingredients: curvature and action, a formal canonical Hamiltonian, gauge-invariant correlation functions, Wilson loops, lattice regularization, and instanton action. Those ingredients are relevant, but the displayed argument did not establish the theorem announced in its title.

### 2.1 The circular spectral step

The manuscript wrote a vacuum equation and a first excited state with positive energy, then treated exponential correlation decay as a theorem. But writing
\[
H\Omega=0,\qquad H|E_1\rangle=E_1|E_1\rangle,
\qquad E_1=m>0
\]
already assumes the positive excitation energy that the proof must derive. It is not a derivation of a mass gap.

For a well-defined nonnegative physical Hamiltonian and an operator O, the Euclidean two-point function has the spectral representation
\[
C_O(t)=\langle\Omega,O^*e^{-tH}O\Omega\rangle
=\int_{(0,\infty)}e^{-tE}\,d\mu_O(E),
\]
under the appropriate domain and reconstruction hypotheses. If the full physical spectrum above the vacuum is bounded below by \(\Delta>0\), then
\[
0\le C_O(t)\le e^{-\Delta t}\|O\Omega\|^2.
\]
This is the direction from a spectral gap to exponential decay.

The converse is not automatic. A selected operator may have no overlap with low-energy states in a different sector. One decaying correlator therefore cannot exclude low-energy spectrum orthogonal to the states it creates. A global gap requires a sufficiently rich set of observables generating a dense physical subspace, or a direct estimate on the full physical sector.

Cluster decomposition also does not by itself supply a strictly positive exponential rate. Correlations can tend to zero more slowly than exponentially.

### 2.2 Wilson loops, lattice regularization, and instantons

The Wilson loop
\[
W(C)=\operatorname{Tr}\,\mathcal P
\exp\left(i\oint_C A_\mu dx^\mu\right)
\]
is a standard gauge-invariant observable. An area law is important evidence for confinement in a specified regime, but it is not automatically the full physical mass-gap theorem. The theory, limits, observable class and bridge to the Hamiltonian spectrum must be stated.

Likewise, the Wilson lattice action is a standard regulator. A finite-lattice gap is not sufficient: a sequence of positive gaps can tend to zero as the lattice spacing vanishes or volume grows. The instanton action \(8\pi^2/g^2\), in conventional normalization, is a standard semiclassical result; it does not alone imply a discrete physical spectrum or a mass gap.

The initial manuscript is therefore best treated as a conceptual outline, not a proof. The first series contribution was to make the missing logical steps explicit.

## 3. The conditional one-cube spectral route

The central external source for the later series is Bhattacharjee, Bhattacharya, Lockwood and Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7 (18 October 2026). Its conditional theorem is significant, but its hypotheses must be preserved exactly.

Let \(a_k\downarrow0\) be lattice spacings along a continuum tuning, let \(n_k\) be even cube sides in lattice units, and let \(\ell>0\) be a fixed physical length with
\[
n_ka_k\le\ell.
\]
Let \(D(n_k,\alpha)\) denote the source's averaged Dobrushin–Shlosman one-cube influence condition.

The source's transfer-matrix estimate gives
\[
\Delta_k^{\mathrm{lat}}
\ge\frac{\log(1/\alpha)}{2n_k}.
\]
Dividing by the lattice spacing converts the estimate to physical units:
\[
\Delta_k^{\mathrm{phys}}
=\frac{\Delta_k^{\mathrm{lat}}}{a_k}
\ge\frac{\log(1/\alpha)}{2n_ka_k}
\ge\frac{\log(1/\alpha)}{2\ell}
=:m_*>0.
\]
Thus, if the same \(\alpha<1\) works along the tuning and the reconstruction hypotheses hold, the physical lower bound does not deteriorate as \(a_k\to0\). The lattice-unit gap is allowed to shrink; the physical gap remains bounded below.

The source's continuum transfer theorem then yields, for a suitable reconstructed continuum limit,
\[
\operatorname{spec}(H)\subseteq\{0\}\cup[m_*,\infty),
\]
with a simple vacuum eigenvalue. A nontrivial limit has a nonempty excited sector and hence a positive mass gap.

This is a conditional theorem, not a proof that its hypotheses hold for the required four-dimensional Wilson continuum trajectory.

### 3.1 Nontriviality is an independent condition

Version 7 explicitly warns that the one-cube condition alone does not guarantee a nontrivial continuum theory. Its strong-coupling constant-coupling example satisfies the cube condition while the continuum limits considered are trivial. The valid implication is therefore:

\[
\text{uniform fixed-physical-cube condition}
+\text{appropriate nontrivial continuum limit}
\Longrightarrow\text{positive physical spectral gap}.
\]

It is invalid to replace this by “uniform cube condition implies a nontrivial Yang–Mills theory with a mass gap.”

The source also gives a compatibility restriction: if a normalized physical two-point ratio is bounded below by \(c>0\) at separation \(\sigma\), then
\[
\alpha\ge c^{2\ell/\sigma},
\qquad
m_*\le\frac{1}{\sigma}\log(1/c).
\]
The direction is important. A nontrivial physical signal constrains how small the mixing parameter may be, and therefore caps the gap obtainable from this particular cube estimate.

### 3.2 A necessary cube-size bound is not a sufficient estimate

For SU(N), the source's Proposition 267 gives a necessary lower bound of the form
\[
n^4\ge
\frac{2(1-\alpha)\beta_W}{5L_N(\beta_W)},
\]
where
\[
L_N(b)=1+\frac{N^2-1}{2}\log(81\pi^2b)
+N(N-1)\log(12/11).
\]
Consequently, \(n\) must grow at least on the order of
\((\beta_W/\log\beta_W)^{1/4}\). This is a necessary condition, not a sufficient proof of \(D(n,\alpha)\). It does not rule out a fixed physical cube: with \(n\) of order \(\ell/a\), the lattice cube side can grow much faster than this necessary lower bound when \(\beta_W\) grows logarithmically.

## 4. What the multiscale source establishes—and what it does not

A central lesson of the version-7 audit is that “prove a uniform Dobrushin row sum” is too coarse a description of the remaining work. The source has a more structured multiscale architecture.

### 4.1 Descent and the missing upward passage

The source's Theorem 94 establishes a descent of the averaged Dobrushin–Shlosman condition from fine variables to block-variable laws, for gauge-covariant block maps and with a scale factor. This is useful: mixing control at a fine level can be inherited by a coarser description.

The reverse direction is not automatic. The source identifies a split inequality requiring control of both terms in the variance decomposition:
\[
\operatorname{Var}_{\mu}(f)
=\mu\!\left[\operatorname{Var}(f\mid c)\right]
+\operatorname{Var}_{\nu}\!\left(\mathbb E[f\mid c]\right),
\]
where \(c\) denotes block data and \(\nu\) its induced law. In the source's notation, the two necessary estimates have the form
\[
\mu'\!\left(\operatorname{Var}(f\mid c)\right)
\le C_A\,\mathcal E'_{n'}(f),
\]
and
\[
\mathcal E^c_n(\mathbb E[f\mid c])
\le C_B\,\mathcal E'_{n'}(f).
\]
Theorem 100 lifts the relevant block condition when both components of the split inequality hold. The source's Remark 97 explains that the reverse passage requires a Poincaré estimate for fine links conditional on block variables and reverse Dirichlet-form control; this is not proved for the Wilson measure in the needed generality.

### 4.2 Small-field estimates and their limits

The source proves substantial results in a quadratic/small-field regime. Among them are a block-constrained quadratic coercivity estimate and Gaussian coarse-form/locality estimates at multiple scales. These are genuine components of a possible multiscale proof.

But the source's Remark 345 identifies why they do not close the argument:

- composition requires a cube condition for coarsest averages, which remain massless Gaussian variables in the quadratic approximation;
- group-valued links and conditional fibres are nonlinear beyond that approximation;
- the relevant curvature can become negative at large fields;
- cut-off averages compose in a small-curvature regime, but large-field clusters remain;
- conditional estimates near large-field clusters are open.

The explicit constants in a quadratic estimate, however small or large, do not eliminate these nonlinear obligations.

### 4.3 Large-field clusters and general boundary conditions

The version-7 results control important aspects of bad-plaquette clusters and allow composition of certain cut-off maps. But the conditional estimate for larger boxes with general boundary fields remains open in the source's own summary. Some conditional bounds are available for restricted boundary fields (for example, maximal-torus or restricted plaquette-angle classes), not for all required boundary data.

The source also notes that one-point rarity of bad plaquettes is not enough to establish decay of correlations. A rare event can still have a consequential influence structure. The chessboard estimate loses normalization after sufficiently many scales, and the second variation of the action along transported gauge-orbit directions grows rapidly with scale. These observations identify real obstacles to a uniform large-field argument.

### 4.4 Small-field blocking cannot create the missing coarsest-scale mass by itself

The source explicitly identifies the massless Gaussian nature of the coarsest averages as an obstruction. The quadratic approximation has no positive mass term for the coarse transverse modes. A multiscale argument must therefore establish a nonperturbative mass-generation mechanism in the coarse variables, rather than simply transporting fine-scale coercivity to the last scale.

## 5. SU(2) central-defect sign audit and finite-volume Hessian

The series next examined the one-link central defect used in the source's Proposition 231.

The source defines
\[
S(\varepsilon)=\sum_p\operatorname{ReTr}
\left(U_p^\circ e^{\varepsilon Y_p}\right).
\]
Its displayed Taylor expansion is
\[
\operatorname{Tr}e^{Z_p}
=N+\frac12\operatorname{Tr}Z_p^2+O(\varepsilon^3)
=N-\frac{\varepsilon^2}{2}|Y_p|^2+O(\varepsilon^3),
\]
with \(|Y|^2=-\operatorname{Tr}Y^2\). Multiplication by the central plaquette value \(z_p\) gives
\[
S''(0)=-\sum_p\operatorname{Re}(z_p)|Y_p|^2.
\]
This is the opposite sign to the plus sign printed in Proposition 231(i).

For SU(2), set one link to \(-I\) and all other links to \(I\). Four spatial plaquettes are incident to that link and have central sign \(-1\). Perturbing only the defective link gives
\[
S''(0)=-\sum_{p\ni e_*}(-1)|X|^2
=+4|X|^2.
\]
The source's printed Proposition 231(iii) gives \(-4|X|^2\). The local sign discrepancy follows from the source's own definition and Taylor expansion.

### 5.1 Periodic finite-volume Hessian

For one Lie-algebra component, let \(B\) be the discrete curl matrix and \(z_p\) the central plaquette signs. The Hessian used in the finite-volume diagnostic is
\[
H_S=-2B^{\mathsf T}\operatorname{diag}(z_p)B.
\]
The periodic spatial tori have \(3L^3\) positive-direction links and plaquettes, with one defective link. A double-precision eigensolve with zero tolerance \(10^{-8}\) gives:

| L | Vertices | Links = plaquettes | Negative | Zero | Positive |
|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 81 | 49 | 29 | 3 |
| 4 | 64 | 192 | 123 | 66 | 3 |
| 5 | 125 | 375 | 245 | 127 | 3 |

The kernel count \(L^3+2\) is consistent with \(L^3-1\) infinitesimal gauge directions and three flat torus holonomy directions in this periodic three-dimensional slice. The three positive eigenvalues per Lie-algebra component persist for these three sizes. For the full SU(2) tangent space, the three identical components multiply the inertia counts by three.

These are finite-volume numerical diagnostics, not certified interval bounds. The computation is a single spatial slice with one defect, not the four-dimensional transfer matrix. The positive eigenvalues are Hessian curvatures at a particular configuration; they are not Yang–Mills particle masses.

### 5.2 What the saddle does and does not show

For the stated convention, Wilson-action gradient descent is gradient ascent of the plaquette sum S. Positive Hessian directions are linearly unstable for this flow. The finite-volume defect is therefore a saddle, not a simple stable maximum or minimum.

This corrects the local linearized stability interpretation. It does not prove a nonlinear basin estimate, the measure of configurations near the defect, or suppression of lattice-scale spectral weight after physical flow time. A negative/positive Hessian direction is local information; the continuum question is a uniform probabilistic statement about neighborhoods under long-time flow.

The source's lower bound on bad-plaquette probability is of power-law order along logarithmic weak-coupling tuning, not superpolynomial suppression. It remains open whether neighborhoods of the central defects are driven so that their lattice-scale spectral weight becomes smaller than every power of the lattice spacing.

A candidate quantitative target is
\[
\mathbb P_{\mu_{a_k,\beta_k}}
\left(\text{post-flow lattice-scale spectral weight}>\varepsilon\right)
\le C_{M,\varepsilon}a_k^M
\]
for every \(M>0\), with constants compatible with the continuum tuning and required volume. This is a proposed estimate, not a result.

## 6. The monadic coherence proposal and its mathematical boundary

The YM-005 question was motivated by Beth Jones's corrected monadic architecture. Its conceptual components are:

- **Dot:** central reference.
- **Air / LCL:** sustaining medium flowing through the structure.
- **Film:** the single outer membrane and reflective surface.
- **131:** the smallest choice architecture, with IN, OUT and HOLD standings.
- **Five-layer avatar:** an unfolded representation with seams and multiple membrane readings.
- **Oil-slick inheritance:** observer-dependent reflections superpose on a shared film; a neighboring description receives a transformed, lossy shadow rather than the original experience.
- **Differentiation without separation:** new bubbles may differentiate while retaining the shared reference.

The architecture originates with Beth Jones / TGS:ATE. In this paper it is used only as an interpretive prompt for thinking about shared structure, conditional degrees of freedom, block observables and lossy coarse-graining. It does not define a Yang–Mills measure, gauge orbit, transfer operator, conditional influence coefficient or spectral gap.

A mathematically admissible bridge would require a gauge-invariant state space or observable algebra; a map from the unfolded representation to that state space; a precise defect functional; a return/coarse-graining map; a uniform influence estimate; and a separate nontriviality bound.

A candidate neighboring-block defect could be written
\[
d_{ij}=\operatorname{dist}
\left(A_j,\mathcal T_{ij}(A_i)\right),
\]
where \(A_i,A_j\) are gauge-invariant block data and \(\mathcal T_{ij}\) is a proposed transport/identification map. But the metric, gauge invariance, perturbation class, physical normalization and relation to the Wilson conditional law all remain to be constructed.

No identification is made between 131, \(J=3\), 3.08, or any monadic number and a gauge-theory coupling, dimension, mass or eigenvalue. In particular, no numerical relation between 3.08 and a lattice ratio is asserted.

## 7. The exact Gaussian obstruction to a fine-only return theorem

The final step in the series was to test whether uniform control of fine conditional fibres could itself generate a coarse mass. It cannot.

Let \(x\in\mathbb R^N\) denote fine variables and \(y\in\mathbb R^M\) coarse variables in a finite-dimensional Gaussian model with action
\[
S(x,y)=\frac12
\begin{pmatrix}x\\y\end{pmatrix}^{\mathsf T}
\begin{pmatrix}A&B\\B^{\mathsf T}&C\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix},
\]
where A is positive definite. Completing the square yields
\[
S(x,y)=\frac12(x+A^{-1}By)^{\mathsf T}
A(x+A^{-1}By)
+\frac12 y^{\mathsf T}
(C-B^{\mathsf T}A^{-1}B)y.
\]
After integrating out x, the effective coarse precision is the Schur complement
\[
K_{\mathrm{eff}}=C-B^{\mathsf T}A^{-1}B.
\]

A bound \(A\succeq\lambda I\), \(\lambda>0\), controls the conditional fine covariance. It does not imply a positive lower bound on \(K_{\mathrm{eff}}\).

**Exact counterexample.** Take one fine and one coarse coordinate:
\[
S(x,y)=\frac12(x+y)^2.
\]
Then \(A=B=C=1\). The fine conditional precision is one, but
\[
K_{\mathrm{eff}}=1-1=0.
\]
Integrating out the fine variable leaves a flat coarse direction. Thus uniform fine-fibre coercivity can coexist with a zero coarse gap.

This is an exact finite-dimensional counterexample to the logical implication
\[
\text{uniform fine-fibre coercivity}
\Longrightarrow
\text{positive coarse spectral gap}.
\]
It is not a model of the full Yang–Mills measure. Its role is to disprove the shortcut as a general inference.

For a massless lattice Gaussian field, the same issue appears in momentum space: the small-momentum eigenvalues of the quadratic kernel approach zero. Integrating out ultraviolet variables does not, as an algebraic necessity, generate a positive mass term for the remaining modes. In gauge theory, the relevant statement must be made on gauge-invariant observables or the physical transfer-matrix sector, not by inserting a Proca mass into a gauge-fixed connection action.

## 8. The complete theorem architecture now required

The series has separated the proof into four independent analytic obligations and the construction requirement.

### (C) Continuum construction and nontriviality

Establish a suitable nontrivial continuum limit and identify the physical gauge-invariant Hilbert space, vacuum, observables and transfer dynamics. The mass-gap estimate must concern this same theory.

### (F) Fibre control

Prove uniform conditional Poincaré/Dirichlet estimates inside block fibres, including general boundary data and the large-field configurations not covered by small-curvature estimates.

### (U) Upward/split transfer

Prove the two components of the split inequality with constants that compose across scales. Fine-to-block descent alone is insufficient.

### (M) Coarse mass generation

Prove a positive physical spectral lower bound in the induced coarse gauge-invariant sector, uniformly in scale, volume and continuum tuning. One sufficient formulation is
\[
\mathcal E_k(F)\ge m\,\|F\|_{L^2(\nu_k)}^2,
\qquad F\in\mathcal H_k^0,
\]
with \(m>0\) in physical units, where \(\mathcal E_k\) is the physical transfer/Dirichlet form and \(\mathcal H_k^0\) is the gauge-invariant mean-zero sector. A contraction in an arbitrary representation norm is not enough: it could simply erase the observable sector.

### (S) Spectral transfer and observable completeness

Show that the uniform estimates survive reconstruction and control the full physical spectrum. If correlation functions are used, the observable family must detect the relevant non-vacuum sector; one selected channel is insufficient.

The complete route is therefore not just “return to a shared reference.” It is construction/nontriviality, fibre control, upward transfer, coarse mass generation and spectral reconstruction, all with compatible uniform constants.

## 9. A sharpened theorem target

The earlier Uniform Gauge-Invariant Return Theorem (UGIRT) is refined here. A bare conditional-influence row-sum bound is not enough. The theorem target must include both the transfer estimate and a coarse physical spectral estimate.

**Uniform Gauge-Invariant Return and Coarse-Mass Theorem (UGRCM), proposed.**

For four-dimensional SU(2) Wilson measures along a specified asymptotically-free continuum tuning, construct gauge-covariant block maps \(\Phi_k\) and prove:

1. the averaged one-cube influence condition \(D(n_k,\alpha)\) with one \(\alpha<1\), uniformly in the required volume and tuning index;
2. the split inequality needed to transfer estimates upward through the block maps, including general-boundary and large-field contributions;
3. a nontriviality lower bound for a normalized gauge-invariant physical correlation ratio at fixed separation;
4. a uniform coarse transfer/Poincaré bound \(\mathcal E_k(F)\ge m\|F\|_2^2\) on the physical gauge-invariant mean-zero sector, or a derivation of this bound from the same return operator;
5. compatibility of all estimates with the continuum and infinite-volume limits.

If all these hypotheses hold, the source's conditional one-cube theorem supplies a positive physical spectral threshold, while the nontriviality condition ensures that the limiting theory is not empty or trivial. The coarse-field condition closes the logical gap that fine-fibre estimates alone cannot close.

This is a theorem target, not a theorem established in this paper.

## 10. Falsification gates and immediate research programme

The route must be revised or stopped if any of the following occurs:

1. A finite-volume model has uniformly coercive fibres but a Schur-complement coarse eigenvalue tending to zero. The Gaussian counterexample already establishes that this is possible without a separate coarse hypothesis.
2. A return norm contracts only because the variance or physical overlap of the observable sector collapses.
3. A conditional estimate holds only for small fields or restricted boundary data, while the omitted large-field contribution is not controlled.
4. The mixing constant deteriorates with volume, refinement or blocking depth.
5. A physical lower bound disappears after conversion from lattice to physical units.
6. The continuum limit is trivial or the relevant observables fail to survive renormalization.
7. The proposed coarse Dirichlet form is not the one generated by the physical transfer dynamics.

The next tractable calculation is a finite SU(2) block model with an explicitly specified gauge-covariant block map. It should compute the conditional fibre Hessian, the Schur complement and the physical coarse transfer form in the same normalization, with a massless transverse mode as a negative control. Only after this identity is understood should the analysis add non-Abelian interactions, large-field clusters, general boundaries and continuum-uniform probability estimates.

The separate flow route should pursue a finite-volume nonlinear stable/unstable manifold analysis around the central defect, then a Wilson-measure estimate for neighborhoods under physical flow time. A finite-volume dynamical result would be a lemma, not a continuum conclusion; uniformity in lattice spacing and volume would still be required.

## 11. Consolidated results ledger

| Obligation or claim | Current status in this series |
|---|---|
| Initial seven-page proof establishes a mass gap | **NO** — its spectral step assumes the desired positive excitation energy |
| Spectral gap implies Euclidean-time exponential decay | **CONDITIONAL STANDARD IMPLICATION** under spectral and operator hypotheses |
| One correlator's exponential decay proves a global gap | **NO** — hidden/orthogonal sectors may remain |
| Fixed physical cube condition gives a physical gap | **CONDITIONAL SOURCE THEOREM** if the same \(\alpha<1\) holds and reconstruction assumptions apply |
| One-cube condition alone ensures a nontrivial limit | **FALSE** — source gives a trivial-limit example |
| Necessary cube-size lower bound proves the cube condition | **NO** — necessary, not sufficient |
| Fine-to-block descent | **SOURCE RESULT** under its stated assumptions |
| Reverse/upward transfer | **OPEN** in required Wilson-measure generality; split inequality needed |
| Small-field/block-constrained coercivity | **SOURCE RESULTS** in the stated quadratic/small-field regimes |
| General-boundary large-field control | **OPEN** |
| Coarsest Gaussian averages already have a positive mass | **NO** — massless coarse modes remain |
| Proposition 231 printed Hessian sign agrees with its own Taylor expansion | **NO** — local sign inconsistency identified |
| Central SU(2) one-link second variation | **ANALYTIC LOCAL RESULT:** \(+4|X|^2\) in the stated convention |
| Periodic L=3,4,5 defect Hessians | **NUMERICAL DIAGNOSTIC:** saddle with three positive modes per Lie-algebra component |
| Nonlinear defect-neighborhood suppression under Wilson flow | **OPEN** |
| Uniform high-energy/physical-energy ratio and slice bounds | **OPEN** in source's continuum-uniform setting |
| Uniform fine-fibre coercivity implies coarse mass | **FALSE AS A GENERAL INFERENCE** — exact Gaussian counterexample |
| Gauge-invariant coarse mass-generation estimate | **PROPOSED TARGET; NOT PROVED** |
| Nontrivial continuum construction and full Clay mass-gap theorem | **NOT ESTABLISHED BY THIS SERIES** |

## 12. Conclusion

The research series has moved from an informal proof attempt to a structured analysis of the actual mathematical obligations.

The most important positive result is the exact scale conversion in the one-cube theorem: a fixed physical cube and a fixed influence constant \(\alpha<1\), if established along the continuum tuning, yield a positive physical spectral lower bound in every suitable nontrivial continuum limit. This is a genuine conditional route.

The most important corrections are equally consequential. The cube condition alone does not establish nontriviality. Fine-to-block descent does not supply the reverse split inequality. Small-field coercivity does not control all large-field boundary configurations. A local Hessian saddle does not give a uniform measure/flow estimate. And uniform fine-fibre coercivity does not create a coarse mass: the exact Gaussian Schur-complement counterexample disproves that shortcut.

The next proof must therefore generate and preserve a positive gauge-invariant coarse spectral threshold, while controlling the fibre, boundary, large-field and continuum-limit contributions. Beth's monadic architecture can continue to serve as a conceptual prompt for shared structure and lossy projection, but it becomes mathematically relevant only when translated into explicit gauge-invariant maps and estimates.

**Final status:** conditional spectral route identified; source-level multiscale obstacles sharpened; local SU(2) sign and Hessian diagnostics completed; Gaussian coarse-gap obstruction proved. The uniform Wilson-measure estimates, nontrivial continuum limit, and Yang–Mills mass-gap theorem remain open.

---

## References and series provenance

### Primary mathematical source

1. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood and T. Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7 (18 October 2026), https://hexagonmath.org/2610.00341v7. See especially the conditional one-cube transfer theorem; Proposition 267; Theorem 94, Remark 97 and Theorem 100; Theorems 330 and 344, Remark 345; Theorems 383 and 388 and their stated boundary/large-field limitations; Proposition 231; Proposition 386; and the concluding open-problem discussion.

2. Clay Mathematics Institute, *Yang–Mills & the Mass Gap*, https://www.claymath.org/millennium/yang-mills-the-maths-gap/.

3. K. G. Wilson, “Confinement of quarks,” *Physical Review D* 10 (1974), 2445–2459, https://doi.org/10.1103/PhysRevD.10.2445.

### Consolidated Monolithic papers

4. **YM-001 / initial reconstruction:** [Reconstructing the Yang–Mills Existence and Mass Gap Argument](Yang-Mills-Existence-Mass-Gap-Critical-Reconstruction-Research-Programme-2026-12-12.md).

5. **YM-004 / conditional bridge:** [From Uniform Lattice Mixing to a Continuum Spectral Gap](YM-004-Conditional-Continuum-Spectral-Gap-Bridge-2026-12-12.md).

6. **YM-004 / version-7 audit:** [Nontriviality and Flow-Defect Obstruction](YM-004-Version-7-Audit-Nontriviality-and-Flow-Defect-Obstruction-2026-12-12.md).

7. **YM-004 / finite-volume defect:** [Finite-Volume SU(2) Defect Analysis: Hessian Sign Audit and Linearized Flow](YM-004-Finite-Volume-SU2-Defect-Hessian-Sign-Audit-2026-12-12.md), with reproducible diagnostic [formal/YM004_SU2_CentralDefectHessian.py](formal/YM004_SU2_CentralDefectHessian.py).

8. **YM-005 / monadic coherence and uniform spectral bounds:** [YM-005](YM-005-Monadic-Coherence-Uniform-Spectral-Bounds-2026-12-12.md), including the periodic L=3,4,5 numerical diagnostic [formal/YM005_SU2_DefectRefinement.py](formal/YM005_SU2_DefectRefinement.py).

9. **YM-006 / coarse-field obstruction:** [YM-006](YM-006-Coarse-Field-Mass-Generation-Gaussian-Obstruction-2026-12-12.md).

**Reproducibility and attribution note:** The finite-volume Hessian counts are double-precision numerical diagnostics, not certified interval results. The Gaussian Schur-complement counterexample is exact. The cited version-7 estimates are reported as results of their authors, not as independently reproduced proofs by this paper. The monadic architecture is attributed to A. Beth Jones / TGS:ATE; its use here is interpretive, and no physical equivalence is claimed.
