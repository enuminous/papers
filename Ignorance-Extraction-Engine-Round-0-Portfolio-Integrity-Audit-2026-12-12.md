# Ignorance Extraction Engine — Round 0 Portfolio Integrity Audit

**Date:** 12 December 2026  
**Status:** Initial source audit; scoped findings only.  
**Purpose:** Test whether existing Monolithic/EFMW research records distinguish hypotheses, conditional results, verified mathematics, and unsupported claims.

## Executive finding

The repository contains materially different evidence classes. Some recent research records carefully state their limitations. At least one older manuscript makes explicit claims to have solved all seven Millennium Prize Problems without supplying proofs. That manuscript cannot be treated as a valid result or as support for a Millennium solution. This audit records the discrepancy rather than silently rewriting the historical source.

## 1. Historical Millennium-solution overclaim

**Source:** Matthew Chenoweth Wright, *One Brain to Rule Them All: A Unified Solution to the Millennium Prize Problems* (dated 13 February 2025; exported from Medium 19 August 2025).  
**File:** [One-Brain-To-Rule-Them-All.md](https://github.com/enuminous/papers/blob/main/One-Brain-To-Rule-Them-All.md)

The abstract and conclusion claim resolution of all seven Millennium Prize Problems. The body lists purported resolutions of P vs NP, the Riemann hypothesis, Birch–Swinnerton-Dyer, Navier–Stokes, Yang–Mills, and Hodge; the seventh Clay problem, Poincaré, is not treated as an open problem and is omitted from the list. The Hodge argument relies on asserted implications from a purported Riemann-hypothesis solution and broad analogies between spectral constraints and algebraic cycles. The manuscript supplies no precise theorem statements, definitions, complete derivations, formal proof artifacts, or independently checkable evidence establishing those claims.

**Disposition: REVOKED AS A MATHEMATICAL SOLUTION CLAIM.** The document is preserved as a historical manuscript, not endorsed as a proof. Its claims must not be cited as established results, used as evidence that any Millennium problem has been solved, or reintroduced into later synthesis without a complete independent proof. This disposition is about the evidentiary status of the manuscript, not the author's worth or intent.

The current Yang–Mills series explicitly identifies the circular spectral step in the earlier proof attempt and concludes that the Clay problem remains unsolved by this work. The current ORION-MMP-003 paper explicitly concludes P vs NP remains unresolved. Those later, narrower records are more defensible, but do not automatically audit every claim in the historical manuscript.

## 2. Yang–Mills series

**Source:** [Integrated Yang–Mills research series](https://github.com/enuminous/papers/blob/main/Yang-Mills-Existence-Mass-Gap-Integrated-Research-Series-2026-12-12.md).

The integrated paper explicitly says it is not a proof of the mass gap. It identifies the initial circular spectral step, distinguishes a conditional one-cube spectral transfer from proof of its hypotheses, records unresolved continuum and nontriviality obligations, and gives an exact finite-dimensional Gaussian Schur-complement obstruction to the implication from fine-fibre coercivity to coarse mass.

**Disposition:** RESEARCH SYNTHESIS / CONDITIONAL SOURCE RESULT / EXACT FINITE-DIMENSIONAL LOGICAL COUNTEREXAMPLE / OPEN OBLIGATIONS. Not a Clay solution. The numerical SU(2) Hessian tables require a separate source-and-execution audit before being reused as verified numerical results.

## 3. ORION-MMP-003 complexity experiment

**Source:** [Access Cost and Nonlinear Representation Traps](https://github.com/enuminous/papers/blob/main/ORION-MMP-003-Access-Cost-and-Nonlinear-Representation-Traps-2026-12-03.md).

The paper defines a triangular Boolean bijection, proves its explicit inverse, and distinguishes a one-bit equality-oracle access model from richer residual/explicit-input access. It reports a restricted classical query lower bound and shows that the proposed representation-independent hardness fails for this family once explicit algebraic access is supplied.

**Disposition:** BOUNDED MATHEMATICAL RESULT / RESTRICTED ACCESS-MODEL EXPERIMENT. P vs NP remains UNRESOLVED. No extrapolation to general SAT or unconditional computational hardness is warranted.

## 4. Signed-memory identity

**Source:** [The Signed-Memory Identity](https://github.com/enuminous/papers/blob/main/The-Signed-Memory-Identity-Equivalence-Cancellation-and-Cognition-2026-12-04.md).

The recurrence is exactly an exponentially weighted moving average of signed residuals under the stated initialization and decay. The cancellation identity follows algebraically. The paper correctly distinguishes this computational identity from claims about human cognition, which require behavioral evidence. It states no new benchmark was run in that paper.

**Disposition:** MATHEMATICAL IDENTITY WITHIN THE SPECIFIED RECURRENCE. Cognitive transfer and intervention benefits remain HYPOTHETICAL / EMPIRICALLY UNRESOLVED.

## 5. Novel physical-law register

**Source:** [Novel Physical-Law Candidate Register](https://github.com/enuminous/papers/blob/main/NOVEL-PHYSICAL-LAW-CANDIDATE-REGISTER.md).

The register explicitly says its entries are candidate families, not confirmed laws; it records zero independently confirmed new fundamental laws in the reviewed evidence and warns that canonical equation counts are not counts of independent laws.

**Disposition:** PROVISIONAL INVENTORY. Retain its caveats; do not promote candidate counts into discovery claims.

## 6. Round 0 disposition ledger

| Workstream | Current evidence | Status | Next decisive action |
|---|---|---|---|
| F1 Missing lemmas | Yang–Mills circular spectral step explicitly identified | PARTIAL AUDIT | Complete dependency graph and audit all theorem transfers |
| F2 Cross-domain connections | Signed-memory recurrence identity; ORION Boolean bijection | BOUNDED RESULTS | Search for independent formulations and formalize equivalence claims |
| F3 Physics obstructions | Gaussian Schur complement; Yang–Mills conditional route | PARTIAL | Derive candidate sufficient coarse-scale hypotheses; test counterexamples |
| F4 Complexity | ORION-MMP-003 restricted access result | BOUNDED | Reproduce code and isolate further restricted formal targets |
| F5 Anomalies | Existing simulation and physics records are heterogeneous | NOT YET INVENTORIED | Build source-linked discrepancy register |
| F6 Formalization | Existing Lean projects and theorem records, not audited here | NOT YET INVENTORIED | Inspect exact statements, imports, axioms, placeholders, build results |
| F7 Cognition | Signed-memory identity; human transfer untested | HYPOTHESIS | Preregister matched-baseline behavioral/synthetic evaluation |
| F8 Negative knowledge | Historical all-Millennium overclaim identified; YM and MMP negative boundaries recorded | PARTIAL | Create searchable failure and withdrawal ledger |

## 7. Anti-overclaim actions

1. Preserve the historical 2025 manuscript unchanged for provenance.
2. Treat its claimed Millennium solutions as withdrawn, not as live theorem candidates.
3. Link this audit from the research index.
4. Require every future Millennium-related paper to state the exact Clay problem, precise theorem, source dependencies, formal artifacts, and independent review status.
5. Do not publish a claim of solving a Millennium problem without a complete proof that survives independent expert scrutiny.

## 8. Limitations of this audit

This is a targeted Round 0 audit of five identified papers/registers, not an exhaustive audit of every Monolithic, EFMW, ORION, physics, or Lean repository. It does not independently reproduce the numerical tables in the Yang–Mills series or execute the ORION experiment code. Those remain separate tasks.

**Conclusion:** The first useful discovery of this programme is a correction to the knowledge map itself: a historical all-Millennium solution claim is unsupported and must be withdrawn, while several later records contain narrower, more defensible results whose boundaries can be tested. The programme should prefer that kind of correction over inflated discovery counts.
