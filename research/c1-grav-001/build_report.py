import json,hashlib,html,zipfile
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
r=json.loads((P/'results/results.json').read_text()); p=r['pulsar'];e=r['energy']['base'];v=r['vector']
assert r['all_numeric_gates_pass']
assert json.loads((P/'results/symbolic_checks.json').read_text())['checks_passed']==3
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,ax=plt.subplots(1,3,figsize=(14,4.4),layout='constrained')
ax[0].bar(['Toy dipole','Reference uncertainty'],[abs(p['Pbdot_dipole_s_per_s']),3.2e-15],color=['#12a692','#8895aa'])
ax[0].set_yscale('log');ax[0].set_ylabel('Orbital period derivative |dP/dt| (s/s)')
ax[0].set_title('Pulsar: conditional toy prediction')
profile=np.genfromtxt(P/'results/energy_profile.csv',delimiter=',',names=True)
mask=profile['r_over_L']<4
ax[1].plot(profile['r_over_L'][mask],profile['rho_J_L2'][mask],color='#315ad3')
ax[1].axhline(0,color='#aaa',lw=.8);ax[1].set_xlabel('Isotropic radius r/L');ax[1].set_ylabel('Jordan energy density (L^-2, G*=c=1)')
ax[1].set_title('Scalar: positive ADM, local negative region')
zoom=ax[1].inset_axes([.49,.48,.48,.42])
zm=(profile['r_over_L']>1.7)&(profile['r_over_L']<3.3)
zoom.plot(profile['r_over_L'][zm],profile['rho_J_L2'][zm],color='#315ad3')
zoom.axhline(0,color='#aaa',lw=.7);zoom.tick_params(labelsize=7)
zoom.set_title('Outer region: local density < 0',fontsize=8)
scan=np.genfromtxt(P/'results/floquet_scan.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
for mode,c in [('T','#315ad3'),('L','#e56c35')]:
    mask=scan['mode']==mode;ax[2].plot(scan['omega_over_2Omega0'][mask],scan['growth_rate'][mask],label=mode,color=c)
ax[2].set_xlabel('Drive frequency / (2 natural frequency)');ax[2].set_ylabel('Floquet growth rate (dimensionless time^-1)')
ax[2].set_title('Vector extension: prescribed pump');ax[2].legend(title='Mode')
fig.suptitle('C1-GRAV-001 | mathematical models and simulations; no observational validation',fontsize=13)
fig.savefig(P/'results/overview.png',dpi=180);plt.close(fig)
report=f'''# C1-GRAV-001 — Gravity follow-up findings

Matthew Chenoweth Wright / EFMW research • 2026-12-04

**Outcome:** three bounded calculations completed. **20 numerical gates and 3 symbolic identities passed.** These are separate model branches, not one fitted theory. No raw timing-data fit, physical experiment, independent replication, or new law of physics is claimed.

## 1. Pulsar: a computable, small dipole prediction

The one-scalar linear-Ricci restriction of C1, plus an explicitly assumed Jordan-fluid extension, was solved at b=g/Mpl=0.001. A full nonlinear equilibrium calculation with the inherited toy EOS selected Einstein ADM mass 1.46 in bare-G solar labels. A weakly bound white dwarf was approximated by its asymptotic coupling, rather than solving a WD interior.

| Quantity | Computed value | Meaning |
|---|---:|---|
| Neutron-star DEF scalar charge | {p['star']['alpha_DEF']:.12g} | Full nonlinear toy star |
| Weak-body WD charge | {p['white_dwarf_DEF_charge_weak_limit']:.12g} | Approximation, not WD solve |
| Charge difference | {p['delta_DEF_charge']:.12g} | DEF convention |
| Leading phenomenological B | {p['B']:.12g} | 5(delta charge)^2/96 |
| Extra orbital decay | {p['Pbdot_dipole_s_per_s']:.12g} s/s | Massless leading dipole |
| GR reference decay | {p['Pbdot_GR_reference_s_per_s']:.12g} s/s | Same bare-G labels |
| Dipole / reference uncertainty | {p['dipole_over_3p2e_minus15_uncertainty']:.8g} | About 1.83% of 3.2e-15 s/s |
| gamma-1 | {p['gamma_minus_one']:.12g} | Unscreened weak-field prediction |
| G_N/G* | {p['G_N_over_Gstar']:.12g} | Calibration difference retained |

Binary labels use PSR J1738+0333's reference period, masses and eccentricity. The modeled star's radius is {p['star']['R_J_km']:.5f} km under the declared bare-G convention; this conspicuously toy EOS prevents treating these charges as a calibrated observed star. Its dipole lies about 55 times below the chosen one-standard-uncertainty reference scale. This is neither a detection nor a new confidence bound. It does not establish viability under all other tests.

The charge changes by 1.70e-8 relatively under tighter integration; an independent-formula vacuum-tail check agrees to 9.22e-8 relatively. A fixed-baryon derivative cross-check agrees to 1.15e-4 relatively. These checks share the equilibrium solver and are not independent implementations.

The old b=0.1 massless benchmark remains weak-field excluded: gamma-1≈-0.037037. Reducing b here was stipulated before execution, not fitted to pulsar data. The bare scalar is exactly massless; the accompanying threshold table only illustrates fixed-charge circular kinematics, not a massive C1 solution. The constant asymptotic scalar imposes dotG=0.

**Classification:** demonstrated within stipulated toy matter extension; astronomical inference unresolved.

## 2. Positive energy: a nontrivial scalar initial slice satisfies a sufficient criterion

Use a different C1 restriction: xi=1/6, mass=0, Lambda=0, all cross couplings and gauge fields zero. On a time-symmetric complete R^3 slice take the Einstein-frame DEF scalar v=0.1 exp(-r^2/L^2), solve its Hamiltonian constraint, and map to the Jordan metric. No stellar matter is added in this branch.

| Check | Value |
|---|---:|
| ADM geometric mass / L | {e['ADM_mass_over_L']:.13g} |
| Minimum curvature coefficient F | {e['min_F']:.13g} |
| Minimum local Jordan rho × L² | {e['min_Jordan_rho_L2']:.12g} |
| Analytic upper bound kappa C1/2 | {e['kappa_C1_over2_upper']:.12g} < 1 |
| Jordan Hamiltonian / scalar-stress identity residual | {e['Jordan_Hamiltonian_scalar_identity_relative']:.3g} relative |
| Independent finite-difference constraint residual | {e['finite_difference_constraint_relative']:.3g} relative |

The local density is negative in part of the slice, while its total ADM mass is positive. Surface and volume mass formulas agree to 2.28e-12 relatively; doubling the exterior and refining integration changes the mass by 2.40e-12 relatively. These are numerical reproducibility estimates, not rigorous error intervals.

The theorem route closes for this restricted example: Corollary4.1 of Hafemann et al. supplies C0=0 in the time-symmetric case. The analytic bound on the weighted scalar amplitude gives kappa C1/2≤1/300, so Theorem3.2's smallness condition is satisfied without estimating the generic theorem's geometric constants. Regularity, completeness, spin topology, falloff, F>0 and vanishing normal scalar derivative are documented in DERIVATIONS.md. No quantum-energy conjecture is used.

This is a worked application of a published preprint theorem, not a reproof, Lean verification, proof of dynamical stability, or validation of the full C1 family. It establishes positive-energy coverage for a specific source-free scalar initial-data branch.

**Classification:** supported analytic theorem application and demonstrated numerical initial-data construction. Generic C1 coverage unresolved.

## 3. Vector: healthy quadratic modes and driven resonance, with an explicit extension

Frozen C1 has no Proca mass. We separately specify a gauge-invariant Stueckelberg extension with mu>0 and kinetic coefficient Z(phi)=1+4g phi. Eliminating the nondynamical temporal component gives transverse K_T=Z and longitudinal K_L=Z mu²/(Z k²+mu²). For Z>0 and mu²>0 these quadratic kinetic factors are positive and the high-frequency characteristic speed is c. The massless limit has no Proca longitudinal degree of freedom.

A prescribed homogeneous pump Z(t)=1+0.08 cos(omega t) was scanned over 81 frequencies for each polarization, with mu=1 and k=0.3 in dimensionless units. This does not evolve a neutron star or the scalar pump's backreaction.

- Minimum Z: {v['min_Z']:.4g}; lower bound on K_L: {v['min_longitudinal_K']:.10g}.
- Principal transverse resonance: omega={v['peak_T']['omega']:.12g}, Floquet amplitude growth rate={v['peak_T']['Floquet_rate']:.12g} per unit dimensionless time.
- Largest sampled longitudinal rate: {v['peak_L']:.12g}.
- No-drive control: rate below 1e-9; eta=1.1 (Z crossing zero) rejected before integration.
- Canonical/original coordinate solutions agree to 3.63e-15 relatively; vector energy change equals integrated pump work to 3.67e-15 relatively in the recorded run.

The peak is scan-selected, not held-out or observationally preferred. Positive kinetic terms on this prescribed background do not prove hyperbolicity of the full nonlinear scalar-vector-fluid equations. The new Ozinan–Ramazanoglu paper uses a different matter-conformal Proca coupling; its nonlinear stellar result was not reproduced here. Growth draws energy from the specified pump.

**Classification:** demonstrated linear resonance in a declared extension; nonlinear C1-vector astrophysics unresolved.

## Reproduction

Install requirements.txt, then run `python run.py`, `python symbolic_checks.py`, `python build_report.py`. Read PROTOCOL.md first. Machine-readable values, profiles and frequency scan are in results/. The overview is results/overview.png. The first finite-difference diagnostic failure and its fixed-spacing repair are retained in AUDIT.md. Source references, normalizations and novelty assessment are in DERIVATIONS.md. No external repository was modified.

## What this advances

The empirical path now has a concrete scalar-charge-to-orbital-decay calculation. A narrow source-free C1 branch has an explicit positive-energy argument. A possible massive-vector extension has a defined quadratic-domain gate and a reproducible resonance calculation. These are useful evaluation steps; they do not supply experimental confirmation of EFMW.
'''
(P/'FINDINGS.md').write_text(report)
(P/'README.md').write_text('# C1-GRAV-001\n\nStart with FINDINGS.md. Definitions and limitations are in DERIVATIONS.md and AUDIT.md.\n\nRun:\n\n```bash\npython -m pip install -r requirements.txt\npython run.py\npython symbolic_checks.py\npython build_report.py\n```\n\nAll numeric outputs are model results, not observations. No raw pulsar timing fit, full nonlinear vector star evolution, or proof-assistant verification was performed.\n')
(P/'requirements.txt').write_text('numpy==2.3.5\nscipy==1.17.0\nsympy==1.14.0\nmatplotlib=='+matplotlib.__version__+'\n')
manifest={str(f.relative_to(P)):hashlib.sha256(f.read_bytes()).hexdigest() for f in sorted(P.rglob('*')) if f.is_file() and '__pycache__' not in str(f) and f.name!='MANIFEST.json'}
(P/'MANIFEST.json').write_text(json.dumps(manifest,indent=2))
archive=P.parent/'C1-GRAV-001-Reproducible-Research.zip'
with zipfile.ZipFile(archive,'w',zipfile.ZIP_DEFLATED) as z:
    for f in sorted(P.rglob('*')):
        if f.is_file() and '__pycache__' not in str(f):z.write(f,str(f.relative_to(P)))
print('CREATED',archive)
