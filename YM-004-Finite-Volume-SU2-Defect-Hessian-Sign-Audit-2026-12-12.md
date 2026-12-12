# Finite-Volume SU(2) Defect Analysis: Hessian Sign Audit and Linearized Flow

**Research addendum — 12 December 2026**  
**Status: FINITE-VOLUME RESULT + NUMERICAL HESSIAN DIAGNOSTIC. NOT A CONTINUUM MASS-GAP PROOF.**

## Abstract

This addendum carries out the requested finite-volume SU(2) analysis of the single-link central defect discussed in Proposition 231 of Bhattacharjee–Bhattacharya–Lockwood–Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7.

It finds a sign inconsistency in the printed proposition. With the paper's explicit definition
\[
S(\varepsilon)=\sum_p\operatorname{ReTr}(U_p^\circ e^{\varepsilon Y_p}),
\]
the paper's own Taylor expansion gives
\[
S''(0)=-\sum_p\operatorname{Re}(z_p)|Y_p|^2,
\]
not the plus sign printed in Proposition 231(i). For SU(2), with one link equal to the centre element \(-I\) and all other links equal to \(I\), a perturbation supported on that link gives
\[
S''(0)=+4|X_{e_*}|^2,
\]
whereas Proposition 231(iii) prints \(4\cos(\pi)|X_{e_*}|^2=-4|X_{e_*}|^2\). The sign in the displayed conclusion is therefore opposite to the sign obtained from the definition and the proof's own expansion.

A finite periodic \(4^3\) spatial lattice calculation then evaluates the full quadratic Hessian at that defect. Per Lie-algebra component, the numerical inertia is 123 negative, 66 zero, and 3 positive eigenvalues. SU(2) has three identical Lie-algebra components, giving 369 negative, 198 zero, and 9 positive directions in this discretization. Thus the defect is a saddle for gradient ascent of \(S\), equivalently Wilson-action gradient descent, rather than a local maximum or minimum. The computation is reproducible from the companion Python script.

This corrects the local linearized stability picture, but does not prove a nonlinear basin estimate, a post-flow probability bound, or suppression faster than every power of the lattice spacing. Those remain the hard parts.

## 1. Source statement and sign audit

The version-7 paper defines \(S(\varepsilon)\) as a sum of \(\operatorname{ReTr}\) of plaquette holonomies and writes, in Proposition 231(i),
\[
S'(0)=0,\qquad S''(0)=\sum_p\operatorname{Re}(z_p)|Y_p|^2.
\]
In the proof immediately below, it uses
\[
\operatorname{Tr}e^{Z_p}
=N+\frac12\operatorname{Tr}Z_p^2+O(\varepsilon^3)
=N-\frac{\varepsilon^2}{2}|Y_p|^2+O(\varepsilon^3),
\]
with \(|Y|^2=-\operatorname{Tr}Y^2\). Multiplying by the central plaquette value \(z_p\) and taking real parts gives
\[
\operatorname{ReTr}(z_pe^{Z_p})
=N\operatorname{Re}(z_p)
-\frac{\varepsilon^2}{2}\operatorname{Re}(z_p)|Y_p|^2
+O(\varepsilon^3).
\]
Differentiating twice therefore gives
\[
\boxed{S''(0)=-\sum_p\operatorname{Re}(z_p)|Y_p|^2.}
\]

This is not a choice of Wilson-action sign: it follows from the paper's own \(S(\varepsilon)\) and Taylor expansion. If the authors intended \(S\) to be the negative plaquette sum, the definition and subsequent flow convention would need to be changed consistently.

## 2. Exact one-link SU(2) calculation

Let \(U^\circ_{e_*}=-I\) on one spatial link and \(U^\circ_e=I\) on every other link. Exactly four spatial plaquettes contain \(e_*\); their central plaquette values are \(-I\), and all other plaquettes are \(I\).

Perturb only that link:
\[
U_{e_*}(\varepsilon)=-I\,e^{\varepsilon X},
\qquad X\in\mathfrak{su}(2),
\]
and leave every other link unchanged. For each of the four incident plaquettes, \(Y_p=\pm X\), so \(|Y_p|^2=|X|^2\) and \(z_p=-1\). The corrected second-variation formula gives
\[
S''(0)=-\sum_{p\ni e_*}(-1)|X|^2
=\boxed{+4|X|^2}.
\]

The source instead states \(4\cos(\pi)|X|^2=-4|X|^2\). The discrepancy is exactly a sign.

An elementary direct check uses the SU(2) quaternion representation. If \(X\) is a unit quaternion Lie-algebra direction, then each incident plaquette contributes \(-2\cos\varepsilon\) to \(S\). The four-plaquette contribution is \(-8\cos\varepsilon\), whose second derivative at zero is \(+8\). Since \(|X|^2=-\operatorname{Tr}X^2=2\) in this normalization, this equals \(+4|X|^2\).

## 3. Finite periodic-volume Hessian

We construct the cubic spatial torus \((\mathbb Z/4\mathbb Z)^3\):
- 64 vertices;
- 192 oriented positive-direction links;
- 192 positively oriented plaquettes;
- one defective link \(((0,0,0),0)\);
- four plaquettes incident to that link assigned central sign \(z_p=-1\), all others \(z_p=+1\).

For a Lie-algebra perturbation \(X\), define the discrete curl \(BX\) by
\[
(BX)_p=X_{e_1}+X_{e_2}-X_{e_3}-X_{e_4}.
\]
For one of the three identical SU(2) Lie-algebra components, the Hessian matrix of \(S=\sum_p\operatorname{ReTr}U_p\), in the quaternion-coordinate convention, is
\[
H_S=-2B^\mathsf T\operatorname{diag}(z_p)B.
\]
The factor \(-2\) is the SU(2) trace normalization and the sign established above.

A double-precision symmetric eigensolve gives the following inertia for one Lie-algebra component:

| Hessian sign | Eigenvalue count |
|---|---:|
| Negative | 123 |
| Numerically zero (tolerance \(10^{-8}\)) | 66 |
| Positive | 3 |
| Total | 192 |

The three SU(2) Lie-algebra components are identical copies, so the full tangent-space counts are 369 negative, 198 zero, and 9 positive.

The 66 zero directions per component include infinitesimal gauge directions and flat torus holonomy directions. They should not be misclassified as physical instabilities. The positive and negative eigenvalues show that, after removing these degeneracies, the defect has both stable and unstable linearized directions.

For comparison, at the identity configuration the Hessian of \(S\) is negative semidefinite and has no positive eigenvalues, as expected for a maximum of the plaquette sum.

## 4. Consequence for gradient flow

The Wilson action is proportional to
\[
S_W=\beta_W\sum_p\left(1-\frac12\operatorname{ReTr}U_p\right),
\]
so Wilson-action gradient descent is gradient ascent for \(S=\sum_p\operatorname{ReTr}U_p\).

For the linearized gradient-ascent equation near a stationary configuration,
\[
\dot\xi=H_S\xi
\]
in orthonormal tangent coordinates. Positive Hessian eigenvalues are linearly unstable; negative eigenvalues are linearly stable. The finite-volume calculation therefore identifies nine unstable tangent directions in the full SU(2) link configuration space (three per colour component), alongside stable and zero directions.

This corrects the interpretation of the one-link direction: it is an unstable direction for the Wilson gradient flow under the stated convention, not a negative-curvature stable direction.

However, the Hessian calculation does not establish:
- a uniform lower bound on the positive eigenvalues as volume grows;
- a uniform stable-manifold theorem after quotienting gauge and flat modes;
- the size or shape of the nonlinear basin around the defect;
- the probability that Wilson-measure configurations enter or remain in that basin;
- the amount of lattice-scale spectral weight after flow time \(\tau/a_k^2\);
- a bound uniform in \(a_k\to0\) and the one-loop coupling trajectory.

A finite-dimensional unstable eigenvalue shows local escape for perturbations with a component in its unstable eigenspace, but it does not control the measure of all nearby configurations or the long-time nonlinear destination.

## 5. What the source itself says remains open

The version-7 paper states that each plaquette has conditional probability at least \(v_*e^{-3\beta_W}\) of being bad (Proposition 386). Along couplings of order \(\log(1/a_k)\), this is only a power of \(a_k\), not suppression faster than every power. It also states that the central one-link defects are fixed by the flow at every flow time, and that it is unknown whether neighborhoods of such defects are moved to configurations whose lattice-scale spectral weight is below every power of \(a_k\).

The source further identifies unresolved slice-field conditions, including the spatial comparison \((M_{sp})\), the short-time bound \((M_Z)\), and related uniformity inputs. This finite-volume Hessian calculation does not prove any of them.

## 6. A sharper next theorem to seek

The corrected local picture suggests a more careful two-part target.

**Finite-volume dynamical lemma.** On a fixed periodic box, after quotienting gauge and flat zero modes, establish a quantitative local stable/unstable manifold description near the one-link central defect. In particular, bound the radius of a neighbourhood in which the unstable coordinates grow at a controlled rate and determine the nonlinear exit set.

**Uniform measure/flow lemma.** For the Wilson measure at coupling \(\beta_W(a)\), prove that the measure of initial conditions whose flowed configurations retain lattice-scale spectral weight above \(\varepsilon\) is bounded by \(C_{M,\varepsilon}a^M\) for every \(M\), uniformly in the required volume and continuum tuning—or prove a counterexample to that proposed estimate.

The first is a finite-dimensional dynamical-systems problem for each box. The second is the genuinely difficult continuum-uniform probabilistic estimate. The first does not imply the second without quantitative control of the Wilson measure and all constants.

## 7. Decision

- **PASS — exact local sign audit:** the Taylor expansion in the source's proof gives the negative sign in the second-variation formula.
- **PASS — exact one-link calculation:** for SU(2), \(S''(0)=+4|X|^2\) in the source's norm convention.
- **PASS — finite-volume numerical Hessian:** the periodic \(4^3\) slice has a saddle Hessian with 123 negative, 66 zero and 3 positive eigenvalues per Lie-algebra component.
- **UNRESOLVED — nonlinear basin and long-time flow:** not established by the Hessian.
- **UNRESOLVED — Wilson-measure suppression:** no all-orders-in-\(a\) probability bound proved.
- **NOT CLAIMED:** no Yang–Mills continuum construction or mass-gap theorem.

## Reproducibility

Companion script: formal/YM004_SU2_CentralDefectHessian.py. It builds the periodic cubic cell complex, forms the discrete curl matrix, constructs \(H_S\), and prints the Hessian inertia and one-link Rayleigh quotient. The calculation uses NumPy double precision; eigenvalue sign counts are reported with tolerance \(10^{-8}\). The one-link second-variation identity is analytic and does not depend on the numerical eigensolve.

## Reference

D. Bhattacharjee, U. Bhattacharya, J. M. Lockwood, and T. Romanov, *One Cube Estimate Implies the Yang–Mills Mass Gap*, version 7, especially Proposition 231, Proposition 386, Proposition 230, and Remark 237. https://hexagonmath.org/pdf/2610.00341v7
