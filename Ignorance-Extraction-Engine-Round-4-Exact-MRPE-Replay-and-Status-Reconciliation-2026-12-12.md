# Ignorance Extraction Engine — Round 4: Exact MRPE-Q001 Replay and Evidence-Status Reconciliation

**Date:** 12 December 2026  
**Status:** exact deterministic simulation replay PASS; physical hardware NOT RUN; no computational-complexity or quantum-advantage claim.

## 1. MRPE-Q001: exact source replay completed

Round 2 independently checked the stored records. Round 4 closes the separate reproducibility gap by running the exact committed source against the frozen result file in GitHub Actions.

### Frozen source inputs

- `research/mrpe-q001/run.mjs` — blob `56aaa02d320c792c311d62e10a652594c2aa8513`
- `research/mrpe-q001/verify.mjs` — blob `7f19d6efaaa44da963d9562cca10b355d8d16e10`
- `research/mrpe-q001/results.json` — blob `1d343296f595ac25a5ce52352d5774433bfa971b`
- Replay workflow: `.github/workflows/mrpe-q001-replay.yml`
- Source commit: `d882ef85bff8e6475a4a6b93316b4ba0f571fcec`

### Execution

The workflow checked out that exact commit, set up Node 22, ran:

```sh
node run.mjs > replay.json
node verify.mjs results.json replay.json
```

GitHub Actions job: [MRPE-Q001 exact replay — run 49043799334](https://github.com/enuminous/papers/actions/runs/49043799334).

**Recorded output:**

```json
{
  "replay": "PASS",
  "comparisons": 33073,
  "assertions": 4204044,
  "physicalHardware": "NOT RUN"
}
```

Both the experiment execution and frozen-result comparison completed successfully. This is now an exact deterministic source replay, in addition to the independent Round 2 record-level audit.

### Interpretation boundary

This validates reproducibility of the committed simulation and agreement with its frozen JSON under the verifier's comparison rules. It does not validate the simulator as a model of a physical quantum device, establish hardware performance, establish quantum advantage, or imply a P-versus-NP result. The protocol's own limitations remain in force: the Grover arm uses a simulator truth table; the annealing model is ideal and logical; the oscillator is a mathematical surrogate; the corpus is small and exploratory; no QPU or physical hardware was run.

## 2. Reproducibility workflow retained

The workflow is committed at [`.github/workflows/mrpe-q001-replay.yml`](.github/workflows/mrpe-q001-replay.yml). It runs on changes to the experiment source, verifier, frozen results, or workflow itself, and can also be manually dispatched in GitHub Actions.

This makes the exact replay repeatable after future changes. Any change to the frozen inputs should be reviewed as a new experiment version rather than silently overwriting the historical result.

## 3. YM-COARSE-001: precise theorem obligation

The block-matrix calculation can be stated without ambiguity.

Let (A\in\mathbb R^{p\times p}) be symmetric positive definite, (B\in\mathbb R^{p\times q}), and (C\in\mathbb R^{q\times q}) symmetric. Define
[
M=\begin{pmatrix}A&B\\B^T&C\end{pmatrix},
\qquad S=C-B^TA^{-1}B.
]
For all (x\in\mathbb R^p) and (y\in\mathbb R^q),
[
\begin{pmatrix}x\\y\end{pmatrix}^T
M
\begin{pmatrix}x\\y\end{pmatrix}
=
(x+A^{-1}By)^TA(x+A^{-1}By)+y^TSy.
]

Consequently:
- (M\succeq0) if and only if (S\succeq0), given (A\succ0).
- (M\succ0) if and only if (S\succ0), given (A\succ0).
- A bound (A\succeq aI) alone does not imply any positive lower bound on (S).
- A valid coarse lower bound (S\succeq mI) is an additional hypothesis/estimate, not a consequence of fine-block coercivity.

The identity follows by direct expansion. This is finite-dimensional linear algebra. No gauge-theoretic or continuum version has been proved in this programme. A Lean formalization remains a separate task; no Lean proof is claimed in this report.

## 4. SAM-EVAL-001: hold the line on preregistration

The 300-pipeline EFMW-INT-001 protocol remains NOT READY / UNRESOLVED. Round 4 does not promote the public-label Pilot 60 to a blind holdout and does not invent the unset effect, recall, coverage, alpha, or multiplicity thresholds.

Before confirmatory execution, the project still needs:
1. independent custodian and adjudicators;
2. a new 300-item corpus with sealed labels and verified single-defect/clean status;
3. fixed primary endpoint and paired analysis plan;
4. prospectively justified δ_min, recall floor, resolved-fraction floor, alpha and multiplicity rule;
5. frozen arm versions, prompts, tools, compute budgets and scorer;
6. timestamped preregistration before confirmatory exposure.

No audit-arm performance comparison was run in this round.

## 5. Updated ledger

| Track | Round 4 status |
|---|---|
| MRPE-Q001 stored corpus integrity | **PASS** — Round 2 independent record audit |
| MRPE-Q001 exact committed source replay | **PASS** — 33,073 comparisons; 4,204,044 assertions |
| MRPE-Q001 physical hardware | **NOT RUN** |
| YM-COARSE-001 finite-dimensional Schur identity | **ESTABLISHED** by direct algebra and numerical stress tests |
| YM-COARSE-001 formal Lean theorem | **NOT YET FORMALIZED** |
| YM gauge-theoretic uniform coarse estimate | **UNRESOLVED** |
| SAM-EVAL-001 confirmatory benchmark | **NOT READY / UNRESOLVED** |
| Yang–Mills continuum mass gap | **UNRESOLVED** |

## 6. Next recursion

1. Formalize the block-matrix identity and positive-semidefinite equivalence in the project's actual Lean/Mathlib environment; inspect the exact theorem statements and axioms after CI.
2. Preserve MRPE-Q001's frozen inputs and make replay mandatory for any future source or result change.
3. Resolve SAM-EVAL-001 custody and preregistration decisions before generating or exposing a new confirmatory holdout.
4. Keep physical validation separate from simulation reproducibility.

**Round 4 bottom line:** the MRPE-Q001 simulation is now reproducible from the committed source and its frozen result comparison passes. This closes a real evidence gap, but it does not turn a simulation into a hardware result or a complexity-theoretic breakthrough.
