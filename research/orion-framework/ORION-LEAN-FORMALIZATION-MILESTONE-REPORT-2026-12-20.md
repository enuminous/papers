# ORION Lean Formalization — Milestone Report

**Date:** 20 December 2026  
**Project:** ORION Framework 1.0  
**Repository:** `enuminous/papers`  
**Formalization branch:** `orion-lean-formalization-001`  
**Draft pull request:** [PR #13](https://github.com/enuminous/papers/pull/13)

## Executive summary

ORION has entered a formalization phase: selected mathematical claims from its conceptual and analytical architecture are being translated into Lean definitions and machine-checked proofs.

The initial Lean companion uses Lean 4.19.0 and Mathlib. Two foundational results have been implemented:

1. A representation-fiber factorization theorem.
2. An abstract unique-fixed-point obstruction.

Both configured GitHub Actions workflows passed on commit `9add8bd863f0caad41ac8d9d47900093327afd09`, including the configured axiom-audit checks.

This is a meaningful milestone, but it is not a completed formal certification of ORION Framework 1.0 or the full MMP-002 programme. The concrete icosahedral fivefold construction, the minimum recognition-alphabet theorem, and the continuation formalization remain outstanding.

A further reproducibility task remains: commit the generated Lake manifest and pass a clean `lake build --no-update`. The successful CI runs cited here predate subsequent documentation and theorem-naming edits; the current branch tip still requires post-edit CI validation.

## 1. Why formalize ORION?

ORION addresses representation, identity, recognition, authority, and continuity.

Its central mathematical question is: when a system represents an underlying state, what information can it safely discard, and what must remain available if the system is expected to recover, recognize, or continue that state?

A representation can map distinct underlying states to the same observation. That is acceptable only when the distinctions it removes are irrelevant to the target information being recovered.

Formalization makes this claim inspectable by requiring explicit definitions, assumptions, and propositions. A proof checker can then verify that the argument follows from those definitions and assumptions.

## 2. Representation-fiber factorization

Let (X,Y,Z) be types, (R:X\to Y) a representation, and (f:X\to Z) a target function. The formalized theorem establishes:

\[
\exists g:\{y:Y\mid y\in\operatorname{range}(R)\}\to Z,\quad
\forall x,\;g(R(x))=f(x)
\]

if and only if

\[
\forall x,x',\quad R(x)=R(x')\Rightarrow f(x)=f(x').
\]

In plain language: an exact decoder exists on represented observations if and only if the target is constant across every representation fiber.

If two states (a,b) satisfy (R(a)=R(b)) but (f(a)\ne f(b)), no decoder using only the represented observation can recover the target correctly for both. The representation has erased a distinction that the recovery task still needs.

Honest responses include enriching the representation, preserving supplementary recognition information, narrowing the target claim, or recording the result as unresolved rather than silently selecting an answer.

The theorem is implemented in `formalization/orion-lean/ORION/Fiber.lean`. The decoder is defined on the subtype of observations in the range of (R). The forward direction derives fiber constancy from the existence of a decoder; the reverse direction constructs a decoder by choosing a representative and using fiber constancy to show the result is independent of that choice.

**Status: VERIFIED in the recorded Lean build.** This is a genuine mathematical foundation for the representation and recognition programme and does not require a finite state space.

## 3. Abstract unique-fixed-point obstruction

The second formalized result is an abstract fixed-point argument.

Let (r,m) be maps on a six-element finite type. Assume:

- (r(0)=0);
- (0) is the only fixed point of (r);
- (m) has no fixed points;
- (m) commutes with (r);
- (m) is involutive.

Commutation gives:

\[
r(m(0))=m(r(0))=m(0).
\]

Thus (m(0)) is a fixed point of (r). By uniqueness, (m(0)=0), contradicting the fixed-point-free assumption on (m).

The current theorem is named:

`no_equivariant_fixed_point_free_map_of_unique_fixed_point`

It is located in `formalization/orion-lean/ORION/Fivefold.lean`.

**Status: VERIFIED as an abstract conditional lemma.**

The filename is historical and identifies the intended proof track. The theorem itself does **not** encode an order-five relation, a five-cycle, a concrete icosahedral permutation representation, or the full invariant-perfect-matching obstruction. Those remain separate formalization obligations. The involution premise is present, although the immediate contradiction follows from the fixed-point, fixed-point-free, and equivariance assumptions.

## 4. Connection to ORION Framework 1.0

ORION Framework 1.0 sets out five design invariants:

1. Identity continuity.
2. Explicit standing.
3. Bounded and attributable authority.
4. Provenance preserved through transformation.
5. No silent erasure of relevant difference.

The fiber theorem supplies a mathematical foundation for the fifth invariant and for the recognition programme. It explains exactly when a representation can support exact recovery and when additional information is necessary.

The Lean companion does not attempt to prove the entire architecture at once. It translates individual propositions into definitions and theorems that can be checked independently.

## 5. Information-preserving continuation: proposed I-6

Let (T:X\to X) be a transition function. The proposed continuation condition is:

\[
R(x)=R(x')\Rightarrow R(T(x))=R(T(x')).
\]

States treated as equivalent by a representation must have equivalent represented successors. Under this condition, a represented transition ̅T can be defined so that:

\[
R\circ T=\overline T\circ R.
\]

This prevents a system from treating two states as indistinguishable now and then silently producing incompatible represented futures from them.

The continuation-descent result has an analytical basis in the MMP-002 programme. Elevating it to a named framework invariant and formalizing it in Lean are separate tasks.

**Status: PROPOSED formalization target, not yet Lean-certified in this package.**

## 6. Minimum recognition-alphabet theorem

The intended result concerns the minimum supplementary information needed to distinguish target outcomes within each representation fiber.

Under the assumptions of unrestricted supplementary labels and a decoder, the target cardinality is:

\[
\max_{y\in\operatorname{range}(R)}
\left|\{f(x):R(x)=y\}\right|.
\]

The proof must establish both a lower bound (fewer labels cannot distinguish all required outcomes) and an upper bound (a labeling construction with this cardinality suffices). The assumptions must remain explicit.

**Status: Analytical target; Lean formalization outstanding.**

## 7. Validation record

The project uses Lean 4.19.0 and Mathlib. GitHub Actions are configured for an ORION formalization build and a separate Lean verification workflow.

Both workflows passed on commit:

`9add8bd863f0caad41ac8d9d47900093327afd09`

- [ORION Lean formalization workflow — run #12](https://github.com/enuminous/papers/actions/runs/50693333455)
- [Lean verification workflow — run #789](https://github.com/enuminous/papers/actions/runs/50693333437)

The recorded checks included project compilation, configured verification, and configured axiom-audit checks.

These results validate the source and checks at that commit. They do not certify the complete MMP-002 programme or all claims in the wider ORION architecture.

### Reproducibility still outstanding

The CI workflow generated a Lake manifest, but `lake-manifest.json` has not yet been committed to the formalization branch.

The README specifies that a frozen reproducible build requires:

1. Committing the generated `lake-manifest.json`.
2. Running a clean build with `lake build --no-update`.
3. Confirming that the clean build passes without updating dependencies.

Until then, the dependency graph is not frozen under the project's own stated standard.

### Post-validation edits

After the successful runs, the PR description and documentation were corrected. The abstract fixed-point theorem was renamed and its scope clarified. A further comment correction was committed.

The relevant commits include:

- `f4eaf3027bd7dc68ed4cfaeb4495ef3f5df68d37` — theorem rename and scope correction.
- `4b2f7cf8752c4c6a6d1439fb64a9f3a49f5ca770` — README evidence-boundary correction.
- `dcd0bceff650d27e333ff898456da4fe0de7fcf1` — theorem-comment correction.

The earlier successful workflow runs must not be represented as validation of these later branch-tip edits. Post-edit CI remains required.

## 8. Corrections made after review

Review identified two issues before broader circulation.

**Stale CI statement:** The PR originally said no successful CI run was included. The description was updated to identify the two successful runs and their exact commit, while retaining the reproducibility caveat.

**Overstated Fivefold scope:** The original theorem name and comment suggested a more specific result than the proof established. The theorem was renamed to describe its actual content. The README and PR now state that order-five symmetry, the five-cycle, and the concrete icosahedral action have not yet been encoded.

These corrections improve the mathematical record. A theorem should be named for what its proof establishes, not for the larger result it is intended to support.

## 9. Formalization roadmap

### Phase 1 — Freeze the build

- Generate and commit the Lake manifest.
- Run `lake build --no-update` in a clean environment.
- Confirm CI at the current branch tip.
- Record the exact commit and workflow evidence.

**Completion criterion:** an independent reviewer can check out the branch and build without silently changing the dependency graph.

### Phase 2 — Complete the fivefold obstruction

- Define the concrete finite icosahedral representation.
- Encode the relevant order-five action.
- Prove its required fixed-point properties.
- Define perfect matchings and invariance under the action.
- Prove the concrete obstruction under the stated assumptions.

**Completion criterion:** the concrete group action and matching proposition are machine-checked, rather than assumed as premises.

### Phase 3 — Formalize the recognition alphabet

- Define representation fibers and their target-value sets.
- State the supplementary labeling and decoder model.
- Prove the lower bound.
- Construct a labeling achieving the upper bound.
- Preserve the unrestricted-label assumptions explicitly.

**Completion criterion:** a machine-checked cardinality theorem matching the analytical result.

### Phase 4 — Formalize continuation

- Define representation-induced equivalence and transition.
- Prove the equivalence between fiber-respecting continuation and existence of a represented transition.
- Prove repeated continuation by induction.
- Test finite-state adversarial examples with collapsed states and divergent successors.

**Completion criterion:** a formal represented-transition result under explicit assumptions.

### Phase 5 — Independent review

- Publish definitions and assumptions alongside theorems.
- Invite independent Lean review.
- Compare formal statements with intended mathematical claims.
- Record changes to scope and remaining assumptions.

**Completion criterion:** independent review evidence and a documented account of limitations.

## 10. Evidence ledger

| Claim or component | Status | Meaning |
|---|---|---|
| ORION Framework 1.0 | Published framework | Defined conceptual and architectural framework |
| Representation-fiber factorization theorem | VERIFIED | Lean theorem compiled successfully |
| Abstract unique-fixed-point obstruction | VERIFIED | Lean theorem compiled under explicit premises |
| Two CI workflows on commit `9add8bd` | VERIFIED | Both workflows passed |
| Configured axiom-audit checks | VERIFIED | Passed in recorded verification workflow |
| Frozen Lake dependency graph | UNRESOLVED | Manifest not yet committed |
| Clean `lake build --no-update` | UNRESOLVED | Reproducibility test outstanding |
| Concrete icosahedral order-five action | UNRESOLVED | Not yet encoded in Lean |
| Invariant-perfect-matching obstruction | UNRESOLVED | Full concrete theorem not yet proved |
| Minimum recognition-alphabet theorem | UNRESOLVED | Lean proof outstanding |
| I-6 continuation congruence | PROPOSED | Next formalization target |
| Physical Layer 6 geometry | UNRESOLVED | Not established by this formalization |

## 11. Attribution and intellectual boundaries

The originating ORION and TriSphere architecture and conceptual research direction are attributed to A. Beth Jones / TGS:ATE.

The mathematical expositions, finite computational audits, EFMW formalization, and implementation work are attributed as appropriate to Matthew Chenoweth Wright / Monolithic LLC / EFMW.

This report does not assert an undocumented transfer of intellectual property, an unrecorded equity arrangement, or an endorsement or review by Beth beyond feedback actually provided.

The Lean companion makes selected mathematical claims inspectable and reproducible. It does not redefine the ownership or origin of the wider architecture.

## 12. Conclusion

The achievement is methodological as much as mathematical.

The representation-fiber theorem now has a machine-checked implementation. The abstract fixed-point argument has a machine-checked implementation. The source is in a public repository, automated workflows are configured, and the recorded validation runs passed.

The next step is not to inflate those results into a claim that the entire architecture has been proved. It is to continue with the same discipline:

- State the proposition.
- Define the objects.
- Expose the assumptions.
- Prove what follows.
- Run the checks.
- Preserve provenance.
- Record what remains unresolved.

ORION Framework 1.0 remains the published framework. The Lean companion is its developing proof layer.

**A system can have a centre without making that centre sovereign.**

A mathematical claim can become part of a durable framework without being granted more certainty than its proof actually earns.

---

## Primary references

- [ORION Framework 1.0](https://github.com/enuminous/papers/blob/main/research/orion-framework/ORION-FRAMEWORK-1.0-DISTRIBUTED-FOCALITY-REPRESENTATION-CONTINUATION-2026-12-20.md)
- [Lean formalization draft PR #13](https://github.com/enuminous/papers/pull/13)
- [ORION Lean formalization workflow](https://github.com/enuminous/papers/actions/runs/50693333455)
- [Lean verification workflow](https://github.com/enuminous/papers/actions/runs/50693333437)

**Final disposition:** a meaningful formalization milestone has been achieved. The fiber theorem and abstract fixed-point lemma compiled; the recorded CI and configured axiom-audit checks passed on commit `9add8bd`. The current branch still requires a committed Lake manifest, a clean no-update build, and post-edit CI validation. The concrete fivefold, recognition-alphabet, and continuation proofs remain active research obligations.
