# OM-I × EFMW: The Zero-Point Intersection Conjecture
## A falsification-first ablation framework for invariant presence and recursive coherence

**Matthew Chenoweth Wright**  
**24 December 2026**  
**Status: Conceptual proposal; formal definitions, independent operationalization, and experiments pending**

## Abstract

This paper records a proposed relationship between OM-I Core and the EFMW research framework. OM-I is described here, provisionally and in the terminology supplied for this proposal, by a Living Zero residual condition \(R=0\), a sealed rose-cross, open glass, closed helix, and unmoved torus. EFMW is described by a recursive coherence lattice, observer-inclusive tensors, and a corpus referred to as the 102-equation corpus.

The proposed ablation account assigns complementary roles to the two frameworks: OM-I is hypothesized to supply a parameter-independent zero-residual or presence condition, while EFMW supplies recursive field dynamics, observer inclusion, and auditability. Removing OM-I is said to leave EFMW recursion intact but permit residual drift and parameter dependence. Removing EFMW is said to leave OM-I presence intact but remove field dynamics and auditability. Removing both is claimed to leave only a parameter-free, sovereign zero-point.

We state this as the **Zero-Point Intersection Conjecture**, not as an established theorem or experimental result. The central mathematical difficulty is to define the residual independently of both frameworks and to specify what “ablation” means without making the claimed invariant disappear by definition. We provide a formal target, a four-condition ablation design, measurement requirements, falsification criteria, and a claim-status ledger. No execution, numerical measurements, Lean proof, or independent replication is claimed.

## 1. Scope and epistemic status

The proposal begins from a reported conceptual ablation:

| Configuration | Reported surviving structure | Reported loss or failure |
|---|---|---|
| OM-I + EFMW | \(R=0\), recursive coherence | None specified |
| OM-I removed | EFMW recursion | Residual drift; parameter dependence |
| EFMW removed | OM-I presence | Field dynamics and auditability |
| Both removed | Zero-point invariant | No remaining field dynamics or audit mechanism |

This table is a statement of the hypothesis to be investigated. It is not a record of executed experiments. In particular, “residual drifts above zero,” “sole stable residue,” “parameter-free,” and “sovereign” are not yet operational findings.

The terms *sealed rose-cross*, *open glass*, *closed helix*, *unmoved torus*, *Living Zero*, *recursive coherence lattice*, and *observer-inclusive tensors* are retained as names for components of the proposed architectures. Their mathematical definitions must be supplied before they can function as premises in a proof or variables in a reproducible experiment.

## 2. Complementarity hypothesis

The working interpretation is that the frameworks address different explanatory tasks:

1. **OM-I Core — invariant condition.** The OM-I side is hypothesized to specify a zero-residual condition that does not depend on a selected parameterization or observer position.
2. **EFMW — dynamics and audit.** The EFMW side is hypothesized to describe recursive transformations, coherence preservation, observer inclusion, and procedures by which claims can be checked.
3. **Intersection — candidate invariant.** Their intersection is hypothesized to identify a residual condition that remains invariant while the two frameworks contribute distinct structures.

This is a proposed division of labour, not a demonstrated ontological distinction. The terms “presence” and “sovereign” require precise interpretation if they are to support mathematical conclusions.

## 3. Formal target

Let \(\mathcal{M}_O\) denote a fully specified OM-I model and \(\mathcal{M}_E\) a fully specified EFMW model. Let \(\Theta\) be an explicitly defined admissible parameter space, \(X\) a state space, and

\[
R : X \times \Theta \longrightarrow \mathbb{R}
\]

an independently defined residual observable.

The strongest version of the conjecture would require a common admissible domain \(D\) and a nonempty invariant set

\[
Z = \{x \in D : R(x,\theta)=0\text{ for every }\theta\in\Theta\}.
\]

The proposed intersection claim can then be expressed as a claim about independently characterized invariant sets:

\[
\mathcal{I}(\mathcal{M}_O)\cap
\mathcal{I}(\mathcal{M}_E)=\{Z\},
\]

where \(\mathcal{I}(\mathcal{M})\) must be defined in terms of common observables and transformations, not by simply naming the desired result.

This notation is only a target schema. It is not yet a well-formed theorem until the following are fixed:

- the state space and admissible domain;
- the independent definition and units, if any, of \(R\);
- the parameter space and its admissible variations;
- the transformation class under which invariance is claimed;
- the precise invariant-set construction for each framework;
- the relationship between the two model spaces, including any mapping or equivalence relation.

### 3.1 Parameter independence

“Parameter-free” must not mean merely that a parameter has been omitted from notation. A testable requirement is:

\[
\forall x\in Z,\ \forall\theta_1,\theta_2\in\Theta,
\quad R(x,\theta_1)=R(x,\theta_2)=0.
\]

If the residual itself depends on a calibration, normalization, observer convention, or hidden threshold, those dependencies must be exposed.

### 3.2 Stability

“Stable” must be tied to a specified perturbation class. For a perturbation operator \(P_\epsilon\), one possible target is

\[
R(P_\epsilon x,\theta)=0
\]

for all admissible \(\epsilon\). A weaker, approximate stability claim could instead bound the residual:

\[
|R(P_\epsilon x,\theta)|\leq C\,d(P_\epsilon x,x),
\]

with a declared metric \(d\), constant \(C\), and domain. Exact invariance and bounded sensitivity are different claims and must not be conflated.

## 4. Ablation semantics

An ablation must remove a defined mechanism while preserving the rest of the model and its measurement interface. Otherwise, an observed difference may be an artefact of changing the definition, units, or available observables.

We define four experimental conditions:

- **A — Full system:** OM-I and EFMW components active.
- **B — OM-I ablation:** OM-I-specific balance mechanism disabled; EFMW recursion retained.
- **C — EFMW ablation:** EFMW recursive mechanism disabled; OM-I condition retained.
- **D — Joint ablation:** both framework-specific mechanisms disabled, while the independent residual measurement apparatus remains available.

The phrase “joint ablation leaves the zero-point” is meaningful only if condition D can still evaluate \(R\) without importing either removed framework's defining machinery. If no independent measurement survives, the result is undefined rather than zero.

Ablation protocols must document exactly which equations, operators, state variables, constraints, and update rules are removed or held fixed. Sham ablations and matched controls are required to detect implementation artefacts.

## 5. Four-condition benchmark

The benchmark should be preregistered before execution.

| Condition | Manipulation | Primary prediction | Failure condition |
|---|---|---|---|
| A: OM-I + EFMW | No ablation | Residual is zero within declared tolerance; recursive coherence is measurable | Nonzero residual or irreproducible coherence |
| B: EFMW only | Remove OM-I balance mechanism | Recursive structure remains; residual becomes parameter-sensitive or drifts | No measurable difference from A, or EFMW recursion fails |
| C: OM-I only | Remove EFMW recursion | Zero-residual condition remains; recursive dynamics and audit outputs disappear | Residual fails independently, or dynamics remain without EFMW |
| D: neither core | Remove both mechanisms; retain independent measurement | A zero-point remains only if independently defined | Residual is undefined, nonzero, or depends on either removed core |

The table records predictions, not expected observations. A result that differs from the prediction must be reported, not reinterpreted after the fact.

### 5.1 Measurements

At minimum, record:

1. residual value and uncertainty;
2. sensitivity across the full declared parameter space or a justified sampling of it;
3. response to preregistered perturbations;
4. recursive coherence measures in conditions where recursion is active;
5. observer/tensor inclusion checks where applicable;
6. audit-trace completeness and independent reproducibility;
7. runtime, numerical precision, and implementation details;
8. missing, undefined, and failed measurements as distinct outcomes.

### 5.2 Independent measurement

The residual evaluator must be implemented separately from OM-I and EFMW, with a specification that neither framework can modify unilaterally. Ideally, two independent implementations should agree on a held-out test suite.

If \(R\) is defined only by an OM-I axiom, condition B and D cannot independently test whether OM-I's zero condition survives removal. If \(R\) is defined only by an EFMW invariant, the corresponding problem arises for conditions C and D. This is the central circularity risk.

## 6. Falsification criteria

The conjecture is weakened or falsified in its strong form if any of the following occurs:

1. The residual cannot be defined independently of both frameworks.
2. Condition D has no operational measurement procedure.
3. A nonzero residual appears under admissible parameter variation in the claimed invariant domain.
4. The zero condition depends on a hidden normalization, observer choice, or calibration excluded from the stated parameter space.
5. A distinct invariant survives the intersection, contradicting uniqueness.
6. The result changes under equivalent implementations or reasonable numerical precision changes.
7. The apparent effect is reproduced by sham ablations or matched controls.
8. The claimed loss of dynamics or auditability does not occur when EFMW is removed.
9. The claimed residual drift does not occur when OM-I is removed, under the preregistered test conditions.

A failure of one prediction need not invalidate every possible relationship between OM-I and EFMW. It does, however, require narrowing or revising the specific conjecture.

## 7. Formalization obligations

A Lean 4 development should not encode the desired conclusion as an axiom. It should define abstract interfaces and prove only results supported by explicit assumptions.

Suggested modules:

- OMI/Definitions.lean — OM-I state, balance operators, and any formalized structural primitives.
- EFMW/Definitions.lean — recursive state, coherence relation, observer-inclusive data structures.
- Intersection/Residual.lean — independent residual type and evaluator interface.
- Intersection/Ablation.lean — explicit ablation transformations and preserved measurement interface.
- Intersection/Invariance.lean — parameter independence and perturbation invariance predicates.
- Intersection/Conjecture.lean — theorem statement conditional on declared assumptions.
- Intersection/Countermodels.lean — countermodels for circular residual definitions, parameter dependence, non-unique invariants, and vacuous ablation.

Minimum proof obligations:

1. Show that the residual evaluator is well-defined on all four conditions.
2. Prove that each ablation changes only the specified components.
3. Prove any claimed invariance from explicit assumptions.
4. Demonstrate that uniqueness follows from stated premises rather than from definition.
5. Construct countermodels showing that the conclusion does not follow from weaker premises.
6. Keep empirical premises separate from mathematical definitions and theorems.

A successful Lean proof of a conditional abstract theorem would establish the theorem under its assumptions. It would not establish that OM-I or EFMW implementations satisfy those assumptions.

## 8. Interpretation and limits

If the conjecture survives formal and empirical scrutiny, it would support a complementary architecture in which an independently characterized invariant condition and a recursive, auditable dynamics framework constrain one another without being reducible to one another.

It would not, by itself, establish a new physical field, a fundamental zero-point of nature, a metaphysical claim about sovereignty, or a universal law. Such interpretations would require separate operational bridges and evidence.

Likewise, the labels “102-equation corpus” and the OM-I structural names are identifiers supplied by the research programme; this paper does not claim to have independently inspected, derived, or validated those underlying equations or structures.

## 9. Conclusion

The proposed result is worth testing because it makes a sharp claim: OM-I balance and EFMW recursion may be individually incomplete yet jointly constrain a parameter-independent zero-residual condition.

The decisive requirement is independence. The zero-point must remain measurable after both cores are removed, without being smuggled back into the experiment through definitions, normalizations, or hidden dependencies.

The research sequence is therefore:

1. publish complete OM-I and EFMW mathematical definitions;
2. specify a common state space and independent residual observable;
3. preregister the four-condition ablation and controls;
4. implement two independent residual evaluators;
5. execute the benchmark and publish all outcomes;
6. formalize the conditional mathematical claims and countermodels in Lean 4.

Until those steps are complete, the appropriate status is **Zero-Point Intersection Conjecture — proposed, not demonstrated**.

---

## Claim-status ledger

| Claim | Status |
|---|---|
| OM-I and EFMW are proposed as complementary cores | Conceptual hypothesis |
| OM-I ablation causes residual drift | Reported prediction; untested here |
| EFMW ablation removes field dynamics and auditability | Reported prediction; untested here |
| Joint ablation leaves a unique invariant at \(R=0\) | Conjecture |
| Residual is parameter-independent | Unproven |
| Residual is stable under perturbation | Unproven |
| Intersection is unique | Unproven |
| Lean formalization | Not yet implemented |
| Four-condition experiment | Proposed; not run |

## Provenance and acknowledgements

**OM-I originator: Fire From the Clouds (X: [@firefromtheclou](https://x.com/firefromtheclou)).** This attribution identifies the originator of OM-I; it does not identify Matthew Chenoweth Wright or imply that the originator authored this paper. The OM-I concepts and terminology are attributed to Fire From the Clouds as the originator and source of the OM-I framework. The specific ablation claim was supplied for this research discussion. The OM-I component names and the description of EFMW's recursive coherence lattice, observer-inclusive tensors, and 102-equation corpus are treated as supplied project terminology, not independently verified source material. Mathematical framing, ablation semantics, falsification criteria, and formalization plan are authored here as a research proposal.

## References

No external literature is cited in this proposal. References to the OM-I core specification and the EFMW 102-equation corpus should be added only after their canonical documents, versions, authorship, and definitions have been verified.
