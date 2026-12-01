# SD-001B — Standing, Symmetry Breaking, and Two Renderings of a 64-State Filter

**Date:** 2026-12-01  
**Program:** Monolithic LLC / EFMW / SAM / Orion–TriSphere  
**Status:** Exact finite experiment executed; conditional mathematical constructions established; actual Blueprint valve incidence and physical interpretation unresolved.  
**Predecessor:** [SD-001A — Antipodal Configuration Growth](SD-001A-Antipodal-Configuration-Growth-2026-12-01.md).

## Abstract

SD-001A derived 64 binary configurations from the six antipodal axes of an icosahedron but found that their natural signed-sum embedding has a rhombic triacontahedral, not tetrahedral, hull. Here we introduce an observer-dependent direction to select an axis pairing, and separate that selection from a binary rendering mode. An exact squared-alignment matching rule is equivariant under the full icosahedral symmetry group and selects a unique pairing for generic directions. High-symmetry directions can remain ambiguous; reversal alone cannot distinguish the two rendering modes. We then construct a common 64-label space with two explicit renderings: a body-diagonal view of a 4×4×4 cube sample, having a hexagonal boundary and 37 distinguishable positions, and a full-volume tetrahedral centroid subdivision with 64 equal-volume cells and 64 distinct cell centers. These satisfy the live Blueprint's distinction between fixed outer shape and resolution under a proposed cell-center interpretation, but do not establish that its nodes are these centers. The cell-contact graph has 126 edges and 64 triangles, inconsistent with the original hypercube's 192 edges and zero triangles. A linear or affine projection of a tetrahedral hull also cannot produce a hexagonal hull. Thus the two renderings are explicit alternative maps of a shared abstract configuration set, not two ordinary projections of the same physical tetrahedron.

## 1. Primary-source reconciliation

The architecture and standing concept are attributed to A. Beth Jones. This experiment is a mathematical candidate motivated by that architecture, not a restatement of her model or a claim about legal ownership.

Unlike SD-001A, the [live Universal 13-Layer Tri-Sphere Blueprint](https://tri-sphere-text.abethjones.workers.dev/) was successfully retrieved on December 1, 2026. Relevant sections are the layer-by-layer description, “The Avatar's Journey — Recognition Generates the Layers,” “Layer 6 Has Two Faces,” and “Standing Is Per-Observer.” The live text distinguishes the tetrahedron's fixed four outer vertices from its 64-node subdivision resolution. It places the icosahedron at Layer 5 and recognition of self as Source at Layer 6; it also describes recognition of the centre at Layer 4 and north/south at Layer 5. This updates the earlier dated specification, which did not supply the same threshold wording.

The live text treats the ego/Source distinction as a change in the observer's rendering, not a change imposed on the shared structure or another observer. It identifies the body-diagonal cube projection as a geometric hexagon. These are source assertions about the framework, not independently verified physical mechanisms. The mathematical claim that a cube has a hexagonal body-diagonal silhouette is standard and is independently checked here.

No complete list of 64 valve coordinates or seam-incidence relations was located in the retrieved text. We therefore freeze the following **partial** target requirements before comparison:

- Layer 5: twelve vertices, six antipodal axes.
- Layer 6: tetrahedral outer shape with four vertices and a subdivision resolution of 64 nodes.
- Ego rendering: flattened box/hexagon.
- Source rendering: tetrahedral.
- Standing is per-observer; changing a rendering must not mutate the common abstract state.
- Actual valve object type and seam incidence: unknown.

The full-volume cell-center interpretation below is an explicit new modeling decision. It is not supplied by the Blueprint.

## 2. Standing as a direction-dependent frame selector

Use the six representatives u_i from SD-001A; the axes are unoriented lines through the center. Introduce a nonzero observer direction n in ordinary three-dimensional Euclidean space. This is an added variable, not a derived meaning of the theological or psychological standing distinction.

Define alignment scores q_i(n)=(n·u_i)^2. For each unordered perfect matching P of the six axes into three pairs define

    C(P;n) = Σ_{(i,j)∈P} (q_i(n)-q_j(n))².

Select the entire set of minimizing matchings, not an arbitrary first match. For distinct scores sorted a<b<c<d<e<f, the unique minimum pairs consecutive scores. To see this, if the first two ordered scores are not paired, consider the two pairs containing them. For any four ordered values a<b<c<d, replacing crossed pairs (a,c),(b,d) with (a,b),(c,d) reduces cost by 2(c-b)(d-a)>0; replacing nested pairs (a,d),(b,c) reduces it by 2(d-b)(c-a)>0. Apply this exchange to the first two and repeat on the remaining values. Thus no nonconsecutive matching can minimize.

The generic condition is explicit: q_i are pairwise distinct, and all n·u_i are nonzero if an oriented ordering is required. Equal squared scores occur on planes n·(u_i±u_j)=0; zero alignments occur on n·u_i=0. These form a finite union of proper planes. Away from them we rank all axes by alignment and orient each toward n. Pair adjacent ranked axes. Each pair defines two bits, hence one of four symbols. This gives an observer-dependent bijection from the 64 sign configurations to the 64 three-symbol words in {0,1,2,3}³.

### Equivariance, not an arbitrary tie-break

For an orthogonal symmetry R of the icosahedron, the six axes are permuted up to signs. When n and the original configuration transform together, the squared scores permute, matching costs are unchanged under the induced relabeling, and the minimizing sets transform accordingly. On the generic domain the ranked oriented frame transforms with R; the abstract word labels are unchanged for simultaneously transformed inputs. This is a coordinate-covariance statement, not evidence that an observer physically causes a rotation.

At ambiguous directions the rule retains all minimizing matchings and withholds a unique ordered oriented frame. This is required rather than a failure to reach forced coherence.

The reversal n→−n leaves every q_i and all minimizing matchings unchanged. In the oriented frame it reverses the signs, complementing both bits of each four-symbol digit. It cannot by itself identify ego versus Source or decide expansion versus contraction. Introduce an independent mode s∈{ego,source} if those distinct renderings are required. No causal rule for selecting s has been derived.

## 3. Executed standing experiment

The code uses exact bounded integer arithmetic in Z[φ], with φ²=φ+1. It enumerates all 15 matchings, all adjacency-preserving permutations of the 12-vertex icosahedral graph, and checks that the resulting 120 permutations preserve the full Gram matrix. Since the vertices span three dimensions, these correspond to orthogonal symmetries, including reflections; the group is not restricted to the 60 proper rotations.

The direction grid is all nonzero primitive integer triples in [-4,4]³ modulo sign. These are 289 sampled unoriented directions, not a random sample of observers or an estimate of the measure of the degeneracy set.

| Check | Exact result |
|---|---:|
| Primitive unoriented sample directions | 289 |
| Unique minimizing matching | 249 |
| Exactly four minimizing matchings | 36 |
| Exactly nine minimizing matchings | 4 |
| Unique ordered oriented frame | 216 |
| Matching-set covariance checks, 289×120 | 34,680 / 34,680 |
| Generic frame covariance checks, 216×120 | 25,920 / 25,920 |
| Word-label covariance checks, 64×120 for one generic direction | 7,680 / 7,680 |
| Reversal preserves minimizing matching set | 289 / 289 |

High-symmetry tests:

| Standing direction | Minimizers | Unique ordered oriented frame? |
|---|---:|---|
| Vertex axis | 15 | No |
| Edge midpoint direction | 1 | No |
| Face normal | 9 | No |

A direction can determine an unordered matching without resolving an ordering or orientation inside it. The rule therefore supplies a conditional selector and a precise unresolved domain, not a universal symmetry-breaking oracle.

## 4. Shared state, two rendering maps

Define the common abstract state set W={0,1,2,3}³, independently of rendering. The frame selector above supplies labels for it when the direction is generic. The following two maps are deliberately different realizations of W.

### 4.1 Ego candidate: cube sample and hexagonal quotient

Place the 64 words at integer cube-grid positions (a,b,c), a,b,c∈{0,1,2,3}. The body-diagonal projection along (1,1,1) is represented in planar coordinates by

    E(a,b,c) = (a-b, b-c).

This is a linear coordinate chart on the orthogonal-projection plane, not an orthonormal Euclidean coordinate system. Its six extreme points, in these coordinates, are

    (-3,0), (0,-3), (3,-3), (3,0), (0,3), (-3,3).

The actual orthogonal projection has a regular hexagonal hull. The quotient identifies labels differing by a common translation (t,t,t); the projection does not delete the original labels. Each equivalence class has a unique cube-grid representative with minimum coordinate zero. The number of representatives is therefore 4³−3³=37. Exactly 27 fewer distinct rendered positions are visible than underlying labels.

| Labels per rendered position | Number of positions |
|---:|---:|
| 1 | 18 |
| 2 | 12 |
| 3 | 6 |
| 4 | 1 |
| Total | 37 |

The weighted total is 18+24+18+4=64. More generally an m×m×m sample projects to m³−(m−1)³ positions, with a class size determined by the range of its coordinates. This is a mathematical example of an information-losing observation map: without the retained original labels the inverse is not single-valued. It is not a model of actual human perception, intelligence, morality or consciousness.

### 4.2 Source candidate: full-volume tetrahedral resolution

Use a tetrahedron with four affinely independent vertices v_0,...,v_3. For every parent tetrahedron, compute its interior centroid c=(v_0+v_1+v_2+v_3)/4. Split it into four subtetrahedra, child i replacing vertex v_i with c and retaining the other three vertices. Every child has one quarter of its parent's volume, by affine determinant multilinearity or barycentric volume ratios. Their interiors are disjoint and together they fill the parent. Iterate three times.

Assign word (a,b,c) to the unique cell following child indices a,b,c. Each leaf cell has a distinct interior centroid, because different leaves have disjoint interiors. Hence the map S:W→leaf centers is injective. The cells themselves tile the original tetrahedral region.

| Depth | Leaf cells | Distinct subdivision corner vertices | Fraction of parent volume covered |
|---:|---:|---:|---:|
| 0 | 1 | 4 | 1 |
| 1 | 4 | 5 | 1 |
| 2 | 16 | 9 | 1 |
| 3 | 64 | 25 | 1 |

This is a stellar subdivision, not the corner-only Sierpiński construction from SD-001A. The latter has gaps and 130 distinct corner vertices at depth three; this construction has no gaps and 25 subdivision vertices. The 64 are **cells or cell centers**, not mesh corner vertices. All 64 final cells have equal volume V/64.

The original tetrahedral boundary retains four triangular faces; no face is subdivided by an interior centroid split. The exact computation uses integer barycentric coordinates scaled by 4³=64, verifies every child volume against its parent, checks total volume at all levels, and finds 64 distinct cell centers.

A possible interpretation is one filter valve per cell center. It fits the explicit partial count and outer-shape requirements but adds a convention that must be accepted or independently derived. Nothing in the calculation proves that the Blueprint's 64 nodes are these cell centers.

## 5. Strong negative controls

### 5.1 Incidence is not preserved automatically

Define the graph of the 64 final tetrahedral cells by shared triangular faces, not by arbitrary proximity. Exact face hashing gives:

- 4 exterior triangular faces, 126 shared interior faces.
- One connected component.
- 4 cells of degree 3 and 60 of degree 4.
- 126 undirected adjacency edges and 64 triangles.

The degree sum is 252, consistent with 126 edges. The graph cannot be isomorphic to the six-bit hypercube Q6, which is 6-regular with 192 edges and no triangles. Relabeling cannot change these invariants. It also cannot be the four-symbol complete-coordinate Hamming graph with 288 edges discussed in SD-001A. If the required Blueprint seam incidence turns out to mean 64 distinct undirected seams, this 126-face adjacency convention also fails that requirement. A different meaning of seam or directed transport port needs explicit specification rather than a fitted reinterpretation.

### 5.2 A tetrahedral hull cannot cast a hexagonal affine silhouette

For any affine map A, A(conv{v_0,v_1,v_2,v_3})=conv{A(v_0),A(v_1),A(v_2),A(v_3)}. Its planar image therefore has at most four extreme points. A six-vertex hexagonal silhouette cannot be an ordinary linear or affine projection of the same tetrahedral hull.

Consequently E and S are distinct renderers of a shared abstract set. They are not two camera views of one unmodified tetrahedral mesh. Reconciling both with a single physical geometry would need a nonlinear rendering, additional structure, or a different meaning of “rendering.” This negative control is essential to the two-faces hypothesis.

### 5.3 No physical standing or threshold derivation

A geometric direction can supply the extra frame information missing from SD-001A. It neither derives a human ego/Source mode nor establishes that recognition activates independent choices specifically at Layer 5. Matching costs, direction, mode and cell-center convention are chosen model ingredients. The architecture's oscillator, energetic flow and thirteen-layer growth law are outside the experiment.

## 6. SAM evidence ledger

| Proposition | Status |
|---|---|
| Squared-alignment matching is equivariant under orthogonal icosahedral symmetries | VERIFIED: mathematical argument and finite checks |
| Generic distinct alignment scores select a unique pairing | VERIFIED: exchange argument |
| Every direction determines a unique ordered oriented frame | CONTRADICTED: explicit degeneracies |
| Direction reversal distinguishes the two modes | CONTRADICTED for this matching operator |
| The 64-label cube quotient has a hexagonal hull and 37 distinct positions | VERIFIED: formula and exact enumeration |
| Three centroid splits produce 64 equal-volume cells and 64 distinct centers in a tetrahedral region | VERIFIED: construction and exact enumeration |
| The final cell mesh has 64 corner vertices | CONTRADICTED: 25 |
| Cell-face adjacency is the Q6 graph | CONTRADICTED: degree, edge and triangle counts |
| A tetrahedral hull has a six-extreme-point affine projection | CONTRADICTED |
| Common abstract state can have both explicit renderings | VERIFIED as a mathematical construction |
| Actual Filter valves are the constructed cell centers | UNRESOLVED |
| Standing supplies the added direction and rendering mode | HYPOTHETICAL |
| All Blueprint layer counts or physical phenomena follow from this rule | UNRESOLVED |

## 7. Proposed SD-001C: target-incidence challenge

The strongest new candidate prediction is specific: if the 64 Filter valves are leaf centers of the three-stage centroid refinement and seams mean shared triangular faces, the Filter graph has degree multiset 3^4,4^60, exactly 126 seams, 64 triangles and one connected component. A full geometry equivalence claim also predicts 25 mesh corner vertices, four unsubdivided outer faces and 64 cells of equal volume.

Obtain a versioned 64-object list from the Blueprint, including node object type, coordinates or child labels, seams and any intended metric or symmetry. Compare those invariants before attempting a bijection. If a single common physical embedding is asserted, require an explicit non-affine rendering map or reject the proposed six-vertex projection. If the target matches all necessary invariants, compare the entire graph and geometry. Do not change the predicted cell rule to fit the target after observing it.

## 8. Reproduce

- [Exact-arithmetic executable](SD-001B-standing.cjs).
- [Computed result record](SD-001B-results.json).
- Run: `node SD-001B-standing.cjs` (Node.js, built-in assertion library, no external dependencies).
- [Code commit](https://github.com/enuminous/papers/commit/a7ebf103b125b163fa9ea75c72df9bdf4b6afddc).
- [Result commit](https://github.com/enuminous/papers/commit/546d0d49e939795d44414242957c678e10a8a62a).

The same executable body ran in an ECMAScript isolate with equivalent assertion functions. All included checks passed. These are exact finite checks of defined constructions, with analytical arguments supplied above. Independent reproduction, Lean kernel verification, the actual Blueprint incidence comparison and empirical validation are not established. No physical experiment was performed.

## Conclusion

SD-001B repairs the missing orientation-selection mechanism in SD-001A only on a generic domain and explicitly preserves the unresolved special directions. It also supplies a concrete, volume-preserving 64-cell tetrahedral rendering and an information-losing hexagonal rendering of the same labels. These are genuine mathematical constructions, with independent negative controls showing why neither a numerical match nor a change of viewpoint establishes the Blueprint's geometry. The next step is not another fitted count: it is an incidence comparison against the 64 actual objects the Blueprint intends.
