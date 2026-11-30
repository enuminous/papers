# QG-037–042 — Semiclassical closure and underdetermination
Matthew Chenoweth Wright — Monolithic LLC; AI-assisted drafting
2026-11-29

**Terminal status: logical stopping point accepted by the research lead.** Analytical working record, not independent replication or a completed quantum-gravity theory.

## QG-037 — Exceptional modes
For compact Euclidean Einstein saddles Ric=Λg, S⁴ and S²×S² have volumes 24π²/Λ² and 16π²/Λ², and Einstein–Hilbert actions −3π/(GΛ) and −2π/(GΛ). Classical relative suppression is exp(−π/(GΛ)).
The parallel traceless tensor g₁⊕(−g₂) on the product has eigenvalue −2Λ under D₂=−∇²−2Riemann. Uniqueness not established here. For −3∇²−4Λ the sphere scalar spectrum is Λ[l(l+3)−4], with constant negative mode and five l=1 zero modes; the product spectrum is Λ[3j(j+1)+3k(k+1)−4], with constant negative mode and no zero modes. Killing dimensions are 10 and 6.

## QG-037B — Measure and contour
With inner product C∫g(K_A,K_B)dV and canonical rotation generators, Gram eigenvalues are 144Cπ²/(5Λ³) and 32Cπ²/(3Λ³). Canonical SO(5) volume is 128π⁶/3; SO(3)² volume is 64π⁴, for metric −Tr(AB)/2. The induced connected volume ratio is
(3/(2π²)) (32Cπ²/(3Λ³))³ / (144Cπ²/(5Λ³))⁵ = 3125 Λ⁶/(34012224 C² π⁶).
This retains the correction to the earlier factor-of-32 simplification error. Full isometry groups O(5) and (O(3)²)⋊Z₂ have 2 and 8 components; orientation-preserving subgroups have 1 and 4. Whether disconnected components are quotiented is a physical prescription. C and the full functional measure remain unspecified.
For a>0 the full rotated Gaussian ∫dq exp(aq²/2) is ±i√(2π/a); a half contour gives half that value. Local convergence does not select a global integration cycle.

## QG-038 — Curvature counterterms
Integrated invariants in units π²:
| invariant | S⁴ | S²×S² |
|---|---:|---:|
| R² |384|256|
| Ric² |96|64|
| Riem² |64|128|
| Weyl² |0|256/3|
| Euler density |64|128|

For action addition ∫(αR²+βRic²+γRiem²)dV, the difference is 32π²(−4α−β+2γ). This is an on-shell evaluation, not an off-shell divergence derivation.

## QG-038B/C — Heat-kernel audit
For D=−(∇²+E), integrated a₄=(360(4π)²)⁻¹∫tr[60RE+180E²+30Ω²+(5R²−2Ric²+2Riem²)1]dV on closed manifolds.
Minimal scalar a₄ values are 29/90 and 11/45; difference −7/90. Constant zero-mode subtraction cancels.
For the stated full symmetric tensor operator and vector ghost D₁=−∇²−Λ on Einstein backgrounds, the candidate local integrands (common denominator 360(4π)²) are −10R²−20Ric²+380Riem² and 125R²−8Ric²−22Riem². Their combination B=a₄(D₂)−2a₄(D₁) is (16π²)⁻¹∫[(53/45)Riem²−(58/5)Λ²]dV.
| coefficient | S⁴ | S²×S² |
|---|---:|---:|
| tensor |29/9|70/9|
| vector |358/45|224/45|
| B |−571/45|−98/45|
Difference 473/45. Direct arithmetic substitution checked at publication; bundle-trace derivation requires independent verification.

## QG-039 — Scale closure
For determinants normalized by μ², local log partition-function scale derivative is B under stated conventions. Counterterm running must cancel the local difference; exceptional-mode subtraction and collective-coordinate measure must be included before claiming full RG closure. Full closure UNRESOLVED.

## QG-040 — Finite topology ambiguity
Adding θ∫E₄ dV leaves local classical equations unchanged on closed four-manifolds but multiplies the relative saddle weight by exp(−64π²θ). Thus local field equations and spectra do not uniquely determine relative topology weights without finite coupling data.

This Gauss–Bonnet saddle factor rederives a known result. For the same closed Euclidean saddles, S⁴ and S²×S², [Maulik Parikh, *Phys. Rev. D* **84**, 044048 (2011)](https://doi.org/10.1103/PhysRevD.84.044048), [Eq. (12)](https://arxiv.org/pdf/0909.3307#page=5), obtains the factor exp(4πα/G). In Parikh’s Euclidean action convention, θ = −α/(16πG), so this is exactly exp(−64π²θ). Parikh omits the fluctuation prefactor, so this precedent neither verifies nor rules out the separate candidate prefactor correction in QG-042.

## QG-041 — Contour obstruction
A local quadratic spectrum does not specify the global integration cycle or its thimble coefficients. Absolute physical saddle normalization remains unresolved.

## QG-042 — Conditional relative correction
Previously reported candidate coefficients 1.25594 and 14.24606 give ratio 62797/712303 ≈0.08816, or 91.18% reduction. Common finite counterterms and measure factors cancel only under matched prescriptions. No independent spectral replay is claimed.

## Terminal ledger
Analytical: classical actions, existence of exceptional tensor mode, scalar spectrum, geometric group measure under chosen convention, curvature integrals, finite topology ambiguity, conditional local Gaussian.
Unresolved: uniqueness of negative mode, independent bundle-trace verification, off-shell divergence, complete measure-level RG closure, global contour, finite physical couplings, independent spectral replication, absolute rate, microscopic emergence.
Stop accepted: further elaboration under unchanged inputs cannot fix the finite topology coupling or global cycle. Independent replication and new physical inputs are required. No new numerical spectral execution is claimed.

Reference: M. S. Volkov and A. Wipf, Black hole pair creation in de Sitter space: a complete one-loop analysis, Nuclear Physics B 582 (2000), 313–362. This record does not claim a verified correction to that paper.
