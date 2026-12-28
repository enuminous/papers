# When Agreement Is Not Evidence: Adversarial Auditing of Recursive Frameworks and Multi-Agent Epistemic Independence

## EFMW-SELF-001 through SELF-004: protocol, attacks, repairs, and a six-agent provenance benchmark

**Author:** Matthew Chenoweth Wright, Monolithic LLC  
**Date:** 28 December 2026  
**Status:** Research paper / experimental report  
**Programme:** EFMW-SELF-001 — Recursive Framework Integrity  
**Implementation and experiment records:** [EFMW-SELF-001 lab](https://github.com/enuminous/papers/tree/main/labs/EFMW-SELF-001)

---

## Abstract

Multi-agent systems can produce apparently strong agreement while relying on shared upstream information, copied derivations, common assumptions, or inherited errors. Counting agreeing agents is therefore not equivalent to counting independent confirmations. This paper reports a sequence of adversarial experiments designed to test an auditor for recursive framework integrity and evidence provenance. The programme began with a small reference evaluator for claim-dependency cycles, evidence ancestry, missing references, counterexamples, and deterministic output. An adversarial attack (SELF-002) exposed concrete software defects, including unvalidated references, inadequate evidence-cycle reporting, duplicate-identifier overwrite, and counterexample-disposition laundering. A repair (SELF-003) addressed the tested defects; eight targeted probes passed, although a clean independent CI execution was not established. A subsequent six-agent synthetic benchmark (SELF-004) tested shared roots, direct copying, and deliberate lineage truncation. The declared graph correctly represented four expected pairwise relationships. When a shared ancestor was removed from the metadata, the auditor could no longer detect the hidden dependency. This is an information-boundary result: graph algorithms cannot recover provenance that is absent from their inputs. The paper proposes a three-valued independence outcome—DEPENDENT, INDEPENDENCE-ESTABLISHED-WITHIN-SCOPE, and UNDETERMINED—and argues that multi-agent protocols must authenticate provenance completeness before interpreting agreement as corroboration. These experiments demonstrate bounded implementation behavior, not the truth of EFMW, real-world independence of any agent, or the validity of any scientific proposition.

**Keywords:** epistemic independence; multi-agent systems; provenance; recursive self-audit; correlated evidence; counterexample handling; adversarial testing; evidence lineage; AI assurance.

---

## 1. Introduction

A system may produce multiple outputs that agree with one another and still possess only one effective source of information. Several agents may consume the same upstream document, inherit a common prompt, share training-derived assumptions, copy an intermediate derivation, or repeat an error introduced earlier in a workflow. If their outputs are later counted as independent corroboration, the apparent strength of the evidence is overstated.

This problem is not limited to AI swarms. It appears wherever evidence items are treated as independent because they have different names, authors, processes, or publication surfaces while their causal histories remain shared.

The central question of this research programme is:

> What can an auditor legitimately infer about independence from the provenance records it can inspect, and how should it behave when those records are incomplete?

The EFMW-SELF-001 programme addresses this question by subjecting a small auditor to attacks before using it to make claims about larger systems. The governing principle is that a framework must not certify itself merely by reproducing its own conclusions. It must expose dependencies, preserve counterexamples, report failure conditions, and distinguish observed evidence from assumptions.

The programme proceeds through four stages:

1. **SELF-001:** establish a minimal executable framework-integrity evaluator.
2. **SELF-002:** attack the evaluator with adversarially mutated records.
3. **SELF-003:** repair the observed defects and run targeted regression probes.
4. **SELF-004:** test multi-agent epistemic independence using a six-agent synthetic provenance graph, including an omitted-lineage attack.

The result is deliberately narrower than a general theory of intelligence or knowledge. It is an empirical and methodological examination of what this particular evaluator detects under specified inputs.

## 2. Concepts and distinctions

### 2.1 Agreement

Agreement means that two or more agents produce the same or compatible proposition. Agreement is a property of outputs. It does not, by itself, reveal how those outputs were produced.

### 2.2 Derivational independence

Two derivations are independent relative to a specified scope when neither depends on the other's output and they do not share a relevant information source, premise, data-generating process, or other dependency that would make their agreement correlated for the proposition under examination.

Independence is therefore scoped. Two agents may use different computational methods but share the same source data. They may use different source documents that both reproduce one upstream report. Conversely, two derivations may share general background knowledge without sharing the particular evidence relevant to the claim. A useful protocol must state which dependencies matter for the question being tested.

### 2.3 Declared provenance and actual provenance

Declared provenance is the lineage represented in the records supplied to the auditor. Actual provenance is the causal history of the evidence and derivation, including dependencies that may not have been recorded.

A metadata auditor can inspect declared provenance. It cannot automatically infer every unrecorded dependency. A missing edge is not evidence that no edge exists.

### 2.4 Recursive self-audit

A recursive framework is one that can inspect or modify aspects of its own operation. A self-auditor is itself part of the system under evaluation. Its output must therefore be treated as a bounded result, not as an unquestionable authority.

The evaluator in this paper is a small reference implementation. It is not a general epistemology engine and does not establish the truth of claims.

## 3. SELF-001: the initial evaluator

The initial EFMW-SELF-001 reference evaluator was designed to examine a compact claim ledger and evidence graph. Its principal checks included:

- directed cycles in claim dependencies;
- shared declared evidence ancestry;
- unresolved counterexamples;
- missing claim dependencies;
- deterministic output for frozen inputs.

The protocol distinguished internal consistency from empirical confirmation. It reserved the labels SUPPORTED and FORMALLY_VERIFIED from automatic assignment by the Python evaluator. The implementation could identify certain structural defects; it could not establish scientific truth, source independence, or formal proof validity.

This distinction is essential. A system may be internally coherent while resting on false premises. A dependency graph may be acyclic while its sources are correlated. A counterexample record may be complete while its rejection is mistaken. Passing a structural check does not validate the underlying proposition.

## 4. SELF-002: attack the auditor

### 4.1 Method

SELF-002 applied adversarial mutations to in-memory copies of frozen input records while leaving evaluator version 0.1.0 unchanged during the attack. The purpose was to test whether the evaluator detected malformed or strategically altered provenance and whether it could preserve counterexamples.

### 4.2 Findings

| Attack | Expected behavior | Observed behavior |
|---|---|---|
| Claim cites nonexistent evidence | Report missing claim-evidence reference | Missed |
| Claim depends on nonexistent claim | Map missing dependency to affected claim | Partial: missing ID listed, affected claim not mapped |
| Counterexample marked rejected without justification | Keep disposition auditable and unresolved | Missed: contested status could be cleared |
| Evidence ancestry contains a cycle | Report malformed evidence graph | Missed: traversal terminated but no cycle diagnostic |
| Shared upstream source omitted from metadata | Do not infer independence from labels | Not detectable from supplied metadata |
| Duplicate claim ID | Reject duplicate identifier | Missed: dictionary construction overwrote a record |

The missing-dependency logic contained a mapping defect: it compared claim identifiers against a list of missing dependency identifiers. It could conservatively leave the claim unverified, but it did not produce the required claim-to-error relationship.

The counterexample handling exposed a more serious methodological weakness. A bare disposition label could remove a counterexample from the contested set without a rationale, reviewer, timestamp, or supporting record. That made counterexample laundering possible.

### 4.3 Verdict

**SELF-001 evaluator v0.1.0 failed the adversarial audit.**

The attack did not refute EFMW or any external proposition. It demonstrated that the evaluator had concrete false negatives and a counterexample-disposition bypass. The correct response was to preserve the negative result and repair the implementation, not to reinterpret the test as a pass.

The detailed attack record is available in [SELF-002-RUN-001](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/results/SELF-002-RUN-001-2026-12-28.md).

## 5. SELF-003: repair and targeted re-evaluation

### 5.1 Remediation

Evaluator version 0.2.0 added the following checks:

- rejection of duplicate or invalid claim and evidence identifiers;
- explicit mapping of missing dependencies to affected claims;
- validation of claim-to-evidence references;
- validation of evidence-parent references;
- explicit detection of evidence ancestry cycles;
- retention of counterexample disposition records;
- continued contested status when a rejection lacks rationale, reviewer, timestamp, or valid supporting evidence.

The rejection-record requirement improves auditability. It does not prove that the rationale is correct, that the reviewer is independent, or that the cited evidence supports the rejection.

### 5.2 Targeted probe results

Eight targeted adversarial probes were reported as passing:

| Probe | Result |
|---|---|
| Missing dependency mapped to affected claim | PASS |
| Missing claim evidence detected | PASS |
| Missing evidence parent detected | PASS |
| Evidence ancestry cycle detected without recursion failure | PASS |
| Unjustified counterexample rejection remains contested | PASS |
| Complete rejection record is auditable | PASS |
| Duplicate claim IDs rejected | PASS |
| Duplicate evidence IDs rejected | PASS |

The original frozen fixture continued to expose its claim cycle, contested counterexample, missing dependency, and shared declared evidence ancestry.

### 5.3 Qualification

These were targeted executable probes against the committed v0.2.0 logic and frozen fixture. They were not an independently provisioned clean-environment CI execution of the full committed unittest suite. The distinction is material and must remain in the result record.

**Verdict:** the specific SELF-002 software defects exercised by the targeted probes were remediated. Broad auditor robustness was not established.

The detailed record is [SELF-003-RUN-001](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/results/SELF-003-RUN-001-2026-12-28.md).

## 6. SELF-004: six-agent synthetic provenance benchmark

### 6.1 Research question

Can a metadata auditor distinguish agreement supported by shared information ancestry from agreement produced by separate declared derivations—and can it recognize when missing lineage prevents a conclusion?

### 6.2 Synthetic design

Six synthetic agents, A1 through A6, each assert the same proposition P. Four upstream roots are used. The benchmark includes two dependent pairs and two independent pairs in the declared graph.

| Agent | Declared derivation ancestry | Relationship of interest |
|---|---|---|
| A1 | SRC-X | Shares root with A2 |
| A2 | SRC-X | Shares root with A1 |
| A3 | SRC-Y | Separate root from A1/A2 and A5 |
| A4 | SRC-Z | Source copied by A6 |
| A5 | SRC-W | Separate root from A3 |
| A6 | Descends from A4's evidence | Direct agent-to-agent copying |

The benchmark evaluates four pairs:

| Pair | Synthetic ground truth | Expected graph result |
|---|---|---|
| A1 / A2 | Dependent | Flag |
| A1 / A3 | Independent in the declared synthetic model | Do not flag |
| A4 / A6 | Dependent | Flag |
| A3 / A5 | Independent in the declared synthetic model | Do not flag |

The synthetic ground truth is known to the benchmark designer. It is not information available to a metadata-only auditor unless represented in its inputs.

### 6.3 Declared-lineage result

The executable ancestry-graph check returned the four expected relationships: A1/A2 dependent, A1/A3 not flagged, A4/A6 dependent, and A3/A5 not flagged.

This demonstrates that the declared graph structure represents the benchmark's intended dependencies and that the ancestry rule identifies both a common upstream root and a direct ancestor-descendant relationship.

It does not establish real-world independence. In this synthetic model, “not flagged” means only that the declared graph contains no relevant shared ancestor for that pair.

### 6.4 The lineage-truncation attack

The adversarial mutation removes SRC-X from A2's declared evidence-parent list while leaving the benchmark's hidden ground truth unchanged. A1 and A2 still share an actual upstream source in the synthetic scenario, but the auditor no longer receives that relationship in the graph.

The metadata-only check consequently no longer flags A1/A2.

This is the central result of SELF-004:

> An auditor cannot infer a hidden dependency from a provenance graph that omits the dependency.

The outcome must not be described as a successful independence finding. It is a case of insufficient information. The graph has become incomplete, and the correct epistemic response is abstention.

The benchmark and full record are available in the [SELF-004 protocol](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/SELF-004-PROTOCOL.md), [dataset](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/benchmark/self004_swarm.json), and [run report](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/results/SELF-004-RUN-001-2026-12-28.md).

### 6.5 Execution qualification

The SELF-004 report records a direct executable ancestry-closure check against the frozen graph and the truncation mutation. It explicitly does not claim a clean independent execution of the complete committed Python evaluator or its unittest suite. The result is a targeted graph-behavior check, not a comprehensive software certification.

## 7. A three-valued model of epistemic independence

A binary independent/dependent label is insufficient when provenance may be incomplete. We propose three outcomes:

### 7.1 DEPENDENT

A relevant shared ancestor, copied derivation, common source, or other dependency is established within the declared and authenticated scope.

This outcome should identify the dependency path or shared source that triggered the classification.

### 7.2 INDEPENDENCE-ESTABLISHED-WITHIN-SCOPE

The required provenance records are available and authenticated for the defined scope, and the audit finds no relevant shared dependency under the stated independence criteria.

This is a bounded conclusion. It does not mean that the agents share no background knowledge, training data, or assumptions of any kind. The scope must be explicit.

### 7.3 UNDETERMINED

Provenance is missing, incomplete, unauthenticated, contradictory, or too coarse to decide. This is the appropriate outcome for the SELF-004 lineage-truncation mutation.

The three-valued model prevents a common inference error:

[
\text{No detected dependency} \not\Rightarrow \text{independence established}
]

A system should not treat the absence of a recorded edge as proof that no edge exists.

## 8. Implications for agentic swarm protocols

The experiments suggest that multi-agent systems should treat provenance as a first-class part of the task protocol, not as optional metadata added after agents agree.

### 8.1 Preserve input and derivation histories

Each agent should retain a traceable record of:
- source identifiers and source versions;
- prompt and task specification versions;
- retrieved documents and relevant excerpts;
- intermediate agent messages used as inputs;
- tools, datasets, code, and model versions where relevant;
- timestamps and execution identifiers;
- transformations performed between source and conclusion.

Sensitive information should be handled through appropriate access controls; provenance integrity does not justify unrestricted disclosure.

### 8.2 Record agent-to-agent influence

If one agent consumes another agent's conclusion, the resulting derivation must record that edge. A copied result must not be counted as an independent replication merely because it was generated by a different model instance or under a different agent name.

### 8.3 Authenticate provenance completeness

A declaration that a record is complete is not enough for high-stakes assurance. Where feasible, use append-only logs, signed execution records, source hashes, controlled capture of tool inputs, and independent audit of the collection process.

Hashes can help establish that two byte sequences are identical or that a recorded artifact has not changed. A hash alone does not establish independent origin, truthful capture, or completeness of a source history.

### 8.4 Separate consensus from corroboration

A swarm should report at least:
- number of agents agreeing;
- number of distinct derivation paths;
- number of distinct relevant source roots;
- known shared dependencies;
- unknown or unauthenticated provenance;
- whether any agent copied another's conclusion;
- whether the conclusion survived an independently designed challenge.

Six agreeing agents with one shared root are not six independent confirmations.

### 8.5 Preserve disagreement and counterexamples

Agents should not silently discard dissenting results. Counterexamples should have stable identifiers and retain their original content, disposition history, reviewer, rationale, and supporting evidence. Rejection should be reversible and auditable.

### 8.6 Prevent circular corroboration

An agent must not cite a conclusion that ultimately depends on its own prior output as independent support. A provenance graph should expose cycles and indirect return paths, not merely direct copying.

### 8.7 Use external challenge

For consequential claims, at least one challenge path should be designed independently of the agent group whose consensus is being evaluated. This may include blinded replication, separately sourced data, independent code, or a human reviewer with access to the primary evidence.

## 9. Threat model and failure modes

The experiments identify several relevant threats:

1. **Common-source correlation:** multiple agents derive from the same upstream source.
2. **Direct copying:** one agent's output becomes another agent's apparent confirmation.
3. **Lineage truncation:** a relevant upstream edge is omitted.
4. **Identifier collision:** duplicate IDs cause records to overwrite or become ambiguous.
5. **Reference corruption:** claims cite missing evidence or dependencies.
6. **Counterexample laundering:** a challenge is marked rejected without an adequate auditable disposition.
7. **Cycle camouflage:** indirect dependency cycles are not reported.
8. **Attestation correlation:** reviewers or processes responsible for certifying independence share the same assumptions or incentives.
9. **Source capture failure:** logs omit inputs, retrievals, or intermediate transformations.
10. **Scope ambiguity:** “independent” is asserted without specifying which sources, methods, or assumptions are allowed to be shared.

No single graph algorithm addresses all of these threats. Structural checks, authenticated records, external review, and explicit scope definitions are complementary requirements.

## 10. Limitations

This work has important limitations.

First, the benchmark is synthetic. It does not measure the independence of any real-world AI agents, and its ground truth is constructed by the experiment designer.

Second, the evaluator inspects declared provenance. It cannot discover an omitted source, hidden prompt, unlogged message, shared training influence, or undocumented human intervention from graph metadata alone.

Third, the SELF-003 and SELF-004 execution records are targeted checks, not a clean independent CI run of the complete repository test suite. The full implementation should be independently executed from a fresh checkout with environment details and artifact hashes recorded.

Fourth, the independence definition is task-relative. Shared background knowledge may or may not be relevant depending on the claim. Future versions must specify the dependency scope and test whether different scopes produce defensible classifications.

Fifth, a validly structured rejection record is not proof that a counterexample was correctly rejected. Reviewer independence, competence, incentives, and evidence quality require separate assessment.

Sixth, this paper does not establish EFMW's broader mathematical, physical, cognitive, or philosophical propositions. It reports a bounded audit-method experiment.

## 11. Next experiments

The following work would materially strengthen the programme:

1. **Clean reproducibility run:** execute the full evaluator and test suite from a fresh checkout; record Python version, environment, commit, dataset hashes, and complete output.
2. **Property-based graph testing:** generate varied directed graphs, including nested cycles, disconnected components, self-loops, malformed references, and adversarial ordering.
3. **Mutation coverage:** measure whether each specified defect class is detected by at least one test and whether mutations are rejected for the intended reason.
4. **Authenticated provenance trial:** create a controlled six-agent workflow with signed input and message logs, then test whether the captured history is complete.
5. **Blinded independent derivation:** give agents separately acquired primary evidence and prevent inter-agent exchange until conclusions are frozen.
6. **Partial-overlap benchmark:** vary the proportion of shared sources and measure how the independence classification changes.
7. **Attestation attack:** simulate reviewers who share an upstream assumption or incentive and test whether the protocol exposes the correlation.
8. **Formal specification:** encode selected graph invariants in a proof assistant, keeping formal proof of the implementation property separate from empirical claims about the completeness and truthfulness of provenance records.

## 12. Conclusion

The sequence from SELF-001 through SELF-004 supports a modest but important conclusion.

An auditor must itself be audited. The first implementation failed targeted adversarial tests. The tested software defects were then repaired, and eight targeted probes passed, subject to the explicit absence of a clean independent CI execution. A six-agent synthetic benchmark showed that declared shared ancestry and copying can be detected by graph analysis. It also showed that deliberate omission of a shared ancestor defeats metadata-only detection.

The lesson is not that multi-agent agreement is useless. It is that agreement must be interpreted in light of its causal history. Independent confirmation is a property of derivations and evidence pathways, not a count of agent identities or repeated outputs.

A trustworthy swarm protocol must therefore preserve provenance, authenticate its completeness where possible, detect declared dependencies, retain counterexamples, and abstain when the record is insufficient.

**The governing rule is simple: absence of a detected dependency is not proof of independence. When provenance is incomplete, the correct result is UNDETERMINED—not consensus.**

---

## Reproducibility and artefacts

The experiment records and reference implementation are maintained in the EFMW-SELF-001 lab:

- [Lab overview and quick start](https://github.com/enuminous/papers/tree/main/labs/EFMW-SELF-001)
- [Protocol](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/PROTOCOL.md)
- [Reference evaluator](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/benchmark/run.py)
- [SELF-002 attack report](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/results/SELF-002-RUN-001-2026-12-28.md)
- [SELF-003 repair report](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/results/SELF-003-RUN-001-2026-12-28.md)
- [SELF-004 protocol](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/SELF-004-PROTOCOL.md)
- [SELF-004 dataset](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/benchmark/self004_swarm.json)
- [SELF-004 run report](https://github.com/enuminous/papers/blob/main/labs/EFMW-SELF-001/results/SELF-004-RUN-001-2026-12-28.md)

## Authorship and AI assistance

This paper was prepared with AI assistance using repository records and experiment descriptions available on 28 December 2026. The author is responsible for reviewing the claims, methods, source records, and final manuscript before external academic or commercial submission. No peer-review acceptance, institutional endorsement, or independent replication is claimed.
