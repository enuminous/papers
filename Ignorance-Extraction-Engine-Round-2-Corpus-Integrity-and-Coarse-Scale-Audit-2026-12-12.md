# Ignorance Extraction Engine — Round 2 Corpus Integrity and Coarse-Scale Obstruction Audit

**Date:** 12 December 2026  
**Status:** completed bounded audit; no physical hardware run; no new theorem about Yang–Mills or computational complexity.

## Executive result

Round 2 independently audited the frozen MRPE-Q001 result corpus at the level of its 80 instance records, and revisited the coarse-scale coercivity question from YM-COARSE-001.

The MRPE corpus passed the checks below: all 80 stored truth-table summaries were reproduced by exhaustive enumeration of the retained CNFs; all stored SAT/UNSAT decisions agreed with the exhaustive results; every stored DPLL witness and every candidate marked verified in the Grover, simulated quantum-annealing, simulated-annealing and oscillator arms was checked directly against the original CNF. No mismatch was found.

This is an independent audit of the stored result records, **not** a fresh execution of `run.mjs` or a replay comparison against a newly generated `replay.json`. The original protocol itself says the study is an exploratory simulation pilot, not a preregistered confirmatory benchmark, and that physical hardware was not run.

## 1. MRPE-Q001: record-level integrity audit

### Frozen inputs inspected

- `research/mrpe-q001/results.json` — SHA-256-style Git blob identifier: `1d343296f595ac25a5ce52352d5774433bfa971b`
- `research/mrpe-q001/run.mjs` — blob: `56aaa02d320c792c311d62e10a652594c2aa8513`
- `research/mrpe-q001/verify.mjs` — blob: `7f19d6efaaa44da963d9562cca10b355d8d16e10`
- `research/mrpe-q001/PROTOCOL.md` — blob: `5e42765dcae5ee5631224ba78323249655972f26`

The result file contains 80 retained CNF instances: five variable sizes (4, 6, 8, 10, 12), four families, four instances per size/family cell. The original protocol uses seed 20261203.

### Independent checks performed

A separate checker parsed the retained CNFs and recomputed the following without relying on the result file's stored truth counts:

1. Exhaustively enumerated all (2^n) assignments for every instance: **87,296 assignments** in total.
2. Recomputed satisfying-assignment counts and minimum unsatisfied-clause counts for all 80 instances.
3. Compared exhaustive SAT/UNSAT status with the stored exact-DPLL result.
4. Evaluated every stored DPLL witness against the original clauses.
5. Re-evaluated every candidate bit string in all recorded Grover shots, simulated quantum-annealing samples, simulated-annealing samples and oscillator samples against the original CNF; checked each stored verified flag against the recomputed result.
6. Checked that every Grover schedule entry is an integer within the declared schedule range.
7. Confirmed that the quantum-annealing arm is absent for (n=12), consistent with the protocol's (n\leq10) cutoff.

**Outcome:** 80/80 instance records passed; zero discrepancies. All 80 exact-DPLL classifications agreed with exhaustive enumeration. All stored candidate verification flags checked out.

### What the corpus actually reports

Among the 56 satisfiable instances, the stored sample-level hit rates are:

| Arm | Verified / shots | Hit rate |
|---|---:|---:|
| Ideal Grover statevector simulation | 259 / 448 | 57.81% |
| Matched random-with-replacement control | 51 / 448 | 11.38% |
| Ideal closed-system quantum-annealing simulation | 158 / 368 | 42.93% |
| Classical simulated annealing | 39 / 448 | 8.71% |
| Classical oscillator surrogate | 12 / 448 | 2.68% |

The quantum-annealing denominator is smaller because that arm is restricted to (n\leq10): 46 satisfiable instances, eight shots each. The other four arms have 56 satisfiable instances and eight shots each. The 24 intentionally unsatisfiable contradiction controls are not included in these hit-rate denominators; their role is falsification of false witnesses.

These are finite-corpus, finite-shot simulation results. They do **not** establish quantum advantage, a scalable solver advantage, a physical-device result, a production benchmark, or a complexity-theoretic separation. The Grover simulator uses the truth table as a simulator resource; the protocol correctly identifies that as an explicitly charged simulator expense rather than a deployable oracle. The annealing arm is an ideal logical Hamiltonian simulation, not a minor-embedded device. The oscillator is a mathematical phase surrogate, not a measured circuit.

The observed rate differences should not be interpreted as a fair end-to-end speedup: the arms have different computational models and resource accounting. The protocol itself forbids summing unlike operations into an artificial speedup.

## 2. YM-COARSE-001: the exact block-matrix obstruction

Consider a quadratic form with fine variable (x\in\mathbb R^p) and coarse variable (y\in\mathbb R^q):
[
Q(x,y)=\tfrac12 x^T A x+x^TBy+\tfrac12 y^TCy,
\qquad A=A^T>0.
]

Completing the square gives
[
Q(x,y)=\tfrac12(x+A^{-1}By)^TA(x+A^{-1}By)
+\tfrac12y^T(C-B^TA^{-1}B)y.
]

Thus the effective coarse quadratic form after minimizing over (x), or after Gaussian integration up to a determinant factor, is governed by the Schur complement
[
K_{\rm eff}=C-B^TA^{-1}B.
]

A positive lower bound on the fine block (A\succeq aI), by itself, gives no positive lower bound on (K_{\rm eff}).

### Minimal counterexample

Take scalar blocks (A=B=C=1). The fine block is strictly coercive ((A=1)), while
[
K_{\rm eff}=1-1\cdot1^{-1}\cdot1=0.
]
The full block matrix is positive semidefinite but has a flat coarse direction. This is an exact algebraic counterexample to the generic implication “fine-fibre coercivity alone forces a coarse mass.”

### Correct sufficient condition

For (A\succ0), the exact condition for a coarse lower bound (K_{\rm eff}\succeq mI) is
[
C-B^TA^{-1}B\succeq mI.
]
This is a condition on the *combined* coarse block and coupling, not on (A) alone. It identifies the missing estimate that any multiscale argument of this form must supply.

This calculation is standard finite-dimensional Gaussian/block-matrix algebra. It is **not** a Yang–Mills counterexample, a continuum estimate, or evidence that the Yang–Mills mass gap is false. The research value is diagnostic: it prevents a proof from silently promoting a fine-scale bound into a coarse-scale spectral gap without controlling the Schur complement uniformly.

## 3. Yang–Mills status correction for the research programme

The current evidence landscape has moved since the early Round 0/1 framing. OpenAI's October 2026 construction and the November working-group assessment concern the **existence** side of the problem. The working-group validation says its Lean submission establishes a relativistic QFT construction under the assessed standard statements, while explicitly leaving uniqueness of the infinite-volume limit and the mass gap unresolved. The mass gap remains the outstanding Clay requirement. This distinction must be reflected in future YM papers: do not describe the existence side as wholly untouched, and do not describe the full Millennium problem as solved.

Sources:
- OpenAI, “Working with academic communities to build scientific understanding” (October 2026): https://openai.com/index/building-scientific-understanding-with-academic-communities/
- Yang–Mills working-group validation (10 November 2026): https://alexisdpc.github.io/yang-mills/references/assessment-1-2026-11-10.pdf
- Quanta Magazine, “AI Comes for Quantum Field Theory, Partially Solving Yang-Mills Millennium Problem” (9 December 2026): https://www.quantamagazine.org/ai-comes-for-quantum-field-theory-partially-solving-yang-mills-millennium-problem-20261209/
- Clay's problem statement: https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf

## 4. Evidence status and next recursion

| Track | Round 2 status | What remains |
|---|---|---|
| MRPE-Q001 record integrity | **PASS** — 80/80 rows; 87,296 assignments; no mismatches | Fresh execution of the exact committed script and independent verifier; ideally an independent implementation/reviewer |
| MRPE-Q001 physical validation | **NOT RUN** | Preregister held-out corpus, freeze backend/transpilation/resource budget, then obtain actual hardware access |
| YM-COARSE-001 algebraic obstruction | **ESTABLISHED** — finite-dimensional Schur-complement identity and counterexample | Derive a gauge-theoretic, volume-uniform estimate that controls the Schur complement; none supplied here |
| Yang–Mills mass gap | **UNRESOLVED** | A valid positive spectral-gap proof for the required continuum theory |

### Next actions

1. Perform a fresh exact MRPE replay in an environment that can run the committed Node scripts, then compare the generated output with frozen `results.json` using the committed verifier.
2. Construct adversarial block-matrix families with (A\succeq aI) while (K_{\rm eff}\to0) or becomes negative, and use them as unit tests for any proposed coarse-graining inequality.
3. For the Yang–Mills track, translate the required coarse estimate into a precise gauge-invariant statement before attempting a Lean formalization. A formal proof of an incorrectly scoped lemma would not advance the physical problem.
4. Continue to keep existence, uniqueness, clustering, and mass-gap claims separate.

**Bottom line:** Round 2 validates the integrity of the stored MRPE-Q001 corpus, not the claimed existence of a physical quantum advantage. It identifies the exact algebraic quantity that a fine-to-coarse spectral argument must control, without pretending that this finite-dimensional obstruction resolves Yang–Mills theory.
