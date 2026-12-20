# ORION Framework 1.0
## Distributed Focality, Representation, and Information-Preserving Continuation

**Version:** 1.0.0  
**Date:** 20 December 2026  
**Framework status:** Architectural specification and research synthesis; not a validated physical theory  
**Conceptual origin:** A. Beth Jones / TGS:ATE / ORION  
**Mathematical formalization, technical investigations, and implementation work recorded here:** Matthew Chenoweth Wright / Monolithic LLC / EFMW, with AI assistance where applicable

> **Closure statement:** ORION is complete as a defined framework at this version. Its originating architecture, governing distinctions, bounded mathematical results, evidence boundaries, and continuation rules are recorded here. Its open geometric, physical, empirical, and implementation questions remain open research. Framework closure is not a claim that every proposed interpretation has been proved.

---

## 1. Purpose and scope

ORION is a layered architecture for learning, creativity, community, governance, and interactive development. Its central design concern is how a system can maintain identity and meaningful coordination through change without converting a local point of reference into universal authority.

This specification consolidates the framework's principal concepts and the bounded mathematical and computational work that has been developed around selected questions. It is intended to let a new reader distinguish:

1. the source architecture and its originating vocabulary;
2. formal mathematical translations of selected concepts;
3. finite computational surrogates and their results;
4. prototypes and software demonstrations;
5. interpretive or physical hypotheses that remain unestablished.

It does not claim that ORION's thirteen-layer architecture is a physical description of the universe, that the proposed geometric mappings have been realized, or that the framework establishes consciousness, personhood, or a new physical law.

## 2. Governing principle: distributed focality

**Distributed focality** is the framework's organizing principle: a system may use local centres, reference points, observers, and coordination mechanisms without granting any one of them intrinsic sovereignty over the whole.

A centre is a relation or function within a specified system. It is not, merely by being a centre, the owner of the system, the source of every valid perspective, or the final authority over every participant.

The principle is expressed in four distinctions:

- **Coordination is not sovereignty.** A component may coordinate a process without owning or unilaterally controlling it.
- **Capability is not authority.** The ability to perform an action does not establish permission to perform it.
- **Recognition is not ownership.** Identifying a participant, state, or relation does not confer rights over it.
- **Representation is not the represented system.** A useful map, model, interface, or encoding can omit distinctions present in its source.

These are architectural and governance principles. They become formal requirements only after a particular system defines its actors, states, permissions, observations, and transition rules.

## 3. Architectural vocabulary

The following terms are retained as ORION source vocabulary. Their use here records the architecture; it does not assert that every term has a unique mathematical or physical realization.

| Term | Framework use | Boundary |
|---|---|---|
| Source | Origin/reference in the source architecture | Not identified with a coordinate origin or physical boundary condition |
| CRP | Central reference point in the TriSphere account | A source-defined architectural term; not independently measured |
| Shell | Outer boundary/reference region in the architecture | Exact geometry remains source-dependent |
| Layer 0 / Layer 12 | Mirrored endpoints in the thirteen-layer account | Mirror relation requires an explicit mathematical map before theorem claims |
| Filter | Layer 5-layer transition/decision architecture | Not assumed to be an independently operated physical gate |
| Standing | Observer's specified position or state in a formal model | Not a claim about consciousness or subjective experience |
| Recognition | Additional information that distinguishes states collapsed by a representation | Must be operationally specified in each model |
| Return | A directed transition toward the CRP in the source convention | Does not by itself imply recurrence, convergence, or stability |
| Tri-torus | One membrane structure in the Row 298 interpretation | Not three separately assigned tori; physical realization unestablished |

### 3.1 Thirteen-layer architecture

The thirteen-layer structure, its midpoint Filter, mirrored endpoints, and associated geometric interpretations originate in the ORION/TriSphere architecture attributed to A. Beth Jones / TGS:ATE. This framework records that architecture without inventing missing coordinates, metrics, incidence relations, or layer-to-layer maps.

Where a formal model uses a layer index, it must state whether the index denotes a state, operation, viewpoint, representation, or metaphor. Those categories must not be silently interchanged.

### 3.2 Row 298 directional convention

The current source-attributed convention is:

- **Inhale:** shell-ward movement, outward from the CRP through the layers toward Layer 12.
- **Exhale:** CRP-ward movement, inward from the shell through the lattice toward Layer 0 / the CRP.

The labels are destination/direction based, not inferred from a static shape's appearance. Shape-state labels such as “diamond-inhale” and “hourglass-exhale” remain distinct from movement directions. Historical conflicting labels may be retained in dated records but must be marked as superseded when they describe flow.

The tri-torus is described as one membrane; I AM, I DO, and I THINK are aspects of the same I, held equally around the CRP. The five-layer GPS filter is an interpretive decision-shape between monad smoothness and the thirteen-layer compression/fracture architecture, not an independently operated gate.

**Status:** interpretive architecture, not established physical cosmology, measured dynamics, or a theorem. See [Row 298 source record](../orion-row-298/ROW-298-DIRECTIONAL-BREATH-CONVENTION.md).

## 4. Five framework invariants

The following are normative design invariants for systems that claim conformance with this framework. They are not asserted as theorems about all systems.

### I-1 — Identity continuity

A participant, claim, artifact, or system state must have a stable identity or an explicitly recorded identity transition. Merging, splitting, replacement, and re-identification must not silently erase provenance.

### I-2 — Standing is explicit

A decision or observation must identify the standing from which it is made: relevant actor, role, scope, available information, and applicable authority. A local view must not be presented as a view from nowhere.

### I-3 — Authority is bounded and attributable

Every consequential action must be authorized within an explicit scope. Capability alone does not grant permission. The record must identify the authorizing rule or actor, the action, its target, and the applicable challenge or reversal route.

### I-4 — Provenance survives transformation

A derived claim, summary, representation, or state must retain links to the sources and transformations on which it depends. Corrections may supersede prior records but must not destructively rewrite the historical record.

### I-5 — Difference is not silently erased

Conflicting or non-equivalent claims must remain distinguishable until an explicit adjudication rule resolves them. A synthesis may represent their relationship, but it must not manufacture consensus by dropping a source or hiding uncertainty.

## 5. Formal translation: representation and recognition

This section records bounded mathematical results already developed in ORION-MMP-002. They are standard finite mathematical statements applied to ORION-motivated questions; they do not establish the physical Filter geometry.

### 5.1 Fiber criterion

Let X be a nonempty finite state space, R: X → Y a representation, and f: X → Z a target, with I = R(X). For y in I, define T_y = { f(x) : R(x) = y }.

A unique function g: I → Z satisfying f = g ∘ R exists if and only if every fiber has exactly one target value: |T_y| = 1 for every y in I.

**Meaning:** a representation supports exact recovery of a target precisely when it does not identify two states that have different target values.

### 5.2 Minimum supplementary recognition alphabet

If an additional label L: X → K is permitted, with an unrestricted decoder D satisfying D(R(x), L(x)) = f(x), the minimum possible size of K is:

m = max over y in I of |T_y|.

This is a finite exact-recovery result under the stated unrestricted-label assumptions. It is not a claim that real-world recognition is cost-free: acquiring, transmitting, trusting, and authorizing supplementary information may itself be costly or constrained.

### 5.3 Structured continuation

A continuation defined on a representation descends to a well-defined target evolution precisely when the next-state target is constant on the representation's fibers. This gives a formal obligation for any system that claims to continue a process after compressing or abstracting its state.

### 5.4 Observer-stabilizer criterion

For a group G acting on finite observer states S and candidate configurations M, an equivariant deterministic selection F: S → M exists if and only if, for one representative of each G-orbit in S, the stabilizer of that observer state fixes at least one admissible configuration.

This distinguishes existence from uniqueness. A symmetry-compatible choice may exist without being uniquely determined.

### 5.5 Fivefold icosahedral obstruction

For the proposed construction using the six antipodal axes of a regular icosahedron and a perfect matching into three unordered pairs, an order-five rotation fixes one axis and cycles the other five. The fixed axis would need a partner fixed by the rotation, but none of the other five axes is fixed. Therefore no such matching is invariant under that order-five action; in particular, the unmarked icosahedron does not select a unique invariant pairing under its full rotational symmetry.

The result concerns this specified antipodal-pairing construction. It does not rule out every possible 64-state realization of ORION, retaining a set of candidate matchings, or introducing additional observer/recognition data.

**Evidence status:** analytical arguments in ORION-MMP-002; not yet Lean-certified or independently peer-reviewed.

## 6. Finite computational bridge: ORION-SD-002

The SD-002 audit tests a bounded translation between six binary coordinates and three four-state cyclic coordinates.

Let B = {0,1}^6 and V = (Z/4Z)^3. For a fixed ordered grouping of the six binary coordinates into three pairs, use the Gray encoding:

- 0 ↦ 00
- 1 ↦ 01
- 2 ↦ 11
- 3 ↦ 10

Concatenating the three two-bit Gray blocks defines a bijection between V and B. Consecutive values in each four-cycle differ in one bit, so the mapping is a graph isomorphism between C4 □ C4 □ C4 and Q6.

The recorded exhaustive checks report:
- 64/64 round-trip checks in each direction;
- 192/192 cyclic edges mapped to hypercube edges under Gray encoding;
- 2,016/2,016 unordered-pair adjacency/non-adjacency agreements;
- ordinary two-bit binary encoding fails the designated cyclic adjacency test;
- 15 unordered matchings of six axes, in symmetry orbits of sizes five and ten;
- no matching invariant under the full tested icosahedral action;
- the tested equal-weight tetrahedral barycentric embedding collapses 64 ordered states to 20 spatial locations.

These are finite combinatorial and computational results for the specified surrogate definitions. They do not derive a unique spatial tetrahedral Filter, establish physical valves, or validate physical claims in the blueprint. The source audit records that the transition graph and spatial realization require further specification.

**Evidence status:** finite tests reported as executed and locally replayed in SD-002; independent review pending. No Lean proof is claimed.

## 7. Information-preserving continuation and governance

The epistemic design principle is:

> When claims or perspectives conflict, preserve their provenance and unresolved status while adding structure that represents their relationship, rather than deleting or silently reconciling one side.

A conforming record system should preserve, at minimum:

- stable claim or artifact identifier;
- exact content and scope;
- author/source and provenance pointer;
- timestamp and version;
- epistemic status;
- supporting and opposing evidence;
- dependencies and derivation links;
- challenge and adjudication history;
- correction, supersession, and revocation history.

A conflict object should point to the participating records and identify the relation: direct contradiction, scope mismatch, incompatible assumptions, evidential tension, or unresolved relation.

### 7.1 Required system tests

- **Non-destructive conflict:** adding a contradictory claim does not delete or mutate either source record.
- **Provenance preservation:** every synthesis links to all source claims and evidence used.
- **No forced consensus:** unresolved claims remain visibly unresolved absent a documented adjudication.
- **Reversibility:** a synthesis can be withdrawn or superseded without destroying its sources.
- **Challenge route:** an authorized reviewer can inspect and challenge the synthesis and its dependency chain.
- **Adversarial omission:** tests detect dropped sources, hidden uncertainty, or conclusions stronger than their inputs.
- **Accountability:** consequential status changes identify the responsible actor/process, authorization, and review route.

These requirements align with the information-preserving principle in ORION–EFMW-001 and the wider EFMW/SAM epistemic design. The proposed eight-point geometric construction in ORION–EFMW-001 remains a separate, unverified research track; it is not needed to adopt or test the record-preservation principle.

## 8. Implementation and demonstration contract

A software implementation may claim ORION-framework conformance only for the requirements it actually demonstrates. A visual resemblance to the source geometry is not sufficient.

A minimal demonstration should expose:

1. multiple participants or observers with distinct standing;
2. a shared state or object with traceable identity;
3. bounded capabilities and explicit authorization for consequential actions;
4. at least one representation that intentionally omits a distinction;
5. supplementary recognition data that restores the target distinction;
6. a conflict record that preserves both source claims;
7. a reversible synthesis or continuation with complete provenance;
8. an audit view showing who authorized what, under which rule, and how to challenge or reverse it.

The standalone ORION Field Atlas is an independent spatial/temporal prototype inspired by the TGS:ATE platform. It is not the canonical hosted ORION platform, does not implement a production multi-user service, and does not validate the source geometry. The wider ORION project archive and game prototype are separate implementation surfaces and should be assessed against their own declared scope.

A production claim additionally requires a frozen specification, automated tests, access-control review, failure-path tests, reproducible build instructions, and independent review. No production readiness or security certification is implied by this framework document.

## 9. Evidence and status ledger

| Claim / artifact | Status at Framework 1.0 | What the status means |
|---|---|---|
| ORION/TriSphere thirteen-layer architecture | SOURCE-ATTRIBUTED | Recorded source architecture; not a verified physical model |
| Row 298 directional convention | SOURCE-ATTRIBUTED / INTERPRETIVE | Current naming convention recorded; not physical law |
| MMP-002 fiber, recognition, continuation and stabilizer results | ANALYTICAL, ASSUMPTION-BOUNDED | Arguments in the research note; Lean certification and independent review remain outstanding |
| Fivefold matching obstruction | ANALYTICAL, ASSUMPTION-BOUNDED | Applies to the specified six-axis perfect-matching construction |
| SD-002 Gray-code graph isomorphism | FINITE RESULT | Exact result for the stated encoding and graph definitions |
| SD-002 exhaustive tests and graph counts | COMPUTATIONALLY REPORTED | Executed/replayed according to report; independent review pending |
| Unique spatial realization of Layer 6 Filter | UNRESOLVED | No unique geometry derived |
| Eight-point witness boundary / cube–Merkaba realization | PROPOSED / UNVERIFIED | Exact coordinates, tangencies, invariants and constructions absent |
| UNITY-001 correspondence to ORION | STRUCTURAL ANALOGY ONLY | No physical identification or validation |
| Field Atlas | PROTOTYPE | Independent local simulation; not canonical hosted platform |
| Physical cosmology, consciousness, or new physical law | NOT ESTABLISHED | No evidence or theorem in this framework establishes these claims |

Statuses must be updated only through an evidence-bearing, versioned change. A source assertion is not promoted to a theorem by repetition. A successful finite surrogate is not promoted to physical validation by visual similarity. A failed or inconclusive test remains in the record.

## 10. Open research frontier

Framework 1.0 is closed as a specification, but the following research questions remain open:

1. **Exact source geometry:** obtain and freeze source diagrams, coordinates, tangency relations, metrics, and definitions for proposed geometric constructions.
2. **Filter realization:** specify the Layer 5-to-Layer 6 transition graph and spatial realization independently of state-count matching.
3. **Lean formalization:** formalize the finite matching obstruction, fiber criterion, minimum recognition alphabet, and continuation descent under pinned toolchain and dependency versions.
4. **Independent review:** have reviewers reproduce the mathematical arguments and computational artifacts from frozen inputs.
5. **Eight-point construction:** construct or refute the specified sphere/tangency model; retain negative results.
6. **Information-preserving prototype:** implement and adversarially test the conflict-record and reversible-synthesis requirements independently of the geometric hypothesis.
7. **Distributed focality demonstration:** test bounded delegation, observer-relative selection, and non-monopolization in a multi-actor executable model.
8. **Production platform:** distinguish local prototype behavior from hosted, multi-user, persistent, secure platform behavior and validate each separately.

No one of these open questions is required to pretend that the framework specification is unfinished. They are the next research programme, not missing prose in version 1.0.

## 11. Closure and change control

ORION Framework 1.0 is considered closed when this specification, its source links, and its status distinctions are published as a stable versioned record. The closure does not freeze the wider research programme or prohibit correction.

Future changes must:
- retain the previous version and explain the reason for change;
- identify whether the change is source clarification, definition, theorem, computation, implementation, or interpretation;
- preserve the attribution of originating concepts;
- state evidence and assumptions;
- record regressions, failures, and superseded claims;
- avoid promoting interpretive claims to mathematical or physical results without the corresponding evidence.

A new result should normally enter as a dated addendum or versioned research artifact. Core definitions should change only when a documented contradiction, source correction, or independently justified improvement requires it.

### Final declaration

**ORION is complete as a defined framework and remains open as a field of investigation.**

Its centre is a reference, not a sovereign. Its representations are tools, not replacements for what they represent. Its continuity depends on preserving identity, provenance, and the possibility of challenge through change.

A system can have a centre without making that centre sovereign.

---

## References and source records

1. A. Beth Jones / TGS:ATE / ORION, *The 13-Layer Tri-Sphere: Equations for a Closed Loop*, [live blueprint](https://tri-sphere-text.abethjones.workers.dev/). Mutable source; originating architecture and terminology.
2. A. Beth Jones / TGS:ATE, [The Epistemic Architecture of Millennium Mathematics](https://www.tgsate.com/cosmic-sandbox-master-summary/cst-volume-i-macro-system-rulebook/the-epistemic-architecture-of-millenium-mathematics). Source of the Representation Trap and Option C conceptual approach.
3. Monolithic LLC / EFMW, [ORION-MMP-002: Representation, Recognition, and Symmetry](../../ORION-MMP-002-Representation-Recognition-and-Symmetry-2026-12-02.md), 2 December 2026.
4. Monolithic LLC / EFMW, [ORION-SD-002: Binary–Quaternary Valve Equivalence and the Icosahedral Pairing Obstruction](../../ORION-SD-002-Binary-Quaternary-Valve-Equivalence-2026-12-02.md), 2 December 2026.
5. Monolithic LLC / EFMW, [ORION–EFMW-001: Eight-Point Witness Boundary and Information-Preserving Release](../../research/ORION-EFMW-001-Eight-Point-Witness-Boundary-and-Information-Preserving-Release-2026-12-14.md), 14 December 2026. Proposal; not formally verified or empirically validated.
6. Monolithic LLC / EFMW, [Row 298 directional breath convention](../orion-row-298/ROW-298-DIRECTIONAL-BREATH-CONVENTION.md), 20 December 2026. Interpretive architecture.
7. Monolithic LLC / EFMW, [UNITY–ORION Field Structural Bridge](../unity-001/UNITY-ORION-FIELD-STRUCTURAL-BRIDGE-2026-12-15.md), 15 December 2026. Structural analogy only; no physical identification.
8. [ORION Field Atlas](https://github.com/enuminous/Orion). Independent local prototype and its stated scope.
9. [The ORION Project archive](https://github.com/enuminous/The-ORION-Project). Preserved archive snapshot, with later addenda explicitly dated.

**Attribution:** The originating ORION/TriSphere architecture and conceptual research direction are credited to A. Beth Jones / TGS:ATE. The mathematical expositions, finite computational audits, EFMW formalization, and implementation work identified as such are credited to Matthew Chenoweth Wright / Monolithic LLC / EFMW. This document does not assert a legal transfer of intellectual property, an undocumented partnership agreement, or Beth's authorship, review, or endorsement of downstream mathematical manuscripts.
