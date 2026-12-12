# YM-004 Research Addendum: Audit of Version 7 and the Remaining Nontriviality Obstruction

**12 December 2026**  
**Status: independent mathematical audit of the latest cited preprint; no Clay-level proof claimed.**

## 1. Why this addendum is necessary

The prior YM-004 note discussed version 6 of Bhattacharjee–Bhattacharya–Lockwood–Romanov. The authors have since posted version 7, retitled *One Cube Estimate Implies the Yang–Mills Mass Gap*. Version 7 is substantially expanded (385 pages) and sharpens the open problem. This addendum supersedes the earlier note wherever it describes the remaining estimate too coarsely.

Version 7 explicitly says:
- its one-cube condition implies a spectral gap in every continuum limit **if that limit is nontrivial**;
- the estimate along the whole continuum tuning remains open;
- existence/nontriviality of the continuum limit is not established;
- additional uniform spectral-weight, slice-field, and higher-correlation inputs remain open.

The authors explicitly state that the work does not solve the Clay problem.

## 2. What can be proved from the one-cube hypothesis

For even cube side n, the paper defines D(n, α) by a bound on the summed Kantorovich influences of exterior links on translated active-link cubes. Theorem 43 gives a lattice transfer-matrix gap at least

\[
m_k\geq\frac{\log(1/\alpha)}{2n_k}.
\]

If n_k a_k ≤ ℓ for a fixed physical length ℓ, then the physical-time gap is bounded below by

\[
m_* = \frac{\log(1/\alpha)}{2\ell}>0.
\]

Theorem 45 passes this estimate to any continuum limit in its specified reconstruction sense. Its conclusion is

\[
\sigma(H)\subseteq\{0\}\cup[m_*,\infty),
\]

with a simple zero eigenvalue. A **nontrivial** limit then has a nonempty excited spectrum and hence a mass gap at least m_*.

This conditional implication is coherent: the transfer-matrix estimate is uniform in physical units; the reconstructed vectors from the test-function space are dense; the spectral theorem then excludes spectrum in (0,m_*). The proof does not need the gap to remain positive in lattice units.

But it is conditional twice over: a suitable continuum limit must exist, and the limit must be nontrivial if one wants a nontrivial QFT with a mass gap.

## 3. A crucial correction: the cube criterion alone does not prove nontriviality

Version 7 contains a direct warning against treating D(n_k, α) as the whole solution. Proposition 192(ii) gives a constant-coupling SU(2) sequence for which the one-cube condition holds with fixed physical cube size, while the continuum limits considered in the paper are trivial. Thus the conditional gap implication does not, by itself, construct a nontrivial continuum Yang–Mills theory.

This is a rigorous counterexample to the shortcut:
"uniform physical cube condition ⇒ nontrivial continuum Yang–Mills theory with mass gap."

The valid implication is:
"uniform physical cube condition + an appropriate nontrivial continuum limit ⇒ a positive spectral gap in that limit."

The distinction matters for our project. Proving D(n_k, α) alone would not finish the Clay problem.

## 4. The sharper missing estimates in version 7

The authors' own concluding status identifies several open inputs. In particular:

### 4.1 Suppression of lattice-scale spectral weight

For SU(2), certain single-link defect configurations are fixed by the spatial Wilson gradient flow at every flow time. The paper states that for N = 2,3 there is a direction of negative second variation at these defects. The unresolved question is whether flow for physical time τ, corresponding to lattice flow time τ/a_k², moves configurations near these defects so that their lattice-scale spectral weight is suppressed faster than every power of a_k.

This is not settled by the fact that the exact defect configurations are stationary. A stationary point can have unstable directions; a neighborhood can flow away. Conversely, the existence of a negative Hessian direction does not by itself give a uniform probabilistic estimate on the image of the Wilson measure. A proof requires nonlinear control of the flow and quantitative measure estimates uniform in k.

### 4.2 High-energy spectral weight relative to bounded physical energy

The paper also identifies a missing bound controlling high-energy spectral weight of the slice field by its weight at bounded physical energy. It states that fixed-k inequalities have constants depending on k; the essential missing property is uniformity along a continuum tuning.

This is exactly the kind of estimate needed to prevent a renormalized field from becoming dominated by lattice-scale modes while its physical-scale correlations vanish.

### 4.3 Slice and higher-correlation inputs

The paper lists unresolved conditions including:
- (Mloc), including spatial comparison (Msp) and higher even-order bounds;
- (MZ), a short-time slice-field estimate stronger than the lower-ratio condition (N0);
- a spatial Ward-identity limit for a specified generator;
- additional (U1)/(U2) inputs under (RC).

The paper explicitly states that none of the relevant uniform statements (M), (W), and (U) is proved along a continuum tuning.

### 4.4 Gauge-orbit section and Jacobian

The authors explain that the remaining force estimate cannot be obtained by the current forest-gauge section: residual gauge freedom produces growth of order 4^k in the energy of the smeared current. They identify a different section of gauge orbits, together with its Jacobian, as the missing part of the large-field expansion. This is a substantive geometric/analytic task, not an algebraic simplification.

## 5. What I can establish independently

The following deductions are sound from the stated hypotheses:

1. **Physical gap transfer:** D(n_k, α), n_k a_k ≤ ℓ, and a continuum reconstruction as defined in the paper imply the spectral exclusion [0,m_*) on the orthogonal complement of the vacuum.
2. **Nontriviality is separate:** the same hypothesis does not imply the continuum limit is nontrivial; the paper supplies a constant-coupling counterexample.
3. **Finite-cutoff positivity is insufficient:** a sequence of positive gaps can tend to zero, so a bound uniform in physical units is essential.
4. **One channel is insufficient:** a single observable can have no overlap with low-energy states in another sector.
5. **Stationary defects do not settle neighborhoods:** exact fixed points with negative Hessian directions do not prove that their neighborhoods retain or lose enough probability under long-time flow. The missing statement is a uniform measure/flow estimate.

These are logical and conditional results. None proves the needed Wilson-measure estimate along the asymptotically free continuum tuning.

## 6. Can the remaining estimate be proved from the current paper?

No derivation follows from the listed propositions alone. The missing estimate is explicitly isolated by the authors and is not implied by the conditional cube theorem, the fixed-coupling lattice gap, or the stationary-point analysis. In particular, the defect probability bound of order exp(-c β_k) is not enough by itself to show suppression faster than every power of a_k when β_k grows only logarithmically in 1/a_k. A stronger flow-induced estimate on neighborhoods, not just exact configurations, is required.

A viable proof would need a bound of the form

\[
\mathbb P_{\mu_{a_k,\beta_k}}
\bigl(\text{post-flow lattice-scale spectral weight}>\varepsilon\bigr)
\leq C_{M,\varepsilon}a_k^M
\]

for every M > 0, with constants compatible with the continuum tuning, or a different estimate strong enough to establish the paper's required high-energy/physical-energy ratio. This displayed inequality is a **candidate target**, not a theorem established here.

A possible route is a decomposition into (i) a good-field region where the gauge-covariant flow has a coercive Lyapunov estimate, (ii) defect neighborhoods with a quantified unstable-manifold structure, and (iii) a large-field remainder controlled by a gauge-orbit section and its Jacobian. The difficult part is obtaining constants uniform in the number of blocking scales and in the residual gauge degrees of freedom. No such estimate is supplied or proved in this addendum.

## 7. Verdict and next target

**YM-004 is not solved.** The most valuable advance is a sharper diagnosis:

- The conditional transfer from a uniform one-cube estimate to a physical spectral gap is proved in the cited paper.
- The one-cube condition alone does not guarantee a nontrivial continuum limit.
- For the SU(2) route, the flow-induced suppression of lattice-scale spectral weight near defect configurations remains an explicit missing estimate.
- The high-energy/physical-energy ratio and related slice-field bounds are also open.
- A new gauge-orbit section and its Jacobian may be needed for the large-field estimate.

The next research task should be to prove or disprove the quantitative post-flow suppression estimate above, beginning with a finite-volume SU(2) model and a carefully specified defect neighborhood. A finite-volume theorem would be a useful lemma, but would still need uniformity in a_k and volume before it could close the continuum problem.

## References

1. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, and T. Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7, 4 November 2026, especially Theorems 43, 45–46, Proposition 192, Propositions 230–236, and the concluding status discussion. https://hexagonmath.org/pdf/2610.00341v7
2. Source, Lean 4 certificate, and programs, release v4.37.0. https://github.com/creelie/4Y-M
3. Clay Mathematics Institute, *Yang–Mills & the Mass Gap*. https://www.claymath.org/millennium/yang-mills-the-maths-gap/

## Reproducibility statement

This addendum is a critical reading and logical analysis of the cited version-7 preprint. It does not reproduce its 385-page proof, run its Lean project, or independently validate all of its analytic estimates. The candidate post-flow probability bound is proposed as a research target only. No numerical experiment or Yang–Mills mass-gap proof is claimed.
