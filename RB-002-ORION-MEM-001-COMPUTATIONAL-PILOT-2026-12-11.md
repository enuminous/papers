# RB-002 and ORION-MEM-001: Computational Pilot

**Date:** 11 December 2026  
**Status:** Executed deterministic synthetic pilot; not human-subject evidence.  
**Purpose:** Test whether preserving a message–referent correspondence changes recoverability, and whether a lost correspondence can be reconstructed from independent anchors without revealing the original mapping.

## 1. Questions

1. Does an intact joint correspondence support exact retrieval while isolated or shuffled views fall to chance in a deliberately controlled finite task?
2. After correspondence is removed but the data remain, can independent anchors recover it uniquely?
3. Does the procedure correctly return **UNRESOLVED** when more than one correspondence remains consistent?

## 2. RB-002 synthetic probe

### Design

- 500 deterministic trials; six referents and six arbitrary labels per trial.
- The target referent is selected randomly.
- Arms: intact joint correspondence; message-only; feature-only; shuffled correspondence; zero-message; structured-view-shuffled.
- Primary outcome: exact target-referent retrieval accuracy.
- Seed: 131313.
- The intact arm uses the paired lookup table. Ablation arms have no valid crosswalk and make a uniform random guess. The shuffled arm applies a random permutation to the label–referent crosswalk.

### Result

| Arm | Exact accuracy |
|---|---:|
| Intact joint correspondence | 1.000 |
| Message-only | 0.162 |
| Feature-only | 0.176 |
| Shuffled correspondence | 0.162 |
| Zero-message | 0.148 |
| Structured-view shuffled | 0.158 |

Chance is 1/6 = 0.1667. The ablated/shuffled arms are consistent with chance in this finite run; intact is perfect by construction.

**Verdict: PASS — manipulation check only.** The toy task behaves as designed: the crosswalk carries the information required for exact retrieval. This is not evidence that human cognition, a language model, or any real-world system uses the same mechanism. A confirmatory study would need a frozen task generator, independent raters or agents, blinded assignment, pre-registered exclusions, and held-out task families.

## 3. ORION-MEM-001 finite correspondence-recovery probe

### State model

Let the latent correspondence be a bijection (C: L \to R) between six labels and six referents. The observable data remain available after the correspondence is forgotten. Recovery receives only independent anchor pairs; the hidden original mapping is not passed to the recovery procedure.

### Exact enumeration

There are 6! = 720 possible bijections.

| Condition | Consistent mappings | Verdict |
|---|---:|---|
| Correspondence forgotten; no anchors | 720 | UNRESOLVED |
| Four independent anchor pairs | 2 | UNRESOLVED |
| Five independent anchor pairs | 1 | PASS — unique reconstruction |

The four-anchor condition intentionally demonstrates ambiguity: two different mappings satisfy every surviving anchor. The five-anchor condition leaves one possible mapping and it equals the planted mapping.

**Verdict: PASS — finite recovery criterion; UNRESOLVED — general recovery.** The experiment demonstrates the distinction between retention, reconstruction, and epistemic resolution in a six-element bijection model. It does not show that arbitrary lost information can be recovered. Recovery is possible only because independent anchors retain enough information.

## 4. 131/313 dual-view compatibility test

The proposed strict interpretation treats each digit as the cardinality of a disjoint block in a partition of one latent finite set.

- 131 implies 1 + 3 + 1 = 5 elements.
- 313 implies 3 + 1 + 3 = 7 elements.

**Verdict: FAIL — same-set disjoint-partition hypothesis.** The two encodings cannot both be disjoint partitions of the same finite set because their cardinalities differ.

**Verdict: UNRESOLVED — overlapping/role-projection hypothesis.** If the digits denote overlapping roles, perspectives, or projection multiplicities rather than disjoint object counts, the arithmetic contradiction no longer decides the question. That version needs explicit maps from a defined latent structure to each view, plus an independently testable invariant. This pilot does not invent those maps or claim a common latent structure has been found.

## 5. Formal interpretation

This pilot operationalizes three states:

- **FORGOTTEN:** original correspondence is unavailable to the recovery procedure.
- **RECOVERED:** exactly one candidate correspondence satisfies the independent anchors.
- **UNRESOLVED:** zero or multiple candidates satisfy the anchors.

The conservative rule is: never select one mapping when multiple candidates remain. In particular, a system that guesses between the two four-anchor candidates fails the protocol even if its guess happens to match the planted mapping.

## 6. Limitations and next tests

1. The RB-002 pilot is a constructed lookup task with a deliberately perfect intact arm. It tests implementation logic, not a substantive cognitive hypothesis.
2. The 500-trial chance-level outcomes are stochastic finite-sample results; the exact values should not be treated as a universal baseline.
3. ORION-MEM-001 uses a six-element bijection and exact enumeration. Larger, noisy, non-bijective, and temporally changing correspondences remain untested.
4. The next meaningful test is a blinded held-out benchmark in which the recovery system is not told how many anchors are sufficient, and in which distractor anchors, noisy anchors, and contradictory anchors are introduced.
5. No claim is made about the truth of the Tri-Sphere cosmology or about physical memory transfer between bubbles.

## 7. Reproduction

Run:

```bash
python3 experiments/rb002_orion_mem001.py
```

The script prints all metrics and a SHA-256 digest of the JSON result payload. The result is deterministic under Python's documented pseudorandom generator behavior for this script and seed.

