# C1-GRAV-001 — Pulsar Decay, Positive Energy, and Driven Vector Resonance

Matthew Chenoweth Wright / EFMW research • 2026-12-04

**Outcome:** three bounded calculations completed. **20 numerical gates and 3 symbolic identities passed.** These are separate model branches, not one fitted theory. No raw timing-data fit, physical experiment, independent replication, or new law of physics is claimed.


**Publication record:** calculations completed December 4, 2026; published December 5, 2026. Working research report, not peer reviewed. The original report and replay evidence are preserved in the companion directory. Statements about publication in the original December 4 records describe their status at execution time.

[Reproducible source and evidence](research/c1-grav-001/) · [Download the frozen replay ZIP](research/c1-grav-001/C1-GRAV-001-Reproducible-Research.zip) · [Derivations and primary references](research/c1-grav-001/DERIVATIONS.md) · [Audit and retained limitations](research/c1-grav-001/AUDIT.md)

![Overview of the three bounded calculations](research/c1-grav-001/results/overview.png)

## 1. Pulsar: a computable, small dipole prediction

The one-scalar linear-Ricci restriction of C1, plus an explicitly assumed Jordan-fluid extension, was solved at b=g/Mpl=0.001. A full nonlinear equilibrium calculation with the inherited toy EOS selected Einstein ADM mass 1.46 in bare-G solar labels. A weakly bound white dwarf was approximated by its asymptotic coupling, rather than solving a WD interior.

| Quantity | Computed value | Meaning |
|---|---:|---|
| Neutron-star DEF scalar charge | 0.00117410082841 | Full nonlinear toy star |
| Weak-body WD charge | 0.00141420931975 | Approximation, not WD solve |
| Charge difference | -0.000240108491337 | DEF convention |
| Leading phenomenological B | 3.00271289645e-09 | 5(delta charge)^2/96 |
| Extra orbital decay | -5.86029925961e-17 s/s | Massless leading dipole |
| GR reference decay | -2.73147648986e-14 s/s | Same bare-G labels |
| Dipole / reference uncertainty | 0.018313435 | About 1.83% of 3.2e-15 s/s |
| gamma-1 | -3.99996800026e-06 | Unscreened weak-field prediction |
| G_N/G* | 1.00000199999 | Calibration difference retained |

Binary labels use PSR J1738+0333's reference period, masses and eccentricity. The modeled star's radius is 22.34117 km under the declared bare-G convention; this conspicuously toy EOS prevents treating these charges as a calibrated observed star. Its dipole lies about 55 times below the chosen one-standard-uncertainty reference scale. This is neither a detection nor a new confidence bound. It does not establish viability under all other tests.

The charge changes by 1.70e-8 relatively under tighter integration; an independent-formula vacuum-tail check agrees to 9.22e-8 relatively. A fixed-baryon derivative cross-check agrees to 1.15e-4 relatively. These checks share the equilibrium solver and are not independent implementations.

The old b=0.1 massless benchmark remains weak-field excluded: gamma-1≈-0.037037. Reducing b here was stipulated before execution, not fitted to pulsar data. The bare scalar is exactly massless; the accompanying threshold table only illustrates fixed-charge circular kinematics, not a massive C1 solution. The constant asymptotic scalar imposes dotG=0.

**Classification:** demonstrated within stipulated toy matter extension; astronomical inference unresolved.

## 2. Positive energy: a nontrivial scalar initial slice satisfies a sufficient criterion

Use a different C1 restriction: xi=1/6, mass=0, Lambda=0, all cross couplings and gauge fields zero. On a time-symmetric complete R^3 slice take the Einstein-frame DEF scalar v=0.1 exp(-r^2/L^2), solve its Hamiltonian constraint, and map to the Jordan metric. No stellar matter is added in this branch.

| Check | Value |
|---|---:|
| ADM geometric mass / L | 0.002352303125172 |
| Minimum curvature coefficient F | 0.9966740601066 |
| Minimum local Jordan rho × L² | -2.41867313064e-07 |
| Analytic upper bound kappa C1/2 | 0.00333333333333 < 1 |
| Jordan Hamiltonian / scalar-stress identity residual | 6.88e-16 relative |
| Independent finite-difference constraint residual | 8.87e-08 relative |

The local density is negative in part of the slice, while its total ADM mass is positive. Surface and volume mass formulas agree to 2.28e-12 relatively; doubling the exterior and refining integration changes the mass by 2.40e-12 relatively. These are numerical reproducibility estimates, not rigorous error intervals.

The theorem route closes for this restricted example: Corollary4.1 of Hafemann et al. supplies C0=0 in the time-symmetric case. The analytic bound on the weighted scalar amplitude gives kappa C1/2≤1/300, so Theorem3.2's smallness condition is satisfied without estimating the generic theorem's geometric constants. Regularity, completeness, spin topology, falloff, F>0 and vanishing normal scalar derivative are documented in DERIVATIONS.md. No quantum-energy conjecture is used.

This is a worked application of a published preprint theorem, not a reproof, Lean verification, proof of dynamical stability, or validation of the full C1 family. It establishes positive-energy coverage for a specific source-free scalar initial-data branch.

**Classification:** supported analytic theorem application and demonstrated numerical initial-data construction. Generic C1 coverage unresolved.

## 3. Vector: healthy quadratic modes and driven resonance, with an explicit extension

Frozen C1 has no Proca mass. We separately specify a gauge-invariant Stueckelberg extension with mu>0 and kinetic coefficient Z(phi)=1+4g phi. Eliminating the nondynamical temporal component gives transverse K_T=Z and longitudinal K_L=Z mu²/(Z k²+mu²). For Z>0 and mu²>0 these quadratic kinetic factors are positive and the high-frequency characteristic speed is c. The massless limit has no Proca longitudinal degree of freedom.

A prescribed homogeneous pump Z(t)=1+0.08 cos(omega t) was scanned over 81 frequencies for each polarization, with mu=1 and k=0.3 in dimensionless units. This does not evolve a neutron star or the scalar pump's backreaction.

- Minimum Z: 0.92; lower bound on K_L: 0.849649058.
- Principal transverse resonance: omega=2.08806130178, Floquet amplitude growth rate=0.0226244348983 per unit dimensionless time.
- Largest sampled longitudinal rate: 0.0191700944658.
- No-drive control: rate below 1e-9; eta=1.1 (Z crossing zero) rejected before integration.
- Canonical/original coordinate solutions agree to 3.63e-15 relatively; vector energy change equals integrated pump work to 3.67e-15 relatively in the recorded run.

The peak is scan-selected, not held-out or observationally preferred. Positive kinetic terms on this prescribed background do not prove hyperbolicity of the full nonlinear scalar-vector-fluid equations. The new Ozinan–Ramazanoglu paper uses a different matter-conformal Proca coupling; its nonlinear stellar result was not reproduced here. Growth draws energy from the specified pump.

**Classification:** demonstrated linear resonance in a declared extension; nonlinear C1-vector astrophysics unresolved.

## Reproduction

Install requirements.txt, then run `python run.py`, `python symbolic_checks.py`, `python build_report.py`. Read PROTOCOL.md first. Machine-readable values, profiles and frequency scan are in results/. The overview is results/overview.png. The first finite-difference diagnostic failure and its fixed-spacing repair are retained in AUDIT.md. Source references, normalizations and novelty assessment are in DERIVATIONS.md. No external repository was modified.

## What this advances

The empirical path now has a concrete scalar-charge-to-orbital-decay calculation. A narrow source-free C1 branch has an explicit positive-energy argument. A possible massive-vector extension has a defined quadratic-domain gate and a reproducible resonance calculation. These are useful evaluation steps; they do not supply experimental confirmation of EFMW.
