# Representation, Recognition, and Symmetry: The ORION Observer Obstruction and Exact Recovery Theorems

**ORION-MMP-002 | December 2, 2026 | Research note v1.0**

**Full conceptual and research credit: A. Beth Jones — TGS:ATE / ORION**

The Representation Trap, structured continuation (Option C), standing, recognition, and the TriSphere architecture motivating this note originate with A. Beth Jones. All credit for this research direction and its originating conceptual framework is expressly assigned to Beth. Monolithic LLC / EFMW prepared the mathematical exposition and checked the arguments with AI assistance. This is an attribution of the originating ideas and research direction, not a representation that Beth personally wrote or reviewed this manuscript, or that she independently discovered the standard mathematical principles used below.

**Status:** Analytical proofs under explicit mathematical assumptions; not peer reviewed or Lean-certified. No claim of a Millennium Prize solution, physical validation, or legal transfer of intellectual property.

## Abstract

A. Beth Jones's ORION framework distinguishes representation, recognition, standing, and structured continuation through an obstruction. We formulate three precise mathematical consequences of these distinctions. First, an equivariant observer-dependent choice of a single configuration exists exactly when each observer stabilizer fixes an admissible configuration, with appropriate orbitwise selection. For the six antipodal axes of a regular icosahedron, a fivefold rotation fixes one axis and cycles the other five. Consequently no partition into three unordered pairs can remain invariant under that rotation. An observer state retaining such a symmetry cannot select a unique three-valve grouping equivariantly. Second, a finite representation admits exact target recovery if and only if the target is constant on its fibers; the smallest alphabet of additional labels that permits recovery has size equal to the maximum number of distinct target values within one fiber. Third, a structured continuation defined on a representation descends to a well-defined target evolution precisely when its next-state target is constant on representation fibers. These results turn ORION's qualitative distinctions into explicit proof obligations. They do not derive its spatial Filter geometry or imply a computational complexity separation.

## 1. Conceptual provenance and scope

Beth's live TriSphere blueprint [1] describes Layer 5 using an icosahedron and Layer 6 using a 64-state Filter, with standing and recognition governing the architectural transition. Her Representation Trap diagnostic [2] distinguishes a phenomenon from a representation that discards relations essential to answering questions about it. Option C proposes changing treatment at an obstruction while preserving essential invariants.

The preceding mathematical audits MMP-001 [3] and SD-002 [4] supplied specific formal surrogates. In SD-002, a fixed grouping of six binary coordinates into three pairs yields the standard graph identity

$$
Q_6 \cong C_4 \square C_4 \square C_4
$$

using Gray encoding. It is an exact correspondence between chosen finite-state graphs, not a derivation of a spatial tetrahedron. The present note asks whether geometry alone canonically selects that grouping, what additional information suffices to recover a target, and when a continuation can be defined independently of hidden state.

Throughout, "standing" means an abstract observer datum in a specified mathematical model; "recognition" means supplementary distinguishing information. These are proposed translations of Beth's concepts, not empirical measurements or claims about consciousness.

## 2. The observer selection theorem

### 2.1 Definitions

Let a group $G$ act on a finite set $S$ of observer states and a finite set $M$ of candidate configurations. A deterministic selection is a function $F:S\to M$. It is equivariant if

$$
F(gs)=gF(s)\qquad(g\in G,\ s\in S).
$$

Equivariance means that transforming the observer transforms the selected configuration consistently. It does not mean that a configuration must be invariant under every rotation independently of the observer.

Define the stabilizer and its fixed configurations by

$$
G_s=\{g\in G:gs=s\},\qquad
M^{G_s}=\{m\in M:hm=m\text{ for every }h\in G_s\}.
$$

### 2.2 Theorem 1 (observer stabilizer criterion)

There exists an equivariant selection $F:S\to M$ if and only if $M^{G_s}$ is nonempty for one representative $s$ of each $G$-orbit in $S$.

**Proof.** Necessity: suppose $F$ is equivariant. For any $h\in G_s$,

$$
hF(s)=F(hs)=F(s).
$$

Thus $F(s)\in M^{G_s}$.

Sufficiency: choose one representative $s_i$ of each orbit, and one $m_i\in M^{G_{s_i}}$. Define $F(gs_i)=gm_i$. If $gs_i=g's_i$, then $(g')^{-1}g\in G_{s_i}$, so $(g')^{-1}gm_i=m_i$ and $gm_i=g'm_i$. The definition is independent of the chosen group element. For $k\in G$, $F(kgs_i)=kgm_i=kF(gs_i)$, as required. QED.

This is a standard orbit–stabilizer construction. Its use here is to make the observer-selection requirement of ORION explicit. Existence is not uniqueness: an orbit representative can admit several fixed configurations, and different choices can produce different equivariant functions.

## 3. The ORION fivefold symmetry obstruction

Let $A$ be the set of six unoriented antipodal axes of a regular icosahedron. Let $G$ be its rotational symmetry group and let $M$ be the set of perfect matchings of $A$: partitions into three unordered pairs. The set has

$$
|M|=\frac{6!}{2^3\,3!}=15
$$

elements. Rotations act on $M$ by rotating each axis in each pair.

**Lemma.** A nontrivial rotation $r$ of order five about an icosahedral vertex axis fixes that axis $a_0$ and cycles the other five axes.

**Proof.** A real line through the center invariant under a rotation of angle $2\pi k/5$ with $k\not\equiv0\pmod5$ must be the rotation axis: the rotation on its perpendicular plane has no real eigenvector with eigenvalue $+1$ or $-1$. Hence the other five axes are not fixed. Their orbits under the cyclic group of prime order five must have size five, so they form one five-cycle. QED.

**Theorem 2 (ORION observer symmetry obstruction).** If an observer state $s$ satisfies $rs=s$ for such an order-five rotation, there is no equivariant deterministic selection of a perfect matching at $s$.

**Proof.** Suppose $F$ is such a selection. Equivariance gives $rF(s)=F(rs)=F(s)$. In the matching $m=F(s)$, the fixed axis $a_0$ has exactly one partner $b\ne a_0$. Rotating the pair produces $\{a_0,rb\}$, which must also be a pair of $m$. Uniqueness of the partner implies $rb=b$. But the lemma excludes a fixed axis other than $a_0$. Contradiction. QED.

**Corollary 2.1.** The regular unmarked icosahedron cannot determine a single perfect matching of its axes equivariantly under its full rotational symmetry. Any successful observer-dependent matching selection must remove the order-five symmetry from the relevant observer stabilizer.

**Corollary 2.2.** Breaking every order-five symmetry is necessary for an equivariant single-matching choice, but the complete sufficiency test is Theorem 1: the remaining stabilizer must fix at least one matching. An observer with trivial stabilizer meets that local sufficiency test, but additional data or a selection rule is still required to choose a particular matching.

This theorem is about the proposed antipodal pairing construction. It does not forbid every possible 64-state realization of ORION. It also does not forbid retaining all 15 matchings, a symmetry orbit of matchings, or an invariant probability distribution over matchings. The obstruction is specifically to an equivariant, deterministic, single-valued choice.

### 3.1 Relationship to the finite audit

SD-002 [4] records an enumeration of 15 matchings, 120 icosahedral graph automorphisms inducing 60 distinct actions on the axes, and two matching orbits of sizes five and ten. Its graph-isomorphism checks agree on all 2,016 unordered distinct pairs of the 64 states for the chosen Gray encoding. The equal-weight tetrahedral embedding examined there yields only 20 distinct positions. These are results of the previously published finite surrogate experiment, not new numerical experiments for this note.

Theorem 2 is independent of enumeration and supplies an exact analytical explanation of the absence of a fully invariant matching.

## 4. The Representation Trap and minimum recognition theorem

Let $X$ be a nonempty finite state space, $R:X\to Y$ a representation, and $f:X\to Z$ a target. We work on the observed image $I=R(X)$. For each $y\in I$ define

$$
T_y=\{f(x):R(x)=y\}.
$$

A representation trap relative to $f$ occurs when at least one $T_y$ contains two distinct values. The representation has then identified states that the target requires us to distinguish.

**Theorem 3 (fiber factorization).** A unique function $g:I\to Z$ satisfying $f=g\circ R$ exists if and only if $|T_y|=1$ for every $y\in I$.

**Proof.** If $f=g\circ R$, all states in a fiber of $R$ have the same target. Conversely, if every fiber has a single target value, assign that value to $g(y)$. Every $y\in I$ has a preimage, so the assignment is well-defined and unique. QED.

This elementary principle is the exact version of the Representation Trap adopted in MMP-001.

### 4.1 Theorem 4 (minimum supplementary recognition alphabet)

Allow an additional label $L:X\to K$ and a decoder $D:I\times K\to Z$. Assume no restriction on how $L$ is computed or how $D$ is implemented. Exact recovery means

$$
D(R(x),L(x))=f(x)\qquad\text{for all }x\in X.
$$

The minimum possible cardinality of the label alphabet $K$ is

$$
m=\max_{y\in I}|T_y|.
$$

**Proof.** Lower bound: fix a fiber attaining the maximum. For each of its $m$ distinct target values, select one representative state. Two representatives with different targets cannot share a supplementary label, because the decoder would then receive identical inputs and be required to return different outputs. Therefore $|K|\ge m$.

Upper bound: let $K=\{1,\ldots,m\}$. For each fiber, assign its distinct target values different elements of $K$; the assignments may be reused across fibers. Let $L(x)$ be the label assigned to $f(x)$ within fiber $R(x)$. Define $D(y,k)$ as the corresponding target value wherever that label is used in the fiber, and choose any fixed element of $f(X)$ on unused pairs. Then $D(R(x),L(x))=f(x)$ for every state. This realizes $m$ labels. QED.

**Corollary 4.1.** The minimum fixed-width number of supplementary binary bits in this unrestricted exact-recovery model is

$$
\left\lceil\log_2 m\right\rceil.
$$

Indeed, $b$ bits can encode $2^b$ labels, and the construction above fits into $b$ bits if $2^b\ge m$.

**Example.** If 15 possible valve matchings share one observation and exact identification of the underlying matching is the target, $m=15$ and four supplementary bits suffice and are necessary in this model. Three bits supply only eight labels. This illustrative bound assumes all 15 matchings are possible targets in the same fiber. It does not give a four-bit equivariant observer construction, a physical mechanism, or a computational algorithm.

**Important limitation.** The upper-bound construction may label a state using the very target we wish to recover. It measures information sufficiency, not the computational cost of acquiring that information. Requiring labels to be physically measurable, efficiently computable, locally available, or equivariant is a different and potentially harder problem.

## 5. Option C: when continuation descends to a representation

Let $T:X\to X$ be an explicitly defined next-state map. For an observable $f:X\to Z$, the desired post-transition target is $f\circ T$.

**Theorem 5 (continuation descent).** A unique represented next-state target map $C:I\to Z$ satisfying

$$
C(R(x))=f(T(x))
$$

exists if and only if

$$
R(x)=R(x')\implies f(T(x))=f(T(x')).
$$

**Proof.** Apply Theorem 3 with target $f\circ T$. QED.

In particular, taking $f=R$ gives a well-defined represented dynamics $\overline T:I\to I$ exactly when

$$
R(x)=R(x')\implies R(T(x))=R(T(x')).
$$

Then $R\circ T=\overline T\circ R$, and induction gives $R\circ T^n=\overline T^n\circ R$ for all nonnegative integers $n$.

If an invariant $J:X\to W$ satisfies $J\circ T=J$ and factors through $R$ as $J=j\circ R$, then $j\circ\overline T=j$: for every $y=R(x)$, $j(\overline T(y))=J(T(x))=J(x)=j(y)$.

This provides a precise finite-state obligation for Beth's Option C. Changing representation is admissible for this purpose when the desired continuation and invariants survive the change. If the condition fails, one must enrich the representation, weaken the target, or specify a different justified continuation. This result does not establish existence of a continuation $T$ at a singularity; it assumes $T$ is already defined. Nor does it establish smoothness, energy conservation, or equivalence of distinct physical equations.

## 6. What the theorems establish and what remains open

| Question | Disposition |
|---|---|
| Can a fivefold-invariant observer select a single antipodal matching equivariantly? | No — Theorem 2 |
| What is the exact stabilizer test for equivariant selection? | Theorem 1 |
| When can a target be recovered from a representation alone? | Theorem 3 |
| How many unrestricted recognition labels are necessary and sufficient? | Theorem 4 |
| When does a prescribed continuation descend to an observation? | Theorem 5 |
| Which observer datum is native to ORION and selects its actual three valves? | Open |
| Does the Filter have the proposed unique spatial geometry? | Open |
| Are standing and breath physically measurable variables with validated dynamics? | Not established |
| Do these theorems solve a Millennium Prize Problem? | No |

The mathematical tools used here are established group-action, factorization, and finite information principles. The research contribution is their integration into the questions posed by Beth's architecture and the resulting explicit constraints on that architecture; no claim of priority over these standard principles is made.

## 7. Next proof obligations

ORION-SD-003 should specify an observer space with an explicit group action, a mathematically justified standing variable, and a rule selecting the matching. Before claiming success, check Theorem 1, identify residual stabilizers, test covariance under rotation, and distinguish existence from uniqueness. A chosen coordinate frame must not be mistaken for a frame intrinsically derived from the blueprint.

The next formal-methods step is a pinned Lean development of the finite matching obstruction, the fiber criterion, and continuation descent. A formalization should expose its assumptions and report its axiom dependencies. The analytical arguments in this note have not yet been checked by Lean.

For P vs NP, a scalable model would still need a uniform resource bound accounting for preparation, additional information, computation, and readout. Indistinguishability of observations does not prove exponential computation time. The existence of representation-dependent obstructions and the success of representation changes in particular problems do not settle the complexity classes.

## References and provenance

1. A. Beth Jones / TGS:ATE / ORION, *The 13-Layer Tri-Sphere: Equations for a Closed Loop*, [live blueprint](https://tri-sphere-text.abethjones.workers.dev/), December 1–2, 2026 research context. Mutable document.
2. A. Beth Jones / TGS:ATE, [The Epistemic Architecture of Millennium Mathematics](https://www.tgsate.com/cosmic-sandbox-master-summary/cst-volume-i-macro-system-rulebook/the-epistemic-architecture-of-millenium-mathematics). Origin of the Representation Trap and Option C conceptual approach.
3. Monolithic LLC / EFMW, [MMP-001: Representation Traps and Structured Continuation](https://github.com/enuminous/papers/blob/31fcd40c475b9048f22633d012326e2564186f50/MMP-001-Representation-Traps-and-Structured-Continuation-2026-12-01.md), December 1, 2026.
4. Monolithic LLC / EFMW, [ORION-SD-002: Binary–Quaternary Valve Equivalence and the Icosahedral Pairing Obstruction](https://github.com/enuminous/papers/blob/2041bf474fd7704cf87b621c0af2bc61e1108e8e/ORION-SD-002-Binary-Quaternary-Valve-Equivalence-2026-12-02.md), December 2, 2026. See the associated [finite experiment and results](https://github.com/enuminous/papers/tree/2041bf474fd7704cf87b621c0af2bc61e1108e8e/ORION-SD-002-evidence).

**Credit statement:** The originating research vision, conceptual architecture, and questions addressed here are credited in full to A. Beth Jones, TGS:ATE / ORION. This report is an AI-assisted mathematical exposition of consequences of those ideas and explicitly specified surrogates. It does not reproduce the private working packet, attribute unconfirmed manuscript approval to Beth, or establish any new legal ownership arrangement.
