# RB-001 — Dual Projection and Shared Invariant

**Status:** v0.1 protocol and synthetic demonstrator; empirical validation NOT RUN.  
**Program:** Rainbow Bridge — “one shape, two readings.”  
**Repository location:** `research/rb-001/`

## Question

Can a joint representation recover a property of a structured source that neither of two isolated projections can recover, and does that advantage depend on preserving the correspondence between projections?

RB-001 tests this narrow computational claim. It does **not** establish that natural language and mathematics share a universal geometric substrate, that the Voynich manuscript is deciphered, or that a fifth spatial dimension exists.

## Hypothesis

Given paired symbolic and numeric observations generated from a common latent structure, a predictor receiving both projections with their correspondence intact will predict a cross-projection relation better than predictors receiving either projection alone. Destroying the correspondence while preserving the marginal distributions will remove that advantage.

## Formal setup

Let the finite source be a relation (S \subseteq L \times M), with projections

\[
\pi_L(S)=\{\ell:(\ell,m)\in S\},\qquad
\pi_M(S)=\{m:(\ell,m)\in S\}.
\]

The projections discard pairing information. For example,

\[
S_+=\{(A,0),(B,1)\},\quad
S_-=\{(A,1),(B,0)\}.
\]

Both have the same marginal projections, but their signed alignment differs. Encode (A,0\mapsto -1) and (B,1\mapsto +1). The mean paired product is (+1) for (S_+) and (-1) for (S_-).

This is a finite mathematical witness of information loss under separate projection. It is not a physical model.

## Executable synthetic benchmark

`rb001.py` uses a controlled four-symbol task:

- Symbol token (L\in\{0,1,2,3\}).
- Measurement token (M\in\{0,1,2,3\}).
- Target (Y=1[L=M]), a cross-projection correspondence property.
- Each marginal is balanced; neither token alone determines the target.
- The joint pair determines the target exactly.
- The correspondence-destroyed control permutes measurement tokens across training rows while leaving labels fixed.
- A held-out test set is generated independently from the same balanced source.

The models are deliberately transparent lookup/frequency baselines, not neural networks. This isolates the information-theoretic question before introducing model capacity or optimization as confounds.

## Run

Requires Python 3.10+ and the standard library only.

```bash
python research/rb-001/rb001.py --seed 20261211 --n-train 20000 --n-test 10000
python -m unittest discover -s research/rb-001 -p 'test_*.py' -v
```

The script prints a JSON report with accuracy, balanced accuracy, class balance, and configuration. Results are synthetic and should be labelled **SIMULATION**, not empirical evidence.

## Pre-registered outcomes

Primary outcome: held-out balanced accuracy.

Expected pattern under this deliberately constructed data-generating process:

1. Language-only and measurement-only baselines: approximately chance (0.50).
2. Joint intact correspondence: approaches 1.00 as training coverage increases.
3. Joint shuffled-correspondence control: approximately chance (0.50).

These are design expectations, not observed results until the script is run. Because the target is explicitly defined from the pair, an intact-joint advantage is a manipulation check, not a surprising scientific discovery.

## Falsification and interpretation

- If intact-joint accuracy fails to exceed both single-view baselines on held-out data, the implementation or stated hypothesis fails for this task.
- If the shuffled control retains the intact-joint advantage, the control has failed to destroy the relevant correspondence or there is leakage.
- If a marginal baseline exceeds chance materially, inspect class imbalance, sampling, and leakage.
- This synthetic task cannot establish a common representation in human cognition or natural language.

## Next stages (not part of v0.1 execution)

1. Freeze a corpus and preregister feature extraction for emergent-agent communication.
2. Add natural-language / mathematical paired tasks with independently defined targets.
3. Test representation alignment and out-of-distribution generalization.
4. Evaluate Voynich statistics only as a separate corpus-comparison workstream; statistical resemblance is not decipherment.
5. Use neuroscience data only with a defined dataset, ethics/provenance, and preregistered representational-similarity analysis.

## Evidence ledger

| Claim | Status |
|---|---|
| Separate projections can discard pairing information | **PROVED** for the finite construction above |
| Joint pair determines equality target | **BY DEFINITION** in the synthetic benchmark |
| Script executes and tests pass | **NOT RUN** until independently executed |
| Shared language/math substrate in nature | **OPEN** |
| Voynich decipherment or latent-code identity | **NOT ESTABLISHED** |
| Fifth-dimensional physical interpretation | **SPECULATIVE / NOT TESTED** |

## Versioning

- v0.1: finite witness, transparent synthetic benchmark, controls, and preregistered interpretation.


## Follow-on study: RB-002

[RB-002 — Dual-View Referential Communication](RB-002-PROTOCOL.md) specifies a prospective agent communication experiment using the NEURAL-005 referential-game geometry. It adds communication-only, structured-only, joint, and correspondence-destroying controls. **Protocol draft only; implementation and execution NOT RUN.** The protocol requires freezing control semantics and configuration before results are inspected.
