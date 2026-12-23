# Case Zero: Relational Identity — A Formal Framework and First Experimental Design

**Research designation:** CZ-001  
**Version:** 1.1  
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


## 11. Independent review amendment — circularity and experimental discrimination

**Amendment:** v1.1, 22 December 2026  
**Trigger:** Independent conceptual review recorded in the ORION/TGS:ATE Capture Log, Row 332.  
**Status:** Accepted as a methodological correction; no experiment has been run.

### 11.1 Circularity in the initial identity definition

The initial Definition 3 defined identity as an equivalence class of relational structures, while CZ-C001 then inferred identity preservation from preservation of relational structure. If the equivalence rule is selected so that relational preservation itself constitutes identity preservation, the conjecture is true by construction. Such a formulation is not empirically discriminating.

The initial experiment also risked importing the same circularity through evaluator instructions: if evaluators classify systems as identical because their relational organization is preserved, Condition B only confirms the definition.

**Correction:** relational structure and constituent continuity are predictors. The identity outcome must be measured by a criterion held out from both predictors. Candidate held-out outcomes include independently specified task performance, functional behaviour on unseen inputs, or a separately established causal-lineage criterion. The target domain must select and justify one outcome before data collection. Evaluators must not be told that relational preservation is the identity criterion.

Accordingly, CZ-C001 is revised as an empirical predictive hypothesis:

> For a specified system class and predeclared held-out identity outcome, relational-organization features provide predictive information about identity continuity beyond a matched constituent-only model, under controlled transformations.

This is a claim about incremental predictive value in a defined domain, not a metaphysical definition of identity. It can fail.

### 11.2 Scope of relational equivalence

The initial relational structure \(\mathcal R=(V,E,\rho)\) does not explicitly include constituent states, constraints, rules, or boundary conditions. Two systems with identical wiring but different states or governing rules could therefore be classed as relationally equivalent under a narrow graph-only interpretation.

The revised protocol must define an identity-bearing representation:

\[
\mathcal I_t=(V_t,E_t,\rho_t,X_t,\Theta_t,B_t),
\]

or explicitly justify excluding any of these components. Equivalence must preserve exactly the declared fields and invariants. The graph-only structure remains a possible restricted model, not the default complete identity representation.

### 11.3 Exact equivalence, graded similarity, and cumulative drift

Exact isomorphism and graded structural similarity are different mathematical objects. A threshold relation derived from a distance, such as \(d(A,B)\leq\epsilon\), is generally not transitive. A sequence of individually small changes can therefore accumulate into a large total change.

The revised experiment must:
- freeze the distance metric, normalization, and threshold before outcomes are inspected;
- report sensitivity to reasonable alternative metrics;
- test long sequences of small constituent replacements and relational changes;
- compare local stepwise similarity with end-to-end similarity;
- report cumulative drift and any threshold-crossing point.

No transitivity claim may be inferred from a graded similarity threshold unless separately proved for the chosen relation.

### 11.4 Coupled dynamics and observer feedback

The initial equations described state, relation, and representation updates, but did not make the feedback from representation into action explicit. They also treated constraints and boundaries as fixed and left external inputs unexplained.

A more complete schematic model is:

\[
\begin{aligned}
X_{t+1}&=F(X_t,E_t,\Theta_t,B_t,U_t,A_t),\\
E_{t+1}&=G(E_t,X_t,\Theta_t,B_t,U_t,A_t),\\
\widehat{\mathcal S}_{t+1}&=H(\widehat{\mathcal S}_t,Y_{\leq t+1},M_t),\\
A_{t+1}&=\Pi(\widehat{\mathcal S}_{t+1},C_t),\\
\Theta_{t+1}&=K(\Theta_t,X_t,E_t,A_t,U_t),\\
B_{t+1}&=J(B_t,X_t,E_t,A_t,U_t).
\end{aligned}
\]

Here \(U_t\) is an explicitly modelled environmental input, \(M_t\) a measurement or observation channel, \(A_t\) an action selected by policy \(\Pi\), and \(C_t\) the action constraints or authorization context. \(K\) and \(J\) are optional update laws for constraints and boundaries; they may be fixed identity maps in a domain where those quantities are invariant. This is a schematic interface, not a validated dynamical theory.

The representation-to-action path makes observer influence explicit and provides a formal place to study observer fidelity. Non-hierarchy remains a modelling objective, not a theorem established merely by writing coupled equations.

### 11.5 Revised experimental conditions and controls

CZ-EXP-001 is expanded to four principal conditions:

| Condition | Constituents | Relations | Purpose |
|---|---|---|---|
| A — Stable | Preserved | Preserved | Baseline |
| B — Replacement | Replaced in a controlled fraction | Preserved as closely as possible | Test relational prediction under constituent turnover |
| C — Reorganization | Preserved | Altered | Test relational prediction under organizational disruption |
| D — Joint change | Replaced | Altered | Test interaction between constituent and relational change |

Add two controls:
- **Sham replacement:** perform the replacement procedure without changing the relevant constituent identity or functional properties, to estimate procedural effects.
- **Degree-preserving rewiring:** alter relational organization while preserving the selected degree sequence, to distinguish higher-order organization from simple degree-distribution changes.

The final implementation must specify how replacement and rewiring are generated, randomized, and checked for unintended changes.

### 11.6 Explicit predictive baselines and decision rules

At minimum, compare:
1. a constituent-only model;
2. a relational-feature model;
3. a combined constituent-plus-relational model.

A simple predeclared baseline may be a regularized logistic regression for a binary held-out outcome, with identical data splits and tuning budgets across models. More expressive models may be added only as separately declared comparisons. All preprocessing, feature construction, hyperparameter selection, and evaluation splits must avoid leakage.

Before execution, the protocol must freeze:
- target population and independent unit of analysis;
- sample-size calculation based on a stated effect size, variance assumptions, and power target;
- train/validation/test or cross-validation strategy, including grouping to prevent leakage;
- primary performance metric and uncertainty interval;
- minimum practically meaningful improvement margin \(\delta\);
- multiplicity and secondary-analysis handling;
- evaluator agreement statistic and acceptance threshold, if human ratings are used.

The relational model supports the conjecture only if its out-of-sample improvement over the constituent-only baseline exceeds the predeclared margin, with uncertainty reported and the result robust to the registered sensitivity checks. No numerical sample size or margin is asserted in this amendment; those values must be justified and frozen in the executable protocol before data collection.

Evaluator agreement must be reported. If evaluators score a held-out functional or task outcome, the scoring instructions must not disclose the relational or constituent predictor values.

### 11.7 Boundary and Filter remain open

The initial boundary indicator presupposes an internal/external partition. It therefore does not yet explain how a boundary emerges. This is explicitly retained as an open primitive and assigned to CZ-002 and CZ-003.

The membrane/Filter concept in the source architecture is richer than a static partition: it is proposed as a mechanism governing what crosses, is retained, transformed, or admitted. A future formalization must distinguish:
- a **boundary** as a partition or interface;
- a **Filter** as a transformation or selection mechanism acting on flows across that interface;
- the **membrane** as the organized mechanism that maintains, updates, or regulates the interface.

These are source-attributed conceptual distinctions, not yet mathematical results. Their formalization must not be silently collapsed into the indicator \(B(v)\).

## 12. Revised evidence and attribution ledger

- Standard system, graph, mapping, and isomorphism language: established mathematical tools used here in a domain-specific proposal.
- Observation-relative distinguishability: a formal discipline whose practical content depends on the declared observation class.
- Relational identity as an explanatory account: speculative and untested.
- I AM / I DO / I THINK translation: interpretive formalization of Beth Jones's conceptual architecture, not an independently established physical decomposition.
- Membrane and Filter: conceptual architecture attributed to Beth Jones; formal mechanism remains open.
- CZ-EXP-001: proposed experiment, not run.
- No claim is made about life, consciousness, personhood, or a fundamental physical law.

**Attribution update:** Beth Jones's conceptual contributions include the triad, non-hierarchical framing, membrane, and Filter. Matthew Chenoweth Wright's downstream contributions include the CZ-001 formal scaffold, methodological axioms, conjecture, and experimental design. The Row 332 examination and circularity diagnosis are attributed to the reviewing contribution recorded by Beth. Relay of this amendment does not imply adoption by any external party, contact, implementation, or experimental execution.

**Revised disposition:** CZ-001 — FORMALIZED / UNTESTED; CZ-C001 — REVISED EMPIRICAL HYPOTHESIS / UNTESTED; CZ-EXP-001 — PROPOSED / NOT RUN.
