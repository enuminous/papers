# WE-005 — Reversibility, Reachability, Observer Completeness and Residual Memory

**Date:** 2026-12-04  
**Conceptual origin:** A. Beth Jones / TGS:ATE (ORION architecture, radix analogy, translation without confinement)  
**Mathematical investigation and publication:** Matthew Chenoweth Wright / Monolithic LLC / EFMW  
**Status:** Exploratory mathematical and computational study; locally replayed; not preregistered, independently replicated, peer reviewed, Lean-verified, or a physical experiment.

## Abstract

Seven linked experiments distinguish reversible dynamics, reachability, observer completeness, and residual memory. Prime-square residue rings exhibit an exact two-step collapse under nonzero nonunit multiplication. In the field of order 887, individually reversible operations can confine an orbit to 443 of 886 nonzero states. Auxiliary information can restore injectivity to a finite lossy filter, with minimum alphabet size equal to its largest fiber. Temporal observations can reconstruct initially hidden distinctions, but not those permanently identified by a factorizing observation. In a truncated spectral surrogate inherited from WE-004, all 48 tested generic state/sampling configurations attained full numerical local rank after three observations; stationary hidden states provide an exact global counterexample. These results support a conditional mathematical interpretation of translation without confinement, not a derivation of universal physical laws or agency.

## 1. Provenance and scope

The work follows [WE-003A](WE-003A-Radix-Independence-of-the-Breath-2026-12-04.md), the modular discussion WE-003B, and the WE-004 reciprocal spectral surrogate. ORION conceptual architecture is credited to Jones / TGS:ATE. EFMW mathematical modeling, experiments, and publication are credited to Wright / Monolithic. These attributions do not establish an ownership transfer or joint authorship agreement.

Reversibility (recovering a prior state), reachability (access to other states), observability (identifying underlying states from measurements), and memory (retaining earlier distinctions) are separate properties. The tested mathematical systems were selected by the investigation, not authenticated canonical ORION physical equations.

## 2. WE-005A — Prime-square nilpotence

For prime p, the nonzero nonunits of Z/(p²) are exactly kp, 1 <= k < p. Any product of two such elements is zero modulo p². Multiplication by kp has p possible outputs, since its kernel has p elements; a second nonunit multiplication maps the whole image to zero.

Thus the successive image cardinalities are p² → p → 1. Eight prime-square rings and 881 ordered products were exhaustively checked. In modulo nine, 3 and 6 are the two nonzero nonunits. They are additive inverses of one another, and neither has a multiplicative inverse. This is established ring arithmetic, not evidence of a physical drive floor.

## 3. WE-005B — Reversible confinement

887 and 443 are prime and 886 = 2 × 443. The quadratic-residue subgroup of the nonzero field elements has prime order 443. The nonidentity residues 3, 6 and 9 belong to it and each generates that subgroup (verified by modular exponentiation and exhaustive order computation).

| Multiplicative order | Count |
|---:|---:|
| 1 | 1 |
| 2 | 1 |
| 443 | 442 |
| 886 | 442 |

Breadth-first search on the field gave:

| Allowed operations | Reachable from 1 | Reachable from 0 |
|---|---:|---:|
| Multiply by 3, 6, 9 | 443 | 1 |
| Also multiply by 5 | 886 | 1 |
| Multiply by 3, 6, 9 or add 1 | 887 | 887 |

All these individual operations are invertible. Multiplication by 5 has order 886. Translation by 1 alone cycles through every field element. Reversible confinement therefore depends on allowed operations; it is not information destruction. Finite order is not the same as an involution. No special confinement between six and seven is established.

## 4. WE-005C — Minimum residual memory

**Proposition.** For a finite observation H:X→Y, the smallest alphabet A permitting an injective augmented encoding x→(H(x), L(x)), L:X→A, has size max_y |H⁻¹(y)|.

**Proof.** Every two distinct states in a fiber must have different labels, so the largest fiber gives a necessary lower bound. Assign distinct labels within each fiber, reusing labels across fibers; this reaches the bound. For multiplication by a modulo m, all nonempty fibers have size gcd(a,m), by the kernel of the multiplication homomorphism.

Nine maps were exhaustively tested.

| Modulus | Multiplier | Image size | Minimum memory labels | Recovered states |
|---:|---:|---:|---:|---:|
| 4 | 2 | 2 | 2 | 4 |
| 9 | 3 | 3 | 3 | 9 |
| 9 | 6 | 3 | 3 | 9 |
| 9 | 0 | 1 | 9 | 9 |
| 25 | 5 | 5 | 5 | 25 |
| 49 | 7 | 7 | 7 | 49 |
| 64 | 4 | 16 | 4 | 64 |
| 887 | 3 | 887 | 1 | 887 |
| 887 | 0 | 1 | 887 | 887 |

Three labels, or two fixed-length bits, suffice for multiplication by 3 modulo 9. Memory must be retained before erasure; it is not reconstructed magically afterward. The uniform-source conditional entropy for equal fibers of size k is log₂(k).

## 5. WE-005D — Temporal observer completeness

States x=0,…,63; five transitions: identity, cyclic six-bit left rotation, affine permutation (5x+1) mod 64, right shift, and reset. Six observers: conventional binary digital root on positive code x+1, decimal digital root 1+x mod 9, base-888 root x+1, parity, balanced nine-bin partition floor(9x/64), and full six-bit state.

Exhaustive observation histories of lengths 1…18 (including the t=0 reading): 540 configurations, each over all 64 initial states.

| Transition | Observer | First complete history |
|---|---|---:|
| Rotation | Parity | 6 |
| Rotation | Decimal root | Never |
| Rotation | Balanced nine bins | 4 |
| Affine permutation | Decimal root | 3 |
| Affine permutation | Balanced nine bins | 3 |
| Affine permutation | Parity | Never |
| Right shift | Parity | 6 |
| Right shift | Decimal root | 4 |

Rotation equals 2x−63 floor(x/32), so its residue modulo nine evolves independently of the hidden state. Parity exposes every bit over a six-step rotation. Base-888 root and the full-state control are injective on this deliberately small domain. The result does not compare equivalent hardware costs.

## 6. WE-005E — Permanent passive-observation obstruction

**Proposition.** If H∘F=G∘H, then H∘Fⁿ=Gⁿ∘H for all n≥0, by induction. Two states with identical initial H outputs have identical observation histories forever.

Test: 7,983=9×887 states; three affine maps (a,c)=(1,1),(3,1),(5,7); four moduli 1,9,887,7983; history lengths 1…8. All 96 tested configurations retained exactly as many history classes as the observation modulus.

By the Chinese remainder theorem, combining mod-9 and mod-887 observations reconstructs the initial state exactly:

    x = r887 + 887 * ((2*(r9-r887)) mod 9).

Both observers individually lose information; jointly they distinguish all 7,983 states. This is established mathematics and depends on the complementary observations, not on a universal observer principle.

## 7. WE-005F — Error correction

126 configurations: exact minimum Hamming distance d between all distinct initial-state observation histories. Unique histories with minimum distance d≥1 guarantee correction of floor((d−1)/2) arbitrary symbol errors by nearest-codeword decoding; d=0 means ambiguity even without noise.

| Observation and dynamics | History | Min distance | Correctable errors |
|---|---:|---:|---:|
| Parity, rotation | 6 | 1 | 0 |
| Parity, rotation | 12 | 2 | 0 |
| Parity, rotation | 18 | 3 | 1 |
| Decimal root, affine | 3 | 1 | 0 |
| Decimal root, affine | 6 | 3 | 1 |
| Decimal root, affine | 12 | 8 | 3 |
| Decimal root, affine | 18 | 13 | 6 |
| Parity, right shift | 18 | 1 | 0 |

Symbol errors are not matched bit budgets or realistic physical channel noise.

## 8. WE-005G — Spectral temporal reconstruction

The WE-004 conservative surrogate uses a∈C⁵, b∈C⁹ and the harmonic-product tensor C:

    da/dt = −i B(b) conjugate(a)
    db/dt = −i C(a,a)
    B(b)ij = sum_k Ckij bk.

The observation is the calibrated complex sample vector (M2 a + M4 b)/sqrt(12). The snapshot matrix has complex rank five, i.e. ten independent real readings for 28 real underlying coordinates. An SVD compresses the observations to independent coordinates. This is not an intensity-only or finite-resolution measurement.

Sensitivity equations:

    δa' = −i [B(b) conjugate(δa) + B(δb) conjugate(a)]
    δb' = −2i C(a,δa).

DOP853 integration: rtol=2e−10, atol=2e−12; numerical rank threshold 1e−8; fixed seed 20261205. Directional finite-difference cross-check error 1.78e−10.

16 generic states, four higher-only states and one zero state, with spacings .05, .2, .5 and history lengths 1…6, produced 378 rank evaluations. All 48 generic state-spacing combinations achieved ranks 10,20,28,28,28,28. Higher-only states reached rank 20 and zero state remained rank 10.

Six-sample median smallest singular values for generic states at the three spacings: .0004476, .0083503, .0494142. Numerical full rank supports local identifiability, not global uniqueness or uniform robustness.

### Local nonlinear inverse

Six additional unit-norm synthetic states; six observations at spacing .5. The initial estimate was deliberately placed at distance .05 from the truth. Gaussian noise added independently to the compressed real coordinates.

| Noise standard deviation | Successful solver runs | Median state error | Worst state error |
|---:|---:|---:|---:|
| 0 | 6/6 | 3.0764e−10 | 4.5354e−10 |
| 1e−5 | 6/6 | 2.33736e−4 | 3.58091e−4 |
| 1e−3 | 6/6 | .0331972 | .0563087 |

All 18 optimizations reported success. This is a local reconstruction check initialized near truth, not blind recovery.

### Exact global counterexample

If a=0, every b is stationary. Since M4 has a nontrivial kernel, choose nonzero h in that kernel. The equal-norm states (0,h) and (0,−h) are distinct yet have identical observations for all time. The replay also includes a numerical stationary witness comparing zero to (0,h). Therefore global passive reconstruction fails, even with unlimited ideal memory.

## 9. Evidence ledger

| Experiment | Result |
|---|---|
| A: Prime-square collapse | Exact proof, exhaustive checks |
| B: Reversible confinement | Exact group-theoretic construction and exhaustive field checks |
| C: Minimal auxiliary memory | Exact finite-set proof and exhaustive checks |
| D: Temporal completeness | Conditional on chosen dynamics and observations |
| E: Factorization obstruction and CRT | Exact proof and exhaustive checks |
| F: Error correction | Exact distance calculations for specified histories |
| G: Spectral reconstruction | Numerical local pass; exact global counterexample |
| Universal J=3, excess .09, physical area 144 | Not derived |
| Physical agency, free will or personhood | Not established |

## 10. Reproducibility and release record

The original WE-005 archive was replayed from a clean extracted copy before publication using Python with NumPy 2.3.5 and SciPy 1.17.0, OPENBLAS_NUM_THREADS=1. All nine generated CSV datasets and both JSON summaries matched the archived outputs byte-for-byte in that environment. This is same-investigation replay, not independent replication.

The [replay directory](WE-005-replay/) contains scripts, the original WE-004 tensor/witness encoded as base64, decoding instructions and output hashes. The complete original archive is identified by SHA-256:

    0b1b0558383965aa183d74f299659ca1958a0f912eecc4aa9d1b45b38eaab9bf

Generated data are reproducible from the scripts and pinned witness; exact floating-point byte equivalence on other platforms is not guaranteed.

## 11. Next study — WE-006: Active observation

Test bounded interventions or complementary measurement directions that expose permanently hidden states; measure intervention magnitude, conditioning, reconstruction error, recovery disturbance and global counterexamples. Compare passive and active observation under matched measurement budgets. Authorization constraints should be specified separately from mathematical reachability, and a physical interpretation requires canonical equations and empirical validation.

**Conclusion:** Reversibility does not imply freedom of movement; reachability does not imply observability; memory does not imply recoverability of unobserved distinctions. These results give precise mathematical conditions for the proposed translation architecture, while retaining the negative results and the limits of the model.
