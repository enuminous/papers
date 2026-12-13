# A Singular Boundary Comes Into Focus: The Ignorance Extraction Engine Advances Its Schur-Complement Programme

*By Matthew Chenoweth Wright*  
*13 December 2026*

The latest stage of the Ignorance Extraction Engine (IEE) has produced a modest but important result in the mathematics of positive-semidefinite block systems: a scalar theorem covering the singular boundary has now passed its complete Lean verification workflow, while the next step—a formal treatment of nullspace compatibility in general block matrices—has begun.

The distinction matters. A Schur complement is a powerful way to reduce a block-matrix positivity question, but the familiar inverse-based formula assumes that the block being eliminated is invertible. When that block is merely positive semidefinite, it may have null directions. Those directions cannot simply be divided away.

The IEE programme is now working through that boundary explicitly.

## The scalar case is closed—and formally checked

The Round 7 result establishes the complete positivity criterion for a real symmetric two-by-two quadratic form:

\[
q(x,y)=ax^2+2bxy+cy^2.
\]

The form is nonnegative for every real pair \((x,y)\) if and only if

\[
a\geq0,\qquad c\geq0,\qquad ac-b^2\geq0.
\]

The familiar completed-square argument handles the case \(a>0\). The important boundary case is \(a=0\). There, nonnegativity for every value of \(x\) forces the cross-term coefficient \(b\) to vanish. The quadratic form then reduces to \(cy^2\), which is nonnegative precisely when \(c\geq0\).

This is elementary linear algebra, not a new theorem about quantum fields. Its value in this programme is methodological: it prevents a proof from quietly assuming an inverse where none exists.

The Lean theorem `YMCoarse001.scalar_block_form_psd_iff` records the branch-complete statement. The final repair commit, `ee929f1e19a2a1f978866a23cc0e005a6e1063fe`, passed GitHub Actions run [49044632950](https://github.com/enuminous/papers/actions/runs/49044632950). The workflow completed the Lean build, project axiom audit, axiom-audit test, and dependency-pin recording steps successfully.

That is a stronger status than an informal derivation or a script checking selected examples: the stated Lean theorem was accepted by the pinned project build and the project's axiom-audit process.

## The next obstruction is not an inverse—it is compatibility

Round 8 moves from a scalar coefficient to a block matrix,

\[
M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
\]

where \(A\) is symmetric and positive semidefinite, but may be singular.

For a positive-definite \(A\), the usual Schur-complement test uses

\[
C-B^TA^{-1}B\succeq0.
\]

That expression cannot simply be carried over when \(A^{-1}\) does not exist. In the singular case, the cross block must first respect the nullspace of \(A\).

The analytic argument is direct. Suppose the full block matrix is positive semidefinite, and take a vector \(u\) in the kernel of \(A\). For any vector \(v\), evaluate the full quadratic form on \((tu,v)\), where \(t\) is any real number. Because \(Au=0\), the result has the form

\[
2t\,u^TBv+v^TCv.
\]

It must remain nonnegative for every real \(t\). An affine function of an unrestricted real variable cannot remain nonnegative if its slope is nonzero. Consequently,

\[
u^TBv=0
\]

for every \(v\), and therefore

\[
\ker A\subseteq\ker B^T.
\]

For a finite-dimensional symmetric operator, this is equivalent to the range condition

\[
\operatorname{range}(B)\subseteq\operatorname{range}(A).
\]

This compatibility condition is the missing ingredient in a naive singular Schur-complement argument.

## A generalized criterion, still awaiting formal proof

With the Moore–Penrose pseudoinverse \(A^\dagger\), the expected finite-dimensional criterion is

\[
M\succeq0
\quad\Longleftrightarrow\quad
\left[
\operatorname{range}(B)\subseteq\operatorname{range}(A)
\;\text{and}\;
C-B^TA^\dagger B\succeq0
\right],
\]

under the stated symmetry and positivity hypotheses.

The proof uses the compatibility condition to establish \(AA^\dagger B=B\), then completes the square:

\[
x^TAx+2x^TBy+y^TCy
=
(x+A^\dagger By)^TA(x+A^\dagger By)
+y^T(C-B^TA^\dagger B)y.
\]

The formula explains why the range condition is not optional. The residual inequality alone does not control cross-couplings into null directions.

This generalized criterion is the analytic target of Round 8. It is not yet a Lean-verified theorem in the repository. Its pseudoinverse identities, range/kernel equivalence, and matrix-level proof remain formalization obligations.

## The first formal step in Round 8

The first new Lean lemma isolates the scalar logical step used in the nullspace argument:

\[
\left(\forall t\in\mathbb R,\;2tk+d\geq0\right)
\Longrightarrow k=0.
\]

It is recorded as `YMCoarse001.affine_nonneg_all_reals_forces_slope_zero` in [the formalization source](https://github.com/enuminous/papers/blob/main/formal/efmw-local-repair/YMCoarse001.lean), commit `50110f83e260ce1dfac58ff110617fc232ad3930`.

At the latest workflow check, the Lean build step had completed successfully and the project axiom audit was running; the audit test and final workflow steps were still pending. Accordingly, the lemma's build step is complete, but the full workflow is not yet recorded as passed. Nor does this scalar lemma, by itself, prove the matrix-level kernel inclusion. It formalizes one component of the argument.

## What the computational checks do—and do not—show

The Round 8 exact-rational test script checks six compatible examples spanning fine-block ranks zero, one, and two. In those cases, full-matrix positivity, compatibility, and positivity of the generalized residual agree. It also checks an adversarial example in which the residual is positive but nullspace compatibility fails; the full block matrix is not positive semidefinite.

Those checks are useful counterexample tests. They are not a proof of the general theorem, a randomized stress campaign, or independent replication.

## The work still ahead

The immediate sequence is now sharply defined:

1. Lift the scalar affine-slope lemma into a matrix-level nullspace compatibility theorem.
2. Formalize the equivalence between kernel orthogonality and range inclusion for symmetric finite-dimensional operators.
3. State and prove the required Moore–Penrose pseudoinverse identities under explicit hypotheses.
4. Formalize the generalized Schur-complement criterion in Lean.
5. Expand exact-rational adversarial tests and seek independent review.
6. Only then attempt an application to a concrete coarse operator.

The physical motivation in this line of work includes questions about coarse-graining and spectral estimates in Yang–Mills theory. But the current result is an algebraic prerequisite, not a physical estimate. No Yang–Mills coarse spectral lower bound, continuum limit, existence theorem, or mass gap has been established by these rounds.

That boundary is part of the point. The IEE's stated method is to separate what has been derived, what has been formally verified, what has only been tested on examples, and what remains unresolved. In this stage, the scalar theorem has cleared the formal verification gate. The general singular-block theorem has not.

---

### Research record

- **Round 7 paper:** [Degenerate Scalar Blocks and the PSD Boundary](https://github.com/enuminous/papers/blob/main/Ignorance-Extraction-Engine-Round-7-Degenerate-Scalar-Blocks-and-PSD-Boundary-2026-12-12.md)
- **Round 8 paper:** [Singular Block Compatibility and the Generalized Schur Boundary](https://github.com/enuminous/papers/blob/main/Ignorance-Extraction-Engine-Round-8-Singular-Block-Compatibility-Generalized-Schur-2026-12-13.md)
- **Lean source:** [YMCoarse001.lean](https://github.com/enuminous/papers/blob/main/formal/efmw-local-repair/YMCoarse001.lean)
- **Round 7 successful verification:** [GitHub Actions run 49044632950](https://github.com/enuminous/papers/actions/runs/49044632950)
- **Round 8 current verification:** [GitHub Actions run 49044878618](https://github.com/enuminous/papers/actions/runs/49044878618); overall workflow and axiom audit pending at time of writing.

*This report describes finite-dimensional mathematical work and its verification status. It does not claim a solution to a Millennium Prize Problem or a new result in fundamental physics.*
