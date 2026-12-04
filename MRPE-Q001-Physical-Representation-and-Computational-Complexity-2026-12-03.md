# MRPE-Q001 — Physical Representation and Computational Complexity Laboratory

**December 3, 2026 | Exploratory research report v1.0 | Monolithic LLC / EFMW**

**Conceptual provenance:** A. Beth Jones / TGS:ATE / ORION, Representation Trap and Option C; prior ORION-MMP-003 (Monolithic execution). Experiment, software and analysis: Matthew Chenoweth Wright / Monolithic LLC, with AI assistance. No assertion of coauthorship approval, endorsement, ownership transfer, empirical confirmation of ORION or Millennium Prize solution.

**Disposition:** EXECUTED SIMULATION. Encoding and exact reference checks PASS. Ideal quantum-query behavior reproduced; no physical advantage, hardware necessity or classical complexity separation demonstrated. All hardware runs NOT RUN.

## Abstract

We compare an explicit-input classical SAT solver, ideal gate-based Grover search, closed-system transverse-field annealing simulation, classical QUBO simulated annealing and a coupled-phase oscillator surrogate. All operate on the same small explicit Boolean constraints, using a faithful penalty encoding where necessary. We enumerate exact ground truth on 80 instances from four families. The experiment records 4,204,044 passing assertions and 87,296 complete input assignments. Matched random search charges each Grover shot its oracle iterations plus classical witness validation. Logical oracle construction, simulator cost, auxiliary bits, penalty precision, preparation, updates, sampling and readout are separated. Finite hit rates and operation counts do not establish a quantum or physical speed advantage. This pilot is a reproducible starting point for a separately approved physical-hardware experiment.

## 1. Motivation and research boundary

In [ORION-MMP-003](https://github.com/enuminous/papers/blob/2dec2d500e216e221ae8091f9b49879a837ecc88/ORION-MMP-003-Access-Cost-and-Nonlinear-Representation-Traps-2026-12-03.md), a nonlinear triangular Boolean permutation requires exponentially many equality-oracle queries when the target is hidden, but has a streaming inverse with 2(n−2) Boolean gates when the explicit vector is available. The Representation Trap is an access-dependent obstruction; it is not itself a computation lower bound.

Beth's [live TriSphere Blueprint](https://tri-sphere-text.abethjones.workers.dev/) was retrieved December 3, including the Millennium Prize Frontier note and row 175 describing choice-driven valve transitions. This supplies conceptual motivation, not a physical Hamiltonian. We do not equate qubits, logical spin bits or oscillator phases with ORION's Filter, nor use the blueprint to assert consciousness, novel physics or computational hardness.

Grover's search has a quadratic black-box query advantage under suitable access, still exponential in the number of variables for a unique marked assignment. Even polynomial-time quantum SAT would not alone settle classical P versus NP. Our question is engineering: when explicit constraints, preparation and measurement are charged, is there evidence to justify a real hardware campaign?

## 2. Experiment design

Read [the protocol](research/mrpe-q001/PROTOCOL.md). This is a bounded exploratory study, not independently preregistered. The frozen-in-code parameters were set before execution. Five sizes n=4,6,8,10,12; four seeds per family/size; 8 readouts per heuristic per case. Four families:

- **Triangular:** nonlinear MMP-003 bijection, encoded as two unit clauses and four ternary clauses per remaining variable. Unique solution; known easy structured baseline.
- **Planted 3-SAT:** random ternary constraints at approximately 4.3 clauses/variable with signs repaired to satisfy a generated witness. The solvers do not receive that witness.
- **Random 3-SAT:** unplanted random signed ternary clauses, same density. Exact SAT status independently established.
- **Contradiction:** random clauses plus opposite unit clauses, explicit UNSAT control.

All variables are permuted and clause/literal order shuffled. DPLL receives only the CNF; a separate analytical triangular inverse uses the original encoding and permutation. Every candidate is verified against the original clauses. Full enumeration is a ground-truth/simulation expense, never assumed free physical oracle construction. No runtime or energy advantage is measured; this is not a strong-solver benchmark.

## 3. Faithful constraint-to-energy map

For each literal, let its unsatisfied bit be u=1−x for a positive literal and u=x for a negative literal. An unsatisfied ternary clause contributes uvw. Introduce auxiliary bit z and the Rosenberg penalty

    P(u,v,z) = uv − 2uz − 2vz + 3z.

For binary inputs P≥0 with P=0 iff z=uv. Represent the clause by

    q(u,v,w,z) = zw + 2P(u,v,z).

When z=uv, q=uvw∈{0,1}. When z differs from uv, P≥1 and zw≥0, so q≥2>uvw. Thus for every x, minimizing over z gives exactly the original unsatisfied-clause count. For unit and two-literal clauses the unsatisfied indicator is already linear or quadratic. One distinct auxiliary per ternary clause gives no auxiliary–auxiliary interactions, so the separable argument extends to the whole CNF. The Ising substitution x=(1+s)/2 yields h_i=a_i/2+Σ_j b_ij/4, J_ij=b_ij/4 and the corresponding constant offset for Q=c+Σ a_i x_i+Σ b_ij x_i x_j. It does not change the objective at binary spin values.

**Executed verification:** 87,296 exact canonical QUBO and Ising evaluations; 4,027,584 individual incorrect-auxiliary strict-penalty checks; 87,296 clause-flag predicate checks. These are exhaustive over original assignments at the chosen sizes, not full enumeration of every auxiliary combination. The separability proof establishes the joint minimum. Auxiliary structure itself is checked. Maximum encoded logical bits 64, maximum nonzero quadratic terms 192; integer coefficient magnitudes and local-field bounds are in the instance-level JSON. Hardware embedding and calibration not performed.

## 4. Algorithms and resource accounting

### 4.1 Classical explicit-input control

A simple recursive DPLL solver with repeated unit propagation examines CNF clauses without hidden labels. The exact decision agrees with enumeration on 80/80 cases, including UNSAT. It is a reference, not state-of-the-art CDCL. The original triangular inverse is supplied as a further structural control, not hidden assistance to other methods. Counts include recursive nodes, decisions, unit assignments and literal inspections. Ground-truth enumeration has 2^n assignments per instance and an explicit literal inspection upper bound.

### 4.2 Ideal gate-based Grover simulation

A real statevector starts uniform, flips phase for every satisfying assignment and reflects about its mean. With M marked states among N=2^n, the expected success is sin²((2r+1)asin√(M/N)); tested for every simulated step. The schedule does **not** receive M. Each of eight shots draws r uniformly in 0,…,ceil√N−1. A classical random-with-replacement shot receives r+1 membership checks, so the comparison includes the quantum readout verification. This fixed schedule is inspired by unknown-count search, not claimed an optimized BBHT implementation. M=0 yields no witness; absence of a witness never certifies UNSAT.

For explicit reversible construction, compute each clause's unsatisfied flag with negative controls implemented by X conjugation; a three-control X uses three Toffoli gates with a clean scratch bit, a two-control X one Toffoli, and a one-control X one CNOT. Conjoin the zero flags into clean work, apply Z, reverse, then uncompute flags. Diffusion can use H/X layers and an analogous multi-controlled phase. For m clauses, the supplied estimate uses n data qubits, m flags and max(m−1,n−1,1)+1 clean scratch bits (work reused between oracle and diffusion), and counts CNOT, Toffoli, X, Z and H separately. These are logical reversible-construction upper bounds; no gate compilation, fault-tolerance, routing or hardware noise simulated. No truth-table synthesis or marked-assignment shortcut in the proposed physical circuit. The ideal statevector uses a precomputed truth table to implement the predicate and is a **classical** simulation with exponential memory/work; it is not a physical oracle implementation. Exhaustive predicate tests verify logical semantics, not an actual compiled reversible circuit.

### 4.3 Ideal transverse-field evolution (annealing simulation)

Simulate H(s)=−(1−s)Σ X_i+s E_CNF with dimensionless time 6.4, midpoint Strang splitting, 64 vs 128 steps. The diagonal E_CNF is the exact original clause-cost Hamiltonian, potentially 3-local. This is deliberately not the same dynamical system as a minor-embedded two-local QUBO on a real annealer. Norm, ground/zero-cost probability, expected clause cost and total variation of coarse/fine readout distributions recorded. Eight measurements from fine resolution, n≤10 only. The threshold is a 0.01 absolute difference in success and ground probability, not a certified integrator error or proof of adiabatic convergence. Simulated pair rotations, diagonal updates and state bytes are reported separately.

### 4.4 QUBO classical simulated annealing

A conventional discrete Metropolis baseline, 48*d single-bit proposals per shot (d original plus auxiliary bits), temperature ramp from 0.75 to 0.02 times maximum local delta bound. Counts proposals, accepted flips, interaction reads and readout bits; retain final states, no post-processing. Record decoded SAT and zero-QUBO hits separately.

### 4.5 Classical coupled-oscillator surrogate

Use a gradient phase energy

    V(θ,t)=Σ h_i cos θ_i + Σ_(i,j) J_ij cos(θ_i−θ_j) − A(t) Σ cos 2θ_i

after dividing fields and couplings by a common local-field bound. Dynamics θdot=−∂V/∂θ; use simultaneous Euler updates with dt=.08, 128 steps and a predetermined ramp A=.05→1.0. At phases 0 or π, spins equal cos θ_i, and at fixed A the injection term is constant across binary states. The continuous energy away from binary phases is a surrogate and time-dependent A does not guarantee monotone energy over the ramp. Uniform random phases; decode cos≥0 as 1. Eight independent starts; no repair or optimization from the readout. First-start refinement repeats 256 half-size steps at same horizon. Counts phase updates and directed coupler evaluations. No circuit, physical oscillators, continuous-time acceleration or measured energy use. Related oscillator Ising work is established; this simplified model is not a reproduction of a particular device.

## 5. Executed results

**4,204,044 assertions passed; zero assertion failures.** 80 instances (56 SAT, 24 UNSAT). 87,296 truth assignments. No heuristic reported a verified SAT witness on an UNSAT instance. Failure to return a witness is not an UNSAT decision.

SAT-case final witness hit rates, eight shots per case; n=12 quantum annealing not run. Exact DPLL classified all cases correctly.

| n | SAT/instances | Grover | Matched random | Ideal QA | Classical SA | Oscillator | Max QUBO bits | Max estimated oracle qubits |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 4 | 12/16 | 64/96 (66.7%) | 23/96 (24.0%) | 61/96 (63.5%) | 27/96 (28.1%) | 10/96 (10.4%) | 21 | 42 |
| 6 | 12/16 | 51/96 (53.1%) | 11/96 (11.5%) | 37/96 (38.5%) | 7/96 (7.3%) | 2/96 (2.1%) | 32 | 62 |
| 8 | 10/16 | 44/80 (55.0%) | 10/80 (12.5%) | 37/80 (46.3%) | 2/80 (2.5%) | 0/80 (0.0%) | 42 | 80 |
| 10 | 12/16 | 47/96 (49.0%) | 2/96 (2.1%) | 23/96 (24.0%) | 1/96 (1.0%) | 0/96 (0.0%) | 53 | 100 |
| 12 | 10/16 | 53/80 (66.3%) | 5/80 (6.3%) | not run | 2/80 (2.5%) | 0/80 (0.0%) | 64 | 120 |

| Family | SAT/instances | Grover | Matched random | Ideal QA* | Classical SA | Oscillator |
|---|---:|---:|---:|---:|---:|---:|
| triangular | 20/20 | 103/160 (64.4%) | 11/160 (6.9%) | 44/128 (34.4%) | 10/160 (6.3%) | 2/160 (1.3%) |
| planted3sat | 20/20 | 89/160 (55.6%) | 25/160 (15.6%) | 70/128 (54.7%) | 18/160 (11.3%) | 5/160 (3.1%) |
| random3sat | 16/20 | 67/128 (52.3%) | 15/128 (11.7%) | 44/112 (39.3%) | 11/128 (8.6%) | 5/128 (3.9%) |
| contradiction | 0/20 | not run | not run | not run | not run | not run |

*Ideal QA only n≤10, hence different denominator for whole-family rows. Common-domain comparison restricted to n≤10 (64 cases, 46 SAT): Grover 206/368 (56.0%), matched random 46/368 (12.5%), ideal QA 158/368 (42.9%), classical SA 37/368 (10.1%), oscillator 12/368 (3.3%). These are descriptive hit fractions, not matched end-to-end cost, confidence intervals, or independent generalization estimates. Multiple shots within an instance are clustered; the family distributions differ. Parameter choices are arbitrary fixed pilot settings and not optimized.

### Cost ledger

- Explicit reference DPLL: 43,370 literal inspections, plus other operations and validation.
- Gate simulation: 7,684 hypothetical phase oracle iterations plus 640 readout checks; matched random gets their sum as membership checks. Statevector work, gate-count estimates, uniform preparation and n bits/shot are itemized per case; hypothetical counts are not physical runtime.
- Quantum anneal: 64 logical statevector cases. 64/64 meet the two probability refinement tolerances; maximum success probability difference 0.000423826, ground probability difference 0.000564491, total variation difference 0.000642566. Retain all discrepancies; even small probability differences do not bound continuous-time simulation error rigorously.
- Classical SA: 1,222,656 proposals, plus initialization, neighbor reads and decode/validation.
- Oscillator: 3,260,416 primary phase updates plus coupler evaluations; first-start decoded result stable under step refinement on 80/80 cases; success status stable on 80/80. Diagnostic extra work itemized. A changed result is numerical sensitivity, not a hardware finding.

It is invalid to combine these different operation units into one speedup number. Even a high hit rate may be expensive when ancilla preparation, coupling precision, device programming, fault tolerance, reset, sampling and readout are included. The solver budget was not equalized in physical time, energy, gates or dollars. The oracle-matched comparison matches a specific restricted query resource, not explicit-input end-to-end cost.

## 6. Conclusions

| Obligation | Disposition |
|---|---|
| Faithful CNF → QUBO → binary Ising encoding | PASS (elementary proof and finite exhaustive checks) |
| Classical ground-truth decision | PASS |
| Ideal Grover amplitude formula | PASS |
| Unknown-count schedule with independently verified witness samples | EXECUTED |
| Ideal transverse-field numerical refinement | 64/64 probability checks within tolerance; detailed discrepancies retained |
| Coupled-phase surrogate, final readout and step sensitivity | EXECUTED; no physical measurement |
| Physical gate, quantum annealer or analog oscillator tests | NOT RUN |
| End-to-end advantage over strong classical algorithms | UNRESOLVED |
| Quantum hardware necessary to solve P versus NP | NOT ESTABLISHED |
| P versus NP | UNRESOLVED |

This experiment establishes the controls needed to ask the next question responsibly. It is not evidence that a physical processor will circumvent classical complexity. An actual hardware test requires a separate compute budget, calibrated devices, held-out data, pinned compilation/embedding, stronger classical baselines and a complete end-to-end resource ledger. The [physical validation protocol](research/mrpe-q001/HARDWARE_PROTOCOL.md) specifies that next stage.

## 7. Reproduction and sources

Node.js 22 or later, standard library only. From repository root:

    node research/mrpe-q001/run.mjs > replay.json
    node research/mrpe-q001/verify.mjs research/mrpe-q001/results.json replay.json

Source, all instances, raw sampled outcomes and aggregate results are in [the evidence directory](research/mrpe-q001). CI replays the source and checks all exact fields and floating values (absolute tolerance 1e−7 for noninteger values). Initial execution was performed before commit; inspect CI rather than infer a result from publication. No independent replication, physical hardware, Lean verification or peer review claimed.

- A. Beth Jones / TGS:ATE, [The Epistemic Architecture of Millennium Mathematics](https://www.tgsate.com/cosmic-sandbox-master-summary/cst-volume-i-macro-system-rulebook/the-epistemic-architecture-of-millenium-mathematics); [live TriSphere Blueprint](https://tri-sphere-text.abethjones.workers.dev/) (retrieved December 3, mutable source).
- [ORION-MMP-003](https://github.com/enuminous/papers/blob/2dec2d500e216e221ae8091f9b49879a837ecc88/ORION-MMP-003-Access-Cost-and-Nonlinear-Representation-Traps-2026-12-03.md), prior access-cost negative control.
- Boyer, Brassard, Høyer, Tapp, [Tight bounds on quantum searching](https://arxiv.org/abs/quant-ph/9605034), 1996 preprint; known/unknown solution count and ideal query analysis.
- Bennett, Bernstein, Brassard, Vazirani, [Strengths and Weaknesses of Quantum Computing](https://arxiv.org/abs/quant-ph/9701001), 1997.
- D-Wave, [QUBOs and Ising Models](https://docs.dwavequantum.com/en/latest/quantum_research/qubo_ising.html), [Annealing Implementation and Controls](https://docs.dwavequantum.com/en/latest/quantum_research/annealing.html), [Minor-Embedding Best Practices](https://docs.dwavequantum.com/en/latest/quantum_research/embedding_guidance.html); physical implementation differs from ideal logical evolution.
- Wang and Roychowdhury, [OIM: Oscillator-based Ising Machines for Solving Combinatorial Optimisation Problems](https://arxiv.org/abs/1903.07163), 2019; related oscillator model and hardware motivation, not proof of the performance of our surrogate.

**No funds spent, device acquired or vendor contacted.** The result is a bounded software experiment and protocol, not a physical research result.
