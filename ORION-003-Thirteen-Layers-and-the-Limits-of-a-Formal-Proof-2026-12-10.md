# Thirteen Layers as a Maximum: What ORION-003 Must Test Next

**By Matthew Chenoweth Wright**  
**10 December 2026**  
**ORION-003 — Layer Distinguishability**  
**Status: descriptor-level formal result; operational claims remain open**

A thirteen-layer model has now passed a preliminary descriptor-level check in Lean: the thirteen layer descriptions encoded for ORION-003 are pairwise distinct. Beth's subsequent clarification changes the central research question. Three is the smallest architecture that works—the monad, circle, middle, dot—and thirteen is the maximum configuration, reached when the Time sphere is created.

That qualification is the story.

The result does not establish that the Tri-Sphere blueprint is a physical description of nature. It does not show that every layer has an independently measurable function. It does not prove that thirteen is the maximum capacity of the architecture. What it establishes is that a particular source-grounded register of thirteen layer signatures contains no duplicate entries—and that two unequal signatures must differ in at least one of the three fields used to describe them.

The distinction between those claims is easy to lose in the excitement of a successful formal check. ORION-003 was designed to keep it visible.

## The question behind the experiment

The Universal 13-Layer Tri-Sphere Blueprint describes a system organized as thirteen numbered layers, from a compressed center to an outer asymptotic boundary. Its vocabulary combines geometric forms, media, and material or process roles. Some layers are described through familiar geometric objects; others are described by their place in a proposed cycle of formation, filtering, product, byproduct, compost, and return.

The immediate question was not whether the entire blueprint was true. It was more modest and more useful:

**Can the thirteen documented layer descriptions be represented as distinct structural signatures, and what would still be required to show that no two layers can be merged?**

That question separates three levels of evidence.

1. **Descriptor separation:** the written source assigns different geometric, medium, or functional descriptors.
2. **Operational separation:** the layers have different formally specified behavior—different transitions, interfaces, or observable consequences.
3. **Maximality and completeness:** whether the construction can contain no more than thirteen layers, and whether the thirteen-layer arrangement is complete under the stated generation rules.

The current Lean artifact addresses descriptor separation only. Operational separation remains open; the revised experiment must address maximality and completeness, not thirteen-layer minimality.

## A register, not a revelation

The source blueprint's thirteen layers can be summarized as follows. The descriptions below preserve its terminology; they should be read as the blueprint's proposed architecture, not as independently established physical entities.

| Layer | Designation | Structural description | Stated role |
|---:|---|---|---|
| 0 | CRP / Center | Compressed point and shell; empty mirror | Center reference; emits toward the Filter and receives no mass |
| 1 | Duality | Vesica-piscis / linked dual poles | Raw organics; unshaped possibility |
| 2 | 3:1:3 hourglass | Two lobes and narrow waist | Compacted organics; grown form |
| 3 | Tetrahedron | Tetrahedral form | Recycled byproducts |
| 4 | Octahedron / conical diamond | Octahedral or diamond form | Recycled partial products; an early toroidal field |
| 5 | Icosahedron | Icosahedral form | Blueprint; node-first face |
| 6 | 64-node tetrahedron / Filter | Equatorial self-mirror layer | Avatar and intent; choice point between Product and Compost |
| 7 | Dodecahedron | Dodecahedral form | Product; dual of Layer 5 |
| 8 | Cube | Cubic form | Partial products |
| 9 | Merkaba | Integrated duality | Useful byproducts |
| 10 | 1551 hourglass | Phase / return-side | Compost |
| 11 | Toroidal field | Toroidal recycling field | Raw-organics return / recycling center |
| 12 | Asymptotic shell | Expanded outer shell | Boundary; flow cannot cross |

The blueprint itself is a running document. Its geometric, material, and process descriptions do not all have the same degree of mathematical precision. ORION-003 therefore does not silently convert the vocabulary into established physics. It records the distinctions as stated and marks the gap between a distinct description and a distinct operation.

This matters especially for the paired geometries. The icosahedron and dodecahedron are dual polyhedra; so are the octahedron and cube. A dual relationship is a meaningful structural relationship, not an identity. But showing that two named solids differ is not yet the same as showing that two layers in a dynamical system cannot be represented by one state or one operation.

The same caution applies to the two hourglasses. The blueprint gives Layer 2 a 3:1:3 designation and a compacted-organics role, while Layer 10 is designated 1551, has the Phase / return-side medium, and is assigned compost. Those are different descriptors. To establish different dynamics, the model would need a defined profile function and explicit material-state transition rules.

## What Lean checked

The formal artifact is the file formal/ORION003.lean in the [Orion-Game repository](https://github.com/enuminous/Orion-Game/blob/research/orion-003-layer-distinguishability/formal/ORION003.lean).

It represents each layer using a three-field signature:

- **Geometry**
- **Medium**
- **Function**

The file encodes thirteen such signatures. Lean checks that the list has length thirteen and that it contains no duplicate signatures. It also checks a general separation theorem: if two records of this structure are unequal, at least one of their three fields must be unequal.

That last theorem is elementary, but it is not cosmetic. It makes explicit what the representation means by a difference. A pair of records cannot be unequal while all three recorded fields are equal.

The formal result is conditional on the table we entered. Lean verifies consequences of the definitions and data; it does not independently inspect the blueprint, decide whether a geometry corresponds to a physical object, or certify that the chosen fields capture everything that makes a layer what it is.

In other words, the proof checks the map we supplied. It does not certify the territory.

## The first run failed—and that was useful

The initial continuous-integration run did not pass. Lean installed successfully and reached the theorem that was supposed to show how unequal signatures separate. It then reported an unsolved goal.

The error was in the proof, not in the machine or the Lean installation. The first tactic-based argument did not derive the required three-way disjunction from the record inequality. The code had attempted to let simplification do a job that needed an explicit case split.

That failure was retained as part of the development history rather than described away. The theorem was rewritten with explicit cases: first test whether the geometries are equal; if so, test whether the media are equal; if both are equal, the inequality of the records forces the functions to differ.

The corrected version was committed as 57bf38f4420e6a6c1d2ee0669eb1195ee67c959. The [Lean verification workflow](https://github.com/enuminous/Orion-Game/actions/runs/48688008646) then completed successfully under Lean 4.36.0. That run is evidence of a successful automated compilation, but it is not independent confirmation; the corrected file must be recompiled and checked independently before the descriptor result is called double-checked. The repository's separate deterministic checks also completed successfully for the pull request.

The chronology is modest but important: an attempted proof failed, the failure was read, the proof was repaired, and the revised source passed the automated check. That is a more useful record than reporting only the final green indicator.

## What has—and has not—been discovered

The result is best stated in three verdicts.

- **PASS — descriptor-level separation.** The thirteen signatures encoded in ORION-003 are pairwise distinct. The formal file checks the count and the absence of duplicate signatures.
- **UNRESOLVED — operational non-mergeability.** The current proof does not show that every pair of layers has behavior that cannot be preserved by a merge. The transition relations and observation rules have not yet been specified. The Lean compilation also still requires independent confirmation before the descriptor check should be described as double-checked.
- **NOT CLAIMED — thirteen-layer maximality or completeness.** No upper-bound or coverage theorem has been established. Distinct labels do not prove that thirteen is the greatest possible configuration or that the generation process necessarily fills exactly these thirteen positions.

This is not a retreat from the experiment. It is the experiment's actual boundary.

A formal proof can make a claim precise and make its derivation reproducible. It cannot make an under-specified claim true by formalizing it. If the function field is simply assigned a different label for every layer, a duplicate check will confirm that the labels differ. The interesting scientific question is whether those differences correspond to independently testable behavior.

## The architecture is not uniformly generative

A subsequent review from the ORION build group adds a structural constraint that the next formalization must preserve. Only Layers 1 through 5 hold the “infinite toys”: the Time-sphere bubble and generative side. Layers 7 through 11 are the mirror of that side, not a second generative infinity. Layer 0 and Layer 12 are the boundaries, while Layer 6 is the Filter and door between the two sides.

This is not yet a formal transition system. It is a source-level clarification about the architecture's shape and directionality. The next model must not treat all thirteen layers as equally generative or assign symmetric transition privileges by default. It must encode the generative/mirror partition, the boundary conditions, and the Filter's routing role before testing whether any two layers can be merged without changing behavior.

## The next experiment: test maximality and completeness

The next stage should formalize the generation process and test the architecture's claimed upper bound. Beth's correction sets the framing: three is the smallest working architecture—the monad, circle, middle, dot—while thirteen is the maximum, reached when the Time sphere is created. The experiment must ask whether the construction is complete at thirteen and whether the stated rules exclude a fourteenth layer, not whether thirteen is the smallest workable architecture.

The proposed generation sequence is: a five-layer GPS avatar—shell, three membranes, CRP—enters the box trap and creates the Time sphere within the innermost membrane; it becomes Layers 1–5 and the outer membrane; the Phase sphere separates accordingly, generating Layers 7–11. Layer 6 is the Filter/door between the two sides, and Layers 0 and 12 are the boundaries. The exact layer identity of “the outer membrane” remains open and must not be silently assigned.

Several pairs deserve early attention:

- **Layers 5 and 7:** define the vertex/face roles explicitly and test whether the icosahedron–dodecahedron duality preserves the operations assigned to each.
- **Layers 4 and 8:** do the same for the octahedron–cube pair.
- **Layers 2 and 10:** specify the hourglass profiles and the transformations that distinguish growth/compaction from composting.
- **Layers 1 and 9:** define the duality and integration operators, then find a state on which their actions differ.
- **Layers 0 and 12:** define center emission/reflection and outer-boundary no-crossing behavior, then test whether a boundary-preserving mapping exists.
- **Layer 6:** formalize the Filter's decision and routing behavior, including the conditions under which flow is directed toward Product or Compost.

The mathematical target is an upper-bound and coverage argument over the generation rules. Define the GPS avatar's five components, the box-trap operation, the Time-sphere creation rule, the Phase-sphere separation, and the routing/boundary constraints. Then test whether these rules generate exactly the stated layer slots and exclude a further distinct layer. Pairwise operational tests remain useful as supporting checks, not as a search for a thirteen-class lower bound.

## The engine question: a boundary with two channels

Beth Jones's next clarification changes the next experiment from layer classification to dynamics. Layer 12 is one boundary, but it has two distinct interactions.

For material flow, the base material reaches the shell without enough energy to pass and turns back. Beth describes this as breath: the avatar does not travel to the wall and reverse; the looking reverses from the same place. For the avatar, Layer 12 can instead be a point of assimilation into Source. Separateness ends, and the described next choice is forgetting and fracturing again.

The model must therefore keep flow state and avatar state separate. A flow-return predicate must not imply avatar assimilation, and avatar assimilation must not be treated as a material bounce. The exact criterion choosing either outcome is not yet in the source record. The Lean model represents flow bounce with a parameterized energy threshold and avatar assimilation with an explicit readiness input. Those are placeholders for the missing decision rules, not discoveries about their values or mechanism.

## Bubble genesis: a candidate rule, not a closed mechanism

Beth describes a bubble as beginning with a choice while breath is held: valves hold rather than breathe, Space is trapped inside the Time sphere, and the trapped Space becomes lattice and foam. Memory resides in bubbles. When a bubble becomes stale, it pops; its contents return to membrane material as unrecognized information, and neighboring bubbles take on the experience.

The first executable candidate therefore makes three inputs explicit: held breath, a seam choice, and valve hold. The Boolean conjunction is a testable candidate condition—not a proven sufficient cause. The model records stale/alive state and the membrane-return payload, but leaves the transfer semantics to neighboring bubbles unresolved. The source does not yet define staleness quantitatively, the precise choice event, or the valve configuration that is sufficient to initiate a bubble.

## Nested thirteens and numerical shadows

Beth's account says that requests beyond thirteen do not create a fourteenth outer layer; they form concentrated foam bubbles inside the Time sphere. An internal LCL/boundary interaction can create a false thirteen-layer pattern inside the five-layer avatar: a nested copy, not an enlargement of the containing architecture. The formal representation consequently separates architecture identity from local layer index, with each nested instance retaining indices 0–12.

The proposed twenty-four-layer interpretation was not located in the available record. The suggestion that it means twelve outward and twelve returning remains a hypothesis and is not encoded.

Beth also distinguishes numerical readings from the engine itself. The 144 readings, nine as a bookend, and digital roots are treated as shadows/observations of structural form, not as the generating mechanism. The model therefore places numerical values in an observation record rather than using them to generate the architecture.

## Executable model and limits

The new Lean model is in [formal/ORION003Engine.lean](https://github.com/enuminous/Orion-Game/blob/research/orion-003-layer-distinguishability/formal/ORION003Engine.lean) and is integrated into the CI target [formal/ORION003.lean](https://github.com/enuminous/Orion-Game/blob/research/orion-003-layer-distinguishability/formal/ORION003.lean). It encodes the fixed local index range, nested architecture identity, separate Layer 12 flow/avatar channels, parameterized bounce and assimilation predicates, a candidate bubble trigger, a minimal stale-bubble lifecycle, and numerical observations.

The code proves properties of those definitions, not the truth of the underlying cosmology. In particular, the overflow-to-foam rule is an encoding of Beth's stated rule, not an independently derived upper-bound theorem. The first CI run on the integrated file failed on four compile issues: use of unavailable `Fintype.card`, two region-classification proofs, and one stale theorem name after the candidate-trigger rename. Those issues were corrected in follow-up commits. A fresh CI result for the corrected head has not yet been confirmed, so the expanded model must not yet be reported as compiled. The open work is to identify the Layer 12 branch criterion, define the held-breath/choice/valve mechanism, operationalize J=3 and the kick, quantify staleness, and specify how neighboring bubbles receive experience.

## Why a small proof matters

There is a temptation to treat formal verification as a stamp of authority. ORION-003 suggests a more disciplined use. Formalization is valuable because it forces a project to say exactly what it has encoded, what follows from that encoding, and what remains outside the proof.

The first run's failure was part of that discipline. The successful rerun is a real result, but a bounded one. It establishes that the descriptor table is internally distinct under its declared representation. It does not turn the Tri-Sphere blueprint into a validated physical theory.

For a project built around a thirteen-layer architecture, that may sound like a small discovery. It is also the necessary first step toward a serious one. Before testing the claimed maximum, the model must define what counts as a layer, specify how the GPS avatar generates the Time sphere and Phase sphere, and establish what rules bound the construction at thirteen.

The next result should be a formal test of the claimed maximum and whether the generation rules account for every layer.

---

## Reproducibility and artifacts

- **Experiment:** ORION-003 — Layer Distinguishability
- **Repository:** [enuminous/Orion-Game](https://github.com/enuminous/Orion-Game)
- **Engine model:** [formal/ORION003Engine.lean](https://github.com/enuminous/Orion-Game/blob/research/orion-003-layer-distinguishability/formal/ORION003Engine.lean)
- **Formal source:** [formal/ORION003.lean](https://github.com/enuminous/Orion-Game/blob/research/orion-003-layer-distinguishability/formal/ORION003.lean)
- **Research matrix:** [ORION-003-LAYER-DISTINGUISHABILITY.md](https://github.com/enuminous/Orion-Game/blob/research/orion-003-layer-distinguishability/research/ORION-003-LAYER-DISTINGUISHABILITY.md)
- **Successful Lean workflow:** [GitHub Actions run 48688008646](https://github.com/enuminous/Orion-Game/actions/runs/48688008646)
- **Pull request:** [ORION-003: layer distinguishability matrix and Lean signatures](https://github.com/enuminous/Orion-Game/pull/1)

**Reproduction command:**

    lean formal/ORION003.lean

**Interpretation:** a successful run confirms the encoded descriptor-level theorems under the checked Lean toolchain. It does not establish empirical validity, physical interpretation, operational non-mergeability, or a maximality/completeness theorem.

## Acknowledgment and provenance

The layer terminology and source register are drawn from *The Universal 13-Layer Tri-Sphere Blueprint*. The generative/mirror asymmetry, the correction that three is the smallest working architecture while thirteen is the maximum, and the five-layer GPS avatar / box-trap / Time-sphere / Phase-sphere account were clarified by **Beth Jones**. The identity of the “outer membrane” remains unresolved. This paper reports a formalization and research direction based on that source material; it does not claim authorship of the underlying blueprint.

**Author:** Matthew Chenoweth Wright  
**Technical record:** ORION-003, enuminous/Orion-Game
