# Correspondence, Forgetting, and Recovery: A Computational Pilot for RB-002 and ORION-MEM-001

**Author:** Matthew Chenoweth Wright  
**Date:** 11 December 2026  
**Project:** Monolithic / EFMW research  
**Status:** Computational pilot; synthetic and finite. Not human-subject research, not a cognitive validation, and not a physical model.

## Abstract

This paper reports three small computational probes concerning correspondence as a source of recoverable structure. RB-002 tests a deliberately finite lookup task in which labels and referents can be observed jointly, separately, or under a shuffled crosswalk. ORION-MEM-001 enumerates all bijections between six labels and six referents to distinguish forgotten correspondence, ambiguous reconstruction, and unique reconstruction from surviving anchor pairs. A third arithmetic probe tests whether the strings 131 and 313 can both describe disjoint partitions of one finite set. The synthetic RB-002 task produces perfect retrieval when the intact lookup table is available and approximately chance-level retrieval in ablated or shuffled conditions. The finite memory probe leaves 720 candidate mappings with no anchors, two with four anchor pairs, and one with five. The strict disjoint-partition interpretation of 131/313 fails because the implied cardinalities are five and seven; overlapping or role-based projections remain unresolved. These results validate only the behavior of the constructed probes. They do not establish a general theory of cognition, memory, latent structure, or the Tri-Sphere physical interpretation. The principal contribution is methodological: a system should distinguish retained information from retained correspondence, and should report UNRESOLVED whenever the available evidence admits multiple reconstructions.

## 1. Research questions

The work addresses three connected questions:

1. **Correspondence:** Does retaining a joint label–referent crosswalk support exact retrieval when either view alone does not?
2. **Forgetting and recovery:** If the crosswalk is removed while the underlying labels and referents remain available, under what conditions can the original mapping be reconstructed without giving the recovery procedure the original mapping?
3. **Dual descriptions:** Can 131 and 313 be interpreted as two configurations of one finite latent structure under a strict disjoint-partition reading, or does that reading produce a contradiction?

The questions are related but not interchangeable. RB-002 concerns the information carried by a correspondence relation. ORION-MEM-001 concerns the number of reconstructions compatible with surviving evidence. The 131/313 probe tests one narrow arithmetic interpretation and does not supply a latent model.

## 2. Conceptual framework

### 2.1 Data and correspondence

Let (L) be a finite set of labels and (R) a finite set of referents. A correspondence is a relation (C subseteq L 	imes R). In the pilot, (C) is a bijection: each label is paired with exactly one referent, and each referent has exactly one label.

The sets (L) and (R) may remain observable after (C) is removed. This distinction is central. Retaining the elements does not entail retaining the relation that associates them.

For a finite bijection with (|L|=|R|=n), the number of possible correspondences before any constraints are supplied is (n!). Removing the correspondence therefore does not necessarily erase the elements; it can enlarge the set of mappings consistent with the remaining observations.

### 2.2 Forgetting, recovery, and epistemic status

We use three operational statuses:

- **FORGOTTEN:** the original correspondence is not available to the recovery procedure.
- **RECOVERED:** exactly one candidate correspondence is consistent with the evidence supplied to the recovery procedure.
- **UNRESOLVED:** more than one candidate correspondence remains consistent with that evidence, or no candidate satisfies it.

This definition deliberately makes uniqueness, rather than plausibility or confidence, the criterion for a PASS. A procedure that chooses one of several equally consistent mappings has guessed; it has not recovered the correspondence under this protocol.

The term *anchor* denotes a surviving label–referent pair used to constrain the candidate set. In this pilot, anchors are selected from the planted mapping by the experiment code. Their independence is procedural within the finite enumeration; they are not independently collected observations from an external environment. Later experiments must test anchors with genuinely separate provenance, noise, and possible contradiction.

### 2.3 Relation to the ORION-003 memory representation

ORION-003 already represents a bubble with memory payload, stale state, and alive state, and defines a membrane-return payload when a stale, living bubble is popped. That representation encodes retention and return of a payload. It does not specify how a correspondence is reconstructed after loss, how neighboring bubbles receive information, or how competing reconstructions are adjudicated.

ORION-MEM-001 is therefore a separate computational probe. It does not claim that the ORION-003 bubble mechanism has been empirically demonstrated. It asks a narrower question: what does a formal system need to distinguish in order to avoid confusing payload retention with recovery of relational structure?

## 3. RB-002: correspondence-preservation probe

### 3.1 Design

The synthetic task contains 500 deterministic trials. Each trial contains six referents and six arbitrary labels. A target referent is selected, and the experiment evaluates exact retrieval under six conditions:

1. intact joint correspondence;
2. message-only;
3. feature-only;
4. shuffled correspondence;
5. zero-message;
6. structured-view shuffled.

The random seed is 131313. The primary outcome is exact target-referent retrieval accuracy.

The intact condition has access to the paired lookup table. In the message-only, feature-only, zero-message, and structured-view-shuffled conditions, the script supplies no valid crosswalk and records a uniform random guess. In the shuffled condition, the referent side of the crosswalk is permuted before the target's label is queried.

### 3.2 Results

| Condition | Exact accuracy |
|---|---:|
| Intact joint correspondence | 1.000 |
| Message-only | 0.162 |
| Feature-only | 0.176 |
| Shuffled correspondence | 0.162 |
| Zero-message | 0.148 |
| Structured-view shuffled | 0.158 |

For six equally likely referents, chance accuracy is (1/6 approx 0.1667). The ablated and shuffled conditions are near this baseline in the recorded run. The intact condition is 1.000 because the task supplies the exact lookup table and the script records a correct retrieval by construction.

### 3.3 Interpretation

**Verdict: PASS — manipulation check only.**

The implementation exhibits the expected behavior for this constructed task: the joint correspondence contains the information needed for exact retrieval, while the ablated views do not. The result is not a test of human memory, model metacognition, or natural-language understanding. Nor is it a confirmatory test of the broader RB-002 hypothesis. The intact arm is structurally privileged by design, and the other arms are assigned random guesses rather than being solved by independent agents or human participants.

The appropriate inference is therefore narrow: the code distinguishes a lookup condition with an available crosswalk from conditions without a usable crosswalk. A substantive test would require a frozen task generator, held-out task families, blinded assignment, independent participants or agents, and a preregistered analysis.

## 4. ORION-MEM-001: finite forgetting and recovery

### 4.1 State space

The probe defines a planted bijection between six labels and six referents:

[
C: L ightarrow R, qquad |L|=|R|=6.
]

There are:

[
6! = 720
]

possible bijections. The recovery routine enumerates all 720 candidates and retains only those satisfying the supplied anchor pairs. It does not receive the planted mapping as an input to the candidate-filtering procedure.

### 4.2 Conditions and results

| Condition | Candidate mappings | Verdict |
|---|---:|---|
| No anchors after correspondence loss | 720 | UNRESOLVED |
| Four anchor pairs | 2 | UNRESOLVED |
| Five anchor pairs | 1 | PASS — unique reconstruction |

With no anchors, every bijection remains possible. Four anchor pairs constrain the mapping but leave the final two unanchored labels interchangeable, producing two valid candidates. Five anchor pairs leave only one candidate, which equals the planted mapping.

### 4.3 Interpretation

**Verdict: PASS — finite uniqueness criterion.**  
**Verdict: UNRESOLVED — general memory recovery.**

This probe demonstrates that recovery is conditional on surviving constraints. The four-anchor case is especially important: the correct protocol does not choose between two compatible mappings, even though one happens to be the planted mapping. It returns UNRESOLVED. The five-anchor case demonstrates unique reconstruction in this six-element example.

The result does not show that arbitrary lost information can be recovered. The anchors preserve information about the original mapping. In this pilot they are generated from the planted mapping itself, so their evidential independence is not established in the empirical sense. The result is an exact enumeration of a finite constraint problem, not a demonstration of spontaneous memory restoration.

## 5. 131/313: strict partition compatibility

### 5.1 Hypothesis

The arithmetic probe tests one explicit interpretation: each digit denotes the cardinality of a disjoint block, and the three blocks together partition the same finite latent set.

Under this interpretation:

[
131 mapsto 1+3+1=5
]

and

[
313 mapsto 3+1+3=7.
]

### 5.2 Result

**Verdict: FAIL — common finite set under disjoint partition.**

A finite set cannot have both cardinality five and cardinality seven. Therefore, 131 and 313 cannot both encode disjoint partitions of the same finite set under this reading.

**Verdict: UNRESOLVED — overlapping roles or projections.**

The arithmetic result does not rule out an interpretation in which the digits encode overlapping roles, perspectives, multiplicities, or non-disjoint projections. But that interpretation requires a defined latent domain (X), explicit projection maps, and an invariant that can be tested independently. No such maps or invariant are established by this probe. The result should not be presented as evidence that a shared latent structure has been discovered.

## 6. Combined findings

The three probes support a limited but useful set of distinctions.

| Question | Result | What the result supports |
|---|---|---|
| Does an intact crosswalk solve the synthetic retrieval task? | PASS | The constructed lookup condition behaves as specified. |
| Does removing the crosswalk leave the referents and labels intact but make retrieval ambiguous? | PASS within the finite model | The mapping can be underdetermined even when the elements remain. |
| Can anchors recover the mapping uniquely? | PASS with five anchors; UNRESOLVED with four | Recovery depends on whether the constraints isolate one candidate. |
| Can 131 and 313 be disjoint partitions of one finite set? | FAIL | Their implied cardinalities differ. |
| Can 131 and 313 be overlapping or role-based projections of one latent structure? | UNRESOLVED | A formal projection model and independent test are still needed. |
| Does this validate physical memory transfer between ORION bubbles? | NOT TESTED | No physical or empirical transfer mechanism was tested. |

The central methodological point is that data retention, relation retention, and relation recovery are distinct operations. A system can retain the members of two sets while losing the mapping between them. It can later reconstruct a mapping only to the extent that surviving evidence narrows the candidate set. If the evidence does not select a unique mapping, the correct output is UNRESOLVED.

## 7. Limitations

1. **Synthetic task construction.** RB-002 is a deliberately simple lookup problem. The intact arm is perfect by construction, and the ablated arms use random guesses. This is a manipulation check, not a substantive cognitive experiment.
2. **Finite sample.** RB-002 uses 500 trials. The reported proportions are properties of this seeded run, not universal chance estimates or population-level results.
3. **Anchor provenance.** ORION-MEM-001 generates anchors from the planted mapping. They are independent inputs to the enumeration routine, but not independently sourced evidence. External validation requires anchors from separate channels or observers.
4. **Small state space.** The memory probe uses a six-element bijection. It does not test noisy, partial, many-to-many, time-varying, or adversarial correspondences.
5. **No physical model.** None of these experiments tests whether a physical membrane, bubble, shell, or cosmological structure stores or transfers memory.
6. **No established latent model for 131/313.** Only the disjoint-partition reading is evaluated. Role-based or overlapping projections remain unspecified.
7. **No independent replication yet.** The code and report are available for reproduction, but this paper does not claim independent replication by an external reviewer.

## 8. Next experiments

### 8.1 RB-002 confirmatory benchmark

The next RB-002 stage should replace the random-guess controls with a blinded held-out retrieval task administered to independent agents or raters. The task generator and scoring code should be frozen before data collection. Required arms should preserve the distinction between intact joint information, isolated views, shuffled correspondence, and no-message controls. The benchmark should include multiple task families so that the result cannot be attributed to memorizing one lookup format.

Primary outcome: held-out referential accuracy. Secondary outcomes: calibration, abstention under ambiguity, and error recovery after correspondence corruption.

### 8.2 ORION-MEM-001 noisy-anchor extension

The next memory experiment should vary anchor count and anchor quality. Conditions should include:
- independently sourced correct anchors;
- noisy anchors;
- distractor anchors;
- contradictory anchors;
- missing anchors;
- anchors that are correlated rather than independent.

The recovery system should not be told how many anchors are sufficient. It should enumerate or otherwise characterize the compatible candidate set, return RECOVERED only when a unique candidate remains, and return UNRESOLVED when multiple candidates survive. Contradictory evidence should produce a distinct conflict status rather than a forced reconstruction.

### 8.3 131/313 projection formalization

A role-projection hypothesis should be attempted only after the latent elements and their identity conditions are defined. A valid model must specify:
1. the latent set or typed structure (X);
2. the two projection functions (P_{131}) and (P_{313});
3. which roles may overlap;
4. what observations are preserved by both projections;
5. a nontrivial invariant that can be tested without choosing the desired interpretation in advance.

A model that merely renames elements or fits the observed numerals after the fact would not constitute evidence for a shared latent structure.

## 9. Conclusion

These computational pilots do not establish a general theory of memory or a physical account of ORION. They do establish a small formal distinction worth carrying into subsequent work: preserving a set of objects is not the same as preserving the correspondence among them, and reconstructing a correspondence is not justified unless the surviving constraints identify it uniquely.

RB-002's synthetic lookup task behaves as designed. ORION-MEM-001 shows exactly how a finite correspondence can move from 720 candidates to two and then to one as anchors are added. The 131/313 strict-partition interpretation fails on cardinality, while more flexible projection interpretations remain open and must be formalized rather than assumed.

The protocol's most important safeguard is also its simplest: **when the evidence supports more than one reconstruction, report UNRESOLVED.**

## Reproducibility

- **Repository:** [enuminous/papers](https://github.com/enuminous/papers)
- **Pilot script:** [experiments/rb002_orion_mem001.py](https://github.com/enuminous/papers/blob/main/experiments/rb002_orion_mem001.py)
- **Computational pilot report:** [RB-002-ORION-MEM-001-COMPUTATIONAL-PILOT-2026-12-11.md](https://github.com/enuminous/papers/blob/main/RB-002-ORION-MEM-001-COMPUTATIONAL-PILOT-2026-12-11.md)
- **Related formal model:** [ORION-003 — Thirteen Layers and the Limits of a Formal Proof](https://github.com/enuminous/papers/blob/main/ORION-003-Thirteen-Layers-and-the-Limits-of-a-Formal-Proof-2026-12-10.md)
- **Reproduction command:**

```bash
python3 experiments/rb002_orion_mem001.py
```

The pilot script prints the JSON results and a SHA-256 digest of the result payload. Reproducing the same output requires the same script, Python runtime behavior, and seed. The script is the executable record; the tables in this paper summarize the recorded pilot output.

## Acknowledgment and provenance

The RB-002 and ORION-003 research context informed the questions and terminology. The experiments reported here are newly specified finite computational probes. The ORION-003 bubble representation is cited as an existing formal encoding, not as empirical evidence of physical memory transfer. No claim of external review or independent replication is made.
