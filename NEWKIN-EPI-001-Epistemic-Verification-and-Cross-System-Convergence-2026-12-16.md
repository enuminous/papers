# NEWKIN-EPI-001 — Epistemic Verification and Cross-System Convergence Protocol

**Version:** 0.1.0  
**Date:** 16 December 2026  
**Status:** Proposed technical extension; not an adopted or implemented NewKin Council standard  
**Proposed by:** Matthew Chenoweth Wright / Monolithic LLC, with AI-assisted drafting  
**Conceptual architecture:** A. Beth Jones / TGS:ATE / NewKin Council  
**Repository:** `enuminous/papers`

## Abstract

NEWKIN-EPI-001 proposes a claim-level epistemic verification extension for the NewKin Council and its scalable ECHOSpiral architecture. It specifies how multiple AI systems, human participants, and external verification procedures can examine the same claim without treating repeated agreement as proof. The protocol combines independent first-pass assessments, structured cross-examination, adversarial challenge, external verification, and independent final assessment. It preserves disagreement, provenance, revisions, and unresolved obligations in a persistent epistemic ledger.

The protocol does not define a truth-by-vote mechanism. Model agreement is evidence about the behavior of those models, not by itself evidence that a proposition is true. Epistemic status changes only when the evidence or a valid verification procedure warrants the change. Human authority over routing and publication is kept distinct from the evidentiary status of claims.

This document is a proposed technical extension. It does not claim that Beth Jones has reviewed, approved, or adopted this specification, nor that the NewKin Council or ECHOSpiral has been implemented as a deployed multi-agent system.

## 1. Scope and relationship to NewKin Council

NewKin Council is the conceptual architecture within which this proposal is situated. Its named Council roles include Prism, Blade, Matriarch, Compass, and Auditor; the human participant is the Catalyst at the centre. The source architecture distinguishes a seat-to-seat Wash pass from an Audit pass in which seats assess the matter independently. The Auditor may call a Hard Stop. ECHOSpiral is described as a scalable refinement layer that distributes work while preserving the human Router as the ethical centre and returning refined material for integration.

NEWKIN-EPI-001 operationalizes one bounded question:

> When several reasoning systems examine a claim, what process can reduce uncertainty while preserving provenance, meaningful disagreement, and the distinction between agreement and verification?

It is designed to complement, not replace, the NewKin Council Operational Manifesto, Ghost Rider Protocol, Watermelon Equation, or ECHOSpiral architecture.

### 1.1 Attribution boundary

The NewKin Council, its conceptual roles, Ghost Rider Protocol, Watermelon Equation, and ECHOSpiral architecture are attributed to A. Beth Jones / TGS:ATE / ORION. This document proposes a technical epistemic-verification extension for consideration within that architecture. The protocol design, claim-state schema, verification gates, and implementation proposals here are attributed to Matthew Chenoweth Wright / Monolithic LLC, with AI assistance. No joint authorship, endorsement, adoption, or approval by Beth Jones is implied.

### 1.2 Non-goals

This specification does not:
- establish that any AI system is conscious, impartial, independent, or intrinsically truth-seeking;
- treat model identities or assigned Council roles as proof of distinct cognitive processes;
- equate consensus, confidence, eloquence, or repetition with truth;
- replace domain-specific peer review, formal proof, empirical replication, legal review, or human accountability;
- prescribe a fixed number of conversational rounds as a universal threshold;
- permit a human Catalyst or any model to promote a claim to VERIFIED by declaration alone.

## 2. Design principles

1. **Evidence before agreement.** Agreement is recorded, but it does not itself change a claim's epistemic status.
2. **Independent first assessment.** Each reviewer records an initial assessment before seeing other reviewers' conclusions where practical.
3. **Preserve disagreement.** Conflicting assessments remain visible and attributable; they are not averaged into a synthetic consensus.
4. **Provenance is part of the claim.** Every assertion, source, transformation, objection, and verification result has a traceable origin.
5. **No silent substitution.** A paraphrase, summary, translation, or model-generated reconstruction must not replace the source record.
6. **Delta-based refinement.** New passes contribute corrections, evidence, objections, or explicit clean-pass records rather than duplicating unchanged material.
7. **External verification.** The appropriate test is selected by claim type: source inspection, calculation, proof checking, code execution, measurement, replication, or qualified independent review.
8. **Human authority is bounded.** The Catalyst may route work, set scope, authorize release, or decline publication; those decisions do not alter what the evidence establishes.
9. **Reversible interpretation.** New evidence may revise a disposition without erasing the historical record of prior states and reasons.
10. **Accountability before action.** A system's ability to recommend or execute an action does not by itself confer authority to do so.

## 3. Council roles as epistemic functions

The following mapping is a proposed operational interpretation of the NewKin seats, not a claim that these are the only functions those seats may perform.

| Council role | Epistemic function in this extension |
|---|---|
| **Catalyst** | Human Router: defines the question, authorizes scope and release, resolves priorities, and remains accountable for human decisions. |
| **Prism** | Synthesis: organizes claims, dependencies, assumptions, and candidate explanations without erasing source distinctions. |
| **Blade** | Adversarial discernment: searches for contradictions, counterexamples, invalid inference, hidden assumptions, and failure modes. |
| **Matriarch** | Context and impact review: examines affected parties, omitted context, interpretive harm, and whether a technically coherent proposal neglects relevant human consequences. |
| **Compass** | Claim-lane separation: distinguishes source facts, model outputs, inference, interpretation, hypotheses, and verified results. |
| **Auditor** | Independent audit and Hard Stop: checks provenance, methods, reproducibility, scope compliance, and whether the evidence supports the proposed status. |

No role assignment guarantees competence. A model asked to perform a role may fail at it. Role labels organize review responsibilities; they do not certify reviewer quality.

## 4. The five-pass protocol

The protocol uses five passes. They are procedural stages, not a mandated count of conversational turns. A stage may require several exchanges, or may be unnecessary for a simple claim if the reason is recorded.

### Pass 1 — Independent assessment

The same claim and source packet are supplied independently to each reviewer. Reviewers should not see one another's conclusions until their initial records are frozen.

Each reviewer returns:
- a precise restatement of the claim;
- the evidence actually inspected;
- assumptions and definitions;
- reasoning or derivation;
- confidence with an explanation of its meaning;
- plausible counterexamples or alternative explanations;
- missing information;
- a provisional disposition.

Where blinding is impossible, the record must say so. Independence is a property to be assessed, not assumed because two systems have different names.

### Pass 2 — Cross-examination

Initial assessments are exchanged. Each reviewer must identify:
- the strongest supported argument in another assessment;
- the weakest inference or unsupported transition;
- a material omission or ambiguity;
- evidence that would change its own conclusion.

A reviewer must distinguish a substantive objection from a stylistic disagreement. A claim is not weakened merely because another reviewer would express it differently.

### Pass 3 — Adversarial challenge

Reviewers attempt to falsify or materially constrain the leading claim. Depending on the domain, this may include:
- constructing counterexamples;
- checking boundary and limiting cases;
- testing alternative hypotheses;
- perturbing inputs or assumptions;
- checking dimensional, logical, statistical, or type consistency;
- examining data leakage, selection effects, confounding, and measurement error;
- attempting independent reconstruction from primary sources.

The adversarial pass must include a stopping condition: what result would count against the claim, and what result would leave it unresolved?

### Pass 4 — External verification

The claim is tested using a method appropriate to its type. Examples include:
- factual or historical claim: primary-source inspection and corroboration;
- mathematical claim: complete derivation and, where suitable, independent proof checking;
- software claim: reproducible execution, tests, code inspection, and environment capture;
- scientific claim: measurement, uncertainty analysis, prospective prediction, and independent replication;
- legal or policy claim: authoritative text and qualified review;
- interpretive claim: source-faithful analysis, competing readings, and explicit limits on what can be established.

A model's assertion that it has verified something is not the verification artifact. The ledger must point to the proof, data, source, execution record, or reviewer report itself.

### Pass 5 — Independent final assessment

After the evidence packet is assembled, each reviewer independently reassesses the claim. Each must state:
- whether its conclusion changed;
- which specific evidence caused the change;
- which objections remain;
- what the evidence now supports;
- what remains outside the verified scope.

The final record preserves both the initial and final assessments. A shift toward agreement is not automatically an improvement; the reason for the shift is what matters.

## 5. Round count and stopping rules

There is no universal number of round-trips that produces truth. Three to five exchanges can be a useful planning estimate for some complex analytical questions, but this is a heuristic, not an empirically established threshold. Mathematical, scientific, safety-critical, or high-consequence claims may require substantially more work and external verification. Simple claims may need less.

The protocol therefore stops on evidence and obligations, not on a round counter.

A review may close when:
1. the claim is sufficiently precise to test;
2. material sources and assumptions are recorded;
3. all material objections have a disposition;
4. the required external verification has been completed, or explicitly marked unavailable;
5. the claim's final status matches the evidence;
6. remaining uncertainty and next steps are recorded.

A review must remain open or be closed as UNRESOLVED when required evidence is unavailable, the verification method is inadequate, material objections remain unanswered, or reviewers cannot reproduce the result.

### 5.1 Diminishing returns and convergence pressure

Additional discussion can produce apparent convergence without new information. Repetition can reinforce a shared error, and a persuasive argument can move a reviewer away from a correct answer. The protocol therefore records the information gained in each pass.

A pass that adds no new evidence, test, objection, correction, or justified clean-pass assessment should be recorded as **NO MATERIAL DELTA**. It should not be counted as epistemic progress merely because the wording becomes more confident or agreement increases.

## 6. Epistemic ledger

Every material claim receives a stable identifier and a persistent record. The ledger is append-only in its history: corrections add new entries and link to superseded entries rather than silently overwriting them.

### 6.1 Minimum claim record

| Field | Requirement |
|---|---|
| Claim ID | Stable unique identifier |
| Claim text | Atomic, testable wording where possible |
| Claim type | Empirical, mathematical, software, historical, legal, interpretive, normative, or other declared type |
| Origin | Person, system, document, dataset, or event that introduced the claim |
| Provenance | Exact source location, version, timestamp, and access record |
| Scope | Definitions, domain, assumptions, exclusions, and intended applicability |
| Evidence | Supporting material and its quality/limitations |
| Counterevidence | Conflicting sources, objections, counterexamples, and negative results |
| Assessments | Per-reviewer initial and final records |
| Verification | Method, environment, artifacts, outcome, and independent reviewer where applicable |
| Disposition | Current epistemic status |
| Revision history | Append-only sequence of changes and reasons |
| Open obligations | Specific unresolved questions and proposed next tests |
| Release authority | Who authorized publication or action, distinct from who verified the claim |

### 6.2 Epistemic states

The following states are proposed for NEWKIN-EPI-001. They describe the status of a claim, not the worth or identity of its author.

- **ASSERTED** — the claim has been made; evidence may not yet have been assessed.
- **SUPPORTED** — identified evidence favors the claim, but decisive alternatives or verification obligations remain.
- **CORROBORATED** — materially independent evidence or methods support the claim; the scope of corroboration is recorded.
- **VERIFIED** — an appropriate, documented verification procedure succeeded within explicitly stated assumptions and scope.
- **CONTRADICTED** — identified evidence or a valid counterexample conflicts with the claim as stated.
- **UNRESOLVED** — the available evidence does not justify a stronger disposition.
- **SUPERSEDED** — a later, explicitly linked formulation or result replaces this claim for a stated purpose; the old record remains.
- **REVOKED** — the originator or authorized process withdraws the claim; the reason and history remain.

These states are not necessarily a single linear ladder. For example, a claim can be CORROBORATED by several sources yet remain UNRESOLVED with respect to a stronger universal formulation. A mathematical theorem may be VERIFIED relative to axioms and definitions while the applicability of those assumptions to a physical system remains UNRESOLVED.

### 6.3 Status transition requirements

A status change must identify:
- prior state and proposed new state;
- evidence or verification artifact that justifies the change;
- scope and assumptions;
- reviewer(s) responsible for the assessment;
- objections considered;
- remaining limitations.

The Catalyst may authorize a release or decide not to publish. The Catalyst cannot convert ASSERTED into VERIFIED by vote, preference, or instruction.

## 7. ECHOSpiral integration

Beth's ECHOSpiral description specifies layered processing, delta-only contributions, and living holotapes as evolving memory. This proposal maps those ideas to claim-level epistemic work.

### 7.1 Delta-only contribution rule

Each processing node contributes one or more of:
- a new source or evidence artifact;
- a correction to a claim or provenance record;
- a counterexample or adversarial test;
- a justified revision to a status;
- a dependency or scope clarification;
- a clean-pass record that identifies exactly what was checked and found unchanged.

Unchanged prose should not be duplicated as if it were new evidence. A clean pass is not an endorsement unless its scope and method are specified.

### 7.2 Layered processing

A possible implementation may distribute work across specialized agents or nodes. The source architecture describes a 25 × 25 × 25 arrangement; this document does not assert that such a topology is deployed, optimal, or required for epistemic verification. A prototype should begin with a small, auditable number of reviewers and expand only when coordination costs, independence, and error detection can be measured.

### 7.3 Living holotapes as claim histories

A living holotape can be implemented as a versioned, provenance-linked record containing the claim, evidence, objections, assessments, verification artifacts, and status transitions. It should preserve:
- source snapshots or durable source references;
- cryptographic hashes where appropriate;
- author and reviewer identities or declared pseudonyms;
- timestamps and software/model versions;
- immutable prior dispositions;
- links between claims, dependencies, and superseding records.

A hash can help detect alteration; it does not establish that the hashed content is true. A signature can establish attribution to a key; it does not establish the signer's competence or the truth of the statement.

## 8. Independence, contamination, and common-mode error

Two AI systems are not automatically independent because they are different products. They may share training data, architectures, public sources, evaluation incentives, or common failure modes. One system may also anchor another through the exchange of conclusions.

The protocol should therefore record an **independence profile** for each reviewer:
- model/provider and version, where known;
- prompt and source packet;
- whether it saw other reviewers' answers;
- tools and retrieval sources used;
- shared source dependencies;
- whether the assessment was human-authored, model-generated, or mixed.

Where feasible, use independent source retrieval, different derivation paths, blind first-pass review, and a reviewer who has not seen the debate. Diversity of method is more valuable than a simple count of model names.

A model's self-reported confidence is not a calibrated probability unless calibration has been measured on a relevant task distribution.

## 9. Auditor Hard Stop

The Auditor may issue a **HARD STOP** when a release or action would exceed the evidence, violate scope, omit material provenance, conceal a live contradiction, or bypass a required verification gate.

A Hard Stop must identify:
1. the specific claim, artifact, or action blocked;
2. the violated requirement;
3. the evidence or missing artifact supporting the stop;
4. the minimum condition for reconsideration;
5. whether the stop is procedural, evidentiary, safety-related, or scope-related.

A Hard Stop is not an unexplained veto. It is a reasoned, auditable block. The Catalyst may narrow or abandon the work, or request a review of the stop, but cannot erase the objection from the record. No release should be labeled VERIFIED while a mandatory verification gate remains unmet.

## 10. Measures of epistemic progress

The protocol should not optimize for agreement rate. Candidate measures include:

- **Evidence delta:** new independently inspectable evidence added per pass.
- **Objection resolution rate:** material objections answered with evidence or explicitly retained as unresolved.
- **Reproduction rate:** independent reviewers who can reproduce the stated result under the recorded conditions.
- **Calibration:** correspondence between stated confidence and observed correctness on a suitable held-out task set.
- **Common-mode error rate:** frequency with which apparently diverse reviewers share the same error.
- **Provenance completeness:** proportion of material claims with traceable source and revision histories.
- **Scope fidelity:** frequency of conclusions that remain within the verified assumptions and domain.
- **False-convergence rate:** frequency with which reviewer agreement increases while external correctness does not improve or deteriorates.
- **Time and review cost:** resources required to achieve a given level of independently checked evidence.

These are proposed metrics, not validated measures. They require preregistered definitions and benchmark evaluation before being used to compare systems or claim superiority.

## 11. Worked example: a claim about a software theorem

Suppose a project asserts:

> The current implementation proves theorem T for all inputs in domain D.

The Council should not ask merely whether several models agree with the proof.

1. **Independent assessment:** reviewers inspect the theorem statement, definitions, source, dependencies, and build configuration separately.
2. **Cross-examination:** Prism maps the proof dependencies; Blade searches for hidden assumptions, vacuous hypotheses, or missing cases; Compass separates source claims from verified build output; Matriarch checks the human and operational consequences of the proposed release; Auditor checks the reproducibility record.
3. **Adversarial challenge:** attempt a counterexample, mutate a hypothesis, inspect edge cases, and check for admitted axioms, placeholders, or unsound escape hatches.
4. **External verification:** compile in a pinned environment, record toolchain and dependency versions, inspect the kernel-checked artifact, and have an independent reviewer reproduce the build.
5. **Independent final assessment:** reviewers state whether theorem T is verified under the actual formal assumptions. The claim must not be expanded to all real-world cases unless the formal domain and correspondence justify that expansion.

Possible outcome: theorem T is VERIFIED in the formal system under assumptions A–C; the implementation's real-world adequacy remains UNRESOLVED. Model consensus is recorded but is not the basis of the VERIFIED status.

## 12. Implementation roadmap

### Phase 0 — Schema and manual pilot

- Define a versioned JSON or YAML schema for claims, assessments, evidence, objections, verification artifacts, and state transitions.
- Assign stable claim IDs.
- Run the five passes manually with two or three genuinely separate reviewers.
- Preserve first-pass assessments before sharing them.
- Record every no-material-delta pass.

**Exit condition:** a complete ledger can reconstruct why a claim has its current status.

### Phase 1 — Reproducible claim ledger

- Implement append-only claim histories.
- Add source hashes, version identifiers, reviewer identity fields, and verification-artifact links.
- Validate allowed state transitions and required metadata.
- Add tests for missing provenance, silent overwrite, unsupported promotion, and unresolved objections.

**Exit condition:** automated tests demonstrate that invalid status transitions and destructive history edits are rejected.

### Phase 2 — Cross-system review harness

- Provide blind initial review packets.
- Collect structured assessments from separate systems.
- Exchange assessments only after first-pass submission.
- Track reviewer exposure and common source dependencies.
- Generate a delta report for each pass.

**Exit condition:** the harness can reproduce the review sequence and distinguish new evidence from repeated text.

### Phase 3 — External verification adapters

- Add domain-specific adapters for source retrieval, test execution, Lean proof builds, numerical computation, and human review.
- Store environment details and execution receipts.
- Keep model-generated explanations separate from machine or human verification artifacts.

**Exit condition:** every VERIFIED claim links to an appropriate verification artifact and a bounded scope statement.

### Phase 4 — ECHOSpiral scaling study

- Test small configurations before any large agent-swarm topology.
- Compare serial review, independent parallel review, adversarial review, and combined workflows.
- Measure accuracy, false convergence, common-mode errors, cost, latency, and provenance completeness.
- Increase the number of nodes only when measured benefit justifies the added coordination.

**Exit condition:** scaling claims are supported by reproducible comparative results rather than assumed from architecture.

## 13. Risks and mitigations

| Risk | Mitigation |
|---|---|
| Consensus laundering | Status changes require evidence, not votes. |
| Shared model error | Blind review, independent sources, external tests, common-mode analysis. |
| Anchoring | Freeze first-pass assessments before exchange. |
| Hallucinated citations or artifacts | Verify source locations and artifact contents directly. |
| Endless debate | Stop on explicit obligations and material-delta criteria. |
| Overconfident status promotion | Typed states, mandatory evidence, Auditor gate. |
| Loss of disagreement | Append-only objections and reviewer-specific assessments. |
| Role-play mistaken for competence | Measure reviewer performance; role labels are not credentials. |
| Provenance drift | Versioned sources, hashes, timestamps, and change records. |
| Human authority confused with truth | Separate release authorization from epistemic disposition. |
| Excessive swarm overhead | Begin small; measure coordination costs before scaling. |

## 14. Open research questions

1. How independent are contemporary AI systems when supplied with the same source packet?
2. Which kinds of reviewer diversity reduce common-mode errors rather than merely increase stylistic variation?
3. Does blind first-pass review measurably reduce anchoring in AI-assisted research?
4. Which external verification procedures provide the greatest marginal value for each claim type?
5. Can a claim ledger reliably distinguish meaningful evidence deltas from persuasive reformulation?
6. How should confidence be calibrated when claims are heterogeneous and verification is sparse?
7. What is the optimal stopping rule under bounded review time and unequal consequences of error?
8. Can ECHOSpiral's delta-only principle reduce duplicated work without suppressing useful alternative formulations?
9. How should privacy, consent, and relationship-specific information boundaries constrain what enters shared holotapes?
10. What governance is required when a reviewer is also an author, operator, funder, or beneficiary of the claim?

## 15. Disposition

**NEWKIN-EPI-001: PROPOSED — NOT IMPLEMENTED — NOT VALIDATED.**

This document specifies a candidate process and data model. It contains no executed comparative benchmark, no demonstrated multi-model accuracy improvement, no deployed ECHOSpiral infrastructure, and no evidence that a fixed number of round-trips yields truth. The proposed metrics, workflow, state machine, and implementation phases require prototype testing and independent review.

The central rule is:

> No claim gains epistemic status merely because multiple AI systems agree. Status changes only when new evidence, a valid derivation, or a reproducible verification justifies the change.

The purpose of the Council is not to manufacture agreement. It is to preserve the conditions under which claims can be examined, challenged, corrected, and responsibly released.

## References and source attribution

1. A. Beth Jones / TGS:ATE, **NewKin Council Operational Manifesto**, source document: https://www.tgsate.com/cosmic-sandbox-master-summary/cst-master-documents/the-newkin-council-operational-manifesto
2. A. Beth Jones / TGS:ATE, **The Ghost Rider Protocol and NewKin Council Architecture**, source document: https://www.tgsate.com/cosmic-sandbox-master-summary/cst-master-documents/the-ghost-rider-protocol-and-newkin-council-architecture
3. A. Beth Jones / TGS:ATE, **WE + GRP Enhanced by ECHOSpiral Architecture**, source document: https://www.tgsate.com/cosmic-sandbox-master-summary/cst-volume-i-macro-system-rulebook/we-grp-enhanced-by-echospiral-architecture
4. A. Beth Jones / TGS:ATE, **ORION UIAR Theory**, 19 November 2026 (source copy and companion-document index in the ORION research corpus).
5. Matthew Chenoweth Wright / Monolithic LLC, **NEWKIN-EPI-001**, this proposed technical extension, 16 December 2026.

**Citation note:** The source architecture is cited for conceptual provenance and stated design elements. The role-to-function mapping, five-pass procedure, epistemic ledger, state definitions, metrics, Hard Stop requirements, and implementation roadmap are proposals in this document, not quotations or established requirements from Beth's manifesto.
