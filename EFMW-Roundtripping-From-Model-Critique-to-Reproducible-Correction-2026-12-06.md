# EFMW Roundtripping from Model Critique to Reproducible Correction

**Matthew Chenoweth Wright · Monolithic LLC · December 6, 2026**

Methods paper and retrospective analysis of public audit records

## Abstract

When a research claim passes from one model or reviewer to another, what should come back? In the EFMW research program, *roundtripping* began as a way to carry an argument between language models for criticism. This paper describes its development into an audit workflow in which a reviewer can return an executable check, an observed discrepancy, and revised wording for the original claim. Three public cases illustrate different outcomes. A Lagrangian audit recovered the interaction magnitudes of 360 scalar equations and exposed a sign mismatch in each. A fresh calculation from Garret Sutherland’s archived EXP-003 observations recovered a median gain of 41.5 steps under mean drift and a loss of 61.5 steps under an exploratory variance fault. A synthetic master-reference experiment found identical decisions from the EFMW and conventional comparison procedures across 8,192 configurations. Together these cases document an engineering practice for finding exactly which part of a claim survives scrutiny. Its performance relative to equally resourced audit workflows remains an open empirical question.

## 1. What makes the trip round?

In an early public exchange I carried a proposed P versus NP argument between Millie and Grok. A critic could ask for a missing lemma, and the authoring side could attempt a derivation. That exchange produced a record of objections, assumptions, and replies. It also exposed a risk. Two models can elaborate the same unsupported premise until both treat it as settled. The November 30 corrigendum withdrew the program’s historical claims to have verified Millennium Prize solutions and retained a separately bounded local-search result. The conversational transcript and the correction serve different purposes. Reading them together shows why a return trip needs an evidence standard. [Original Grok–Millie exchange](https://enuminous.substack.com/p/roundtripping-p-np-betwen-grok-and) · [Public corrigendum, EP-003](https://github.com/enuminous/EFMW/blob/ccc20bcea59412f00ae5e6f66b5a6def066b1574/review/ERROR_PROPAGATION_CORRIGENDUM_2026-11-30.md)

I use **roundtripping** here for a procedure that returns to the *same identifiable claim* after another person or tool has examined it. On the outward trip, the author fixes the source, states the proposition and names what would count against it. On the return trip, the reviewer supplies the observation, how to reproduce it, and which assumptions it used. The author then records what a reader may still conclude. A second model can expose an ambiguity. A proof checker can settle a proposition about an encoding. An outside investigator can change a fault condition and measure the consequence. Each supplies a different kind of evidence.

## 2. Three public audit returns

### 2.1 A formula can preserve the magnitude and reverse the sign

The EFMW Lagrangian audit asked whether a candidate action generated a historical catalogue of field equations. Starting from the equations and integrating them to produce a matching potential would have built agreement into the test. Instead, the audit generated the candidate potential from a frozen rule for pairs and triples of fields, differentiated it, and compared the result with a separate parse of the source equations. The comparison covered 585 displayed statements, including 360 scalar statements. [Full audit and comparison criteria](https://github.com/enuminous/EFMW-Lagrangian/blob/83f9d2ec03e055c6cd09aa6359189161ad1571f6/audit/FULL_AUDIT.md)

For all 360 scalar statements, the interaction magnitudes agreed after the declared identifications of coefficients and curvature terms. Yet under the frozen metric signature the candidate gives $\Box_g\phi_a-\partial U/\partial\phi_a=0$, while the historical equations use the opposite potential sign. One Lean certificate per statement establishes the magnitude identity. A second establishes the generic sign mismatch, for 720 explicit scalar certificates. The kernel checks the emitted polynomial propositions. The Python translation from historical text into those propositions remains an assumption a reviewer can inspect. [Certificate definitions and parser boundary](https://github.com/enuminous/EFMW-Lagrangian/blob/83f9d2ec03e055c6cd09aa6359189161ad1571f6/docs/FORMAL_SCOPE.md)

The return changed the publishable sentence. “The action generates the historical equations” became “the candidate recovers the scalar interaction magnitudes under specified identifications, and the literal potential signs disagree.” Both results point back to the same source lines. The corrigendum consequently requires downstream users to identify the action, convention and variation on which a claimed equivalence depends. [Correction record, EP-002](https://github.com/enuminous/EFMW/blob/ccc20bcea59412f00ae5e6f66b5a6def066b1574/review/ERROR_PROPAGATION_CORRIGENDUM_2026-11-30.md)

### 2.2 A reproduced advantage can reverse when the fault changes

Garret Sutherland reproduced the frozen EXP-003 comparison between a monitor that averages signed residuals and a baseline that averages absolute residuals. He also supplied a four-arm comparison and an exploratory variance-fault extension. The extension kept the original thresholds and used the same degradation seeds. It asked a different question about a signal whose fluctuations can grow while opposite signs cancel. Sutherland supplied the execution record and per-seed outputs. The subsequent archive review separately checked the submitted data. [Sutherland’s public reproduction and stress-test package](https://github.com/enuminous/EFMW-EXP-001/blob/628f860d3ed8d2ecd46896a45793547d0a6daad9/EXP-003/audits/2026-10-28-garret/README.md)

| Archived condition, 80 paired seeds each | Signed monitor, actionable alerts | Baseline, actionable alerts | Median paired lead difference, signed minus baseline |
| --- | ---: | ---: | ---: |
| Original mean drift | 77/80 | 65/80 | +41.5 steps |
| Exploratory variance fault | 41/80 | 77/80 | −61.5 steps |

For this paper I recalculated the table from the public CSV. An alert is actionable when it falls at or after fault onset and before failure. Its lead is the number of steps remaining until failure. The frozen scoring rule assigns −999 to every other outcome. Within each condition I subtracted baseline lead from signed-monitor lead for each matched seed and took the median of those 80 differences. The penalty makes the result sensitive to missed detections, which is why the table also gives unpenalized counts. This calculation uses the archived observations and leaves the original simulation and calibration intact. [Per-seed observations](https://github.com/enuminous/EFMW-EXP-001/blob/628f860d3ed8d2ecd46896a45793547d0a6daad9/EXP-003/audits/2026-10-28-garret/attachments/per_seed.csv) · [Archive checker](https://github.com/enuminous/EFMW-EXP-001/blob/628f860d3ed8d2ecd46896a45793547d0a6daad9/EXP-003/audits/2026-10-28-garret/verify_summaries.py)

The frozen mean-drift result stands. What changed was the scope of the claim about early warning. A reader choosing a monitor now has a reason to ask whether the expected fault produces a sustained shift in one direction or growing variation around the same center. The exploratory test supplies a counterexample to a blanket ranking. Performance on an actual deployment still requires measurements from that setting.

### 2.3 An equally informed comparison can remove the apparent advantage

In EFMW-SAM-PQ-002, A. Beth Jones of TGS:ATE / ORION supplied the conceptual starting point. An inventory can compare its entries against a master reference to discover an omission, while an agreed procedure must allow correction of the reference itself. I formalized and implemented the bounded comparison for Monolithic. The experiment enumerated actual, reference, observed and revoked inventories over three assets, with two possible review states. This gave $8^4 \times 2 = 8{,}192$ configurations. [Protocol, attribution and results](https://github.com/enuminous/SAM/blob/2e8d4b68b85b61bd875e74257b4ce865f93839ae/experiments/EFMW-SAM-PQ-002/REPORT.md)

Against an observation-only baseline, the reference check prevented 637 unsafe authorizations at the cost of 875 additional false rejections in the enumeration. A conventional comparator received the same reference, observations and policy and used sorted-list comparison. It returned the same disposition as the SAM procedure in **all 8,192 configurations**. An inaccurate reference could still omit a revoked asset. The evidence therefore supports the value of the extra information under the modeled conditions. It establishes no decision advantage specific to the EFMW implementation. The enumeration gives equal weight to configurations and supplies no estimate of their frequency in service. [Machine-readable results](https://github.com/enuminous/SAM/blob/2e8d4b68b85b61bd875e74257b4ce865f93839ae/experiments/EFMW-SAM-PQ-002/results.json)

## 3. What the stack contributes

The case studies used different programs. Their common feature is the path from a result back to the sentence that depended on it. An auditor can implement that path with the following record.

| Record | What a later reviewer needs |
| --- | --- |
| Original claim | The exact proposition, its source revision, assumptions and intended scope. |
| Test | The criterion for agreement or failure, the comparator, and any inputs shared by the author and reviewer. Record whether the test was frozen or exploratory. |
| Observation | The actual output and its provenance, including enough data, code or proof material to check the stated result. Identify who executed each step. |
| Returned claim | The wording now supported, the contradiction or open obligation, and the dependent assertions that require revision. Preserve the earlier version. |

The Zoo’s alternative coverage report implements part of this discipline. It distinguishes PASS, FAIL, UNRESOLVED and N/A, retains missing evidence as unresolved, and identifies conclusions blocked by an unmet dependency. Its deliberately incomplete ME-007 example carries 46 unresolved operation rows. A reviewer can see the missing work immediately. The November corrigendum applies the same principle to publication. A contradicted premise blocks a claim that requires it, while an independently supported conclusion can stand. Both mechanisms rely on someone identifying the relevant dependencies in the first place. [Zoo coverage rules and example](https://github.com/enuminous/Monolithic-Zoo-Lean4/blob/b12200364f7d1424c4d9cdfbe20fff4d52de379d/ALTERNATIVE_REPORT.md) · [Corrigendum and propagation rules](https://github.com/enuminous/EFMW/blob/ccc20bcea59412f00ae5e6f66b5a6def066b1574/review/ERROR_PROPAGATION_CORRIGENDUM_2026-11-30.md)

## 4. Relation to prior work and limits

Multi-agent debate already uses repeated exchanges among language models to improve answers. Software provenance systems such as in-toto already let a recipient verify how an artifact moved through a supply chain. EFMW draws on familiar practices of criticism, provenance, formal checking and experimental replication. Its contribution here is a particular way of using them together, with an explicit obligation to carry the result back into the research record. A reader can inspect both the artifact that passed a check and the human claim that had to change. [Du et al., ICML 2024](https://proceedings.mlr.press/v235/du24e.html) · [Torres-Arias et al., USENIX Security 2019](https://www.usenix.org/conference/usenixsecurity19/presentation/torres-arias)

These three cases were selected to illustrate a sign error, a boundary on experimental performance, and equivalence to a conventional control. They provide no denominator for estimating how often EFMW catches errors. A comparative test would give reviewers the same frozen claims, evidence access and time budget, then score their returned claims against independently adjudicated defects. Useful outcomes would include false acceptance, false rejection, whether corrections reach dependent claims, and reviewer time. Until such a comparison is run, the case for roundtripping rests on corrections that readers can inspect and reproduce.

## Conclusion

At the end of a roundtrip a reader should be able to ask *what can you write now, and which observation supports it?* In these audits the answers were a magnitude agreement with a sign defect, a monitoring advantage limited by the fault model, and a reference check that an equally informed conventional method matched exactly. Each answer tells the next investigator what can be reused and where a new test must begin.
