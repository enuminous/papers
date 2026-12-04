# ECHOSWARM-001 — distributed epistemic reconstruction

Date: 2026-12-03. Development-only synthetic pilot. Conceptual inspiration: A. Beth Jones's ECHOSpiral/swarm description provided by the user; experimental implementation and analysis developed in this session. The live TriSphere source could not be retrieved, so this is a bounded operationalization, not a canonical implementation of her full architecture.

## Reproduction

Requires Python 3.10+ (standard library only). From this directory:

```
python run.py
python stress.py
```

`results.csv`: 96 seeded CNF instances, six arms each (576 evaluations). Four families × four sizes (10, 14, 18, 22 variables) × six replicates. `summary.csv`: per-family results. `masked_results.csv`: 48 paired parity inputs transformed to an equivalent four-literal representation, tested in four arms (192 evaluations). All 768 evaluations agreed with an independent exhaustive assignment evaluator, with zero cap hits. SAT witnesses checked against original input for that run. UNSAT results independently checked by exhaustive bitset enumeration. No independently replayable UNSAT proof traces emitted. The reference evaluator is not available to the solver and is excluded from solving cost. Separate scalar brute-force sanity checks of the reference evaluator: 24/24 agreements at n=10.

## Arms

A: single DPLL worker with bounded local decision-nogood learning. B: four independent diversified workers; C: four workers sharing bounded decision nogoods. D: four disjoint clause shards, local forbidden-sign pattern summaries merged, complete 3-variable XOR constraints reconstructed from the CNF, incremental GF(2) elimination, implied units or verified candidate; fallback C. F: centralized identical reconstruction, fallback C (isolates distribution of preprocessing, not an entirely single-worker solver). E: full SAT witness obtained by A, then checked again; A's work and elapsed time explicitly charged as acquisition. For UNSAT, E inherits A's result, since there is no witness. E is an accounting control, not an independent solver. No hidden generator witness is supplied to D or F.

## Metrics and findings

Work proxy = literal inspections (including heuristic initialization and final checks) + visited search nodes + recorded preprocessing operations + (n+1) times (row XORs + row checks) + logical integer fields communicated. This is a transparent illustrative proxy, not exact hardware operations; row weights are deliberately explicit. Not every operation (e.g. sorting, allocation) is counted; input distribution is not charged, so communication costs are favorable to D. Serial Python timings are illustrative, not measured parallel wall-clock speedup. No memory profiling. E timing includes A's recorded timing, not a second physical run. Each search is capped at 20,000 aggregate nodes. No holdout; synthetic development families chosen to probe the mechanism.

Total work proxies by family (A/B/C/D/E/F):
- XOR SAT: 89633 / 174953 / 166474 / 122183 / 93545 / 115787.
- XOR UNSAT: 70686 / 274355 / 177799 / 28740 / 70686 / 22389.
- Mixed: 95069 / 297025 / 210619 / 235472 / 96403 / 228426.
- Random 3SAT: 119493 / 317047 / 243160 / 259274 / 121570 / 252740.

D and F solved all 48 unmasked parity instances without branching. D used 59.34% less aggregate proxy work than A for XOR UNSAT, but cost more than A on the other three families. F always had lower aggregate proxy work than D in the main pilot; both made identical search-node visits. C improved aggregate proxy relative to B in all four families. E's acquisition cost was never free.

Stress: replace every clause C with (C OR y) AND (C OR NOT y), where y is one fresh variable shared by all clauses. This preserves the original constraint exactly for either value of y. No original parity support was recovered by the width-3 recognizer, and D and F needed branching on all 48 transformed instances. D's total proxy was 439804 versus A's 162240 for SAT and 774357 versus A's 351155 for UNSAT. The failure is of this detector, not a proof against every representation-reconstruction method.

## Interpretation

The pilot supports recovering useful complementary structure from a CNF; it does not establish an advantage attributable to distribution itself, novelty of Gaussian elimination, general polynomial-time SAT, or a result on P vs NP. Existing clause-sharing and algebraic SAT solvers are important stronger controls. Next: robust structure discovery via bounded resolution (including eliminating the fresh y), centralized adaptive reconstruction with one worker, then held-out industrial and adversarial CNFs, resource-complete accounting and independent proof certificates. Reference for established distributed clause sharing: Schreiber, Rigi-Luperti, Biere, SAT 2025, DOI 10.4230/LIPIcs.SAT.2025.27.
