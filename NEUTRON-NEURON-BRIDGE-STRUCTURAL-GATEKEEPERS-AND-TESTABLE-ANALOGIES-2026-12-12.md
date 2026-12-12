# The Neutron–Neuron Bridge: Structural Gatekeepers, Bounded Systems, and a Testable Cross-Scale Analogy

**Author:** Matthew Wright  
**Research / formalization:** Monolithic LLC  
**Source framework attribution:** TGS:ATE; original source document, *The Neutron-Neuron Bridge: Structural Gatekeepers to the Unknown*, supplied by its author.  
**Date:** 12 December 2026  
**Status:** Conceptual formalization and proposed research program. No empirical NN-01, NN-02, or NN-003 study has been conducted. The Lean artifact is not yet reported as kernel-compiled.

## Abstract

The Neutron–Neuron Bridge proposes that nuclear and cognitive systems may exhibit an analogous structural role: mechanisms that constrain interactions, preserve selected organization, and mediate transitions between a system and its environment. The source framework explicitly rejects literal identity between a neutron and a neuron. This paper translates its “Structural Gatekeeper” idea into a domain-neutral bounded-system vocabulary and separates established science from framework interpretation, phenomenology, and metaphysics.

We define a bounded system by a state space, transition operator, observation map, boundary predicate, declared invariant, and maintenance-cost function. A gatekeeper role is expressed as preservation of a specified boundary and invariant under a specified transition. This is a reusable systems definition, not a claim that nuclear and neural mechanisms are the same.

We then examine a more demanding empirical question: whether a nuclear system and a neural circuit can share a nontrivial, preregistered response signature under independently defined perturbations. A candidate response surface is defined using dimensionless perturbation dose and normalized observation time. However, nuclear linear-response measurements and neural sensory-gating or recovery measurements are not automatically commensurate. We therefore specify domain-specific measurement plans and require independent expert and statistical review before a common model is fitted.

The present result is a research specification, not a discovery. The role correspondence is interpretive; the tests remain unrun; the shared response-law hypothesis remains untested. Negative, null, and unresolved outcomes are explicitly retained as possible results.

**Keywords:** nuclear response; neuronal excitability; systems analogy; structural invariants; perturbation; linear response; sensory gating; resilience; formal methods; epistemic status.

## 1. Introduction

The original *Neutron-Neuron Bridge* document proposes a recurring “Structural Gatekeeper” function across scales. It describes the neutron as contributing to nuclear stability and the neuron as a biological structure supporting neural dynamics. Its central claim is functional analogy, not literal identity: a neutron is not a neuron.

The source organizes claims into four epistemic tiers:

- **Tier A — Established science:** independently established physical and biological claims.
- **Tier B — TGS interpretation:** the proposed cross-scale functional mapping.
- **Tier C — Phenomenological:** reflections on bounded perception, filtering, and continuous maintenance.
- **Tier D — Metaphysical:** claims involving Source, universal observation, and universal self-observation.

We preserve these distinctions. The fact that a framework is meaningful as phenomenology or metaphysics does not make it an established physical or biological result. Conversely, the existence of a testable functional analogy does not require accepting its metaphysical interpretation.

The research question is narrower:

> Can a nuclear system and a neural circuit be described by a common, nontrivial mathematical response signature under separately specified perturbations, without assuming a shared mechanism?

This question can fail. If the observables are incommensurate, if normalization is arbitrary, or if the shared response family is no better than generic unrelated response curves, the proposed bridge should be narrowed or abandoned.

## 2. Scientific constraints

Several distinctions are essential to keep the formalization scientifically accurate.

1. Electrons have nonzero rest mass.
2. Atomic bonding is electromagnetic and quantum-mechanical; it is not adequately described as merely electron kinetic energy.
3. Neurons are cells. Memory and identity are not stored in one neuron; relevant processes are distributed across circuits, synaptic changes, and other biological mechanisms.
4. Neutrons do not mark a boundary where quantum physics ends and classical physics begins.
5. Sensory gating is a family of circuit- and state-dependent phenomena, not an established universal boundary between consciousness and the environment.
6. The Default Mode Network is not a unitary identity store.
7. PET glucose uptake is a regional metabolic proxy, not a direct instantaneous energy meter. Active sensory gating and passive sensory deprivation are not interchangeable experimental conditions.

These constraints do not by themselves disprove a carefully specified functional analogy. They prevent inaccurate physical or biological statements from being used as premises.

## 3. Domain-neutral formalization

Represent a bounded system as

\[
\mathcal{S}=(X,T,O,B,I,C),
\]

where X is the state space; T is a specified transition operator; O is an observation or readout map; B(x) is a boundary or admissibility predicate; I(x) is a declared structural or functional invariant; and C(x) is a measurable maintenance-cost function.

A candidate structural-gatekeeper role satisfies, on a declared operating domain,

\[
B(x)\land I(x)\Rightarrow B(Tx)\land I(Tx).
\]

A separate cost-bounded property may be stated as

\[
B(x)\Rightarrow C(x)\leq c_{\max}.
\]

The units, time window, state variables, and measurement procedure for C must be defined independently in each domain.

This formal vocabulary does not establish that every neutron or neuron satisfies the same transition law. It does not imply a common physical substrate, causal mechanism, ontology, or governing equation. It identifies what would have to be specified before a comparison could be meaningful.

### 3.1 What a cross-scale map must preserve

A functional map is not automatically a homomorphism. A proposed analogy must state which properties it claims to preserve: boundary function; identity maintenance; perturbation response; measurable cost; and observation limits. A correspondence that preserves only a vague metaphor of “stability” is too weak to support an empirical claim.

## 4. Proposed role correspondence

| Atomic role | Proposed cognitive role | Epistemic status |
|---|---|---|
| Proton — elemental identity | Core memory / identity anchor | Tier B interpretation |
| Neutron — nuclear stability / mass contribution | Neural substrate, stability, and plasticity | Tier B interpretation |
| Electron — electromagnetic structure and bonding | Attention / dynamic binding | Tier B interpretation |

This table records the proposal; it does not validate it. Alternative mappings and counterexamples must remain available. Neural-circuit robustness may depend on membrane properties, synapses, glia, neuromodulation, and feedback processes rather than on a single “neuron” as a gatekeeper.

## 5. Candidate empirical question: NN-003

### 5.1 Question and candidate response surface

Do nuclear and neural systems exhibit a common, measurable response to perturbation when each is described using its own operationally defined stability condition and characteristic scales?

For domain d, specify before data collection a system and baseline state; a stability or response predicate I_d; perturbation family P_d(u); characteristic perturbation scale s_d > 0; characteristic observation or relaxation time t_d > 0; and a defined outcome at normalized time tau = t/t_d.

Let u = Delta/s_d be a dimensionless perturbation coordinate. A candidate retention response is

\[
R_d(u,\tau)=\Pr[I_d\text{ is retained at }\tau\mid P_d(u)].
\]

The primary object is the preregistered response surface and its uncertainty. A scalar summary such as area under a prespecified curve segment is secondary.

The normalization cannot be chosen after observing the data. Nor does dimensionless normalization prove that two different physical processes are mechanistically comparable.

### 5.2 Nuclear candidate

A nuclear-physics team must select one isotope, state, and regime. A candidate measurement is the nuclear dipole response or strength function under a calibrated weak electromagnetic perturbation. Nuclear linear-response theory uses an external perturbation and measures the induced change in an observable; the finite-amplitude method is one computational approach to such response calculations [1].

This measurement naturally describes susceptibility or excitation response. It is not automatically a survival, recovery, or resilience experiment. The protocol must not relabel susceptibility as resilience without a justified operational bridge. If a true perturbation-and-recovery endpoint is not available, the nuclear side should be described as a response function, and the shared hypothesis narrowed accordingly.

A free neutron, a bound neutron, and an arbitrary nucleus are not interchangeable systems. The selected state, excitation regime, channels, characteristic energy scale, and uncertainty model must be fixed by a nuclear specialist.

### 5.3 Neural candidate

A neuroscience team must select a defined circuit, preparation, and functional endpoint. Auditory paired-stimulus gating is one possible assay: cortical response to a second stimulus in a pair is compared with the response to the first. But the phenomenon is methodologically sensitive and does not by itself measure universal sensory filtering [3].

An alternative is to study neuronal excitability resilience across timescales. Marom and Marder describe complementary feedback mechanisms that contribute to neuronal excitability resilience over timescales ranging from milliseconds to months [2]. This literature may offer a more direct domain-native stability measure than an analogy based on a single sensory-gating paradigm.

The neural endpoint must be selected by a specialist. Controls should address arousal, attention, hearing, medication where relevant, habituation, fatigue, movement, task difficulty, and recording quality. Absolute responses should be reported alongside ratios.

### 5.4 Critical comparability decision

The nuclear candidate naturally yields a spectral susceptibility or strength function. The neural candidate may yield stimulus-response attenuation, excitability adaptation, or recovery. These are both response measurements, but they are not automatically the same observable.

Before a pooled or cross-domain fit, independent reviewers must decide whether a common dimensionless response family is mathematically defensible. If not, the comparison should be narrowed to response-curve shape with a modest interpretation, or abandoned. A common scalar called “resilience” must not be forced across incommensurate endpoints.

## 6. Hypotheses and decision rules

- **H0 — no shared response law:** after domain-specific normalization, the nuclear and neural response surfaces are not adequately described by a common prespecified functional family.
- **H1 — shared response form:** after normalization, both domains are adequately described by the same prespecified response family, with domain-specific parameters and uncertainty.

A shared curve family would support only a limited mathematical analogy. It would not establish a shared mechanism, ontology, causal substrate, or literal neutron–neuron correspondence.

Before data collection, preregister stability predicates and perturbation families; normalization scales and how they are estimated; candidate response family and fitting procedure; primary comparison statistic; equivalence or goodness-of-fit margin; sample sizes, uncertainty model, exclusion rules, and stopping rules; held-out validation and generic null models.

- **PASS (limited):** both domains meet data-quality criteria and the prespecified shared response family meets the registered fit/equivalence criterion.
- **FAIL:** adequately powered, valid measurements reject the shared response family beyond the registered tolerance.
- **UNRESOLVED:** scales, endpoints, data quality, power, or model identifiability are insufficient.

A failed shared-family test does not imply either domain lacks resilience. It rejects this proposed cross-domain analogy under the selected operationalizations.

## 7. Relationship to the source's proposed tests

The source document also proposes two falsification directions: **Isotopic Cognitive Load**, investigating whether sustained paradigm shifts produce measurable reorganization in specified neural networks; and **Energetic Cost of Sensory Filter**, comparing active sensory gating with appropriate matched conditions using a validated metabolic proxy.

These are hypotheses, not findings. They require preregistered neural endpoints, controls, power calculations, equivalence margins, and independent review. A positive result would support only the operational claim tested; it would not establish a universal cognitive filter or metaphysical boundary.

## 8. Tri-toggle proposal

The source names calcium, neutron, and neuron as three continuous maintenance toggles. These should be treated as domain-specific processes, not three instances of one physical mechanism.

| Toggle | Domain | Candidate measurable state |
|---|---|---|
| Calcium | Cellular / ionic | Concentration, flux, oscillation frequency, compartment |
| Neutron | Nuclear | Isotope, binding energy, decay channel, nuclear stability |
| Neuron | Neural | Membrane potential, firing, synaptic state, metabolic cost |

Raw calcium flux, nuclear binding energy, and neuronal firing rate cannot be directly compared. Any cross-domain comparison requires a justified dimensionless descriptor and a declared physical interpretation.

## 9. ORION 13–5 interface

The accompanying ORION integration uses a partial interface between a thirteen-position index and a five-position observer shorthand. Only the source-explicit anchors are mapped: Layer 0 → Center / CRP; Layer 6 → Seat / Filter; Layer 12 → Shell.

Other layer positions remain unmapped. Inhale and Exhale remain positions in the five-step shorthand without layer-index assignments. This is not a bijection or a completed 13-to-5 compression algorithm. It is an attributed framework interface and adds no game mechanics.

## 10. Limitations and failure modes

Normalization arbitrariness, endpoint mismatch, timescale mismatch, excessive model flexibility, selection effects, genericity of dose-response curves, and mechanistic alternatives are major risks. Mitigations include independent domain teams, preregistration, fixed candidate model families, held-out validation, uncertainty reporting, and explicit generic null models.

## 11. Current status and next work

The present work consists of a source-attributed conceptual formalization, an abstract Lean vocabulary artifact, and a proposed NN-003 research protocol. No NN-003 data have been collected. The Lean module has not been reported as kernel-compiled. No independent expert review has yet been received.

Written requests for technical critique have been sent to three researchers whose published work is relevant to nuclear response and neuronal excitability resilience. Sending a request is not evidence of endorsement, collaboration, review, or acceptance.

Required next steps: obtain specialist-selected endpoints in both domains; obtain independent statistical review; freeze the protocol only after these decisions; conduct domain-specific validation before any cross-domain comparison; and publish null, negative, and unresolved results.

## 12. Conclusion

The strongest current claim is a proposed cross-domain systems analogy: nuclear and neural systems may both be described using bounded states, transitions, invariants, perturbation responses, and measurable costs. The proposed neutron–neuron pairing remains a TGS interpretation. Whether it predicts anything beyond generic systems language is an open empirical question.

The appropriate scientific outcome at this stage is **UNTESTED / DESIGN STAGE**, not discovery.

## References

1. T. Nakatsukasa and N. Hinohara, “The finite amplitude method for nuclear collective motion,” *European Physical Journal A* 62, 133 (2026). https://doi.org/10.1140/epja/s10050-026-01862-z
2. S. Marom and E. Marder, “A biophysical perspective on the resilience of neuronal excitability across timescales,” *Nature Reviews Neuroscience* 24, 640–652 (2023). https://doi.org/10.1038/s41583-023-00730-9
3. S. Abdul Gafoor and A. K. Uppunda, “Sensory Gating in the Auditory System: Classical and Novel Stimulus Paradigms,” *Journal of Speech, Language, and Hearing Research* 67(3), 989–1001 (2024). https://doi.org/10.1044/2023_JSLHR-22-00680

## Provenance note

The initial conceptual framework and its four-tier epistemic framing derive from the supplied source document *The Neutron-Neuron Bridge: Structural Gatekeepers to the Unknown* (six-page PDF), attributed to TGS:ATE. This manuscript is a formalization and critical operational extension, not an independent validation of the source's Tier B, C, or D claims.
