# Relational Continuity as an Ablation Residue
## A framework-independent research programme for distinction, relation, transformation, and reconstruction

**Author:** Matthew Chenoweth Wright  
**Affiliation:** Monolithic LLC  
**Date:** 21 December 2026  
**Version:** 0.1.0  
**Status:** CONCEPTUAL RESEARCH NOTE / FORMAL PROGRAMME PROPOSED  
**Keywords:** relational structure; representation; invariance; information loss; reconstruction; identity; ablation; graph theory; formal epistemology

---

## Abstract

What remains when two explanatory frameworks are deliberately removed from the description of a body of work? This note examines a specific methodological effect: after withholding the framework-specific vocabulary and interpretations of EFMW and ORION, a set of questions remains concerning distinguishability, relations, transformations, observation, records, and reconstruction. We call this candidate residue **relational continuity**.

The term is used here as the name of a research programme, not as an established physical principle or a demonstrated universal law. Its central question is: which properties of a system remain identifiable under transformation, change of representation, and partial information loss? We give a neutral state-and-representation schema, state a standard factorization criterion for exact recovery through an observation map, and formulate a small set of research questions that can be assessed without importing the originating frameworks. We distinguish mathematical facts, source-reported experiments, design hypotheses, and open conjectures. A finite Gray-code graph correspondence is included as a concrete combinatorial example, but it does not establish a physical substrate or a common theory.

The main methodological claim is modest: framework removal can expose a productive common problem-space without proving that all surviving claims share one mathematical mechanism. Relational continuity is therefore proposed as a testable programme whose unity must be earned through explicit maps, proofs, reproductions, and counterexamples.

## 1. The ablation effect

Ablation is usually used to estimate the contribution of a component by removing it while holding the rest of an analysis fixed. Here the operation is conceptual as well as technical. We withhold the explanatory commitments specific to two research frameworks—EFMW and ORION—and ask which candidate statements can still be expressed and evaluated using framework-neutral objects.

The observed effect is not that a single theory automatically survives. Rather, a common set of questions becomes visible:

1. What makes two states distinguishable?
2. Which relations connect states or objects?
3. Which properties are preserved by a transformation?
4. What can be reconstructed after an observation has discarded information?
5. What records are required to attribute, revise, or reverse a consequential transition?

These questions can be studied without assuming the frameworks' ontologies, metaphors, metrics, or interpretations. Their persistence after ablation motivates the name *relational continuity*.

This is an epistemic and methodological observation about the organization of a research programme. It is not evidence that the universe is fundamentally relational, that identity is always relational, or that a new physical entity has been discovered.

## 2. Scope and non-claims

The present note proposes a framework-independent research programme. It does not claim:

- that EFMW and ORION are equivalent;
- that either framework has been independently validated in full;
- that all candidate results share a single mathematical substrate;
- that relational continuity is a new physical law;
- that the formalism establishes consciousness, agency, personhood, or physical spacetime;
- that source-reported experimental results have been independently reproduced here.

The conceptual architecture of ORION is attributed to A. Beth Jones / TGS:ATE. The formalization and research programme described in this note are authored by Matthew Chenoweth Wright. This attribution records distinct contributions and does not imply a transfer of intellectual property, an endorsement, or an undocumented equity arrangement.

## 3. A neutral mathematical starting point

Let a studied system be represented provisionally by

\[
\mathcal{S}=(X,R,T,O,M,A,P,E),
\]

where:

- \(X\) is a set of possible states;
- \(R\) is a specified relation over states or objects;
- \(T\) is a transition relation or transition function;
- \(O:X\to Y\) is an observation or encoding map;
- \(M\) is a record structure with explicit update semantics;
- \(A\) identifies actors or processes where attribution is relevant;
- \(P\) is a permission predicate where authorization is relevant;
- \(E\) denotes evidence objects with source and integrity information.

This is a bookkeeping schema, not a claim that every domain requires all eight components. Each component must be operationally defined for a particular application. No physical meaning, geometry, agency, consciousness, or temporal ontology follows from the notation alone.

A central distinction is between a state and its representation. An observation map may be many-to-one: distinct states can produce the same observed representation. The information lost in that mapping matters whenever a later task requires distinguishing those states.

## 4. Exact recovery and the fiber criterion

Let \(X,Y,Z\) be sets, let \(O:X\to Y\) be an observation map, and let \(f:X\to Z\) be a target quantity.

**Proposition 1 (factorization through observation).** There exists a function \(g:O(X)\to Z\) such that
\[
f=g\circ O
\]
if and only if \(f\) is constant on every fiber of \(O\); that is,
\[
O(x_1)=O(x_2)\implies f(x_1)=f(x_2).
\]

**Proof.** If \(f=g\circ O\), then equal observations give
\(f(x_1)=g(O(x_1))=g(O(x_2))=f(x_2)\).
Conversely, suppose \(f\) is constant on each fiber. For each \(y\in O(X)\), choose any \(x\in X\) with \(O(x)=y\), and define \(g(y)=f(x)\). Fiber-constancy makes this definition independent of the chosen representative. Thus \(f=g\circ O\). \(\square\)

This elementary result gives a precise test for whether an observation retains enough information for a specified task. It does not say that all information must be retained. It says that exact recovery of a particular target is possible precisely when that target does not distinguish states that the observation has merged.

The proposition is general mathematics, not a result unique to this programme. Its value here is methodological: it provides a neutral criterion for separating information loss that matters to a declared task from information loss that does not.

### 4.1 Supplementary labels

If the observation is insufficient for a target, one may add a label \(L\) that refines the observation. The relevant design problem is not “preserve everything” but “preserve enough to recover the declared target.” Under an unrestricted decoder and a finite domain, the minimum label alphabet required within each observation fiber is governed by the number of distinct target values represented in that fiber. A complete theorem must state whether labels may be coordinated across fibers, whether the decoder is fixed, and whether labels are constrained by cost, locality, or admissibility. Those assumptions are part of the result, not implementation details.

## 5. Transformation and continuity

Suppose a system evolves under \(T:X\to X\), while it is observed only through \(O:X\to Y\). A target next-state quantity \(h:X\to Z\) can be computed from the current observation exactly when it is constant on the fibers of \(O\). In particular, a representation-level transition \(\bar T:Y\to Y\) satisfying
\[
O\circ T=\bar T\circ O
\]
exists precisely when \(O(T(x))\) is constant on each fiber of \(O\).

This commuting condition is one useful formal meaning of representation-compatible continuation. It separates two claims often conflated in informal discussion:

- the representation can be updated consistently; and
- the underlying state or target can be exactly reconstructed.

The first does not imply the second. A representation can evolve coherently while omitting distinctions needed for some later task.

We use *relational continuity* provisionally for the study of those declared relations, invariants, and records that remain meaningful across an explicitly specified class of transformations. Continuity is therefore always relative to a domain, a target, an admissible transformation class, and a criterion of equivalence. Without those declarations, a claim that something “persists” is underspecified.

## 6. A finite combinatorial example

Consider the Cartesian product graph \(C_4\square C_4\square C_4\). Encode each coordinate in two-bit Gray code:

| Coordinate | Code |
|---:|:---:|
| 0 | 00 |
| 1 | 01 |
| 2 | 11 |
| 3 | 10 |

Concatenating the three coordinate blocks maps the 64 product vertices to the 64 vertices of \(Q_6\). Adjacent values on each four-cycle differ in one bit, so the product graph's adjacency corresponds exactly to Hamming-distance-one adjacency in the six-dimensional hypercube. Thus the encoding defines a graph isomorphism:
\[
C_4\square C_4\square C_4\cong Q_6.
\]

The associated execution record reports exhaustive checks over 64 vertices and all \(\binom{64}{2}=2016\) unordered pairs, with 192 undirected edges. The recorded script and limitations are available in the AB-001 execution log.

This example illustrates representational change with exact preservation of a declared relation. It does not establish a preferred embedding, a physical geometry, or a physical interpretation of either graph. Nor does one finite isomorphism establish a general theory of relational continuity.

## 7. Candidate research questions

The programme can be divided into five independently testable questions.

### 7.1 Distinguishability
Given an observation map, which distinctions between states survive? Which target functions factor through the observation, and what is the minimum additional information needed for a specified target?

### 7.2 Relational preservation
Which relations are preserved, reflected, or transformed under a map? When is a map an embedding, homomorphism, isomorphism, or quotient, and which of those notions is relevant to the application?

### 7.3 Transformation
For a declared transformation class, which quantities are invariant, equivariant, monotone, or otherwise controlled? Which apparent invariants disappear under a change of representation?

### 7.4 Reconstruction
What can be recovered after compression, erasure, aggregation, or selective retention? Which reconstruction claims are exact, approximate, probabilistic, or impossible?

### 7.5 Attribution and revision
When records influence consequential transitions, can the record identify the source, authority, evidence, and revision history? Can a correction supersede an earlier claim without silently erasing the fact that it was made?

These are related questions, but they need not have one universal answer or one shared formalism.

## 8. Relation to existing work

The label *relational continuity* should not be mistaken for a claim of terminological or conceptual priority. Several established areas address neighboring problems:

- Relational databases and schema-mapping theory study when transformations preserve information and when mappings are lossless. A directly relevant peer-reviewed treatment is Nonyelum Ogechukwu Stephanie Ndefo and Enrico Franconi, “On Preserving Information in Schema Transformations: A Constructive Perspective,” *Proceedings of the 2nd IEEE International Conference on Artificial Intelligence and Knowledge Engineering (AIKE 2019)*, pp. 57–64 (2019), [doi:10.1109/AIKE.2019.00019](https://doi.org/10.1109/AIKE.2019.00019). The related Ndefo poster, “A Framework for Testing Information Preservation in Schema Transformations,” is listed in the [womENcourage 2019 poster programme](https://womencourage.acm.org/2019/posters/) and available as a [conference poster PDF](https://womencourage.acm.org/2019/wp-content/uploads/2019/07/womENcourage_2019_paper_121.pdf). The poster PDF itself contains a Woodstock ’18 / ACM DOI string; it is not the AIKE paper's DOI and is not used as a bibliographic identifier.
- Model transformation research studies preservation of behavior under transformations, including formal verification of transformation-level properties. See Dyck, Giese, and Lambers (2019), [Software and Systems Modeling](https://doi.org/10.1007/s10270-018-00706-9).
- Work on identity persistence, structural invariance, and information-preserving morphisms addresses the persistence of identity under change. For example, see Coelati Rama, “Identity as Information-Preserving Morphism,” [PhilArchive manuscript](https://philarchive.org/archive/COEIAI).
- Recent work on organization and structural identity explicitly studies preservation of identity-defining relations under transformation and perturbation. See Silva (2026), [Entropy](https://doi.org/10.3390/e28080876).

These sources show that the neighborhood is active and that several formulations overlap with questions raised here. The present note does not claim that the underlying mathematical ideas are unprecedented. Its proposed contribution is the **ablation discipline**: explicitly remove framework-specific premises, classify the residual claims by evidence type, and require any proposed unification to be demonstrated by formal relations rather than shared language.

A proper literature review remains necessary before any novelty claim or journal submission. The references above are an initial orientation, not an exhaustive survey.

## 9. Evidence ledger and current status

The programme inherits a mixed evidence base. The categories below must not be collapsed.

| Item | Current status | What can responsibly be said |
|---|---|---|
| Fiber factorization criterion | STANDARD MATHEMATICAL RESULT; proof given here | Exact target recovery through an observation map is equivalent to fiber-constancy. |
| Gray-code graph correspondence | FINITE COMPUTATIONAL RESULT REPORTED | The AB-001 log reports an exhaustive finite check; it is not an independent review or physical result. |
| EFMW EXP-001 | SOURCE-REPORTED | The source evidence index reports a median paired gain of +16.5 timesteps on 40 held-out synthetic seeds. |
| EFMW EXP-002 | SOURCE-REPORTED FAILURE | The source evidence index reports 66/80 benign-pulse runs alarmed and a FAIL against that experiment's frozen gate. |
| EFMW EXP-003 | SOURCE-REPORTED | The source evidence index reports +41.5 median paired gain under its specified synthetic mean-drift comparison. |
| Cross-framework common substrate | NOT ESTABLISHED | No general theorem or empirical result unifies these items. |
| Relational continuity as a unified theory | PROPOSED / UNVALIDATED | This note defines a research direction, not a completed theory. |

The experimental entries are included to demonstrate why an ablation ledger must preserve failures as well as favorable outcomes. They are not evidence for the mathematical proposition in Section 4, and the proposition does not explain their experimental behavior.

## 10. A falsifiable work programme

A research programme earns coherence by producing constraints that can fail. The following sequence is proposed:

1. **Freeze the neutral claim inventory.** For each claim, record definitions, domain, assumptions, source, and the originating framework only as provenance.
2. **Reconstruct proofs independently.** Begin with factorization, supplementary labels, and transformation descent. Use explicit definitions and a declared proof environment.
3. **Test representation sensitivity.** Apply relabelings, alternative encodings, quotient maps, and adversarial examples. Identify exactly which properties survive.
4. **Reproduce empirical claims separately.** Retrieve raw inputs and frozen protocols. Do not infer experimental validity from a framework-neutral mathematical theorem.
5. **Test record semantics.** Implement append-only provenance, explicit supersession, conflict retention, and authorization checks; test correction, rollback, and adversarial update cases.
6. **Attempt cross-domain unification last.** Require explicit structure-preserving maps, equivalences, or shared theorems. A counterexample to a proposed correspondence must be recorded as a substantive result.

The programme should be split or abandoned if the candidate claims require incompatible primitives, if the proposed invariants are representation artifacts, or if no nontrivial cross-claim relations can be established.

## 11. Discussion

The ablation effect is useful because it resists two opposite errors. The first is framework dependence: assuming a claim is true because it is expressed in a compelling architecture. The second is premature unification: assuming that several claims must be manifestations of one underlying principle because they share vocabulary.

A neutral relational programme offers a middle path. It allows distinct mathematical and empirical results to be assessed on their own terms while asking whether there are exact correspondences among them. It also forces the word *continuity* to carry a declared technical burden: specify what persists, under which transformations, according to which observation, and for what target.

In this sense, relational continuity is not a conclusion that the ablation proves. It is the name for the research question the ablation leaves behind.

## 12. Conclusion

Removing EFMW- and ORION-specific explanatory commitments does not, by itself, reveal a new universal law. It reveals a durable problem-space: the preservation and recoverability of distinctions and relations under transformation and representation change.

We propose **Relational Continuity** as a framework-independent research programme organized around five problems: distinguishability, relational preservation, transformation, reconstruction, and attribution. Its mathematical entry point is the factorization criterion: a target can be recovered from an observation exactly when it is constant on the observation's fibers. Its empirical and computational claims remain separately scoped and must be reproduced independently. Its unifying status remains open.

The governing rule is simple:

> Nothing is assumed to persist merely because its representation persists; nothing is assumed to disappear merely because its representation changes.

That rule is a research discipline, not yet a law of nature.

---

## References

1. Ndefo, N. O. S., & Franconi, E. (2019). “On Preserving Information in Schema Transformations: A Constructive Perspective.” *Proceedings of the 2nd IEEE International Conference on Artificial Intelligence and Knowledge Engineering (AIKE 2019)*, 57–64. https://doi.org/10.1109/AIKE.2019.00019
2. Ndefo, N. O. S. (2019). “A Framework for Testing Information Preservation in Schema Transformations.” Poster listed in the womENcourage 2019 poster programme. https://womencourage.acm.org/2019/posters/
3. Dyck, J., Giese, H., & Lambers, L. (2019). “Automatic verification of behavior preservation at the transformation level for relational model transformation.” *Software and Systems Modeling*, 18, 2937–2972. https://doi.org/10.1007/s10270-018-00706-9
4. Coelati Rama, S. “Identity as Information-Preserving Morphism.” PhilArchive manuscript. https://philarchive.org/archive/COEIAI
5. Silva, R. J. (2026). “Beyond Entropy: Organization as the Preservation of Structural Identity.” *Entropy*, 28(8), 876. https://doi.org/10.3390/e28080876

## Related project records

- AB-001 protocol: https://github.com/enuminous/papers/blob/main/research/ab-001/AB-001-RESIDUAL-STRUCTURE-AFTER-FRAMEWORK-REMOVAL-2026-12-21.md
- AB-001 Gray encoding execution log: https://github.com/enuminous/papers/blob/main/research/ab-001/AB-001-EXECUTION-LOG-001-GRAY-ENCODING-2026-12-21.md
- ORION Framework 1.0: https://github.com/enuminous/papers/blob/main/research/orion-framework/ORION-FRAMEWORK-1.0-DISTRIBUTED-FOCALITY-REPRESENTATION-CONTINUATION-2026-12-20.md
- EFMW EXP-001–003 evidence index: https://github.com/enuminous/EFMW-EXP-001/blob/main/EVIDENCE_INDEX.md
