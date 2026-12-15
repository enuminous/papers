# WX01 Exploratory Numerical Run — 15 December 2026

**Status: INCONCLUSIVE — NO GLOBAL SOLUTION FOUND OR VALIDATED.**  
**Scope:** first-pass outward initial-value diagnostics for the revision-2 C1 radial equations.  
**This is not a completed WX01 search, an existence proof, or a no-go theorem.**

## 1. Objective

WX01 asks for a nontrivial interacting solution satisfying D3 on the entire half-line, or a stronger obstruction on a precisely specified parameter range.

The present run tested whether simple regular-center initial data could produce outward trajectories that remain in the static chart and approach decaying scalar tails. It did not solve the full nonlinear boundary-value problem.

## 2. Equations used

The run used the revision-2 definitions, with (G=\mu=h=1) as exploratory units:

\[
X=\frac{\omega_0^2a^2}{N^2},\quad
Y=f(a'^2+b'^2),\quad
2V=(1+gb)a^2+b^2,\quad f=1-\frac{2m}{r}.
\]

\[
2\rho=X+Y+2V,\qquad 2p=X+Y-2V.
\]

\[
m'=4\pi r^2\rho,\qquad
\frac{N'}N=\frac{m+4\pi r^3p}{r^2f}.
\]

\[
a''=\frac{(1+gb-\omega_0^2/N^2)a-Aa'}f,\qquad
b''=\frac{(b+ga^2/2)-Ab'}f,
\]

where

\[
A=\frac{2f}{r}+\frac{2m}{r^2}-4\pi r(2V).
\]

Regular-center data were initialized by the paper's limits:

\[
a''(0)=\frac{(1+gb_0-\omega_0^2/N_0^2)a_0}{3},\quad
b''(0)=\frac{b_0+ga_0^2/2}{3},
\]

\[
m(r)=\frac{4\pi}{3}\rho(0)r^3+O(r^5).
\]

The lapse was initialized with the regular quadratic expansion. The equations were integrated outward with an adaptive DOP853 integrator.

## 3. Exploratory parameter choices

The first diagnostic family fixed (G=\mu=h=1), central lapse (N_0=0.5), local frequency parameter (\omega_0=0.9), and (g=5.707) (chosen from the exploratory dimensionless value \(g^2/(16\pi\omega_0^2)=0.8\)). The amplitude seeds were:

| (a_0) | (b_0) |
|---:|---:|
| 0.0001 | 0 |
| 0.001 | 0 |
| 0.01 | 0 |
| 0.03 | 0 |
| 0.1 | 0 |

A second small-amplitude check used (a_0=0.0001) and (b_0\in\{-10^{-8},-10^{-7},-10^{-6},-10^{-5},-10^{-4},-10^{-3},-10^{-2}\}).

These are initial-data probes, not an optimized shooting search. The dimensionless parameter must be recomputed using the asymptotically normalized frequency (\omega=\omega_0/N(\infty)) if a valid asymptotically flat solution is obtained. Since none was obtained, these trials cannot be classified as a certified physical-parameter point outside BX13.

## 4. Observed outcomes

For the tested trajectories, outward integration terminated when (f\) approached zero. The first family reached this failure with (2m/r\) approaching one. In the second family the mediator derivative became large and the same metric-chart failure occurred.

Representative values:

- (a_0=10^{-4}, b_0=0): integration terminated near (r=19.51), with (f\approx1.9\times10^{-11}); the mediator derivative had grown to approximately (2.07\times10^4).
- (a_0=10^{-2}, b_0=0): integration terminated near (r=9.98), with (f\approx2.1\times10^{-11}).
- (a_0=10^{-4}, b_0=-10^{-2}): integration terminated near (r=4.74), with (f\approx1.4\times10^{-11}).

The termination is a failure of these particular outward trajectories in the chosen areal-radius chart. It does **not** establish that all central data fail, that a horizon is unavoidable in the full problem, or that no D3 solution exists.

## 5. What this run establishes

1. The revision-2 radial equations can be transcribed into a direct initial-value diagnostic.
2. The tested center seeds do not yield acceptable global candidates.
3. The mediator's central value is a sensitive shooting parameter; simply setting (b_0=0) or selecting a few negative values is inadequate.
4. A credible WX01 computation needs a genuine two-field boundary-value solve, continuation in parameters, asymptotic normalization, branch tracking, and independent residual checks.
5. Any candidate must subsequently receive validated global error control. A finite-radius numerical fit is not an existence theorem.

## 6. Important limitations and next computation

This was not a full shooting or collocation search. No boundary-value solver was converged; no branch continuation was performed; no interval arithmetic or Newton–Kantorovich enclosure was attempted; and no independent review of BX12–BX13 was performed.

The next run should use a boundary-value formulation with unknown central data and asymptotic tail amplitudes, enforce (N(\infty)=1), and solve both scalar decay conditions simultaneously. It should map multiple branches over ((\omega/\mu,\eta,h/\mu)), excluding the BX13 region only after converting to asymptotically normalized parameters. It must monitor (N,f>0), all stress components, both scalar residuals, Einstein residuals, finite mass, and tail convergence.

## 7. Disposition

**WX01 remains OPEN.**

No isolated D3 solution was found in this exploratory run. No stronger obstruction was proved. The only established exclusion remains BX13 as stated in revision 2, pending independent mathematical review.

This report records a failed exploratory numerical attempt without promoting it to a theorem.
