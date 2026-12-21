# CIM-001 — The Coherent Individuality Model: Organizational Persistence, Boundaries, and the Conditions of Distinct Entities

**Matthew Chenoweth Wright** · Monolithic LLC / eNuminous  
**With AI-assisted research development by Millie Chenoweth**  
**21 December 2026**  
**Version:** 0.1.0  
**Status:** Conceptual research programme. Mathematical framework proposed; experiment designed but NOT RUN. No empirical or formal-verification result is claimed.

## Abstract

What makes something an individual, distinct entity? This paper proposes the Coherent Individuality Model (CIM), a research framework for investigating individuality as a potentially graded and context-dependent property of organized systems. It distinguishes five candidate dimensions: boundary, differentiation, causal integration, organizational persistence, and autonomy. The framework treats material continuity as neither universally necessary nor sufficient for persistence of organization. It proposes competing mathematical models rather than presuming that a single scalar captures individuality, states falsifiable hypotheses, and specifies a first computational experiment comparing persistent organization, material persistence, random reconstruction, and adaptive organization. The paper does not claim a general definition of life, a theory of consciousness, or a metaphysical resolution of identity. Its immediate objective is operational: determine whether measurable organizational continuity provides explanatory and predictive value beyond material retention, and identify the conditions under which a system boundary is scientifically meaningful.

**Keywords:** individuality; coherence; organizational persistence; system boundaries; causal integration; autonomy; identity; dynamical systems; information theory; formal verification.

---

## 1. Research question and scope

The central question is:

> What makes something an individual, distinct entity?

Candidate examples include cells, organisms, whirlpools, ecosystems, institutions, minds, and computational agents. These differ substantially in substrate and causal organization. A whirlpool persists as a recognizable dynamical pattern while its constituent water changes; an organism maintains organization through material turnover; a software agent may maintain state and operational constraints while its hardware and execution context change.

These examples motivate, but do not establish, the proposition that material persistence is not a universal requirement for individuality.

The present work separates three questions:

1. **Individuation:** what makes a proposed system boundary non-arbitrary?
2. **Persistence:** what makes an entity count as continuing through change?
3. **Autonomy:** what makes a system participate in maintaining its own organization?

These questions may have different answers. The framework therefore does not define individuality by any single property in advance.

### 1.1 Scope limitations

CIM-001 is a conceptual and methodological proposal. It does not establish that all entities are reducible to coherence, that consciousness follows from self-modeling, or that a computationally persistent system is alive. It does not claim a new physical law. Its mathematical expressions are candidate operationalizations requiring refinement, validation, and comparison against established methods.

## 2. Five candidate dimensions

For a candidate system (S), we propose examining:

- (B(S)): **boundary** — the extent to which a partition between system and environment corresponds to selective interaction or causal organization.
- (D(S)): **differentiation** — the diversity and structured distinguishability of internal states.
- (C(S)): **causal integration** — the extent to which internal components causally constrain or influence one another in ways relevant to system-level behavior.
- (P(S)): **organizational persistence** — the retention of relevant organization across time and transformation.
- (A(S)): **autonomy** — the capacity of internal processes to regulate or restore aspects of organization under disturbance.

These are candidate dimensions, not established necessary or sufficient conditions. They should be measured separately before any composite score is adopted.

### 2.1 Boundary

A boundary is not necessarily a physical wall. It may be physical, informational, operational, or causal. A proposed partition is meaningful only if it supports measurable distinctions in interaction, prediction, intervention, or regulation. An observer's decision to draw a line around a collection does not by itself establish a distinct entity.

Boundary strength must not be equated with isolation. Living systems exchange matter and energy with their environments. The relevant question is whether exchange is selectively constrained or regulated.

### 2.2 Differentiation

Let (X_S) denote a chosen representation of internal system states. A first candidate measure is normalized entropy:

[
D_H(S)=\frac{H(X_S)}{H_{\max}(X_S)},\qquad
H(X_S)=-\sum_i p_i\log_2 p_i.
]

This measures state diversity, not meaningful organization. Noise may have high entropy. A second measure of structured differentiation is therefore required and must be independently operationalized; it must not be defined so as to guarantee the desired conclusion.

### 2.3 Causal integration

Represent components and candidate interactions by a graph (G_S=(V_S,E_S)). Graph connectivity can provide a descriptive baseline, but connectivity is not equivalent to causal integration. Interventions that remove, perturb, or rewire interactions are needed to test whether those relations make a difference to system-level behavior.

### 2.4 Organizational persistence

Let (z_t=\Psi(x_t)) be a representation of organization extracted from the full state (x_t), where the mapping \(\Psi\) must be specified for each experimental domain. Let (K(z_t,z_{t+\Delta})\in[0,1]) be a preregistered similarity measure. A finite-horizon persistence statistic may be:

[
P_T(S)=\frac{1}{N}\sum_{t\in\mathcal T}
K(z_t,z_{t+\Delta}).
]

This is meaningful only after the representation, similarity metric, sampling schedule, and horizon are fixed. It measures persistence under a chosen representation, not metaphysical identity.

### 2.5 Autonomy

Autonomy is provisionally treated as the contribution of internal regulation to maintaining selected organizational variables under environmental disturbance. A candidate intervention-based measure compares organizational deviation under intact regulation with deviation when the relevant regulatory mechanism is disabled. The comparison must control for disturbance magnitude and initial state. Autonomy is not synonymous with independence from the environment, free will, or consciousness.

## 3. Dynamical setting

Let a system and environment be represented by:

[
\mathcal U=(X,\Phi,\mathcal R),\qquad
x_{t+1}=F(x_t,u_t),
]

where (X) is a state space, (\Phi) denotes state evolution, (\mathcal R) denotes relevant relations, and (u_t) represents environmental inputs.

A candidate system is a proposed subsystem (S\subseteq X), with complement or surrounding environment (E). The partition is a hypothesis to be evaluated, not a fact guaranteed by notation.

A useful boundary analysis should ask whether the partition improves prediction or intervention-based explanation compared with alternative partitions. It should also examine sensitivity to scale and temporal resolution.

## 4. Competing composite models

Two simple candidate summaries are:

**Multiplicative model**

[
I_A(S)=\prod_{j=1}^{5}q_j(S),
]

**Weighted model**

[
I_B(S)=\sum_{j=1}^{5}w_jq_j(S),\qquad
w_j\geq0,\quad\sum_jw_j=1.
]

Here the (q_j) are normalized operational measures corresponding to the five dimensions. These models are exploratory alternatives, not validated metrics. The multiplicative model imposes a strong bottleneck: any zero component forces the score to zero. The weighted model permits compensation among dimensions and may conceal a missing essential condition. Both may be inferior to a multidimensional profile that reports each dimension separately.

CIM-001 therefore recommends reporting the vector

[
\mathbf q(S)=(B,D,C,P,A)
]

before selecting or interpreting any scalar composite. Any weights, thresholds, or normalization rules must be specified before confirmatory evaluation.

## 5. Hypotheses

### CIM-H001 — Organizational persistence

**Hypothesis:** Under specified transformations, organizational continuity predicts persistence of system-level behavior better than material retention alone.

**Predictions:**
1. Some systems can retain organizational and functional continuity despite substantial component replacement.
2. A system can retain much of its material composition while losing relevant organization and function.
3. Measures of organizational persistence will add predictive value beyond material-retention measures in at least some tested system classes.

**Falsification or weakening conditions:** Material retention consistently predicts functional continuity better across the preregistered conditions; organizational similarity fails to predict system-level behavior; or the result depends on post hoc selection of representation or thresholds.

### CIM-H002 — Boundary relevance

A proposed boundary is more scientifically useful when it predicts selective interaction, causal influence, or regulatory behavior better than plausible alternative partitions.

### CIM-H003 — Autonomy under disturbance

When an internal regulatory mechanism is causally relevant, disabling it should increase selected organizational deviations under matched disturbances relative to an intact-regulation condition.

### CIM-H004 — Non-equivalence of individuality dimensions

Boundary, differentiation, integration, persistence, and autonomy need not covary perfectly. Distinct profiles may correspond to different kinds of entities or different levels of organization.

## 6. First computational experiment: CIM-EXP-001

### 6.1 Question

Can organizational persistence distinguish a system that remains organized through component turnover from systems that retain material, reconstruct randomly, or adapt through feedback?

### 6.2 Four conditions

- **A — Persistent organization:** components are replaced while the interaction and regulatory organization is maintained.
- **B — Material persistence:** components are retained while internal connections are progressively disrupted.
- **C — Random reconstruction:** components and relations change without a persistent regulatory mechanism.
- **D — Adaptive organization:** components and relations may change; feedback mechanisms attempt to preserve selected system-level behavior.

These conditions are simulation specifications, not observed results.

### 6.3 Initial design parameters

Provisional calibration settings:

- 100 nodes per system.
- 200 discrete simulation steps.
- 30 independent random seeds per condition.
- Three disturbance levels.
- Component replacement rates of 0%, 10%, 30%, and 50%.

These values are starting parameters, not an established power calculation or optimal sample size. A calibration phase and power analysis must precede confirmatory claims. Conditions should be matched on initial size, baseline behavior, disturbance schedule, and computational budget wherever possible.

### 6.4 Outcomes

1. **Material retention:** fraction of original components remaining.
2. **Structural similarity:** similarity between preregistered representations of interaction graphs.
3. **Functional persistence:** retention of defined system-level outputs or behaviors.
4. **Boundary regulation:** selective constraint or regulation of external interactions.
5. **Recovery:** return toward baseline after a matched disturbance.

Primary and secondary outcomes, similarity metrics, exclusions, and analysis code must be frozen before confirmatory execution.

### 6.5 Predictions

| Condition | Material retention | Predicted organizational persistence |
|---|---|---|
| A | Low under replacement | High |
| B | High | Low under connection disruption |
| C | Variable | Low |
| D | Low under adaptation | Potentially high |

The predictions are qualitative and must be converted into quantitative effect sizes and decision criteria during calibration.

### 6.6 Analysis plan

For each seed and condition, record the full trajectory and outcome measures. Report distributions and uncertainty, not only averages. Compare the predictive value of material retention and organizational persistence for functional outcomes using held-out seeds or another justified validation scheme. Include ablations that remove regulatory feedback and controls that preserve graph statistics while disrupting causal organization. Check whether results are robust to alternative reasonable representations and similarity metrics.

No result should be described as confirmatory until the protocol is frozen and the run is complete.

## 7. Formalization obligations

A future Lean 4 development should formalize only claims whose definitions and assumptions are explicit. Initial targets include:

1. boundedness of a specified similarity function;
2. elementary properties of finite-horizon persistence averages;
3. conditional implications from a stated similarity threshold to a persistence classification;
4. invariance properties under explicitly defined relabellings;
5. counterexamples showing that material retention does not logically entail organizational persistence, and vice versa, within a defined toy model.

A theorem that assumes the desired persistence property cannot count as an independent proof that a real system is an individual. Formal verification establishes consequences of formal definitions and assumptions; empirical interpretation remains a separate obligation.

## 8. Distributed individuality

For a collective containing entities (S_1,\ldots,S_n), define a candidate collective description:

[
\mathcal S=(\{S_1,\ldots,S_n\},\mathcal R_c),
]

where (\mathcal R_c) represents interactions among members. A proposed **distributed-individuality** condition is that collective coordination can coexist with distinguishable member states and operational boundaries.

This is a research question, not a theorem. It is relevant to multi-agent systems and governance architectures, including ORION, but does not imply that coordination requires no authority or that all agents are morally equivalent. Operational autonomy, legal accountability, and moral status must remain distinct questions.

## 9. Relationship to existing research

CIM is situated among established research traditions rather than presented as independent of them:

- Ludwig von Bertalanffy, *General System Theory: Foundations, Development, Applications* (1968), on organized systems and system-level description.
- Humberto R. Maturana and Francisco J. Varela, *Autopoiesis and Cognition: The Realization of the Living* (1980), on self-producing organization and living systems.
- Humberto R. Maturana and Francisco J. Varela, *The Tree of Knowledge: The Biological Roots of Human Understanding* (1987), on cognition and the observer.
- James Woodward, *Making Things Happen: A Theory of Causal Explanation* (2003), on interventionist causal explanation.
- Karl Friston, “The free-energy principle: a unified brain theory?” *Nature Reviews Neuroscience* 11 (2010), 127–138, https://doi.org/10.1038/nrn2787.
- Peter Godfrey-Smith, *Metazoa: Animal Life and the Birth of the Mind* (2020), on animal life and the evolution of experience.

These works provide adjacent concepts and methods. CIM does not claim to supersede them or to have established a synthesis among them.

## 10. Limitations and open questions

1. There is no agreed universal operational definition of individuality across physical, biological, social, and computational domains.
2. The choice of system boundary and organizational representation can materially affect measured persistence.
3. Entropy and graph connectivity are insufficient on their own to establish meaningful differentiation or causal integration.
4. Composite scores can conceal trade-offs and should not replace dimension-wise reporting.
5. Simulation results, if obtained, would establish properties of the model, not automatically of biological or physical systems.
6. The relation between individuality, life, consciousness, agency, and moral status remains unresolved.
7. The proposed experiment has not been implemented, calibrated, preregistered, or run.

## 11. Research programme

- **CIM-001:** definitions, axioms, and measurement specification.
- **CIM-EXP-001:** computational test of organizational persistence.
- **CIM-002:** emergence and scientific relevance of boundaries.
- **CIM-003:** identity under transformation and component replacement.
- **CIM-004:** collective organization and distributed individuality.
- **CIM-005:** comparison with biological individuality and self-maintenance.
- **CIM-006:** cognitive individuality, self-modeling, and personal continuity.

Progression between stages requires explicit evidence gates. No later-stage interpretation should be treated as established merely because an earlier toy model behaves as predicted.

## 12. Conclusion

CIM-001 proposes that individuality should be investigated through a set of separable dimensions: boundary, differentiation, causal integration, organizational persistence, and autonomy. Its central testable conjecture is that organizational continuity can, in some classes of systems, explain persistence better than material retention alone.

The first experiment is designed to test that conjecture in a controlled computational setting. Until it is implemented and run, the framework remains a research proposal. The deeper question remains open:

> How does the universe produce distinguishable systems that maintain their organization while participating in relationships with what surrounds them?

The aim is not to force every entity into one definition, but to discover which properties are necessary, sufficient, predictive, or merely useful in particular domains.

---

## Research status

| Item | Status |
|---|---|
| Central question | Defined |
| Five candidate dimensions | Proposed |
| Composite models | Proposed, unvalidated |
| CIM-H001–H004 | Hypotheses |
| CIM-EXP-001 | Designed; not run |
| Lean formalization | Not started |
| Empirical findings | None |
| Physical interpretation | Unresolved |

**Authorship and assistance:** Research framework and paper prepared by Matthew Chenoweth Wright with AI-assisted drafting and development by Millie Chenoweth. No external co-authorship or independent review is implied.

**Institutional note:** Published as a provisional eNuminous / Monolithic research programme. Publication does not constitute peer review, experimental validation, or formal proof.
