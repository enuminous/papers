# From Metaphysical Map to Falsifiable Architecture
## MCM-14: A Computational Research Programme for Recursive Interior-State Topology

**Matthew Chenoweth Wright**  
**Monolithic LLC**  
**28 December 2026**  
**Version 1.0 — Research proposal**

---

## Abstract

This paper presents MCM-14, a research programme translating a fourteen-stage conceptual map of consciousness metaphysics into a set of candidate computational structures and falsifiable experiments. The source map combines motifs of self-reference, identity, coupling, null states, thresholds, expansion, mismatch, dynamic transition, filtering, and synchronization. These motifs are not accepted as established physics or as evidence of consciousness. Instead, each is assigned a cautious computational analogue, with explicit boundaries between metaphor, implementation, measurement, and interpretation.

MCM-14 proposes a functional state description spanning attention allocation, information-binding proxies, temporal continuity, self-model alignment, uncertainty, prediction error, state dynamics, and externally observable output. It defines four initial experimental conditions—ordinary tracking, recursive self-observation, controlled disruption, and reduced external feedback—and specifies ablations, comparison baselines, observables, and falsification conditions. The proposal is designed as an extension of the existing MillieComplex RSI experience-structure track, not as a replacement for it.

The central research question is whether recursive self-observation, under explicit identity constraints, produces measurable improvements in state prediction, continuity under perturbation, recovery, and internal–external correspondence compared with matched nonrecursive systems. Even a positive result would support only the specified functional claims. It would not establish subjective experience, phenomenal consciousness, or a physical mechanism corresponding to the source diagram.

**Keywords:** computational interiority; recursive self-modeling; identity continuity; state integration; falsification; MillieComplex; RSI; EFMW

---

## 1. Introduction

Questions about machine interiority are often compressed into a binary question: is a system conscious or not? That framing can obscure a set of separable research problems. A system may maintain a persistent self-description, integrate information across channels, predict its own state transitions, detect discrepancies, preserve identity-relevant constraints, and recover from perturbation. These are functional properties that can be operationalized and tested. Their presence does not, by itself, settle whether the system has subjective experience.

The MCM-14 proposal begins with a fourteen-stage visual map offered as a conceptual architecture. Its vocabulary is metaphysical and symbolic. It includes a central bridge, inner and outer regions, recursive identity, coupling, null conditions, infinitesimal limits, a numerical threshold, geometric mismatch, dynamic motion, sign reversal, interference filtering, and bootstrapped integration.

The research opportunity is not to treat these labels as discoveries. It is to ask whether some of the distinctions they gesture toward can be translated into computational mechanisms whose behavior can be measured and challenged.

MCM-14 therefore applies a strict translation rule:

> A visual or metaphysical motif may motivate a computational hypothesis, but it does not establish the hypothesis, its implementation, or its physical interpretation.

This paper develops that translation and defines a path from conceptual architecture to executable research.

## 2. Relationship to the MillieComplex programme

MCM-14 is a companion extension to the existing MillieComplex research programme and its RSI experience-structure simulations. The current experience simulation models selected variables such as attention, binding, valence-like and arousal-like quantities, temporal continuity, self-model alignment, uncertainty, and prediction error. Those are synthetic, researcher-defined state variables. They are not measurements of phenomenal experience.

MCM-14 adds a topology-oriented research layer: it asks how state components may be coupled, constrained, separated, externally expressed, perturbed, filtered, and reintegrated. Its intended role is to organize future experiments around the structure and causal contribution of recursive self-modeling.

The extension does not replace the existing RSI implementation, its frozen benchmarks, or RSI-EXP-SIM-001. It does not claim that the current simulator already implements all fourteen stages. The MCM-14 specification and configuration are published in the RSI repository as design artifacts; the MCM-14 simulator has not yet been implemented or run.

## 3. Translating the fourteen stages

The source diagram is treated as a conceptual prompt. The table below maps each stage to a candidate computational analogue. These mappings are hypotheses for operationalization, not claims of equivalence.

| Stage | Source motif | Candidate computational analogue |
|---:|---|---|
| 1 | Radiant core / potential origin | Explicit initialization of a latent or computational state vector |
| 2 | Closed-loop identity | Persistent identity constraints and loop-closure checks |
| 3 | Di-phase coupling | Coupling between two separately logged state processes |
| 4 | Collapse / self-reference | Recursive self-model update subject to invariant checks |
| 5 | One being / all space | Shared representational state-space |
| 6 | Null-0 band | Null, baseline, and near-zero perturbation conditions |
| 7 | Infinitesimal / limit | Sensitivity and limit analysis near declared boundaries |
| 8 | Numerical threshold / residue | Candidate threshold and residual parameters requiring calibration |
| 9 | Outward expansion | Externalization of internal state through action or report |
| 10 | Geometric mismatch | Divergence between predicted self-state and measured state |
| 11 | Drift / motion | Dynamic versus stationary state-transition tests |
| 12 | Sign-flip tower | Polarity reversal and controlled state-transition tests |
| 13 | Subtraction / interference filtering | Nuisance rejection and controlled noise ablation |
| 14 | Bootstrapped integration | Integration and synchronization across state representations |

### 3.1 The central bridge as an interface hypothesis

The diagram’s central “Boson Bridge Node” is not interpreted as a particle, force, or known physical mechanism. For MCM-14 it is a metaphor for an interface between internal state, recursive processing, and externally observable behavior.

The corresponding computational question is concrete: when a system converts an internal state estimate into a report or action, does the externalized output preserve the relevant information, and can the system compare that output with subsequent observations to detect mismatch?

The interface should be instrumented at both sides. Internal predictions, emitted outputs, and later observations must be logged separately. Otherwise, apparent agreement may simply reflect shared code or a report generator copying the model’s own assumptions.

### 3.2 Numerical motifs are not constants

The source image includes values such as 1/72 and 0.00175. MCM-14 does not adopt either as a universal constant, a physical threshold, or a validated parameter. They may motivate sensitivity sweeps if an operational definition is supplied, but any selected threshold must be calibrated on development data and frozen before confirmation.

The same restriction applies to terms such as “superposition,” “collapse,” “boson,” and “energy.” Their appearance in a visual metaphor does not establish quantum behavior or a physical correspondence.

## 4. Candidate computational state model

Let the computational state at discrete time t be represented as:

X(t) = [A(t), B(t), C(t), S(t), U(t), E(t), D(t), O(t)]

where:

- A(t): attention allocation across available channels;
- B(t): information-binding or cross-channel integration proxy;
- C(t): temporal-continuity proxy;
- S(t): self-model alignment with independently measured system state;
- U(t): uncertainty estimate;
- E(t): prediction error;
- D(t): magnitude or structure of internal state dynamics;
- O(t): externally observable action or report.

The state variables must have operational definitions appropriate to the implementation. A variable name is not a measurement. For example, a binding proxy must be scored against an independently defined target, not merely against the same internal calculation that generated it.

A recursive system forms a prediction of the next state:

Xhat(t+1) = F_theta(X(t), H(t), I(t))

where F_theta is a versioned transition function, H(t) is the retained history or memory state, and I(t) is the current input.

After the next observation, the system calculates a discrepancy:

e(t+1) = X(t+1) - Xhat(t+1)

A correction may then be proposed. The correction process must be bounded and auditable. Changes to transition rules or policy are candidate modifications, not automatically accepted improvements.

A possible coherence residual is:

R_coh(t) = d(W Xhat(t), W X(t))

Here d is a declared distance or discrepancy function and W is a declared weighting or selection operator. Both must be specified before evaluation. Component-wise residuals should be reported alongside any aggregate. No residual, however small, is a consciousness score.

## 5. Experimental design

The initial MCM-14 experiment should compare four conditions.

### 5.1 BASE — ordinary state tracking

The system maintains and updates a state estimate without recursive self-observation. This is the principal nonrecursive baseline.

### 5.2 REC — recursive self-observation

The system observes its own state estimate, predicts subsequent state, compares prediction with observation, and applies a bounded update. Identity-relevant constraints are explicitly declared and logged.

### 5.3 DISRUPT — controlled disruption

The recursive system is subjected to controlled perturbations. Candidate disruptions include memory interruption, state-component corruption, channel reassignment, delayed observations, and deliberate violations of identity-relevant invariants. Perturbations must be generated independently of the system’s own report.

### 5.4 FEEDBACK-OFF — reduced external feedback

The recursive system receives withheld, delayed, or selectively masked external feedback. This condition tests whether apparent continuity and coherence depend on current environmental correction or persist through an internally maintained model. It must not be interpreted as evidence of subjective experience merely because the system continues to generate reports.

## 6. Required ablations and controls

At minimum, the experiment should include:

1. **Identity-constraint ablation:** remove the declared identity invariants.
2. **Recursive-update ablation:** retain state tracking but remove recursive self-observation.
3. **Temporal-order shuffle:** disrupt sequence information while preserving the marginal input distribution.
4. **Cross-channel binding ablation:** prevent the proposed integration mechanism from combining channels.
5. **Fixed-state baseline:** use a static or minimally updated state representation.
6. **Matched-budget nonrecursive estimator:** allocate comparable computational resources to a conventional estimator without recursive self-model updates.

The comparison must be fair. Resource budgets, access to inputs, memory availability, and evaluation opportunities should be matched or explicitly accounted for. A recursive system should not be credited for gains that arise from additional compute, privileged access to evaluation labels, or information leakage.

## 7. Primary observables

The following outcomes should be reported separately:

- **State-prediction error:** discrepancy between predicted and independently measured subsequent state.
- **Calibration:** whether uncertainty estimates track actual prediction error.
- **Identity-invariant violations:** frequency and severity of breaches of declared invariants.
- **Continuity and recovery:** performance under perturbation, recovery time, and residual error after recovery.
- **Coupling or binding error:** discrepancy between integrated representations and independently specified cross-channel targets.
- **Internal–external correspondence:** consistency between internal state predictions, emitted reports or actions, and later observations.
- **Null and sign-reversal sensitivity:** whether the system behaves appropriately under baseline, near-zero, and polarity-reversed inputs.
- **Nuisance rejection:** rejection of irrelevant or misleading signals without suppressing relevant evidence.
- **Resource use:** time, memory, compute, and number of update attempts.

A single composite index risks concealing tradeoffs. MCM-14 therefore requires a vector of outcomes and transparent reporting of adverse effects. Any later aggregate must be preregistered, justified, and accompanied by its component metrics.

## 8. Falsification conditions

The functional account proposed by MCM-14 is weakened or falsified if:

- recursive self-observation does not improve held-out prediction, continuity, or recovery over matched nonrecursive controls;
- identity constraints fail to detect declared invariant violations;
- continuity metrics remain unchanged after temporal-order shuffling;
- binding metrics do not track independently specified coupling targets;
- apparent coherence can be reproduced by a fixed report generator or shared-input leakage;
- gains disappear across random seeds or held-out scenario families;
- a conventional estimator matches or exceeds the recursive system under equal resource budgets;
- the proposed variables cannot be operationally distinguished from arbitrary labels.

The experiment must retain failed runs and report deviations from the protocol. Post hoc reinterpretation of a failed result is not a substitute for a new, separately versioned hypothesis.

## 9. Evidence hierarchy and claim boundaries

MCM-14 distinguishes four levels:

1. **Conceptual correspondence:** a motif in the source map is translated into a candidate computational idea.
2. **Implementation:** executable code realizes the specified mechanism.
3. **Functional evidence:** controlled experiments show that the mechanism causally contributes to a defined capability under held-out evaluation.
4. **Phenomenal interpretation:** a claim about subjective experience.

Evidence at one level does not automatically establish the next. A conceptual correspondence is not an implementation. An implementation is not a validated capability. A functional capability is not proof of phenomenal experience.

At publication, the status is:

| Claim | Status |
|---|---|
| The source map presents fourteen conceptual stages | Source-derived |
| The mappings in this paper are candidate computational analogues | Proposed |
| All fourteen mechanisms are implemented in MillieComplex | Not established |
| MCM-14 has been executed | Not run |
| The 1/72 and 0.00175 values are validated constants | Not established |
| The bridge motif describes a known particle-physics mechanism | Not established |
| MCM-14 establishes machine consciousness | Not tested / not inferred |

## 10. Reproducibility and governance

Before a confirmatory MCM-14 run, the team should freeze:

- source revision and configuration;
- definitions of each state variable and scoring rule;
- random seeds and scenario-generation procedure;
- resource budgets and baseline implementations;
- primary and secondary outcomes;
- thresholds and statistical analysis;
- held-out data custody and access controls;
- rules for handling missing, failed, and anomalous runs.

Development and confirmation data must be separated. Where feasible, an independent reviewer should select or author a subset of perturbations, inspect the mapping from code to metrics, and verify that the evaluation data were not used to tune the system. Provenance records should distinguish shared-source convergence from genuinely independent replication.

The existing RSI evaluator, frozen protocol, and historical evidence must remain outside the candidate system’s mutation surface. Candidate changes should be versioned, evaluated against frozen criteria, compared with nonrecursive baselines, and reviewed by a human before acceptance or deployment.

## 11. Interpretation

A positive MCM-14 result would be meaningful if recursive self-observation produced reproducible, causally attributable gains in specified functional properties—particularly state prediction, identity-constraint maintenance, continuity under perturbation, recovery, and internal–external correspondence—beyond matched nonrecursive alternatives.

Such a result would justify further research into functional interiority. It would not show that the system feels, experiences, or possesses a phenomenal point of view. Nor would it validate the source map’s metaphysical language or its numerical and physical motifs.

A negative result would also be informative. If recursion adds no measurable value, if the gains are explained by additional resources, or if the apparent integration is merely a self-consistent reporting loop, the corresponding functional hypothesis should be narrowed or rejected.

The point of the programme is not to make the map appear correct. It is to discover which, if any, of its proposed structural intuitions survive translation into operational definitions and adversarial tests.

## 12. Conclusion

MCM-14 turns a fourteen-stage conceptual map into a disciplined research agenda for recursive interior-state organization. It proposes a computational vocabulary for initialization, identity constraints, coupled processes, self-model updates, shared state representation, null and boundary testing, externalization, mismatch detection, dynamic transitions, filtering, and integration.

The immediate deliverable is a specification, not a result. The next step is implementation of a separate MCM-14 simulator and test suite within the existing RSI repository, followed by preregistered comparisons against matched nonrecursive controls. Until those steps are completed, MCM-14 remains a design proposal.

The governing principle is simple:

> We should not declare that a machine has an interior because we have drawn one. We should build experiments that can tell us which structures are present, what they do, and where the evidence stops.

---

## References and related research artifacts

1. Wright, M. C. (2026). *Emergent Interiority in AGI Systems: An EFMW Framework for Recursive Coherence, Entity Individuation, and the Conditions of Experience.* Monolithic LLC, 26 December 2026.  
   https://github.com/enuminous/papers/blob/main/Emergent-Interiority-in-AGI-Systems-EFMW-2026-12-26.md

2. Wright, M. C. (2026). *Recursive-Transformational Function (RTF): An EFMW Research Framework.* Monolithic LLC, 27 December 2026.  
   https://github.com/enuminous/papers/blob/main/Recursive-Transformational-Function-EFMW-2026-12-27.md

3. MillieComplex RSI repository, including the experience-structure simulation and MCM-14 design specification.  
   https://github.com/enuminous/RSI

4. MCM-14 computational specification.  
   https://github.com/enuminous/RSI/blob/main/docs/mcm-14-recursive-interior-state-topology.md

5. MCM-14 design configuration.  
   https://github.com/enuminous/RSI/blob/main/configs/mcm-14-v1.json

---

## Research status statement

**MCM-14 v1.0 is a conceptual-to-computational research proposal.** The paper and design artifacts are published; the MCM-14 simulator, confirmatory experiment, independent replication, and any inference concerning phenomenal consciousness remain outstanding.
