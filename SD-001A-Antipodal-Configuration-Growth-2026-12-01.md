# SD-001A — Antipodal Configuration Growth and the Tetrahedral Obstruction

**Date:** 2026-12-01  
**Research program:** Monolithic LLC / EFMW / SAM / Orion–TriSphere  
**Status:** Candidate derivation; exact finite checks executed; direct tetrahedral interpretation fails for the specified projection; actual Filter geometry unresolved.

## Abstract

A. Beth Jones's TriSphere Blueprint places an icosahedron with twelve vertices at Layer 5 and a 64-node tetrahedral Filter at Layer 6. The growth-rule discussion proposed that recognition changes additive enumeration into multiplication. We refine that suggestion into a concrete combinatorial operation: choose one sign independently on each of the six antipodal vertex axes of a regular icosahedron. This gives exactly 64 configurations. We test the natural embedding in three dimensions by summing signed representatives of those axes, using exact arithmetic in the quadratic integer ring Z[φ], with φ²=φ+1. All 64 points are distinct. However, the convex hull is a centrally symmetric rhombic triacontahedral zonotope with 32 vertices, 60 edges and 30 quadrilateral facets, not a tetrahedron. Single-bit adjacency yields a six-dimensional hypercube graph, also distinct from tetrahedral connectivity. A second construction identifies three pairs of binary variables with three four-symbol choices, giving 4³=64; this can label depth-three tetrahedral branches or cells, but does not establish 64 distinct geometric vertices. An icosahedral fivefold rotation obstructs a symmetry-invariant pairing of the six axes. These results preserve the count while identifying the additional structure necessary for a derivation.

## 1. Provenance and epistemic scope

The architecture, layer placement, Filter and standing distinction originate in A. Beth Jones's Blueprint. This note investigates a candidate combinatorial mechanism suggested in the subsequent growth-rule discussion; it does not claim to derive or verify her entire architecture. Attribution is not a legal ownership determination.

Source: [TriSphere Prototype Simulator — Model Specification, prepared November 19 and updated November 20, 2026](https://github.com/enuminous/Tokamak/blob/main/TRISPHERE-SOURCE-2026-11-20.md), inspected Git blob SHA `66f0abb7113fbb07024deeea9ba68f445cf556bb`. Sections 1, 5, 6, 7 and 12 specify the Filter, node/seam roles, recognition, standing and the Layer 5/7 duality. The dated specification distinguishes recognition of the centre at Layer 4 from recognition of north/south at Layer 6. The proposed Layer 5 threshold has not been reconciled with these statements.

The [live Blueprint](https://tri-sphere-text.abethjones.workers.dev/) was inaccessible in attempted retrievals during this work. Consequently, the precise latest Layer 6 node coordinates, incidence relations and standing operation were not obtained. The research does not silently replace them with a fabricated lattice.

All uses of “verified” below mean a specified mathematical identity or finite computational check, not independent physical verification or a Lean kernel audit.

## 2. Candidate rule: geometric axes to configuration space

Let φ=(1+√5)/2. The twelve vertices of a standard regular icosahedron are obtained by taking both signs of the following six representatives:

    u0 = (0, 1, φ)
    u1 = (0, -1, φ)
    u2 = (1, φ, 0)
    u3 = (-1, φ, 0)
    u4 = (φ, 0, 1)
    u5 = (φ, 0, -1)

Their common squared radius is 2+φ; the edge length is 2. Each vertex belongs to exactly one antipodal pair. Choosing one of the two signs for each pair defines a configuration

    s ∈ {-1,+1}^6.

If and only if the six binary choices are independent and all assignments are allowed, their Cartesian product has 2^6=64 elements. This is a well-defined operation. It does not follow merely from “multiply the node count by two,” which would turn 12 into 24. Independence and the change from vertices to configurations are the additional hypotheses.

The number 144=12² likewise counts ordered pairs of selections from twelve objects if both selections are unrestricted. It is not by itself evidence for the six-binary-choice mechanism.

## 3. Exact natural embedding and injectivity

Define F(s)=Σ_i s_i u_i. Its coordinates are

    x = (s2-s3) + φ(s4+s5)
    y = (s0-s1) + φ(s2+s3)
    z = (s4-s5) + φ(s0+s1).

Because 1 and φ are linearly independent over the rationals, equality of two projected vectors implies equality of each integer coefficient. These coefficients recover all six signs: each pair has both its sum and difference available. Hence F is injective.

This proves that all 64 assignments yield distinct points even though the target is three-dimensional. They occur in 32 opposite pairs because F(-s)=-F(s); zero is absent because injectivity would imply s=-s. The result is stronger than a mere numerical match.

It is nevertheless a centrally symmetric point set. Its convex hull is the Minkowski sum of the six line segments [-u_i,u_i], a full-dimensional zonotope. A nondegenerate tetrahedron cannot be centrally symmetric: central inversion would pair its four vertices around a common midpoint, making the four vertices lie in a plane spanned by two opposite-pair directions. Therefore this embedding cannot have a tetrahedral convex hull.

## 4. Executed geometry checks

The executable enumerates all assignments in exact integer coefficients a+bφ. Multiplication uses φ²=φ+1. Sign comparisons use integer comparisons of (2a+b)² against 5b² when the rational and irrational terms oppose; no floating-point geometry or tolerance is used. Integer magnitudes in this small enumeration are safely representable by JavaScript numbers.

A supporting normal perpendicular to two independent generator axes determines a parallelogram face: those two signs are free and the remaining four signs are fixed by the support direction. The script checks that every pair of generators is independent and no third generator lies in that plane. Every facet of this three-dimensional zonotope requires at least two independent generators perpendicular to its supporting normal, so the pair enumeration is exhaustive. There are two normal directions for each of 15 generator pairs. The checks enumerate 30 distinct faces, each with exactly four supporting projected points. The axis symmetries yield the familiar rhombic triacontahedral geometry; the exact computed incidence counts are:

| Quantity | Executed result |
|---|---:|
| Icosahedron vertices | 12 |
| Icosahedron edges | 30 |
| Antipodal axes | 6 |
| Binary assignments | 64 |
| Distinct projected points | 64 |
| Convex hull vertices | 32 |
| Convex hull edges | 60 |
| Convex hull facets | 30 |
| Remaining projected points (interior) | 32 |
| Centre among projected points | No |
| Single-bit adjacency edges | 192 |
| Single-bit adjacency triangles | 0 |

Euler characteristic of the hull is 32−60+30=2. The other 32 points are strictly interior because every supporting facet contains exactly its four corners.

**Outcome:** COUNT PASS; DISTINCT-POINT EMBEDDING PASS; TETRAHEDRAL HULL FAIL for F. The actual Blueprint's Filter is not falsified by this test because its embedding has not been specified.

## 5. Incidence obstruction

If two configurations are adjacent precisely when a single binary distinction changes, the graph is Q6. It has 64 vertices, degree 6 at each vertex and 64·6/2=192 undirected edges. Every edge switches parity of the number of positive signs; the graph is bipartite and has no triangles.

Consequently, a target containing triangular cycles cannot be graph-isomorphic to Q6 under this adjacency definition. If the statement that seam count equals node count in the dated specification means exactly 64 undirected, distinct graph edges at the Filter, that interpretation also conflicts with Q6's 192 edges. This is a conditional test: directed ports, multi-incidence seams and geometric edges must not be conflated.

An ordinary uniformly spaced tetrahedral barycentric lattice with m intervals per edge has binomial(m+3,3) points. The values near 64 are 56 at m=5 and 84 at m=6; strict monotonicity excludes 64 at any nonnegative integer m. Thus the proposed count is not the vertex count of that particular standard lattice. Nonuniform or differently defined tetrahedral networks remain possible.

## 6. Alternative: three four-symbol choices

Group six binary distinctions into three disjoint pairs. Each pair has four possible values and may be assigned the four symbols of a tetrahedron's vertex alphabet. Then

    {-1,+1}^6 ≅ {0,1,2,3}^3,
    2^6 = 4^3 = 64.

This gives an explicit bijection between binary states and three successive four-way branch selections. It could label 64 depth-three branches or corner subtetrahedral cells in a recursive tetrahedral construction.

However:

1. This is a label bijection, not an isometry or an incidence-preserving geometric construction.
2. A graph allowing any single four-symbol coordinate change has 288 undirected edges and triangles. It is not Q6, which has 192 edges and no triangles. Preserving Q6 instead requires each four-symbol coordinate to retain square (Q2) adjacency, not complete tetrahedral (K4) adjacency.
3. In the usual corner-touching Sierpiński tetrahedron, three recursive stages produce 4³=64 subtetrahedra, but 130 distinct corner vertices: v0=4 and v_(n+1)=4v_n−6, since the four copies have six pairwise midpoint identifications and no triple identifications. This is a different object from a uniform tetrahedral subdivision. Neither construction justifies calling the 64 labels “vertices.”

### 6.1 Symmetry-breaking requirement

There are (6−1)·(4−1)·(2−1)=15 unordered perfect matchings of the six axes into three pairs. The script enumerates all 15.

A 72-degree rotation about an icosahedral vertex axis fixes that axis and cycles the other five axes. An invariant perfect matching would have to pair the fixed axis with another fixed axis, but none exists. Therefore no matching is invariant under that rotation, and none can be invariant under the full icosahedral rotation group. The finite enumeration independently checks the abstract cycle type (one fixed point, five-cycle): zero invariant matchings.

If the ternary four-way branching interpretation is chosen, an extra symmetry-breaking datum (e.g., a specified orientation, ordered grouping, or external selection rule) is necessary. “Standing” is a plausible name for such a datum in the Blueprint, but no mathematical map from standing to a particular matching has been established. Nor does the obstruction establish that standing physically causes symmetry breaking.

## 7. Candidate expansion and contraction operations

A mathematically precise toy rule can be supplied without assuming physical meaning. For k independently active binary distinctions, let C_k={−1,+1}^k. Expansion adjoins a new independent sign, C_(k+1)=C_k×{−1,+1}. Contraction forgets a selected sign by projection. Expansion doubles cardinality; contraction is two-to-one, not an inverse on individual states unless the forgotten sign is retained in memory. For six distinctions this gives the sequence 1,2,4,8,16,32,64.

The sequence does not reproduce a Layer 5 count of 12 if k is identified with layer number; that interpretation is rejected. To preserve the specified Layer 5 geometry, use the change of representation described in §2: twelve geometric vertices provide six axes; then independently resolving signs gives 64 configurations. No earlier-layer count or unique threshold has been derived. A role or standing parameter could select a projection, grouping, or expansion/contraction operation; its domain, update law and connection to Blueprint observations must first be defined.

## 8. SAM evidence ledger

| Proposition | State |
|---|---|
| Icosahedron has 12 vertices / six antipodal axes | VERIFIED (geometry and exact enumeration) |
| Six independent binary choices yield 64 configurations | VERIFIED (conditional combinatorial identity) |
| Natural signed-axis sum produces 64 distinct points | VERIFIED (injectivity argument and exact enumeration) |
| Natural signed-axis sum produces a tetrahedral hull | CONTRADICTED (central symmetry and exact hull) |
| Q6 adjacency matches any graph with triangular cycles | CONTRADICTED (bipartiteness) |
| Uniform barycentric tetrahedral lattice contains exactly 64 vertices | CONTRADICTED (count formula) |
| 64 binary labels can be regrouped as three four-symbol choices | VERIFIED (bijection) |
| The grouping is invariant under all icosahedral rotations | CONTRADICTED (fivefold rotation) |
| Actual Layer 6 nodes or ports are identified by these configurations | UNRESOLVED (target incidence missing) |
| Recognition supplies six independent choices | HYPOTHETICAL |
| Standing supplies the required orientation/grouping rule | HYPOTHETICAL |
| Layer 5 uniquely triggers expansion | UNRESOLVED |
| The model derives all thirteen layers or physical dynamics | UNRESOLVED |

## 9. Next discriminating test (SD-001B)

Before fitting a mapping, obtain a versioned Blueprint definition with 64 identified Filter objects, their type (vertex, valve, cell, port or configuration), coordinates if meaningful, and explicit adjacency/seam incidence. Obtain the proposed recognition/standing operator and an independent definition of the threshold. Freeze these before comparison.

1. Check object count, degree multiset, component count, triangle count, edge count, and any specified symmetries.
2. Compare Q6, the four-symbol Hamming graph, the signed-axis zonotope and any Blueprint-native tetrahedral network without redefining objects to force agreement.
3. If invariants agree, attempt a labeled graph bijection and test the complete incidence relation. If geometric equivalence is claimed, additionally test the specified metric and embedding.
4. If invariants differ, reject that mapping, not the entire architecture; preserve the failed model and its assumptions.
5. Derive predictions at the other layers independently before treating the growth rule as a thirteen-layer derivation.

The strongest present result is a precise successful count and a precise failure of the most natural geometric realization. An evidence-bounded theory must retain both.

## 10. Reproduction and artifacts

- [SD-001A-antipodal.cjs](SD-001A-antipodal.cjs): self-contained exact finite checks, Node.js built-in assertions only.
- [SD-001A-results.json](SD-001A-results.json): results from executing the same script body in an ECMAScript isolate with equivalent assertion functions.
- Run locally: `node SD-001A-antipodal.cjs`
- [Experiment source commit](https://github.com/enuminous/papers/commit/5e946617f6ea42a19a85e11a04f898394a1c4803).
- [Results commit](https://github.com/enuminous/papers/commit/bcc696cd67733111f5cc7b20872ede829cdbc900).

The script was executed and all included assertions succeeded. Independent reproduction, actual Filter equivalence, a full layer growth law, and Lean kernel verification are not established.

## Conclusion

The six-axis construction explains how a count of twelve vertices can become a count of sixty-four distinct configurations without invoking ordinary doubling of vertices. Its natural three-dimensional geometry is not tetrahedral. Regrouping the signs offers a tetrahedral branching interpretation, but requires symmetry breaking and an explicit distinction between branches, cells and vertices. This is a testable candidate and a useful obstruction, not a proof of the Blueprint.
