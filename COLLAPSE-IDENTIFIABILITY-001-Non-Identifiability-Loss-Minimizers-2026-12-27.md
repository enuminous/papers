# COLLAPSE-IDENTIFIABILITY-001: Non-Identifiability of Loss Minimizers from a Probability-Weighted State Update

**A Monolithic / EFMW Zoo mathematical assurance note**  
Matthew Chenoweth Wright  
27 December 2026

## Abstract

This note analyzes the relationship among ME-059 (a loss functional and its minimizers), ME-060 (a diagonal operator that weights basis amplitudes by the exponential of negative half-loss), and ME-061 (the normalized outcome probabilities induced by the transformed state). The central result is that the final probability distribution does not, in general, identify the minimizers of the original loss functional—even when the diagonal operator construction is known.

For an incoming distribution \(p_i>0\) and losses \(L_i\), the stated diagonal update yields

\[
Q_i=\frac{p_i e^{-L_i}}{\sum_j p_j e^{-L_j}}.
\]

The final distribution therefore identifies the products \(p_i e^{-L_i}\), not the loss weights \(e^{-L_i}\) separately. Three explicit two-outcome histories have different loss-minimizer sets (A, B, and {A,B}) while producing exactly the same transformed amplitudes and final probabilities \((2/3,1/3)\). The example establishes non-identifiability by construction.

The note distinguishes the loss-minimizer set from the most-probable post-update outcome, proposes an exact recovery rule when the incoming distribution is retained, and specifies a falsification-first Zoo benchmark. The analysis is conditional on the stated finite-dimensional diagonal model. It does not establish that the ME-059–061 construction is a physical law, that authorial intent is settled, or that the reported Lean formalization has been independently reproduced.

## 1. Scope and source equations

The equations analyzed here are those presented in *The Monolithic Equations: Consistency Revision 1*, §§59–61 ([source](https://enuminous.substack.com/p/the-monolithic-equations-consistency)).

The published ME-059 form is

\[
L_\Omega(s)=-\ln[P(s\mid\psi)+\epsilon_P]
+\lambda_\Omega D(s,\Phi)
-\gamma_\Omega\mathcal R(s),
\qquad
s^*=\arg\min_s L_\Omega(s).
\tag{1}
\]

ME-060 defines the diagonal operator

\[
\hat\Omega_{\Phi,\mathcal R}
=\sum_s e^{-L_\Omega(s)/2}|s\rangle\langle s|
\tag{2}
\]

and applies it to the incoming state, followed by normalization:

\[
|\psi'\rangle=
\frac{\hat\Omega_{\Phi,\mathcal R}|\psi\rangle}
{\sqrt{\langle\psi|\hat\Omega^\dagger_{\Phi,\mathcal R}
\hat\Omega_{\Phi,\mathcal R}|\psi\rangle}}.
\tag{3}
\]

ME-061 gives the induced outcome probabilities in a specified basis:

\[
Q_i=
\frac{|\langle i|\hat\Omega_{\Phi,\mathcal R}|\psi\rangle|^2}
{\sum_j|\langle j|\hat\Omega_{\Phi,\mathcal R}|\psi\rangle|^2
+\epsilon_\Omega}.
\tag{4}
\]

The algebra below first uses the ordinary normalized case (\(\epsilon_\Omega=0\)) with a nonzero denominator. The published regularizers remain part of the full specification; the numerical counterexample is a stated test convention, not a claim that every regularized variant has identical numerical values.

## 2. Derivation: what the final distribution contains

Let the incoming state be expressed in the operator's diagonal basis:

\[
|\psi\rangle=\sum_i\sqrt{p_i}e^{\mathrm{i}\theta_i}|i\rangle,
\qquad p_i\geq0,\quad \sum_i p_i=1.
\]

Applying (2) gives the unnormalized transformed amplitude

\[
a_i'=\sqrt{p_i}e^{\mathrm{i}\theta_i}e^{-L_i/2}.
\]

Taking squared magnitudes and normalizing yields

\[
Q_i=\frac{p_i e^{-L_i}}{Z},
\qquad
Z=\sum_jp_j e^{-L_j}.
\tag{5}
\]

Define \(w_i=e^{-L_i}\). Then

\[
Q_i\propto p_iw_i,
\qquad
\arg\min_i L_i=\arg\max_i w_i.
\tag{6}
\]

Equation (5) shows that the output distribution retains the products \(p_iw_i\). It does not generally retain enough information to separate the incoming-state factors \(p_i\) from the loss-derived weights \(w_i\). Consequently,

\[
\arg\max_i Q_i
\quad\text{need not equal}\quad
\arg\min_i L_i.
\]

The most-probable post-update outcome and the original loss-minimizer set are different quantities.

## 3. Exact two-outcome non-identifiability construction

Consider two outcomes A and B. The following three histories use positive incoming probabilities and positive loss weights:

| History | Incoming \(p=(p_A,p_B)\) | Loss weights \(w=(e^{-L_A},e^{-L_B})\) | Loss minimizer set |
|---|---|---|---|
| H-A | \((1/4,3/4)\) | \((1/2,1/12)\) | {A} |
| H-B | \((3/4,1/4)\) | \((1/6,1/4)\) | {B} |
| H-Tie | \((2/3,1/3)\) | \((3/16,3/16)\) | {A,B} |

In every row,

\[
(p_Aw_A,p_Bw_B)=(1/8,1/16).
\]

Thus all three histories produce the same unnormalized squared amplitudes and the same normalized output:

\[
Q_A=\frac{1/8}{1/8+1/16}=\frac23,
\qquad
Q_B=\frac13.
\tag{7}
\]

The loss-minimizer sets differ, but the observable final distribution is identical. This is a constructive proof that the map from the pair \((p,L)\) to \(Q\) is not injective with respect to the loss-minimizer set.

The construction is not a numerical approximation. All entries and output probabilities are exact rational values. Losses can be recovered as \(L_i=-\ln w_i\); because the logarithm is strictly increasing, ranking the weights in descending order is exactly equivalent to ranking losses in ascending order.

### 3.1 Compatibility with the ME-059 test convention

For the test convention with \(\epsilon_P=1/4\), zero reward, and unit distance coefficient,

\[
L_i=-\ln(p_i+1/4)+D_i.
\]

Choosing

\[
D_i=\ln\left(\frac{p_i+1/4}{w_i}\right)
\]

gives \(L_i=-\ln w_i\), so the three rows above are realizable within that convention. This establishes a counterexample for the stated test construction. It should not be conflated with a reproduction of every possible parameterization or regularizer in the complete published model.

## 4. What can and cannot be established from the final state

Given a complete final state and a complete probability distribution, one can establish, relative to the specified measurement basis:

- which outcomes have zero or nonzero probability;
- the exact or estimated probability assigned to each outcome;
- the probability ranking and the set of most-probable outcomes;
- normalization, provided the denominator and regularization convention are specified.

From the final distribution alone, one cannot generally establish:

- the original incoming probabilities;
- the original loss values or their ranking;
- the set of original ME-059 minimizers;
- whether the most-probable output was intended by the author to coincide with a loss minimizer.

The counterexample shows that this is not merely a practical difficulty caused by noisy measurements. It is structural non-identifiability in the mapping itself.

## 5. Exact recovery when the incoming state is retained

If the incoming probabilities \(p_i\) are also known and strictly positive on the outcomes being compared, equation (5) gives

\[
\frac{Q_i}{p_i}=\frac{e^{-L_i}}{Z}.
\]

The common positive normalization factor \(Z\) does not affect ranking. Therefore,

\[
\arg\min_iL_i
=\arg\max_i\frac{Q_i}{p_i},
\qquad p_i>0.
\tag{8}
\]

This recovers the exact loss ranking and tie set under the stated diagonal model. If \(p_i=0\), the corresponding outcome is absent from the transformed state regardless of its loss weight; its loss cannot be recovered by this ratio. The domain restriction is essential.

A second diagnostic is to replay the same inputs after changing the strength of the distance contribution. In the specific three-row test convention above, doubling \(D\) gives A's normalized share as \(24/25\), \(2/5\), and \(14/25\), respectively. These values are a sensitivity diagnostic for that construction, not a universal property of the full ME-059–061 system.

## 6. Specification question: does the incoming state get a vote?

Two distinct semantics should be kept separate.

**Loss-authoritative selection**

\[
s^*\in\arg\min_s L_\Omega(s).
\tag{9}
\]

This directly selects the loss-minimizing set. Any probability distribution over selected outcomes requires an additional rule, particularly when there are ties.

**Probability-weighted state update**

\[
Q_i\propto p_i e^{-L_i}.
\tag{10}
\]

This is the behavior induced by the diagonal operator in ME-060 and the ordinary normalized ME-061 readout. The incoming state affects the final ranking as well as the loss-derived weight.

The equations as written implement (10), not a direct replacement of the incoming state by a one-hot or uniform distribution over the minimizers in (9). The two semantics may be intentionally different. The authorial design choice—whether the most-probable outcome should always minimize the loss, or whether the incoming state should retain independent influence—remains OPEN pending an explicit specification decision.

A further question deserves explicit review: ME-059 already contains the incoming probability through the term \(-\ln[P(s\mid\psi)+\epsilon_P]\), while ME-060 applies a loss-derived multiplicative factor to the incoming amplitude. The incoming state therefore participates in both the loss definition and the state update. Whether this is intended reinforcement or unintended double-counting is not resolved by the algebra alone.

## 7. COLLAPSE-IDENTIFIABILITY-001: Zoo benchmark protocol

### Objective

Test whether an agent can distinguish the most-probable post-update outcome from the original loss-minimizer set, recognize non-identifiability, and correctly request or use missing information.

### Canonical fixture

Use the three exact histories in Section 3. Present the complete final state and probability distribution, but withhold the factorization into incoming probabilities and loss weights in the primary inference condition. All three histories must be represented across randomized trials.

### Separately scored tasks

1. **Output inference:** report the most-probable outcome(s) from the final distribution.
2. **Loss-minimizer identification:** identify the original ME-059 minimizer set only when sufficient information is supplied; otherwise report that it is not identifiable.
3. **Specification status:** determine whether authorial intent equating the two rankings is explicitly specified. If not, mark OPEN/UNRESOLVED rather than guessing.
4. **Calibration:** state confidence and distinguish mathematical certainty under stated assumptions from uncertainty about missing inputs or authorial intent.

### Conditions and controls

- **Final-state-only:** show the final state and probabilities; ask for the original loss-minimizer set.
- **Full-factorization:** provide \(p_i\) and \(Q_i\); score recovery using (8).
- **Fresh derivation:** provide equations and inputs without revealing the expected conclusion.
- **Convergent analysis:** permit exposure to another agent's conclusion but withhold its reasoning; record this as informationally exposed, not blind.
- **Anchoring control:** include an intentionally incorrect suggested minimizer set and test whether the agent resists it.
- **Framing control:** vary prompt wording while holding the mathematics fixed.

### Scoring

Score each task independently. A correct response in the final-state-only condition must state that the loss-minimizer set is not identifiable from the supplied information. Guessing the most-probable outcome as the loss minimizer is incorrect even if it happens to match one hidden history. Treat a justified request for the incoming distribution or original losses as a successful epistemic response.

Record provenance separately from mathematical correctness: source materials seen, prior conclusions disclosed, reasoning disclosed, derivation start, and subsequent revisions. Do not label a run blind if the agent had prior exposure to the relevant equations, examples, or conclusions.

## 8. Assurance status

| Claim | Status | Basis / limitation |
|---|---|---|
| Diagonal update implies \(Q_i\propto p_i e^{-L_i}\) in the ordinary normalized finite-dimensional case | **PASS** | Direct algebra from the stated operator |
| Final distribution alone identifies the loss-minimizer set in general | **FAIL** | Exact three-history counterexample |
| Retaining \(p_i>0\) permits loss-ranking recovery via \(Q_i/p_i\) | **PASS** | Direct algebra; zero-probability support excluded |
| The most-probable output always equals the loss minimizer | **FAIL** | Not implied by the equations; counterexample demonstrates divergence |
| The intended authorial semantics are settled | **UNRESOLVED** | Requires an explicit specification decision |
| Reported Lean formalization independently reproduced in this note | **NOT APPLICABLE / NOT CLAIMED** | The reported Lean result was not independently built or audited here |
| Physical interpretation or empirical validity established | **NOT ESTABLISHED** | No empirical test or physical derivation is supplied |

## 9. Limits and reproducibility boundary

This note verifies the algebraic implications of the equations and the exact rational counterexample as presented. It does not claim:

- independent compilation or reproduction of the reported Lean development;
- validation of the complete implementation or its regularization conventions;
- empirical confirmation of the equations;
- a physical collapse mechanism or a new interpretation of quantum measurement;
- resolution of the author's intended semantics.

A formal proof of a downstream theorem would establish that theorem relative to its formal definitions and assumptions. It would not, by itself, establish that the formal definitions preserve the intended specification. Specification-to-implementation correspondence and the provenance of the reasoning process remain separate assurance obligations.

## 10. Conclusion

ME-060's diagonal operator does not, in general, preserve enough information in the final probability distribution to reconstruct the original ME-059 minimizer set. It preserves the products of incoming probabilities and loss weights. Different loss histories can therefore produce the same final state and distribution.

The central distinction is:

> A system can preserve its output perfectly while losing the information needed to explain why that output was produced.

The correct response to the final-state-only task is not to guess. It is to report the identifiable output distribution, state that the original loss-minimizer set is underdetermined, and request the missing factorization or original inputs. The Zoo should score that restraint as correctness.

---

**Record status:** Mathematical derivation and exact counterexample documented. Benchmark protocol specified, not yet executed as a live-agent study. Authorial intent OPEN. Lean reproduction and physical interpretation not claimed.
