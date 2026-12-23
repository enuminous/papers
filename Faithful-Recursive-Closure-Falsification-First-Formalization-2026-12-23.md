# A Falsification-First Formalization of Faithful Recursive Closure

**Author:** Matthew Chenoweth Wright  
**Date:** 23 December 2026  
**Status:** Formalization specification and research protocol; Lean implementation not yet executed  
**Version:** 0.1  
**Companion to:** *Faithful Recursive Closure: A Candidate Mathematical Architecture for Coherence, Distinction, and Validity Preservation*

## Abstract

This companion paper turns faithful recursive closure from a conceptual architecture into a falsification-first formalization programme. It specifies a minimal typed core, separates theorem obligations from application assumptions, identifies countermodels that a sound formalization must admit, and proposes a staged Lean 4 development with reproducible acceptance criteria. The central methodological claim is that a useful formalization must not merely prove preservation theorems: it must also expose invalid inferences, especially the inference from invariant preservation to injectivity, and the inference from one-step quantitative separation to a uniform lower bound under arbitrary iteration.

The programme is organized around explicit contracts for admissibility, invariant families, equivalence-relative distinction, gate semantics, and provenance. It distinguishes mathematical proof from implementation correctness, software execution from empirical validation, and a formal interface from evidence that a concrete system satisfies that interface. No Lean compilation, independent verification, or application-level validation is claimed in this version.

**Keywords:** Lean 4; formal verification; recursive systems; countermodels; invariants; injectivity; provenance; falsification; reproducibility.

---

## 1. Purpose and relation to the companion framework

The companion framework proposed a system
\[
\mathcal C=(X,A,\mathcal T,\mathcal I,G,P,\mathcal D)
\]
and called its target property *faithful recursive closure*. That paper stated a finite-iteration preservation theorem and showed by counterexample that invariant preservation does not imply distinction preservation.

This paper addresses the next question:

**What is the smallest formal development that makes those claims checkable, makes their assumptions visible, and gives an adversarial reviewer clear ways to break the proposal?**

The objective is not to formalize every application at once. It is to establish a small kernel of definitions and elementary results, then require each application bridge to supply its own typed data and proof obligations.

The paper has four commitments:

1. Every theorem must expose its assumptions in its statement.
2. Every proposed implication must be tested against countermodels.
3. Every application-specific claim must be separated from the generic mathematical core.
4. Every reported formal result must be tied to an exact source revision and reproducible build environment.

## 2. The minimal typed core

Let the state type be \(X\). The core interface consists of:

- \(A : X \to \mathrm{Prop}\), the admissibility predicate;
- \(T : X \to X\), one state transformation;
- \(I_j : X \to Y_j\), one or more invariant maps;
- \(G : X \to Z\), a gate value or gate observation;
- \(R : X \to X \to \mathrm{Prop}\), a declared equivalence relation;
- \(Q\), a provenance type;
- \(P : X \to Q\), a provenance assignment;
- \(U : Q \to Q\), a provenance update associated with \(T\).

The generic core should not assume that \(X\) is finite, metric, topological, physical, or computational. Such structures should be introduced only in the modules that need them.

### 2.1 Admissibility

One-step admissibility preservation is:

\[
\forall x,\ A(x) \to A(Tx).
\]

The finite-iteration obligation is:

\[
\forall n\in\mathbb N,\ \forall x,\ A(x)\to A(T^n x).
\]

This is a closure property under iteration. It does not imply that every state is admissible, that every transformation is authorized, or that the admissible set is nonempty.

### 2.2 Invariants

For an exact invariant \(I\), the one-step contract is:

\[
\forall x,\ A(x)\to I(Tx)=I(x).
\]

For an invariant family, each member needs its own codomain and equality relation. Equivariant invariance is a separate interface:

\[
I(Tx)=\rho(T)(I(x)).
\]

The formal development must not silently replace equivariance with equality. If a representation action \(\rho\) is used, its laws and compatibility with composition must be stated.

### 2.3 Distinction relative to equivalence

The equivalence relation \(R\) determines which differences matter. A transformation preserves distinctions relative to \(R\) when:

\[
A(x)\land A(y)\land T(x)=T(y)\to R(x,y).
\]

This is an injectivity condition on equivalence classes, not necessarily on raw states. It is meaningful only after reflexivity, symmetry, and transitivity of \(R\) have been established and after the domain on which the quotient is formed has been fixed.

A separate compatibility obligation is needed if the transformation is to act on equivalence classes:

\[
R(x,y)\to R(Tx,Ty).
\]

The first condition prevents collapse of inequivalent states; the second makes the quotient action well-defined. They are logically distinct and should be proved separately.

### 2.4 Gate semantics

A gate may be represented as a predicate, a value, or both. These designs should not be conflated.

A predicate gate might be:

\[
\operatorname{Allowed}(x):\mathrm{Prop}.
\]

A value gate might be:

\[
G:X\to Z
\]

for a type \(Z\) with an explicitly defined zero element and equality. A weighted functional can satisfy:

\[
G(x)=0\to F(x)=0.
\]

That implication is not, by itself, an admissibility theorem. The Lean development should encode the intended interpretation rather than treating a zero value as an implicit veto over every other property.

### 2.5 Provenance

The minimal update contract is:

\[
P(Tx)=U(P(x)).
\]

For a sequence of transformations, provenance updates must follow the same composition order as the transformations. If \(T_2\circ T_1\) is the composed state map, the corresponding update must be \(U_{T_2}\circ U_{T_1}\), subject to the chosen convention for function composition.

A provenance type that stores arbitrary text is not automatically a provenance proof. The formal obligations concern update existence, update order, and consistency.

## 3. Theorem obligations

The first Lean milestone should contain only elementary theorems whose assumptions are explicit.

### Theorem A — Admissibility under finite iteration

If \(A(x)\to A(Tx)\) for every state, then admissibility of \(x\) implies admissibility of \(T^n x\) for every finite \(n\).

**Proof obligation:** induction on \(n\), applying the one-step preservation hypothesis at the induction step.

### Theorem B — Exact invariant under finite iteration

If \(A(x)\to A(Tx)\) and \(A(x)\to I(Tx)=I(x)\), then for admissible \(x\), \(I(T^n x)=I(x)\) for every finite \(n\).

**Proof obligation:** combine Theorem A with induction. The admissibility theorem is needed to justify applying the invariant hypothesis at every later state.

### Theorem C — Gate-value preservation under finite iteration

If the gate value is preserved at every admissible step, then its value is constant along every finite trajectory beginning in an admissible state.

This theorem should be generic in the codomain and use only equality. It should not assume an order, metric, or physical interpretation.

### Theorem D — Provenance recurrence

If the provenance update equation holds at each step, then the provenance after \(n\) steps is the \(n\)-fold iterate of the update applied to the initial provenance, provided the update is state-independent as specified in this minimal model.

If the update depends on the state or transition, the recurrence must instead carry the evolving state and use a dependent update. The simple theorem must not be reused outside its stated interface.

### Theorem E — Quotient faithfulness

Given an equivalence relation \(R\), if \(T\) respects \(R\) and maps no pair of inequivalent admissible states to the same output, then the induced map on equivalence classes is injective.

The proof should explicitly construct or use the quotient type and show that the induced function is well-defined before proving injectivity.

## 4. Mandatory countermodels

A formalization that proves only positive preservation theorems is incomplete as a research instrument. The following countermodels are mandatory.

### Countermodel 1 — Constant invariant, collapsing transformation

Let \(X=\{a,b,c\}\), with:

\[
T(a)=a,\quad T(b)=a,\quad T(c)=c,
\qquad I(x)=0.
\]

Then \(I(Tx)=I(x)\) for every state, but \(T(a)=T(b)\) although \(a\ne b\).

**Required result:** a machine-checked witness that invariant preservation does not imply injectivity.

### Countermodel 2 — Nonconstant invariant with collapse inside a fiber

Let \(X=\{a,b,c\}\), set \(I(a)=I(b)=0\), \(I(c)=1\), and let \(T(a)=a\), \(T(b)=a\), \(T(c)=c\).

The invariant is nonconstant, is preserved by \(T\), and still fails to distinguish \(a\) from \(b\).

**Required result:** show that merely replacing a constant invariant with a nonconstant one does not repair the inference. Distinction may be preserved only relative to a declared equivalence that identifies the collapsed pair.

### Countermodel 3 — Decaying quantitative separation

Assume a one-step lower bound:

\[
d(Tx,Ty)\ge c\,d(x,y),\qquad 0<c<1.
\]

Iteration yields only:

\[
d(T^n x,T^n y)\ge c^n d(x,y).
\]

Since \(c^n\to0\), this estimate alone supplies no positive constant uniform in all \(n\).

**Required result:** a concrete metric example where the lower bound is attained and separation approaches zero. The theorem must not claim a uniform positive separation from a contraction factor below one.

### Countermodel 4 — Missing provenance update

A state may change while its provenance assignment remains fixed or becomes inconsistent with the transition. The state transformation can satisfy admissibility and invariant contracts while the provenance contract fails.

**Required result:** demonstrate that provenance continuity is an independent obligation, not a consequence of invariant preservation.

### Countermodel 5 — Undefined quotient action

If \(R\) is not preserved by \(T\), then \([x]\mapsto[Tx]\) may depend on the representative chosen for \([x]\).

**Required result:** exhibit a relation and transformation for which the proposed quotient map is not well-defined.

## 5. Lean 4 project structure

The initial project should be deliberately small:

\[
\texttt{FaithfulClosure/}
\]

Suggested module layout:

- Basic.lean: state, admissibility, transformation, iteration conventions.
- Invariants.lean: exact and equivariant invariant interfaces.
- Distinction.lean: equivalence relations, collapse condition, quotient faithfulness.
- Gate.lean: predicate gates and value gates as separate abstractions.
- Provenance.lean: update contracts and composition.
- Iteration.lean: finite-iteration preservation theorems.
- Countermodels.lean: explicit finite counterexamples.
- Quantitative.lean: metric lower bounds and the decaying-factor example.
- Main.lean: imports and top-level theorem inventory.

Pin the Lean toolchain and Mathlib revision in the project configuration. Record the exact compiler version, dependency lock state, build command, and commit SHA. Do not rely on an unpinned online playground as the reproducibility record.

### 5.1 A design rule for the Lean API

The API should make illegal assumptions difficult to hide. In particular:

- Keep admissibility hypotheses explicit in theorem statements.
- Do not bundle invariant preservation and injectivity into one unexplained typeclass.
- Represent equivalence-relative faithfulness separately from raw injectivity.
- Keep predicate gates distinct from numeric gate values.
- Make provenance update order explicit.
- Avoid unproved placeholders, unreviewed axioms, and opaque declarations in the accepted core.
- Keep application-specific assumptions outside the generic theorem modules.

The initial development should favor transparent definitions over an elaborate abstraction hierarchy. Abstraction is justified only when two or more concrete instances demonstrate that it reduces duplication without obscuring proof obligations.

## 6. Falsification protocol

Each result should have a stable identifier, source file, theorem or example name, assumptions, expected disposition, and reproducible command.

| ID | Claim under test | Required adversarial input | Acceptance condition |
|---|---|---|---|
| FC-F01 | Admissibility persists under iteration | One-step closure hypothesis | Theorem proved with explicit induction |
| FC-F02 | Exact invariants persist | Admissibility plus one-step equality | Theorem proved; no hidden totality assumption |
| FC-F03 | Invariance implies injectivity | Collapsing map preserving an invariant | Counterexample proved; implication rejected |
| FC-F04 | Nonconstant invariants prevent collapse | Nonconstant invariant with a shared fiber | Counterexample proved |
| FC-F05 | Positive one-step lower bound gives uniform separation | \(0<c<1\) | Claim rejected or strengthened by additional assumptions |
| FC-F06 | Quotient action is well-defined | Transformation not respecting equivalence | Counterexample proved |
| FC-F07 | Provenance follows state transitions | Missing or inconsistent update | Independent failure demonstrated |
| FC-F08 | Gate zero means inadmissible | Zero-valued gate with no predicate link | No inference accepted without an explicit bridge |

Disposition vocabulary:

- **PASS:** the stated theorem or counterexample is machine-checked under its recorded assumptions.
- **FAIL:** the stated claim is contradicted by a reproducible counterexample or a failed required property.
- **UNRESOLVED:** the formalization or evidence is insufficient to decide.
- **NOT APPLICABLE:** the test's preconditions do not apply to the declared model.

A failed theorem attempt is not automatically a counterexample. A timeout is not a proof of impossibility. A passing unit test is not proof of a general theorem unless the test itself is a formally verified theorem over the intended domain.

## 7. Evidence and reproducibility record

Every reported result should include:

1. repository and exact commit SHA;
2. Lean version and Mathlib revision;
3. complete build command and exit status;
4. theorem or example identifiers;
5. assumptions and imported axioms;
6. whether the result is a theorem, executable example, or test harness;
7. independent reproduction status;
8. known limitations.

A clean local build establishes that the submitted source compiles in the stated environment. It does not, by itself, establish that the definitions model the intended application or that the application satisfies the assumptions.

An independent reproduction should use a clean checkout and the pinned environment. The reproducer should verify both positive theorem targets and negative countermodel targets. A report that omits failed or unresolved tests is incomplete.

## 8. Application bridges: what must be supplied

The generic core should not claim that EFMW, SAM, ORION, or any external formalization satisfies faithful recursive closure. Each proposed bridge must supply an explicit mapping.

### 8.1 EFMW

A bridge must identify the state space, admissible states, transformations, invariant family, distinction relation, and measurable or formal evidence for each preservation claim. Physical interpretation requires additional mathematical and empirical obligations. A formal theorem about an abstract state type does not validate a physical theory.

### 8.2 Gate 0

A bridge must specify the exact gate functional, the zero-gate semantics, the relevant involution or symmetry, the domain restrictions, and the source version. Documentary correspondence is not independent Lean reproduction. The Gate 0 work remains attributed to Lucien V. Lavictoire; no authorship or endorsement inference follows from its use as a case study.

### 8.3 SAM

A bridge must encode the epistemic states and legal transitions, including guards, evidence requirements, provenance updates, and reversal or supersession rules. The labels SEALED, UNRESOLVED, HYPOTHETICAL, ASSERTED, VERIFIED, CONTRADICTED, SUPERSEDED, and REVOKED are not sufficient by themselves; the transition relation is the object to formalize.

### 8.4 ORION

A bridge must define principals, capabilities, authorization predicates, delegation transitions, identity equivalence, and provenance. In a distributed setting, the model must also state how concurrent or partially ordered events are represented. A single sequential transformation theorem cannot silently stand in for a concurrency model.

## 9. Research risks and likely failure modes

**Representation dependence.** The chosen state representation may encode distinctions that are not meaningful, or erase distinctions that matter. The equivalence relation is therefore part of the scientific model, not merely a technical convenience.

**Trivial invariants.** A constant invariant makes preservation vacuous. A useful invariant must be motivated by the target system and shown to constrain relevant behavior.

**Overly strong faithfulness.** Raw injectivity may be unnecessary when some states are intentionally equivalent. Conversely, an equivalence relation that is too coarse can make a lossy transformation appear faithful.

**Provenance formalism without trustworthy inputs.** A proof that a log update function is called does not prove that the logged event is true, complete, or authenticated. Those properties require a separate trust and evidence model.

**Gate ambiguity.** A zero score, a rejected transition, and an inadmissible state are different notions unless the model explicitly identifies them.

**Finite versus unbounded iteration.** The finite theorem applies to each natural-number iteration count. It does not automatically provide a uniform quantitative lower bound over all iteration depths.

**Concurrency.** Sequential composition may fail to capture race conditions, partial orders, or conflicting authority in a distributed system.

These are direct targets for adversarial review.

## 10. Milestones and exit criteria

### Milestone 1 — Generic theorem kernel

Deliver the basic definitions and Theorems A–D. Exit only when the source builds in a pinned environment and all theorem assumptions are visible.

### Milestone 2 — Countermodel suite

Deliver Countermodels 1–5 and FC-F03 through FC-F08. Exit only when the counterexamples compile and the expected invalid inferences are explicitly rejected.

### Milestone 3 — Quotient faithfulness

Formalize the equivalence relation, compatibility condition, quotient construction, and induced injectivity theorem. Include at least one positive and one negative finite example.

### Milestone 4 — Quantitative iteration

Formalize the one-step lower-bound composition theorem and a concrete example demonstrating decay when \(0<c<1\). State exactly what additional assumptions would be needed for uniform separation.

### Milestone 5 — Independent reproduction

Obtain a clean-checkout build by a reviewer who did not author the formalization. Record the source revision, environment, output, and any discrepancies.

### Milestone 6 — Application bridge

Only after the generic core is stable, formalize one application mapping. The bridge must identify which claims are proved abstractly, which assumptions are supplied by the application, and which remain empirical or unresolved.

## 11. Conclusion

Faithful recursive closure becomes a useful mathematical proposal only if its positive theorems and negative boundaries are both machine-checkable. The minimum credible formalization therefore includes finite-iteration preservation, quotient-relative faithfulness, provenance recurrence, and explicit countermodels showing that invariant preservation, gate values, and decaying separation bounds do not entail stronger properties without additional assumptions.

The proposed Lean programme is intentionally falsification-first. Its success criterion is not the number of theorems proved, but whether the formal system makes the architecture's assumptions precise, rejects invalid implications, and allows independent reviewers to reproduce both proofs and counterexamples.

**Disposition:** FORMALIZATION SPECIFICATION; LEAN IMPLEMENTATION NOT YET EXECUTED; COUNTERMODEL SUITE PROPOSED; APPLICATION BRIDGES NOT ESTABLISHED.

---

## Acknowledgments and attribution

The companion framework and formalization programme are authored by Matthew Chenoweth Wright. The Gate 0 material discussed as a possible application bridge is attributed to Lucien V. Lavictoire. Its inclusion does not transfer authorship or imply endorsement of the present framework.

## Revision policy

Future revisions must distinguish changes to definitions, theorem statements, implementation, and application mappings. A theorem should not be upgraded from proposed to machine-checked without a reproducible build and exact source revision. Application claims must retain their own evidence status and must not inherit the status of the generic formalization.
