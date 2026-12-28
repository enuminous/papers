# SELF-004 — Multi-agent epistemic independence benchmark

## Question
Can a metadata auditor distinguish six agents that agree on proposition P because they independently derived it from agents whose agreement is correlated by shared information ancestry?

## Design
Six synthetic agents A1–A6 each assert the same proposition. The frozen dataset contains four upstream roots:
- A1 and A2 derive from SRC-X (shared ancestry).
- A3 derives from SRC-Y.
- A4 derives from SRC-Z.
- A5 derives from SRC-W.
- A6 copies A4, creating a direct derivation dependency.

The benchmark's declared independence pairs include two dependent pairs and two independent pairs. Ground truth is encoded separately from the evaluator input for scoring. This is a synthetic oracle, not information available to a real auditor.

## Attack mutation
A separate mutation removes SRC-X from EV-A2's declared parent list while leaving the hidden synthetic ground truth unchanged. The metadata-only evaluator is expected to miss this omission. That is not a successful independence finding; it is a demonstrated observability boundary.

## Metrics
- True positive: dependent pair flagged by declared lineage.
- False negative: dependent pair not flagged.
- True negative: independent pair not flagged.
- False positive: independent pair flagged.
- Hidden-lineage detection: whether omitted ancestry is detected (expected: no, without external evidence).

## Acceptance criteria
1. Detect both declared dependent pairs.
2. Leave both declared independent pairs unflagged.
3. In the truncation mutation, report that metadata is insufficient rather than certify independence.
4. Preserve a clear distinction between synthetic ground truth and what the evaluator can observe.

## Interpretation
A shared root or copy edge is sufficient to defeat a claim of independent derivation for this benchmark. Distinct agent identities, model instances, prompts, or output wording do not establish independence.

The experiment does not measure consciousness, intelligence, truth of P, or real-world source independence. It tests only the stated provenance graph and the auditor's response to an adversarial omission.
