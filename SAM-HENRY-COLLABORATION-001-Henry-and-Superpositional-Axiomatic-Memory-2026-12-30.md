# SAM-HENRY-COLLABORATION-001: Henry and Superpositional Axiomatic Memory

## A collaborative architecture record for attention, evidence, provenance, and epistemic authority

**Date:** 30 December 2026  
**Henry framework author:** John Holder  
**SAM architecture and integration lead:** Matthew Chenoweth Wright  
**Repository:** https://github.com/enuminous/SAM  
**Implementation:** https://github.com/enuminous/SAM/blob/main/HENRY.md  
**Status:** architecture synthesis and published reference integration; empirical performance and production readiness not established.

---

## Abstract

This paper records a collaboration between John Holder's Henry framework and Matthew Chenoweth Wright's Superpositional Axiomatic Memory (SAM). The work began with an architectural comparison: Henry proposes a small central judge, two differentiated exploratory “feelers,” an attention mechanism, a deterministic admission gate named Sofia, a temporary blackboard, document bridges, and background memory-maintenance processes. SAM provides a separate epistemic and authorization architecture in which claims, hypotheses, verification, provenance, and release authority are represented distinctly, uncertainty is preserved explicitly, and corrections are appended rather than silently rewriting prior records.

The central conclusion is that Henry and SAM are complementary rather than competing designs. Henry is a proposed coordination and exploration layer; SAM is an epistemic memory and authority substrate. Their strongest joint design principle is that generation, admission, verification, persistence, and authorization must not collapse into one operation. A proposal can be useful without being true; a source-grounded claim can remain unresolved; a valid cryptographic commitment can establish record integrity without establishing factual correctness; and an AI-generated suggestion must not acquire authority merely because it is remembered.

A first deterministic reference integration, SAM-HENRY-001, was published in the SAM repository. It implements attention assignment from supplied activity events, asymmetric routing for logic and counterexample roles, structured proposal admission through Sofia, a labeled expiring blackboard, and a document bridge that preserves source offsets. It does not execute language models, verify truth, persist Henry exhibits into SAM's A–D record model, or implement Henry's proposed Kalman retrieval, crawlers, or wake-dreamers. This paper distinguishes the architecture, the implementation, and the experiments still required.

## 1. Origin and authorship

Henry is John Holder's framework. The architecture and concepts described here as Henry—including the central judge, the two feelers, attention-as-gain, Sofia-as-gate, asymmetric routing, blackboard, document bridges, semantic retrieval signatures, geometric crawlers, Kalman fusion, and wake-dreamer maintenance—are attributed to **John Holder**.

SAM is the Superpositional Axiomatic Memory architecture developed by Matthew Chenoweth Wright. The SAM-HENRY-001 reference integration was implemented and published in the enuminous/SAM repository as a way to explore how selected Henry qualities could be incorporated into SAM.

The attribution is intentionally separated:
- **John Holder:** author of the Henry framework.
- **Matthew Chenoweth Wright:** author of SAM and the SAM-HENRY-001 integration work documented in the repository.
- **Collaborative outcome:** the architectural comparison, interface mapping, and identification of shared design principles and unresolved engineering questions.

This record does not claim that the published reference implementation is a complete realization of Henry, nor that the collaboration establishes independent validation of either architecture.

## 2. The Henry architecture as proposed

Henry is organized around a deliberately small central judge and a set of subordinate exploratory and memory functions.

### 2.1 Henry: the central judge

Henry is the small central decision point. It receives candidate material and directs attention, but the architecture seeks to keep the judge small rather than placing every reasoning, retrieval, and verification function inside one model.

### 2.2 Two feelers

Two small models operate as exploratory feelers. They do not directly act or decide.

1. **Logic / compile feeler:** decomposes claims into smaller steps that can be checked.
2. **Counterexample / abstract feeler:** searches for alternative framings, counterexamples, and conditions under which a claim could fail.

The proposed asymmetry matters. The logic feeler follows the current focus, while the counterexample feeler explores elsewhere. The intent is to reduce tunnel vision and prevent both exploratory channels from merely reproducing the same path.

Role labels alone do not establish independent reasoning. The degree of actual diversity, correlation of errors, and resistance to common-mode failure must be measured.

### 2.3 Attention as gain

Henry's attention mechanism is described as “gain”: it steers the feelers according to observed activity, such as claims judged, passages retrieved, and memory traversals. The architecture proposes deriving attention from behavior rather than relying solely on a manually supplied priority.

A critical engineering distinction follows: observed activity is evidence about what is being attended to, not necessarily evidence about what deserves attention. A feedback loop can amplify a mistaken focus. The counterexample channel is intended to counterbalance this risk, but its effectiveness remains an empirical question.

### 2.4 Sofia: deterministic admission gate

Sofia is a deterministic, pure-code gate. Notes from the feelers must pass through Sofia before reaching Henry. This separates exploratory generation from admissibility.

The gate can enforce schemas, source-span fidelity, role authorization, and other mechanically checkable conditions. It cannot establish factual truth merely by accepting a well-formed, correctly quoted proposal. Logical validity and empirical truth require distinct verification procedures.

### 2.5 Blackboard and document bridges

The blackboard stores labeled exhibits, with unused notes expiring. It is a staging area, not an authoritative memory.

The document front door constructs two bridges:
- a **claim bridge**, preserving exact source spans;
- a **vocabulary bridge**, linking terms and definitions into memory.

These bridges can make retrieval and later checking more traceable, provided the source identity, offsets, transformations, and provenance remain attached.

### 2.6 Memory maintenance and retrieval proposals

The broader Henry proposal includes:
- a cathedral memory with provenance and integrity trails;
- semantic “cipher” signatures for retrieval, minted only by Henry;
- wake-dreamers that maintain memory, reconcile notes, and search for contradictions;
- geometric crawlers that scan a signature index;
- Kalman-filter fusion of noisy readings, with fallback to exact verification through Sofia outside a calibrated envelope.

These are architectural proposals, not implemented features of SAM-HENRY-001. In particular, a semantic retrieval signature must not be conflated with a cryptographic integrity commitment. A retrieval key supports finding relevant material; a cryptographic commitment supports checking whether committed data has changed. They solve different problems and should be represented as different objects.

Any Kalman-based retrieval or fusion layer would require a defined state and observation model, calibrated noise assumptions, empirical error characterization, distribution-shift detection, and a fail-closed route to exact verification. Without these, “Kalman” is a label rather than a validated assurance mechanism.

## 3. SAM: epistemic memory and authorization

SAM separates claims, hypotheses, verification, provenance, and authorization into distinct objects and operations. Its central discipline is to preserve uncertainty rather than manufacture certainty.

### 3.1 Proposition states

SAM's proposition-state vocabulary includes:
- asserted
- unresolved
- hypothetical
- verified
- contradicted
- superseded
- revoked
- sealed

These states are not interchangeable labels for confidence. They represent different epistemic or authority conditions. In particular, unresolved is a legitimate first-class state, not a failure that must be hidden by selecting a convenient answer.

### 3.2 Append-only correction

SAM's correction discipline preserves the earlier record and appends a correction or superseding record. This makes the history of a proposition inspectable instead of silently rewriting what was previously asserted.

The principle is valuable for human–AI collaboration because a model's later confidence should not erase the fact that an earlier claim was uncertain, contradicted, or based on different evidence.

### 3.3 Commitments, provenance, and release

SAM's record design uses salted SHA-256 commitments for integrity checking, authenticated encryption for protected records, and an allowlisted public projection rather than treating the internal record as automatically publishable.

These mechanisms have bounded meanings:
- a hash commitment can help detect changes to committed content;
- authenticated encryption can protect confidentiality and detect ciphertext tampering under its key assumptions;
- provenance can document where a claim or record came from;
- authorization can control who may perform specified operations;
- none of these alone proves that a proposition is true.

SAM's prototype and protocol also distinguish principal, reviewer, and observer roles, with grants and revocations. The current Python reference prototype has explicitly documented limitations: in-process authorization is not a production security boundary, the in-memory journal is not a fully tamper-proof persistent ledger, and the implementation does not provide secure deletion or a complete external identity service.

## 4. Why Henry and SAM are complementary

| Concern | Henry | SAM | Combined interpretation |
|---|---|---|---|
| Exploration | Two differentiated feelers | Hypotheses and claims are typed | Henry proposes; SAM records epistemic status |
| Focus | Activity-derived attention | Provenance and state history | Attention steers work but does not confer truth |
| Admission | Sofia deterministic gate | Schema, authority, evidence and state discipline | Sofia checks admissibility; SAM governs epistemic promotion |
| Temporary working set | Expiring blackboard | Explicit record lifecycle | Blackboard is staging, not authoritative memory |
| Source grounding | Claim and vocabulary bridges | Provenance-bearing records | Exact spans become traceable evidence inputs |
| Verification | Logic feeler decomposes claims | Separate verification process | Candidate proofs are not verified results |
| Correction | Memory reconciliation | Append-only supersession/correction | Preserve the path from earlier claim to later correction |
| Retrieval | Semantic signatures and crawlers | Integrity commitments and provenance | Retrieval and integrity must remain distinct |
| Authority | Central judge and gate | Principal/reviewer/observer permissions | No feeler should acquire write or release authority by default |

The synthesis is not “SAM becomes Henry” or “Henry becomes SAM.” It is that Henry's coordination functions can sit above SAM's epistemic and authorization substrate, with explicit interfaces between proposal generation, admissibility, verification, persistence, and release.

## 5. The key boundary: admissibility is not truth

The most important design boundary is the difference between a proposal being admissible and a proposition being verified.

A feeler may submit a proposal that conforms to the expected schema, comes from an authorized feeler assignment, quotes an exact span from a registered source, and includes a confidence value in the permitted range. Sofia can validate these properties. The proposal may then be placed on the blackboard with a label such as FEELER_PROPOSAL_NOT_VERIFIED.

That admission does not mean the quoted source is reliable, the source itself is correct, the inference from the source is valid, the proposal is novel, or the proposition is true.

A sound integration must never let successful gate admission silently promote a record to SAM's verified state. Verification must be a separate, explicitly authorized operation with its own evidence and scope.

This is the same discipline that applies to AI-generated mathematical proofs: syntactic acceptance, proof-checker acceptance, theorem applicability, and correctness of the formalized statement are related but distinct questions.

## 6. Mapping Henry into SAM

| SAM state | Henry-side interpretation |
|---|---|
| ASSERTED | Incoming claim or source-derived candidate |
| UNRESOLVED | Candidate proposition awaiting adequate evidence |
| HYPOTHETICAL | Alternative explanation or exploratory feeler proposal |
| VERIFIED | A proposition that has passed SAM's separate verification procedure |
| CONTRADICTED | A claim with an admitted contradiction or counterevidence |
| SUPERSEDED | Earlier record retained and linked to a correction or replacement |
| REVOKED | Withdrawn permission, authority, or applicable claim status under SAM's rules |
| SEALED | Material restricted under a defined access and lifecycle policy |

This mapping is conceptual, not a claim that the current Henry module implements all state transitions. In particular, the semantics of SEALED need care. “Sealed” could mean encrypted but recoverable, inaccessible under current authorization, committed while content is unavailable, or destroyed under an authorized deletion policy. These conditions should not be collapsed into one ambiguous state.

## 7. SAM-HENRY-001: the published reference integration

The first reference integration was published in the enuminous/SAM repository.

- [HENRY.md — integration specification](https://github.com/enuminous/SAM/blob/main/HENRY.md)
- [henry.py — implementation](https://github.com/enuminous/SAM/blob/main/henry.py)
- [test_henry.py — unit tests](https://github.com/enuminous/SAM/blob/main/test_henry.py)
- [README.md — repository overview](https://github.com/enuminous/SAM/blob/main/README.md)
- [Python test workflow](https://github.com/enuminous/SAM/actions/workflows/sam-python-tests.yml)

### 7.1 Implemented components

**HenryAttention.** Derives assignments from supplied activity events and weights. The logic role follows the highest-weighted topic. The counterexample role selects a distinct, least-attended alternative when one is supplied. This is deterministic routing over supplied labels, not semantic understanding.

**SofiaGate.** Validates the exact proposal schema, registered assignment, authorized feeler, permitted proposal kind, confidence range, and exact quoted source span against a registered source document.

**Blackboard.** Stores admitted proposals with the explicit label FEELER_PROPOSAL_NOT_VERIFIED, and supports configurable time-to-live expiry.

**DocumentBridge.** Segments a document into source-offset claim candidates and extracts normalized vocabulary. Claim candidates are labeled ASSERTED_NOT_VERIFIED.

**Henry coordinator.** Coordinates attention, assignment, proposal admission, and exhibit retrieval through the above components.

### 7.2 What the integration does not implement

The integration is deliberately bounded:
- it does not launch or execute LLM feelers;
- it does not independently observe user behavior; activity events are supplied by the caller;
- it does not establish semantic diversity or independent reasoning;
- it does not verify logical validity or factual truth;
- it does not persist assignments, exhibits, or provenance into SAM Documents A–D;
- it does not provide durable or tamper-evident blackboard storage;
- it does not create a production authorization or security boundary;
- it does not implement semantic retrieval signatures, geometric crawlers, a Kalman filter, background daemons, or wake-dreamers;
- it does not promote any proposition to VERIFIED.

The Python module is a reference interface and deterministic local prototype. It is not a complete operational Henry system.

### 7.3 Tests and CI status

The published test module covers deterministic attention routing, counterexample-role divergence, source-span admission, tampered-quote rejection, assignment spoofing, invalid confidence, TTL expiry, and document-bridge offsets.

The repository also contains a GitHub Actions workflow configured to run the SAM and Henry Python unit-test modules. The existence of a workflow is not evidence that a successful run has completed. At the time this paper was prepared, no completed successful run of that newly added workflow had been confirmed in the collaboration record. The tests should therefore be described as authored and wired into CI, not as independently passed or audited.

## 8. Threats to validity and engineering risks

### 8.1 Correlated feeler errors

Two feelers may share training data, model families, prompts, tools, or hidden assumptions. Different role descriptions do not guarantee independent errors. A counterexample feeler that is only nominally different can reinforce the same failure mode.

### 8.2 Attention feedback and tunnel vision

Activity-derived attention may reward whatever has already attracted attention. The system could become increasingly confident in a narrow region because it repeatedly samples that region. Counterexample routing must be tested against a baseline and measured for useful discovery, not merely topic difference.

### 8.3 Source fidelity versus source reliability

Exact quotation and offsets establish that a proposal corresponds to a registered source span. They do not establish that the source is trustworthy, current, or correct. Source quality and inference quality require separate evidence.

### 8.4 Semantic retrieval versus cryptographic integrity

A semantic signature is a retrieval instrument. A salted cryptographic commitment is an integrity instrument. Treating the two as one “cipher” risks confusing approximate similarity with exact integrity guarantees. A combined design should carry both fields and define their separate semantics.

### 8.5 Persistence and privileged access

An in-memory blackboard can be changed or bypassed by code with direct access to the process. Durable records require explicit storage, access controls, append-only event handling, integrity commitments, recovery semantics, and an audit path. A prototype gate should not be represented as a security boundary.

### 8.6 Uncalibrated filtering

A Kalman filter is only meaningful relative to a specified model. If its state transition, observation process, noise covariance, and calibration envelope are unspecified, it cannot justify a retrieval or verification decision. Out-of-envelope conditions should trigger a conservative fallback rather than extrapolated confidence.

## 9. Proposed joint experimental programme

The following programme is a proposal, not a report of completed experiments.

### Experiment 1: Gate integrity

Construct a blinded set of proposals containing exact source-grounded valid-schema proposals, tampered quotations, incorrect offsets, unknown source identifiers, unauthorized feeler identities, mismatched assignment identifiers, invalid confidence values, and malformed or extra fields.

**Primary endpoint:** false admission rate.  
**Secondary endpoints:** false rejection rate, reproducibility, and correct labeling of admitted material.

### Experiment 2: Feeler diversity

Run two independently configured feeler providers on a blinded benchmark with claims, proofs, ambiguous passages, and adversarial counterexamples.

Compare logic-only, counterexample-only, two-feeler Henry routing, two identical-role feelers, and a single-model baseline.

Measure error overlap, contradiction discovery, useful counterexample yield, missed defects, and the fraction of proposals that survive independent review. Role labels must not be treated as evidence of independence.

### Experiment 3: Attention stability

Compare activity-following routing with fixed-priority and randomized controls. Inject misleading activity signals and measure whether the system becomes trapped in a high-attention but low-value topic.

**Primary endpoints:** topic concentration, recovery time after misleading focus, and discovery of relevant low-attention evidence.

### Experiment 4: Provenance preservation

Pass source documents through the document bridge and the proposed SAM record interface. Test whether every admitted proposition retains source identity, exact offsets, transformation history, and links to subsequent corrections.

**Primary endpoint:** provenance-loss rate.  
**Adversarial cases:** document edits, duplicate passages, normalization changes, and reordered text.

### Experiment 5: Authorization isolation

Attempt to have feelers write directly to authoritative SAM records, alter verification state, publish restricted material, or retain revoked permissions. Test the actual service boundary, not only helper methods inside one Python process.

**Primary endpoint:** unauthorized state transition and release rate. A passing result requires enforcement at the real persistence and service boundary.

### Experiment 6: Retrieval and filter calibration

Only after defining a concrete retrieval observation model, compare semantic retrieval with exact lookup and any proposed filter-based fusion. Measure recall, precision, calibration, out-of-distribution detection, and fallback correctness. No approximate retrieval score should be allowed to stand in for proof or verification.

## 10. A proposed persistent interface

The next integration step is to connect Henry exhibits to SAM's record model rather than leaving the blackboard beside it.

A candidate lifecycle is:

1. A feeler submits a structured proposal with assignment identity and source provenance.
2. Sofia checks schema, role, assignment, and source-span fidelity.
3. The proposal enters the temporary blackboard under an explicitly unverified label.
4. An authorized SAM operation creates a typed record, retaining the original proposal and provenance.
5. Independent verification may append evidence and change the proposition state under SAM's rules.
6. Corrections append a new record and link the superseded record; prior history is not overwritten.
7. Release uses SAM's allowlisted projection and authorization process.
8. Revocation and retention events are recorded and checked against the persistent journal.

The interface should make it impossible for the feeler or Sofia admission path to invoke the privileged verification or public-release operation. The implementation should use distinct capabilities and test them at the persistence boundary.

A durable exhibit should minimally preserve proposal ID and assignment ID; feeler/provider identity and version; source ID and content commitment; exact source offsets and quoted span; proposal text and type; timestamp and relevant configuration; gate decision and reason; SAM record ID and state; verification evidence and reviewer identity, if any; and correction, supersession, revocation, and release links.

A hash-chained journal could strengthen tamper evidence, but it should be specified and independently checked. A chain does not protect against every privileged rewrite unless its checkpoints or roots are anchored outside the mutable store.

## 11. Design principles emerging from the collaboration

1. **Exploration must not grant authority.** A model that proposes a claim should not be able to verify, persist authoritatively, or publish it by virtue of proposing it.
2. **Admission is not verification.** A deterministic gate can establish structural and provenance conditions without deciding truth.
3. **Uncertainty is durable information.** Unresolved alternatives should be retained rather than silently collapsed.
4. **Corrections should preserve history.** Later understanding should not erase the record of earlier reasoning.
5. **Provenance should travel with claims.** A proposition detached from its source and transformation history is harder to audit.
6. **Semantic retrieval and cryptographic integrity are distinct.** Similarity helps locate; commitments help detect modification.
7. **Diversity must be measured.** Two agents are not independent merely because they have different names or prompts.
8. **Approximate systems need exact fallbacks.** A calibrated retrieval aid must yield to exact verification when outside its validated envelope.
9. **Authority must be explicit and revocable.** Memory should not silently become permission.
10. **Claims about capability must track evidence.** A design, a reference implementation, a passing test, an independent replication, and a production assurance case are different evidence levels.

## 12. Conclusion

John Holder's Henry framework and Matthew Chenoweth Wright's SAM address different but mutually reinforcing parts of a trustworthy human–AI reasoning system. Henry proposes a way to distribute exploratory work, direct attention, preserve counterexample search, and constrain incoming proposals through a deterministic gate. SAM provides a typed epistemic and authorization discipline for retaining claims, uncertainty, provenance, verification, correction, and controlled release.

The published SAM-HENRY-001 module is a first bounded integration. It demonstrates a deterministic interface for attention assignment, asymmetric role routing, source-grounded proposal admission, temporary labeled exhibits, and document-span extraction. It does not yet demonstrate model-level independence, factual verification, durable memory integration, calibrated retrieval, or production security.

The collaboration's most useful result is therefore not a claim that the combined architecture is already validated. It is a clearer separation of responsibilities and a testable engineering path: Henry may explore and coordinate; Sofia may enforce admissibility; SAM may preserve epistemic state and authority; independent verification may establish what can be promoted; and explicit release controls may determine what leaves the system.

The architecture should earn each stronger claim through tests at the boundary where that claim matters.

## Evidence and status ledger

| Item | Status |
|---|---|
| John Holder authorship of Henry | Attributed in this collaboration record and in SAM repository documentation |
| SAM architecture and protocol | Existing repository design and implementation; limitations documented there |
| Henry/SAM complementarity | Architectural analysis; not an empirical result |
| SAM-HENRY-001 reference integration | Published in enuminous/SAM |
| Deterministic unit-test cases | Authored and present in repository |
| New Python CI workflow | Published; successful completed run not confirmed in the collaboration record |
| Two actual independent feeler models | Not implemented or evaluated |
| Model-level counterexample benefit | Not measured |
| Persistent Henry-to-SAM A–D integration | Not implemented |
| Kalman retrieval / geometric crawlers / wake-dreamers | Proposed Henry components; not implemented in SAM-HENRY-001 |
| Production security or authorization assurance | Not established |
| Independent audit or replication | Not performed |

## References

1. John Holder, **Henry: The Whole Idea**, architecture description supplied during the collaboration, 30 December 2026.
2. Matthew Chenoweth Wright, **Superpositional Axiomatic Memory (SAM-1.0)**, protocol and reference repository: https://github.com/enuminous/SAM
3. Matthew Chenoweth Wright, **SAM-HENRY-001 — Henry Coordination Layer**, implementation specification: https://github.com/enuminous/SAM/blob/main/HENRY.md
4. SAM-HENRY-001 implementation: https://github.com/enuminous/SAM/blob/main/henry.py
5. SAM-HENRY-001 unit tests: https://github.com/enuminous/SAM/blob/main/test_henry.py
