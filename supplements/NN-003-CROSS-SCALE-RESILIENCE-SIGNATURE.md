# NN-003: Cross-Scale Resilience Signature

**Status:** HYPOTHESIS / protocol proposal. Not an empirical result.  
**Scope:** A test of a shared systems-level response form, not a claim that neutrons and neurons are physically equivalent.

## 1. Question

Do a nuclear system and a neural system exhibit a common, measurable response to perturbation when each system is described using its own operationally defined stability condition and characteristic scales?

The candidate commonality is resilience under perturbation.

## 2. Operational definition

For domain d, specify before data collection: a system and baseline state; a stability predicate I_d; a perturbation family P_d(u); a characteristic perturbation scale s_d > 0; a characteristic relaxation/observation time t_d > 0; and a retention outcome assessed at normalized time tau = t/t_d.

Let u = Delta/s_d be dimensionless perturbation dose. Define:

R_d(u,tau) = Pr[I_d is retained at tau | P_d(u)].

The resilience signature is the preregistered response surface R_d(u,tau), not a post-hoc analogy between selected measurements. A scalar summary may be reported only as a secondary endpoint; the primary comparison retains the response curve and uncertainty.

## 3. Domain-specific operationalizations

### Nuclear domain

A nuclear-physics team must select one well-defined isotope/state and one perturbation family. Candidate outcomes include retention of a specified bound nuclear state or a specified survival/decay outcome under controlled excitation. The characteristic scale must be physically justified, and the observation window must respect the nuclear process being studied.

Do not treat a free neutron, a bound neutron, and an arbitrary nucleus as interchangeable systems. Do not define stability as simply having a neutron.

A weak-probe linear-response experiment may measure susceptibility or excitation strength rather than resilience. If no experimentally meaningful perturbation-survival endpoint is available, the nuclear observable must be described as a response function, not relabeled as survival/recovery.

### Neural domain

A neuroscience team must select a specified circuit, task, and functional criterion. Candidate perturbations include controlled sensory-load or task-demand changes. Retention could be defined by a preregistered performance and/or circuit-dynamics criterion, with recovery assessed over a justified time scale.

Do not equate a single neuron with memory, identity, or the whole brain. Control for arousal, learning, fatigue, motion, medication where relevant, hearing, and task difficulty.

## 4. Hypotheses

- **H0 (no shared response law):** after domain-specific normalization, the nuclear and neural response surfaces are not adequately described by a common prespecified functional family.
- **H1 (shared response form):** after normalization, both domains are adequately described by the same prespecified response family, with domain-specific parameters and uncertainty.

A shared curve family would support only a limited mathematical analogy. It would not establish a shared mechanism, ontology, causal substrate, or literal neutron–neuron correspondence.

## 5. Falsification and decision rules

Before collecting data, register the stability predicates and perturbation families; normalization scales and how they are estimated; response family and fitting procedure; primary comparison statistic; equivalence/goodness-of-fit margin; sample sizes, uncertainty method, exclusion rules, and stopping rules.

- **PASS (limited):** both domains meet prespecified data-quality criteria and the shared response family meets the registered fit/equivalence criterion.
- **FAIL:** adequately powered, valid measurements reject the shared response family beyond the registered tolerance.
- **UNRESOLVED:** scales, endpoints, data quality, power, or model identifiability are insufficient to decide.

A failed shared-family test does not imply that either domain lacks resilience. It rejects this proposed cross-domain formal analogy under the chosen operationalizations.

## 6. Main risks

Normalization arbitrariness; endpoint mismatch; time-scale mismatch; excessive model flexibility; selection effects; and triviality (many systems show dose-response curves). Mitigations include preregistration, independent domain teams, fixed candidate model families, held-out validation, uncertainty reporting, and explicit comparison against generic null models.

## 7. Status and next work

This proposal is **UNTESTED**. Obtain nuclear and neuroscience endpoint specifications, independent statistical review, and a frozen protocol before acquiring or selecting data. No NN-003 data have been collected.
