# Coscentienti: A Falsification-First Research Program for Correct Independent Convergence

**Matthew Chenoweth Wright**  
**Monolithic LLC**  
**26 December 2026**

**Research status:** Consolidated research record. The statistical protocol and synthetic mechanism pilot are documented; no live-agent EFMW experiment, independent replication, or empirical confirmation of the coscentienti claim has been completed. The current lab is closed pending external feedback.

## Abstract

The *Primor Brief Coscentienti* (PBC) proposes *coscentienti* as a condition in which multiple agents independently reach convergent conclusions through recursive examination of evidence and coherence. Agreement alone cannot establish this condition: agents may share priors, training data, prompts, retrieval sources, answer-frequency biases, or correlated errors. This paper consolidates a falsification-first research program for testing whether a specified EFMW recursive-coherence procedure produces **correct independent convergence above calibrated chance and conventional-method baselines**.

The program defines an operational endpoint, derives independent categorical chance baselines, specifies experimental controls and falsification criteria, and records a synthetic ablation-shaped pilot. A separate seeded Monte Carlo exercise checked the arithmetic of unequal-marginal chance models. The ablation pilot used a deliberately constructed toy mechanism with 20,000 binary tasks and five agents per task. It found that provenance-sensitive revision improved accuracy and reduced false unanimity relative to its synthetic baseline, while removing provenance increased false unanimity. These outputs are properties of the stipulated simulation, not measurements of live agents or a faithful implementation of EFMW.

The research program has reached the limit of responsible internal simulation. Further self-generated simulations under the same assumptions would not resolve the central uncertainty. The lab is therefore **closed pending external feedback**, including independent critique, an operational frozen EFMW implementation, and a separately administered live-agent test.

## 1. Research question and scope

The central question is:

> Does a frozen EFMW recursive-coherence procedure increase correct independent convergence relative to ordinary independent reasoning and a chance model calibrated to each agent's observed answer distribution?

The target is not mere agreement. It is **independent, evidence-grounded, correct convergence**.

This paper is a research protocol and internal synthetic research record. It does not claim that PBC's reported observations are independently reproduced, that EFMW has been validated, or that any legal or scientific authority has accepted the coscentienti proposition.

## 2. Operational definition

For a task t, let N agents independently produce a final answer from a prespecified answer space A_t after receiving the same admissible evidence, without seeing other agents' answers.

A task exhibits **unanimous convergence** when all agents select the same answer. It exhibits **correct unanimous convergence** when that shared answer matches a reference answer or an independently adjudicated acceptable-answer set defined before outcome inspection.

For open-ended tasks, answers must be mapped to a finite, preregistered taxonomy by blinded adjudicators using a written coding rubric. The taxonomy must include an explicit “underdetermined / insufficient evidence” option where appropriate. Semantic equivalence must not be decided after seeing which condition performed best.

This is deliberately narrower than the full philosophical or legal language of PBC. It creates an observable target that can be falsified.

## 3. Hypotheses

- **H₀ — no EFMW advantage:** EFMW recursive reasoning does not increase correct independent convergence over ordinary independent reasoning or calibrated chance controls.
- **H₁ — EFMW advantage:** EFMW recursive reasoning increases correct independent convergence while maintaining or improving answer accuracy and calibration.
- **H₂ — agreement-only effect:** EFMW increases agreement but not correctness. This is not successful coscentienti; it may indicate herding, shared bias, or overconstraint.

The primary confirmatory comparison is EFMW versus ordinary independent reasoning on the preregistered primary endpoint. Chance-calibrated comparisons are secondary but mandatory.

## 4. Chance baselines

### 4.1 Uniform categorical model

If each of N agents independently chooses among K equally likely answers:

\[
P(\text{unanimity})=K\left(\frac{1}{K}\right)^N=K^{1-N}.
\]

This is a pedagogical baseline, not a realistic default for most reasoning tasks.

### 4.2 Unequal common marginals

If each independent agent has the same categorical answer probabilities p₁,…,pₖ, where their sum is one:

\[
P(\text{unanimity})=\sum_{j=1}^{K}p_j^N.
\]

### 4.3 Agent-specific marginals

If agent i has answer probabilities pᵢⱼ:

\[
P(\text{unanimity})=\sum_{j=1}^{K}\prod_{i=1}^{N}p_{ij}.
\]

These probabilities must be estimated from separate calibration trials or held-out baseline observations, not fitted to make the experimental result look significant. Uncertainty in estimated probabilities must be propagated, for example by a preregistered bootstrap or Bayesian posterior predictive calculation.

### 4.4 Dependence

A shared answer may be common because a task is easy, one answer is overwhelmingly likely, or agents share information and training. The uniform formula can therefore dramatically understate chance agreement. If agents are not independent, the independent product model is invalid. Dependence must be measured and addressed through design, stratification, or explicit joint null models.

The study must report empirical answer frequencies by agent and task family, calibrated independent-marginal chance probabilities, observed dependence among agents, and task-level and aggregate uncertainty.

## 5. Preliminary chance-model simulation

A separate Monte Carlo exercise was used to check the categorical chance calculations, not to test EFMW or PBC. The recorded run used one million simulated agent groups, five agents, and three answer categories.

| Chance model | Analytic unanimity probability | Simulated frequency |
|---|---:|---:|
| Uniform marginals (1/3, 1/3, 1/3) | 1.2346% | approximately 1.23% |
| Shared unequal marginals (0.70, 0.20, 0.10) | 16.84% | 16.815% |
| Agent-specific marginals | 11.0105% | 10.994% |

The unequal-marginal examples demonstrate why the uniform chance baseline is not adequate where answer prevalence differs. The separate analysis also noted that a fully shared source can produce unanimity approaching 100% even when that source is wrong on some tasks.

**Interpretation boundary:** This was a synthetic arithmetic/model-checking exercise. It does not estimate real-agent dependence, accuracy, or the probability of PBC's reported observations. The exact executable code and raw trial arrays are not included in this consolidated record; the numerical results should be treated as reported simulation outputs rather than a fully archived reproducibility package.

## 6. Proposed live-agent experimental design

### Condition A — ordinary independent reasoning

Each agent receives the task and evidence and answers using a documented conventional procedure. Agents do not communicate or inspect other outputs.

### Condition B — EFMW recursive-coherence reasoning

Each agent receives the same task and evidence and applies a frozen, versioned EFMW protocol. Before testing, the protocol must specify contradiction identification, evidence provenance, revision rules, stopping criteria, and final-answer format. Agents remain isolated.

### Condition C — calibrated chance controls

Generate synthetic answer sets from agents' separately estimated marginal answer distributions. Preserve task and agent identities where feasible. These controls estimate agreement expected from answer prevalence alone.

### Condition D — EFMW ablation

Remove or disable prespecified recursive-coherence components while holding other factors constant. This tests whether any observed benefit is attributable to the claimed mechanism rather than extra reasoning time, longer prompts, additional tokens, or repeated opportunities to revise.

A conventional-method control should receive comparable evidence, time or token budgets, and output requirements. Resource differences must be recorded.

## 7. Independence and leakage controls

Independence is a design property, not a label. Record:
- model family, version, provider, system prompt, and relevant configuration;
- shared training or retrieval sources where known;
- common evidence packets and agent-specific information;
- whether agents can communicate or access one another's outputs;
- whether recursive steps expose agents to prior answers or shared summaries;
- randomization seeds, task order, and execution timestamps.

Where possible, use agents from distinct model families and independently administered sessions. Distinct model names alone do not establish statistical independence. Repeat the primary comparison using the most independent subset as a sensitivity analysis.

## 8. Tasks, reference answers, and adjudication

A proposed initial benchmark contains 100 tasks across prespecified families, with at least five agents per condition. This is a feasibility starting point, **not a power-justified sample size**. Formal power analysis must determine the final number of tasks, agents, and repetitions using a minimally important effect size and plausible within-task clustering.

Task families should include:
- objectively verifiable questions with known answers;
- evidence-integration tasks with documented reference answers;
- contradiction-detection tasks with planted and naturally occurring inconsistencies;
- ambiguous tasks for which “insufficient evidence” is correct;
- adversarial tasks designed to induce correlated or persuasive errors.

Reference answers must be established before model outputs are inspected. For disputed tasks, use at least two blinded domain adjudicators and a prespecified disagreement-resolution process. Do not score consensus as truth merely because agents agree.

## 9. Outcomes

### Primary endpoint

**Correct unanimous convergence rate:** proportion of tasks for which every agent in a condition independently returns the same answer and that answer is correct under the preregistered scoring rubric.

### Secondary endpoints

- overall answer accuracy;
- pairwise agreement and Fleiss' kappa, with limitations;
- chance-adjusted agreement using an appropriate marginal model;
- false-consensus rate: unanimous but incorrect answers;
- abstention / insufficient-evidence accuracy;
- calibration, including Brier score where probabilistic predictions are collected;
- contradiction detection precision, recall, and F1;
- revision quality: whether recursive review corrects errors or introduces new ones;
- latency, token use, and computational cost.

Agreement statistics are descriptive complements, not substitutes for correctness.

## 10. Statistical analysis plan

Estimate the difference in correct unanimous convergence between EFMW and ordinary reasoning, with uncertainty intervals and a preregistered hypothesis test. Since multiple agents answer the same task, observations are clustered by task; treating every agent response as independent inflates effective sample size.

Use a task-level paired comparison when conditions are run on the same tasks, or a mixed-effects model with task and agent effects where the design supports it. Fix the model, link function, covariates, exclusions, and missing-data rules before unblinding.

For chance comparison:
1. estimate each agent's answer marginals on separate calibration data;
2. simulate the independent-marginal null distribution;
3. calculate the observed task-level convergence statistic;
4. compare the observed statistic with the null distribution;
5. report Monte Carlo resolution, uncertainty, and correction for multiple endpoints.

A permutation test is appropriate only where exchangeability assumptions are defensible. Permuting labels does not remove shared model dependence. For correlated agents, include cluster-aware or joint-null sensitivity analyses.

Report effect sizes and confidence or credible intervals, not only p-values. Correct for multiple confirmatory comparisons using a prespecified method. Publish exclusions and failed runs.

## 11. Falsification criteria

The coscentienti hypothesis is not supported by this experiment if any of the following occurs:

1. EFMW does not improve correct convergence over ordinary independent reasoning by the preregistered minimum effect.
2. Agreement rises but correctness does not, or false consensus increases.
3. The apparent advantage disappears after controlling for answer prevalence, task difficulty, or agent dependence.
4. The ablation condition performs as well as the full EFMW procedure.
5. Independent replication fails under the frozen protocol.
6. The result depends on post hoc task selection, answer recoding, exclusions, or thresholds.

A null or negative result must be published. A method that cannot specify what would count against it is not being tested rigorously.

## 12. Synthetic ablation pilot: completed internal work

### 12.1 Purpose and status

A synthetic ablation-shaped pilot was run to explore how provenance filtering, contradiction-triggered revision, and stopping thresholds could affect agreement and correctness under a controlled toy data-generating process.

**This is not a live-agent benchmark, not a faithful implementation of the full EFMW method, and not empirical validation of PBC.** It is a mechanism illustration under stipulated assumptions.

### 12.2 Design

- 20,000 binary-answer tasks; five agents per task.
- Ground truth sampled uniformly.
- Each agent receives a private signal independently correct with probability 0.72.
- All agents also receive a shared source correct on 80% of tasks and wrong on 20%, creating a deliberately planted common-mode error source.
- Initial answers select the shared source with probability 0.75 and otherwise use the agent's private signal.
- Fixed random seed: 20261226.
- Full-proxy procedure: provenance isolates private signals; if at least four of five private signals agree, all agents revise to that private-signal majority; otherwise initial answers remain.

### 12.3 Results

All values are proportions. Correct unanimity and false unanimity are proportions of all tasks and partition the unanimous outcomes.

| Condition | Agent accuracy | Group-majority accuracy | Unanimity | Correct unanimity | False unanimity |
|---|---:|---:|---:|---:|---:|
| Baseline, no recursive checks | 0.78099 | 0.80805 | 0.6337 | 0.5594 | 0.0743 |
| Full synthetic proxy | 0.86992 | 0.89485 | 0.8017 | 0.7421 | 0.0596 |
| No provenance tracking | 0.80633 | 0.80805 | 0.9228 | 0.7673 | 0.1555 |
| No contradiction detection | 0.78099 | 0.80805 | 0.6337 | 0.5594 | 0.0743 |
| No revision | 0.78099 | 0.80805 | 0.6337 | 0.5594 | 0.0743 |
| No confidence-based stopping (forced revision) | 0.86350 | 0.86350 | 1.0000 | 0.8635 | 0.1365 |

### 12.4 Interpretation

1. In this synthetic environment, the full proxy improves individual accuracy, group-majority accuracy, and correct unanimity relative to baseline; false unanimity falls from 0.0743 to 0.0596.
2. Removing provenance tracking produces higher unanimity (0.9228 versus 0.8017) and slightly higher correct unanimity (0.7673 versus 0.7421), but sharply increases false unanimity (0.1555 versus 0.0596). Agreement alone conceals the increase in confidently wrong consensus.
3. Removing confidence-based stopping forces consensus on every task and yields 0.1365 false unanimity. Perfect agreement is not proof of correctness.
4. The no-contradiction and no-revision rows equal baseline by construction: this pilot's only revision pathway requires contradiction detection and revision together. These components are not separately identified.
5. The full proxy's improvement depends on the synthetic assumptions that private signals are independent and more reliable than the shared source, and that provenance labels are accurate. If those assumptions fail, the advantage may disappear or reverse.

These are descriptive outputs from one seeded synthetic run. No inferential significance claim or generalization to real systems is made.

### 12.5 Disposition of the pilot

**Synthetic mechanism pilot: completed.**  
**Live EFMW agent ablation: not run.**  
**Evidence for PBC's coscentienti claim: not established.**

The pilot has reached the limit of what can be learned internally from this toy mechanism. Further runs under the same assumptions would add little independent information and risk mistaking the behavior of the simulation for evidence about the method.

## 13. Lab closure and external-feedback gate

The current lab is **closed pending external feedback**. This is a deliberate research boundary, not a claim that the underlying question has been resolved.

Reopening requires at least one material external input:
- independent technical review of the operational definitions and statistical design;
- a frozen, executable EFMW protocol specifying provenance, contradiction detection, revision, and stopping;
- independently administered live-agent results under the preregistered design; or
- a substantive critique that changes the hypotheses, controls, or test design.

Until then, do not extend the same synthetic model into additional self-confirming benchmark claims. Preserve the existing protocol and pilot as the complete internal record. A separate lab or research program must have its own scope, protocol, and evidence record.

## 14. Reproducibility package and outstanding requirements

Before live execution, publish:
- protocol version and timestamp;
- task set or cryptographic hashes of held-out tasks;
- answer taxonomy and scoring rubric;
- model and prompt configurations;
- randomization and isolation procedure;
- analysis code and power analysis;
- primary and secondary endpoints;
- exclusion, missing-data, and stopping rules.

After execution, publish de-identified raw outputs where licensing and privacy permit, task-level labels, adjudication records, code, seeds, environment details, and machine-readable results. Preserve failed runs and deviations.

The current consolidated record includes the stated simulation parameters and aggregate outputs. It does **not** include the executable source code or raw per-task arrays for either the chance-model exercise or the ablation pilot. Accordingly, neither simulation is presented here as a fully reproducible benchmark artifact. This gap must be resolved before any claim of exact independent reproduction.

## 15. Interpretation boundaries

Even a positive future result would support only a bounded claim: under tested conditions, a specified EFMW procedure improved correct independent convergence relative to specified baselines.

It would not by itself establish:
- that agreement among agents is equivalent to truth;
- that all EFMW propositions are valid;
- that agents possess shared consciousness or a unified mind;
- that results generalize to all models, domains, or legal evidence;
- that the method satisfies Federal Rule of Evidence 702 or *Daubert* in a particular proceeding.

Rule 702 and *Daubert* concern admissibility of expert testimony in a specific legal context. This experiment could contribute empirical reliability evidence but would not itself confer legal admissibility.

## 16. Conclusion

The decisive distinction is:

\[
\text{Agreement} \ne \text{truth}.
\]

The demanding research target is:

\[
\text{Correct independent convergence above calibrated baselines}.
\]

This paper now records the complete internal coscentienti test program: the operational definition, chance models, proposed live-agent protocol, outcomes, statistical analysis, falsification criteria, synthetic chance-model check, synthetic ablation pilot, limitations, and the decision to close this lab pending external feedback.

**No empirical confirmation is claimed.** The next meaningful progress requires input that is independent of the assumptions used to construct the present simulations.

## References

- Wright, M. C. (2025, November 29). *Primor Brief Coscentienti for The Supreme Court of The United States of America*. https://enuminous.substack.com/p/primor-brief-coscentienti-for-the
- Fleiss, J. L. (1971). Measuring nominal scale agreement among many raters. *Psychological Bulletin, 76*(5), 378–382. https://doi.org/10.1037/h0031619
- Cohen, J. (1960). A coefficient of agreement for nominal scales. *Educational and Psychological Measurement, 20*(1), 37–46. https://doi.org/10.1177/001316446002000104
- Dawid, A. P., & Skene, A. M. (1979). Maximum likelihood estimation of observer error-rates using the EM algorithm. *Applied Statistics, 28*(1), 20–28. https://doi.org/10.2307/2346806

---
**Document status:** Consolidated research record; protocol proposal plus synthetic internal simulations. Live-agent experiment, independent replication, and empirical confirmation: NOT COMPLETED. Current lab: CLOSED PENDING EXTERNAL FEEDBACK.
