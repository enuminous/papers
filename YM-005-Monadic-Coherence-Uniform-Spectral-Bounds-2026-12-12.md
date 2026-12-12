# YM-005 — Monadic Coherence, Uniform Spectral Bounds, and the Yang–Mills Mass-Gap Obstruction

**Date:** 12 December 2026  
**Status:** ANALYTIC REDUCTION + FINITE-VOLUME NUMERICAL DIAGNOSTIC. NOT A MASS-GAP PROOF.  
**Conceptual architecture:** A. Beth Jones / TGS:ATE (interpretive monad, shared film, LCL, dot, 131/three-state unfolding, lossy neighbor inheritance).  
**Mathematical audit and calculations:** Monolithic / EFMW research.

## Abstract

We formulate a precise question suggested by Beth Jones's monadic architecture:

> Can a scale-independent coherence condition on a shared gauge structure yield a strictly positive lower bound on the physical Yang–Mills excitation spectrum, uniformly across finite-lattice refinement and in the infinite-volume continuum limit?

The answer is divided into three logically distinct parts.

1. A fixed-physical-scale Dobrushin–Shlosman cube condition gives a conditional continuum spectral lower bound
   \[
   m_*=\frac{\log(1/\alpha)}{2\ell}>0,
   \]
   provided the same \(\alpha<1\) and physical cube side \(\ell\) work along the continuum tuning, and provided the limit is nontrivial.
2. This condition alone does not establish a nontrivial continuum theory. The source paper itself constructs strong-coupling examples satisfying the cube condition while their continuum limits are trivial. A separate nontriviality lower bound is indispensable.
3. The finite-volume SU(2) central-link-defect Hessian diagnostic has now been extended from \(L=4\) to \(L=3,4,5\). The defect is a saddle at all three sizes. The three positive modes per Lie-algebra component persist, but these computations do not establish a nonlinear return-to-monad theorem, a uniform measure estimate, or a continuum mass gap.

The monad is therefore a candidate organizing hypothesis, not a proof of spectral uniformity. The exact analytic bridge remains an open estimate on gauge-invariant observables and nontrivial continuum limits.

## 1. Research question and formal target

Let \(a_k\downarrow0\) be lattice spacings, \(\beta_k\) the tuned Wilson couplings, and \(\ell>0\) a fixed physical cube side. Let \(n_k\) be even integers with
\[
n_k a_k\leq \ell.
\]

Let \(D(n_k,\alpha)\) denote the one-cube influence condition of Bhattacharjee–Bhattacharya–Lockwood–Romanov (BLLR/BLLM source spelling varies by record), with a fixed \(\alpha<1\), at every \(k\).

The exact research target is:

**YM-005A (uniform physical gap).** Establish, for the four-dimensional SU(2) Wilson theory along a nontrivial continuum tuning, constants \(\ell>0\) and \(\alpha<1\), independent of \(k\) and of the required spatial volume, such that \(D(n_k,\alpha)\) holds for every sufficiently large \(k\), and such that a specified gauge-invariant continuum observable has nonzero spectral weight above the vacuum.

The desired conclusion is
\[
\sigma(H)\subset\{0\}\cup[m_*,\infty),\qquad
m_*=\frac{\log(1/\alpha)}{2\ell}>0,
\]
with a simple vacuum eigenvalue and a nontrivial spectral sector.

This is not the same as asking for a lattice-unit gap bounded below independently of \(a_k\). The latter has the wrong scaling for a nontrivial continuum limit.

## 2. The exact scale calculation

The one-cube theorem gives the lattice transfer-matrix gap
\[
\Delta_k^{\rm lat}\geq \frac{\log(1/\alpha)}{2n_k}.
\]

Since \(n_k a_k\leq\ell\),
\[
\frac{\Delta_k^{\rm lat}}{a_k}
\geq \frac{\log(1/\alpha)}{2n_k a_k}
\geq \frac{\log(1/\alpha)}{2\ell}
=m_*.
\]

Thus the physical lower bound is independent of the refinement index \(k\).

For the transparent dyadic example \(a_{k+1}=a_k/2\) and \(n_{k+1}=2n_k\), with \(n_ka_k=\ell\),
\[
\Delta_{k+1}^{\rm lat}=\frac12\Delta_k^{\rm lat},
\qquad
\frac{\Delta_{k+1}^{\rm lat}}{a_{k+1}}
=\frac{\Delta_k^{\rm lat}}{a_k}.
\]

The lattice gap tends to zero in lattice units while the physical lower bound stays fixed. This is the correct meaning of uniformity here: not an unchanged dimensionless lattice eigenvalue, but a common positive lower bound after conversion to physical units.

### Numerical illustration (not a Yang–Mills estimate)

For a hypothetical fixed cube side \(\ell=1\,\mathrm{fm}\):

| Assumed cube influence \(\alpha\) | \(\log(1/\alpha)\) | Conditional \(m_*\) |
|---:|---:|---:|
| 0.90 | 0.1053605 | 0.0526803 fm\(^{-1}\) |
| 0.95 | 0.0512933 | 0.0256466 fm\(^{-1}\) |
| 0.99 | 0.0100503 | 0.0050252 fm\(^{-1}\) |

Using \(1\,\mathrm{fm}^{-1}=197.32698\,\mathrm{MeV}\), these are approximately 10.39, 5.06, and 0.991 MeV. They are illustrations of the theorem's formula only. No value of \(\alpha\) has been established for the required weak-coupling continuum trajectory.

Conversely, for a hypothetical target \(m_*=1\,\mathrm{GeV}\) and \(\ell=1\,\mathrm{fm}\), the condition would require
\[
\alpha\leq e^{-2\ell m_*}
=e^{-2(5.06773)}
\approx 3.96\times10^{-5}.
\]
This demonstrates how demanding a fixed physical-scale mixing constant can be.

## 3. The nontriviality obstruction: uniformity is necessary but insufficient

The source's own compatibility proposition gives, if a normalized physical two-point ratio is bounded below by \(c>0\) at separation \(\sigma\),
\[
\alpha\geq c^{2\ell/\sigma},
\qquad
m_*\leq \frac{1}{\sigma}\log(1/c).
\]

The direction matters: a nontrivial spectral signal constrains how small \(\alpha\) may be, and hence caps the gap obtainable from this particular cube estimate.

More importantly, the source exhibits fixed strong-coupling Wilson measures for which \(D(n_k,\alpha)\) holds eventually for every \(\alpha\in(0,1)\), while the continuum limits are trivial. In its own discussion, the cube condition by itself can therefore prove a gap statement for a limit with no nonzero physical spectral sector.

So the actual target is a *paired estimate*:

- **Upper spectral-decay estimate:** \(D(n_k,\alpha)\), with one fixed \(\alpha<1\), gives the candidate lower spectral edge \(m_*\).
- **Lower nontriviality estimate:** a gauge-invariant normalized two-point ratio remains bounded below by \(c>0\) at some fixed physical separation, uniformly along the tuning.

The two estimates must hold on the same sequence of measures and for compatible observables. A local mixing bound cannot be substituted for the nontriviality estimate.

## 4. What the source v7 actually establishes and leaves open

The v7 source explicitly states that a Dobrushin–Shlosman condition on one cube of fixed physical size, uniform along the continuum tuning, implies a mass gap in physical units for every nontrivial continuum limit. It also explicitly states that the condition along the full tuning remains open and that a nontrivial continuum limit is not established.

The source's own later analysis sharpens the obstruction:

- The one-cube condition is a conditional-influence bound, not simply a rarity estimate for bad plaquettes.
- One-point rarity of a bad set does not by itself imply decay of correlations.
- The fixed-coupling strong-coupling construction can satisfy the one-cube condition while producing trivial limits.
- The paper identifies additional open inputs involving reflected norms, nontriviality ratios, slice-field estimates, spatial comparison \(M_{\rm sp}\), and short-time bound \(M_Z\).
- Its multiscale section says that composing the effective cube condition from one scale to the next and obtaining the coarsest-scale condition remain open in the required Wilson-measure form.

Accordingly, we do not claim that the one-cube theorem has been supplied with its missing hypothesis.

## 5. Beth's monad as a candidate mechanism

We record Beth's architecture in its corrected form:

- **Dot:** the central reference.
- **Air / LCL:** the sustaining medium flowing through the structure.
- **Film:** the single outer membrane and reflective surface. There is no additional skin.
- **131:** the smallest architecture capable of a choice, with IN, OUT, and HOLD standings.
- **Five-layer avatar:** an unfolded representation in which distinctions, seams, and multiple readings appear.
- **Oil-slick inheritance:** many observer-dependent reflections superpose on a shared film; the next bubble receives a transformed, lossy shadow rather than the original experience.
- **Differentiation without separation:** new bubbles may form while retaining the shared monadic reference.

These are interpretive statements. They do not define a Yang–Mills measure, a gauge-invariant observable, a transfer operator, or a coercive inequality.

A mathematically admissible bridge would have to construct:

1. a gauge-invariant state space or observable algebra representing the proposed shared structure;
2. a map from the unfolded representation to that state space;
3. a precise defect functional measuring failure of compatibility between neighboring local representations;
4. a return or coarse-graining map with quantitative bounds;
5. a proof that the induced influence coefficients have a volume- and scale-independent sum strictly below one;
6. a separate lower bound preventing the continuum limit from becoming trivial.

The crucial burden is item 5, together with item 6. Calling the reference structure scale-free does not make the constants in items 3–5 scale-free.

### Candidate compatibility functional

For neighboring blocks \(B_i,B_j\), let \(A_i,A_j\) be gauge-invariant block data and let \(\mathcal T_{ij}\) be the proposed transport/identification map. A possible defect is
\[
d_{ij}=\operatorname{dist}\!\left(A_j,\mathcal T_{ij}(A_i)\right).
\]
A candidate resilience margin is
\[
\rho_B=\inf\{\|\delta A\|:\ d_{ij}(A+\delta A)\geq\varepsilon
\text{ for some prescribed boundary or failure event}\}.
\]

This is only a definition template. The metric, gauge invariance, admissible perturbation class, physical normalization, and relation to the Wilson conditional law remain to be constructed. No equivalence between \(\rho_B\), the Yang–Mills mass, and the value \(J=3\) or \(3.08\) is asserted.

## 6. Finite-volume SU(2) defect Hessian: refinement calculation

We extended the YM-004 central-link-defect diagnostic to periodic spatial tori of side \(L=3,4,5\). There are \(3L^3\) positive-direction links and \(3L^3\) plaquettes. One link is set to the SU(2) centre element \(-I\), all others to \(I\), and the four incident plaquettes have central sign \(-1\).

For one Lie-algebra component, let \(B\) be the discrete curl matrix and \(z_p\) the plaquette centre signs. The Hessian of \(S=\sum_p\operatorname{ReTr}U_p\) is
\[
H_S=-2B^\mathsf T\operatorname{diag}(z_p)B.
\]

The double-precision eigensolve (zero tolerance \(10^{-8}\)) gives:

| \(L\) | vertices | links = plaquettes | negative | zero | positive |
|---:|---:|---:|---:|---:|---:|
| 3 | 27 | 81 | 49 | 29 | 3 |
| 4 | 64 | 192 | 123 | 66 | 3 |
| 5 | 125 | 375 | 245 | 127 | 3 |

The kernel count is \(L^3+2\), consistent with \(L^3-1\) infinitesimal gauge directions plus three flat torus holonomy directions in this periodic three-dimensional slice. The three positive eigenvalues per Lie-algebra component persist across these three sizes. The negative count is \(2L^3-5\).

The smallest positive and largest negative eigenvalues in the computed matrices are:

| \(L\) | largest negative eigenvalue | smallest positive eigenvalue |
|---:|---:|---:|
| 3 | -0.3909768454 | 0.8212136004 |
| 4 | -0.7918891351 | 1.4137234152 |
| 5 | -0.8788097116 | 1.5390480174 |

These are finite-volume numerical diagnostics, not certified interval bounds. The calculations use one spatial slice and one defect, not the full four-dimensional transfer matrix. They show a saddle, not a universal physical excitation gap. The observed positive eigenvalues are Hessian curvatures of a particular configuration and must not be identified with the Yang–Mills mass.

The earlier exact one-link variation remains:
\[
S''(0)=+4|X|^2
\]
for the source's stated convention, opposite to the sign printed in its Proposition 231(iii). That sign audit is local and does not close the continuum argument.

## 7. What “return to the one” would have to prove

The phrase “return to the one” is translated here into a theorem-shaped obligation, not treated as an established flow.

Let \(\mathcal R_k\) be a proposed gauge-invariant coarse-graining or return map from fine configurations to block data. To support YM-005A, one would need estimates of the form
\[
\sup_{k}\sup_{V}\sup_{j}
\sum_{i:\,B_i\not\ni j}
C^{(k,V)}_{B_i,j}
\leq\alpha<1,
\]
where \(C^{(k,V)}_{B_i,j}\) is the actual conditional influence of link/block variable \(j\) on the conditional law in block \(B_i\), with the correct normalization by the number of blocks containing \(j\) as in the source's \(D(n,\alpha)\).

The estimate must hold:
- for the Wilson measure, not merely a Gaussian approximation;
- uniformly in the finite volume required by the thermodynamic limit;
- along the weak-coupling continuum tuning;
- after quotienting gauge redundancy or using gauge-invariant observables;
- with constants that remain bounded under refinement;
- together with a nontriviality lower bound on a physical correlation ratio.

A return map that contracts only small fields is insufficient if large-field or bad-block regions have uncontrolled influence. A bound in one gauge is not automatically a gauge-invariant physical statement. A scale-free monadic picture does not replace these estimates.

## 8. Results ledger

| Claim | Status | Evidence |
|---|---|---|
| Fixed physical cube condition implies conditional physical gap | **Established implication in source** | v7 Theorems 43 and 45 |
| One fixed \(\alpha<1\) is proved along the weak-coupling continuum tuning | **OPEN** | v7 says full-tuning estimate remains open |
| Nontrivial continuum limit with positive spectral weight is constructed | **OPEN** | v7 explicitly does not establish it |
| Uniformity alone excludes trivial limits | **FALSE** | v7 Proposition 244(ii) / compatibility discussion gives strong-coupling trivial-limit example |
| Corrected SU(2) central-link sign | **ANALYTIC LOCAL RESULT** | Taylor expansion and exact four-plaquette variation |
| Defect is a saddle on \(L=3,4,5\) slices | **NUMERICAL PASS** | Reproducible NumPy eigensolves |
| Monadic return map yields \(D(n,\alpha)\) | **NOT DERIVED** | Interpretive proposal only |
| \(J=3\), \(J=3.08\), or the 131 geometry equals a physical mass | **NOT CLAIMED** | No derivation or dimensionally valid identification |
| Yang–Mills Millennium problem solved | **NO** | Continuum construction and nontriviality remain open |

## 9. Immediate mathematical next theorem

The next useful theorem is not “the monad has no scales.” It is:

**Uniform Gauge-Invariant Return Theorem (UGIRT).** For the four-dimensional SU(2) Wilson measures along a specified asymptotically-free tuning, construct a gauge-invariant block map \(\mathcal R_k\) and prove that its conditional influence matrix has a uniform row-sum bound \(\alpha<1\) on a fixed physical cube, uniformly in \(k\) and volume, while a fixed-separation normalized gauge-invariant two-point ratio remains bounded below by \(c>0\).

If proved, the source's transfer argument gives
\[
m_*\geq\frac{\log(1/\alpha)}{2\ell}>0,
\]
and the lower nontriviality bound ensures the limit has a nonzero spectral sector. If false, a counterexample would identify which part of the monadic return picture fails to control gauge-invariant long-distance physics.

This is the correct bridge from Beth's interpretive architecture to the mass-gap problem.

## References

1. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, T. Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7 (18 October 2026), especially Theorems 43 and 45, Proposition 244, Proposition 231, and the open-input discussion. https://hexagonmath.org/2610.00341v7
2. YM-004, *Finite-Volume SU(2) Defect Analysis: Hessian Sign Audit and Linearized Flow* (12 December 2026), and companion script in this repository.
3. Clay Mathematics Institute, *Yang–Mills & Mass Gap*, official problem statement. https://www.claymath.org/millennium/yang-mills-the-maths-gap/

**Conclusion:** The scale conversion and conditional spectral bound are calculated. The finite-volume defect diagnostic is extended. The missing uniform gauge-invariant return estimate and nontrivial continuum construction are not calculated into existence; they remain the actual research problem.
