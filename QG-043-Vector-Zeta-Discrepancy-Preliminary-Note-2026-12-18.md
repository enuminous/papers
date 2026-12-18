# QG-043 — A reproducible discrepancy in the vector-sector zeta derivative

Matthew Chenoweth Wright — Monolithic LLC  
18 December 2026

**Disposition: PUBLIC PRELIMINARY TECHNICAL NOTE — discrepancy reproduced in the printed continuation formula; attribution of the error remains open.**

## Abstract

Volkov and Wipf report the numerical value
\[
Q'(2,-4,0\mid0)=6.65246
\]
in their one-loop analysis of black-hole pair creation in de Sitter space. Direct numerical evaluation of their printed Abel–Plana derivative formula, Eqs. (A.33)–(A.35), with the continuous phase of the complex logarithm, instead gives
\[
Q'(2,-4,0\mid0)=-3.4767864796663187\ldots.
\]
The same implementation gives
\[
Q'(2,0,-4\mid0)=3.7234414706532072\ldots,
\]
in agreement with the paper's tensor-sector value (3.72344). The vector discrepancy is therefore substantial and sector-specific. This note reports an apparent inconsistency between the printed continuation formula and the published vector numerical value. It does **not** yet establish whether the source lies in the printed formula, its transcription, the authors' numerical evaluation, or an unstated convention. An independent analytic continuation directly from the vector spectral series remains required before attributing a definitive error to the original paper.

## 1. Reference and spectral definition

M. S. Volkov and A. Wipf, “Black hole pair creation in de Sitter space: a complete one-loop analysis,” *Nuclear Physics B* 582 (2000), 313–362, arXiv:hep-th/0003081.

The vector positive-mode sum starts at (j=2):
\[
\zeta_1(s)=\frac{3^s}{2}
\sum_{j=2}^{\infty}
\frac{j(j+3)(2j+3)}
{[j(j+3)-4]^s}
=\frac{3^s}{2}Q(2,-4,0\mid s),
\]
where the paper defines
\[
Q(k,\nu,c\mid s)=
\sum_{j=k}^{\infty}
\frac{(2j+3)(j(j+3)+c)}
{(j(j+3)+\nu)^s}.
\]

The text-extracted Eq. (5.33) appears to write (Q(1,-4,0\mid s)), although its displayed spectral sum begins at (j=2). Under the stated definition, the (j=1) term has a zero denominator. The later determinant expression and appendix numerical evaluation use (k=2), consistent with the positive-mode sum. This lower-limit inconsistency should be treated as a likely typographical or transcription issue, not as an explanation of the numerical discrepancy.

## 2. Evaluation of the printed continuation formula

Set
\[
W=k(k+3)+\nu,
\qquad
\mathcal A=t^4+(2W-4\nu+9)t^2+W^2,
\]
and use the continuous phase
\[
\Psi=\operatorname{atan2}((2k+3)t,W-t^2).
\]

The integral term printed in Eq. (A.34) is
\[
\begin{aligned}
\mathcal G=\int_0^\infty\frac{dt}{e^{2\pi t}-1}\{&
t[6k(k+3)+2c+9-2t^2]\ln\mathcal A\\
&+[4k^3+18k^2+(18+4c)k+6c-6(2k+3)t^2]\Psi
\}.
\end{aligned}
\]

The non-integral terms in Eq. (A.33) are
\[
\begin{aligned}
Q'(k,\nu,c\mid0)=&
-(k+\tfrac32)(W+c-\nu)\ln W\\
&+\tfrac12(\ln W-\tfrac12)W^2
+(c-\nu)(\ln W-1)W+\mathcal G.
\end{aligned}
\]

Numerical integration was carried out with arbitrary-precision mpmath quadrature (40 decimal digits) and independently with SciPy QUADPACK adaptive quadrature. The integration domain was split at (t=\sqrt W) and at additional finite breakpoints. The continuous phase was implemented using atan2, so that the argument follows the complex number continuously as its real part crosses zero.

| Sector | Parameters ((k,\nu,c)) | Non-integral contribution | Integral \(\mathcal G\) | Result |
|---|---|---:|---:|---:|
| Tensor control | (2, 0, −4) | −10.3284360229345025 | 14.0518774935877097 | 3.7234414706532072 |
| Vector | (2, −4, 0) | −20.4576837154036150 | 16.9808972357372963 | −3.4767864796663187 |

SciPy returned 3.7234414706531993 and −3.4767864796663197, with estimated absolute quadrature errors (8.1\times10^{-13}) and (1.2\times10^{-12}), respectively.

The one-argument principal arctangent was also tested. For the vector parameters it changes the result by approximately (1.52\times10^{-5}), far too little to explain the difference between −3.47678648 and +6.65246.

## 3. Finding

The printed continuation formula, evaluated with the continuous phase of its complex logarithm, reproduces the tensor-sector value and does not reproduce the published vector-sector value.

\[
\Delta_{\rm vector}
= -3.4767864796663 - 6.65246
\simeq -10.12924648.
\]

This is a reproducible discrepancy in the evaluation of the displayed formula. It is not yet proof that the original authors made a numerical error. Possible causes still include a misprint in the continuation formula, a transcription error in the source, a convention not explicit in the printed equations, or an error in the original numerical evaluation.

## 4. What is required to close the issue

1. Independently derive the analytic continuation of the defining vector spectral sum, without using Eqs. (A.33)–(A.35).
2. Verify the derivative by a separate subtraction or contour method, with explicit convergence/error bounds.
3. Compare the independent result with both the printed continuation formula and the published number.
4. Reconstruct the complete determinant combination, including every factor of (3^s), (1/2), zero-mode exclusion, and ghost contribution.
5. Only after that comparison should the published one-loop prefactor or any physical rate be revised.

## 5. Scope and caution

This note does not claim a corrected black-hole pair-creation rate. It does not establish that the alternative determinant value is the physically correct one. The previously discussed candidate prefactor and percentage reduction remain provisional and are not endorsed here. In particular, a vector-sector discrepancy alone cannot validate the complete (S^4) and (S^2\times S^2) determinant ratio.

The appropriate scientific claim at this stage is narrow:

**The vector-sector numerical value printed by Volkov and Wipf is not reproduced by direct evaluation of their printed Abel–Plana derivative formula under the continuous complex-phase convention. The discrepancy is sufficiently large to require independent resolution.**

## References

- M. S. Volkov and A. Wipf, “Black hole pair creation in de Sitter space: a complete one-loop analysis,” *Nuclear Physics B* 582 (2000), 313–362. arXiv:hep-th/0003081.
- QG-043, “Vector-sector zeta determinant: source-critical reproduction protocol,” Monolithic LLC, 18 December 2026: https://github.com/enuminous/papers/blob/research/qg-043-vector-zeta-reproduction/QG-043-Vector-Spectral-Determinant-Reproduction-2026-12-18.md
