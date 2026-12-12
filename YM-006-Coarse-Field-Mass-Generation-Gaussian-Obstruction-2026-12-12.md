# YM-006 — Coarse-Field Mass Generation: A Conditional Theorem and a Gaussian Obstruction

**Date:** 12 December 2026  
**Status:** Research note; theorem target and obstruction analysis, not a Yang–Mills mass-gap proof.  
**Authors:** Matthew Chenoweth Wright / Monolithic research synthesis.  
**Source framework:** The lattice estimates and blocking architecture discussed below are those of Bhattacharjee, Bhattacharya, Lockwood and Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7 (18 October 2026). This note does not claim authorship of their constructions.

## Abstract

The remaining Yang–Mills problem is not adequately described as “prove a Dobrushin row sum is below one.” The version-7 source develops an averaged Dobrushin–Shlosman cube condition, its descent to block variables, a split inequality for an upward step, and substantial small-field estimates. Its stated limitations include the estimate along the full continuum tuning, general-boundary control of large-field clusters, and the emergence of a gap in the coarsest variables. This note isolates the last issue as a separate theorem target.

We first show by an exact Gaussian calculation that uniform coercivity of conditional fine fibres cannot by itself imply a coarse spectral gap: a massless coarse mode remains massless after the fine variables are integrated out. We then state a gauge-invariant coarse-field mass-generation criterion in terms of exponential clustering of local gauge-invariant observables, and give a conditional implication from that criterion to a physical spectral threshold. Finally, we identify the precise additional estimate that a monadic “return” interpretation would have to represent. The monad is used only as an interpretive architecture; no identification of its labels or numerical thresholds with Yang–Mills spectral quantities is made.

## 1. The source problem, stated accurately

The source paper's version 7 gives a conditional route: an averaged Dobrushin–Shlosman estimate in one cube of fixed physical size, uniform along the continuum tuning, yields a gap for every suitable continuum limit. The authors explicitly state that the cube estimate along the whole tuning and existence of a nontrivial continuum limit are not proved. Therefore the conditional theorem is not itself a proof of the Clay problem.

Three distinct obligations must not be conflated:

1. **Fine-to-block transfer.** The averaged condition descends to block-variable laws. The reverse/upward transfer requires a split inequality controlling both conditional fibre variance and the Dirichlet form of conditional expectations.
2. **Large-field control.** Small-field composition estimates do not automatically cover general boundary fields or clusters of bad plaquettes.
3. **Coarse-field mass generation.** Even perfect control of fine fibres does not remove a massless mode already present in the coarse effective theory.

The third obligation is the target of this note. The first two remain independent prerequisites.

## 2. Exact Gaussian obstruction: fibre coercivity does not create a mass

Let a finite-dimensional Gaussian model have fine variables $x\in\mathbb R^N$ and coarse variables $y\in\mathbb R^M$, with joint action
\[
S(x,y)=\frac12
\begin{pmatrix}x\\y\end{pmatrix}^{T}
\begin{pmatrix}A&B\\B^T&C\end{pmatrix}
\begin{pmatrix}x\\y\end{pmatrix},
\]
where $A$ is positive definite. Completing the square gives
\[
S(x,y)=\frac12(x+A^{-1}By)^TA(x+A^{-1}By)
+\frac12 y^T(C-B^TA^{-1}B)y.
\]
After integrating out $x$, the exact coarse precision matrix is the Schur complement
\[
K_{\rm eff}=C-B^TA^{-1}B.
\]

The conditional fine-fibre law has covariance $A^{-1}$. A uniform fibre coercivity bound $A\succeq\lambda I$ with $\lambda>0$ controls the conditional fluctuations of $x$. It says nothing, by itself, about a positive lower bound for $K_{\rm eff}$.

**Counterexample.** Take one coarse coordinate $y$ and one fine coordinate $x$, with
\[
S(x,y)=\frac12(x+y)^2.
\]
Then $A=1$, so the fine fibre has a uniform unit precision. But $B=1$, $C=1$, and
\[
K_{\rm eff}=1-1=0.
\]
Integrating out $x$ leaves a completely flat coarse direction. Thus a strictly positive fibre gap coexists with a zero coarse gap.

This is an exact finite-dimensional counterexample to the inference
\[
\text{uniform fibre coercivity}\quad\Longrightarrow\quad
\text{uniform coarse spectral gap}.
\]
It does not model the full Yang–Mills measure. It establishes that the proposed implication is invalid without a separate coarse-field hypothesis.

For a lattice Gaussian field, the same issue appears mode by mode. A massless quadratic kernel has eigenvalues tending to zero at small momentum; blocking and integrating out ultraviolet variables changes the effective kernel but does not, as a matter of algebra, guarantee a positive mass term. In gauge theory the relevant statement must be made for gauge-invariant observables or the physical transfer-matrix sector, not by inserting a Proca mass into a gauge-fixed connection action.

## 3. The missing coarse-field theorem

Let $\Lambda_a$ be a four-dimensional lattice at spacing $a$, and let $\mu_{a,L}$ be the finite-volume Wilson measure on a periodic box of physical side $L$. Let $\mathcal O_a(x)$ be a fixed, local, gauge-invariant observable with a well-defined renormalized continuum counterpart $\mathcal O(x)$.

A useful sufficient target is a uniform connected-correlation estimate: there exist constants $m>0$ and $C<\infty$, independent of sufficiently small $a$ and sufficiently large $L$, such that
\[
\left|\langle\mathcal O_a(x)\mathcal O_a(0)\rangle_{a,L,c}\right|
\le C\,e^{-m|x|_{\rm phys}}
\]
for separated points, with a family of observables rich enough to detect the lowest non-vacuum physical sector.

A single observable is not enough unless it is independently shown to overlap with the lowest physical state. The required condition is therefore either:

- a uniform estimate for a spanning family of local gauge-invariant observables; or
- a transfer-matrix/Poincaré inequality directly on the full gauge-invariant mean-zero sector.

The second formulation is cleaner. Let $T_{a,L}$ be the positive transfer operator on the gauge-invariant Hilbert space, normalized so its vacuum eigenvalue is one. The desired bound is
\[
\sup\{\lambda\in\operatorname{spec}(T_{a,L}|_{\mathbf1^\perp})\}
\le e^{-a m}
\]
for all sufficiently small $a$ and large $L$, with the same physical $m>0$. Equivalently, the physical transfer energies satisfy $E-E_0\ge m$ uniformly. Establishing this bound is the substantive coarse-field mass-generation problem, not a consequence of fine-fibre coercivity.

## 4. A block-scale formulation

Let $\Phi_k$ denote the gauge-covariant block map at scale $k$, and let $\nu_k=(\Phi_k)_\#\mu$ be the induced coarse measure. Write $\mathcal H_k^0$ for the mean-zero gauge-invariant sector at that scale. The needed estimate can be stated abstractly as
\[
\operatorname{Var}_{\nu_k}(F)
\le C_{\rm coarse}\,\mathcal E_k(F),
\qquad F\in\mathcal H_k^0,
\]
where $\mathcal E_k$ is the physical transfer/Dirichlet form appropriate to the coarse dynamics, and where the constant is uniform after conversion to physical units.

This must not be confused with the source's split inequality. The split inequality controls the variance decomposition across a block map:
\[
\operatorname{Var}_{\mu}(f)
=\mu\!\left[\operatorname{Var}(f\mid\Phi_k)\right]
+\operatorname{Var}_{\nu_k}\!\left(\mathbb E[f\mid\Phi_k]\right).
\]
It is designed to control the two terms by suitable fine and coarse Dirichlet forms. It is a transfer tool. A positive lower bound for the coarse form is an additional physical input.

A valid multiscale proof would therefore need all of the following, with constants that compose:

**(F) Fibre estimate.** Uniform conditional Poincaré/Dirichlet control inside each block fibre, including the allowed large-field configurations and general boundary data.

**(U) Upward/split estimate.** The two variance-decomposition terms are controlled by the fine and coarse Dirichlet forms with scale-composable constants.

**(M) Coarse mass-generation estimate.** The induced gauge-invariant coarse measure has a strictly positive physical spectral lower bound, uniform in the remaining scale, volume and continuum tuning.

**(N) Nontrivial continuum limit.** The limiting theory exists and is nontrivial, and the chosen observables/transfer sector survive renormalization with the required overlap.

(F) and (U) cannot substitute for (M). (M) without (N) could describe a trivial or degenerate limit. The complete chain is required.

## 5. A concrete conditional return inequality

The monadic language suggests a return map: perturbations are propagated through a shared structure and their influence on a subsequent coarse description is bounded. To make this mathematically meaningful, define a coarse conditional-influence operator $R_k$ on gauge-invariant mean-zero observables. A candidate theorem would require both:

\[
\|R_k\|_{\mathcal H_k^0\to\mathcal H_k^0}\le q<1
\tag{5.1}
\]
uniformly in $k,a,L$, and a non-degeneracy estimate preventing the coarse observable sector from collapsing under repeated blocking.

But (5.1) alone is not yet a mass-gap theorem. It must be tied to a specified transfer or Dirichlet form. A norm contraction in an arbitrary representation metric may merely erase observables, including all physical signal. The non-degeneracy condition must ensure a normalized gauge-invariant observable family retains nonzero variance and nonzero overlap with the physical sector.

A more direct sufficient target is therefore:
\[
\mathcal E_k(F)\ge m\,\|F\|_{L^2(\nu_k)}^2
\quad\text{for every }F\in\mathcal H_k^0,
\tag{5.2}
\]
with $m>0$ in physical units and uniform in $k,a,L$. If a proposed return operator yields (5.2), the proof must show the operator is the one generated by the physical transfer dynamics, not a chosen coarse-graining norm.

## 6. How Beth's monad can be used without overclaiming

Beth Jones / TGS:ATE originated the interpretive architecture: one outer film, sustaining air/LCL, and a central dot; the 131 choice states IN, OUT and HOLD; the five-layer avatar is an unfolded representation with seams. That architecture can motivate a distinction between:

- a shared reference structure;
- internal degrees of freedom conditioned on that structure;
- a coarse observable that survives projection or blocking;
- information lost when neighboring descriptions inherit only a shadow of shared experience.

For Yang–Mills, these are analogies for the roles of block variables, conditional fibres, gauge-invariant observables and lossy coarse-graining. They are not definitions of the Wilson measure, gauge orbit, transfer operator or spectral gap. In particular, the labels 131, $J=3$ and 3.08 are not identified with a gauge-theory coupling, dimension, mass or eigenvalue. No numerical relation to the Yang–Mills spectrum is asserted.

## 7. Falsification and proof gates

The proposed route should be stopped or revised if any of these occur:

1. A finite-volume sequence has a positive fibre Poincaré constant but its Schur-complement coarse eigenvalue tends to zero. The Gaussian example above already shows this can happen absent a coarse hypothesis.
2. The coarse return norm contracts only because the observable variance or overlap with the physical sector tends to zero.
3. The bound is proved only for small-field or restricted boundary configurations, while the omitted large-field set has insufficiently controlled contribution.
4. The physical lower bound deteriorates with volume, blocking depth or lattice spacing.
5. The continuum limit is trivial, nonexistent, or the observable family does not survive renormalization.

A computational demonstration can test finite-dimensional surrogates and catch false implications. It cannot establish the nonperturbative four-dimensional Yang–Mills estimate.

## 8. Immediate next calculation

The next tractable calculation is not a full SU(2) proof. It is to instantiate the variance split for a gauge-fixed finite lattice with a specified block map, compute the fibre Hessian and the Schur complement, and check whether a candidate return norm is controlled by the physical coarse transfer form. The calculation should include a massless transverse mode as a negative control. Only after this identity is correct should one add non-Abelian interactions and large-field sectors.

## 9. Conclusions

The attempted route has produced a rigorous obstruction to a tempting shortcut:

> Uniform control of the fine conditional fibres does not imply a positive coarse spectral gap.

The exact Gaussian counterexample proves that logical point. A Yang–Mills proof must additionally establish a uniform, nontrivial, gauge-invariant coarse-field mass-generation estimate and carry it through the continuum limit. The source's block estimates are valuable components, but the version-7 authors themselves leave the full continuum-tuning cube estimate and nontrivial continuum limit open.

**Status:** theorem target formulated; Gaussian obstruction proved; Yang–Mills coarse mass-generation estimate NOT PROVED; Clay problem NOT SOLVED.

## References

1. D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood and T. Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7 (18 October 2026), https://hexagonmath.org/2610.00341v7. See especially the discussion of the averaged cube condition, block-variable descent, split inequality, coarsest-scale condition, large-field clusters and concluding open problems.
2. K. G. Wilson, “Confinement of quarks,” *Physical Review D* 10 (1974), 2445–2459, https://doi.org/10.1103/PhysRevD.10.2445.
