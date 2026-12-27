# RED-QUEEN-001: Capacity-Normalization Semantic Preservation

**A Monolithic / EFMW Zoo assurance case**  
Matthew Chenoweth Wright  
26 December 2026

## Abstract

This note records a specification-to-implementation discrepancy identified while comparing the canonical Red Queen coherence equation, ME-062, with an integer-capacity helper reported in a Lean implementation. The canonical growth term is \(\alpha C(1-C/K)\), while the helper term is \(\alpha C(K-C)\). These expressions are not equivalent under identical parameter values: the latter is exactly \(K\) times the former. Equivalence requires an explicit gain conversion, \(\alpha_h=\alpha_c/K\), or an equivalent documented parameter convention.

A concrete case with \(K=2\), constant \(D=1\), and unit coefficients changes the qualitative equilibrium structure: the canonical equation has no real equilibrium, whereas the helper has a double equilibrium. This is a semantic-preservation issue, not necessarily a defect in Lean's proof checker or in the helper considered under its own intended convention. The intended parameter contract remains unresolved until the actual source definition and surrounding specifications are inspected.

The note also derives the local dynamics at the canonical saddle-node merger and records the epistemic status of the reported formal verification. No claim is made here that the cited Lean theorem has been independently reproduced or that the Red Queen equation is an empirically established physical law.

## 1. Scope and evidence boundary

This is a bounded mathematical assurance note about preserving the meaning of a mathematical specification across a representation change. It separates:

1. algebraic equivalence of two expressions;
2. qualitative consequences for equilibria and dynamics;
3. the intended semantics of implementation parameters;
4. formal verification of a particular implementation; and
5. historical provenance of how independent analyses were produced.

The canonical equation and the integer helper expression are the forms reported in the research exchange that motivated this note. The exact Lean file, helper definition, theorem statement, repository commit, and build log were not available for independent inspection at publication time. Accordingly, the Lean result below is attributed as a report, not represented as a reproduced verification.

## 2. Canonical model

The canonical ME-062 form under discussion is

\[
\dot C=\alpha C\left(1-\frac{C}{K}\right)-\beta D+\gamma\dot D.
\]

Here \(C\) denotes coherence, \(K\) a capacity parameter, and \(D\) an environmental-disorder variable. The parameters \(\alpha,\beta,\gamma\) require a dimensionally consistent interpretation. For the equilibrium calculations below, take \(\alpha>0\), \(K>0\), and treat the environmental forcing as fixed.

Define

\[
A=\beta D-\gamma\dot D.
\]

The autonomous scalar equation under fixed forcing is then

\[
\dot C=f(C)=\alpha C\left(1-\frac{C}{K}\right)-A.
\]

Equilibria satisfy

\[
\alpha C\left(1-\frac{C}{K}\right)=A.
\]

Solving the quadratic gives

\[
C_\pm=\frac K2\left(1\pm\sqrt{1-\frac{4A}{\alpha K}}\right).
\]

For nonnegative \(A\), real equilibria exist when \(0\le A\le\alpha K/4\). At a strict interior point with two distinct roots,

\[
f'(C)=\alpha\left(1-\frac{2C}{K}\right),
\]

so the lower root is locally unstable and the upper root is locally asymptotically stable. At the merger \(A=\alpha K/4\), the two roots coincide at \(C=K/2\), and linearization is inconclusive.

These are conditional results for the scalar equation with fixed environmental forcing. They do not establish that a coupled \(C,D\) system is stable, nor that the equation describes a physical process.

## 3. Specification-to-helper comparison

The reported integer helper uses the growth expression

\[
\alpha_h C(K-C),
\]

rather than the canonical expression

\[
\alpha_c C\left(1-\frac{C}{K}\right).
\]

The exact algebraic relation is

\[
C(K-C)=K C\left(1-\frac{C}{K}\right).
\]

Therefore,

\[
\alpha_h C(K-C)
=\alpha_c C\left(1-\frac{C}{K}\right)
\]

holds for all \(C\) when

\[
\boxed{\alpha_h=\frac{\alpha_c}{K}}.
\]

If the same numerical gain is supplied to both expressions, the vector fields differ by a factor of \(K\) in the growth term. A helper can still be correct if its parameter is explicitly defined as a capacity-scaled gain. The issue is whether that convention is stated and preserved at every interface.

### 3.1 Discriminating example

Set \(K=2\), \(D=1\), \(\dot D=0\), and \(\alpha=\beta=\gamma=1\).

The canonical equation becomes

\[
\dot C=C\left(1-\frac C2\right)-1
=-\frac{(C-1)^2+1}{2}.
\]

It is strictly negative for every real \(C\), so there is no real equilibrium.

The helper equation with identical numerical gains becomes

\[
\dot C=C(2-C)-1=-(C-1)^2.
\]

It has a double equilibrium at \(C=1\).

Thus the two formulations do not merely differ in scale: in this case they disagree on whether an equilibrium exists. This is a decisive counterexample to equivalence under identical gain values.

## 4. Dynamics at the canonical merger

At the canonical merger, \(A=\alpha K/4\), so

\[
\dot C=\alpha C\left(1-\frac CK\right)-\frac{\alpha K}{4}
=-\frac{\alpha}{K}\left(C-\frac K2\right)^2.
\]

Let \(u=C-K/2\). Then

\[
\dot u=-\frac{\alpha}{K}u^2,
\qquad
u(t)=\frac{u_0}{1+(\alpha/K)u_0t}.
\]

The equilibrium is semistable in the scalar model: initial conditions above \(K/2\) approach the equilibrium asymptotically, while initial conditions below it move downward. For \(0<C_0<K/2\), the trajectory reaches the boundary \(C=0\) after

\[
t_0=\frac K\alpha\left(\frac{1}{K/2-C_0}-\frac{2}{K}\right).
\]

This statement concerns the mathematical continuation up to the boundary; what happens at or beyond \(C=0\) requires a separately specified state-space and boundary rule. The result does not by itself establish stability of the full coherence-disorder system.

## 5. Assurance finding

**Finding ID:** RED-QUEEN-001  
**Title:** Capacity-Normalization Semantic Preservation

| Audit dimension | Disposition | Basis |
|---|---|---|
| Canonical/helper equivalence under identical gains | **FAIL** | Algebraic factor of \(K\); discriminating counterexample |
| Equivalence under explicit gain conversion | **PASS, conditional** | \(\alpha_h=\alpha_c/K\), with \(K\ne0\) |
| Qualitative dynamics preserved under identical gains | **FAIL** | Example changes from no equilibrium to a double equilibrium |
| Canonical equilibrium calculation | **PASS, conditional** | Direct quadratic solution under stated assumptions |
| Merger semistability calculation | **PASS, conditional** | Exact scalar solution at the merger |
| Intended implementation parameter semantics | **UNRESOLVED** | Actual helper contract and call sites not independently inspected |
| Reported Lean formal verification | **UNVERIFIED HERE** | Lean source, theorem, commit, and build evidence not independently reproduced |
| Empirical status of ME-062 | **NOT ESTABLISHED** | No empirical validation is supplied by this analysis |

The key disposition is not “the Lean proof is wrong.” A formal proof may be entirely correct for the helper it formalizes while the helper fails to preserve the intended canonical specification. Specification correctness and proof correctness are distinct assurance obligations.

## 6. Required repair and regression obligations

Before accepting the implementation as a faithful encoding of ME-062:

1. **Declare parameter semantics.** State whether the helper gain is the canonical gain divided by capacity, or whether the helper intentionally defines a different model.
2. **Centralize conversion.** If the helper uses \(C(K-C)\), provide a named conversion from canonical parameters rather than relying on callers to remember the normalization.
3. **Prove the bridge.** Formalize the identity
   \[
   \alpha_h=\alpha_c/K
   \implies
   \alpha_h C(K-C)=\alpha_c C(1-C/K).
   \]
4. **Add a counterexample regression.** Preserve the \(K=2\), unit-gain case as a test that distinguishes the two equations when no conversion is applied.
5. **Check call sites and units.** Verify that all uses of the helper pass the intended gain and that parameter dimensions remain consistent.
6. **Record the exact proof artifact.** Identify the Lean source path, theorem name, commit, Mathlib/toolchain versions, and successful build output.

A proof of the bridge theorem should be accompanied by tests or theorems showing that downstream properties are derived from the specification-preserving form, not merely from an unexamined helper.

## 7. Provenance and independent convergence

The analysis originated in a multi-agent research exchange involving separate analytical routes. One route examined the canonical scalar equation and its equilibria; another reportedly compared the canonical equation with an integer-capacity Lean helper and identified the normalization discrepancy.

This is not a blind replication. The participants shared the research question and some source context, and the second analyst had prior exposure to the target problem. The appropriate classification is **convergent complementary analysis with shared source exposure**, not fully independent discovery.

A proof artifact alone cannot establish the historical independence of the process that produced it. PEACHES-style provenance should therefore record at least:

- when each agent received the research question;
- which equations, conclusions, code, and proof artifacts were accessible;
- when each agent first recorded a conclusion;
- when disclosure between agents occurred; and
- which later changes followed disclosure.

Append-only, timestamped records can establish a documented disclosure chronology. They cannot, by themselves, prove the complete causal history of an agent's internal reasoning. The distinction between computational, informational, and judgmental independence must remain explicit.

## 8. Broader assurance lesson

A formal proof can be impeccable while proving properties of a model that does not preserve the intended specification. The assurance chain must therefore include both:

- **internal verification:** the implementation satisfies its formal theorems; and
- **semantic preservation:** the implementation corresponds to the intended mathematical specification under an explicit parameter and representation contract.

For Monolithic's bounded technical audits, this is a concrete specification-to-implementation review pattern: compare source equations with executable/formal representations, derive the exact bridge conditions, and construct small counterexamples that expose qualitative divergence.

## 9. Limitations and next evidence

This publication records the mathematical discrepancy as reported and independently checks the algebra presented here. It does not inspect or reproduce the underlying Lean implementation. The following remain open:

- exact helper source and theorem identifiers;
- the implementation's declared gain convention;
- proof and build reproducibility;
- dimensional analysis of all ME-062 parameters;
- the dynamics of a coupled \((C,D)\) model; and
- empirical adequacy of the Red Queen interpretation.

The next review should obtain the exact Lean helper definition and the theorem establishing the claimed integer-capacity family. Only then can the implementation disposition be finalized.

## Conclusion

RED-QUEEN-001 demonstrates why formal assurance must test semantic preservation, not just theorem validity. Under identical gains, the canonical and helper expressions are not equivalent; under an explicit capacity-normalized gain conversion, they are algebraically equivalent. The intended convention and actual Lean artifact remain to be verified. This is a bounded, falsifiable assurance finding—not a claim that ME-062 is a validated physical law.

---
**Status:** Mathematical analysis recorded; implementation contract unresolved; Lean reproduction pending; empirical interpretation unvalidated.
