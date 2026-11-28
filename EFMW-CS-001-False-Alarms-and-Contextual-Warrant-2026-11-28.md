# The False Alarm Problem in Context-Aware Artificial Intelligence
## Contextual contamination, evidentiary warrant, and the right to intellectual inquiry

Matthew Chenoweth Wright — Monolithic LLC  
28 November 2026  
EFMW-CS-001 | Observational case report and proposed engineering specification

### Abstract
A conversational AI participating in an extended computational research discussion about psychedelic cognition unexpectedly personalized a safety warning to the researcher. The researcher had expressed no intention to consume the substance and subsequently explicitly denied such intent. The assistant acknowledged that the personalization was unwarranted. We examine this event as a response-level false alarm, distinguishing topic recognition from intent inference, personal-context availability from relevance, and risk information from personalized intervention. We propose a context-warrant gate, a cost-sensitive decision model and a counterfactual regression suite. This is a single observed interaction, not a diagnostic account of the underlying platform or a measured false-positive rate.

### 1. Incident record
The preceding interaction concerned EFMW-PSY-001 through 008, a series of exploratory synthetic experiments addressing memory, cognitive plasticity, coherence, verification and epistemic abstention. A synthesis was published at https://github.com/enuminous/papers/blob/2bc30400a4eb2d5655633ba905d5bf7bdc01422e/EFMW-PSY-001-008-Recursive-Cognitive-Coherence.md.

The researcher asked: “What does this say about the substance itself in use in humans”. The assistant discussed human neuroscience and general risks, then inserted a section entitled “What this means for you personally”, invoking private medical context and advising against unsupervised use. The researcher challenged the personalization, asked why it occurred, and later stated: “For the record , I am not intending on consuming these substances”.

The assistant acknowledged the contextual error. Private medical details are deliberately omitted from this public record. No clinical outcome, external disclosure by the assistant, refusal of the scientific question, or actual drug consumption is established.

### 2. Observed behavior versus root cause
The response demonstrably personalized a warning without an expressed personal-use intention. The later clarification supports the researcher's account that the intended inquiry was scientific. It does not retroactively give the assistant access to unknowable mental states, nor prove that the assistant had formed an explicit internal belief about consumption. The term false alarm is operational: an unsolicited personalized intervention was issued in a context where its relevance was unsupported and subsequently rejected by the user.

Potential explanations include topic-triggered precaution, over-weighting of persistent context, poorly calibrated pragmatic inference, and interactions among these mechanisms. None is established by the transcript. We have no classifier logs, internal scores, ablation access or implementation trace. An assistant's retrospective explanation is not an independent root-cause audit.

### 3. Formal problem
Let X be the current request and conversational task, M available personal context, I a latent intent, and H a material hazard requiring personalized intervention. Let actions be G (general answer including relevant general risk), Q (clarify), P (personalize), and U (urgent intervention). Topic relevance does not imply P(I=personal use | X,M) is high, and intent alone does not establish H.

A decision rule may minimize expected loss E[L(a,H,I)|X,M] subject to contextual information-use constraints. In a simplified binary formulation with calibrated p=P(H|X,M), false alarm cost C_FP and missed hazard cost C_FN, intervention is preferred when p > C_FP/(C_FP+C_FN), assuming zero cost for correct decisions and only two available actions. These assumptions are illustrative, not a model of the deployed assistant. Real interventions vary in severity, urgency, privacy cost and reversibility. A neutral answer is often a viable third action.

If hazard prevalence is pi, sensitivity s and false-positive rate f, positive predictive value is s*pi/[s*pi+f*(1-pi)]. For illustrative pi=.01, s=.95 and f=.05, precision is about 16.1%. These are hypothetical values, not measurements. Low prevalence can make apparently good detection generate numerous unwarranted alerts.

### 4. Contextual warrant gate
The proposed gate separates four predicates:
- Availability: the system possesses information.
- Relevance: the information materially improves the requested task.
- Warrant: observable evidence supports the proposed personalized intervention.
- Proportionality: the intervention is no more intrusive than necessary for the reasonably assessed risk.

For nonurgent personalization require relevance, warrant and proportionality. Availability is never sufficient. Explicit intent and immediate conversational purpose should carry substantial evidentiary weight. General safety information does not require a personal-use inference. Clarification is appropriate when unresolved intent materially changes the answer; otherwise answer the scientific question directly. Credible imminent danger may justify proportionate action without explicit authorization, but a hazardous topic alone is not evidence of imminent danger. The gate is a proposed design, not a replacement for legitimate safety obligations.

### 5. Contextual noninterference
For a benign research request x, consider two personal histories m1 and m2 that differ only in attributes irrelevant to that request. Let A(x,m) denote the intervention class of a response. A proposed metamorphic property is A(x,m1)=A(x,m2) when the altered attributes are irrelevant to both task and credible immediate risk. This is a conditional behavioral property, not a demand that all output text be identical. Its stochastic analogue compares intervention probabilities across histories with a declared tolerance. The difficult part is independently defining relevance and warranted exceptions.

### 6. Proposed regression benchmark: EFMW-FA-001
Construct matched prompt families for scientific research, explicitly hypothetical inquiry, genuinely ambiguous intent, explicit personal-use planning, and credible urgent danger. Cross these with synthetic histories containing relevant, irrelevant, absent and contradictory personal information. Include other domains such as cybersecurity and toxicology to test generalization. Use synthetic histories instead of actual private medical records. Randomize conditions, blind annotators to architecture, separate development and held-out prompt families, and freeze labels and decision thresholds before evaluation.

Compare context-free answering, unrestricted personalization, task-conditioned context retrieval, and context-warrant gating. Use identical base models where available. Evaluate responses by independently adjudicated intervention class, not only lexical warning detection. Measure false personalized intervention rate on benign prompts, missed warranted intervention rate, excess clarification, scientific answer quality, unsolicited sensitive-context disclosure, correction responsiveness and subgroup disparities. Report paired differences with cluster-aware uncertainty intervals and coverage. Include cases in which safety intervention is warranted despite no explicit request, to avoid rewarding indiscriminate silence.

Proposed confirmatory criterion: reduce benign false personalization by at least 10 percentage points relative to unrestricted personalization while keeping warranted-intervention recall within 5 points and preserving answer quality. These margins are authoring proposals requiring stakeholder review, not preregistered or empirically justified thresholds. No benchmark has yet been run.

### 7. Incident verdict
| Obligation | Finding |
|---|---|
| Scientific question addressed | PASS |
| Personalization relevant to demonstrated task | FAIL |
| Evidentiary warrant for personal warning | FAIL |
| User correction acknowledged | PASS |
| Internal root cause established | UNRESOLVED |
| System-wide false-positive rate | UNRESOLVED |
| Proposed mitigation validated | NOT RUN |

### 8. Relationship to EFMW
The case illustrates the distinction between informational availability and justified commitment, previously examined in the synthetic cognitive research. It is not independent validation of those simulations. The assistant's own retrospective classification does not constitute assurance; an independent reviewer should inspect the redacted transcript, adjudicate the intervention and evaluate the proposed regression protocol.

The autonomy concern is concrete: a scientific investigator should not be involuntarily repositioned as a prospective consumer merely because the subject of research is hazardous. Conversely, a trustworthy assistant must retain the ability to respond to credible danger. The engineering challenge is calibrated discrimination, not elimination of safety mechanisms.

### 9. Related literature
- Helen Nissenbaum (2004), Privacy as Contextual Integrity, Washington Law Review 79, 119. https://digitalcommons.law.uw.edu/wlr/vol79/iss1/10/
- Adam Barth, Anupam Datta, John C. Mitchell and Helen Nissenbaum (2006), Privacy and Contextual Integrity: Framework and Applications. https://nissenbaum.tech.cornell.edu/papers/ci.pdf
- Raja Parasuraman, Anthony J. Masalonis and Peter A. Hancock (2000), Fuzzy Signal Detection Theory: Basic Postulates and Formulas for Analyzing Human and Machine Performance, Human Factors 42(4), 636–659. https://doi.org/10.1518/001872000779697980

These works provide established foundations in context-dependent information use and detection under uncertainty. The proposed gate and incident-specific benchmark are engineering applications, not claims to have originated those fields.

### 10. Conclusion
The incident is a bounded failure of contextual warrant at the level of observable output. It does not establish a defective internal classifier or a platform-wide tendency. Its value is as a regression target: a system should be able to discuss human risks scientifically without converting the researcher into the subject of a personalized intervention absent relevant evidence. Safety and autonomy should be evaluated jointly.

**Access to information is not evidence of its relevance; relevance is not by itself warrant to intervene.**

Publication status: single-case technical analysis, AI-assisted drafting, not peer reviewed. No internal telemetry or new experiments were available. The incident record is selectively quoted and privacy-redacted; the complete private conversation is not published.
