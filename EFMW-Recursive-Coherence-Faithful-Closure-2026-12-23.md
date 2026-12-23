# Faithful Recursive Closure: A Candidate Mathematical Architecture for Coherence, Distinction, and Validity Preservation

**Author:** Matthew Chenoweth Wright  
**Date:** 23 December 2026  
**Status:** Research proposal; elementary results stated; Lean formalization pending  
**Version:** 0.1

## Abstract

This paper proposes *faithful recursive closure* as a mathematical architecture for studying systems that undergo repeated transformation while retaining specified distinctions, validity conditions, invariants, and traceable provenance. It separates five properties that are often conflated: admissibility preservation, invariant preservation, distinction preservation, gate compatibility, and provenance continuity.

The central observation is that invariant preservation alone does not guarantee preservation of distinctions. A non-injective transformation can map distinct states to the same state while preserving a chosen scalar invariant. Boundedness likewise does not imply injectivity, provenance continuity, or uniform preservation of distinctions under iteration.

We propose a structured system
\[
\mathcal C=(X,A,\mathcal T,\mathcal I,G,P,\mathcal D),
\]
where \(X\) is a state space, \(A\) an admissible subset, \(\mathcal T\) a family of authorized transformations, \(\mathcal I\) a family of invariants, \(G\) a gate or validity functional, \(P\) provenance data, and \(\mathcal D\) a distinguishability structure. We state an elementary finite-iteration theorem, give a counterexample to the implication from invariant preservation to distinction preservation, and identify uniform recursive distinction as an open problem. Connections to EFMW, Lucien V. Lavictoire's Gate 0 formalization, SAM, and ORION are treated as research correspondences, not established equivalences.

**Keywords:** recursive systems; invariants; admissible dynamics; distinguishability; injectivity; provenance; formal verification; coherence.

---

## 1. Research question

Under what conditions can a system undergo repeated authorized transformations while preserving its admissibility, specified invariants, relevant distinctions, and traceable provenance?

We call the target property *faithful recursive closure*. This is a proposed technical term, not an established universal definition of coherence. The paper's purpose is to make the required assumptions explicit and machine-checkable.

## 2. Mathematical setting

Let \(X\) be a set and \(A\subseteq X\) the admissible states. Let \(\mathcal T\) be a family of maps \(T:X\to X\). When \(\mathcal T\) contains the identity and is closed under composition, it forms a transformation monoid.

Let \(\mathcal I\) be a family of maps \(I_j:X\to Y_j\). Exact invariant preservation means
\[
I_j(Tx)=I_j(x).
\]
Equivariant preservation is a distinct condition:
\[
I_j(Tx)=\rho_j(T)I_j(x),
\]
where the action \(\rho_j\) must be specified. These cases must not be conflated.

Let \(G:X\to[0,1]\) be a gate or validity score. A zero-gate veto may be expressed as
\[
G(x)=0\implies F(x)=0.
\]
This is a property of the specified functional. It does not by itself establish that the gate is physically meaningful or empirically calibrated.

Let \(d:X\times X\to[0,\infty)\) be a distinguishability measure or pseudometric. If \(d\) is only a pseudometric, distinct points may have zero distance; the induced equivalence relation must be declared.

## 3. Definitions

**Definition 1 — Admissibility preservation.** A transformation \(T\) preserves admissibility on \(A\) when
\[
T(A)\subseteq A.
\]

**Definition 2 — Invariant preservation.** A transformation preserves an invariant family on \(A\) when, for every \(x\in A\) and every \(I_j\in\mathcal I\),
\[
I_j(Tx)=I_j(x).
\]
Equivariant invariants are recorded separately with their declared representation law.

**Definition 3 — Distinction preservation.** Given a declared equivalence relation \(\sim\) on \(A\), a transformation is faithful with respect to \(\sim\) when
\[
T(x)=T(y)\implies x\sim y
\qquad (x,y\in A).
\]
Equivalently, where well-defined, the induced map on equivalence classes is injective.

A quantitative alternative, for a metric or pseudometric \(d\), is
\[
d(Tx,Ty)\geq c\,d(x,y)
\]
for a constant \(c>0\) and all relevant pairs. This condition is not identical to injectivity unless the distance structure separates the relevant states.

**Definition 4 — Provenance extension.** Let \(Q\) be a provenance space, \(P:X\to Q\) a provenance assignment, and \(U_T:Q\to Q\) an update operation. Provenance compatibility requires
\[
P(Tx)=U_T(P(x)).
\]
For sequences of transformations, update operations must compose consistently with transformation composition. A log field alone does not establish this property.

**Definition 5 — Faithful recursive closure.** A system \((X,A,\mathcal T,\mathcal I,G,P,\mathcal D)\) has faithful recursive closure relative to its declared equivalence, invariant, gate, and provenance specifications when every authorized finite composition:
- maps admissible states to admissible states;
- obeys the specified invariant or equivariance laws;
- preserves declared distinctions;
- respects gate semantics; and
- admits a provenance update consistent with composition.

This property is relative to the selected representation and declared relevance relation. It is not asserted to be representation-independent.

## 4. Elementary finite-iteration theorem

**Theorem 1 — Finite preservation under iteration.**

Let \(X\) be a set, \(A\subseteq X\), and \(T:X\to X\). Suppose:

1. \(T(A)\subseteq A\);
2. \(I(Tx)=I(x)\) for every \(x\in A\);
3. \(G(Tx)=G(x)\) for every \(x\in A\);
4. a provenance update \(U_T\) is defined and applied at every step.

Then, for every \(x\in A\) and integer \(n\geq0\),
\[
T^n(x)\in A,\qquad I(T^n(x))=I(x),\qquad G(T^n(x))=G(x).
\]
The provenance record after \(n\) steps is obtained by applying the update operation \(n\) times.

**Proof.** Induct on \(n\). At \(n=0\), the identity transformation leaves the state and quantities unchanged. Assume the claims hold at \(n\). Since \(T^n(x)\in A\), condition 1 gives \(T^{n+1}(x)\in A\). Conditions 2 and 3 applied to \(T^n(x)\) yield
\[
I(T^{n+1}x)=I(T^n x)=I(x),
\]
and similarly for \(G\). Provenance is extended by the stipulated update at the next step. Thus the claims hold at \(n+1\). \(\square\)

The theorem is elementary. Its value is architectural: it states exactly which assumptions suffice for finite-iteration preservation. It does not establish that any particular physical, cognitive, computational, or organizational system satisfies those assumptions.

For a family of transformations, the corresponding result applies to any finite sequence if every authorized transformation preserves the relevant structures and provenance updates compose consistently.

## 5. Invariance does not imply faithfulness

**Proposition 2 — Scalar invariant preservation does not imply distinction preservation.**

There exist \(X\), \(I\), and a non-injective transformation \(T\) such that \(I(Tx)=I(x)\) for all \(x\), while distinct states are mapped to the same state.

**Counterexample.** Let \(X=\{a,b,c\}\), define \(T(a)=a\), \(T(b)=a\), and \(T(c)=c\), and let \(I(x)=0\) for every \(x\). Then \(I(Tx)=I(x)\) for all \(x\), but \(a\ne b\) while \(T(a)=T(b)\). Therefore invariant preservation does not imply injectivity or distinction preservation. \(\square\)

This counterexample establishes a logical separation, not a deep dynamical result. More informative future examples should use nonconstant invariants, nontrivial dynamics, and application-specific equivalence relations.

## 6. Quantitative distinction under recursion

Suppose \(d\) is a metric and
\[
d(Tx,Ty)\geq c\,d(x,y)
\]
for all relevant pairs, where \(c>0\). Iteration gives
\[
d(T^n x,T^n y)\geq c^n d(x,y).
\]

If \(c\geq1\), this gives a non-contraction lower bound. If \(0<c<1\), the bound decays with \(n\), and does not guarantee positive separation uniformly over all iteration depths.

This identifies a central open problem: find useful sufficient conditions for uniform distinction preservation under arbitrary finite composition without requiring every transformation to be an isometry.

Candidate avenues include lower-Lipschitz bounds with composition-aware constants, compactness and uniform separation, invariant partitions and injective quotient maps, reversible dynamics on admissible subsets, and information-theoretic distinguishability measures with explicit data-processing bounds. These are research directions, not results established here.

## 7. Gate semantics

A gate can play at least two distinct roles:

1. **Admissibility predicate:** a state is permitted when \(G(x)>0\), or when it satisfies a separately specified predicate.
2. **Weighting functional:** a gate scales a quantity, for example \(F(x)=G(x)H(x)\).

These roles must be distinguished. If \(G(x)=0\implies F(x)=0\), this is an algebraic veto property of the functional. It does not automatically imply that the state \(x\) is inadmissible or that all information about \(x\) has been erased.

Lucien V. Lavictoire's Gate 0 material provides a concrete case study of a zero-gate branch and specified involution-invariance claims. Its documentary intake and independent-reproduction limitations remain in force. No general theorem about faithful recursive closure follows from that example alone.

## 8. Research correspondences and boundaries

The architecture may provide a common language for comparing several research programs. The correspondences below are hypotheses about useful interfaces, not established equivalences.

**EFMW.** Recursive-coherence work motivates questions about persistence, state distinction, and closure under recursive transformation. This paper supplies a set-theoretic and metric language for stating some of those questions. It does not prove an EFMW physical theory.

**Lavictoire Gate 0.** The supplied material documents a gated functional with a zero-veto definition, conditional non-negativity, and a specified involution-invariance inventory. It may serve as a case study for gate and invariant interfaces. Its stated limitations concerning matching structures and the simplified nonstandard commutation table remain in force.

**SAM.** The epistemic states SEALED, UNRESOLVED, HYPOTHETICAL, ASSERTED, VERIFIED, CONTRADICTED, SUPERSEDED, and REVOKED suggest a typed transition system in which evidence status and provenance are explicit. A formal bridge must define state space, allowed transitions, guards, and provenance-update laws. A list of labels alone is not a proof.

**ORION.** Work on distributed focality, authority, capability, and provenance suggests an application in which transformations include delegation and action authorization. A mathematical bridge must specify actors, capabilities, transitions, authorization predicates, and the equivalence relation under which identity is preserved. This paper does not assert that ORION satisfies the proposed axioms.

## 9. Lean 4 formalization plan

The first formalization should encode the elementary results without application-specific assumptions.

Core objects:
- state type \(X\);
- admissibility predicate \(Admissible:X\to Prop\);
- transformation \(T:X\to X\);
- invariant \(I:X\to Y\);
- gate \(G\) into a suitably ordered type;
- equivalence relation \(Equivalent:X\to X\to Prop\);
- provenance type \(Q\) and update function \(U\).

Initial theorem targets:
1. admissibility is preserved by finite iteration;
2. exact invariants are preserved by finite iteration;
3. gate values are preserved by finite iteration;
4. provenance updates compose along iteration;
5. a concrete counterexample to invariant-implies-injective;
6. injectivity of the induced quotient map under explicit compatibility assumptions;
7. the \(c^n\) lower-bound result from a one-step lower-Lipschitz condition.

Use a pinned Lean and Mathlib environment. Record axioms, dependencies, and all hypotheses. No theorem should be described as independently verified until a clean build and source review are complete.

## 10. Proposed experiment: EFMW-RCP-001

**Question:** Which combinations of admissibility, invariant preservation, gate compatibility, distinction preservation, and provenance continuity are sufficient for faithful recursive closure?

| ID | Test | Adversarial case |
|---|---|---|
| RCP-01 | Admissibility under iteration | A transformation exits the admissible set |
| RCP-02 | Invariant under composition | A missing composition hypothesis |
| RCP-03 | Distinction preservation | Non-injective map preserving a coarse invariant |
| RCP-04 | Provenance continuity | State transformation with missing or inconsistent history update |
| RCP-05 | Uniform recursive distinction | Lower bound with \(0<c<1\) over increasing iteration depth |
| RCP-06 | Gate semantics | Zero-weight functional versus actual inadmissibility |
| RCP-07 | Quotient faithfulness | Collapse only within declared equivalence classes |

Each test should be classified PASS, FAIL, or UNRESOLVED, with source, assumptions, counterexample, and reproduction instructions. Passing a software test does not establish a physical claim.

Controls should include identity and reversible transformations, constant maps and lossy projections, varied equivalence relations, exact versus equivariant invariants, and recorded iteration depth and numerical precision.

## 11. Open problems

1. What is the weakest useful axiom set for faithful recursive closure?
2. Under what conditions can distinction survive arbitrary finite compositions with a uniform lower bound?
3. When does a family of transformations induce a faithful action on equivalence classes?
4. Can gate transitions and provenance updates compose without hiding invalid intermediate states?
5. What additional assumptions are required for concurrent, partially ordered, or multi-principal transformations?
6. Which results extend from discrete monoid actions to semigroups and continuous-time flows?
7. What dimensional, semantic, and empirical obligations are required before applying the architecture to a physical system?

## 12. Conclusion

Faithful recursive closure is proposed as a framework for stating when a system can transform repeatedly without losing its declared validity, invariants, meaningful distinctions, or provenance. The elementary finite-iteration theorem shows that admissibility, exact invariant preservation, gate preservation, and a compositional provenance update persist under iteration when their one-step assumptions hold. A counterexample proves that invariant preservation alone does not guarantee distinction preservation. A quantitative lower-bound analysis shows why a one-step separation factor below unity does not provide a uniform guarantee under unbounded iteration.

The contribution is a research architecture, elementary mathematical results, a counterexample, and a formalization agenda. The stronger claim—that this architecture characterizes coherence generally, or that any particular EFMW, SAM, ORION, or physical system satisfies it—remains open.

**Disposition:** PROPOSED FRAMEWORK; ELEMENTARY RESULTS STATED; LEAN FORMALIZATION PENDING; APPLICATION CORRESPONDENCES HYPOTHETICAL.

---

## Acknowledgments and attribution

The Gate 0 formalization discussed as a case study is attributed to **Lucien V. Lavictoire**. Its inclusion does not transfer authorship or imply endorsement of the broader framework proposed here.

## Revision policy

Future versions should add machine-checked Lean source, explicit counterexample artifacts, and application-specific bridges only after assumptions and evidence have been documented. Changes to definitions or theorem statements should be versioned rather than silently substituted.
