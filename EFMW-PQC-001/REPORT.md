# EFMW-PQC-001 — Recursive Cryptographic Revocation and Migration Assurance

**Executed:** 2026-12-06. **Status:** exploratory synthetic prototype; distinct advantage over equivalent graph assurance not established. No actual cryptographic implementation or security claim validated. Prepared for Monolithic LLC's EFMW research program; not published.

## Design and evidence

See `PROTOCOL.md` for the specification recorded before execution, `run.py` for the Python 3 standard-library-only implementation, `results.json` and `results.csv` for the full results, and `per_system.csv` for individual system outcomes. Run `python run.py` in this directory to reproduce decision counts, finite enumeration, and locally measured timings. Timing measurements will vary. The 10,000 systems use a fixed seed (20261206) with 1,250 systems in each of eight strata and five post-event checkpoints, yielding 50,000 decisions per arm and 200,000 total. There are 7,461 truly ineligible systems and 2,539 eligible systems (37,305 and 12,695 decisions respectively).

## Results

| Arm | False authorization (ineligible) | False rejection (eligible) | Ineligible still authorized at final checkpoint | Mean first denial latency among detected systems (checkpoints) | Mean prototype eval time (microseconds) |
|---|---:|---:|---:|---:|---:|
| A: local nonrecursive policy | 34,249/37,305 (91.81%) | 0/12,695 (0%) | 6,699/7,461 (89.79%) | 0.990 | 0.147 |
| B: basic graph revocation | 17,321/37,305 (46.43%) | 0/12,695 (0%) | 2,461/7,461 (32.98%) | 1.003 | 2.606 |
| C: EFMW-inspired candidate | 9,239/37,305 (24.77%) | 3,180/12,695 (25.05%) | 597/7,461 (8.00%) | 0.911 | 6.101 |
| D: equivalent conventional assurance | 9,239/37,305 (24.77%) | 3,180/12,695 (25.05%) | 597/7,461 (8.00%) | 0.911 | 4.935 |

C versus B: 8,082 fewer false authorizations (21.66 percentage points, 46.66% relative reduction), with 3,180 additional false rejections. C and D agree in all 50,000 paired decisions. Therefore the improvement over B is attributable to the additional evidence and completeness checks, not a demonstrated novel advantage of EFMW over an equivalent standard graph algorithm. The candidate is a prototype of the proposed EFMW decision rule, not an integration of the existing EFMW codebase. The single-process timing is descriptive only and not a production throughput benchmark; D is faster than C in this run. Detection latency is conditional on detection; undetected systems are right-censored rather than treated as zero-latency successes.

### Failure analysis

- Detectable incomplete inventories: C denied all 614 actually ineligible systems at the final checkpoint, but also all 636 actually eligible systems in this stratum. B missed all 614 ineligible systems. This is a conservative availability trade-off.
- Stale evidence: C denied all 1,250 ineligible systems by the final checkpoint, while B denied none. During observation delay, C still falsely authorized 19.81% of decisions in this stratum.
- Silently incomplete inventories: both C and D missed all 597 ineligible systems. An inaccurate count that agrees with an incomplete observed graph cannot reveal the missing dependency. Count matching is not proof of completeness, authenticity or semantic correspondence.
- Single revocation, cascade, contradictory policy and rollback: B/C/D all rejected every ineligible system by the final checkpoint, with errors during the common observation delay. These event categories share an explicit-denial representation in the model; this does not verify the distinct real protocols that might generate the signals.
- Clean controls: all systems accepted by every arm.

## Finite model check and mathematical interpretation

Exhaustive enumeration of all 64 forward-edge graphs on four labeled, topologically ordered vertices and all 256 assignments of four mutually exclusive local states (valid, explicit denial, stale evidence, count mismatch) checked 16,384 states. Zero mismatches between C and D and zero violations of the observed-closure invariant. The enumeration also checked 49,152 single-node valid-to-invalid transitions at fixed graph structure, with zero instances in which a denied state became authorized solely through such a worsening transition. It does not enumerate all graph mutations, cycles, recovery events, concurrent transitions or combined local defects, and is not a universal machine-checked theorem. Lean/Lake were unavailable in this execution environment.

For a finite graph G and observed local-invalid set I, the candidate authorization condition is that no vertex reachable from the root (including the root) belongs to I. A conventional reverse-edge worklist computes the set of vertices with a path to I: its initial set is I and it repeatedly adds predecessors until no changes remain. Every addition has a path to I, by induction; every vertex with such a path is added, by induction on the path length. Thus the two decisions coincide on this modeled rule. This is a mathematical explanation of the equivalence, not a novel cryptographic theorem.

The missing-information boundary is more fundamental: two complete worlds can produce the same observed graph and evidence while one contains a hidden invalid dependency and the other does not. Any decision rule using only identical observations must produce identical decisions (or identical distributions of decisions). It cannot guarantee correct authorization in both worlds without new trustworthy evidence or conservatively withholding authorization. This is an elementary indistinguishability argument, not a new security proof.

## Disposition

- Synthetic implementation: executed.
- Improvement over basic revocation: observed with material availability trade-off.
- Distinct decision-quality advantage over equivalent graph assurance: not established; proposed criterion fails.
- Universal correctness proof in Lean: not performed.
- Actual PQC primitive/implementation security, authenticated inventory integrity, and real migration validity: not tested.

A subsequent experiment should compare established authenticated inventory and evidence-freshness approaches against a distinctly specified EFMW mechanism under missing or inconsistent provenance, recovery, delayed observations and independently controlled evidence. The new mechanism must be supplied the same trustworthy inputs and tested against equally capable baselines. No claims about ML-KEM, ML-DSA, SLH-DSA, production deployment, quantum attacks or new mathematics follow from this run.
