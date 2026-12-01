# The Unsurveyed Boundary Problem
## Epistemic Non-Erasure Under Lossy State-Space Mapping

**Monolithic LLC — EFMW Research**  
**December 1, 2026 · Version 1.0**  
**Status:** Analytical research note; not peer reviewed, not machine checked, not experimentally validated.

**Provenance:** This note develops the problem presented in the supplied diagram entitled *The Unsurveyed Boundary Problem: How to handle lost distinctions in lossy state-space mapping*. The diagram's authorship has not been independently established here. Its motivating question is acknowledged without reproducing the artwork or assigning ownership or coauthorship. The mathematical exposition was prepared with AI assistance for the EFMW research program.

## Abstract

A computational observer may map distinct source states onto the same finite representation. We formulate this loss using the kernel equivalence relation of a non-injective observation map rather than a set difference between different state spaces. For each represented state, the inverse image defines the set of compatible source states. A predicate is affirmed if it holds throughout this fiber, denied if its negation holds throughout it, and marked UNSURVEYED otherwise. We prove that this evaluator is sound and pointwise maximally informative among universally sound evaluators with access only to the stipulated representation and model. We also prove the obstruction to exact inversion and the preservation of definite judgments under consistent evidence refinement. We distinguish theoretical fibers from computable overapproximations, and retrieval through independently preserved lineage from inversion of lossy data. The mathematical foundations are standard; the proposed EFMW contribution is an integration of explicit abstention, source custody, evidence refinement and corrigibility in adaptive systems. No performance or physical interpretation is established by these proofs.

**Keywords:** lossy representation; rough sets; supervaluation; abstract interpretation; provenance; abstention; corrigibility; EFMW.

## 1. Problem statement and scope

The motivating question is how to prevent an adaptive system from treating distinctions lost during compression as if they had never existed, or silently replacing unknown information with plausible reconstructions.

Let $X=\mathcal L_\infty$ denote a nonempty source-state set and $M=M_C$ a set of computational representations, with observation map

$$
d=\partial_{\mathcal T}:X\to M.
$$

The notation permits an infinite source and a finite representation, but neither assumption is required for the central theorems. No topology, metric, physical dynamics or infinite memory is assumed. A topological interpretation would require additional structure and hypotheses.

The expression $X\setminus d(X)$ does not in general encode lost distinctions: its operands need not belong to a common ambient state space. Even when they do, the difference does not measure observational indistinguishability. The appropriate object is the kernel equivalence relation.

## 2. Lost distinctions and compatibility fibers

**Definition 1 (observational equivalence).** For $x,y\in X$, define

$$
x\sim_d y \quad\Longleftrightarrow\quad d(x)=d(y).
$$

The relation is reflexive, symmetric and transitive, by the corresponding properties of equality. Its nontrivial pairs

$$
U_d=\{(x,y)\in X^2:x\ne y,\ d(x)=d(y)\}
$$

describe distinctions erased by the observation. In particular, $U_d=\varnothing$ if and only if $d$ is injective.

**Definition 2 (compatibility fiber).** For $m\in M$, define

$$
F(m)=\{x\in X:d(x)=m\}.
$$

Distinct nonempty fibers are disjoint and partition $X$. There is a canonical bijection between the quotient $X/{\sim_d}$ and $d(X)$, induced by sending the class of $x$ to $d(x)$.

This is an external mathematical characterization of ambiguity. It does not require that an observer enumerate $U_d$ or compute $F(m)$. A model of the fiber may be incomplete or computationally inaccessible.

If $X$ is infinite and $M$ finite, at least one fiber is infinite: otherwise a finite union of finite fibers would make $X$ finite. In particular, a finite cut cannot distinguish all source states.

## 3. The non-erasure theorem

Let $P\subseteq X$ be a predicate, identified with the set of source states on which it is true. For a nonempty fiber $F$, define

$$
V(P,F)=
\begin{cases}
T & F\subseteq P,\\
F_{\mathrm{alse}} & F\cap P=\varnothing,\\
U & \text{otherwise}.
\end{cases}
$$

The symbols $T,F_{\mathrm{alse}},U$ denote TRUE, FALSE and UNSURVEYED. An empty compatibility set is assigned a separate status, INCONSISTENT, rather than accepting contradictory assertions through vacuous truth. Below all compatibility sets are assumed nonempty unless stated otherwise.

**Definition 3 (universal soundness).** A definite judgment is sound if it agrees with $P$ at every source state compatible with the representation. An evaluator is universally sound if every definite judgment satisfies this requirement for every admissible input. Abstention asserts neither truth nor falsity.

**Theorem 1 (soundness and maximal informativeness).** For fixed $d$, $P$ and a nonempty fiber $F(m)$, $V$ is universally sound and pointwise greatest under the information order $U\preceq T$ and $U\preceq F_{\mathrm{alse}}$, with the two definite values incomparable.

**Proof.** If $V$ returns TRUE, every compatible state lies in $P$. If it returns FALSE, no compatible state lies in $P$. Both judgments are sound. Otherwise there exist compatible states $x\in P$ and $y\notin P$. An evaluator restricted to the same $m$ and fixed model receives the same information in both cases. A TRUE judgment is wrong at $y$ and a FALSE judgment is wrong at $x$. Universal soundness therefore forces abstention. If $V$ is definite, any other sound judgment must either agree or abstain. Hence every sound evaluator is pointwise below $V$ in the stated order. QED.

The theorem gives an ideal semantic limit, not a claim that $V$ is decidable or efficiently implementable. The same argument applies to randomized evaluators required to be sound for every allowed outcome. Probabilistic risk-taking under a specified distribution is a different decision criterion.

**Corollary 1 (exact predicate recovery).** A predicate can be answered definitively and soundly at every reachable representation if and only if it is constant on each fiber. Equivalently, it factors through $d(X)$ as a Boolean function. To prove this, assign the common truth value to each fiber; conversely, any such factorization is constant on fibers. This is a characterization, not a general computability guarantee.

**Corollary 2 (limits of compression).** If $d$ is non-injective, there exists a predicate that cannot be definitively resolved at every represented state. Choose distinct $x,y$ in the same fiber and use the singleton predicate $P=\{x\}$. Theorem 1 forces abstention on their common representation.

## 4. Back-route obstruction and provenance

**Theorem 2 (no exact left inverse).** If $d$ is non-injective, no function $\pi:M\to X$ can satisfy $\pi\circ d=\mathrm{id}_X$.

**Proof.** Choose $x\ne y$ with $d(x)=d(y)$. Applying $\pi$ would imply $x=\pi(d(x))=\pi(d(y))=y$, a contradiction. QED.

A representative selected from a fiber is not evidence that it is the original state. A set-valued back-route returns compatible alternatives, not the historical source. An exact retrieval mechanism requires independently retained distinguishing information or access to a source containing that information.

Let $h:X\to A$ represent retained side information, and $g(x)=(d(x),h(x))$. Exact mathematical recovery on $g(X)$ is possible if and only if $g$ is injective, by the same left-inverse argument. Injectivity gives a set-theoretic inverse on the image; it does not establish effective retrieval, bounded storage, source availability or authorization.

For a finite fiber of size $k$, a fixed-width binary side record that uniquely distinguishes all its members requires at least $\lceil\log_2 k\rceil$ bits. This follows because a $b$-bit record has at most $2^b$ possible values. If an infinite fiber is possible, no uniformly bounded finite side record can distinguish every member of that fiber. An external archive may support recovery of particular finite source records without implementing a complete representation of an infinite source space.

### Operational lineage

For digital evidence, a practical back-route can contain a source identifier, immutable version, precise location or byte range, integrity digest, access status and custody history. Such a record is a retrieval claim, not proof of source existence, originality, truth, legal authority or integrity by itself. A digest does not replace source bytes; it cannot recover a deleted original. Exact retrieval is conditional on the archive retaining the object, correctly binding the identifier to it and permitting authorized access.

The architecture must distinguish an accessible retained source, a retained but inaccessible source, a missing source and a source whose prior existence was never established. It must not claim a verbatim path where one is unavailable.

## 5. Adaptive refinement and correction

Suppose an actual source state $x_*$ is in the initial candidate set $F_0=F(m)$. Let $E_{t+1}\subseteq X$ denote the constraint supplied by new evidence. If the constraint is valid for the actual state, so that $x_*\in E_{t+1}$, set

$$
F_{t+1}=F_t\cap E_{t+1}.
$$

**Theorem 3 (evidence-bounded refinement).** If all added constraints contain $x_*$, then every $F_t$ is nonempty, contains $x_*$, and satisfies $F_{t+1}\subseteq F_t$. Every previously definite judgment about a fixed predicate remains definite with its original truth value.

**Proof.** The first assertions follow by induction from intersection. If $F_t\subseteq P$, then $F_{t+1}\subseteq P$. If $F_t\cap P=\varnothing$, then $F_{t+1}\cap P=\varnothing$. Nonemptiness precludes simultaneous TRUE and FALSE. QED.

Under these assumptions, the set of predicates resolvable with certainty can only expand, not necessarily strictly. Singleton recovery is not guaranteed. No rate of convergence is implied.

This monotonicity is conditional, not a prohibition on correction. If evidence is retracted, the model is revised, the predicate changes or earlier observations are discovered to be faulty, the compatibility set may expand or otherwise change. The system must invalidate dependent judgments and recompute them. An empty intersection indicates incompatibility among the current assumptions and observations, not a warrant to invent a source.

## 6. A computable conservative approximation

A deployable system may have access only to a sound overapproximation $A(m)$ satisfying

$$
F(m)\subseteq A(m)\subseteq X.
$$

**Theorem 4 (conservative abstention).** If $F(m)$ is nonempty and the inclusion above holds, then every definite judgment $V(P,A(m))$ is sound on $F(m)$. Its judgment is below or equal to $V(P,F(m))$ in the information order.

**Proof.** If the entire overapproximation lies in $P$, so does the fiber. If the overapproximation is disjoint from $P$, so is the fiber. An abstention is always below either definite value. QED.

An overapproximation may abstain even when the true fiber is homogeneous. An unjustified underapproximation can create false certainty by excluding the actual state. For a practical implementation, a failed search for counterexamples is not a universal proof unless the search is complete for the domain in question.

A computational timeout or lack of evidence may therefore also require abstention, but it does not demonstrate that the exact fiber contains disagreeing states. Record the reason separately: demonstrated ambiguity, incomplete inference, missing source or conflicting evidence.

## 7. Worked finite example

Consider source states $X=\{0,1\}^2$ and the observation $d(a,b)=a$. The observation records one bit and discards the other. At $m=1$ the fiber is $\{(1,0),(1,1)\}$.

| Predicate | Initial decision | After sound evidence $b=0$ |
|---|---|---|
| $a=1$ | TRUE | TRUE |
| $a=0$ | FALSE | FALSE |
| $b=1$ | UNSURVEYED | FALSE |
| $b=0$ | UNSURVEYED | TRUE |
| $(b=0)\lor(b=1)$ | TRUE | TRUE |

The last row is important: two unresolved alternatives can form a statement that is true in every possible source state. This evaluator is supervaluational, not in general a truth-functional three-valued connective table. Joint constraints and correlations must not be discarded when evaluating compound claims.

The example is an analytical construction, not a measured benchmark. Retaining the second bit independently makes this particular map recoverable, but that does not generalize to arbitrary infinite fibers with finite storage.

## 8. EFMW design proposal

The proposed *epistemic non-erasure* contract for adaptive systems consists of the following components:

1. **Representation:** record the current computational state and the version of the observation or abstraction.
2. **Compatibility:** maintain a sound model or conservative overapproximation of source possibilities.
3. **Claim-level status:** report TRUE, FALSE, UNSURVEYED or INCONSISTENT relative to the model and evidence. Do not imply that all unknown distinctions have been enumerated.
4. **Source custody:** preserve retrievable source objects and precise lineage where authorized and technically feasible. Declare gaps rather than claiming universal preservation.
5. **Evidence transitions:** record the constraints, evidence identifiers and model versions that justify any status change.
6. **Corrigibility:** permit withdrawal, correction, challenge and recomputation when the evidence or model changes.

A definite judgment is conditional on the observation model and admissible source states. A real implementation must establish the soundness of those assumptions before presenting the judgment as a verified fact. Access controls, privacy, retention obligations and data minimization constrain source custody. Non-erasure of epistemic uncertainty does not require indefinite retention of sensitive data.

This contract is compatible with lossy memory: the system can preserve a boundary marker even where it cannot preserve the original information. Adaptation cannot manufacture the missing distinction by suppressing the marker.

## 9. Prior work and claim boundaries

The equivalence classes and three regions of positive, negative and boundary membership in this note are directly related to Pawlak's rough-set theory [1]. For $P\subseteq X$, define the lower approximation as the union of fibers contained in $P$, and the upper approximation as the union of fibers intersecting $P$. The UNSURVEYED region is exactly the upper approximation minus the lower approximation. This is a restatement of the established construction in observation-map notation.

Universal agreement across compatible alternatives follows the same principle as supervaluation semantics [2]. Conservative overapproximation and the preservation of soundness under abstraction are central ideas in abstract interpretation [3]. The non-injective inverse obstruction is elementary set theory.

Accordingly, this note claims neither priority for these mathematical results nor a new foundational logic. The proposed EFMW research contribution is the integration of these ideas into an explicit evidence and provenance contract for recursive, adaptive systems. The utility, novelty relative to existing provenance and assurance systems, and empirical performance of that integration remain to be evaluated.

No result here establishes a physical theory, consciousness model, general intelligence, empirical reduction in hallucinations or completeness of a finite observer. Nor does the paper establish that a practical system knows exactly what it does not know.

## 10. Validation roadmap

A future Lean 4 formalization should specify observational equivalence, fiber membership, the information order, soundness, maximality, the inverse obstruction, refinement and conservative approximation. Classical existence results should be distinguished from constructive algorithms; empty-fiber behavior should be tested explicitly.

A separate synthetic benchmark could use source states with known ground truth, controlled non-injective maps, and predicates spanning homogeneous and heterogeneous fibers. Compare a forced-answer baseline, conservative abstention, and provenance-enabled evidence refinement on definite-claim error, abstention rate, correct-claim coverage, retrieval success and correction after invalidated evidence. Include missing or corrupted lineage and incorrect compatibility approximations as negative controls. Freeze the data generation, metrics and analysis before confirmatory evaluation.

Neither the Lean formalization nor the benchmark has been executed for this note.

## 11. Evidence register

| Claim | Status |
|---|---|
| Kernel equivalence and fiber partition | Analytical derivation; standard mathematics |
| Soundness and maximality of ideal evaluation | Analytical proof; model-relative |
| Exact inverse of non-injective observation | Impossible; analytical proof |
| Monotonicity under valid refinement | Analytical proof; conditional on assumptions |
| Soundness of conservative overapproximation | Analytical proof; conditional on inclusion |
| Exact retrieval from independently preserved information | Conditional; not guaranteed operationally |
| Complete inventory of lost distinctions | Not established or generally required |
| EFMW adaptive architecture | Design proposal |
| Lean verification | NOT RUN |
| Empirical performance and independent reproduction | NOT RUN / UNRESOLVED |

## 12. Conclusion

Coherence does not imply completeness. A representation may be internally consistent while omitting distinctions essential to deciding a proposition. Where compatible alternatives disagree, a universally sound evaluator must abstain; where they agree, compression is no obstacle to a definite judgment.

The EFMW principle proposed here is epistemic non-erasure: retain the boundary of justified assertion, refine it only with valid evidence, preserve source lineage where possible and remain able to reopen judgments. A compressed trace must not masquerade as a complete source.

## References

1. Z. Pawlak. “Rough sets.” *International Journal of Computer & Information Sciences* 11, 341–356 (1982). https://doi.org/10.1007/BF01001956
2. *Stanford Encyclopedia of Philosophy*, “Truth Values,” discussion of supervaluations. https://plato.stanford.edu/entries/truth-values/ ; see also “Many-Valued Logic,” discussion of supervaluation semantics. https://plato.stanford.edu/entries/logic-manyvalued/
3. P. Cousot and R. Cousot. “Abstract interpretation: a unified lattice model for static analysis of programs by construction or approximation of fixpoints.” *POPL 1977*, 238–252. https://doi.org/10.1145/512950.512973
