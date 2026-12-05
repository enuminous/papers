# Audit, rejected branches, and remaining obligations

Frozen protocol is PROTOCOL.md. Numeric run is run.py. Outcome details and all thresholds are in results/results.json; symbolic identities are in results/symbolic_checks.json. No observations were newly collected, no physical lab was run, and no files were published externally.

| Operation | Inputs -> transformation -> output | Criterion | Outcome |
|---|---|---|---|
| Source restriction | frozen C1 -> delete inactive fields/couplings before variation | each branch has explicit action | distinct linear-scalar, quadratic-scalar, and new-vector actions |
| Normalization derivation | Jordan action -> Einstein canonical field -> DEF charge | no factor-of-sqrt(2) ambiguity | checked algebra; derivative charge cross-check |
| Stellar convergence | fixed EOS/mass/b -> tolerances, step and exterior radius changes | charge relative change <1e-5 | numeric JSON |
| Null and domain controls | b=0; eta=0; Z<=0 | zero scalar charge; zero growth; reject bad Z | numeric JSON |
| Constraint check | Einstein Gaussian initial data -> Jordan Hamiltonian and independent scalar stress | relative residual <1e-6 | numeric JSON; finite-difference check also included |
| Theorem hypothesis check | time-symmetric scalar slice -> Corollary4.1 bound | xi in range, weighted norm below threshold, complete spin AF data | supported analytic application, not theorem reproof |
| Reduced vector dynamics | Stueckelberg action -> eliminate A0 -> kinetic forms/principal speed | positive kinetic factors and real luminal high-frequency cone | symbolic on prescribed scalar background only |
| Energy transfer | original-coordinate oscillator -> field energy minus accumulated pump work | relative error <1e-6 | numeric JSON |
| Independence/novelty | compare source and methods | no established result relabeled as discovery | all three are worked applications or extensions, not new laws |

## Development failure retained

The initial energy diagnostic used 12,001 output points regardless of exterior size. The second-order finite-difference Hamiltonian residual was 1.0593286253e-6 on the R=12 domain and 4.1953746106e-6 on R=24, above the 1e-6 target. The scalar-stress/Hamiltonian identity already agreed at about 7e-16. The fixed point count made diagnostic spacing worse when doubling the exterior. The repair fixes output spacing to at most 0.00025; it does not change amplitude, couplings, ODE equations, threshold, solver tolerance, or target. Final finite-difference values are retained in results.json. Do not interpret a precision-check repair as physical confirmation.

## Source-driven theorem route refinement

The protocol anticipated that geometric constants might obstruct a generic Theorem3.1 application. Section4.1 supplies C0=0 for time-symmetric source-free scalar data; Theorem3.2 then avoids those constants. This analytical simplification is documented in DERIVATIONS.md. General interacting C1 and quantum energy conditions remain unresolved. This run does not use Conjecture5.1.

## Explicit rejected or unresolved interpretations

- **Rejected:** b=.1 unscreened massless branch is viable under Cassini. Its gamma-1 is approximately -0.037.
- **Rejected:** a nonzero toy dipole prediction is a detected effect or a new observational limit.
- **Rejected:** close charge convergence makes the polytropic EOS a realistic neutron-star EOS.
- **Rejected:** C1 already contains massive Proca/Stueckelberg degrees of freedom.
- **Rejected:** resonance is energy from nothing; pump work accounts for the vector energy change.
- **Rejected:** negative pointwise Jordan energy forces negative ADM mass.
- **Unresolved:** actual J1738 charge prediction with calibrated measured-G masses, realistic EOS, observed-mass covariance, and theory-specific timing likelihood.
- **Unresolved:** massive scalar star matching, eccentric-harmonic flux and induced binary charges.
- **Unresolved:** general C1 positive-energy theorem for all couplings and fields.
- **Unresolved:** full nonlinear scalar-vector-fluid hyperbolicity and stellar resonance including backreaction. No nonlinear vector-star lab is claimed.

## Anti-circularity

The b=.001 target, stellar EOS, scalar pulse and vector scan were fixed before execution. No astronomical data selected the parameters. The vector peak is explicitly scan-selected, not an independent confirmation. Stellar extraction and its fixed-baryon derivative share the same equilibrium code, so they are consistency checks, not independent implementations. The scalar-stress identity and the surface/volume mass use different formulas but share computed fields. Floquet and direct coordinate evolutions share the specified ODE model. Formal verification, empirical assurance, and independent replication are not implied.

## Minimal follow-on tests with failure conditions

1. Fit the same stipulated massless branch using a physically calibrated star sequence and at least two independent nuclear EOSs plus observed-mass covariance. Fail the proposed parameter point if the full timing likelihood excludes its predicted excess under the declared confidence rule. No such likelihood is constructed here.
2. Extend the scalar initial data to nonzero normal momentum or interacting fields; independently bound every new negative-energy term. Leave theorem coverage unresolved if any bound cannot be proved.
3. Derive the complete scalar-vector-fluid principal symbol before nonlinear resonance evolution. Reject a background when a kinetic eigenvalue reaches zero or the characteristic roots cease to be real; reject a closed-system simulation if its energy transfer cannot be balanced including the scalar/fluid.
