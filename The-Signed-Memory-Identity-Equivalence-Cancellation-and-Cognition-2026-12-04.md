# The Signed-Memory Identity
## Exact equivalence, cancellation, and the limits of recursive inference

**Matthew Chenoweth Wright · Monolithic LLC**  
**4 December 2026 · Mathematical research paper and prospective cognitive-science analysis**  
**Status:** Repository manuscript; not peer-reviewed. Mathematical statements below follow from the stated recurrence. Human mechanisms and proposed intervention benefits remain unverified.

## Abstract

The signed-memory identity identifies the exact quantity computed by the residual-memory monitor implemented in the Einstein–Feynman–Maxwell–Wright (EFMW) investigation: an exponentially weighted moving average of signed residuals, followed by an absolute value for warning generation. This is a mathematical discovery within the EFMW investigation, previously documented in its November 2026 research record. It establishes equivalence of computations, not historical priority for exponential smoothing or evidence that human minds implement the filter. We give the finite-history identity with arbitrary initialization, prove an exact cancellation formula, characterize the information lost by a terminal signed state, and state the resulting limit on model discrimination. We retain the boundary supplied by Garret Sutherland’s external review: the frozen EXP-003 result was reproduced, while an exploratory variance fault reversed the actionable-warning ranking. Finally, we separate directional error memory from recursive evaluation of confidence and specify tests capable of rejecting each proposed cognitive transfer. No benchmark is rerun, retuned, or revised in this paper.

**Keywords:** signed residuals; exponentially weighted moving average; cancellation; metacognition; identifiability; self-correction.

## 1. The discovery and its scope

A recursive computation can acquire a revealing closed form. In the EFMW investigation, that form showed that a monitor described in terms of coherence retains a decaying imbalance between positive and negative prediction errors. This identifies what the implementation does for every admissible input, rather than only for the traces on which it was first tested.

The discovery is therefore substantive and bounded. It connects implementation, mathematical meaning, and appropriate controls. Exponentially weighted process monitoring has an established history, including Roberts’s geometric moving-average charts [1]. Identifying the EFMW implementation with that class does not establish priority for the class itself. The November 2 monograph and November 6 signed-memory note document the EFMW identity; the companion *When Errors Agree* develops its directional-coherence interpretation [2–4]. The present paper consolidates those results and develops their information-loss and model-comparison consequences.

Three claims must remain separate:

| Claim | Basis | Scope |
|---|---|---|
| The specified update is a signed EWMA | Algebra and inspection of the implemented recurrence | Exact computational identity |
| A particular detector gives useful warnings | Frozen protocol, generator, thresholds, and outcomes | Conditional empirical performance |
| Humans use this memory or benefit from recursive confidence checking | Requires behavioral evidence and competing-model tests | Prospective cognitive hypothesis |

A proof of the first claim cannot supply the observations required by the other two.

## 2. Finite-history identity

Let $r_t\in\mathbb R$ be observed minus predicted value, $m_0\in\mathbb R$ an initial state, and $0\leq\lambda<1$ a fixed decay. Define

$$
m_t=\lambda m_{t-1}+(1-\lambda)r_t,\qquad C_t=|m_t|.
$$

**Proposition 1.** For every integer $t\geq1$,

$$
m_t=\lambda^t m_0+(1-\lambda)\sum_{j=1}^{t}\lambda^{t-j}r_j.
$$

**Proof.** At $t=1$, this is the definition. Assume the expression holds at $t-1$. Multiplying it by $\lambda$ advances every old exponent by one; adding $(1-\lambda)r_t$ supplies the newest term. This yields the displayed formula. ∎

For zero initialization, put $w_{tj}=(1-\lambda)\lambda^{t-j}$. Then $m_t=\sum_jw_{tj}r_j$. The weights sum to $1-\lambda^t$. Thus the startup state is not the finite-history weighted mean normalized by the sum of observed weights. For $t\geq1$, that normalized mean would be $m_t/(1-\lambda^t)$ when $m_0=0$. Substituting it changes the detector unless its downstream rules are transformed consistently.

The frozen EXP-003 source initializes array element zero to zero and consumes residuals from index one. Its candidate update uses decay 0.97; its baseline smooths absolute residuals at decay 0.90 [5]. Indexing and initialization are part of the equivalence, not incidental implementation choices.

**Corollary 1: matched detectors.** A signed EWMA supplied with the same residual sequence, initialization, decay, and score transformation has the same mathematical scores. With identical thresholds, warmup, strictness of comparison, and sustained-alert rule, it has identical alerts.

Floating-point implementations can differ through rounding and operation order. Mathematical equivalence does not promise bitwise agreement between arbitrary numerical evaluations, especially at threshold boundaries.

## 3. Exactly what cancels

Assume zero initialization and use the same nonnegative weights throughout. Define

$$
P_t=\sum_jw_{tj}\max(r_j,0),\qquad
N_t=\sum_jw_{tj}\max(-r_j,0),\qquad
B_t=\sum_jw_{tj}|r_j|.
$$

Then

$$
m_t=P_t-N_t,\qquad B_t=P_t+N_t.
$$

**Proposition 2.**

$$
B_t-C_t=2\min(P_t,N_t).
$$

**Proof.** If $P_t\geq N_t$, subtracting $P_t-N_t$ from $P_t+N_t$ gives $2N_t$. Interchanging the roles gives $2P_t$ in the other case. ∎

Consequently $0\leq C_t\leq B_t$. Each unit of weighted error on the smaller side cancels one unit on the larger side, removing two units from the unsigned total.

For $B_t>0$, the directional-coherence fraction

$$
R_t=\frac{|m_t|}{B_t}
=1-\frac{2\min(P_t,N_t)}{P_t+N_t}
$$

lies in $[0,1]$. At zero it indicates balanced opposing contributions; at one it indicates exclusively one-sided nonzero contributions. If $B_t=0$, the fraction is undefined. Absence of error and exact cancellation must not receive the same interpretation.

This coherence is agreement in error direction. Repeated overestimation can have $R_t=1$ while every observation is wrong. Moreover, one nonzero residual followed by zeros preserves $R_t=1$ at each finite later step, although the residual magnitude decays. A large ratio therefore establishes neither accuracy nor a substantial current disturbance.

The formula requires matched weights. Dividing the published EXP-003 candidate by its published baseline does not compute $R_t$, because their decays differ. After a unit impulse and $k$ zeros, that quotient is

$$
0.3(0.97/0.90)^k,
$$

which can exceed one. This is a mismatch of memory weights, not a violation of the cancellation theorem.

## 4. Information retained and information lost

At $\lambda=1/2$, the following exact examples distinguish a net error from the history producing it:

| Residual history, oldest first | $m_3$ | $B_3$ | $R_3$ |
|---|---:|---:|---:|
| $0,0,0$ | $0$ | $0$ | Undefined |
| $0,0,1$ | $1/2$ | $1/2$ | $1$ |
| $2,-1,1$ | $1/2$ | $1$ | $1/2$ |
| $2,-1,0$ | $0$ | $1/2$ | $0$ |

The second and third rows have the same last residual and signed state but different total error. The first and fourth have the same terminal warning score despite different histories.

More generally, for $0<\lambda<1$ and fixed $t\geq2$, the map from the residual vector to $m_t$, with initialization fixed, has a nonzero one-row linear part. Its nullspace has dimension $t-1$. Any perturbation $\delta$ satisfying

$$
\sum_{j=1}^{t}\lambda^{t-j}\delta_j=0
$$

leaves the terminal state unchanged. For instance, adding $a$ to the penultimate residual and $-\lambda a$ to the last residual changes neither $m_t$ nor $C_t$. This is exact non-identifiability from a terminal state.

The qualification “terminal” matters. If every signed state is retained and $\lambda$ is known, then

$$
r_t=\frac{m_t-\lambda m_{t-1}}{1-\lambda}.
$$

Thus the full signed trajectory permits residual recovery in exact arithmetic. The scalar endpoint compresses the history; the recurrence itself does not imply that an archived trajectory has destroyed all information. Keeping only magnitudes loses sign information: a complete sign reversal of the residual sequence leaves the score sequence unchanged under zero initialization.

Keeping both $m_t$ and $B_t$ recovers the positive and negative totals,

$$
P_t=(B_t+m_t)/2,\qquad N_t=(B_t-m_t)/2,
$$

but still does not generally reconstruct their temporal order. Neither $B_t$ nor $R_t$ is a calibrated estimate of predictive uncertainty without further assumptions.

## 5. Known limitations and external review

**Read the boundary with the result:** Garret Sutherland’s public external audit reproduces the frozen comparison and reports an exploratory reversal under another fault [6]. It is an external reproduction and stress test, not journal peer review.

Sutherland ran the frozen EXP-003 code and reproduced the **+41.5-timestep median paired warning-lead gain**. His four-arm comparison separated retention of residual direction from memory length. The published comparison changes both; it cannot isolate an advantage unique to a distinct EFMW computation over a matched signed EWMA.

| Setting | EFMW signed memory, decay .97 | Absolute-error baseline, decay .90 |
|---|---:|---:|
| Frozen mean-drift benchmark | 77/80 actionable warnings | 65/80 actionable warnings |
| Sutherland’s exploratory variance fault | **41/80** actionable warnings | **77/80** actionable warnings |

The reproduced result is conditional on the published memory lengths, calibrated thresholds, fault construction, and warning criterion. Under the exploratory variance fault and the same actionable-warning metric, the ranking reverses. That fault removes the additive bias and sinusoid and increases zero-mean process noise, while retaining the degradation-related autoregressive-coefficient change. It is therefore not a pure intervention on variance alone.

The identity explains how opposing residuals can cancel while their magnitudes increase. It does not, by itself, quantify how much of the observed reversal each simulator feature caused. The audit’s failure classifications and threshold policy remain part of that empirical explanation.

This does not overturn the original result; it localises it. The reproduced gain remains the result of the frozen benchmark. The exploratory reversal establishes a boundary on extending that result to a different fault. Neither result establishes universal superiority of either monitor.

All figures here are attributed to the archived record. No source experiment, calibration, threshold, seed, or reported result has been changed or rerun.

## 6. Two meanings of recursion in cognition

The November 6 paper explicitly distinguishes carrying a past filter state into a new update from making an earlier judgment the object of another judgment [3, §4]. The signed-memory identity formalizes the first. It does not establish the second.

A recent illustration makes the distinction experimentally important. Mason and colleagues’ peer-reviewed accepted manuscript, published December 3, reports a crossover study with 20 nursing students contributing data and 17 completing all components [7]. Event-structured video reflection improved alignment between self-ratings and instructor ratings at immediate and later assessments. Yet the study detected no additional memory benefit ($p=.610$) or subsequent simulation-performance benefit ($p=.534$). Its small sample, uncontrolled viewing time, and combined intervention limit mechanistic attribution. These nulls are not equivalence tests.

The authors interpret their intervention as supporting calibration and confidence. For EFMW, the relevant inference is narrower: improved self-assessment cannot substitute for a measured increase in successful correction. This study does not directly test the EFMW confidence-basis prompt.

### 6.1 Test of directional memory

The existing proposal [3, §5A] compares persistent and alternating instrument-error histories matched in magnitude, length, final error, and probe. Its measurable prediction is a larger compensating adjustment after persistent errors.

Competing accounts include an unweighted signed average, a last-error rule, Bayesian bias estimation, and an ordinary signed EWMA. Irregular histories can distinguish several of these accounts on held-out trials. A matched signed EWMA cannot be distinguished from the EFMW recurrence: it is the same predictor.

A precise negligible or reversed adjustment contrast would count against the proposed directional transfer. A successful contrast would not alone identify exponential weights, recursive introspection, or monitoring of self-generated mistakes.

### 6.2 Test of confidence-basis checking

The existing proposal [3, §5B] randomizes participants, after common learning and retrieval, to equal-time evidence review or checking what made them confident and whether that cue deserves weight. Both groups receive the same information and may revise once.

Its joint prediction is more wrong-to-right repairs without a practically important excess of right-to-wrong revisions. Ordinary retrieval, additional evidence processing, and effort are competing accounts. Preregister the minimum worthwhile repair gain and maximum acceptable harm rate. A confidence interval excluding the minimum gain counts against the added-benefit claim; excess harmful revision beyond tolerance defeats the joint prediction.

**Extension proposed in this paper, not an observed finding:** Hold video exposure, event segmentation, time, incentives, and available evidence constant while varying only confidence-basis checking versus ordinary evidence checking. Predict an incremental repair benefit if checking the basis of confidence contributes beyond those controls. Measure delayed performance separately. Changes in calibration alone do not satisfy this prediction.

## 7. What the identity contributes

The signed-memory identity gives the investigation a precise object: exponentially weighted directional imbalance. It determines the correct matched baseline, exposes cancellation exactly, and shows which histories a terminal state cannot distinguish. These are mathematical consequences of the implementation.

Its cognitive contribution is a disciplined experimental question. Do people retain error direction with these weights, and does evaluating the basis of confidence improve correction beyond matched evidence review? The questions require different measurements and can fail independently. The identity has answered what the monitor computes. Human use, practical advantage, and historical priority require their own evidence.

## References and primary records

1. Roberts, S. W. (1959). *Control Chart Tests Based on Geometric Moving Averages*. Technometrics. https://doi.org/10.1080/00401706.1959.10489860
2. Wright, M. C. (2026, November 2). [EFMW dissertation: recursive coherence, evidence and bounded verification](EFMW-Dissertation-Recursive-Coherence-Evidence-Bounded-Verification-2026-11-02.md), §§3.1–3.4.
3. Wright, M. C. (2026, November 6). [The Signed-Memory Identity and Human Self-Correction](The-Signed-Memory-Identity-and-Human-Self-Correction-2026-11-06.md).
4. Wright, M. C. (2026, November 6). [When Errors Agree: Directional Coherence in EFMW Residual Memory](When-Errors-Agree-Directional-Coherence-in-EFMW-Residual-Memory-2026-11-06.md).
5. [Frozen EXP-003 monitor implementation](https://github.com/enuminous/EFMW-EXP-001/blob/4d35d5b461cc3663d96152f0665b2f8683bf82ae/EXP-003/monitors.py).
6. Sutherland, G. (2026, October 28). [Original audit package, code, data and logs](https://github.com/enuminous/EFMW-EXP-001/tree/4d35d5b461cc3663d96152f0665b2f8683bf82ae/EXP-003/audits/2026-10-28-garret). The archive README distinguishes Sutherland’s attachments from the repository’s subsequent verification commentary.
7. Mason, M. L., Jessee, M. A., McNelis, A., and Levin, D. T. (2026, December 3). *Event-structured self-reflection after simulation debriefing improves metacognitive calibration and confidence in nursing students*. Advances in Simulation. Peer-reviewed accepted manuscript. https://doi.org/10.1186/s41077-026-00514-y

**Publication note:** This paper extends and cross-links the existing November papers. It reports no new human data, no new benchmark execution, and no claim to have invented exponential averaging. Its proofs concern the stated scalar recurrence, not equivalence among the wider EFMW framework’s historical equations.
