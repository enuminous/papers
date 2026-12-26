# Coscentienti Ablation Pilot: Synthetic Mechanism Simulation

**Date:** 2026-12-26  
**Status:** Executed synthetic simulation; not a live-agent benchmark and not empirical validation of EFMW.

## Purpose

Run a first executable ablation-shaped pilot to expose how provenance filtering, contradiction-triggered revision, and stopping thresholds could affect agreement and correctness under a controlled synthetic data-generating process.

## Design

- 20,000 binary-answer tasks; five agents per task.
- Ground truth is sampled uniformly.
- Each agent receives a private signal independently correct with probability 0.72.
- All agents also receive a shared source that is correct on 80% of tasks and wrong on 20% (a deliberately planted common-mode error source).
- Initial agent answers select the shared source with probability 0.75 and otherwise use the agent's private signal.
- The full-proxy procedure uses provenance to isolate private signals, treats at least 4/5 private agreement as a contradiction-resolution trigger, and revises all agents to the private majority only when that threshold is met.
- Fixed random seed: 20261226.

This is a transparent toy proxy for mechanisms named in the proposed protocol. It is not a faithful implementation of the full EFMW method; the protocol does not yet specify executable contradiction, provenance, revision, or stopping algorithms.

## Results

| Condition | Agent accuracy | Group majority accuracy | Unanimity | Correct unanimity | False unanimity |
|---|---:|---:|---:|---:|---:|
| Baseline, no recursive checks | 78.10% | 80.81% | 63.37% | 55.94% | 7.43% |
| Full synthetic proxy | 86.99% | 89.49% | 80.17% | 74.21% | 5.96% |
| No provenance tracking | 80.63% | 80.81% | 92.28% | 76.73% | 15.55% |
| No contradiction detection | 78.10% | 80.81% | 63.37% | 55.94% | 7.43% |
| No revision | 78.10% | 80.81% | 63.37% | 55.94% | 7.43% |
| No confidence-based stopping (forced revision) | 86.35% | 86.35% | 100.00% | 86.35% | 13.65% |

## Interpretation

1. In this synthetic environment, the full proxy improves individual accuracy, group-majority accuracy, and correct unanimity relative to the baseline.
2. Removing provenance tracking produces very high unanimity, but also sharply increases false unanimity. This illustrates why agreement must not be used as a proxy for truth.
3. Removing the confidence-based stopping threshold forces consensus on every task and increases false unanimity. The apparent gain in correct unanimity is not sufficient to justify the procedure because it also creates more confidently wrong consensus.
4. The no-contradiction and no-revision rows equal baseline by construction: in this minimal pilot, the only revision pathway requires contradiction detection and revision together. These two components are therefore not separately identified. A follow-up factorial design must implement each independently.
5. The full proxy's improvement is conditional on the synthetic assumptions: private signals are independent and more reliable than the shared source, and provenance labels are accurate. If these assumptions fail, the advantage may disappear or reverse.

## Disposition

**Synthetic mechanism pilot: completed.**  
**Live EFMW agent ablation: not run.**  
**Evidence for PBC's coscentienti claim: not established.**

The next valid experiment requires a frozen EFMW implementation, independently calibrated live agents, a preregistered task set and scoring rubric, and a factorial ablation that isolates provenance, contradiction detection, revision, and stopping separately.

## Reproducibility

The simulation used NumPy's seeded random generator with seed 20261226, 20,000 tasks, five agents, and the parameters specified above. The exact implementation and raw per-task arrays should be archived alongside the benchmark before this result is treated as a reproducible research artifact.
