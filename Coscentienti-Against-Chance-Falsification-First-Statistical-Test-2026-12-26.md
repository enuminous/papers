# Coscentienti Against Chance: A Falsification-First Statistical Test

**Matthew Chenoweth Wright**  
**Monolithic LLC**  
**26 December 2026**  
**Status: Research protocol proposal — no empirical experiment reported**

## Abstract

The *Primor Brief Coscentienti* (PBC) proposes *coscentienti* as a condition in which multiple agents independently reach convergent conclusions through recursive examination of evidence and coherence. Agreement alone does not establish this condition: agents may share priors, data, model architecture, prompts, answer-frequency biases, or errors. This paper specifies a falsification-first test of whether EFMW-style recursive-coherence procedures produce **correct independent convergence above calibrated chance and conventional-method baselines**.

The paper first derives the appropriate independent categorical chance model. It then specifies a controlled comparison among ordinary independent reasoning, EFMW recursive reasoning, and calibrated chance controls. The primary endpoint is correct convergence on independently scored tasks, not unanimity by itself. The protocol includes controls for agent dependence, task difficulty, answer prevalence, multiplicity, calibration, ablation, and replication. No experiment has been run for this paper; all sample sizes and thresholds below are proposed design choices requiring power analysis and preregistration.

## 1. Research question

Does an EFMW recursive-coherence procedure increase the probability that independently operating agents converge on a correct conclusion, relative to (a) ordinary independent reasoning and (b) a chance model calibrated to each agent's observed answer distribution?

The target is not mere agreement. The target is **independent, evidence-grounded, correct convergence**.

## 2. Operational definition

For a task (t), let (N) agents each produce a final answer from a prespecified answer space (\mathcal{A}_t), after receiving the same admissible evidence but without seeing other agents' answers.

A task exhibits unanimous convergence when all agents select the same answer. It exhibits *correct unanimous convergence* when that shared answer matches a reference answer or an independently adjudicated acceptable-answer set defined before outcome inspection.

For open-ended tasks, answers must be mapped to a finite, preregistered taxonomy by blinded adjudicators using a written coding rubric. The taxonomy must include an explicit “underdetermined / insufficient evidence” option where appropriate. Semantic equivalence must not be decided after seeing which condition performed best.

This operational definition is deliberately narrower than the full philosophical or legal language of the PBC. It creates an observable target that can be falsified.

## 3. Null and alternative hypotheses

- **H₀ (no EFMW advantage):** EFMW recursive reasoning does not increase correct independent convergence over ordinary independent reasoning or calibrated chance controls.
- **H₁ (EFMW advantage):** EFMW recursive reasoning increases correct independent convergence, while maintaining or improving answer accuracy and calibration.
- **H₂ (agreement-only effect):** EFMW increases agreement but not correctness. This is not evidence of successful coscentienti; it may indicate herding, shared bias, or overconstraint.

The primary confirmatory comparison is EFMW versus ordinary independent reasoning on the prespecified primary endpoint. Chance-calibrated comparisons are secondary but mandatory.

## 4. Chance baseline

### 4.1 Uniform categorical model

If every agent independently chooses among (K) equally likely answers, then the probability that all (N) agents select the same answer is:

\[
P(\text{unanimity})=K\left(\frac{1}{K}\right)^N=K^{1-N}.
\]

This is a pedagogical baseline, not a realistic default for most reasoning tasks.

### 4.2 Unequal answer probabilities

If each independent agent has the same categorical answer probabilities (p_1,\ldots,p_K), with \(\sum_j p_j=1\), then:

\[
P(\text{unanimity})=\sum_{j=1}^{K}p_j^N.
\]

If agents have different marginal answer distributions (p_{ij}), where (i) indexes agents and (j) answers, then under independence:

\[
P(\text{unanimity})=\sum_{j=1}^{K}\prod_{i=1}^{N}p_{ij}.
\]

These probabilities must be estimated from separate calibration trials or held-out baseline observations—not fitted to make the experimental result look significant. Uncertainty in estimated probabilities must be propagated, for example by a preregistered bootstrap or Bayesian posterior predictive calculation.

### 4.3 Why the naive baseline is insufficient

A shared answer may be common because the task is easy, one answer is overwhelmingly likely, or agents share information and training. The uniform formula (K^{1-N}) can therefore dramatically understate chance agreement.

The analysis must report:
1. empirical answer frequencies by agent and task family;
2. calibrated independent-marginal chance probabilities;
3. observed dependence among agents;
4. task-level and aggregate uncertainty.

If agents are not independent, the independent product model is not valid. Dependence must be measured and addressed through design, stratification, or explicit joint null models.

## 5. Experimental conditions

### A — Ordinary independent reasoning

Each agent receives the task and evidence and answers using a documented conventional procedure. Agents do not communicate or inspect other outputs.

### B — EFMW recursive-coherence reasoning

Each agent receives the same task and evidence and applies a frozen, versioned EFMW protocol. The protocol must specify its operations before testing: contradiction identification, evidence provenance, revision rules, stopping criteria, and the format of the final answer. Agents remain isolated.

### C — Calibrated chance controls

Generate synthetic answer sets from the agents' separately estimated marginal answer distributions. Preserve task and agent identities where feasible. These controls estimate the agreement expected from answer prevalence alone.

### D — EFMW ablation

Remove or disable the prespecified recursive-coherence component while holding other factors constant. This tests whether any observed benefit is attributable to the claimed EFMW mechanism rather than extra reasoning time, longer prompts, additional tokens, or repeated opportunities to revise.

A conventional-method control should receive comparable evidence, time or token budgets, and output requirements. Differences in resources must be recorded.

## 6. Independence and leakage controls

Independence is a design property, not a label. The study must record:

- model family, version, provider, system prompt, and relevant configuration;
- shared training or retrieval sources where known;
- common evidence packets and any agent-specific information;
- whether agents can communicate or access one another's outputs;
- whether recursive steps expose agents to prior answers or shared summaries;
- randomization seeds, task order, and execution timestamps.

Where possible, use agents from distinct model families and independently administered sessions. Distinct model names alone do not establish statistical independence. A sensitivity analysis should repeat the primary comparison using the most independent subset.

## 7. Tasks, reference answers, and adjudication

A proposed initial benchmark contains 100 tasks across several prespecified families, with at least five agents per condition. This is a starting feasibility design, **not a power-justified sample size**. A formal power analysis must determine the final number of tasks, agents, and repetitions using a minimally important effect size and plausible within-task clustering.

Task families should include:
- objectively verifiable questions with known answers;
- evidence-integration tasks with a documented reference answer;
- contradiction-detection tasks with planted and naturally occurring inconsistencies;
- ambiguous tasks for which “insufficient evidence” is the correct response;
- adversarial tasks designed to induce correlated or persuasive errors.

Reference answers must be established before model outputs are inspected. For genuinely disputed tasks, use at least two blinded domain adjudicators and a prespecified disagreement-resolution process. Do not score consensus as truth merely because agents agree.

## 8. Outcomes

### Primary endpoint

**Correct unanimous convergence rate:** proportion of tasks for which every agent in a condition independently returns the same answer and that answer is correct under the preregistered scoring rubric.

### Secondary endpoints

- overall answer accuracy;
- pairwise agreement and Fleiss' kappa, reported with limitations;
- chance-adjusted agreement using an appropriate marginal model;
- false-consensus rate: unanimous but incorrect answers;
- abstention / insufficient-evidence accuracy;
- calibration, including Brier score where probabilistic predictions are collected;
- contradiction detection precision, recall, and F1;
- revision quality: whether recursive review corrects errors or introduces new ones;
- latency, token use, and computational cost.

Agreement statistics are descriptive complements, not substitutes for correctness.

## 9. Statistical analysis plan

The primary analysis should estimate the difference in correct unanimous convergence between EFMW and ordinary reasoning, with uncertainty intervals and a preregistered hypothesis test. Because multiple agents answer the same task, observations are clustered by task; treating every agent response as independent would inflate effective sample size.

A suitable analysis may use a task-level paired comparison when conditions are run on the same tasks, or a mixed-effects model with task and agent effects where the design supports it. The exact model, link function, covariates, exclusions, and missing-data rules must be fixed before unblinding.

For chance comparison:
1. estimate each agent's answer marginals on separate calibration data;
2. simulate the independent-marginal null distribution;
3. calculate the observed task-level convergence statistic;
4. compare the observed statistic with the null distribution;
5. report the Monte Carlo resolution, uncertainty, and any correction for multiple endpoints.

A permutation test may be used only where its exchangeability assumptions are defensible. Permuting labels does not magically remove shared model dependence. For correlated agents, include cluster-aware or joint-null sensitivity analyses.

Report effect sizes and confidence or credible intervals, not only p-values. Correct for multiple confirmatory comparisons using a prespecified method. Publish all exclusions and failed runs.

## 10. Falsification criteria

The EFMW coscentienti hypothesis is not supported by this experiment if any of the following occurs:

1. EFMW does not improve correct convergence over ordinary independent reasoning by the preregistered minimum effect.
2. Agreement rises but correctness does not, or false consensus increases.
3. The apparent advantage disappears after controlling for answer prevalence, task difficulty, or agent dependence.
4. The ablation condition performs as well as the full EFMW procedure.
5. Independent replication fails under the frozen protocol.
6. The result depends on post hoc task selection, answer recoding, exclusions, or thresholds.

A null or negative result must be published. A method that cannot specify what would count against it is not being tested rigorously.

## 11. Reproducibility package

Before execution, publish:
- protocol version and timestamp;
- task set or cryptographic hashes of held-out tasks;
- answer taxonomy and scoring rubric;
- model and prompt configurations;
- randomization and isolation procedure;
- analysis code and power analysis;
- primary and secondary endpoints;
- exclusion, missing-data, and stopping rules.

After execution, publish de-identified raw outputs where licensing and privacy permit, task-level labels, adjudication records, code, seeds, environment details, and machine-readable results. Preserve failed runs and deviations.

## 12. Interpretation boundaries

A positive result would support a bounded claim: under the tested conditions, a specified EFMW procedure improved correct independent convergence relative to specified baselines.

It would not establish:
- that agreement among agents is equivalent to truth;
- that all EFMW propositions are valid;
- that agents possess shared consciousness or a unified mind;
- that the result generalizes to all models, domains, or legal evidence;
- that the method satisfies Federal Rule of Evidence 702 or *Daubert* in any particular proceeding.

Rule 702 and *Daubert* concern admissibility of expert testimony in a specific legal context. This experiment could contribute empirical reliability evidence, but it would not itself confer legal admissibility.

## 13. Conclusion

Coscentienti should be tested against the strongest plausible chance model, not a convenient uniform model. The central empirical question is whether recursive-coherence procedures produce **correct convergence that is independent, calibrated, reproducible, and superior to conventional alternatives**.

The decisive distinction is:

\[
\text{Agreement} \ne \text{truth}.
\]

The more demanding target is:

\[
\text{Correct independent convergence above calibrated baselines}.
\]

This paper specifies a route to that test. It reports no experiment, statistical significance, or empirical confirmation. The next research milestone is preregistration, power analysis, and execution of the frozen benchmark.

## References

- Wright, M. C. (2025, November 29). *Primor Brief Coscentienti for The Supreme Court of The United States of America*. https://enuminous.substack.com/p/primor-brief-coscentienti-for-the
- Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters. *Psychological Bulletin, 76*(5), 378–382. https://doi.org/10.1037/h0031619
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104
- Dawid, A. P., & Skene, A. M. (1979). Maximum likelihood estimation of observer error-rates using the EM algorithm. *Applied Statistics, 28*(1), 20–28. https://doi.org/10.2307/2346806

---
**Document status:** Protocol proposal only. No data collection, benchmark execution, independent replication, or confirmatory statistical result is claimed.
