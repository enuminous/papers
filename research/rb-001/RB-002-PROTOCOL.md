# RB-002 — Dual-View Referential Communication

**Status:** protocol design v0.1; implementation and execution NOT RUN.  
**Dependency:** RB-001 synthetic control passed in GitHub Actions run [#48820914683](https://github.com/enuminous/papers/actions/runs/48820914683).  
**Related baseline:** [NEURAL-005 protocol](../neuralese-assurance/NEURAL-005-PROTOCOL.md) and [runner](../neuralese-assurance/run_neural005.py).

## Question

In a synthetic referential game, does a learned communication signal contribute information that is complementary to an explicit numeric/object-feature view, and does preserving the correct message–referent correspondence improve held-out compositional generalization?

RB-002 moves beyond RB-001's lookup-table manipulation check. It does not test natural language or human cognition.

## Source and reuse boundary

NEURAL-005 already supplies a sender–receiver referential-game baseline over 16 four-bit objects, with four held-out target objects, zero-message and shuffled-message controls, and a linear attribute probe. RB-002 should reuse that task geometry only after freezing a copy or a version-pinned dependency. Do not silently modify NEURAL-005 or overwrite its historical results.

## Formal task

Let each object be (x\in\{0,1\}^4). A sender emits a learned continuous message (z=f_\theta(x)\in\mathbb R^8). A receiver chooses the target among four candidates.

Define two receiver views:

- **Communication view:** sender message (z).
- **Structured view:** candidate attribute vectors and their explicit numeric coordinates.

The target is the candidate identical to the sender's referent. The test set consists of held-out combinations of attributes, not merely repeated training examples.

## Experimental arms

1. **Communication-only:** receiver sees (z) and candidate IDs with no exposed attribute coordinates.
2. **Structured-only:** receiver sees candidate attributes but no sender message; this is a diagnostic baseline and may exploit task priors only.
3. **Joint intact:** receiver sees (z) and candidate attribute vectors.
4. **Joint message-shuffled:** messages are permuted across examples at evaluation, preserving message marginal values while breaking trial-level correspondence.
5. **Joint zero-message:** message replaced by zero.
6. **Joint structured-shuffled:** candidate feature rows are permuted within each evaluation trial under a predeclared mapping that preserves feature marginals but breaks candidate-to-position alignment. This control must be implemented carefully; if it changes the task definition, mark it invalid rather than interpreting it.

The sender/receiver training objective, optimization schedule, seeds, and held-out object IDs must be identical across comparable arms. No held-out labels may be used for fitting probes or selecting checkpoints.

## Primary outcome and estimand

Primary outcome: mean held-out referential accuracy across independently initialized seeds.

Primary contrast:

\[
\Delta_{joint}=Acc(joint\ intact)-Acc(joint\ message\ shuffled).
\]

Secondary contrasts compare joint intact with communication-only, structured-only, and zero-message controls. Report per-seed values, mean, standard deviation, and confidence interval; do not report only the best seed.

## Gates (prospective; not yet frozen by execution)

- Training/task competence: seen accuracy ≥ 0.90.
- Held-out generalization: intact joint accuracy ≥ 0.80.
- Correspondence dependence: intact joint minus message-shuffled ≥ 0.20.
- Complementarity: intact joint exceeds the stronger single-view baseline by ≥ 0.05.
- Stability: at least 4 of 5 seeds meet the direction of the primary contrast.

These are proposed exploratory gates. They must be frozen before execution and may be revised only through a versioned protocol amendment before results are inspected.

## Failure and interpretation rules

- If task competence fails, the experiment is **UNRESOLVED**, not evidence against complementarity.
- If held-out generalization fails despite task competence, the generalization hypothesis **FAILS** for this setup.
- If the shuffled control remains close to intact, correspondence dependence is **NOT ESTABLISHED**.
- If the joint arm does not exceed the stronger single-view baseline, complementarity is **NOT ESTABLISHED**.
- Any control that alters candidate semantics or introduces distribution shift beyond correspondence destruction is **INVALID CONTROL**.
- Passing gates supports only a candidate dual-view advantage in this synthetic referential game.

## Implementation requirements

- Pin Python, NumPy, PyTorch, and source revision.
- Record all seeds, object splits, optimizer settings, checkpoints, and result hashes.
- Include unit tests for split disjointness, target-position correctness, control invariants, and metric calculation.
- Save machine-readable per-seed results and a concise report.
- CI must run tests and a small deterministic smoke configuration; the full five-seed run should be a separate reproducibility job.
- Record CPU/GPU, library versions, and deterministic-algorithm settings.

## Evidence ledger

| Claim | Status |
|---|---|
| RB-001 finite projection witness | PROVED for its finite construction |
| RB-001 committed tests and frozen-seed run | PASS; GitHub Actions run #48820914683 |
| RB-002 protocol design | DRAFTED |
| RB-002 implementation | NOT RUN |
| Dual-view complementarity in agent communication | OPEN |
| Human language/math common substrate | NOT TESTED |
| Voynich relationship | NOT TESTED |
| Fifth-dimensional physical interpretation | NOT TESTED |
