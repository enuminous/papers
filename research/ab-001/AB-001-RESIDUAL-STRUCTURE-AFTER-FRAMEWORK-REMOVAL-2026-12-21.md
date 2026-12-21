# AB-001 — Residual Structure After Framework Removal
## A framework-neutral ablation of EFMW and ORION

**Protocol version:** 0.1.0  
**Date:** 21 December 2026  
**Repository:** enuminous/papers  
**Status:** PROTOCOL DRAFT / SOURCE INVENTORY STARTED / NOT EXECUTED

> **Core question:** What is true about the studied systems when every explanatory construct specific to EFMW and ORION is withheld?

This protocol does not presume that a common substrate exists. It permits survival, reinterpretation, failure, and indeterminacy.

## 1. Research question

After removing EFMW- and ORION-specific terminology, assumptions, scoring rules, architectural commitments, diagrams, and interpretations, which candidate results can be restated using independently defined mathematical or empirical objects and still be derived or reproduced?

The primary estimand is the framework-independent retention set:
\[
\mathcal{R}=\{c\in\mathcal{C}:c\text{ can be stated, checked, and supported without framework-specific premises}\}.
\]
No aggregate retention score will be used until claim inventory, inclusion rules, and weighting are frozen.

## 2. Ablation boundary

### Excluded from primary derivations
- EFMW-specific constructs, metrics, thresholds, scores, and assurance rules.
- ORION-specific architecture, layer assignments, centre/shell/membrane/CRP vocabulary, distributed-focality principle, and source geometry.
- Framework-specific claims that a result demonstrates coherence, corrigibility, recognition, continuity, or physical interpretation.
- Visual resemblance, metaphorical correspondence, and framework-authored interpretation as evidence.
- Any criterion selected after observing the result being evaluated.

These materials may be consulted only in provenance fields. They may not enter framework-neutral derivations.

### Permitted evidence
- Exact source code, data, and executable artifacts.
- Explicit mathematical definitions and proofs.
- Frozen experimental protocols and raw outputs.
- Toolchain and dependency manifests.
- Independent implementations and replications.
- External established mathematics or empirical results, clearly identified.
- Failure records, counterexamples, and null results.

### No semantic laundering
A framework-specific concept may not be retained merely by renaming it. A candidate primitive must have an operational definition understandable without EFMW or ORION. Otherwise classify it as framework-dependent or unresolved.

## 3. Provisional neutral vocabulary

| Symbol | Neutral definition | Required specification |
|---|---|---|
| X | Set of possible states | Membership and equality |
| R | Relation on states or objects | Arity, interpretation, domain |
| T | Transition relation or function | Determinism and domain |
| O | Observation or encoding map | Information retained and omitted |
| M | Record or data structure | Fields and update semantics |
| A | Actor or process identifier | Identity and attribution semantics |
| P | Permission predicate | Authority source and scope |
| E | Evidence object | Content, source, integrity, linkage |

No physical meaning, geometry, agency, consciousness, or temporal ontology is implied.

## 4. Candidate claim inventory — initial, not frozen

| ID | Candidate claim | Neutral form | Initial status |
|---|---|---|---|
| AB-C01 | Exact recovery through a representation | A target f:X→Z factors through O:X→Y iff f is constant on every fiber of O | ANALYTICAL CANDIDATE |
| AB-C02 | Minimum supplementary labels | With an unrestricted decoder, minimum label alphabet size equals the maximum number of distinct target values in an observation fiber | ANALYTICAL CANDIDATE; assumptions to freeze |
| AB-C03 | Continuation after compression | A target next-state function descends through an observation map iff it is constant on observation fibers | ANALYTICAL CANDIDATE |
| AB-C04 | Finite graph encoding | The stated Gray encoding gives a graph isomorphism between C4 □ C4 □ C4 and Q6 | FINITE MATHEMATICAL CANDIDATE |
| AB-C05 | Symmetry obstruction | A specified order-five action on six objects prevents an invariant perfect matching of the stated type | ANALYTICAL CANDIDATE; exact action to formalize |
| AB-C06 | Experimental lead-time effect | EXP-001 reports median paired gain +16.5 timesteps on 40 held-out synthetic seeds | SOURCE-REPORTED; no independent rerun here |
| AB-C07 | Benign-pulse false alarms | EXP-002 reports failure of its frozen whole-run false-alarm gate; 66/80 benign-pulse runs alarmed | SOURCE-REPORTED |
| AB-C08 | Mean-drift comparison | EXP-003 reports +41.5 timestep median paired gain under its specified synthetic mean-drift comparison | SOURCE-REPORTED; scope-limited |
| AB-C09 | Conflict-record preservation | Adding a conflict record can preserve source records under specified data-structure semantics | DESIGN CANDIDATE; implementation/test required |
| AB-C10 | Attribution and reversibility | A derived record can retain source links and be superseded without destructive overwrite | DESIGN CANDIDATE; implementation/test required |
| AB-C11 | Cross-domain common substrate | The candidates above arise from one common mathematical structure | NOT ESTABLISHED; do not presume |

Candidate means eligible for assessment, not accepted.

## 5. Source inventory and provenance

### ORION source inspected
Source: [ORION Framework 1.0](https://github.com/enuminous/papers/blob/main/research/orion-framework/ORION-FRAMEWORK-1.0-DISTRIBUTED-FOCALITY-REPRESENTATION-CONTINUATION-2026-12-20.md)  
Observed file blob: 0203efd3fb07e443d0e2c55fcacd21ef79953c5c.

The source distinguishes source architecture, formal translation, finite computational surrogates, prototypes, and unestablished physical interpretations. It explicitly states that the framework is not a validated physical theory. AB-001 does not treat source vocabulary as neutral premises.

### EFMW source inspected
Source: [EXP-001–003 evidence index](https://github.com/enuminous/EFMW-EXP-001/blob/main/EVIDENCE_INDEX.md)  
Protocol: [EXP-001 analysis freeze](https://github.com/enuminous/EFMW-EXP-001/blob/main/ANALYSIS_PLAN.md).

The evidence index reports:
- EXP-001: median paired gain +16.5 timesteps on 40 held-out synthetic seeds.
- EXP-002: FAIL on the frozen whole-run false-alarm gate; 66/80 benign-pulse runs alarmed.
- EXP-003: PASS on the specified synthetic mean-drift comparison; median paired gain +41.5 timesteps.
- Exploratory variance-fault extension: 41/80 versus 77/80 actionable warnings for the stated arms.
- Broad robustness, real-world performance, and physical confirmation remain unresolved.

The analysis plan specifies held-out seeds 1001–1040, endpoints, criteria, reporting, failure classes, and a no-rescue rule. These are protocol-specific choices and are not imported as general evaluation rules.

### Joint proposal inspected
Source: [ORION–EFMW Research Specification 001](https://github.com/enuminous/papers/blob/main/research/ORION-EFMW-001-Eight-Point-Witness-Boundary-and-Information-Preserving-Release-2026-12-14.md).

It separates a geometric hypothesis from an epistemic data-structure proposal and marks the geometric construction unverified. AB-001 will not infer that the two tracks share a mathematical law. Record-preservation behavior is eligible for independent implementation testing; geometric claims require explicit primitive definitions first.

## 6. Analysis protocol

### Stage A — Claim extraction
1. Freeze candidate claims and exact source locations.
2. Separate definitions, theorems, computational observations, empirical claims, design requirements, and interpretations.
3. Record dependencies and assumptions.
4. Identify artifacts needed for independent reproduction.
5. Keep framework vocabulary out of neutral claim statements except provenance fields.

### Stage B — Independent restatement
For each candidate, specify objects, domains, definitions, assumptions, conclusion, proof/test method, and known counterexamples. A reviewer must be able to assess it without knowing the originating framework.

### Stage C — Independent derivation or reproduction
Use proof reconstruction for mathematical claims, a second implementation for computational claims, frozen-input replay for experimental claims, and adversarial tests for design claims. A source report is not a new independent reproduction.

### Stage D — Representation sensitivity
Where meaningful, test alternative encodings, relabelings, equivalent representations, perturbations, boundary cases, and counterexamples. State exactly what is representation-dependent.

### Stage E — Cross-claim synthesis
Only after individual claims are classified, test whether shared structure is supported. Candidate relations must be explicit maps, equivalences, implications, or counterexamples. Similar vocabulary is not a relation.

## 7. Frozen dispositions

- **PASS:** the exact neutral claim is proved or frozen test criteria are met.
- **FAIL:** a valid counterexample or frozen failure criterion defeats the claim.
- **INCONCLUSIVE:** evidence is insufficient or required source/definition is missing.
- **NOT RUN:** no qualifying derivation or execution has occurred.
- **SOURCE-REPORTED:** a source reports a result, but AB-001 has not independently reproduced it.
- **OUT OF SCOPE:** the claim cannot be evaluated within this protocol.

Do not convert SOURCE-REPORTED into PASS without independent evidence. Do not convert missing evidence into FAIL. Criterion changes require a new protocol version.

## 8. Initial assessment — desk review only

1. The factorization/fiber criterion appears capable of standing independently as a general mathematical statement. Reconstruct its proof without framework terminology.
2. The Gray-code graph isomorphism is a finite combinatorial claim and can be checked independently.
3. The symmetry obstruction is eligible only after the group action and object set are explicit.
4. EXP-001–003 are protocol-specific experimental claims, not general facts about monitoring. Both positive and negative outcomes must remain visible.
5. Information-preserving record behavior is an implementable software-design claim and can be tested without geometric interpretation.
6. A unified substrate has not been demonstrated. Current sources do not justify collapsing all candidates into one theory.

**No AB-001 test has been run. No independent proof reconstruction has been completed. This is not a successful ablation report.**

## 9. Acceptance criteria

AB-001 may be called **completed as a desk ablation** only when the candidate inventory is frozen; every included claim has a neutral statement; dependencies and provenance are recorded; every claim has a disposition and reason; exclusions are listed; and no framework-specific premise enters a neutral derivation.

It may be called **computationally reproduced** only for claims with fresh independent execution and preserved outputs.

It may be called **mathematically verified** only for claims with complete proofs checked in a declared proof environment, with exact versions and build evidence.

It may be called **independently reviewed** only after an identified reviewer reproduces the relevant work and their scope and findings are recorded.

No aggregate “framework survival percentage” will be reported. Such a score would require arbitrary claim weighting and obscure differences between theorems, experiments, design requirements, and interpretations.

## 10. Execution queue

| Priority | Task | Required artifact | Current disposition |
|---|---|---|---|
| 1 | Reconstruct fiber factorization theorem in neutral notation | Proof note / Lean file | NOT RUN |
| 2 | Independently enumerate Gray-code graph correspondence | Script, exhaustive output, hashes | NOT RUN |
| 3 | Specify and prove six-object symmetry obstruction | Explicit action and proof | INCONCLUSIVE pending formal action |
| 4 | Reproduce EXP-001 frozen comparison from raw inputs | Run log, environment, per-seed output | SOURCE-REPORTED |
| 5 | Preserve EXP-002 failure and EXP-003 scope limits | Evidence table | SOURCE-REPORTED |
| 6 | Implement non-destructive conflict-record model | Minimal implementation and adversarial tests | NOT RUN |
| 7 | Test alternative encodings and perturbations | Sensitivity report | NOT RUN |
| 8 | Assess whether any cross-claim relation is warranted | Synthesis/counterexample note | NOT RUN |

## 11. Non-claims

AB-001 does not claim EFMW or ORION are false; that either framework is validated by a surviving lemma; that the candidates share one ontology or physical substrate; that mathematical representation establishes physical reality; that information preservation establishes consciousness, personhood, or agency; or that prior source-reported experiments have been independently reproduced here.

The ablation tests dependence of claims on frameworks. It does not adjudicate the total value, authorship, or future usefulness of either framework.

## 12. Version history

- **0.1.0 — 2026-12-21:** Initial protocol and source inventory. EFMW and ORION source documents inspected; candidate claims listed; no AB-001 execution or independent reproduction claimed.
