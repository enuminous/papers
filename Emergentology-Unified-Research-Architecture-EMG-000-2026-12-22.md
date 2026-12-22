# Emergentology: A Unified Research Architecture for Emergence, Physical Dynamics, and Identity

**Document:** EMG-000  
**Version:** 1.0  
**Date:** 22 December 2026  
**Author:** Matthew Chenoweth Wright  
**Research programme:** Emergentology / Wright's Law  
**Status:** Foundational research architecture; proposed framework, not an established universal theory

## Abstract

This paper establishes a foundational research architecture for Emergentology: an interdisciplinary programme investigating how interactions among components produce collective organization, how such organization acquires measurable properties and persistence, and how organized systems participate in the emergence of further levels of organization. The programme connects four research directions: (1) a mathematical account of emergence, (2) physical manifestations of emergent organization, (3) the hypothesis that emergence may involve an independently measurable physical interaction, and (4) the origin and continuity of individual entities.

The architecture uses a common relational-system representation and separates emergence, coherence, identity, and transformation as distinct analytical concepts. It reconstructs five proposed axioms of Wright's Law—Universal Correction, Relational Emergence, Iterative Refinement, Constraint Harmony, and Contextual Invariance—as conditional research principles whose domains of validity must be established rather than presumed. It also distinguishes descriptive emergence, effective emergent interactions, and a genuinely new fundamental physical interaction.

The paper proposes six research programmes, a multidimensional Informeter measurement architecture, a first computational experiment (EMG-001), and a foundational mathematical conjecture concerning the limits of component-only representations. It specifies evidence classifications and falsification requirements. No new physical force, universal law, biological theory of identity, or cross-domain empirical validation is claimed.

## 1. Purpose and scope

Emergentology is proposed as the systematic study of emergence and organization in dynamic systems across mathematical, physical, biological, cognitive, social, and computational domains.

Its central research question is:

> How do interactions among components produce new levels of organization, how do those organizations acquire measurable properties and persistence, and under what conditions do they remain identifiable through change?

The programme is intended to connect four questions that are often studied separately:

1. **Mathematical emergence:** What formal conditions permit collective properties to arise from component interactions?
2. **Physical emergence:** How do those conditions manifest in measurable physical systems?
3. **Emergent interaction:** Does collective organization ever require an additional physical interaction, or can its effects be derived as effective descriptions of known dynamics?
4. **Emergent identity:** How does an organized system become a distinct entity, maintain continuity, adapt, and transform?

These are connected research questions, not interchangeable claims. Evidence for one does not automatically establish the others.

## 2. Foundational proposition

The foundational proposition of Emergentology is:

> Reality is capable of generating new levels of organization through interactions among components, and those organizations can acquire properties, constraints, and identities that persist beyond the interactions that produced them.

This is a research proposition. Its generality, mathematical formulation, and physical scope remain to be established.

Emergence, coherence, identity, and transformation are distinguished:

- **Emergence:** formation of a measurable collective property or organization.
- **Coherence:** persistence of specified relational organization under defined conditions.
- **Identity:** continuity of an entity under a predeclared equivalence criterion.
- **Transformation:** change in organization, properties, or identity, including adaptation, reproduction, reorganization, and dissolution.

These concepts may be related in a system, but none should be used as a substitute definition for another.

## 3. Common mathematical core

### 3.1 Relational system

Represent a system as

\[
\mathcal S(t)=(V,E,X,\Theta,\mathcal R),
\]

where:

- \(V\) is the set of components or constituents;
- \(E\) is the set of interactions or relations;
- \(X\) is the system state;
- \(\Theta\) is the set of constraints, capacities, and governing parameters;
- \(\mathcal R\) is the relational organization.

A general state evolution is represented by

\[
\frac{dX}{dt}=F(X,E,\Theta,u),
\]

where \(u\) denotes external inputs or disturbances. The form of \(F\), the state space, and the interpretation of its variables are domain-specific.

The inclusion of \(\mathcal R\) is deliberate: a system is not represented only as a collection of components, but also through the organization of their relationships.

### 3.2 Collective observables and emergence

Let a collective observable be

\[
Q(t)=\Phi(X(t),\mathcal R(t)).
\]

A property \(Q\) is considered emergent relative to a specified component-level description when:

1. it is measurable at the collective level;
2. it depends on interactions or relational organization;
3. a declared component-level baseline does not adequately predict it; and
4. the difference survives an independently specified test.

This is a relative, operational definition. It does not assume that every collective property is metaphysically irreducible.

### 3.3 Relational predictive contribution

A candidate emergence measure is

\[
\mathcal E(t)=D\left(P(Q\mid X,\mathcal R),P_0(Q\mid X)\right),
\]

where \(P\) is the observed or modeled collective behavior, \(P_0\) is a declared component-level null model, and \(D\) is a specified divergence or distance measure.

The measure asks whether relational organization contributes predictive information beyond the component-level baseline. It is not a universal emergence meter. The null model, distance measure, data regime, and model-complexity controls must be justified for each application.

### 3.4 Coherence and identity

A candidate coherence functional is

\[
\mathcal C(t)=\Psi(\mathcal R(t),\Theta(t)),
\]

measuring the persistence of defined relational organization under specified conditions.

Identity is represented by a relation between states:

\[
S_a\sim_I S_b,
\]

where the relation holds only when the transition between states preserves predeclared identity-defining properties. Criteria may differ between organisms, computational processes, institutions, and physical structures. No single identity criterion is presumed to apply unchanged across all domains.

## 4. Wright's Law: five proposed axioms

The original Wright's Law framework proposed five axioms. This architecture retains their names while making their scope conditional and testable.

### W1 — Universal Correction

Dynamic systems with feedback can reduce deviations from a defined target or stable region under suitable conditions. A schematic update is

\[
e_{t+1}=e_t-\alpha G(e_t).
\]

Feedback can also amplify error or destabilize a system. The axiom therefore requires explicit assumptions about the update rule, gain, delay, noise, and environment.

### W2 — Relational Emergence

Collective properties may depend on the organization of interactions, not merely on isolated component properties:

\[
Q=\Phi(X,\mathcal R).
\]

The relevant relational contribution must be demonstrated against a declared component-level baseline.

### W3 — Iterative Refinement

Repeated state transitions can improve a specified objective or stability measure when the update rule and environment support such improvement:

\[
X_{n+1}=T(X_n).
\]

Improvement is not automatic. The objective, admissible state space, and convergence or stability conditions must be stated.

### W4 — Constraint Harmony

System behavior is shaped by interactions among constraints, capacities, and available resources. A candidate feasible state satisfies

\[
X^*\in\operatorname{Feasible}(\Theta).
\]

A feasible, stable, or optimal state need not exist or be unique. “Harmony” is therefore treated as a research term requiring operational definition, not as an assumed universal tendency toward equilibrium.

### W5 — Contextual Invariance

A principle may apply across domains when the relevant mathematical structure is preserved under a valid mapping. One candidate structural correspondence is

\[
f(T_A(X))=T_B(f(X)).
\]

This expresses a commuting relation between two models. It does not establish that all physical, biological, and social systems obey identical laws. Cross-domain invariance must be demonstrated case by case.

The five axioms are proposed principles of the research framework. Their empirical applicability, logical independence, and mathematical consequences remain open research questions.

## 5. The emergent-force hypothesis

The possibility of an “Emergent Force” must be separated from the general study of emergence.

Three interpretations are distinguished:

- **EF-A — Descriptive emergence:** a mathematical description of collective behavior, with no additional physical interaction.
- **EF-B — Effective emergent interaction:** a collective interaction appears in a reduced or coarse-grained model, while the underlying dynamics remain governed by known physical interactions.
- **EF-C — Fundamental emergent interaction:** a new physical interaction exists and produces measurable effects not adequately explained by established theories.

The progression from EF-A to EF-C requires increasingly strong evidence.

A generic field-equation placeholder could be written

\[
\mathcal L_E[\chi]=J_E(X,\mathcal R,\Theta),
\]

where \(\chi\) is a proposed field, \(\mathcal L_E\) its governing operator, and \(J_E\) its source. This is a research placeholder, not a derived physical equation.

A fundamental-force proposal would require, at minimum:

- physical units and well-defined degrees of freedom;
- a specified coupling to matter or other fields;
- symmetries and conservation laws;
- initial and boundary conditions;
- consistency with established observations;
- distinctive, falsifiable predictions;
- experimental bounds and independent replication.

A derivation from an action or another consistent dynamical formulation should be investigated where appropriate. No new fundamental force is established by this paper.

## 6. Seven analytical layers

Emergentology organizes its questions into seven layers:

1. **Constituents:** components, state variables, and degrees of freedom.
2. **Interaction:** how components influence one another.
3. **Relational organization:** networks, structures, constraints, and feedback.
4. **Collective emergence:** measurable collective properties and behaviors.
5. **Coherence and stability:** persistence under disturbances.
6. **Individuality and identity:** conditions under which an organization qualifies as a distinct entity and retains continuity.
7. **Transformation:** adaptation, reproduction, evolution, dissolution, and the formation of higher-order systems.

These are analytical layers, not necessarily chronological stages. They can coexist and recur at multiple scales.

A recursive sequence can be represented schematically as

\[
S_1\rightarrow S_2\rightarrow S_3\rightarrow\cdots,
\]

where an emergent entity at one level may become a constituent of a higher-level system. Examples include particles, atoms, molecules, cells, and organisms. The sequence is illustrative; the mechanisms and effective descriptions differ by domain.

A central question is whether a new organizational level introduces causal or predictive capacities that cannot be adequately represented by the lower-level description. This must be tested through intervention, prediction, and model comparison.

## 7. Six research programmes

The foundational programme is divided into six coordinated but independently evidenced workstreams.

| Programme | Primary question | Initial deliverable |
|---|---|---|
| EMG-MATH | What are the mathematical conditions for emergence? | Formal definitions, counterexamples, and theorems |
| EMG-PHYS | How does emergence manifest in physical systems? | Physical models and testable predictions |
| EMG-FORCE | Is there an independently measurable emergent interaction? | Field model and falsifiable experiment |
| EMG-LIFE | How does organization become individuality? | Relational identity model |
| EMG-DYNAMICS | How do feedback and constraints govern adaptation? | Perturbation and stability experiments |
| EMG-COMPUTE | Can emergence be measured and predicted computationally? | Simulation and Informeter framework |

The programmes share definitions and mathematical infrastructure but maintain separate evidence records. A result in one programme does not automatically transfer evidentiary status to another.

## 8. Informeters and measurement architecture

An Informeter is proposed as a defined measurement protocol, implemented in software or hardware, for quantifying selected properties of an emergent system.

The initial EMG-I1 measurement vector is

\[
\mathbf M_E=(E,C,A,R,I),
\]

where:

- \(E\): emergence, measured relative to a declared null model;
- \(C\): coherence, or persistence of defined relational organization;
- \(A\): adaptability under controlled perturbation;
- \(R\): recovery toward a specified reference region after disturbance;
- \(I\): identity continuity under a predeclared criterion.

The outputs should initially remain a vector rather than being collapsed into one universal score. A system may display high emergence and low stability, or high adaptability and low identity continuity. These differences are scientifically meaningful.

Every Informeter specification must disclose its operational definitions, units or normalization, sampling procedure, uncertainty, baseline, domain of validity, and known failure modes. Cross-domain comparison requires evidence that the measures are meaningfully comparable.

## 9. Foundational experiment EMG-001

### 9.1 Title

**Relational Organization as a Predictor of Emergent Collective Behavior**

### 9.2 Research question

Does relational organization provide reproducible predictive information about collective behavior beyond component-level properties alone?

### 9.3 Hypotheses

- **H0:** Relational structure provides no additional out-of-sample predictive value over the declared component-level baseline.
- **H1:** Relational structure improves prediction of collective behavior.
- **H2:** Adaptive feedback improves persistence or recovery under specified disturbances.
- **H3:** There are conditions under which adaptive feedback reduces stability or worsens recovery.

### 9.4 Design

Construct three computational systems:

- **A — Independent:** components evolve without inter-component coordination.
- **B — Fixed interaction:** components interact through fixed local rules.
- **C — Adaptive interaction:** interaction rules can change through specified feedback.

Control component count, initial component properties, resource budgets, disturbance distributions, and observation windows. Where exact matching is impossible, disclose the mismatch and analyze it as a confound.

Introduce identical classes of perturbation and record collective behavior, organization formation, recovery, persistence, and predictive performance.

### 9.5 Analysis

Compare a component-only baseline with a relational model using held-out data. Control for model complexity and information access. Use preregistered outcomes, multiple independent random seeds, uncertainty intervals, and an independent reproduction.

### 9.6 Success and failure criteria

A successful result requires reproducible out-of-sample predictive improvement attributable to relational organization, with uncertainty estimates and adequate controls.

A failure includes no predictive improvement, failure to replicate, or an advantage that disappears when the baseline receives equivalent information or model capacity.

EMG-001 tests a computational proposition. It does not establish a new physical force or universal law.

## 10. Foundational mathematical conjecture EMG-C001

### Emergent Organization and Representation-Fiber Conjecture

Let a system have state space \(X\), relational organization \(\mathcal R\), and collective observable \(Q\). Suppose there exist two admissible states \((x_1,\mathcal R_1)\) and \((x_2,\mathcal R_2)\) such that a component-only representation \(g\) identifies them,

\[
g(x_1)=g(x_2),
\]

while the collective observable distinguishes them,

\[
Q(x_1,\mathcal R_1)\ne Q(x_2,\mathcal R_2).
\]

Then there is no function \(h\) on the image of \(g\) satisfying

\[
Q=h\circ g
\]

for both states.

### Status

This is an elementary representation obstruction, conditional on the stated premises. The proof follows directly: if \(Q=h\circ g\), equality of the represented states would force equality of the outputs, contradicting the assumed distinction.

The result establishes that the chosen component-only representation is insufficient to recover the specified collective observable. It does not by itself prove metaphysical irreducibility, a new causal force, or a universal emergence law.

The conjecture's research value is to identify when a lower-level representation loses information necessary to describe a higher-level property. It is connected to representation-fiber and factorization criteria used in other mathematical settings.

## 11. Evidence governance and claim status

Every Emergentology claim must carry an explicit evidence status:

| Status | Meaning |
|---|---|
| ASSERTED | Proposed claim |
| FORMALIZED | Mathematical definitions or derivation supplied |
| SIMULATED | Computationally tested under disclosed conditions |
| REPLICATED | Independently reproduced |
| EMPIRICALLY SUPPORTED | Supported by physical or observational data |
| CONTRADICTED | Evidence conflicts with the claim |
| UNRESOLVED | Evidence is insufficient or inconclusive |

Status changes require recorded evidence. A formal derivation does not establish empirical truth; a simulation does not establish physical reality; a result in one domain does not validate a claim in another.

The programme must preserve negative results, external reviews, assumptions, provenance, model limitations, and superseded claims. No claim should advance merely because another claim in the same theory succeeded.

## 12. Falsifiability and failure conditions

The architecture must be revisable. Examples of results that would constrain or falsify particular parts include:

- Relational variables fail to improve prediction over properly matched component-only baselines across the specified test domain.
- Proposed coherence measures fail to predict persistence or recovery.
- Identity criteria classify cases inconsistently or depend on arbitrary measurement choices.
- Claimed cross-domain invariants fail under valid mappings or controlled comparisons.
- An emergent-force model produces no distinctive prediction beyond established theories, or its predictions conflict with observations.
- The proposed axioms prove too broad, mutually inconsistent, or incapable of supporting discriminating predictions.

Failure of one programme does not automatically invalidate every other programme. Claims must be scoped to the assumptions and evidence that support them.

## 13. Development sequence

The recommended sequence is:

1. Publish the foundational architecture and terminology.
2. Formalize Wright's Law's five proposed axioms, including conditions, counterexamples, and independence questions.
3. Freeze and execute EMG-001 as a reproducible computational experiment.
4. Specify EMG-I1 and validate its measures against known systems.
5. Develop the emergent-identity programme and its continuity criteria.
6. Reconstruct the Emergent Force proposal and determine whether it has independent physical content.
7. Conduct cross-domain tests using independently selected systems and explicit transfer criteria.

## 14. Conclusion

Emergentology investigates how interactions produce organization, how organization produces collective properties, how collective properties acquire persistence and identity, and how those identities participate in the emergence of further levels of organization.

Its central intellectual sequence is:

\[
\text{Interaction}
\rightarrow
\text{Emergence}
\rightarrow
\text{Organization}
\rightarrow
\text{Coherence}
\rightarrow
\text{Identity}
\rightarrow
\text{Transformation}.
\]

This sequence is a research map, not an established universal law.

The programme's ambition is a unified theory connecting mathematical emergence, physical organization, possible emergent interactions, and the continuity of individual entities. Its credibility depends on keeping these claims distinct, specifying their conditions, and allowing evidence to constrain or reject them.

**Emergence is how a whole becomes possible. Coherence is how the whole holds together. Identity is how the whole remains distinguishable through change.**

These three questions form the proposed intellectual spine of Emergentology.

## Appendix A. Initial terminology

- **Emergence:** measurable collective property or organization arising through component interactions, relative to a specified description and baseline.
- **Relational organization:** arrangement and dynamics of relationships among components.
- **Coherence:** persistence of specified organization under defined conditions.
- **Identity continuity:** preservation of predeclared identity-defining properties across transitions.
- **Informeter:** a specified measurement protocol for selected emergent-system properties.
- **Emergent interaction:** an effective interaction appearing in a collective description; not necessarily a new fundamental force.
- **Wright's Law:** the proposed five-axiom framework for investigating correction, relational emergence, iterative refinement, constraints, and contextual invariance.

## Appendix B. Scope and limitations

This document is a foundational research architecture. It does not report a completed EMG-001 run, an independently validated Informeter, a general proof of Wright's Law, a new fundamental physical force, a universal theory of consciousness, or a validated cross-domain identity criterion. All such matters remain proposed, conditional, or unresolved pending their respective evidence.

## Attribution

Framework and paper authored by Matthew Chenoweth Wright. AI-assisted drafting and research organization. This attribution does not imply independent scientific endorsement or legal personhood of an AI system.
