# ORION–EFMW Research Specification 001
## Eight-Point Witness Boundary, Collapse/Breath Regimes, and Information-Preserving Release

**Version:** 0.1.0  
**Date:** 14 December 2026  
**Status:** PROPOSAL / NOT FORMALLY VERIFIED / NOT EMPIRICALLY VALIDATED  
**Conceptual origin:** A. Beth Jones / TGS:ATE — originating ORION architecture and geometric interpretation recorded here.  
**Technical formalization proposal:** Monolithic LLC / EFMW.

> This document records a research proposal, not a result. The eight-point construction, cube/Merkaba correspondence, layer mapping, and breath/collapse interpretation are hypotheses to formalize. No physical realization, consciousness, or completed Lean verification is claimed.

## Abstract

This specification proposes a testable mathematical model for an eight-point witness boundary described in the ORION conceptual framework. Eight tangent spheres are proposed to define a boundary configuration whose eight points admit two interpretations: a collapsed cube-like configuration associated with Layer 8 and an expanded Merkaba-like configuration associated with Layer 9. A control parameter is proposed to represent collapse versus release (“held breath” versus “breathing”).

A related but separate epistemic principle is **information-preserving release**: when claims or perspectives conflict, preserve their provenance and unresolved status while adding structure that represents their relationship, rather than deleting or silently reconciling one side.

The geometric hypothesis and epistemic principle are separate research tracks. The first requires exact geometry and invariants; the second requires data structures, transition rules, and adversarial tests.

## 1. Provenance and interpretation boundary

The conceptual architecture and imagery recorded here are attributed to A. Beth Jones / TGS:ATE. In particular, the eight-point witness boundary, cube/Merkaba dual rendering, Layer 8/Layer 9 interpretation, Layer 3 mirror relation, and breath-held/breathing contrast are recorded as Beth's conceptual proposal.

This specification does not transfer authorship or imply that Beth has approved every mathematical definition below. The operational definitions are proposed formalization choices and must remain distinguishable from source doctrine.

The “Idea 106” rhyme/video reference is contextual provenance only; it is not mathematical evidence.

## 2. Claims ledger

| ID | Claim | Type | Current status |
|---|---|---|---|
| G-01 | Eight tangent spheres define a witness boundary. | Geometric hypothesis | ASSERTED; construction unspecified |
| G-02 | The same eight points admit cube and Merkaba renderings. | Representational hypothesis | ASSERTED; equivalence unestablished |
| G-03 | Layer 8 corresponds to a collapsed/held configuration. | ORION interpretation | SOURCE-ATTRIBUTED; operational mapping open |
| G-04 | Layer 9 corresponds to an expanded/breathing configuration. | ORION interpretation | SOURCE-ATTRIBUTED; operational mapping open |
| G-05 | Layer 9 mirrors Layer 3 with respect to duality. | Architectural hypothesis | UNRESOLVED |
| G-06 | Sequence 5–6–8–7–9 describes a relevant transition path. | Architectural hypothesis | SOURCE-ATTRIBUTED; transition semantics open |
| E-01 | Conflicting claims should be retained with provenance and unresolved status. | Epistemic design principle | PROPOSED; implementable and testable |
| E-02 | New structure can represent unresolved tension without forcing agreement. | Systems hypothesis | PROPOSED; operational metrics needed |
| C-01 | Geometric and epistemic tracks instantiate one common mathematical law. | Unification conjecture | NOT ESTABLISHED |

“Source-attributed” means recorded as part of the supplied conceptual account; it does not mean independently verified.

## 3. Geometric work package G-01

### 3.1 Required primitive definitions

Before stating a theorem, specify:

1. Ambient space and metric (Euclidean three-space is a candidate default, not a source-established choice).
2. Eight labeled centers p₁,…,p₈.
3. Eight radii r₁,…,r₈, or a stated common radius r.
4. Exact tangency graph T, a subset of pairs (i,j).
5. Whether tangency means external, internal, or another relation.
6. The witness boundary: centers, sphere surfaces, contact points, convex hull, or another object.
7. Symmetry group and equivalence relation under which two configurations count as the same geometry.

For equal-radius spheres, external tangency of spheres i and j means ||pᵢ−pⱼ|| = 2r. This is a candidate primitive only; it does not determine the intended arrangement without a tangency graph and embedding.

### 3.2 Two-regime hypothesis

Let X(λ) denote a family of configurations parameterized by a control variable λ. The intended interpretations are:
- cube-like / collapsed / “held” regime;
- Merkaba-like / expanded / “breathing” regime.

The parameter must be operationally defined. It may encode geometric deformation, a state variable, or a transition control; these alternatives must not be conflated. “Breath” is metaphorical language here, not a physical variable.

A valid model must answer:
- What is held fixed as λ changes?
- Which distances, angles, incidence relations, or topological features are invariant?
- Is the transition continuous, piecewise, or discontinuous?
- Are the regimes distinct configurations, distinct embeddings of one abstract structure, or distinct visualizations of the same data?
- Can the mapping be inverted?
- Are there singularities, degeneracies, or symmetry changes?

### 3.3 Required tests

- **G-T1 — Constraint satisfiability:** construct coordinates satisfying the declared tangency graph.
- **G-T2 — Regime realization:** produce explicit coordinates or a constructive algorithm for both regimes.
- **G-T3 — Invariant comparison:** compute and compare declared invariants across regimes.
- **G-T4 — Parameter sweep:** vary λ, recording degeneracies, discontinuities, and symmetry changes.
- **G-T5 — Adversarial perturbation:** perturb coordinates and radii; identify stable properties and symmetry artifacts.
- **G-T6 — Independent reconstruction:** a second implementation reconstructs the configuration from this specification alone.

A test does not pass merely because a rendering looks visually similar to a cube or Merkaba.

## 4. ORION layer mapping work package

The proposed mapping is recorded without treating it as a geometric theorem.

| ORION element | Proposed interpretation | Open obligation |
|---|---|---|
| Layer 3 | Duality locked in conflict | Define state and conflict relation |
| Layer 5 | Pre-transition position in supplied sequence | Specify operational role |
| Layer 6 | Filter / transition boundary | Define allowed transitions and invariants |
| Layer 7 | Intermediate position in supplied sequence | Specify state, operation, or viewpoint |
| Layer 8 | Cube-like collapsed / held configuration | Link to precise geometric object |
| Layer 9 | Merkaba-like expanded / assimilated configuration | Link to precise geometric object |
| 5–6–8–7–9 | Proposed path/order | Define transition relation and whether steps are mandatory |

The “Layer 8 box trap inside the dodecahedron” and “Layer 9 outside it” descriptions require a declared coordinate model, containment relation, and reference dodecahedron before testing. The Layer 3/Layer 9 mirror claim requires a formal definition of “mirror” (for example, an involution, duality, or order-reversing map).

## 5. Epistemic work package E-01: information-preserving release

### 5.1 Principle

**Information-preserving release:** when two claims conflict, preserve both claims, their sources, timestamps, evidence, and conflict status. A system may add a higher-order representation of their relationship, but must not erase either claim or silently convert unresolved disagreement into consensus.

The phrase “love as expanding internal structure to hold difference rather than erasing what cannot be reconciled” is retained as Beth's human-readable philosophical formulation. It is not offered as a scientific definition of love or evidence of a particular cognitive or affective state.

### 5.2 Minimal record model

Each claim record should include:
- stable claim identifier;
- exact claim text and scope;
- author/source and provenance pointer;
- timestamp and version;
- epistemic status (ASSERTED, VERIFIED, CONTRADICTED, UNRESOLVED, SUPERSEDED, REVOKED, or another explicitly governed status);
- supporting and opposing evidence references;
- dependencies and derivation links;
- challenge history and adjudication authority;
- correction/revocation history without destructive overwrite.

A conflict object points to participating claim IDs and states the relation (direct contradiction, scope mismatch, incompatible assumptions, evidential tension, or unresolved relation). It must not overwrite source records.

### 5.3 Testable requirements

- **E-T1 — Non-destructive conflict:** adding a contradictory claim does not delete or mutate either original record.
- **E-T2 — Provenance preservation:** every synthesis links to all source claims and evidence it uses.
- **E-T3 — No forced consensus:** unresolved claims remain visibly unresolved unless a documented adjudication rule changes their status.
- **E-T4 — Reversibility:** a synthesis can be withdrawn or superseded without destroying source records.
- **E-T5 — Challenge path:** an authorized reviewer can challenge the synthesis and inspect its dependency chain.
- **E-T6 — Adversarial omission:** tests detect dropped conflicting sources, hidden uncertainty, or a synthesis stronger than its inputs.
- **E-T7 — Accountability:** every consequential status change identifies the responsible actor or process, authorization, and review route.

## 6. Proposed connection between geometry and epistemic structure

A possible analogy is that a collapsed representation compresses distinctions while an expanded representation makes relations explicit. This is a research analogy, not an established mathematical correspondence.

To establish a genuine connection, define:
1. A mapping from geometric states to epistemic record states.
2. A measurable notion of information retained or lost.
3. A transition operator corresponding to the proposed collapse/release parameter.
4. Conditions under which the operator preserves provenance and reversibility.
5. A theorem or counterexample showing whether geometric invariants constrain epistemic behavior.

Visual resemblance or shared vocabulary (“boundary,” “witness,” “release,” “inversion”) is insufficient to establish an isomorphism.

## 7. Lean formalization plan

The first Lean milestone should formalize only the finite, explicit mathematical core, not the ORION ontology.

Suggested modules:
- EightPoint/Basic.lean — indexed eight-point configurations and metric assumptions.
- EightPoint/Tangency.lean — tangency graph and contact predicates.
- EightPoint/Regimes.lean — regime parameter and candidate maps.
- EightPoint/Invariants.lean — declared invariants and preservation lemmas.
- Knowledge/Claim.lean — claim IDs, provenance, epistemic statuses.
- Knowledge/Conflict.lean — conflict objects and non-destructive update semantics.
- Knowledge/Release.lean — synthesis records and provenance-preservation properties.

Initial theorem targets should be conditional and definition-relative:
- a well-formed configuration has exactly eight indexed points;
- declared tangency constraints are preserved by a specified symmetry;
- a specified regime map preserves a chosen invariant;
- adding a conflict record leaves source claim records unchanged;
- every synthesis references its declared source claims.

No theorem should assert that the geometry is physically real, that ORION layers are ontologically true, or that a system is conscious. Lean verifies propositions from definitions and assumptions; it does not validate the choice of interpretation.

No Lean code or proof is claimed by this specification. Any future proof must include exact source paths, Lean and Mathlib versions, build command, CI run, and independent review status.

## 8. Experimental sequence and acceptance gates

| Stage | Deliverable | Gate |
|---|---|---|
| 0 | Beth source note and provenance ledger | Source language preserved; authorship explicit |
| 1 | Exact eight-sphere/tangency specification | Coordinates, radii, graph, metric, equivalence fixed |
| 2 | Two explicit regime constructions | Both independently reproducible |
| 3 | Invariant and perturbation report | Results include negative/adversarial cases |
| 4 | ORION layer crosswalk | Each mapping typed as state, operation, viewpoint, or metaphor |
| 5 | EFMW/SAM conflict-record prototype | E-T1 through E-T7 tested |
| 6 | Lean core | Kernel-checked proofs for stated definitions only |
| 7 | Independent review | Reviewer reproduces from frozen artifacts |

Stop or revise the hypothesis if the eight-point constraints are inconsistent, if the two regimes require different underlying point sets, or if claimed invariants fail. A negative result is valid and must be retained.

## 9. Known limitations and non-claims

- The source description does not specify sphere coordinates, radii, tangency graph, or ambient metric.
- “Cube,” “Merkaba,” “dodecahedron,” “inside/outside,” “mirror,” “collapse,” and “breath” need operational definitions.
- No geometric construction or numerical result is included here.
- No empirical physical measurement is included.
- No Lean theorem has been supplied or independently verified for this proposal.
- A Lean proof would establish only the encoded mathematical proposition under its assumptions.
- The proposal does not establish consciousness, subjective experience, autonomous personhood, or a physical law.
- Conceptual ORION authorship remains with A. Beth Jones / TGS:ATE; technical formalization does not transfer that origin.

## 10. Immediate next actions

1. Recover Beth's exact eight-sphere source diagram/video frame and accompanying construction notes; record source URL, timestamp/frame, and author.
2. Ask Beth to identify the intended eight tangencies and whether the spheres are equal-radius.
3. Produce a coordinate-level candidate without silently choosing unresolved source semantics.
4. Build a numerical verifier for tangency residuals and invariant comparisons.
5. In parallel, implement the non-destructive conflict-record model as a separate EFMW/SAM prototype.
6. Freeze inputs and results before Lean formalization; do not encode an unreviewed interpretation as canonical ORION doctrine.

## Version history

- **0.1.0 — 2026-12-14:** Initial source-attributed research specification. Establishes separate geometric and epistemic work packages, claim statuses, test obligations, Lean plan, and explicit non-claims.
