# CirculationHaarness and Omega, Gate 0: A Provenance-Controlled Review of Lucien V. Lavictoire's V3.8 Formalization

**Source author:** Lucien V. Lavictoire  
**Research intake and review:** Matthew Chenoweth Wright  
**Date:** 23 December 2026  
**Status:** Documentary intake complete; independent Lean reproduction unresolved  
**Relationship to EFMW:** Attributed external formal contribution; no equivalence or derivation claimed

## Abstract

This paper records and evaluates the supplied documentary package for Lucien V. Lavictoire's *CirculationHaarness + Omega — Gate 0*, identified by its filenames and theorem inventory as V3.8. The package consists of a two-page theorem-reference inventory and a four-page Lean 4 listing. It describes bounded gate and energy factors, a state-dependent circulation functional, an energy-adjusted functional, an Omega functional with a zero-gate veto, and selected involution-invariance results. The theorem inventory also names relational-structure results involving matchings, duality, and Lie generators.

The contribution is potentially useful as a compact formalization of a gated, bounded functional with explicit conditional non-negativity and a specified involution symmetry. However, the supplied materials do not establish that the entire theorem inventory compiles, because the Lean listing is incomplete, some glyphs are damaged in the PDF rendering, and no pinned toolchain or dependency manifest is supplied. A version discrepancy also remains: the document and filenames say V3.8, while the embedded Lean module comment says V4.0. The author explicitly cautions that the three matching structures are not derived from a Klein four-group and that the commutation table is simplified rather than the standard \(sl(2)\) bracket.

The paper therefore classifies the material as **source-documented, not independently reproduced**. It preserves the distinction between formal properties of the supplied definitions and any physical interpretation, empirical correspondence, or relationship to EFMW foundations. A concrete closure package and independent reproduction protocol are specified.

**Keywords:** formal verification; Lean 4; gated functional; involution; invariance; provenance; mathematical audit; independent reproduction.

---

## 1. Purpose and scope

This is a provenance-controlled intake and mathematical review of two documents supplied by Lucien V. Lavictoire:

1. *Les Theoremes 0 Gate de Lavictoire V3.8* — two-page theorem-reference inventory.
2. *CirculationHaarness Lean V3.8* — four-page Lean 4 listing.

The goal is to preserve what the documents actually state, identify what follows from the visible formal definitions, and distinguish that evidence from claims that require the complete native source and an independently reproducible build.

This paper does not claim to reconstruct missing source code from PDF images. It does not claim to compile the supplied project. It does not interpret the functionals as physical observables. It does not assert that the contribution is derived from, equivalent to, or part of the canonical EFMW equation catalogue.

## 2. Source provenance and version identity

The two supplied PDF artifacts were recorded in the EFMW repository intake at:

- [EFMW external-contributions/lavictoire-gate0-v3.8](https://github.com/enuminous/EFMW/tree/ingest/lavictoire-gate0-v3.8/external-contributions/lavictoire-gate0-v3.8)
- [EFMW formal review boundary](https://github.com/enuminous/EFMW/blob/ingest/lavictoire-gate0-v3.8/external-contributions/lavictoire-gate0-v3.8/FORMAL_REVIEW.md)

The source package has the following provenance records:

| Artifact | Pages | SHA-256 |
|---|---:|---|
| `les_theorems_0_gate_de_Lavictoire_V3.8.pdf` | 2 | `f7a833bb1541c3ab1aa70c93494acac2381610b3e10ddbefa8184e7b7c393c05` |
| `CirculationHaarness_Lean_V3.8.pdf` | 4 | `8c72bade1b0f0312249e893bdc66581c710ad93d391f434b27bb7400446c83fb` |

A version discrepancy must remain visible in any downstream use: the filenames and document headings identify V3.8, whereas the embedded Lean module comment on the first page identifies the module as V4.0. This paper does not silently resolve the discrepancy.

The Lean PDF is not a complete native source distribution. It indicates that further declarations follow the same structure and names additional definitions that are not fully shown. Some mathematical and Lean glyphs are also rendered as replacement squares in the PDF extraction. Accordingly, any normalized snippets below are explanatory transcriptions, not byte-exact source.

## 3. Formal architecture visible in the supplied listing

The visible listing defines a state structure and a sequence of bounded factors. The named objects include:

- `clip01`: clipping to the interval \([0,1]\);
- `chi_L_from`: a threshold/width response involving \(\tanh\) and clipping;
- `Gamma`: a clipped smoothstep-style gate response;
- `sigmaFactor`, `rho`, `B_hat`, `Phi_tilde`, and `S_hat`;
- `gateCirculation`: a product of six gate/state fields;
- `equilibriumFactors`: a product of bounded factors;
- `EnergyFactor`: a clipped energy expression parameterized by `EnergyParams`;
- `CirculationHaarness`, `CirculationHaarnessEnergy`, and `Omega`;
- `involutionSwap`: a transformation exchanging selected state fields.

The visible gate product is presented as:

\[
G(s)=\chi_L(s)\,\chi_\Delta(s)\,\chi_W(s)\,
\chi_{TL+}(s)\,\chi_{93+}(s)\,\chi_{core}(s).
\]

This expression is a mathematical summary of the visible definition, not a claim that the symbols have established physical dimensions or empirical meanings.

The circulation functional is defined with an explicit zero-gate branch. In schematic mathematical form:

\[
H(s)=
\begin{cases}
0, & G(s)=0,\\
G(s)\,\widehat S(s)\,E_{eq}(s)\,\alpha, & G(s)\ne0.
\end{cases}
\]

The energy-adjusted quantity multiplies the circulation functional by the energy factor:

\[
H_E(s,p)=H(s)\,E_{factor}(s,p).
\]

The Omega functional is then formed by multiplying the energy-adjusted circulation by the named \(\Phi_{93,39}\) factor:

\[
\Omega(s,p)=H_E(s,p)\,\Phi_{93,39}.
\]

The listing also shows a separately clipped Omega expression. These definitions establish the structure of the formal object; they do not by themselves establish a physical observable, a calibrated energy, or a correspondence to a measured system.

## 4. Theorem inventory

The two-page theorem-reference document lists the following identifiers, grouped here according to the document's four sections.

### 4.1 Bounds and clipping

- `clip01_bounds`
- `chi_L_from_bounds`
- `Gamma_bounds`
- `sigmaFactor_bounds`
- `rho_bounds`
- `EnergyFactor_bounds`

These results are presented as range or boundedness properties of the corresponding definitions.

### 4.2 Veto and non-negativity

- `circulation_zero`
- `Omega_zero`
- `Omega_nonneg`

The zero-gate properties are tied to the explicit conditional branch in the definition. The visible non-negativity theorem is conditional on non-negativity assumptions for the state/time and gate factors. It should not be generalized to arbitrary unconstrained inputs.

### 4.3 Involution and invariance

- `involutionSwap_involutive`
- `gateCirculation_invariant_under_involution`
- `S_hat_invariant_under_involution`
- `equilibriumFactors_invariant_under_involution`
- `EnergyFactor_invariant_under_involution`
- `Omega_invariant_under_involution`

The visible involution exchanges \(\chi_L\) with \(\chi_{TL+}\), and \(\chi_W\) with \(\chi_{93+}\). The listed invariance results concern this specific transformation and the products defined in the supplied listing. They do not establish a general symmetry principle beyond the formalized objects.

### 4.4 Relational structures and other results

- `lattice_active_implies_gate_nonzero`
- `current_invariants_values`
- `tDual_swaps_dplus_dminus`
- `matchings_all_active`
- `aureumDrive_clipped_bounds`
- `energyWithCoulomb_clipped_bounds`

The theorem inventory names these results, but the four-page Lean PDF does not expose all corresponding definitions and complete proof terms. Their existence as entries in the inventory is source-documented; their compilation and proof status remain unresolved until the complete source package is available.

## 5. What the visible formal properties establish

### 5.1 Zero-gate veto

Because the circulation definition explicitly returns zero when the gate product is zero, the zero-gate result is a formal property of the definition:

\[
G(s)=0\implies H(s)=0.
\]

The Omega zero result follows through the same zero-valued branch and subsequent multiplication:

\[
G(s)=0\implies \Omega(s,p)=0.
\]

This is a precise veto property. It should be described as a property of the encoded functional, not as evidence that a physical process has been experimentally shown to stop circulating when a measured gate vanishes.

### 5.2 Conditional non-negativity

The visible `Omega_nonneg` theorem assumes non-negativity conditions for the time and six factors entering the gate product. Under those assumptions, the proof composes non-negativity results for the clipped factors and the remaining multiplicative terms.

The correct statement is therefore conditional:

\[
\mathcal A(s,p)\implies \Omega(s,p)\geq0,
\]

where \(\mathcal A\) denotes the theorem's explicit hypotheses. The hypotheses are part of the result and must travel with it in every citation or reuse.

This does not establish non-negativity for arbitrary unconstrained states, nor does it establish that the factors have physical units or represent independently measured quantities.

### 5.3 Involution invariance

The listed involution is a particular field exchange. The visible proof strategy relies on the invariance of the products under that exchange. The conclusion is appropriately narrow:

\[
\Omega(\iota(s),p)=\Omega(s,p)
\]

for the defined involution \(\iota\), under the definitions and assumptions in the source.

This is a useful formal symmetry statement about the encoded functional. It should not be elevated to a claim of physical symmetry without a separate mapping from the state fields to physical variables and a justified account of the transformation's physical action.

## 6. Author-stated limitations

The theorem-reference document explicitly preserves two important qualifications:

1. `IndependentMatchings`, `ThreeMatchings`, and `tDualIndependent` implement the three perfect matchings attributed to R. W. H. Marr. They are **not derived from a Klein four-group** in the current formalization.
2. The commutation table is simplified and is **not the standard \(sl(2)\) bracket**.

These limitations are substantive. Downstream descriptions must not characterize the matching structures as a Klein-four-group derivation or describe the current commutation table as a standard \(sl(2)\) representation.

The visible listing also names later structures such as `SymmetryElement`, `SeitzElement`, `latticeGenerators`, `IndependentMatchings`, `ThreeMatchings`, `tDualIndependent`, `LieGenerator`, `aureumDrive`, and `coulombLike`, while indicating that the remaining definitions follow the same structure. Their complete formal content cannot be audited from the supplied pages.

## 7. Verification status

The intake distinguishes four evidence classes:

| Claim | Status | Basis |
|---|---|---|
| The supplied theorem-reference PDF lists the identifiers above | SOURCE-DOCUMENTED | Visible inventory |
| The Lean PDF contains definitions and proof terms for selected bounds, veto, and invariance results | SOURCE-DOCUMENTED | Visible listing |
| The visible Omega non-negativity result has explicit hypotheses | SOURCE-DOCUMENTED | Visible theorem signature and proof |
| All listed theorems compile together | UNRESOLVED | Full source and build environment absent |
| The supplied code is unambiguously V3.8 | UNRESOLVED | Embedded module comment says V4.0 |
| Matching structures derive from a Klein four-group | NOT ESTABLISHED | Explicitly disclaimed by the author |
| The commutation table is the standard \(sl(2)\) bracket | NOT ESTABLISHED | Explicitly disclaimed by the author |
| The functionals correspond to physical observables | NOT ESTABLISHED | No dimensional, semantic, or empirical mapping supplied |
| The contribution is equivalent to an EFMW equation or module | NOT ESTABLISHED | No mapping or equivalence proof supplied |

No clean Lean build, independent compilation, theorem-by-theorem reproduction, or axiom audit is claimed in this paper.

## 8. Relationship to EFMW

The contribution is indexed in the EFMW repository as an **external formal contribution**, linked for research navigation and provenance. It is not merged into or substituted for the frozen EFMW 102-equation Lean review target.

No formal relationship beyond external contribution/navigation is asserted. In particular, this intake does not claim that the contribution:

- implements an EFMW equation;
- depends on a specified EFMW module;
- tests or replicates an EFMW claim;
- is derived from the EFMW foundations; or
- is equivalent to an EFMW object.

Any future relationship should be represented as a typed claim—such as `implements`, `depends-on`, `tests`, `replicates`, `derived-from`, or `equivalent-to`—and supported by explicit evidence and proof obligations.

This separation protects both Lucien's attribution and the integrity of the EFMW corpus. It also allows a potentially useful external formalization to be studied without prematurely absorbing its assumptions or interpretations into another research programme.

## 9. Required package for independent reproduction

The following materials should be requested from Lucien:

1. Complete original `.lean` source file(s), without PDF conversion.
2. Confirmation of the intended source version: V3.8 or V4.0.
3. `lean-toolchain`.
4. `lakefile.lean` or `lakefile.toml`.
5. `lake-manifest.json`, including exact dependency revisions.
6. Exact Lean and Mathlib versions or commit pins.
7. Complete mapping from every theorem-inventory entry to its source declaration.
8. Unedited clean-build output and the command used to produce it.
9. Definitions and intended domains for each state field and parameter.

After receipt, an independent reproduction should:

- hash the native source and manifests;
- build in a clean environment using the supplied pins;
- record warnings, axioms, admitted goals, and external constants;
- reconcile each inventory entry with an exact declaration;
- check theorem statements and hypotheses independently of explanatory prose;
- preserve source files unchanged and report any repaired transcription separately;
- separate formal proof review from dimensional, semantic, and empirical review.

## 10. Conclusion

Lucien V. Lavictoire's Gate 0 package documents a structured formalization of bounded factors, a gated circulation functional, an energy-adjusted Omega quantity, conditional non-negativity, and invariance under a specified involution. The zero-gate veto is explicit in the definition, and the visible proof architecture provides a clear starting point for independent review.

The contribution also contains explicit limitations that must not be lost: the matching structures are not derived from a Klein four-group, and the commutation table is not the standard \(sl(2)\) bracket. The document/version mismatch and incomplete Lean listing prevent a complete independent verification from the current PDF package.

The appropriate disposition is therefore:

> **INGESTED; SOURCE-DOCUMENTED; INDEPENDENT REPRODUCTION UNRESOLVED.**

This is neither a rejection nor a certification. It is a bounded and attributable record that preserves the mathematical content, its assumptions, and the remaining proof obligations. The next decisive step is to obtain the native, pinned Lean project and reproduce the listed results in a clean environment.

---

## Acknowledgment

The formalization and source documents reviewed here are attributed to **Lucien V. Lavictoire**. The organization of the intake, verification-boundary analysis, and EFMW corpus integration record are by **Matthew Chenoweth Wright**. No authorship of Lucien's formalization is implied by its inclusion in the EFMW research corpus.

## Reproducibility and provenance note

The source PDFs, their recorded checksums, the theorem inventory, and the formal review boundary are tracked in the [EFMW external-contribution intake](https://github.com/enuminous/EFMW/tree/ingest/lavictoire-gate0-v3.8/external-contributions/lavictoire-gate0-v3.8). The intake is documentary only. The original PDF artifacts are not replaced by this paper, and a clean Lean build is not claimed.
