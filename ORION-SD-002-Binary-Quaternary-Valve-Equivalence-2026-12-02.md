# ORION-SD-002: Binary–Quaternary Valve Equivalence and the Icosahedral Pairing Obstruction

**A finite combinatorial audit of the Layer 5–Layer 6 transition in the TriSphere architecture**

| Field | Record |
|---|---|
| Experiment | ORION-SD-002 |
| Date | 2026-12-02 |
| Research program | Monolithic LLC / EFMW |
| Underlying architecture and conceptual origin | A. Beth Jones / TGS:ATE / ORION |
| Computational investigation | Matthew Chenoweth Wright / Monolithic, with AI assistance |
| Predecessor | SD-001A, antipodal combinatorial expansion, 2026-12-01 |
| Status | Finite surrogate tests executed and locally replayed; mixed results |
| Release state | Public computational research report; independent review pending |
| Scope | Discrete mathematics, graph theory, symmetry, and finite-state modeling; not empirical physics |

## Abstract

The ORION/TriSphere blueprint proposes a transition from a regular icosahedron at Layer 5 to a 64-node tetrahedral Filter at Layer 6. The predecessor experiment SD-001A identified six antipodal vertex pairs of the icosahedron and hence 64 possible independent binary selections, but did not derive a spatial Filter geometry. The December 2 growth-rule specification introduces a combinatorial multiplication principle and describes three four-way choices. We investigate whether these descriptions can be connected through a structure-preserving map and whether the icosahedron determines the grouping and geometry uniquely. For any fixed pairing of the six binary coordinates, a two-bit Gray code gives an exact graph isomorphism between the six-dimensional hypercube and the Cartesian product of three four-cycles. Exhaustive tests confirm both inverse maps on all 64 configurations and adjacency agreement on all 2,016 unordered distinct pairs. The 15 partitions of the six antipodal axes into three unordered pairs fall into symmetry orbits of sizes five and ten; none is invariant under the full icosahedral symmetry action. A fivefold symmetry alone supplies an elementary obstruction to such an invariant pairing. Five candidate transition graphs on the same 64-state set exhibit different connectivity, and an equal-weight tetrahedral barycentric model collapses the 64 ordered states to 20 spatial locations. The result is an exact combinatorial bridge together with negative results delimiting its interpretation. It neither derives the blueprint's physical geometry nor validates its physical claims.

**Keywords:** ORION, TriSphere, EFMW, icosahedron, antipodal axes, Gray code, hypercube, Cartesian product, symmetry breaking, reproducibility.

## 1. Source architecture and experimental boundary

The live TriSphere blueprint records Layer 5 as the icosahedron and Layer 6 as a 64-node tetrahedral Filter. SD-001A, as recorded in the blueprint on December 1, distinguishes the established antipodal count from the candidate recognition mechanism and the unresolved spatial correspondence. The December 2 growth-rule translation table explicitly distinguishes the twelve vertices at Layer 5 from a toy doubling sequence that reaches 64 at Layer 6. It also associates the Filter with three four-way choices and the breath language of inhale, exhale, and hold.

These are architectural specifications supplied by TGS:ATE, not results of SD-002. SD-002 supplies independently specified mathematical surrogates for testing particular interpretations. In particular:

- The six binary coordinates represent selections across six antipodal axes. Their independence is a model assumption, not a derived physical law.
- A valve is modeled as a coordinate with four discrete states. The pairing of coordinates and the ordering of states are initially chosen, not inferred from the blueprint.
- The three breath operations are modeled as modular increment, modular decrement, and identity. This is a testable candidate, not a settled definition of the underlying architecture.
- A configuration, graph vertex, spatial point, and physical valve are different mathematical or empirical objects. A bijection between configuration labels does not establish that they are interchangeable.

The source blueprint was consulted before SD-002 was run. It is a mutable live document; this report does not include an immutable snapshot or cryptographic digest of that source. The finite computation depends only on the explicitly stated surrogate definitions and does not fetch or execute external data.

## 2. Questions and method

The investigation asks four bounded questions:

1. Can a fixed grouping of six binary coordinates be translated into three four-state coordinates while preserving the natural single-bit adjacency relation?
2. Does the symmetry of the icosahedron select a unique grouping of its six antipodal axes into three pairs without additional data?
3. Do the state count and the inhale/exhale/hold interpretation determine a unique transition graph?
4. Does a natural equal-weight construction from tetrahedral vertices embed all 64 ordered configurations as distinct positions?

The method is deterministic exhaustive enumeration using Python and NetworkX. The tests construct finite simple undirected graphs (without self-loops), enumerate inverse maps, compare every unordered distinct pair of configurations, enumerate graph automorphisms of the icosahedron, and calculate exact integer multiplicities of tetrahedral barycentric coordinates. No stochastic trials, empirical measurements, fitted parameters, or floating-point tolerances are involved. This is an exploratory audit, not an independently preregistered confirmatory experiment. No Lean proof check was performed.

## 3. Result A: Exact binary–quaternary graph equivalence

### 3.1 Definitions

Let

$$
B=\{0,1\}^6, \qquad V=(\mathbb Z/4\mathbb Z)^3.
$$

Equip $B$ with Hamming-distance-one adjacency (the hypercube $Q_6$). Equip $V$ with adjacency when exactly one coordinate changes by $+1$ or $-1$ modulo four (the Cartesian product $C_4\square C_4\square C_4$).

For a fixed ordered grouping of the six binary coordinates into three ordered pairs, define the Gray map

$$
g(0)=00,\quad g(1)=01,\quad g(2)=11,\quad g(3)=10.
$$

Concatenating the three two-bit strings defines $F:V\to B$ by

$$
F(a,b,c)=g(a)\Vert g(b)\Vert g(c).
$$

### 3.2 Proposition and proof

**Proposition 1.** $F$ is a graph isomorphism $C_4^{\square 3}\cong Q_6$.

**Proof.** The four Gray labels are distinct and exhaust the two-bit strings. Thus $g$ is bijective and so is its coordinatewise product $F$. The cyclic consecutive pairs of labels differ in exactly one bit, while the two opposite pairs differ in both bits. Hence a change by $\pm1$ in exactly one quaternary coordinate is equivalent to a change of exactly one binary coordinate. Conversely, any single-bit change alters exactly one Gray block by a cyclic neighbor step. Therefore $F$ preserves adjacency in both directions. $\square$

This identity is standard graph mathematics ($C_4\cong Q_2$ and Cartesian products of hypercubes add their dimensions); the contribution here is its explicit application to the proposed architecture, not a claim to have discovered a new graph-theoretic identity.

### 3.3 Exhaustive verification

| Test | Gray encoding | Ordinary two-bit binary encoding |
|---|---:|---:|
| Round-trip checks, each direction | 64/64 | 64/64 |
| Cyclic edges mapped to hypercube edges | 192/192 | 96/192 |
| Adjacency/non-adjacency agreement | 2,016/2,016 | 1,824/2,016 |
| Isomorphism via the specified map | PASS | FAIL |

Ordinary binary encoding here means the cyclic ordering `00, 01, 10, 11`. It remains bijective but does not preserve the designated cyclic adjacency: two of the four transitions change two bits. The failed control distinguishes a structural result from the bare identity $2^6=4^3$.

**Interpretation.** The Layer 5 binary surrogate and the Layer 6 quaternary surrogate can be connected exactly at the level of a chosen configuration graph. This is not an isomorphism to a measured or independently supplied 64-node tetrahedral Filter graph.

## 4. Result B: The icosahedral pairing obstruction

### 4.1 Antipodal axes and candidate valve groupings

The regular icosahedron has 12 vertices and 30 edges. Graph distance three identifies its six antipodal vertex pairs. Grouping those six axes into three unordered pairs amounts to choosing a perfect matching on a six-element set. There are

$$
\frac{6!}{2^3 3!}=15
$$

such matchings. This count quotients out the ordering of the three pairs and the ordering within each pair; ordered valve labels and bit orientations would introduce further choices.

The enumeration uses all automorphisms of the icosahedral graph and their induced permutations on the antipodal axes. For each matching $m$ and induced permutation $p$, the action replaces each pair $\{a,b\}$ by $\{p(a),p(b)\}$.

| Symmetry test | Exact result |
|---|---:|
| Icosahedral graph automorphisms enumerated | 120 |
| Distinct actions on the six antipodal axes | 60 |
| Unordered matchings | 15 |
| Orbit sizes | 5, 10 |
| Matchings invariant under the entire action | 0 |
| Matchings invariant under the tested order-five permutation | 0 |

### 4.2 Proposition and proof

**Proposition 2.** No perfect matching of the six antipodal axes of the regular icosahedron is invariant under all of its rotational symmetries.

**Proof.** A rotation by $2\pi/5$ about a vertex-to-antipode axis fixes that axis and cyclically permutes the other five antipodal axes. If a perfect matching were invariant under the rotation, the partner of the fixed axis would have to remain its partner after the rotation. The other five axes form a five-cycle, so none of them is fixed. This contradicts the existence of an invariant partner for the fixed axis. $\square$

The order-five permutation recorded in the executable evidence is `(0, 2, 3, 4, 5, 1)` in the script's local axis numbering. The proof does not depend on that numbering.

**Interpretation.** No deterministic, symmetry-equivariant selection of a single perfect matching can be made from the unmarked regular icosahedron alone. An oriented frame, marked seam, extra observer data, or another structure could select a matching. A set or distribution of possible matchings can also preserve symmetry. The obstruction applies to this particular pairing construction; it is not an impossibility theorem for every conceivable 64-state encoding or tetrahedral construction.

The two computed orbits also show that not all pairings are equivalent under the induced icosahedral action, even though every chosen pairing admits an abstract Gray-coded product graph. The geometric and abstract graph questions must therefore remain separate.

## 5. Result C: The breath does not determine connectivity without a coupling law

The test models local operations on a four-state coordinate by

$$
I_i(x)=x+e_i,\qquad E_i(x)=x-e_i,\qquad H_i(x)=x,
$$

where all coordinate arithmetic is modulo four. On each of the 64 states and three coordinates, the program checks $E_i(I_i(x))=x$ and $H_i(x)=x$. All 192 inverse checks and 192 identity checks pass. These properties follow immediately from modular arithmetic; the enumeration confirms their implementation.

However, the number of states alone does not specify which moves may occur jointly, which produces the following distinct graph models.

| Candidate graph | Allowed transitions | Edges | Degree | Components | Diameter* | Triangles |
|---|---|---:|---|---:|---:|---:|
| Synchronized breath | All three coordinates step together by the same sign | 64 | 2 | 16 | — | 0 |
| Linear product $P_4^{\square3}$ | One coordinate steps along a noncyclic path | 144 | 3–6 | 1 | 9 | 0 |
| Cyclic product $C_4^{\square3}$ | One coordinate changes by $\pm1$ modulo four | 192 | 6 | 1 | 6 | 0 |
| Complete-coordinate product $K_4^{\square3}$ | One coordinate changes to any other value | 288 | 9 | 1 | 3 | 192 |
| Independent simultaneous breath | Each coordinate independently steps by $-1,0,+1$ modulo four; at least one changes | 832 | 26 | 1 | 2 | 2,816 |

\* Diameter is reported only for connected graphs. All five graphs have 64 vertices. The hold operation is an identity and is not represented by a self-loop in these simple graph comparisons. The linear and complete-coordinate graphs are control models, not claimed breath laws.

The synchronized model has 16 disjoint four-cycles: the differences $x_2-x_1$ and $x_3-x_1$ modulo four are conserved, producing 16 classes. The independent simultaneous model is connected and has diameter two: every modular displacement in each coordinate can be achieved in at most two steps, with all coordinates acting simultaneously. Graph invariants therefore separate these candidates exactly.

If inhale/exhale/hold instead names an additional independent global state, the product has $64\cdot3=192$ states. If it names an independent phase for each of three valves, it has $64\cdot3^3=1,728$ states. These are conditional counts, not claims about ORION. The architecture must specify whether the terms denote transition operations, independent state coordinates, or constrained phases.

**Interpretation.** The evidence demonstrates underdetermination within the tested surrogate family. It does not establish that the full blueprint lacks a coupling law; it establishes that the count and the particular local transition vocabulary are insufficient by themselves to select one of these graphs.

## 6. Result D: Equal-weight tetrahedral embedding fails injectivity

Let $v_0,v_1,v_2,v_3$ be affinely independent tetrahedron vertices. Consider the candidate embedding

$$
T(a,b,c)=\frac{v_a+v_b+v_c}{3},\qquad (a,b,c)\in\{0,1,2,3\}^3.
$$

The map is symmetric under permutation of the three coordinates. Consequently, it identifies ordered triples with the same multiplicities $(n_0,n_1,n_2,n_3)$, where $n_i\geq 0$ and $\sum_i n_i=3$. Affine independence implies that distinct multiplicity vectors yield distinct barycenters. Stars-and-bars gives precisely

$$
\binom{3+4-1}{4-1}=\binom{6}{3}=20
$$

positions, not 64.

| Multiplicity of each spatial location | Distinct locations | Ordered configurations represented |
|---:|---:|---:|
| 1 | 4 | 4 |
| 3 | 12 | 36 |
| 6 | 4 | 24 |
| **Total** | **20** | **64** |

There are 96 colliding unordered pairs of distinct ordered triples: $12\binom{3}{2}+4\binom{6}{2}=96$. The result is exact and does not rely on numerical coordinates or floating-point collision tests.

**Interpretation.** This candidate embedding is non-injective. Equal weighting destroys the ordering of the three choices. Unequal weights, orientation-dependent coordinates, or other geometric constructions may avoid these collisions; none was validated by SD-002. The phrase "64-node tetrahedron" alone does not specify an embedding, adjacency, metric, or physical field.

## 7. Consolidated result register

Here PASS means the stated finite mathematical property holds under the explicit model. FAIL means the specified candidate property is false, not that the entire TriSphere architecture is refuted.

| Claim tested | Result | Evidence boundary |
|---|---|---|
| A bijection exists between six binary coordinates and three quaternary coordinates | PASS | Explicit inverse maps; exhaustive enumeration |
| Gray-coded cyclic graph equals $Q_6$ via the encoding | PASS | Elementary proof and all 2,016 pair comparisons |
| Ordinary binary cyclic encoding preserves all adjacency | FAIL | 96 of 192 edges preserved |
| A unique fully symmetry-invariant perfect matching exists | FAIL | Order-five obstruction; exhaustive automorphism enumeration |
| The state count and local operation labels select a unique transition graph | FAIL | Non-isomorphic candidate graphs with identical state count |
| Increment/decrement are inverse; hold is identity | PASS | 192 checks for each property under the surrogate |
| The specified equal-weight tetrahedral map is injective | FAIL | 20 distinct locations from 64 configurations |
| The actual ORION Filter geometry is derived | UNRESOLVED | No target coordinate or incidence specification was supplied for comparison |
| Standing selects the pairing mathematically | UNRESOLVED | No frozen symmetry-breaking selector tested |
| Empirical physical validity | NOT TESTED | No measurements or physical predictions evaluated |
| Lean kernel verification | NOT RUN | No Lean proof artifact or kernel execution |

## 8. Implications and next experiment: ORION-SD-003

The useful transition from SD-001A to SD-002 is the move from equal cardinality to a conditional graph isomorphism, together with a precise obstruction to treating that isomorphism as uniquely induced by icosahedral geometry. The next study should test whether explicit observer data can supply the missing symmetry breaking.

A candidate SD-003 protocol, not yet executed, would define the six antipodal axes as unoriented lines and a specified observer state $o$ (for example a unit direction or an oriented frame). It would define a matching selector $s(o)$ into the 15 matchings and require equivariance under joint rotation:

$$
s(Ro)=R\cdot s(o).
$$

Before execution, freeze the selection rule, the treatment of ties and degenerate observers, the test set, and the pass criteria. For generic observers the test should ask whether the selector uniquely chooses a matching without arbitrary label-dependent tie breaking; for symmetric observers it should retain ties or report an obstruction rather than silently break symmetry. Compare against label permutations, a random-matching baseline, and observer-frame perturbations. If a target Filter incidence graph or embedding is supplied by TGS:ATE, separately test whether the selected pairing and transition law map into that target. If no such target is supplied, report only selector properties, not geometric validation.

"Standing" is used here solely as a candidate name for the additional input in the source architecture. No theological, psychological, or physical interpretation is established by the proposed formalization.

## 9. Reproducibility and evidence custody

The finite tests are delivered with the original [executable source](ORION-SD-002-evidence/run.py), [machine-readable results](ORION-SD-002-evidence/results.json), [dependency pin](ORION-SD-002-evidence/requirements.txt), and [SHA-256 manifest](ORION-SD-002-evidence/SHA256SUMS). The computation was locally replayed during preparation of this report on December 2, 2026, with Python 3.13.5 and NetworkX 3.6.1. Its stdout matched the supplied `results.json` byte for byte.

From the directory containing the report:

```sh
cd ORION-SD-002-evidence
python -m pip install -r requirements.txt
python run.py > replay.json
cmp results.json replay.json
sha256sum -c SHA256SUMS
```

The byte comparison is specific to the recorded environment and serialization, including graph enumeration labels and ordering. On another version, structural metrics may agree even if incidental enumeration labels differ. No independent third-party reproduction, authenticated timestamp, immutable source snapshot, or signed release is asserted. The local hashes identify the evidence bytes; they do not by themselves establish authorship, external custody, or empirical validity.

| Artifact | SHA-256 |
|---|---|
| `run.py` | `88f2aae1976a5ada1f768a93734b0651c1a63c137025e0b81fc5b972fb84cf07` |
| `results.json` | `e8bc41bfb416756006d88bbd4c29ca35718b7eba11818acfff789f958b48c8bb` |

## 10. Conclusion

SD-002 establishes that a chosen pairing of six binary coordinates can be translated exactly into three cyclic four-state coordinates without loss of single-bit adjacency. It also establishes that unmarked icosahedral symmetry cannot select a unique invariant pairing and that the tested equal-weight tetrahedral realization is not injective. Multiple incompatible transition graphs with 64 states demonstrate the need for a further coupling specification. These findings preserve the successful combinatorial result while exposing what it cannot establish. The remaining task is not to restate the number 64 but to specify, test, and independently validate the selection rule, transition graph, and spatial realization that would connect it to the actual Layer 6 Filter.

## References and provenance

1. A. Beth Jones / TGS:ATE / ORION. *The 13-Layer Tri-Sphere: Equations for a Closed Loop*. [Live blueprint](https://tri-sphere-text.abethjones.workers.dev/), December 2, 2026 material consulted before SD-002. Mutable source; interpretive architecture, not established physics.
2. A. Beth Jones / TGS:ATE. [*Growth Rule Translation Table for Matthew — 2026-12-02*](https://drive.google.com/file/d/1ibq-bcyBCR_87l6y-XNUaTjvNIiSceZw/view). December 2, 2026. Source of the layer map and explicit divergence from the toy doubling model.
3. SD-001A, *Antipodal combinatorial expansion*, December 1, 2026, recorded in the [live TriSphere blueprint](https://tri-sphere-text.abethjones.workers.dev/). Predecessor result; 64-state count with unresolved geometry.
4. NetworkX, [reference documentation](https://networkx.org/documentation/stable/). Computational graph library; actual replay version pinned to 3.6.1.
5. ORION-SD-002 computational record, December 2, 2026. [Source](ORION-SD-002-evidence/run.py); [results](ORION-SD-002-evidence/results.json); [hash manifest](ORION-SD-002-evidence/SHA256SUMS).

**Attribution note.** The underlying ORION/TriSphere architecture and its conceptual vocabulary are credited to A. Beth Jones / TGS:ATE. SD-002 is a Monolithic/EFMW computational audit and mathematical interpretation of a bounded subset of that architecture. No assignment of ownership, licensing rights, or publication authorization is implied by this report.
