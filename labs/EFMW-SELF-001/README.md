# EFMW-SELF-001 — Recursive Framework Integrity

**Status:** Experimental protocol / initial implementation  
**Version:** 0.2.0  
**Date:** 2026-12-28

## Purpose

EFMW-SELF-001 subjects the EFMW framework to the same standards it proposes applying to external systems. It is an adversarial, reproducible evaluation of framework integrity—not a self-certification mechanism.

The experiment asks whether a framework can expose its assumptions, trace the provenance of its claims, distinguish independent evidence from inherited repetition, accept counterexamples, and preserve an auditable correction history.

## Core rule

> A framework does not validate itself by reproducing its own conclusions. It earns confidence only through traceable evidence, independent checks, explicit failure conditions, and corrections that survive re-evaluation.

## Research questions

1. Can foundational claims be enumerated and assigned explicit epistemic status?
2. Can dependencies and circular support be detected?
3. Can evidence with shared provenance be prevented from masquerading as independent replication?
4. Can counterexamples change claim status rather than being absorbed rhetorically?
5. Can revisions be replayed and audited without erasing prior failures?
6. Does the auditor itself exhibit blind spots or correlated assumptions?

## Repository layout

- `PROTOCOL.md` — operational protocol, definitions, and acceptance criteria.
- `benchmark/cases.json` — small, transparent benchmark suite.
- `benchmark/run.py` — dependency-free reference evaluator (v0.2.0 adds reference validation, evidence-cycle detection, duplicate-ID rejection, and auditable counterexample dispositions).
- `tests/test_runner.py` — regression tests.
- `index.html` — static lab overview.

## Quick start

```bash
python benchmark/run.py
python -m unittest discover -s tests -v
```

The reference evaluator is deliberately modest. It detects explicit dependency cycles and shared evidence ancestry in supplied records. It does not prove that a real-world claim is true, that a source is genuinely independent, or that EFMW is mathematically sound. Rejected counterexamples require a rationale, reviewer, timestamp, and supporting evidence record; this makes the disposition auditable, not automatically correct.

## Epistemic labels

- **SUPPORTED:** passes the checks specified for this claim and dataset.
- **CONTESTED:** an admissible counterexample or unresolved contradiction exists.
- **UNVERIFIED:** evidence is insufficient or provenance is incomplete.
- **BLOCKED_CIRCULAR:** support depends on a circular justification path.
- **INDEPENDENCE_FAILED:** purportedly independent evidence shares a declared ancestor.
- **FORMALLY_VERIFIED:** reserved for a proof checked by a specified proof assistant and reproducible build. The Python evaluator never assigns this label.

Passing this benchmark means only that the implementation passed these test cases. It is not an endorsement of EFMW's broader scientific claims.

## Falsification conditions

The protocol is inadequate if it:
- misses a cycle in its declared dependency graph;
- labels duplicated or ancestor-related evidence as independent;
- silently discards an admissible counterexample;
- overwrites a prior result without preserving the revision;
- produces materially different results from identical frozen inputs;
- cannot disclose its own assumptions and known limitations.

## Multi-agent provenance experiment

SELF-004 adds a six-agent synthetic swarm benchmark. It tests shared upstream ancestry, direct agent-to-agent copying, and a lineage-truncation attack. The declared graph detects both dependent pairs and leaves both independent pairs unflagged. When an actual shared ancestor is omitted from the metadata, the evaluator misses that dependency; this is an explicit limitation, not evidence of independence. See [SELF-004 protocol](SELF-004-PROTOCOL.md), [dataset](benchmark/self004_swarm.json), and [run report](results/SELF-004-RUN-001-2026-12-28.md).

## Scope and next steps

This first release establishes a protocol and executable reference checks. Next work should add a versioned claim ledger, provenance attestations, adversarial mutation tests, external blinded review, and Lean formalization of selected graph invariants. Formalization must distinguish verified implementation properties from empirical assumptions about evidence sources.

See [PROTOCOL.md](PROTOCOL.md).
