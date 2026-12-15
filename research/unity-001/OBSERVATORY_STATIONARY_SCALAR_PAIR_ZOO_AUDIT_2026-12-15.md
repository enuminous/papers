# Zoo Audit — OBSERVATORY_STATIONARY_SCALAR_PAIR

**Subject:** *Stationary stress from rotating real fields in the C1 scalar sector*  
**Source:** `OBSERVATORY_STATIONARY_SCALAR_PAIR_B-TIER.txt`, revision 1, 15 December 2026  
**Audit date:** 15 December 2026  
**Audit class:** Desk review against the Monolithic Zoo review framework  
**Disposition:** **AMBER — ADVANCE TO INDEPENDENT MATHEMATICAL REVIEW; PHYSICAL STATUS UNRESOLVED**

> This document records a reasoned review of the submitted paper and its stated evidence. It is not a Lean proof, a fresh numerical execution, a CI result, an independent mathematical referee report, or empirical validation. The animal dispositions below are audit judgments, not outputs of an executed 13-module pipeline.

## 1. Executive assessment

The submission is a substantial, bounded mathematical proposal. It asks whether time-dependent real scalar fields can produce time-independent stress, whether a calibrated static spherical metric can identify parameters of a restricted interacting model, and whether gravitational observations can distinguish that model from conventional alternatives.

Its strongest methodological feature is its separation of mathematical identifiability from physical identification. In particular, BX10 recognizes that an invertible rewriting of the same fields, dynamics, preparations, and detector laws cannot create an observational distinction. BX05 is a potentially useful model-conditional inverse result. BX06 supplies a local full-rank algebraic example, but explicitly does not establish an isolated global solution.

The central limitation is decisive: the paper's three open endpoints remain open. It supplies no empirical dataset, executable model, formal proof build, CI receipt, independent reviewer, or literature-priority assessment. Its own status is **B-Tier paper derivations; Physical status UNRESOLVED**.

The audit therefore supports continued mathematical review, not a claim of new physics or confirmatory physical readiness.

## 2. Zoo review matrix

The following maps the paper to the established review sequence. WEAVER is included as a review question from the broader sequence, but is not a member of the current 46-animal `Monolithic-Zoo-Lean4` registry. No WEAVER Lean execution is claimed.

| Review order | Animal | Audit question applied | Disposition | Basis |
|---:|---|---|---|---|
| 1 | TORTOISE | Are the question, assumptions and evaluation protocol bounded and frozen? | **AMBER** | The mathematical question and D1–D4 are explicit; no frozen executable or empirical protocol is supplied. |
| 2 | WEAVER | Are dependencies and internal relationships coherent? | **INDETERMINATE** | The BX/WX dependency index is useful, but no independent structural verification was performed. |
| 3 | SALMON | Are unresolved claims and missing evidence preserved? | **PASS** | WX01–WX03 are explicitly retained as unresolved; local and global claims are distinguished. |
| 4 | CROCODILE | Are causal or intervention claims identified? | **INDETERMINATE** | The paper derives within a selected classical model; it does not establish a physical causal source in nature. |
| 5 | HEDGEHOG | Does the result generalize beyond its specified model? | **INDETERMINATE** | BX05 is conditional on C1, D3 and D4; extensions to other sectors and couplings are outside scope. |
| 6 | DRAGON | Are attractor, stability and transition claims established? | **INDETERMINATE** | The positive-energy argument controls only the decoupled S perturbation, not the full coupled system. |
| 7 | CAT | Do ablations identify a mechanism-specific contribution? | **INDETERMINATE** | Free and interacting branches are analytically compared; no executed ablation experiment is supplied. |
| 8 | CHAMELEON | Are nuisance effects and alternative explanations controlled? | **AMBER** | BX11 gives a finite nuisance construction, but the paper preserves exact degeneracy and no uniform physical error budget. |
| 9 | OWL | Are predictive or early-warning claims supported prospectively? | **INDETERMINATE** | No prospective physical observations or time-series dataset is supplied. |
| 10 | WEASEL | Are claims narrowed to what the evidence supports? | **PASS** | The paper explicitly limits its conclusions and does not claim the matched conventional description is distinguishable by relabeling. |
| 11 | PHOENIX | Is recovery or independent reproducibility demonstrated? | **INDETERMINATE** | Reviewer reconstruction instructions are provided; no independent reproduction or executable artifact is recorded. |
| 12 | AXOLOTL | Is resilience under transformation demonstrated? | **INDETERMINATE** | No full-system perturbation or transformation-resilience result is supplied. |
| 13 | TURTLE | Does the final disposition preserve unresolved dependencies? | **PASS** | The paper's endpoint index and physical-status statement retain the open obligations. |

These dispositions are qualitative audit judgments. They do not mean that the named Zoo modules were executed against the paper.

## 3. Detailed findings

### 3.1 TORTOISE — protocol and scope

Positive controls:
- D1–D4 state the metric, units, field content, regular-center conditions, isolated-solution assumptions, and metric-identification assumptions.
- The paper distinguishes the free circular pair from the interacting mediator branch.
- The eight Phase 5 accelerations are not misrepresented as the metric data required by BX05.
- The submission states that C1 is a model selected for analysis, not an assumed physically valid theory.

Gap: there is no frozen executable experiment, independent reproduction, or prospective physical measurement protocol.

**Disposition: AMBER.**

### 3.2 SALMON — preservation of unresolved claims

The paper explicitly preserves:
- **WX01:** existence of a nontrivial isolated interacting solution satisfying D3, or an obstruction for a precisely stated parameter range.
- **WX02:** stability of coupled modes for a specified isolated solution.
- **WX03:** finite-measurement shape discrimination for the interacting branch under declared amplitude and nuisance ranges.

It also states that BX06's local full-rank example does not establish an isolated solution. This is a strong evidence-boundary practice.

**Disposition: PASS.**

### 3.3 CROCODILE — causal interpretation

The results concern a selected classical field theory and its mathematical consequences. They do not establish that nature contains this field configuration or that a gravitational observation was caused by it.

BX10 is a useful restraint: an invertible real-to-complex field transformation that preserves the action, preparation, solution history and detector law cannot produce a new observable distinction.

**Disposition: INDETERMINATE.** No physical causal identification is established.

### 3.4 HEDGEHOG — generalization

BX05's metric identification is conditional on exact N and f over an open interval, known G and normalization, fixed canonical field normalization, and the C1 sector as sole source. It does not automatically generalize to additional matter sectors, curvature couplings, noncanonical kinetic terms, or uncertain gravitational calibration.

**Disposition: INDETERMINATE.** Model-conditional identifiability is not general physical identifiability.

### 3.5 DRAGON — stability and attractors

The paper's positive-energy argument concerns the decoupled S perturbation. It expressly does not establish stability of a, b, their phases, or coupled metric perturbations. WX02 remains open.

**Disposition: INDETERMINATE.** No full-system stability or attractor conclusion passes.

### 3.6 CAT — ablation

The free and interacting branches provide an analytical comparison. No executable ablation, numerical experiment, or independent comparison is included in the submission.

**Disposition: INDETERMINATE.**

### 3.7 CHAMELEON — nuisance control and finite discrimination

BX11 makes WX03 testable using the finite nuisance family V₀ = span{1, 1/i, 1/i²}. It derives a finite distance identity and discusses amplitude-bound requirements. However, the paper also identifies an exact degeneracy in the stronger nuisance family and states that no uniform error budget is established over all scalar solutions.

**Disposition: AMBER.** The analytical construction is worth independent checking; practical discrimination is not established.

### 3.8 OWL — prospective prediction

No prospective observations, physical time series, detector data, or held-out physical outcomes are supplied.

**Disposition: INDETERMINATE / NOT TESTED.**

### 3.9 WEASEL — claim discipline

The paper avoids claiming that a mathematical rewriting establishes new physics. It distinguishes parameter identification inside a restricted model from distinguishing two observationally equivalent descriptions.

**Disposition: PASS.**

### 3.10 PHOENIX and AXOLOTL — reproducibility and resilience

The submission supplies reviewer reconstruction instructions for BX01–BX11. It does not supply a runnable implementation, formal proof build, CI receipt, independent reviewer decision, or external replication.

BX05's exact identifiability argument also does not by itself establish practical stability under noisy metric derivatives. The paper itself notes the sixth-derivative measurement burden.

**Disposition: INDETERMINATE.**

## 4. Mathematical red-team queue

The following are recommended independent review targets, not recorded failures.

| Priority | Target | Independent check requested |
|---|---|---|
| Critical | BX01 | Re-derive scalar equations, stress tensor and Einstein equations, including normalization and sign conventions. |
| Critical | BX04 | Independently check decay, boundary terms and strict ADM mass positivity. |
| Critical | BX05 | Reconstruct metric-only parameter elimination; verify five-column independence and conditioning. |
| Critical | BX06 | Recompute the determinant and small-parameter convergence argument; preserve the local/global distinction. |
| High | BX08 | Check compactified scale minimization and strict positive shape gap. |
| High | BX09 | Check maximum-principle signs and the sufficient bound. |
| High | BX10 | Verify equality of complete actions, preparations and detector probability laws. |
| High | BX11 | Recompute signed minors and minimax distance identities. |

### Highest-value technical questions

1. **BX05: exact versus practical identifiability.** Nonsingularity establishes exact local identifiability under the assumptions; it does not establish good conditioning. The sixth-order metric derivative requirement calls for a noise-amplification and conditioning study.
2. **BX06: local versus global existence.** The local full-rank example does not construct an isolated solution satisfying the asymptotic boundary conditions. WX01 remains a prerequisite.
3. **WX03: finite physical discrimination.** The interacting branch's finite-sample shape separation after amplitude, scale and nuisance fitting is central to the proposed physical distinction and remains unresolved.

## 5. Evidence ledger

| Claim | Audit disposition |
|---|---|
| Mathematical derivations are sufficiently specified for independent review | SUPPORTED AS A REVIEW SUBMISSION |
| Explicit assumptions and model boundaries | PASS |
| BX06 local full-rank construction | ASSERTED IN PAPER; INDEPENDENTLY UNCHECKED |
| Isolated interacting global solution | UNRESOLVED |
| Full coupled-mode stability | UNRESOLVED |
| Finite observational discrimination for interacting branch | UNRESOLVED |
| New physical interpretation | NOT ESTABLISHED |
| Empirical confirmation | NOT SUPPLIED |
| Independent mathematical review | NOT YET ASSIGNED |

## 6. What the current Lean Zoo does and does not establish

The current `Monolithic-Zoo-Lean4` registry contains 46 animals. Its coverage document describes selected operational kernels and contracts, not complete translations of all upstream pipelines.

Relevant existing modules include:
- TORTOISE: ordered split and prospective-evaluation contract.
- CROCODILE: difference-in-differences kernel and conditional identification contract.
- HEDGEHOG: generalization verdict and environment-separation obligation.
- CAT: ablation penalty and sign classifier.
- DRAGON: rank aggregation over supplied component columns.
- OWL: rank aggregation over supplied early-warning component columns.
- SALMON: unresolved-mass kernel.
- WEASEL: bounded finding filter.
- PHOENIX and AXOLOTL: recovery and resilience kernels.

These existing modules do **not** prove BX01–BX11. A dedicated formalization would be required for the paper's mathematical propositions. The repository README explicitly states that selected formalization is not complete upstream pipeline equivalence and that formal verification of specified software properties does not establish EFMW as new physics.

Registry: https://github.com/enuminous/Monolithic-Zoo-Lean4/blob/main/Registry.lean  
Coverage: https://github.com/enuminous/Monolithic-Zoo-Lean4/blob/main/COVERAGE.md

## 7. Required next gates

Advance in dependency order:

1. **WX01:** construct a nontrivial g > 0 solution satisfying D3 for explicit admissible parameters, or prove an obstruction for a precisely named range.
2. **WX02:** for a specified isolated solution, derive the full constrained linearization with gauge and boundary conditions; establish or refute finite-energy growing physical modes in retained scalar and metric variables.
3. **WX03:** for a specified isolated interacting profile, calculate the eight-sample shape distance after amplitude and scale fitting, first without nuisance terms and then with the declared nuisance family; provide a strict separation bound or exact degeneracy.
4. Commission independent reconstruction of BX05 and BX06.
5. Only after the mathematical gates, specify a physical preparation, parameter and unit calibration, independent ordinary-matter measurements, instrument response, prospective uncertainty, null controls, data custody, independent review and external replication.

## 8. Final disposition

**AMBER — ADVANCE TO INDEPENDENT MATHEMATICAL REVIEW.**

The paper deserves serious review. Its most promising result is a model-conditional inverse-problem construction. Its strongest methodological contribution is its explicit treatment of observational equivalence and unresolved physical obligations.

Its principal risk is that exact mathematical identifiability could be mistaken for experimentally achievable identification. The Zoo disposition is intended to prevent that promotion.

**Physical status remains UNRESOLVED.** No new physical discovery, confirmatory prediction, complete formal verification, or independent reproduction is claimed by this audit.

## 9. Source and provenance

**Origin attribution:** The submitted paper was created by REE, whose X account is [@REE49350088](https://x.com/REE49350088). Monolithic LLC / EFMW's role here is the subsequent Zoo desk audit and publication of this audit record; this does not imply authorship of REE's underlying paper or endorsement by REE.

Primary submitted source: `OBSERVATORY_STATIONARY_SCALAR_PAIR_B-TIER.txt`, revision 1, dated 15 December 2026. Its provenance section identifies the C1 model source, prior Unity source-screen and Phase 5 report, U1–U3 requirements, and Continuum Bridge evidence framework. The submission describes itself as a proposed AI-assisted mathematical contribution, claims no upstream endorsement, and records no independent reviewer.

Relevant source records:
- C1 model: https://github.com/enuminous/EFMW-Lagrangian/blob/83f9d2ec03e055c6cd09aa6359189161ad1571f6/candidate/CANDIDATE.md
- Unity source screen: https://github.com/enuminous/papers/blob/58bd47e11c9bf9fc3007d668004831252cef4439/research/unity-001/source-screen/README.md
- Phase 5 report: https://github.com/enuminous/papers/blob/58bd47e11c9bf9fc3007d668004831252cef4439/research/unity-001/phase-5/PHASE5_REPORT.md
- U1–U3 requirements: https://github.com/enuminous/papers/blob/58bd47e11c9bf9fc3007d668004831252cef4439/research/moc-001/UNITY_APPENDIX.md
- Continuum Bridge: https://github.com/enuminous/Observatory/blob/ef7befe067568713f3a2875fff91af689d5dc586/CONTINUUM_BRIDGE.md

**Audit authorship:** Monolithic LLC / EFMW research-assistance record.  
**Review status:** AI-assisted desk audit; independent reviewer unassigned.  
**No source-corpus redistribution is implied.**


## Revision 2 intake note — 15 December 2026

The repository now contains the submitted **revision 2** source at [OBSERVATORY_STATIONARY_SCALAR_PAIR_B-TIER-REVISION-2-2026-12-15.md](OBSERVATORY_STATIONARY_SCALAR_PAIR_B-TIER-REVISION-2-2026-12-15.md). This is an intake and status addendum, not a second Zoo audit. The review matrix and judgments above apply to revision 1 only.

Revision 2 adds BX12–BX16 in sections 16–20. Its principal new claims are: (i) interacting-branch sign and mediator bounds; (ii) exclusion of the explicitly stated parameter region in equation (15), addressing the obstruction alternative of WX01 only in that region; (iii) a seven-scalar-reading local inverse result near a full-rank reference; (iv) a generic fourteen-radius separation/injective-derivative result on the stated local family; and (v) a nonuniform sensitivity bound showing that full rank does not imply uniform stable recovery of the coupling in the small-signal family.

**Review status:** all BX12–BX16 are assertions/derivations in the submitted paper and remain independently unchecked. No new Lean formalization, proof build, CI execution, numerical shooting, empirical data, or external referee review is supplied. The paper itself states that it has not constructed an isolated interacting solution outside the excluded region. WX02 and WX03 remain open; WX03 still depends on an isolated profile. The revision's seven- and fourteen-reading results concern calibrated local metric-value maps, not the original eight-acceleration experiment. The original revision-1 audit dispositions are not carried forward as validation of the new sections.

**Disposition of this intake:** preserve revision 1 and its historical audit; index revision 2 as a distinct research amendment; advance BX12–BX16 to independent mathematical review without upgrading the physical status. Physical status remains **UNRESOLVED**.
