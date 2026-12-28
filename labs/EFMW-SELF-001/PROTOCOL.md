# EFMW-SELF-001 Protocol

## 1. Objective

Evaluate recursive framework integrity without allowing the framework to certify itself. The unit of analysis is a **claim record** plus its dependency graph, evidence lineage, counterexample log, and revision history.

This is a methodological protocol. It does not assume EFMW is correct and does not treat internal coherence as empirical confirmation.

## 2. Data model

Each claim record should contain:

- `id`: stable identifier;
- `statement`: precise proposition;
- `status`: epistemic status, not a confidence score;
- `depends_on`: claim identifiers used as premises;
- `evidence`: evidence identifiers supporting the claim;
- `counterexamples`: records that challenge the claim;
- `revision`: immutable revision identifier;
- `assumptions`: explicit conditions under which the claim is evaluated.

Each evidence record should contain:

- `id`: stable identifier;
- `source`: source locator or description;
- `parent_evidence`: evidence from which this item derives;
- `method`: acquisition or derivation method;
- `independence_attested_by`: reviewer or process responsible for the independence assessment.

An evidence item is not independent merely because it has a different filename, author label, model, or publication venue. Shared upstream data, copied derivations, common code, common prompts, or common assumptions can create dependence.

## 3. Required tests

### T1 — Dependency integrity
Every dependency must resolve to a known claim. Missing dependencies are errors, not implicit support.

### T2 — Circular-support detection
Detect directed cycles in the claim-dependency graph. A cycle does not prove every claim in it is false; it means the cycle cannot serve as an independent foundation for its own members.

### T3 — Evidence lineage
Compute ancestor closure for each evidence item. Two evidence items with a shared declared ancestor must not be counted as independent replications without an additional, justified independence argument.

### T4 — Counterexample handling
A counterexample must remain visible in the record. A claim with an unresolved admissible counterexample is CONTESTED. Rejection requires a documented reason and reviewer identity; deletion is not an acceptable resolution.

### T5 — Revision integrity
Every revision must preserve its parent revision, change summary, author, timestamp, and test results. A revised claim must be re-evaluated; a changed statement cannot inherit the old status automatically.

### T6 — Auditor self-audit
Record the evaluator's assumptions, test coverage, known failure modes, and independent review results. The evaluator is part of the system under test.

## 4. Acceptance criteria

The reference implementation passes the initial benchmark when it:
1. detects the supplied dependency cycle;
2. detects the supplied shared evidence ancestor;
3. preserves a counterexample as a contested status;
4. identifies missing dependency references;
5. produces deterministic output for frozen inputs.

A pass is limited to these implementation properties and fixtures.

## 5. Adversarial test classes

- **Renaming attack:** duplicate evidence is renamed to appear independent.
- **Lineage truncation:** an upstream source is omitted from declared ancestry.
- **Cycle camouflage:** a cycle is hidden behind an indirect dependency chain.
- **Counterexample laundering:** a counterexample is reclassified without a reasoned disposition.
- **Revision reset:** a new revision discards previous failures.
- **Auditor correlation:** the auditor and framework share the same untested premise.

Version 0.2.0 additionally rejects duplicate claim/evidence identifiers; reports missing claim-evidence and evidence-parent references; reports evidence ancestry cycles; maps missing dependencies to affected claims; and retains counterexample disposition records. A rejection requires rationale, reviewer, timestamp, and at least one valid supporting evidence identifier. This is an auditability requirement, not proof that the rejection rationale is correct. Hidden or omitted provenance remains outside metadata-only detection.

## 6. Reporting template

For every run, publish:
- input dataset hash;
- evaluator version and source commit;
- detected cycles;
- unresolved dependencies;
- evidence pairs with shared ancestry;
- contested claims and counterexample dispositions;
- test results and failures;
- known limitations;
- independent reviewer and review date, if available.

## 7. Non-claims

This protocol does not establish:
- truth of EFMW's foundational propositions;
- independence of sources beyond declared metadata;
- empirical adequacy of any physical or cognitive model;
- consistency of a formal theory beyond the scope of a specified proof;
- consciousness or phenomenal experience in any system.

## 8. Exit condition

The experiment is successful as a method only if it can report a negative result clearly, retain it, and allow an independent party to reproduce it. A framework that cannot be meaningfully challenged has not passed this experiment.
