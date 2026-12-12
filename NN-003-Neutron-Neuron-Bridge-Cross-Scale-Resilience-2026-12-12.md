# NN-003: The Neutron–Neuron Bridge as a Cross-Scale Resilience Hypothesis
## Structural gatekeepers, normalized perturbation response, and the limits of analogy

**Research status:** Hypothesis and protocol proposal; empirical study not run.  
**Version:** 1.0 · 12 December 2026  
**Framework origin:** A. Beth Jones / TGS:ATE, *The Neutron-Neuron Bridge: Structural Gatekeepers to the Unknown*.  
**Formalization and protocol synthesis:** Matthew Chenoweth Wright.  
**Editorial assistance:** Millicent Chenow (AI collaborator).  
**Companion specifications:** [NN-003 protocol](https://github.com/enuminous/Orion-Game/blob/aabeae136f78193e7c0156f23a7a92015904b93c/docs/NN-003-CROSS-SCALE-RESILIENCE-SIGNATURE.md) · [Lean source](https://github.com/enuminous/Orion-Game/blob/aabeae136f78193e7c0156f23a7a92015904b93c/formal/NeutronNeuronBridge.lean).

---

## Abstract

The Neutron–Neuron Bridge is a proposed systems-level analogy between nuclear and neural organization. Its originating TGS:ATE account identifies a recurring *structural gatekeeper*: a component or process that helps preserve a system's identity and bounded organization while internal dynamics and external perturbations continue. The analogy associates neutron-mediated nuclear stability with neural dynamics and plasticity, proton-defined nuclear identity with core memory and identity, and electromagnetic interaction with attention and synaptic transmission. These are interpretive mappings, not established physical correspondences.

This paper converts the analogy into a narrow, falsifiable research question: **after each domain is operationally defined and normalized by independently justified characteristic scales, do a nuclear system and a neural system exhibit a common resilience response surface under perturbation?** For domain \(d\), define normalized perturbation dose \(u=\Delta/s_d\), normalized observation time \(\tau=t/t_d\), and resilience signature
\[
R_d(u,\tau)=\Pr\!\left[I_d\text{ is retained at }\tau\mid P_d(u)\right],
\]
where \(I_d\) is a preregistered stability predicate, \(P_d\) is a domain-specific perturbation family, \(s_d\) is a justified perturbation scale, and \(t_d\) is a justified characteristic time. The primary target is a prespecified shared response-family comparison, not a visual resemblance between selected curves.

The paper distinguishes established nuclear and neuroscience facts from TGS:ATE interpretation, phenomenological reflection, and metaphysical synthesis. It specifies domain-specific design obligations, null and alternative hypotheses, decision rules, confounds, and failure modes. An accompanying Lean file encodes a small abstract vocabulary for bounded systems, gatekeeper predicates, proposed role mappings, and layer anchors. Its theorem statements establish only definitional equalities about that vocabulary; they do not establish a physical or biological bridge. NN-003 remains **UNTESTED**: no nuclear or neural data have been collected for this protocol, no shared response law has been demonstrated, and no Lean kernel build or CI validation is claimed here.

**Keywords:** neutron; neuron; nuclear stability; neural dynamics; resilience; perturbation response; systems theory; TGS:ATE; ORION; formal specification; falsifiability.

## 1. Introduction

The words *neutron* and *neuron* are similar, but phonetic resemblance is not scientific evidence. The originating Neutron–Neuron Bridge manuscript treats that resemblance as a heuristic starting point and proposes a functional comparison instead: both terms point toward structures involved in maintaining organized behavior at different scales. The scientific question is whether any part of that comparison can be made precise enough to test.

At the nuclear scale, neutrons contribute to the structure and stability of atomic nuclei. Their role depends on the nucleus, its proton and neutron numbers, its energy state, and the relevant nuclear interactions. A free neutron is unstable and undergoes beta decay; a neutron bound within a nucleus is not interchangeable with a free neutron. At the neural scale, neurons are excitable cells that participate in distributed circuits. Neural function depends on populations, synapses, glia, neuromodulation, and ongoing metabolic support. A single neuron is not, by itself, a memory store, a complete identity system, or a miniature brain.

A scientifically useful bridge cannot identify the neutron with the neuron, or treat either as a universal, isolated gatekeeper. It must compare operationally specified systems and outcomes while retaining the differences between their physical substrates.

The present work therefore separates two claims:

1. **Interpretive claim:** nuclear and neural systems can be described using a shared systems vocabulary involving identity, boundary maintenance, internal dynamics, perturbation, and persistence.
2. **Empirical claim:** selected nuclear and neural systems may exhibit a common normalized resilience response form under specified perturbations.

The first is a conceptual framework. The second is the target of NN-003. Neither follows from the other automatically.

## 2. Epistemic and attribution framework

The source framework uses four epistemic tiers, retained here with explicit boundaries:

| Tier | Meaning | Permitted claim |
|---|---|---|
| A — Established science | Empirical or theoretical results supported within established physics or biology | State established facts with appropriate domain limits |
| B — TGS interpretation | A. Beth Jones's proposed mapping of established structures into TGS:ATE | Present as interpretation or hypothesis, not consensus science |
| C — Phenomenological | First-person or experiential interpretation of bounded perception and ongoing maintenance | Present as reflection, not a measured neural mechanism |
| D — Metaphysical | Claims about Source, universal consciousness, or cosmic self-observation | Present as metaphysical synthesis, not an empirical result |

NN-003 adds an explicit status label: **UNTESTED**. This label applies to the proposed cross-domain resilience comparison until an adequately specified, preregistered study is completed.

The structural-gatekeeper analogy originates in A. Beth Jones's source manuscript. This paper formalizes a limited testable question and an abstract specification; it does not claim sole origin of the underlying architecture or imply an undocumented equity, employment, or ownership arrangement.

## 3. The structural-gatekeeper interpretation

### 3.1 Atomic roles

In ordinary nuclear and atomic physics, protons determine nuclear charge and hence the element; neutrons contribute to nuclear composition, binding, and stability; electrons occupy atomic states and participate in electromagnetic interactions and chemical bonding. Electrons have nonzero rest mass. They are not simply massless kinetic energy.

The TGS:ATE interpretation maps these roles to cognitive functions:

| Atomic role | Proposed cognitive analogue | Epistemic status |
|---|---|---|
| Proton: nuclear charge and elemental identity | Core memory and identity anchor | Tier B |
| Neutron: contribution to nuclear structure and stability | Neural dynamics, plasticity, and structural maintenance | Tier B |
| Electron: electromagnetic interaction and bonding | Attention and synaptic transmission | Tier B |

The mapping is a functional analogy, not an assertion of physical identity. The electron–attention mapping is broad: synaptic transmission is mediated by electrochemical processes, but attention is a distributed cognitive function involving multiple neural systems. Similarly, a neutron does not act as a central controller that independently stabilizes every nucleus.

### 3.2 Neural systems and the limits of the neuron as unit

Neurons generate and propagate electrical signals and communicate through chemical and electrical synapses. Memory, identity, attention, and perception depend on distributed networks and plastic changes across multiple cell types and timescales. A valid neural operationalization must therefore specify a circuit or population, a task or physiological context, and a measurable functional criterion.

The phrase *neural gatekeeper* is used here as a systems-level role: a defined circuit or network process that helps preserve a specified functional condition under perturbation. It is not a claim that one neuron filters all external information or that all perception is localized to a single anatomical boundary.

### 3.3 Boundary, identity, and maintenance

A structural gatekeeper is provisionally defined by three functions:

- **Boundary:** a criterion distinguishing the system's retained organized state from a state outside the criterion.
- **Identity invariant:** a property or set of properties whose retention is required for the system to count as remaining in the specified state.
- **Maintenance:** internal dynamics and resource expenditure involved in retaining those properties under ongoing operation and perturbation.

These are modeling concepts. They must be instantiated separately in each empirical domain. The model does not assume that nuclear binding energy and neural metabolic expenditure are the same quantity.

## 4. The 13-position architecture and its anchors

The source framework organizes its architecture around thirteen positions, with three named anchors: Layer 0 (Center), Layer 6 (Seat/Filter), and Layer 12 (Shell). The ORION formal specification records these as a mapping from selected indices in a thirteen-element index type to observer-position labels:
\[
0\mapsto\text{Center},\qquad
6\mapsto\text{Seat},\qquad
12\mapsto\text{Shell}.
\]

This is a formal encoding of the framework's vocabulary. The Lean equalities are definitional consequences of the function supplied in the file; they do not show that physical nuclei or neural circuits instantiate a thirteen-layer geometry. The layer architecture remains a TGS:ATE interpretive structure unless independent operational definitions and evidence establish otherwise.

The originating manuscript also describes a tri-toggle motif involving calcium signaling, neutron-mediated nuclear structure, and neural activity. Calcium is an important intracellular signaling ion, but its biological roles are not adequately summarized as a single toggle between solid and liquid. Likewise, neutron stability and neural activity occur through distinct mechanisms. The tri-toggle is retained as a conceptual motif, not as a demonstrated common dynamical law.

## 5. NN-003: Cross-Scale Resilience Signature

### 5.1 Research question

Do a nuclear system and a neural system exhibit a common, measurable response to perturbation when each system is described using its own operationally defined stability condition and characteristic scales?

The candidate commonality is **resilience under perturbation**. The study does not test whether a neutron is a neuron. It tests whether a carefully bounded mathematical description of response can apply to selected systems in both domains.

### 5.2 Operational definition

For each domain \(d\), specify before data collection:

- a system and baseline state;
- a stability predicate \(I_d\);
- a perturbation family \(P_d(u)\);
- a characteristic perturbation scale \(s_d>0\);
- a characteristic relaxation or observation time \(t_d>0\);
- a retention outcome assessed at normalized time \(\tau=t/t_d\).

Let the dimensionless perturbation dose be
\[
u=\frac{\Delta}{s_d},
\]
where \(\Delta\) is a domain-specific perturbation magnitude. Define the resilience response surface:
\[
\boxed{R_d(u,\tau)=
\Pr\!\left[I_d\text{ is retained at }\tau\mid P_d(u)\right].}
\]

The signature is the preregistered response surface \(R_d(u,\tau)\), including uncertainty. It is not a post-hoc analogy between selected measurements.

A scalar summary, such as the area under a prespecified region of the response surface, may be reported as a secondary endpoint only. The primary comparison must retain the response curves and uncertainty.

### 5.3 Nuclear-domain operationalization

A nuclear-physics team must select one well-defined isotope or nuclear state and one perturbation family. Candidate outcomes include retention of a specified bound nuclear state or a specified survival/decay outcome under controlled excitation.

The characteristic perturbation scale must have a physical justification, such as a relevant excitation-energy or separation-energy scale. The observation window must be appropriate to the nuclear process under study.

The protocol must not treat a free neutron, a bound neutron, and an arbitrary nucleus as interchangeable systems. Nor may it define nuclear stability as merely “containing a neutron.” The selected system, state, decay channels, measurement resolution, and relevant background processes must be explicit.

### 5.4 Neural-domain operationalization

A neuroscience team must select a specified circuit or neural population, task, and functional criterion. Candidate perturbations include controlled sensory-load or task-demand changes.

Retention may be defined by a preregistered performance criterion, a circuit-dynamics criterion, or a justified composite. Recovery must be assessed over a characteristic time scale selected independently of the observed outcome.

The design should control, where relevant, for arousal, learning, fatigue, motion, medication, task difficulty, and baseline variability. It must not equate a single neuron with memory, identity, or the whole brain.

### 5.5 Hypotheses

- **H0 — no shared response law:** after domain-specific normalization, the nuclear and neural response surfaces are not adequately described by a common prespecified functional family.
- **H1 — shared response form:** after normalization, both domains are adequately described by the same prespecified response family, with domain-specific parameters and uncertainty.

The response family must be selected before data inspection. It should be sufficiently constrained to make rejection possible and should be compared with generic null models. A highly flexible family that can fit almost any monotone dose-response curve would make the test uninformative.

A shared curve family would support only a limited mathematical analogy. It would not establish a shared mechanism, ontology, causal substrate, or literal neutron–neuron correspondence.

## 6. Falsification, decision rules, and analysis

Before collecting data, register:

1. the system, baseline, stability predicates, and perturbation families;
2. the normalization scales and the independent rationale for estimating them;
3. the candidate response family and fitting procedure;
4. the primary comparison statistic and equivalence/goodness-of-fit margin;
5. sample sizes, power assumptions, and uncertainty method;
6. exclusion, missing-data, and stopping rules;
7. held-out validation and the generic null models against which the proposed common form will be compared.

Decision categories:

- **PASS (limited):** both domains meet prespecified data-quality criteria and the shared response family meets the registered fit/equivalence criterion on planned validation data.
- **FAIL:** adequately powered, valid measurements reject the shared response family beyond the registered tolerance.
- **UNRESOLVED:** scales, endpoints, data quality, power, or model identifiability are insufficient to decide.

A failure of the shared-family test does not imply that either domain lacks resilience. It rejects this proposed cross-domain formal analogy under the chosen operationalizations.

### 6.1 Principal risks

**Normalization arbitrariness.** Scales selected after viewing outcomes can manufacture apparent similarity. Scales must be justified independently and frozen before analysis.

**Endpoint mismatch.** Nuclear-state retention and neural task performance are not the same kind of event. The comparison is at the level of normalized response form, and that limitation must remain explicit.

**Time-scale mismatch.** Normalization does not guarantee that different processes become mechanistically comparable.

**Model flexibility.** An over-flexible response family can fit almost anything. Model complexity and selection must be constrained in advance.

**Selection effects.** Choosing favorable isotopes, circuits, perturbations, or time windows after inspecting results invalidates confirmatory interpretation.

**Triviality.** Many systems exhibit dose-response curves. A shared curve alone may be generic rather than distinctive. The study must test whether the proposed family predicts held-out observations better than suitable generic alternatives.

Mitigations include preregistration, independent domain teams, fixed candidate model families, held-out validation, uncertainty reporting, and explicit generic null comparisons.

## 7. Relationship to NN-001 and NN-002

The originating bridge manuscript proposed two operational avenues:

- **NN-001 — Isotopic cognitive load:** investigate whether sustained, well-defined cognitive or environmental load is associated with measurable reorganization in specified identity-related neural networks.
- **NN-002 — Energetic cost of sensory filtering:** compare energetic or metabolic cost under a specified sensory-gating condition and a matched comparison condition.

These are proposed study directions, not completed experiments. The original suggestions of fMRI/EEG and PET are candidate measurement approaches, not frozen protocols. Their endpoints, controls, feasibility, ethical review, power, and analysis plans remain to be specified by qualified domain teams.

NN-003 is a separate and more general cross-domain protocol. It does not assume NN-001 or NN-002 has succeeded. It asks whether independently operationalized nuclear and neural systems share a normalized perturbation-response family. The three protocols must not be merged into one outcome or treated as mutually validating evidence.

## 8. Formal specification and what it proves

The companion Lean source defines, in namespace ORION.NeutronNeuron:

- an EvidenceTier enumeration;
- BoundedSystem, with a transition function, observation function, boundary predicate, identity invariant, and natural-number maintenance-cost field;
- GatekeeperRole, requiring boundary and identity predicates to remain true after one transition;
- CostBounded, a budget predicate on the maintenance-cost field;
- a CandidateBridge carrying a relation, evidence tier, and proposed-status flag;
- atomic and cognitive role enumerations and a proposed role map;
- observer-position labels and the Layer 0/6/12 anchor mapping;
- a TestOutcome enumeration and two textual falsification-criterion records.

The theorem neutron_role_is_neural_dynamics states that the declared role map sends the neutron-stability label to the neural-dynamics label. The three layer-anchor theorems state the declared mapping at indices 0, 6, and 12. These are specification-level equalities. They do not prove that the mapping is empirically true.

The abstract gatekeeper definition is a one-step preservation condition:
\[
B(x)\land I(x)\;\Longrightarrow\;
B(Tx)\land I(Tx),
\]
where \(B\) is a boundary predicate, \(I\) an identity invariant, and \(T\) the system transition. In the Lean file this is a predicate over a supplied system; no particular nuclear or neural system has been instantiated and proved to satisfy it.

The maintenanceCost field is currently typed as a natural number. This is an abstract placeholder, not a calibrated physical quantity or a common unit across domains. The source does not provide a theorem about NN-003's response surface, the shared-family hypothesis, or the validity of the physical/neural correspondence.

**Verification status:** the source file was recovered from the ORION commit identified above. This paper does not claim a successful Lean compilation, kernel verification run, CI run, or independent formal review. Those checks remain outstanding.

## 9. Discussion

The strongest scientifically defensible interpretation of the Neutron–Neuron Bridge is not that two similarly named entities are secretly the same thing. It is that different complex systems may sometimes be compared using abstract properties such as boundedness, persistence, perturbation response, and recovery. Such comparisons are common in systems science, but their explanatory value depends on whether the abstractions preserve meaningful, independently measurable structure.

NN-003 improves the proposal by making the comparison vulnerable to failure. Each domain must define its own stability condition and perturbation scale. The response-family comparison must be preregistered. A negative result is informative: it would show that the selected nuclear and neural systems do not support the proposed shared response form under the specified design. A positive result would be deliberately modest: it would establish a mathematical regularity for those operationalizations, not a shared physical mechanism.

The source framework also contains phenomenological and metaphysical claims concerning filtering, finitude, will, Source, and universal self-observation. These may be meaningful within TGS:ATE as philosophical or experiential interpretations. They are not consequences of NN-003 and are not tested by its response-surface design. In particular, no inference about consciousness, free will, universal awareness, or dark matter follows from a shared dose-response family.

The distinction between a useful analogy and an explanatory mechanism is central. A common mathematical form can be useful without implying a common substrate. Conversely, a superficial resemblance can be misleading if the endpoints, time scales, or normalization procedures have been selected to force agreement. The proposed independent specifications and generic null comparisons are intended to prevent that outcome.

## 10. Required next steps

1. **Nuclear specification:** an independent nuclear-physics collaborator selects the isotope/state, perturbation family, stability predicate, physical scale, observation window, and measurement procedure.
2. **Neural specification:** an independent neuroscience collaborator selects the circuit/population, task, perturbation family, functional criterion, characteristic scale, and confound controls.
3. **Statistical review:** an independent statistician assesses identifiability, normalization, power, response-family flexibility, equivalence margins, and held-out validation.
4. **Protocol freeze:** register both domain protocols and the shared-family comparison before acquiring or selecting data.
5. **Formal and computational validation:** instantiate the abstract model only after operational definitions exist; compile the Lean source in a pinned environment and report the exact toolchain and CI evidence.
6. **Independent replication:** seek replication by teams not responsible for selecting the original endpoints or fitting choices.

No human-subject study should begin without appropriate institutional review, informed consent, and safety oversight. The present document is a research design, not a clinical recommendation or an authorization to conduct human experiments.

## 11. Conclusion

The Neutron–Neuron Bridge begins as a TGS:ATE structural analogy: nuclear and neural systems are interpreted as having gatekeeping roles in the maintenance of organized states. That analogy is not established science. NN-003 turns one narrow part of it into a testable question: whether selected nuclear and neural systems share a normalized resilience response surface under independently specified perturbations.

The formal companion supplies a vocabulary for bounded systems, gatekeeper preservation, proposed role mappings, and architecture anchors. Its current theorems state only facts internal to those definitions. The empirical comparison has not been run, and the physical and biological specifications required to run it have not yet been independently frozen.

The correct present conclusion is precise: **the bridge is a structured hypothesis; NN-003 is a protocol proposal; the cross-scale resilience signature is untested.** Its value will be determined by the quality of its operational definitions and its willingness to accept a negative result.

---

## Source and provenance notes

1. A. Beth Jones / TGS:ATE, *The Neutron-Neuron Bridge: Structural Gatekeepers to the Unknown*, six-page source manuscript supplied to the research programme. The source distinguishes established science, TGS interpretation, phenomenology, and metaphysical synthesis.
2. A. Beth Jones / TGS:ATE, *Black Holes, Stars, Dark Matter and Dark Energy: A Theory Read Against the 13–5 Layer Architecture*, working theory dated 21 November 2026, with later corrections noted in the supplied source. This companion architecture is not treated as empirical support for NN-003.
3. ORION, NN-003 protocol source, commit aabeae136f78193e7c0156f23a7a92015904b93c.
4. ORION, formal/NeutronNeuronBridge.lean, same commit. Formal source is referenced rather than claimed as independently verified in this paper.

## Research status ledger

| Claim or artifact | Status at publication |
|---|---|
| TGS:ATE structural-gatekeeper interpretation | Framework interpretation; attributed to A. Beth Jones |
| Atomic and neural background facts | Established science, with domain-specific limits |
| Layer 0/6/12 mapping | Encoded interpretive architecture |
| Abstract bounded-system vocabulary | Specified in Lean source |
| Role-map and layer-anchor equalities | Present as Lean theorem statements; compilation not confirmed here |
| NN-001 isotopic cognitive-load study | Proposed; not run |
| NN-002 sensory-filter energetic-cost study | Proposed; not run |
| NN-003 shared resilience response | Protocol proposal; untested |
| Shared nuclear–neural mechanism | Not established |
| Consciousness or metaphysical conclusions | Not tested by this work |
