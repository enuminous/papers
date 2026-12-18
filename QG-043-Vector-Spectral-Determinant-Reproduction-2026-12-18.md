# QG-043 — Vector-sector zeta determinant: source-critical reproduction protocol

Matthew Chenoweth Wright — Monolithic LLC  
2026-12-18

**Status: OPEN — source audit performed; independent numerical reproduction NOT YET PASSED.**  
**Claim class:** documentary/source audit and computational protocol. This record does not claim a corrected determinant or a corrected black-hole nucleation rate.

## 1. Objective

Resolve the discrepancy between the published (S^4) one-loop determinant calculation of Volkov and Wipf and a previously recorded alternative vector contribution. The decisive target is the published value

[
Q'(2,-4,0mid 0)=6.65246
]

and the combined determinant coefficient

[
\Upsilon_1=6.10158.
]

The alternative value previously recorded as (-3.4767864797) is retained as an **unverified historical candidate**, not treated as a reproduced result. Its derivation, spectral object, branch conventions, and normalization have not yet been established.

## 2. Primary source and exact source locations

M. S. Volkov and A. Wipf, “Black hole pair creation in de Sitter space: a complete one-loop analysis,” *Nuclear Physics B* 582 (2000), 313–362, arXiv:hep-th/0003081.

Primary PDF: https://www.idpoisson.fr/volkov/instantons.pdf  
arXiv: https://arxiv.org/abs/hep-th/0003081

Relevant locations in the published paper:

- Table 2, printed p. 341: (S^4) fluctuation spectra and degeneracies.
- Eqs. (5.32)–(5.35), printed pp. 346–347: vector and tensor zeta functions and definition of (Q).
- Eqs. (5.40)–(5.43), printed p. 347: determinant combination and (S^4) partition function.
- Appendix Eqs. (A.25)–(A.37), printed pp. 355–357: Abel–Plana continuation and numerical values of (Q').
- Appendix Eqs. (A.30)–(A.35): continuation formula for (Q) and its derivative.

## 3. Source transcription

The paper defines

[
Q(k,\nu,c\mid s)
=\sum_{j=k}^{\infty}
\frac{(2j+3)(j(j+3)+c)}
{(j(j+3)+\nu)^s}.
\tag{A.30-definition}
]

For the positive transverse vector modes, Eq. (5.32) gives a sum beginning at (j=2), with eigenvalue proportional to (j(j+3)-4) and degeneracy proportional to (j(j+3)(2j+3)). The corresponding printed Eq. (5.33) is text-extracted as (Q(1,-4,0\mid s)), whereas the determinant combination in Eq. (5.41) and the appendix evaluation in Eq. (A.36) use (Q(2,-4,0\mid s)).

**Source-critical issue:** at (j=1), (j(j+3)-4=0). Therefore the literal series defining (Q(1,-4,0\mid s)) includes a zero denominator. The physical positive-mode sum starts at (j=2). The (k=1) notation in the extracted Eq. (5.33) cannot be used literally without explaining the zero-mode exclusion or a typographical/transcription issue. The later (k=2) usage is consistent with the positive-mode lower limit. This discrepancy must be checked against the page image or publisher typesetting before silently correcting the source.

The paper's Eq. (5.41) defines the determinant combination as

[
\zeta(s)=3^s\left[
\frac{5}{12}Q(2,0,-4\mid s)
-\frac14 Q(2,-4,0\mid s)
\right].
\]

The appendix reports

[
Q'(2,0,-4\mid0)=3.72344,
\qquad
Q'(2,-4,0\mid0)=6.65246,
\]

and consequently

[
\zeta'(0)=\Upsilon_1=6.10158.
\]

These are the published target values, not independent reproductions by this project.

## 4. Continuation method to reproduce

The paper applies the Abel–Plana formula (A.25) to the defining series. For (Q), it introduces

[
f(z)=
\frac{(2z+3)(z(z+3)+c)}
{(z(z+3)+\nu)^s},
\]

and obtains the continuation in Eq. (A.31), with

[
W=k(k+3)+\nu.
]

Differentiating at (s=0) gives Eq. (A.33), with the integral term (G) defined by Eqs. (A.34)–(A.35). The paper reports evaluating this integral numerically to obtain the two values in Eq. (A.36).

A faithful implementation must transcribe the complete Eq. (A.33) prefactor and Eq. (A.34) integrand from the page image, including the phase/branch convention for

[
\Psi=\arctan\frac{(2k+3)t}{W-t^2}
]

as typeset. A naive principal-value arctangent is not accepted unless shown to implement the same continuous phase convention. The PDF text extraction alone is not sufficient to settle this branch issue.

## 5. Required reproduction protocol

### A. Freeze the mathematical object

1. Transcribe Table 2's vector eigenvalues and degeneracies.
2. Write the positive transverse vector spectral sum explicitly, with its lower limit (j=2).
3. Record the zero-mode treatment separately; do not include a zero eigenvalue in a positive-spectrum zeta sum.
4. Derive the conversion from that sum to (Q(2,-4,0\mid s)), including all factors of (3^s), (1/2), and any longitudinal/vector contributions in the full determinant.
5. Resolve the (Q(1,-4,0\mid s)) notation in Eq. (5.33) against the page image and the later equations.

### B. Reproduce the published analytic continuation

1. Transcribe Eqs. (A.30)–(A.35) from the PDF page image.
2. Implement the Abel–Plana continuation independently of the original author's numerical implementation.
3. State the complex phase convention and branch cuts explicitly.
4. Evaluate (Q'(2,0,-4\mid0)) and (Q'(2,-4,0\mid0)) at increasing precision.
5. Demonstrate numerical convergence by independent quadrature strategies and tail/error bounds.
6. Recover the published rounded values (3.72344) and (6.65246), or report a quantified failure to do so.

### C. Independent cross-check

1. Construct a second implementation from the original spectral sum, using a separately derived analytic continuation or a controlled subtraction scheme.
2. Compare it against the Abel–Plana implementation over a non-singular test set of ((k,\nu,c)) values where the defining sum and continuation can both be checked.
3. Verify (Q( k,\nu,c\mid0)) against Eq. (A.32) and the scaling checks in Eqs. (5.37)–(5.39).
4. Use the tensor sector (Q(2,0,-4\mid s)) as a control, not as evidence that the vector sector is correct.

### D. Audit the alternative value

The recorded value (-3.4767864797) must be accompanied by:

- exact defining spectral sum and lower limit;
- eigenvalues and degeneracies;
- zero-mode exclusions;
- analytic continuation formula;
- branch and contour choices;
- numerical precision and convergence evidence;
- a direct comparison with the published (Q'(2,-4,0\mid0)).

Until these are available, it is not legitimate to describe the alternative value as a correction to the Volkov–Wipf vector determinant.

### E. Propagate only after reproduction

Recompute the full (S^4) determinant combination using the verified (Q') values and Eq. (5.41). Then independently reconstruct the remaining (S^2\times S^2) determinant and all zero/negative-mode and isometry factors before recomputing the rate. Do not compare a candidate coefficient against both 14.246056 and the paper's printed 14.338 without tracing the origin and conventions of each number.

## 6. Acceptance criteria

**PASS — published reproduction:** the independent implementation recovers both Eq. (A.36) values within a declared tolerance, reproduces \(\Upsilon_1=6.10158\), and passes the scaling and control checks.

**PASS — discrepancy isolated:** the alternative value is reproduced from a fully specified but demonstrably different spectral object or prescription, and the exact difference is identified.

**FAIL:** a claimed reproduction violates the source spectrum, includes an excluded zero mode, mishandles a branch, or fails convergence checks.

**UNRESOLVED:** source transcription, branch conventions, or numerical stability prevent a decisive comparison.

No rate correction is accepted merely because a numerical coefficient differs.

## 7. Current findings and limitations

- The source's determinant formula and appendix target values are confirmed by direct inspection of the published PDF text.
- The vector positive-mode sum begins at (j=2); the extracted Eq. (5.33) notation (Q(1,-4,0\mid s)) is internally problematic under the stated definition because its (j=1) denominator vanishes. This is flagged for page-image verification, not silently repaired.
- The published determinant combination and appendix target use (Q(2,-4,0\mid s)).
- No independent high-precision reproduction has yet passed.
- The alternative value (-3.4767864797) remains unverified.
- No corrected one-loop prefactor or physical nucleation-rate claim follows from this record.

## 8. Research disposition

QG-043 is a source-critical reproduction task. The first deliverable is a verified transcription of the vector spectrum and the Abel–Plana branch prescription. The second is a reproducible numerical implementation with convergence evidence. Only then can the competing determinant values be adjudicated.

**Current disposition: OPEN / UNRESOLVED.**


## 9. First numerical execution — 2026-12-18

The displayed Eqs. (A.33)–(A.35) were transcribed from the publisher PDF page image (printed p. 357), not solely from OCR. In particular,

\[
\begin{aligned}
\mathcal G=\int_0^\infty\frac{dt}{e^{2\pi t}-1}\{&
t[6k(k+3)+2c+9-2t^2]\ln\mathcal A\\
&+[4k^3+18k^2+(18+4c)k+6c-6(2k+3)t^2]\Psi\},
\end{aligned}
\]

\[
\mathcal A=t^4+(2W-4\nu+9)t^2+W^2,
\qquad
\Psi=\arctan\frac{(2k+3)t}{W-t^2},
\qquad W=k(k+3)+\nu,
\]

and

\[
\begin{aligned}
Q'(k,\nu,c\mid0)=&
-(k+\tfrac32)(W+c-\nu)\ln W\\
&+\tfrac12(\ln W-\tfrac12)W^2
+(c-\nu)(\ln W-1)W+\mathcal G.
\end{aligned}
\]

### Numerical method

Two independent numerical quadrature implementations were used:

- arbitrary-precision mpmath quadrature at 40 decimal digits, split at t=sqrt(W) and additional finite breakpoints;
- double-precision SciPy QUADPACK adaptive quadrature, split at t=sqrt(W), with reported absolute error estimates.

For the arctangent, the continuous phase was implemented as atan2((2k+3)t,W-t^2), which follows the continuous argument from 0 to pi as the denominator crosses zero. The principal one-argument arctangent was also checked; for the vector parameters it changes the result by only about 1.52e-5, not by the amount needed to reach the published value.

### Results

| Parameters | Base terms outside G | G | Q' |
|---|---:|---:|---:|
| k=2, nu=0, c=-4 | -10.3284360229345025 | 14.0518774935877097 | 3.7234414706532072 |
| k=2, nu=-4, c=0 | -20.4576837154036150 | 16.9808972357372963 | -3.4767864796663187 |

SciPy independently returned 3.7234414706531993 and -3.4767864796663197, with estimated absolute quadrature errors 8.1e-13 and 1.2e-12, respectively.

**Interpretation:** the tensor control reproduces the paper's 3.72344. The vector calculation reproduces the previously recorded alternative value -3.4767864797, not the paper's 6.65246. The disagreement is therefore present in the displayed vector continuation evaluation, not a mere failure to execute the integral accurately.

### What this does not yet prove

This is not yet an independent derivation from the original vector spectral sum. It establishes that a faithful numerical evaluation of the displayed A.33–A.35 expressions, with the continuous arctangent phase, yields the alternative number. It does not establish whether the paper's quoted 6.65246 is a numerical error, a transcription error in one of A.33–A.35, or a different unstated branch/prescription. The branch test specifically makes a simple arctangent branch jump an implausible explanation for the approximately 10.12925 discrepancy.

### Revised disposition

- Tensor integral: **PASS** against the published rounded value.
- Vector integral as printed: **PASS** for reproducibility of -3.4767864796663 under the stated continuous-phase convention.
- Vector integral versus published 6.65246: **FAIL / discrepancy confirmed**, pending audit of the spectral sum and derivation of A.33–A.35.
- Full determinant and physical rate: **NOT PASSED**. No corrected rate is asserted.
