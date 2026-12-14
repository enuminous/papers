# ORION-LCL-002 — Distributed Memory and Maintenance-Cost Reduction

**Date:** 14 December 2026  
**Status:** Synthetic deterministic pilot executed; human-subject and deployed-system evaluation NOT RUN.

## Question

Can a provenance-preserving external record improve information access and resilience compared with internal-only memory, a conventional archive, and contextual retrieval?

## Design

A deterministic rule-based fixture contains 240 exact-fact tasks. Two thirds include a salient stale/false record. Four arms are compared: internal-only cache; keyword archive; contextual retrieval using current-source metadata; and distributed retrieval with provenance checks and an independent mirror.

Run with Python 3 standard library only:

```bash
python run_orion_lcl002.py
```

The script writes `ORION-LCL-002-RESULTS-2026-12-14.json`.

## Outcomes

Accuracy, answer coverage, unsupported assertions, provenance availability, and a relative cost proxy. Relative cost values are arbitrary model units, not measured energy or human effort.

Adversarial checks vary archive contamination from 0% to 100% and remove the distributed arm's primary backend.

## Results

- Internal-only: 25% accuracy and 25% coverage.
- Keyword archive: 33.33% accuracy; accuracy falls with planted contamination.
- Contextual retrieval: 100% accuracy on this constructed fixture.
- Distributed retrieval: 100% accuracy with both stores; 80% accuracy and coverage after primary-backend removal.

## Interpretation boundary

These outcomes are consequences of the rules used to define each arm. The distributed arm is explicitly given provenance checks and a mirror; its advantage is therefore a design consequence, not an independently discovered effect. The test does not measure human cognition, comprehension, workload, long-term retention, real model performance, actual energy use, or biological lifespan. It is not evidence that external memory extends life or preserves consciousness.

## Next required study

A human-centered evaluation requires a preregistered protocol, consent and privacy review, matched tasks, random assignment, independent scoring, real retrieval systems, cognitive-workload measures, delayed retention, and outage/corruption tests. No such human study is claimed here.
