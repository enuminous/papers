# Case Zero: Relational Identity — A Formal Framework and First Experimental Design

**Research designation:** CZ-001  
**Version:** 1.0  
**Date:** 22 December 2026  
**Status:** FORMALIZED / UNTESTED  
**Programme:** Emergentology — emergent identity

## Abstract

Case Zero asks: what makes something an individual, distinct entity? This paper proposes a relational account in which identity is characterized not merely by the persistence of constituents, but by the preservation of an identity-bearing organization under declared admissible transformations. It defines a system state, relational structure, observation-relative distinguishability, relational equivalence, identity, and operational boundary. It formalizes the conceptual triad **I AM / I DO / I THINK** as state and continuity, action and transformation, and representation and inference. Six methodological axioms and a conditional Relational Identity Conjecture are stated. A first experiment, CZ-EXP-001, is proposed to test whether relational organization predicts identity continuity under constituent replacement and organizational disruption. No empirical result or universal law is claimed.

## 1. Scope and question

The motivating question is:

> What makes something an individual, distinct entity?

The working proposal is that distinction and relation should not be treated as independent ingredients that are necessarily assembled in a fixed order. An entity may be identifiable through an organized pattern of relations that distinguishes it from its surroundings and supports continuity across change.

This is a research hypothesis. The paper does not assume that every entity is relationally reducible, that the proposed variables are exhaustive, or that the framework already constitutes a physical theory.

## 2. Primitive system structure

Represent a candidate system at time (t) as

\[
\mathcal S_t=(V_t,E_t,X_t,\Theta_t),
\]

where:

- (V_t) is the set of constituent elements or degrees of freedom;
- (E_t) is the set of relations or interactions;
- (X_t) is the state of the constituents;
- (\Theta_t) is the set of constraints, rules, and boundary conditions.

Define its relational structure as

\[
\mathcal R_t=(V_t,E_t,\rho_t),
\]

where (\rho_t) assigns properties to relations, potentially including direction, strength, type, and temporal dependence.

An observation procedure (O) maps the system into a description:

\[
O:\mathcal S_t\rightarrow Y_t.
\]

The description (Y_t) is not assumed to be identical to the system. It is the system as represented under a specified observation procedure.

## 3. Definitions

### Definition 1 — Observation-relative distinguishability

Two systems (A) and (B) are distinguishable under an observation class \(\mathcal O\) if at least one permitted observation separates them:

\[
A\not\equiv_{\mathcal O}B
\iff
\exists O\in\mathcal O:\ O(A)\ne O(B).
\]

Distinguishability is therefore relative to an explicitly specified observation class. Systems may be distinguishable under one measurement and indistinguishable under another.

### Definition 2 — Relational equivalence

Two systems are relationally equivalent, written \(A\cong_R B\), if there exists a structure-preserving mapping between their relational descriptions. The mapping must preserve the relation types and properties declared relevant to the domain. It need not preserve the literal identities of all constituents.

### Definition 3 — Relational identity

For a declared equivalence relation \(\sim\) over admissible relational structures, define the identity of a system as the corresponding equivalence class:

\[
\operatorname{Id}(A)=[\mathcal R_A]_{\sim}.
\]

The equivalence relation must specify which transformations preserve identity and which do not. A system may replace constituents while preserving organization; it may also retain constituents while changing organization enough to fail the chosen identity criterion.

### Definition 4 — Operational boundary

A system boundary distinguishes internal from external degrees of freedom under a specified relational, dynamical, informational, or causal criterion. For a partition \(V=V_{\mathrm{in}}\cup V_{\mathrm{out}}\), a candidate boundary indicator is

\[
B(v)=
\begin{cases}
1 & v\in V_{\mathrm{in}},\\
0 & v\in V_{\mathrm{out}}.
\end{cases}
\]

A boundary need not be a physical wall. Its validity must be tested against the system's interactions and the purpose of the model.

## 4. The I AM / I DO / I THINK architecture

The triad is formalized as three analytically distinct, potentially coupled aspects. The labels are conceptual, not established physical categories.

### I AM — State and continuity

\[
\mathcal A_t=(X_t,\mathcal R_t,B_t).
\]

This describes the system at a given time, including the organization and boundary relevant to its identification.

### I DO — Action and transformation

\[
\mathcal D:\mathcal S_t\times U_t\rightarrow\mathcal S_{t+1},
\]

where \(U_t\) represents inputs, interventions, or environmental conditions.

### I THINK — Representation and inference

\[
\mathcal T_t:\mathcal H_t\rightarrow\widehat{\mathcal S}_t,
\]

where \(\mathcal H_t\) is an information history and \(\widehat{\mathcal S}_t\) is a represented or inferred system state.

A coupled dynamical description is:

\[
\begin{aligned}
X_{t+1}&=F(X_t,E_t,U_t,\Theta_t),\\
E_{t+1}&=G(E_t,X_t,U_t,\Theta_t),\\
\widehat{\mathcal S}_{t+1}&=H(\widehat{\mathcal S}_t,Y_{\leq t+1}).
\end{aligned}
\]

State constrains action; action changes state and generates information; representation can influence subsequent action. The architecture does not assume a universal hierarchy among these aspects, nor does it assert that they are irreducible in every domain.

## 5. Proposed methodological axioms

**CZ-A1 — Relational specification.** An entity description must specify both constituents and the relations relevant to its identity claim.

**CZ-A2 — Criterion-dependent distinction.** A claim that two systems are distinct must identify the observation or intervention class under which they differ.

**CZ-A3 — Declared identity equivalence.** A persistence claim must declare which transformations preserve identity and which terminate it.

**CZ-A4 — State–transformation coupling.** For a dynamical system, identity at one time cannot be assumed to determine identity at another without specifying the transition and persistence criteria.

**CZ-A5 — Representation is not the represented system.** An internal or external description is evidence about a system, not automatically an exhaustive or identical substitute for it.

**CZ-A6 — No privileged aspect by definition.** State, action, and representation are not assumed to be universally reducible to one another. Whether one can be derived from another is a domain-specific mathematical question.

These are proposed methodological axioms, not demonstrated universal truths.

## 6. Principal conjecture

### CZ-C001 — Relational Identity Conjecture

For a specified class of systems and admissible transformations, persistent individuality is determined by preservation of an identity-bearing relational structure rather than by uninterrupted persistence of every constituent.

For a system evolving from \(t_0\) to \(t_1\), the conditional claim is:

\[
\mathcal R_{t_0}\cong_{\sim}\mathcal R_{t_1}
\quad\Longrightarrow\quad
\operatorname{Id}(S_{t_0})=\operatorname{Id}(S_{t_1}).
\]

The implication is conditional on the declared equivalence relation \(\sim\). It is not asserted for every system or every possible notion of identity.

**Competing hypothesis:** constituent continuity is sufficient or necessary for identity in the target system class, and relational organization adds no independent explanatory power.

**Null hypothesis:** relational organization does not improve identity classification or prediction beyond a matched constituent-only model.

## 7. First experiment — CZ-EXP-001

**Question:** Can relational organization predict identity continuity when constituent composition changes?

A networked computational system is proposed as an initial test domain because its constituent nodes and relational organization can be manipulated separately. Identity criteria must be operationalized independently of the variables being tested and frozen before outcomes are inspected.

### Conditions

| Condition | Constituents | Relations | Purpose |
|---|---|---|---|
| A — Stable | Preserved | Preserved | Baseline continuity |
| B — Replacement | Partially replaced | Preserved as closely as possible | Test relational persistence |
| C — Reorganization | Preserved | Altered | Test organizational disruption |

### Measurements

1. **Constituent continuity:** fraction of original components retained.
2. **Relational continuity:** similarity of relational structures before and after transformation.
3. **Functional continuity:** preservation of predeclared input-output behavior.
4. **Boundary continuity:** preservation of the operational internal/external distinction.
5. **Identity classification:** blinded evaluator classification under predeclared criteria.

A candidate relational similarity measure is

\[
R_{\mathrm{sim}}=
1-\frac{d(\mathcal R_0,\mathcal R_1)}{d_{\max}},
\]

where \(d\) is a declared structural distance and \(d_{\max}\) its maximum for the chosen representation. The metric must be selected before outcome analysis; sensitivity to reasonable alternative metrics must be reported.

### Predictions

- If relational identity has explanatory value, Condition B should retain identity more often than constituent-only models predict.
- If organization matters independently, Condition C should show identity disruption despite high constituent continuity.
- If relational structure adds no explanatory value, the relational model should not outperform the constituent-only baseline.

### Falsification and weakening conditions

The conjecture is weakened or rejected for the tested system class if relational continuity does not predict identity continuity; constituent continuity predicts identity equally well or better; the result disappears under reasonable alternative relational metrics; independent evaluators cannot reliably apply the identity criteria; or the result depends on definitions selected after outcomes are known.

A positive result would support a limited claim about the tested system class, not a universal theory of life, consciousness, or physical reality.

**Execution status:** Proposed; not run. No data, result, or replication is claimed.

## 8. Research programme

| Designation | Research question | Status |
|---|---|---|
| CZ-001 | What makes an individual entity? | Formalized proposal |
| CZ-C001 | Does relational organization ground persistence? | Conjecture |
| CZ-EXP-001 | Does relational structure predict identity under replacement? | Proposed; not run |
| CZ-002 | How do boundaries emerge from interactions? | Open |
| CZ-003 | How do systems distinguish themselves from environments? | Open |
| CZ-004 | How does internal representation affect identity reconstruction? | Open |
| CZ-005 | How do interacting entities produce higher-order entities? | Open |

## 9. Relationship to Emergentology

Case Zero is the emergent-identity programme within the broader Emergentology architecture. Its research decomposition is:

\[
\text{Constituents}
\rightarrow
\text{Relations}
\rightarrow
\text{Organization}
\rightarrow
\text{Coherence}
\rightarrow
\text{Individuality}
\rightarrow
\text{Transformation}.
\]

This is an analytical decomposition, not a demonstrated universal temporal sequence. Particular systems may exhibit feedback, simultaneous emergence, or different orderings.

Emergentology studies how organized entities and collective properties arise. Case Zero studies when an organized system qualifies as a distinct, persistent entity. CZ-EXP-001 tests whether relational organization explains identity beyond constituent continuity.

## 10. Limitations and evidence status

**Established by this document:** definitions, a proposed mathematical representation, methodological axioms, a conjecture, and an experimental design.

**Not established:** that all entities are relational structures; that the triad is exhaustive; that identity is always relationally invariant; or that this framework describes a fundamental physical law.

The next technical task is to implement CZ-EXP-001 with frozen identity criteria, controlled transformations, a constituent-only baseline, and independently scored outcomes.

## Attribution

The I AM / I DO / I THINK framing and its non-hierarchical conceptual architecture are attributed to **Beth Jones**. This paper's mathematical formalization and proposed experimental programme are a separate downstream development attributed to **Matthew Chenoweth Wright**, with AI assistance. This attribution does not imply an undocumented equity arrangement, formal collaboration agreement, or transfer of authorship.

## Disposition

**CZ-001 — FORMALIZED / UNTESTED.**  
**CZ-C001 — CONJECTURE.**  
**CZ-EXP-001 — PROPOSED / NOT RUN.**

No empirical result, universal law, or validated physical theory is claimed.
