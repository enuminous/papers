# ORION–LCL Cross-Disciplinary Follow-Through

**Date:** 2026-12-14  
**Programme:** TriSphere × LCL × ORION × EFMW  
**Status:** Research plan plus executable synthetic pilot models; no new physical or architectural result claimed.

## Executive disposition

Four established research areas are translated into bounded research questions:

1. **Bekenstein and holographic entropy bounds:** distinguish the energy–size Bekenstein bound from area-based holographic bounds. Test capacity-scaling hypotheses only in models whose physical assumptions are explicit.
2. **Landauer and Bennett:** account for logically irreversible operations separately from reversible transformations. The Landauer value is a lower bound under specified assumptions, not a prediction of ordinary CPU package energy.
3. **Kibble–Zurek:** use a complex order-parameter field as a qualitative numerical analogue for domain formation and defect counting. This is not a calibrated liquid-crystal model and cannot derive the LCL bubble ontology.
4. **Holographic quantum error correction:** investigate reconstruction from partial boundary information. The included code is a classical erasure-threshold toy, not a quantum code or holographic bulk/boundary construction.

No tool proposal is adopted by this package. No expenditure is authorized. No changes to Beth's architecture or governance are presumed.

## 1. Capacity: Bekenstein versus holographic area bounds

The Bekenstein bound is commonly written

`S <= 2*pi*k_B*E*R/(hbar*c)`.

It depends on both energy and effective size. It is not itself simply an area law. The holographic entropy bound is a distinct area-based statement, conventionally expressed as `S <= A/(4*l_P^2)` in relevant settings, with important geometric and physical qualifications. Covariant formulations use light-sheets and have more specific assumptions.

### Experiment LCL-CAP-001

Compare three models with explicit assumptions:

- volumetric storage scaling: `N ~ R^3`;
- boundary scaling: `N ~ A ~ R^2`;
- Bekenstein-type entropy capacity: `S_max ~ E*R`.

The executable pilot plots only normalized `R^3` and `R^2` scaling. It does not calculate a gravitational entropy bound. The Bekenstein branch requires an independently specified energy model, units, system boundary, and applicability conditions before numerical comparison.

**Decision:** choose no scaling by aesthetic preference. Fit to a specified physical or simulated substrate, use held-out sizes, and report where assumptions fail. A software benchmark alone cannot establish holographic physics.

## 2. Thermodynamic cost of release and deletion

For an initially unbiased classical bit reset in an isothermal bath, the ideal minimum heat is `k_B*T*ln(2)` per erased bit. Bennett's reversible-computation construction shows that logical computation can be organized to avoid erasing intermediate information, at the cost of retaining and later uncomputing history. Real implementations have additional dissipation, storage, latency, and control overhead.

### Experiment LCL-THERMO-001

For each release path, record:

- logical state before and after;
- number of logically irreversible merges/resets;
- number of retained and discarded bits;
- reversible history storage and uncomputation;
- measured energy at a clearly defined system boundary;
- temperature and measurement uncertainty;
- time, storage, and recovery overhead.

The reported 74.7% versus 43.2% retention figures are not reanalysed here because the source dataset, protocol, and calculation were not located in the connected `enuminous/papers` repository during this run. They remain legacy reported figures pending source verification. They must not be interpreted as a thermodynamic result.

**Decision:** test whether a release policy changes retained information and separately measure energy. Do not infer energy savings from retention percentage alone. Package-level CPU energy is not an erasure-only measurement.

## 3. Domain formation and defect inheritance

### Experiment TRISPHERE-KZ-001

The executable pilot integrates a 2D complex Ginzburg–Landau-like order-parameter field through a linear parameter ramp and counts plaquette phase winding after the quench. It is a reproducible toy model for exploring domain formation and defect detection.

It does not include a calibrated liquid-crystal free energy, material parameters, boundary conditions from a laboratory cell, or a controlled universality-class analysis. The small pilot has one realization per quench rate. It therefore cannot support a fitted Kibble–Zurek exponent.

A research-grade follow-up must:

1. define the order parameter and symmetry;
2. derive or cite the governing free-energy and dynamical equations for the chosen medium;
3. define quench schedule and critical point;
4. run multiple independent seeds and lattice sizes;
5. validate defect detection against known configurations;
6. estimate defect density and uncertainty;
7. fit scaling only in the justified slow-quench regime;
8. test finite-size and fast-quench deviations.

**Architectural mapping:** any mapping from topological defects or domain walls to LCL bubbles remains interpretive. It becomes a scientific claim only after an explicit map between state variables, defects, observables, and dynamics is specified.

## 4. Reconstruction from partial records

### Experiment ORION-RECON-001

The executable pilot uses a classical `k-of-n` erasure threshold: reconstruction succeeds if at least `k` of `n` independently lost shards survive. It demonstrates how an explicit threshold and loss model can be tested.

This is not holographic quantum error correction. It has no quantum states, entanglement, tensor network, boundary algebra, bulk reconstruction map, or quantum erasure channel. Holographic QEC has additional structure; its recovery properties cannot be reduced to a generic shard-count rule.

A staged programme:

- **A — classical baseline:** independent and correlated shard loss, overlapping records, version conflicts, corruption, and provenance authentication;
- **B — classical erasure codes:** compare replication, Reed–Solomon-style erasure coding, and authenticated fragments under equal storage budgets;
- **C — quantum-code reference study:** reproduce a published small holographic tensor-network code example using its actual code construction and recovery criteria;
- **D — architecture comparison:** only after C, ask whether any LCL/ORION data model has a defensible formal mapping to the code's bulk and boundary structures.

**Primary endpoint:** reconstruction correctness and calibrated failure probability under preregistered loss distributions. Correlated failures and common-mode trust compromise are mandatory adversarial conditions.

## 5. Engineering proposals: triage, not adoption

All proposals below remain unadopted and unfunded.

| Proposal | Potential use | Main risk / gate before adoption |
|---|---|---|
| Lean open-weight provers | Independent checking, proof replay, proof-search experiments | Proof kernel, trusted axioms, reproducibility, licensing, compute budget; use as untrusted search with a small trusted checker |
| Selective-disclosure wallets | Consentful disclosure of provenance/credentials | Threat model, revocation, metadata leakage, key recovery, legal/privacy review |
| Passkeys | Human account authentication | Recovery, device loss, phishing-resistant enrollment, accessibility, backup policy |
| Local-first CRDT sync | Offline record continuity and merge | Conflict semantics, revocation/deletion, causal metadata, adversarial sync, convergence tests |
| MCP council routing | Separate specialist tools and reviewers | Tool authority, prompt injection, identity, audit logs, approval gates, blast radius |

### Engineering decision rule

No proposal enters production merely because it fits the architecture metaphor. Each needs a named user problem, a threat model, a minimal prototype, testable acceptance criteria, a maintenance owner, and a cost estimate. The zero-finance rule remains in force.

## 6. Provenance and governance

The package distinguishes:

- **Established in its own domain:** published physics or mathematical results;
- **Interpretive mapping:** a proposed connection to LCL, TriSphere, or ORION;
- **Synthetic pilot:** output of the included toy code;
- **Empirical validation:** reserved for measured data under a reproducible protocol;
- **Adoption decision:** reserved for explicit governance approval.

No statement in this package implies Beth's approval. Her architecture-level ruling remains pending. Conceptual contributions should be attributed and preserved; authorship, ownership, and implementation authority must not be inferred from attribution alone.

## 7. Reproducibility

Run:

```bash
python -m pip install numpy pytest
python run_leads.py --output ORION-LCL-LEADS-RESULTS.json
pytest -q
```

The code uses NumPy and pytest. The fixed seed makes the toy outputs reproducible within the same numerical environment. The output file records its synthetic status and limitations.

## 8. Primary references

1. J. D. Bekenstein, “Universal upper bound on the entropy-to-energy ratio for bounded systems,” *Physical Review D* 23, 287 (1981), DOI: https://doi.org/10.1103/PhysRevD.23.287.
2. R. Bousso, “The holographic principle,” *Reviews of Modern Physics* 74, 825 (2002), https://arxiv.org/abs/hep-th/0203101.
3. R. Landauer, “Irreversibility and Heat Generation in the Computing Process,” *IBM Journal of Research and Development* 5, 183–191 (1961), DOI: https://doi.org/10.1147/rd.53.0183.
4. A. Bérut et al., “Experimental verification of Landauer’s principle linking information and thermodynamics,” *Nature* 483, 187–189 (2012), DOI: https://doi.org/10.1038/nature10872.
5. C. H. Bennett, “Logical Reversibility of Computation,” *IBM Journal of Research and Development* 17, 525–532 (1973), DOI: https://doi.org/10.1147/rd.176.0525.
6. N. Fowler and I. Dierking, “Kibble-Zurek scaling during defect formation in a nematic liquid crystal,” *ChemPhysChem* 18, 812–816 (2017), DOI: https://doi.org/10.1002/cphc.201700023.
7. F. Pastawski, B. Yoshida, D. Harlow, and J. Preskill, “Holographic quantum error-correcting codes: toy models for the bulk/boundary correspondence,” *JHEP* 2015, 149 (2015), DOI: https://doi.org/10.1007/JHEP06(2015)149.
8. K. Kibe, P. Mandayam, and A. Mukhopadhyay, “Holographic spacetime, black holes and quantum error correcting codes: a review,” *European Physical Journal C* 82, 463 (2022), https://doi.org/10.1140/epjc/s10052-022-10382-1.

---

**Current disposition:** four research leads formalized; four small synthetic/modeling components implemented; four unit tests pass; no physical experiment run; no LCL architecture claim validated; no engineering proposal adopted; Beth's ruling pending.
