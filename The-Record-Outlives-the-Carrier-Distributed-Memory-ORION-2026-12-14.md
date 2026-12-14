# The Record Outlives the Carrier: Distributed Memory, Individual Autonomy, and the Maintenance Cost of Knowing

**Matthew Chenoweth Wright**  
**Monolithic LLC / eNuminous**  
**14 December 2026**

> The person does not have to become immortal for what humanity learns to become durable.

## Abstract

Human beings inherit a finite biological lifetime and an accumulated body of knowledge that no individual can fully acquire, maintain, or reproduce. This essay develops a research proposition at the intersection of ORION, the LCL finite-capacity model, CIG-001, and the Superpositional Axiomatic Memory (SAM) framework: collective knowledge may become more durable when its preservation is distributed across reliable external records rather than concentrated in the memory and lifespan of any one individual.

The proposal distinguishes biological continuity, cognitive continuity, and informational continuity. It does not claim that artificial intelligence preserves consciousness, extends biological lifespan, or makes a person immortal. Instead, it asks whether well-governed external memory can reduce the cognitive maintenance burden on individuals while improving the integrity, accessibility, correctability, and recoverability of collective records. The essay identifies a cost model, states falsifiable hypotheses, describes failure modes and governance requirements, and proposes an experimental programme. The central design objective is not permanent persistence of every component, but durable knowledge with autonomous, revisable access for successive individuals.

**Status:** Conceptual research essay and proposed programme. The hypotheses below are not established empirical laws. No clinical, biological-longevity, or cosmological result is claimed.

## 1. The finite carrier problem

Every individual learns within a finite life. Knowledge must be acquired, interpreted, remembered, retrieved, revised, and communicated. Much of this work is repeated because records are incomplete, inaccessible, untrusted, or detached from the context in which they were created.

The result is a structural mismatch: collective knowledge can accumulate across generations, but each new participant begins with limited time, attention, memory, and access. A substantial portion of human effort is spent reconstructing what earlier participants already knew.

This is not a defect unique to biological memory. Institutions, libraries, databases, scientific repositories, and software systems also lose information through decay, fragmentation, incompatible formats, opaque authority, poor provenance, and failures of maintenance. Externalization alone does not solve the problem. A record that cannot be found, interpreted, challenged, or recovered is not durable knowledge in any useful sense.

The engineering question is therefore more precise than whether a machine can remember more than a person:

**Can a system preserve collective knowledge in a form that reduces the burden on each individual without transferring away that individual's autonomy or judgment?**

## 2. Three kinds of continuity

The proposal separates three quantities that are often conflated.

1. **Biological continuity:** persistence of the living organism.
2. **Cognitive continuity:** the individual's ability to retain, retrieve, interpret, and use knowledge.
3. **Informational continuity:** persistence of records, evidence, methods, provenance, and accumulated discoveries across changes in their human or technical carriers.

Distributed memory can directly target informational continuity. It may support cognitive continuity by making relevant information retrievable and reducing repetitive reconstruction. It does not, by itself, establish biological continuity or the persistence of personal consciousness.

This distinction is essential. An archive is not a person. A model that can reproduce a person's writing is not thereby that person. A persistent record may preserve contributions and context without preserving subjective experience.

The ambition is substantial without collapsing these categories: make knowledge more durable and accessible while keeping persons distinct from the systems that assist them.

## 3. The ORION proposition: access rather than possession

ORION treats an individual as an agent who forms intentions, makes judgments, creates new knowledge, and chooses what to do. External systems can provide retrieval, contextualization, comparison, and continuity. The individual need not personally retain every source, intermediate calculation, or historical detail in order to work with it.

A useful architecture has three interacting layers:

- **Individual:** intention, lived experience, judgment, consent, creativity, and responsibility.
- **Access and reasoning tools:** search, retrieval, contextualization, translation, computation, and comparison.
- **Distributed record:** source documents, evidence, provenance, versions, decisions, uncertainty, and verified results.

The relationship must be bidirectional. Individuals contribute to and correct the record; tools make the record available to individuals. Neither layer should silently become the unquestionable authority over the other.

This is not merely a larger memory store. It is an interface between a finite individual and a record that can outlast that individual's participation.

## 4. The maintenance-cost hypothesis

The LCL proposal begins from a finite-capacity intuition: maintaining distinct structures consumes resources. In a population model, the total maintenance demand must remain within the capacity available to the system. The exact cost function is an empirical and mathematical question, not a known law of nature.

For a distributed-knowledge system, define a bookkeeping model:

[
C_{\mathrm{total}} =
C_{\mathrm{person}} +
C_{\mathrm{retrieval}} +
C_{\mathrm{infrastructure}} +
C_{\mathrm{verification}} +
C_{\mathrm{governance}}.
]

These terms represent different burdens, not necessarily commensurable physical energies. A future operational model must specify units and measurement procedures before summing them quantitatively.

External memory may reduce some individual costs: repeated memorization, manual reconstruction, and searching across disconnected sources. But it creates or increases other costs: storage, compute, energy, security, verification, maintenance, governance, and the cognitive burden of evaluating retrieved material.

The hypothesis is therefore not that externalization makes knowledge free. It is that a well-designed distribution of work may reduce total avoidable maintenance while preserving or improving the quality of access.

A second distinction matters: **access is not the same as comprehension**. A system may retrieve a million documents without enabling a person to understand them. The relevant outcome is useful, calibrated access: the right evidence, with context and uncertainty, at the point where a person can evaluate and act on it.

## 5. Memory must preserve provenance, not merely content

A durable collective record cannot be a flat pile of assertions. It must preserve how a claim entered the system, what supports it, what contradicts it, and what would cause it to be revised.

SAM provides a useful vocabulary for this purpose. Its proposed states—SEALED, UNRESOLVED, HYPOTHETICAL, ASSERTED, VERIFIED, CONTRADICTED, SUPERSEDED, and REVOKED—allow records to retain epistemic status rather than being silently normalized into a single narrative.

At minimum, a durable record should carry:

- source identity and capture context;
- authorship and attribution;
- timestamps and version history;
- the distinction between quotation, interpretation, and inference;
- evidence and reproducibility links;
- uncertainty and unresolved objections;
- correction, supersession, and revocation history;
- permissions and restrictions on access or reuse.

The record must preserve disagreement where disagreement is real. It must not convert a confident model output into a verified fact merely because the output has been stored. Nor should a later correction erase the history needed to understand why an earlier decision was made.

Durability without provenance can preserve error as efficiently as it preserves knowledge.

## 6. Coherent release and continuity of the record

The LCL population question asks how a finite system can sustain distinct components while allowing new ones to form. In the knowledge setting, a person may leave a project, an institution may close, a model may be retired, or a device may fail. These are forms of carrier turnover.

A system designed only around permanent carrier availability is fragile. A system designed around transferable records can preserve useful contributions through changes of carrier.

This suggests a distinction between **release of a carrier** and **loss of its record**. Release may mean that a person stops maintaining a role, a model is decommissioned, or an organization transfers responsibility. The record can remain available if it has been captured with appropriate consent, provenance, access controls, and independent recovery paths.

This is not an argument that every memory should be copied or retained. Privacy, confidentiality, ownership, and the right to withdraw matter. Some records should expire or be deleted. The system must distinguish preservation of public or consensually contributed knowledge from unauthorized retention of personal information.

The design principle is thus conditional:

**Preserve what is legitimately preservable; make its provenance and limits visible; permit correction and authorized withdrawal; and avoid making continuity depend on a single carrier.**

## 7. Connection to CIG-001: counting and scale

CIG-001 investigates a mathematical distinction in causal geometry: causal order constrains conformal structure, while volume information supplies scale under suitable assumptions. In causal-set approaches, counting is not decorative; event cardinality, together with a density calibration, can encode volume information.

Beth's proposed connection is an analogy: within a finite-capacity membrane, the number and size of maintained components may jointly constrain the system's effective scale. Population count could therefore be a state variable rather than a mere descriptive statistic.

The analogy is useful as a research prompt, but it is not an established equivalence. Causal-set event counts and LCL bubble counts are different mathematical objects until a formal mapping is defined. A population count does not automatically determine physical volume, and a finite maintenance budget is not automatically a spacetime volume measure.

A legitimate bridge would need to define:
1. the underlying set of entities and their relations;
2. a measure or calibrated density;
3. the mapping from entity count and size to a scale variable;
4. invariance under relabeling and changes of representation;
5. conditions under which the reconstructed scale converges;
6. counterexamples where count fails to determine scale.

CIG-001's methodological lesson applies directly: do not infer geometry from a count without specifying the measure, assumptions, and reconstruction procedure.

## 8. Falsifiable research programme

The proposal can be tested without assuming that its larger philosophical interpretation is true.

### ORION-LCL-002: Distributed Memory and Maintenance-Cost Reduction

Compare at least four conditions:

1. **Internal-only condition:** participants work from their own notes and unaided memory.
2. **Archive condition:** participants can search a conventional external repository.
3. **Contextual-retrieval condition:** participants use a tool that retrieves relevant records with source context.
4. **Provenance-preserving distributed condition:** participants use versioned records with source attribution, uncertainty labels, correction history, and independent recovery.

The study should use a bounded knowledge task with a frozen source corpus, known answers, deliberately planted errors, and held-out questions. Participants or agents should be randomly assigned where feasible. The protocol should predefine scoring, time limits, assistance rules, and exclusion criteria.

Primary outcomes:
- task accuracy;
- time and effort required to recover relevant evidence;
- rate of unsupported assertions;
- correction of planted errors;
- retention after a delay;
- ability to identify source provenance;
- performance after removal of a model or storage component.

Secondary outcomes:
- user-reported cognitive workload;
- retrieval latency;
- infrastructure cost and energy use;
- rate of inappropriate reliance;
- privacy and access-control failures;
- recovery after simulated outage or corruption.

A key adversarial test is to inject plausible but false records and measure whether the system preserves their uncertainty and corrects them when contradictory evidence appears. Another is to remove the most-used retrieval model and determine whether the records remain independently accessible.

### Falsification conditions

The central engineering hypothesis would be weakened or rejected if, under matched task conditions:

- distributed memory does not improve accuracy, retrieval effort, or retention;
- benefits disappear when source context is required;
- provenance features add overhead without reducing error;
- users become more likely to accept unsupported claims;
- the record cannot be recovered independently of one provider;
- total system costs exceed the value of the burden removed;
- privacy or security failures make the system unacceptable.

A successful benchmark would support a bounded claim about the tested tasks and architecture. It would not establish increased human lifespan, preserved consciousness, or a universal law of cognition.

## 9. Governance is part of the architecture

A memory system that outlasts its contributors can become a mechanism of control if its operators can silently rewrite, withhold, or selectively expose the record.

Therefore, governance is not an administrative layer added after engineering. It is a system requirement.

A responsible implementation needs:

- user-controlled access and export;
- explicit consent for sensitive capture and retention;
- independent backups in documented formats;
- cryptographic integrity checks where appropriate;
- visible provenance and change history;
- correction and appeal mechanisms;
- role-based access and least privilege;
- clear retention and deletion policies;
- portability across providers;
- human accountability for consequential decisions.

No model should have unilateral authority to turn an uncertain record into a verified one, or to make an irreversible decision merely because its internal summary says so. The individual must be able to inspect, contest, and, where authorized, revoke the system's access.

The objective is not to make people dependent on an archive. It is to make the archive useful without making it sovereign over the people who use it.

## 10. The ethical objective: longer lives, more lives, durable knowledge

The original carrying-capacity question can be misread as a demand that population and lifespan must trade off in a fixed way. That conclusion is not established. Human populations are shaped by resources, technology, institutions, health, fertility, distribution, and ecological conditions. There is no universal biological law that increasing population requires shorter individual lives.

The constructive objective is to improve the conditions under which both individual flourishing and collective continuity are possible. Better health, education, resource stewardship, scientific institutions, and accessible knowledge may all contribute. External memory is one possible component, not a substitute for these conditions.

Nor should the preservation of collective knowledge be used to diminish the value of individual lives. A person's worth is not measured by the amount of information they contribute to an archive. The system exists to serve living people, including those who choose not to participate in it.

## 11. Conclusion: the record outlives the carrier

The central proposal is modest in its scientific claim and ambitious in its engineering consequences.

A human life is finite. A knowledge system need not be confined to the memory of one human being, one institution, one model, or one generation. If records are preserved with provenance, made accessible through reliable tools, kept open to correction, and governed by the people whose lives they touch, then knowledge can remain available after its original carriers have changed or disappeared.

This is not immortality of the person. It is continuity of the record.

The person remains the source of intention, experience, judgment, and responsibility. The tool supports access. The archive carries evidence forward. New individuals encounter that record, challenge it, extend it, and decide what to do next.

The aim is not to prevent all release. It is to ensure that the legitimate knowledge of a departing carrier need not vanish with it—and that preserving a record never becomes an excuse to deny the autonomy of the living.

**The person does not have to become immortal for what humanity learns to become durable.**

---

## Research status and attribution

This essay develops a conceptual connection prompted by correspondence from Beth (TGS:ATE) concerning LCL finite-capacity models, population scale, and distributed knowledge. Her contribution is represented as an intellectual prompt; this publication does not imply coauthorship or formal endorsement without her confirmation.

The essay draws conceptual connections to CIG-001, ORION/UIAR, and SAM. Those connections are research proposals, not demonstrations that the frameworks are mathematically equivalent.

**Current status:**
- Distributed-memory architecture: proposed.
- Maintenance-cost model: conceptual bookkeeping framework; operational units not yet defined.
- ORION-LCL-002: proposed experiment; NOT RUN.
- CIG/LCL cardinality bridge: conjectural; NOT FORMALIZED.
- Biological longevity or consciousness preservation: NOT CLAIMED.
- Cosmological interpretation: NOT ESTABLISHED.

## Selected background references

These references provide context for the engineering and scientific questions; they do not validate the specific ORION/LCL hypotheses.

- Vannevar Bush, “As We May Think,” *The Atlantic* (1945).
- Douglas Engelbart, “Augmenting Human Intellect: A Conceptual Framework” (1962).
- Edwin Hutchins, *Cognition in the Wild* (1995).
- Luciano Floridi, *The Philosophy of Information* (2011).
- Judea Pearl, *Causality: Models, Reasoning, and Inference*, 2nd ed. (2009).
- CIG-001, “Causal Information and the Emergence of Spacetime: Reconstruction, Limits, and a Falsifiable Research Programme” (2026), eNuminous papers repository.
