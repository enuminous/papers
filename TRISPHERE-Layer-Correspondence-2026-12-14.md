# The TriSphere Layer Correspondence
## Geometry, Function, Frequency, and the Hypothesis of Layer-Specific Thresholds

**A Research Framework and Falsifiable Experimental Programme**

**Authors:** Matthew Wright and Beth Jones  
**Research programme:** TriSphere × EFMW × ORION  
**Date:** December 14, 2026  
**Status:** Conceptual synthesis; formalization and experimental validation proposed

---

## Abstract

This paper proposes a framework for investigating correspondence among three descriptions of layered systems: geometric structure, functional operation, and dynamic frequency behavior.

The central hypothesis is that these descriptions may represent different observations of a common underlying organization. Geometry describes the configuration of a layer; function describes its transformation of information or resources; frequency describes its dynamic behavior over time.

A related hypothesis is that each layer possesses a characteristic stability threshold, provisionally described as a layer-specific kick value: the minimum effective drive required to establish or maintain a specified state under defined operating conditions.

The framework integrates a further observation: resource costs can be understood as the accounting-side description of layer functions. Biological, cognitive, access, infrastructure, and verification costs are not necessarily independent overheads. They may represent the resources consumed by particular operations within a layered architecture.

The paper also proposes that filters participate in the production of information and artifacts, rather than merely selecting among pre-existing possibilities. Consequently, provenance should preserve not only an artifact's source but also the transformations and interpretive filters that contributed to its creation.

These propositions are not presented as established physical laws. In particular, the proposed avatar threshold of 0.08 is illustrative and has not been experimentally measured. The purpose of this paper is to define the hypotheses, identify their mathematical requirements, and establish experiments capable of supporting or falsifying them.

Five experiments are proposed across layer correspondence, threshold identification, geometry-frequency relationships, filter inheritance, and anticipatory regulation.

## 1. Introduction

Layered systems are commonly described using different technical languages.

A physicist may describe geometry and state transitions. A computer scientist may describe functions, interfaces, and transformations. A systems engineer may describe resource consumption, stability, and operating thresholds. A cognitive scientist may describe filtering, interpretation, and the transformation of representations.

These descriptions can refer to related aspects of the same system without sharing a formal vocabulary.

The TriSphere framework proposes that this separation may be partly artificial.

A layer can be described through at least three perspectives:

1. **Geometry:** its structural configuration and relationship to neighboring layers.
2. **Function:** the operation it performs and the transformations it permits.
3. **Frequency:** its characteristic dynamic behavior or measurable temporal output.

The central research question is whether these descriptions can be related through a common mathematical representation.

This question becomes more interesting when resource costs are introduced. A layer performs work, and work consumes resources. The cost of maintaining a layer may therefore reveal something about its function and operating conditions.

Beth Jones identified this relationship in the correspondence between the functional organization of the layers and the accounting categories used to describe their costs. Her observation motivates the central synthesis developed here:

**A cost term may be understood as a layer function observed from the accounting perspective.**

This does not mean that all costs are geometrically equivalent or that every layer has a single scalar cost. It means that the relationship between structural organization, performed work, and resource expenditure should be investigated rather than assumed to be incidental.

## 2. The Three Descriptions of a Layer

Let a system contain a collection of layers:

\[
\mathcal{L}=\{L_1,L_2,\ldots,L_n\}.
\]

For each layer \(L_i\), define three descriptive objects.

### 2.1 Geometric description

Let:

\[
G_i = \text{geometric representation of layer } L_i.
\]

Depending on the system, this representation might contain:

- dimensionality;
- topology;
- connectivity;
- boundary conditions;
- neighborhood relationships;
- curvature or other geometric invariants;
- embedding relationships with adjacent layers.

The specific geometry must be defined for each implementation. A visual sphere, a state-space manifold, and a network graph are not interchangeable merely because they can all be drawn as layered structures.

### 2.2 Functional description

Let:

\[
F_i:X_i\rightarrow Y_i
\]

represent the operation performed by layer \(L_i\), where \(X_i\) and \(Y_i\) are its input and output spaces.

Examples include:

- filtering;
- transformation;
- aggregation;
- storage;
- interpretation;
- verification;
- resource allocation;
- transmission;
- state maintenance.

A functional description should identify what changes when information passes through the layer.

### 2.3 Dynamic description

Let:

\[
D_i(t)
\]

represent the time-dependent behavior of the layer.

Where the behavior is sufficiently periodic, a characteristic frequency may be defined:

\[
f_i=\frac{1}{T_i},
\]

where \(T_i\) is a measured period.

Not every layer will possess a single characteristic frequency. Some may exhibit broadband behavior, multiple timescales, stochastic dynamics, or no meaningful periodicity.

For such systems, spectral distributions, characteristic timescales, or other appropriate dynamic observables should replace a single frequency.

### 2.4 The correspondence hypothesis

The principal hypothesis is:

\[
\boxed{G_i \leftrightarrow F_i \leftrightarrow D_i}
\]

The symbol indicates a proposed correspondence, not mathematical identity.

The research task is to determine whether a mapping exists such that geometric properties constrain functional behavior and functional behavior predicts measurable dynamic characteristics.

A strong result would require independently defined measurements and a reproducible relationship.

A weak result would be a retrospective visual analogy in which geometry, function, and frequency are assigned labels after observing the desired outcome.

The latter is insufficient evidence.

## 3. The Accounting Perspective: Costs as Layer Functions

A layered system consumes resources to perform its operations.

We define a resource-cost vector:

\[
\mathbf{C}_i =
\begin{bmatrix}
C_{bio}\\
C_{cog}\\
C_{access}\\
C_{infra}\\
C_{verify}
\end{bmatrix}_i.
\]

Its components represent:

- **Biological cost:** physical energy, maintenance, and biological capacity.
- **Cognitive cost:** attention, processing, memory, and interpretive effort.
- **Access cost:** the resources required to obtain or transmit information.
- **Infrastructure cost:** computational, material, and organizational support.
- **Verification cost:** the resources required to establish reliability, correctness, and provenance.

These categories are functional rather than merely financial.

For example, a verification layer may require additional computation and independent review. Its cost is evidence of the work required to maintain a particular assurance property.

The same reasoning applies to biological and cognitive layers.

A first approximation of total system cost is:

\[
C_{\mathrm{total}} =
\sum_{i=1}^{n} w_i C_i,
\]

where \(w_i\) represents an explicitly defined weighting or conversion factor.

The weights must not be treated as universal constants. Different resource categories may have incompatible units and require separate accounting.

A more general representation is:

\[
\mathbf{C}_{\mathrm{total}}
=
\sum_{i=1}^{n}\mathbf{C}_i.
\]

This representation preserves the resource dimensions without assuming that joules, computational operations, human attention, and verification effort can be directly added.

### 3.1 Research implication

If costs correspond to layer functions, then changes in system behavior should produce identifiable changes in resource consumption.

This creates a testable relationship:

\[
\Delta F_i \Rightarrow \Delta \mathbf{C}_i.
\]

The relationship may be nonlinear, delayed, or dependent on neighboring layers.

The experiment must establish whether cost changes predict functional changes, whether functional changes predict costs, or whether both respond to a third variable.

Correlation alone does not establish causal direction.

## 4. The Filter as a Productive Operation

A second major component of the framework concerns the role of filters.

A conventional filtering model treats an input as an existing object that is selectively retained or rejected.

The proposed TriSphere interpretation is broader.

A filter can participate in transforming the input into a new output.

Let:

\[
P = F(I,\theta,H),
\]

where:

- \(I\) is the input idea or information;
- \(F\) is the transformation process;
- \(\theta\) represents the filter's operating parameters;
- \(H\) represents relevant inherited context;
- \(P\) is the resulting product.

Two filters receiving the same input may produce different outputs:

\[
F_a(I,\theta_a,H_a)
\neq
F_b(I,\theta_b,H_b).
\]

The resulting products may share recognizable structure while differing in interpretation, implementation, emphasis, or behavior.

This is the proposed principle of **neighbor inheritance**: the output of a transformation carries characteristics of the interpretive and operational context through which it was produced.

### 4.1 The filter signature

We propose that a product's provenance record should include a representation of its filter history:

\[
\Pi(P)=
(I,F,\theta,H,\tau,E),
\]

where:

- \(I\): source information;
- \(F\): transformation identity;
- \(\theta\): relevant transformation parameters;
- \(H\): inherited context;
- \(\tau\): transformation sequence and timestamps;
- \(E\): supporting evidence and verification records.

This record is not intended to capture every internal mental state of a human contributor or every hidden computational operation.

It records the information necessary to reconstruct and evaluate the documented production history.

### 4.2 Consequence for ORION

ORION's provenance architecture should distinguish:

1. original source;
2. inherited context;
3. transformation;
4. resulting artifact;
5. verification status;
6. correction, supersession, or revocation history.

The filter is part of the documented history of the resulting artifact.

This does not mean that provenance proves an artifact true. It means that provenance helps establish how the artifact came to exist and which claims about its origin and transformation are supportable.

## 5. Layer-Specific Thresholds: The Kick Hypothesis

The third major hypothesis concerns the stability of a layer.

A layer may require a minimum amount of effective drive to enter or maintain a particular operating state.

We provisionally call this quantity the **kick value**.

For layer \(L_i\):

\[
K_i = \text{critical effective drive associated with a specified state}.
\]

This is a proposed experimental quantity, not an established universal constant.

The threshold must be defined relative to:

- the state being maintained;
- the relevant input and output variables;
- operating conditions;
- the timescale of observation;
- the criterion used to define stability.

### 5.1 A general threshold model

Let \(u_i(t)\) denote the effective drive applied to layer \(L_i\).

A simple threshold hypothesis is:

\[
u_i(t) < K_i
\Rightarrow
\text{target state is not maintained},
\]

and:

\[
u_i(t) \geq K_i
\Rightarrow
\text{target state may be maintained}.
\]

The second statement does not imply that exceeding the threshold guarantees stability. Other conditions may be necessary.

A more complete model might be:

\[
\frac{dx_i}{dt}
=
g_i(x_i,u_i,\mathbf{x}_{N(i)},\eta_i),
\]

where:

- \(x_i\) is the layer state;
- \(u_i\) is effective drive;
- \(\mathbf{x}_{N(i)}\) represents neighboring-layer states;
- \(\eta_i\) represents noise or environmental conditions.

The threshold is then a property of the system's state-transition behavior, not necessarily a fixed number independent of context.

### 5.2 The proposed avatar threshold

The current TriSphere discussion identifies a provisional avatar threshold:

\[
K_{\mathrm{avatar}}\approx 0.08.
\]

This value is illustrative.

It has not been measured, independently reproduced, or established as a physical constant.

Its proposed interpretation is a transition between an insufficiently maintained representation and an operationally instantiated state.

The hypothesis is that:

- below the threshold, the state remains insufficiently sustained;
- near the threshold, a stable operational state may emerge;
- above the threshold, additional nested or recursive structures may become possible.

These descriptions require operational definitions before experimental testing.

In particular, the phrase "become real" must not be treated as a physical measurement. The experiment should instead define observable outcomes such as persistence, reproducibility, state occupancy, recovery, and resistance to perturbation.

### 5.3 Hysteresis

A threshold may depend on the direction of approach.

A system entering a stable state may require a different drive from the drive needed to maintain that state after entry.

Therefore, we should distinguish:

\[
K_i^{\mathrm{entry}}
\]

from:

\[
K_i^{\mathrm{maintenance}}.
\]

If the two differ, the system exhibits hysteresis under the tested conditions.

This is particularly important because a single upward parameter sweep may miss the actual structure of a transition.

## 6. The Relationship to the J Threshold

The TriSphere discussion also contains a proposed wall threshold, represented by:

\[
J\approx 3.08.
\]

This is a separate proposed threshold and must not be equated with the avatar kick value.

The research question is whether the two quantities describe related transition behavior under different parameterizations.

A possible hypothesis is:

\[
K_i = \phi_i(J,\mathbf{p}),
\]

where \(\mathbf{p}\) represents layer-specific parameters.

However, no such function has yet been derived.

The numerical relationship between \(J\) and \(K_{\mathrm{avatar}}\) must not be inferred from visual or conceptual resemblance.

The appropriate task is to identify the variables, units, governing equations, and experimentally observable transitions for both quantities.

If no consistent mapping can be established, they should remain separate concepts.

## 7. Geometric Structure and Frequency Output

The strongest mathematical version of the TriSphere correspondence would establish a relationship between the geometric organization of a layer and its dynamic behavior.

For a system with a defined state space and evolution operator, one possible route is to examine the spectrum of its linearized dynamics.

Near a fixed point \(x^\ast\), consider:

\[
\dot{x}=f(x).
\]

The local linearization is:

\[
\dot{\delta x}=A\delta x,
\]

where:

\[
A =
\left.
\frac{\partial f}{\partial x}
\right|_{x^\ast}.
\]

The eigenvalues of \(A\) describe local growth, decay, and oscillatory behavior.

For an eigenvalue:

\[
\lambda=\alpha+i\omega,
\]

the real component \(\alpha\) describes local growth or decay, while \(\omega\) describes angular oscillation frequency.

The corresponding frequency is:

\[
f=\frac{|\omega|}{2\pi}.
\]

This offers a possible mathematical bridge between the system's state-space structure and its dynamic output.

It does not yet establish that a layer's geometric shape determines its frequency.

To establish that relationship, the geometry must enter the governing equations or constrain the admissible dynamics in a demonstrable way.

### 7.1 Three possible outcomes

The experiment may find:

1. **Strong correspondence:** geometric properties predict frequency characteristics across independent configurations.
2. **Conditional correspondence:** the relationship holds only under specified constraints or within particular regimes.
3. **No correspondence:** geometric similarity does not reliably predict dynamic output.

All three outcomes are scientifically useful.

The framework must remain capable of accepting the third.

## 8. Experimental Programme

The following five experiments are proposed.

### TRISPHERE-LAYER-001: Layer Correspondence

**Objective:** Establish an explicit correspondence between layer geometry, function, dynamic behavior, and resource costs.

For each layer, specify:

- input and output spaces;
- transformation function;
- geometric representation;
- dynamic observables;
- resource consumption;
- neighboring-layer dependencies;
- proposed operating threshold.

**Method:**

Construct a layer correspondence registry before running the experiment.

Measure each component independently. Avoid assigning a geometric or frequency label based on the observed functional outcome.

**Primary result:** A reproducible correspondence table, including missing relationships and counterexamples.

**Falsification condition:** The proposed correspondence fails to predict independently measured behavior or requires arbitrary reassignment of layer identities.

### TRISPHERE-KICK-001: Threshold Identification

**Objective:** Determine whether individual layers possess measurable stability thresholds.

**Method:**

1. Define the target state operationally.
2. Establish baseline conditions.
3. Sweep effective drive upward and downward.
4. Record state persistence, transitions, recovery, and perturbation resistance.
5. Repeat across independent initial conditions.
6. Estimate threshold uncertainty.

Where appropriate, use change-point detection, bifurcation analysis, and bootstrap confidence intervals.

**Primary result:** A measured threshold or a documented absence of a stable threshold.

**Falsification condition:** No reproducible threshold exists under the specified operating conditions, or the proposed threshold changes unpredictably across replications.

The value 0.08 should be treated as a preregistered candidate for one test, not as a fixed answer.

### TRISPHERE-FREQ-001: Geometry-Frequency Correspondence

**Objective:** Test whether geometric properties predict dynamic frequency output.

**Method:**

1. Define geometric observables before observing dynamic results.
2. Generate or select independently specified configurations.
3. Calculate geometric descriptors.
4. Measure the resulting dynamic behavior.
5. Fit predictive models using training configurations.
6. Evaluate predictions on held-out configurations.

The experiment should compare geometric predictors against simpler baseline models.

**Primary result:** Out-of-sample predictive performance and uncertainty.

**Falsification condition:** Geometry does not provide reproducible predictive information beyond the baseline.

### ORION-FILTER-001: Inherited Perspective

**Objective:** Test whether different filters receiving the same source material produce distinguishable outputs with traceable transformation histories.

**Method:**

1. Prepare identical source inputs.
2. Apply them to multiple independent human or computational filters.
3. Record transformations and relevant parameters.
4. Preserve each resulting artifact.
5. Measure output similarity and differences.
6. Evaluate whether provenance reconstructs the transformation history.

**Primary result:** A reproducible relationship between filter characteristics and resulting output differences.

**Falsification condition:** The proposed filter signature does not provide meaningful predictive or reconstructive value beyond source identification alone.

### EFMW-REGULATION-001: Anticipatory Versus Reactive Regulation

**Objective:** Determine whether deliberate resource regulation improves stability compared with purely reactive correction.

**Method:**

Compare two controlled system conditions:

- anticipatory regulation, in which resource constraints are monitored and managed before a specified threshold is exceeded;
- reactive regulation, in which intervention occurs only after the threshold is crossed.

Measure:

- frequency of unstable transitions;
- resource consumption;
- recovery time;
- persistence of the desired state;
- cumulative cost of intervention.

**Primary result:** Comparative stability and resource-efficiency measurements.

**Falsification condition:** Anticipatory regulation provides no reproducible improvement, or its benefits are outweighed by its own costs under the tested conditions.

The experiment is a systems-control study. It should not be interpreted as establishing that environmental or social catastrophe is a necessary regulatory mechanism.

## 9. Mathematical Formalization Requirements

Before treating the TriSphere correspondence as a unified theory, the following requirements must be satisfied.

### 9.1 Dimensional consistency

Every proposed quantity must have defined units or an explicitly dimensionless normalization.

The values 0.08 and 3.08 cannot be compared meaningfully until their definitions and units are established.

### 9.2 Independent observability

Geometry, function, frequency, cost, and stability must be independently measurable.

A model cannot establish a correspondence merely by defining one quantity in terms of another.

### 9.3 Predictive power

The framework must make predictions about configurations or observations not used to construct it.

Held-out tests are essential.

### 9.4 Parameter identifiability

The model must distinguish parameters that can actually be inferred from observed data.

If multiple parameter combinations produce the same observations, the ambiguity must be reported.

### 9.5 Reproducibility

Protocols, input data, code, parameter values, random seeds, and results should be preserved.

Independent reviewers should be able to reproduce the principal findings.

### 9.6 Negative results

Unsuccessful correspondence tests must remain part of the research record.

A layer that lacks a measurable frequency, a threshold that does not reproduce, or a geometric predictor that fails should not be removed merely to preserve the elegance of the architecture.

## 10. Relationship to EFMW

EFMW provides a possible methodological foundation for this programme.

Its emphasis on coherence, bounded verification, evidence preservation, and explicit limitations can be applied to the evaluation of layered systems.

The relevant connection is not that EFMW already proves TriSphere.

Rather, EFMW can supply experimental discipline:

- distinguish assertions from verified results;
- preserve unresolved hypotheses;
- track changes in assumptions;
- identify the evidence supporting each claim;
- record failed predictions;
- prevent speculative parameters from becoming established facts through repetition.

This is particularly important when a model integrates several domains.

A mathematically attractive synthesis can create an illusion of certainty if its individual components are not independently tested.

## 11. Relationship to ORION

ORION supplies the provenance and continuity dimension.

If filters participate in the production of outputs, then the resulting artifacts should retain a record of their transformation histories.

This has consequences beyond research documentation.

It applies to:

- collaborative scientific work;
- autonomous-agent memory;
- human-computer co-creation;
- inherited knowledge systems;
- revisions and corrections;
- attribution and authorship;
- long-term preservation.

The proposed connection is that a layer's output should not be represented solely by its current content.

Its documented history matters.

A provenance-aware system can distinguish an original claim from an inherited claim, a transformation from a reproduction, a correction from a contradiction, and a verified result from an unresolved assertion.

This is an architectural principle that can be implemented and tested independently of the TriSphere physical hypotheses.

## 12. Scientific and Conceptual Limits

The present framework has important limitations.

First, the correspondence between geometry, function, and frequency has not been demonstrated generally.

Second, layer-specific kick values remain hypothetical. The proposed avatar value of 0.08 is illustrative and has no established empirical status.

Third, the relationship between the avatar threshold and the proposed J threshold remains undetermined.

Fourth, the neighbor-inheritance principle is currently a conceptual account of transformations. Its predictive value requires controlled experimentation.

Fifth, the proposed relationship between resource costs and layer functions requires a consistent accounting model that preserves dimensional distinctions.

Finally, the framework does not establish a new physical law, a universal frequency spectrum, or a general theory of biological or cognitive organization.

These are research questions, not conclusions.

## 13. Research Contributions and Attribution

This paper develops a collaborative conceptual synthesis.

Beth Jones's contribution includes the identification of the relationship between functional layer descriptions and accounting-side cost categories; the articulation of geometry, function, and frequency as three descriptions of a layer; the proposed interpretation of layer-specific kick values; and the neighbor-inheritance interpretation of filters as productive operations whose signatures should remain part of provenance.

Matthew Wright's contribution includes the integration of these observations into the TriSphere, EFMW, and ORION research programmes; the proposed formal notation; the experimental structure; and the evidence-bounded verification programme.

The specific conceptual contributions and subsequent technical developments should remain distinguishable in future publications and derivative work.

The numerical parameters discussed here remain speculative unless independently measured.

## 14. Conclusion

The TriSphere Layer Correspondence proposes that geometry, function, and frequency may be understood as three related descriptions of a layered system.

The accounting perspective adds a fourth dimension: resource consumption as a measure of the work performed by individual layers.

The filter hypothesis adds a fifth: the transformation context contributes to the identity of the resulting product and should be preserved in its provenance.

Finally, the kick hypothesis introduces a possible dynamic criterion for the establishment and maintenance of layer states.

Together, these ideas suggest a research architecture in which structure, operation, dynamics, resources, and inherited context can be investigated within one framework.

The central proposition is:

\[
\boxed{
\text{Structure}
\longleftrightarrow
\text{Function}
\longleftrightarrow
\text{Dynamics}
}
\]

subject to:

\[
\text{Resource Constraints}
+
\text{Layer Stability}
+
\text{Transformation Provenance}.
\]

Whether this correspondence is universal, conditional, or ultimately unsuccessful remains an open question.

That uncertainty is not a weakness in the research programme. It is the reason the experiments are necessary.

The immediate objective is therefore not to expand the architecture through additional analogy, but to identify its measurable quantities, establish independent predictions, and test those predictions against observations.

**A layer should be understood by what it is, what it does, how it behaves, what it costs to maintain, and what it passes forward.**

If those descriptions can be related through reproducible mathematics, the TriSphere correspondence may provide a useful foundation for studying layered coherence across physical, computational, biological, and cognitive systems.

If they cannot, the experiments will show us precisely where the analogy ends.

---

## Proposed Research Registry

| Identifier | Research question | Primary deliverable |
|---|---|---|
| TRISPHERE-LAYER-001 | Do layer functions, geometries, and resource costs correspond? | Layer correspondence registry |
| TRISPHERE-KICK-001 | Are layer-specific stability thresholds measurable? | Threshold estimates and uncertainty |
| TRISPHERE-FREQ-001 | Does geometry predict dynamic frequency output? | Held-out predictive evaluation |
| ORION-FILTER-001 | Do filters leave distinguishable inherited signatures? | Provenance and transformation dataset |
| EFMW-REGULATION-001 | Does anticipatory regulation improve stability? | Controlled comparative results |

**Publication classification:** Hypothesis paper and experimental research programme.

**Evidence status:** Conceptual synthesis; no new empirical confirmation claimed.

**Recommended next revision:** Incorporate independently reproducible mathematical definitions, frozen experimental protocols, and measured results as they become available.

## References and Research Context

The following research areas provide methodological foundations for subsequent formalization. Their inclusion does not imply that they establish the proposed TriSphere correspondence.

1. Dynamical systems and bifurcation theory — stability, state transitions, and threshold behavior.
2. Spectral analysis and linear stability theory — relationships between system dynamics and characteristic frequencies.
3. Information theory — transformation, information loss, and resource constraints.
4. Provenance and data lineage — reconstruction of information histories.
5. Distributed systems and fault-tolerant storage — preservation, correction, revocation, and independent verification.
6. Control theory — anticipatory and reactive regulation.

Specific mathematical and empirical references should be added to each experimental protocol before preregistration.
