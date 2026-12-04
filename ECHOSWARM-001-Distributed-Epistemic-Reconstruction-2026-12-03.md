# ECHOSWARM-001: Distributed Epistemic Reconstruction in Boolean Satisfiability

**Date:** 3 December 2026  
**Release:** Monolithic LLC — development-only synthetic research report  
**Conceptual origin:** A. Beth Jones / TGS:ATE — ECHOSpiral, complementary standings and swarm-based reconstruction, as described in the supplied research discussion.  
**Experimental implementation and analysis:** Monolithic LLC research workflow, AI-assisted implementation under Matthew Chenoweth Wright's direction.  
**Status:** EXECUTED / BOUNDED RESULT / NO GENERAL COMPLEXITY CLAIM.

## Abstract

We investigate whether complementary local views of Boolean satisfiability (SAT) instances permit useful collective structural recognition. Four simulated agents receive disjoint clause shards and exchange forbidden-pattern summaries. Their merged representation recovers three-variable XOR constraints, allowing Gaussian elimination over GF(2) before a bounded portfolio search. Six experimental arms are evaluated on 96 seeded synthetic CNF instances, yielding 576 solver evaluations. An adversarial equivalence-preserving representation control adds 192 evaluations over 48 paired parity instances. All 768 recorded evaluations agree with an exhaustive assignment reference, and no search cap is reached. Both distributed and centralized reconstruction solve all 48 unmasked parity instances without branching. The distributed arm reduces aggregate illustrative work by 59.34% against a single-worker baseline on the unsatisfiable XOR family, but centralized reconstruction is cheaper still. Under an equivalent clause-masking transformation, neither reconstruction arm recovers the concealed XOR constraints, and all 48 paired inputs require search. The experiment demonstrates bounded structural recovery, not an inherent distributed computational advantage, novel algebraic SAT solving, or a resolution of P versus NP.

## 1. Research question

Jones's conceptual swarm assigns different agents different informational standings. The hypothesis tested here is that combining complementary local representations can reveal computationally useful structure which the selected conventional search baseline does not explicitly recover. A stronger claim—that the distribution itself supplies an advantage over identical centralized inference—is tested against a centralized reconstruction control.

This experiment is a limited operationalization of Jones's supplied description, not a canonical specification of the full ECHOSpiral architecture. The live TriSphere document was unavailable during the experiment. The conceptual origin is distinguished from the experimental code; no claim of Jones's review, endorsement or legal transfer of IP is made.

## 2. Methods

All inputs are seeded CNF formulas. The four families are satisfiable XOR, unsatisfiable XOR, mixed XOR and random constraints, and random 3-SAT. Each family has six replicates at each of 10, 14, 18 and 22 variables. Six arms run on the same inputs:

| Arm | Method |
| --- | --- |
| A | Single DPLL worker with bounded local decision-nogood learning |
| B | Four diversified workers without shared nogoods |
| C | Four diversified workers with shared decision nogoods |
| D | Four disjoint CNF shards; local forbidden-pattern summaries merged; width-three XOR recovery, GF(2) elimination, then portfolio C if necessary |
| E | Acquisition-accounting control: reuse A's computed result and charge its full acquisition cost, then transmit and recheck a SAT witness |
| F | Centralized identical XOR reconstruction, then portfolio C if necessary |

E is not an independent solver; for UNSAT it inherits A's answer. D and F receive no privileged generator witness. F isolates distribution of the preprocessing step, not a completely single-worker end-to-end architecture. Each search has an aggregate cap of 20,000 visited nodes.

The implementation represents each width-three support by a bit mask of forbidden sign patterns. The union of four local masks recovers a parity equation whenever all four forbidden assignments of one parity are present. Row operations over GF(2) derive contradictions, implied units, or candidate assignments; every reported SAT candidate is checked against its corresponding input. When necessary the method falls back to bounded search.

The reference evaluator enumerates assignments in a separate bitset implementation and is not used by solver decisions. It checks SAT/UNSAT labels for all runs; it does not constitute an independent external audit or supply replayable UNSAT proof certificates. A separate scalar brute-force sanity check of the reference was reported at 10 variables (24/24); that auxiliary check is not included as a separate script in this release.

## 3. Work accounting

The illustrative work proxy is the sum of literal inspections, visited nodes, recorded preprocessing operations, (n+1) times the sum of row XORs and row checks, and logical integer fields transmitted. No exact machine instruction equivalence is claimed. Sorting, allocations and input distribution are not fully charged. The worker schedules are simulated serially in Python, so elapsed times do not measure physical parallel speedup. Memory consumption was not profiled.

## 4. Primary outcomes

Aggregate work proxy totals across each family (24 formulas per family):

| Family | A | B | C | D | E | F |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| XOR SAT | 89,633 | 174,953 | 166,474 | 122,183 | 93,545 | 115,787 |
| XOR UNSAT | 70,686 | 274,355 | 177,799 | 28,740 | 70,686 | 22,389 |
| Mixed | 95,069 | 297,025 | 210,619 | 235,472 | 96,403 | 228,426 |
| Random 3-SAT | 119,493 | 317,047 | 243,160 | 259,274 | 121,570 | 252,740 |

D and F solve all 48 parity instances without visiting a search node. D's reduction relative to A on XOR UNSAT is approximately 59.34%; D costs more on the other three families. F has lower aggregate proxy work than D in every family and identical search-node counts. The stronger claim of advantage attributable to distributed reconstruction is therefore not supported by this pilot. The comparison establishes neither superiority to modern CDCL/XOR solvers nor asymptotic scaling.

## 5. Representation stress test

For each original clause C, substitute the conjunction (C ∨ y) ∧ (C ∨ ¬y), where y is one new shared variable. Resolving the two clauses on y recovers C. The transformed formula is equivalent to the original for either value of y, but the original width-three patterns are no longer directly visible. The 48 transformed parity instances are tested in arms A, C, D and F.

| Parity family | A total proxy | C total proxy | D total proxy | F total proxy |
| --- | ---: | ---: | ---: | ---: |
| SAT | 162,240 | 435,772 | 439,804 | 439,804 |
| UNSAT | 351,155 | 770,325 | 774,357 | 774,357 |

All 192 stress evaluations agree with the reference; none is capped. Both reconstruction arms recover zero XOR rows and visit search nodes on all 48 masked inputs. This is a failure of the specific width-three detector, not an impossibility theorem for structural recognition. The masking transformation is deliberately elementary: bounded resolution on the fresh variable can undo it, so it is a diagnostic test rather than a novel hardness construction.

## 6. Complexity boundary and interpretation

The recognized parity subsystem is a tractable algebraic problem. General SAT is not thereby reduced to that subsystem. Under polynomial-time initialization, polynomially many agents with polynomial total work, polynomial-size communications, and no uncharged oracle or advice, a deterministic swarm admits polynomial-time sequential simulation. A proof of such a solver for arbitrary SAT would establish P = NP. Neither this experiment nor the failure of the detector establishes P = NP or P ≠ NP.

The supported finding is bounded recovery of useful complementary constraint structure. The unsupported claim is an advantage inherent in distributed standings alone. The results are synthetic development evidence, not holdout evidence, hardware benchmarking, independent peer review, Lean verification or a Millennium Prize submission.

## 7. Next experiment

ECHOSWARM-002 is proposed, not executed: bounded adaptive representation recovery (including elimination of the masking variable), an equivalent single-worker centralized control, established CDCL and XOR-solving baselines, then held-out and adversarial instances. Account for the cost of each representation transformation, memory and communication; record SAT witnesses and independently checkable UNSAT proofs. Do not infer general polynomial-time SAT from finite-size successes.

## 8. Reproduction and preserved evidence

The original eight-file bundle is published unchanged alongside this report. Use Python 3.10+ with the standard library, from a local copy of the reproduction directory:

```sh
python run.py
python stress.py
```

These scripts regenerate the CSVs; elapsed times will vary by machine and run. Retain the published CSVs as the original observations and run in a separate copy for replication.

- [Original technical report and reproduction instructions](ECHOSWARM-001/README.md)
- [Primary experimental source](ECHOSWARM-001/run.py)
- [Representation stress-test source](ECHOSWARM-001/stress.py)
- [576 original solver evaluations](ECHOSWARM-001/results.csv)
- [Primary aggregate statistics](ECHOSWARM-001/summary.csv)
- [192 masked-input evaluations](ECHOSWARM-001/masked_results.csv)
- [Original primary execution log](ECHOSWARM-001/run.log)
- [Original stress execution log](ECHOSWARM-001/stress.log)

Each of these eight files was checked against its original local Git blob SHA before publication.

## Related work

Clause sharing and algebraic SAT inference are established approaches. For an example of contemporary distributed SAT solver research, see Schreiber, Rigi-Luperti and Biere, *Streamlining Distributed SAT Solver Design*, SAT 2025, [doi:10.4230/LIPIcs.SAT.2025.27](https://doi.org/10.4230/LIPIcs.SAT.2025.27). The present pilot is not a novelty or priority claim over that literature.

**Conclusion:** bounded epistemic reconstruction succeeds on exposed parity structure, but the representation stress test and centralized ablation constrain the claim. P versus NP remains unresolved.
