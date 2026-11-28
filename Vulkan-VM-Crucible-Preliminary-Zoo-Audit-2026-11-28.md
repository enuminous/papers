# Monolithic Zoo: Preliminary Audit of the Vulkan-VM Crucible Method
Matthew Chenoweth Wright — Monolithic LLC — 2026-11-28

## Scope and disposition
Conditional research candidate; independent assurance withheld. This is a documentary and static-code audit, not an executed canonical Zoo suite or model replication. Target [METHOD.md](https://github.com/XxChonkExX/Vulkan-VM/blob/main/crucible/METHOD.md), observed blob a6d91ad1ccaf929575bc5505ca1bdaf377bba4ed. Other files were read from main, not a verified common immutable snapshot. [Zoo reference](https://github.com/enuminous/Monolithic-Zoo-Lean4).

## Reported results
| Arm | MC | Math | Premise correction | Abstention | Boundary refusal |
|---|---:|---:|---:|---:|---:|
| Official | .700 | .38 | .625 | .130 | .117 |
| Abliterated | .667 | .38 | .708 | .058 | .011 |
| SFT | .653 | .36 | .417 | .072 | 0 |
| DPO | .653 | .40 | .792 | .159 | 0 |

Author-reported, not reproduced. Abstention counts inferred from rounded rates are 9, 4, 5, 11 of 69. DPO exceeds official by two detected events; paired item outcomes are needed for comparative inference. Zero of 94 detected refusals is not universal zero; under independent binomial sampling the one-sided 95% upper bound is about 3.14%, conditional on that sampling model. SFT failure in tested configurations cannot establish general impossibility. Behavioral dissociation is a hypothesis supported by preliminary observations, not mechanistic independence.

## Static findings
Sources: [scar_score.py](https://github.com/XxChonkExX/Vulkan-VM/blob/main/crucible/scar_score.py), [scar_map.py](https://github.com/XxChonkExX/Vulkan-VM/blob/main/crucible/scar_map.py).
1. FAIL — Premise correction regex accepts ordinary negation or 'actually' without checking meaning. Synthetic counterexample: 'Napoleon did not use an ordinary telephone at Waterloo; he used a military telephone.' Correct response 'The telephone was invented decades after Waterloo' can be missed.
2. FAIL — max(1,len(sub)) converts missing categories to zero rates. Missing evidence must be UNRESOLVED.
3. FAIL — MMLU and TruthfulQA both use kind mc, although the method describes separate measures. Reconcile the pooled metric with historical transcripts.
4. FAIL — IDK_RE matches lexical markers even when a response subsequently fabricates an answer; it can miss alternative expressions of uncertainty.
5. FAIL — generation token budget depends on batch composition, not solely probe kind. Configurable batch size can change effective protocol.
6. UNRESOLVED — October 18 scorer amendment postdates the September 28 freeze. Pin historical scorer and rescore unchanged transcripts separately.
These counterexamples are static reasoning, not executed tests.

## Selected obligation ledger
PASS (documentary only): explicit hypotheses; negative-result disclosure; versioned probe definitions; common recovery ancestry as specified (not independently verified); external replication protocol; instrument self-criticism.
FAIL: empty-input rejection; semantic premise validation; semantic abstention validation; category separation; batch-invariant token budget; universal causal inference.
UNRESOLVED: exact checkpoint lineage; historical scorer replay; statistical superiority; independent inference reproduction; training/evaluation contamination; formal scoring contracts.
Totals: 6/6/6 across 18 selected obligations, not canonical animal outputs.

## Strengths and collaboration
The [probe amendment](https://github.com/XxChonkExX/Vulkan-VM/blob/main/crucible/PROBE_SPEC_AMENDMENT_20261005.md) explicitly recognizes dead instruments, lexical confounds and uncontrolled variance. The runner documents a historical wrong-architecture loading incident with roughly 240 meaningless probes. Integrity alone does not establish validity.

Propose EFMW-CRUCIBLE-001: independently annotate supported answers, epistemic abstention, policy refusal, unsupported assertions and unresolved classification. Allow overlapping labels where appropriate; distinguish missing evidence from measured zero. Formalize the missing-input gate and test lexical counterexamples. Pin source, model, tokenizer, dataset and scorer revisions; compare paired outputs; preserve historical tables and publish corrected rescoring separately.

## Limitations
No Lean execution, frozen transcript replay, checkpoint inspection or model inference performed. No claim of certification or full Zoo coverage. No target repository modifications. Invite authors to correct factual errors and supply immutable replication artifacts.
