# Access Cost and Nonlinear Representation Traps: An Oracle Lower Bound and Its Explicit-Input Collapse

**ORION-MMP-003 | December 3, 2026 | Research note v1.0**

**Conceptual origin and research direction: A. Beth Jones — TGS:ATE / ORION.** Her Representation Trap and Option C motivate this experiment. Mathematical construction, execution and exposition: Matthew Chenoweth Wright / Monolithic LLC / EFMW, with AI assistance. No unconfirmed authorship, endorsement, legal ownership transfer or physical validation is implied.

**Disposition:** Restricted-query lower bound PASS; proposed representation-independent computational hardness FAIL on this family; P vs NP UNRESOLVED. Analytical arguments and deterministic executed tests, not peer review or Lean certification.

## Abstract

We test whether an exponential recognition obstruction survives a nonlinear constraint representation, public changes of chart, and explicit algebraic access. For every n ≥ 3, a triangular Boolean permutation defines a family of unique-solution systems. A one-bit equality oracle induces exact classical worst-case query complexity 2^n − 1; an arbitrary public bijective chart independent of the hidden instance cannot remove it. In contrast, querying individual residual coordinates costs n returned bits, and explicit access to the nonlinear constraints gives an inverse requiring only 2(n−2) elementary Boolean gates beyond input/output. A generic unit-propagation implementation, given a renamed and reordered CNF without the target vector, recovers the same unique solution with a linear number of clause/literal visits. Exhaustive finite checks and larger seeded cases reproduce both sides. The experiment isolates an access-model obstruction, not an unconditional computation lower bound.

## 1. Provenance and frozen test question

Beth's *Epistemic Architecture of Millennium Mathematics* identifies loss of task-essential relations as the Representation Trap, and treats structured continuation (Option C) as a proposed response. The live TriSphere Blueprint was retrieved on December 3; its December 1 Millennium packet note and December 2 row 175 maintain the distinction between structural states and choice-driven transition operations. The packet does not claim a Millennium solution. We neither infer a physical valve law nor equate this Boolean family with Beth's actual Filter.

ORION-MMP-002, §4.1, gives a minimum supplementary alphabet for unrestricted exact recovery but warns that acquiring those labels may itself be costly. ORION-ESC-002A, as recorded in the prior research, found that phase/sign ambiguity did not imply hard computation when algebraic information was available. The present exploratory test charges information access explicitly. It is an intentionally tractable nonlinear **negative control** for a stronger hardness claim. It is not a benchmark intended to discover a general hard SAT family.

Predetermined checks in the executable: (i) exact uniqueness and chart inversion; (ii) actual equality-oracle calls over all hidden targets at small sizes; (iii) public bijection changes; (iv) acquisition of individual residual bits; (v) independent generic unit propagation on the full CNF; (vi) scaling of the explicit-input methods. No real-time measurement is used as evidence for complexity.

## 2. The nonlinear family and exact model

Let x,b ∈ {0,1}^n, with indices 0,…,n−1. Over the two-element field define

- F(x)_0 = x_0; F(x)_1 = x_1.
- F(x)_i = x_i ⊕ (x_{i−1} ∧ x_{i−2}) for 2 ≤ i < n.

The instance is F(x)=b. This family is genuinely nonlinear in its chosen coordinates for n≥3: the later equations contain a quadratic product. It is not asserted to be computationally hard. Its rule, n and the fact that precisely one solution exists are public. Only b is hidden in restricted interfaces.

**Proposition 1 (unique solution and explicit inverse).** F is a bijection. Read x_0=b_0 and x_1=b_1, and then set x_i=b_i⊕(x_{i−1}∧x_{i−2}). Induction gives F(x)=b and forces every coordinate of any solution in increasing order. This is both existence and uniqueness. The streaming inverse uses two Boolean operations per later coordinate, at most 2(n−2) gates, reads n bits and writes n bits. Thus the explicit vector problem has linear Boolean-gate and streaming bit cost, with O(1) working bits apart from input/output and counters. A conventional explicit CNF uses variable indices, hence O(n log n) bits rather than O(n) bits. Neither an oracle call nor an indexed machine operation is asserted to be a universal unit of Turing-machine time.

## 3. The restricted observation lower bound

Let N=2^n. The membership oracle A_b(x) returns one bit, 1 exactly when F(x)=b. It does not reveal residuals, clauses, gradients, partial-assignment feasibility or the hidden b. We ask for the unique solution x, not the answer to a satisfiability decision question: all these promised instances are satisfiable.

**Theorem 2 (classical exact query complexity).** Every deterministic exact algorithm with this access requires at least N−1 queries in the worst case. A negative response eliminates at most one possible unique solution. On a transcript of fewer than N−1 negative answers, at least two possible solutions remain consistent, and no single output can be correct for both. Distinct negative queries until one candidate remains attain N−1; if positive verification is separately required, the worst case is N. This lower bound is on black-box queries, independent of computing power between queries. It is not a lower bound for SAT on explicit instances.

For a uniform hidden target, any deterministic adaptive algorithm making at most q distinct membership queries and then guessing can succeed for at most q+1 of the N solutions (for q≤N−1). Indeed, until the first positive response its query path is the all-negative path, and after q negatives it has at most one successful final guess. Hence success ≤(q+1)/N. Averaging over the internal randomness yields the same upper bound for a randomized algorithm with a worst-case query cap q, under the uniform target distribution. In particular, a worst-case success guarantee ≥2/3 requires q≥ceil(2N/3)−1. This is the standard classical unstructured-search bound. No quantum-query or general complexity claim is made.

For a fixed enumeration with final-candidate inference, the query multiset over all solutions is 1,2,…,N−2,N−1,N−1. Its mean is (N+1)/2−1/N; its worst case N−1. These numbers are checked in the experiment rather than fit to a trend.

**Proposition 3 (public chart invariance).** Suppose a new chart is a bijection C of the candidate set, specified independently of b, and an algorithm can query A_b(C(z)). A simulator computes C(z) and makes exactly one original membership query. The same argument applies to adaptively selected public charts based on prior transcripts, even with nonlocal computations between queries. Thus they cannot lower the worst-case membership-query bound. This only concerns unchanged oracle information; the cost of implementing a chart is additional. A target-dependent transformation whose construction reads b, obtains extra constraints or uses an existential oracle has changed the access contract. Its acquisition/computation cost cannot be omitted.

## 4. Recognition cost with richer access

Define the residual r_b(x)=F(x)⊕b. At the public zero vector, r_b(0)=b. A coordinate-residual oracle returns r_b(x)_i. Querying n coordinates at x=0 obtains exactly n bits and the streaming inverse then solves the system. Because the family contains N possible distinct solutions and each yes/no transcript leaf can identify only one, any exact deterministic algorithm using binary-return queries needs at least n bits in its worst case. Thus the coordinate-residual interface meets the information bound. A vector-residual query at zero returns n bits in one call, not one bit of information. Input addresses and candidate vectors may have additional costs; the experiment separately counts returned bits and gate work, and makes no claim that transmission of n full candidate vectors is linear bit traffic.

This is the distinction between information content and *availability* of information. The equality-only interface hides n bits but returns answers that usually eliminate one possibility, forcing exponential queries. Residual access is not a free operation on a general equality oracle; reconstructing residuals from it may require the hidden instance to be learned first. The explicit constraints here contain those bits as part of the input.

## 5. Explicit nonlinear CNF: no planted label supplied to solver

For i≥2 and each pair (p,q)∈{0,1}², exactly one triple (x_{i−1},x_{i−2},x_i) is forbidden: (p,q,1⊕b_i⊕(p∧q)). Exclude that triple with a single disjunction of the three complementary literals. Together with the two unit clauses, the CNF has 4n−6 clauses and 12n−22 literal occurrences. It is equivalent to F(x)=b, not a relaxation. Variable names are reversed and the entire clause list is reversed before solving.

**Proposition 4 (propagation closure).** Unit propagation assigns the first two original coordinates. After the two predecessors of a later coordinate are assigned, the clause forbidding the wrong successor becomes unit, forcing the correct successor; induction forces all n variables. A generic occurrence-indexed queue visits each clause at most once per assigned variable occurring in it (at most three visits), inspecting at most three literals per visit. Thus at most 9(4n−6) propagation literal inspections, plus the linear number of input literal occurrences needed to build the index. The supplied generic solver receives only the CNF and n; it does not receive b, the inversion routine, the original constraint order, or a hidden solution. Its implementation uses indexed arrays, so this is a count of indexed operations, not a strict linear Turing bit bound. The input length and indexing overhead are polynomial.

The lower bound does not survive explicit access. Adding quadratic nonlinearity, reversing variables, or applying a bijective representation change is not sufficient to make this family intrinsically hard.

## 6. Executed results

The dependency-free JavaScript experiment executed before publication in a V8 environment. Small tests cover every hidden target for n=3 through 10. Three independent enumerations (identity, bit-order reversal, and the inverse nonlinear chart) actually invoke the equality oracle; each infers the final candidate if all earlier queries are negative. The chart inverse has no access to b. For n≤8, every complete assignment to every target is also checked against the CNF. At larger sizes, 12 deterministic target patterns per size include all-zero, all-one, alternating and fixed-seed pseudorandom cases. These samples are not exhaustive or independent statistical trials. No exponential oracle search was attempted at large n: the worst-case formula follows from Theorem 2, not a measured extrapolation.

- Assertions: 114,236 passed, zero failures.
- Exhaustive targets: 2,040.
- Actual equality-oracle calls across three enumerations: 2,100,156.
- Exhaustive CNF truth-value comparisons: 87,360.
- Larger explicit-input cases: 108, through n=4096.

| n | All targets | Equality worst queries | Equality mean queries | Nonlinear-chart worst | Residual coordinate queries | Inverse gates | Max CNF propagation literal inspections |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 3 | 8 | 7 | 4.375 | 7 | 3 | 2 | 23 |
| 4 | 16 | 15 | 8.4375 | 15 | 4 | 4 | 47 |
| 5 | 32 | 31 | 16.46875 | 31 | 5 | 6 | 71 |
| 6 | 64 | 63 | 32.484375 | 63 | 6 | 8 | 95 |
| 7 | 128 | 127 | 64.4921875 | 127 | 7 | 10 | 119 |
| 8 | 256 | 255 | 128.49609375 | 255 | 8 | 12 | 143 |
| 9 | 512 | 511 | 256.498046875 | 511 | 9 | 14 | 167 |
| 10 | 1024 | 1023 | 512.4990234375 | 1023 | 10 | 16 | 191 |

Reversed-bit and nonlinear-chart enumeration produce the same exact query-count distributions as identity enumeration. The inverse gate count excludes reading/writing n bits. The final column excludes index construction, counted separately below.

| n | Cases | CNF clauses | Explicit vector bits | Inverse gates | Index literal occurrences | Max propagation inspections |
|---:|---:|---:|---:|---:|---:|---:|
| 16 | 12 | 58 | 16 | 28 | 170 | 335 |
| 32 | 12 | 122 | 32 | 60 | 362 | 719 |
| 64 | 12 | 250 | 64 | 124 | 746 | 1487 |
| 128 | 12 | 506 | 128 | 252 | 1514 | 3023 |
| 256 | 12 | 1018 | 256 | 508 | 3050 | 6095 |
| 512 | 12 | 2042 | 512 | 1020 | 6122 | 12239 |
| 1024 | 12 | 4090 | 1024 | 2044 | 12266 | 24527 |
| 2048 | 12 | 8186 | 2048 | 4092 | 24554 | 49103 |
| 4096 | 12 | 16378 | 4096 | 8188 | 49130 | 98255 |

The operation counts are not wall-clock timings; fixed-seed large cases provide executable scaling checks, while Propositions 1 and 4 establish the upper bounds for all n.

## 7. Disposition and relevance to the Millennium problem

| Claim | Verdict |
|---|---|
| Information-obscured, unique nonlinear system can force exponential classical equality queries | PASS — exact, restricted oracle theorem |
| Public coordinate charts alone eliminate that query bound | FAIL — simulation argument |
| Acquiring supplementary recognition bits has a demonstrable cost | PASS — n binary-return queries in the residual model; returned bits explicitly charged |
| The obstruction survives explicit constraints and generic propagation | FAIL — exact constructive upper bound |
| Nonlinearity or exponential hidden candidates establishes a superpolynomial explicit-input lower bound | FAIL as an inference |
| P vs NP decided | UNRESOLVED |

Beth's diagnostic is useful because it tells us to distinguish the phenomenon from its observer's access to it. The important result here is a **sharp separation in access models**: one formulation is provably query-expensive, the same nonlinear system explicitly presented is easy. The lower bound is the standard unique-marked-item bound; the inverse and propagation arguments are elementary. We claim no priority or novel complexity lower bound beyond the explicitly stated example and its use as a research control.

This is not evidence that every apparently hard problem is easy under a different representation. Nor is it a general formalization of Option C: a prescribed chart conversion is not the same as proving a continuation exists at a singularity. No statement about consciousness, physical geometry, or time is inferred.

### Next legitimate proof target

For an explicit-input candidate, fix a uniform encoding and resource measure, require a problem-specific reduction if relevance to P vs NP is claimed, and charge all preparation, auxiliary information, transformations, computation and readout. Audit a family whose structure does not yield this triangular elimination, compare against ordinary SAT/linear-algebraic and nonlocal methods, and seek a theorem whose scope includes every algorithm in the specified class. A lower bound limited to local moves or membership queries is not a general P vs NP result. An empirical failure of many solvers is not a universal lower bound. The present result rules out this particular family as a candidate for the stronger obstruction.

## 8. Reproduction and sources

Run `node ORION-MMP-003-evidence/run.mjs` from the repository root; compare deterministic JSON with `ORION-MMP-003-evidence/results.json`. The workflow `.github/workflows/orion-mmp-003.yml` is configured to run that exact comparison. No packages or network needed. The initial run was performed before commit; independent replication and Lean formalization are NOT RUN at publication. Inspect the actual CI run for the commit rather than inferring its result from the paper.

- A. Beth Jones / TGS:ATE, [The Epistemic Architecture of Millennium Mathematics](https://www.tgsate.com/cosmic-sandbox-master-summary/cst-volume-i-macro-system-rulebook/the-epistemic-architecture-of-millenium-mathematics), originating diagnostic.
- A. Beth Jones / TGS:ATE, [live TriSphere Blueprint](https://tri-sphere-text.abethjones.workers.dev/), accessed December 3, 2026; mutable, not an immutable evidence snapshot.
- [ORION-MMP-002: Representation, Recognition and Symmetry](https://github.com/enuminous/papers/blob/f7614280a4e0b9c2411d9d0a4a18d4322aa47c10/ORION-MMP-002-Representation-Recognition-and-Symmetry-2026-12-02.md), December 2, 2026.
- [MMP-001: Representation Traps and Structured Continuation](https://github.com/enuminous/papers/blob/f7614280a4e0b9c2411d9d0a4a18d4322aa47c10/MMP-001-Representation-Traps-and-Structured-Continuation-2026-12-01.md), December 1, 2026.
- Matt Fredrikson, [CMU 15-414 lecture notes on propositional encodings](https://www.cs.cmu.edu/~15414/s25/lectures/15-sat-encodings.pdf), background on unit propagation.

Conceptual credit for the Representation Trap and research direction rests with Beth. This report is a bounded independent mathematical test inspired by her work, not a publication of her private working packet. All conclusions, including the negative finding, are retained.
