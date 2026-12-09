# Emergent Neural Communication and Latent-State Assurance: A Research Programme for Learning, Interpreting, and Governing Neuralese

**Matthew Chenoweth Wright · Monolithic LLC · 9 December 2026**  
**Research status:** Synthesis and programme paper; exploratory synthetic evidence only.  
**Repository:** `enuminous/papers`  
**Companion laboratory:** [`research/neuralese-assurance/`](research/neuralese-assurance/README.md)

## Abstract

Neural networks can communicate through learned continuous representations, and some models can perform intermediate computation in latent states without rendering every step as text. These phenomena are often discussed together under the broad label *Neuralese*, but they pose different scientific and assurance questions. A message exchanged between agents is not the same object as a hidden state used within one model; neither is automatically interpretable, truthful, compositional, authorized, or safe.

This paper presents a unified research programme for studying learned neural communication and latent representations as observable, intervenable, and governable computational channels. The programme separates five questions: whether a channel carries task-relevant information; whether independently learned protocols transfer; whether message envelopes can be constrained by an independent assurance gate; whether latent representations causally mediate behavior; and whether a learned communication code carries compositional information to unseen combinations. The work is organized as a sequence of small, executable synthetic experiments, with explicit distinctions between PASS, FAIL, UNRESOLVED, and NOT RUN.

Early results support narrow claims within toy tasks. A three-seed referential-game pilot found high held-out accuracy and performance collapse under message ablation and permutation. A small independent-pair smoke run found a matched-pair advantage over cross-pair transfer, but is too small to establish a general interoperability result. A synthetic message-envelope fixture suite produced ten PASS cases and one UNRESOLVED semantic-deception case, illustrating that transport validity does not establish truth. A corrected latent-intervention experiment achieved perfect baseline accuracy on a small XOR task, while zeroing and permuting the bottleneck reduced performance. A five-seed exploratory compositionality experiment achieved perfect seen and held-out accuracy, and a linear attribute probe trained only on seen combinations decoded the held-out combinations perfectly. These results are not evidence of human language, general reasoning, consciousness, or safety in deployed agents.

The central proposal is an assurance discipline for neural communication: measure the channel, intervene on it, test its transfer boundaries, separate syntax and transport from semantics and authority, and preserve uncertainty where the experiment cannot decide. The paper concludes with a staged agenda for protocol evolution, revocation, independent replication, and model-scale comparison between token-mediated and latent-state reasoning.

**Keywords:** emergent communication; Neuralese; multi-agent learning; continuous representations; compositional generalization; interpretability; causal intervention; protocol assurance; AI governance.

---

## 1. Introduction

A learned representation can become useful to another component without being designed for human inspection. In a multi-agent system, a sender may map an observation to a vector and a receiver may learn to act on that vector. Within a single model, intermediate computation may remain in a continuous hidden state rather than being decoded into a sequence of human-readable tokens. Both cases challenge an assumption common in conventional software assurance: that the meaningful interface is necessarily an explicit, human-authored data structure.

The term *Neuralese* is useful as a research label, but it can conceal an important distinction. Emergent communication concerns a learned signal transmitted between agents or components. Latent reasoning concerns internal representations and transitions that contribute to a model's own computation. An external communication vector and an internal hidden state may both be continuous, but their causal roles, threat models, and evaluation methods differ.

This paper brings these questions into one programme without collapsing them into one claim. It asks:

1. **Information:** Does the learned channel carry information needed for a task?
2. **Transfer:** Does a protocol learned by one pair work with independently trained agents?
3. **Integrity:** Can an independent gate constrain malformed, stale, replayed, or unauthorized messages?
4. **Causality:** Does intervention on an internal representation change the model's behavior?
5. **Composition:** Does information in the learned representation generalize to combinations withheld from training?
6. **Governance:** Who can authorize, revoke, inspect, and independently evaluate the channel?

The first five questions are experimentally tractable in bounded synthetic environments. The sixth requires a broader architecture of authority and accountability. The present work addresses the first five as an initial experimental foundation and identifies governance requirements that future experiments must implement.

## 2. Definitions and scope

### 2.1 Emergent inter-agent communication

An emergent communication system contains at least two functional roles:

- a **sender**, which maps task-relevant input to a message;
- a **receiver**, which consumes the message alongside its own input and selects an action or output.

The message representation may be continuous, discrete, structured, or mixed. In this programme, the first experiments use continuous vectors to keep the communication channel explicit and directly intervenable.

A communication protocol is not established merely because a sender emits a vector and a receiver accepts it. Evidence requires showing that the message contributes to performance, that the contribution survives appropriate held-out tests, and that the observed behavior is not explained by shortcuts or information available through other paths.

### 2.2 Latent-state reasoning

A latent-state system uses intermediate representations as part of its own computation. A model may carry a hidden state across multiple reasoning steps without decoding each intermediate step into natural-language tokens. This can reduce dependence on token-by-token externalization, but it also makes the computational process less directly inspectable.

The programme treats latent-state reasoning as a distinct research track. The NEURAL-004 synthetic classifier is a methodological demonstration of causal intervention on a bottleneck. It is not a test of a large language model's reasoning process.

### 2.3 Interpretability, decodability, and causal explanation

These terms must not be conflated:

- **Decodability:** a probe can recover information about an input or target from a representation.
- **Behavioral relevance:** changing or removing the representation changes downstream behavior.
- **Causal mediation:** an intervention on a representation changes the relevant outcome under a design that rules out plausible confounds.
- **Semantic interpretation:** a stable account of what a representation means across contexts and interventions.
- **Explanation:** a defensible account of why a particular decision occurred.

A representation can be decodable without being causally decisive. It can be causally decisive without having a simple human-readable meaning. A probe is evidence about accessible information, not by itself a complete explanation.

### 2.4 Assurance

Assurance is the structured evaluation of whether a system behaves within specified boundaries, under explicit assumptions and tests. In this context it includes channel integrity, scope and authority, intervention behavior, independent review, and preservation of unresolved cases.

The programme does not equate an assurance gate with a proof of semantic truth or general safety.

## 3. Conceptual architecture

The programme models a learned communication channel as a pipeline:

1. **Input and context:** the sender receives a task state.
2. **Encoding:** the sender maps the state into a learned representation.
3. **Envelope:** metadata identifies the claimed sender, message identifier, sequence, schema, and representation.
4. **Independent gate:** a receiver-side component checks explicit transport and policy constraints.
5. **Decoding and decision:** the receiver uses the representation to choose an output.
6. **Outcome record:** an evaluator records behavior, interventions, and deviations.
7. **Authority and correction:** an external principal can restrict, revoke, or replace the channel.

The learned vector is only one part of this architecture. Metadata can support routing and policy checks, but metadata does not authenticate itself. A well-formed message may still be deceptive. A valid sender identity does not imply that the sender's claim is true. A successful receiver decision does not establish that the representation is human-interpretable.

A future deployed system would require authenticated identity, signed or otherwise integrity-protected envelopes, key lifecycle management, freshness guarantees, concurrency-safe replay controls, canonical serialization, explicit authority scope, revocation semantics, and independent audit. None of those production guarantees follows from the current synthetic fixtures.

## 4. Experimental programme and evidence

The laboratory is maintained in [`research/neuralese-assurance/`](research/neuralese-assurance/). Its experiments are deliberately separated so that a result on one question is not silently reused as evidence for another.

### 4.1 NEURAL-001 — Continuous referential communication

**Question:** Can a jointly trained sender and receiver learn a continuous message channel that supports a referential task?

A sender maps six binary attributes to an eight-dimensional vector. A receiver chooses the matching object from four candidates. Training excludes objects with exactly three active attributes; evaluation tests that held-out feature-combination class.

The three-seed exploratory pilot reported:

| Measure | Observed result |
|---|---:|
| Seen accuracy | 1.000 across seeds |
| Held-out intact accuracy | 1.000 across seeds |
| Held-out zero-message accuracy | approximately 0.25 |
| Held-out permuted-message accuracy | approximately 0.25 |
| Held-out accuracy at Gaussian noise σ = 1.0 | approximately 0.89 |

The message ablations and permutations reduce performance to approximately the nominal four-choice chance level. This supports the narrow conclusion that the learned channel carries task-relevant information in this synthetic task.

**Limits:** the agents were jointly trained; the task is small and closed-world; the split tests one particular feature-combination boundary; the pilot is exploratory, not confirmatory. The result does not establish human-readable semantics, independent protocol transfer, open-ended compositional language, or deployed-agent safety.

See [NEURAL-001 pilot report](NEURAL-001-PILOT-2026-12-09.md).

### 4.2 NEURAL-002 — Independent protocol transfer

**Question:** Do independently trained sender–receiver pairs learn mutually compatible communication codes?

The design trains separate pairs from independent initializations and evaluates a sender-by-receiver compatibility matrix. Matched-pair performance is compared with cross-pair performance, zero-message controls, and permuted-message controls.

A two-pair, short CI smoke run reported:

| Measure | Smoke-run result |
|---|---:|
| Matched-pair held-out mean | 0.3203 |
| Cross-pair held-out mean | 0.2266 |
| Matched minus cross-pair | 0.0938 |

These values are close to the nominal 0.25 chance level and come from only two pairs and a very short training budget. They are execution diagnostics, not a confirmatory finding. They do not establish robust matched communication or general protocol incompatibility.

The important conceptual point remains: strong performance by a jointly trained pair does not imply that independently trained agents share a protocol. Interoperability must be measured directly, using the complete compatibility matrix and common evaluation trials.

See [NEURAL-002 protocol](NEURAL-002-PROTOCOL.md) and [runner](run_neural002.py).

### 4.3 NEURAL-003 — Adversarial channel integrity and assurance gates

**Question:** Can a receiver-side gate reject malformed or policy-invalid messages before they reach a downstream receiver?

The synthetic fixture suite checks clean authorized messages, corruption, substitution, replay, permutation, targeted perturbation, wrong dimensions, non-finite values, stale sequence numbers, schema mismatch, and semantic deception.

The recorded fixture result is:

| Disposition | Count |
|---|---:|
| PASS | 10 |
| FAIL | 0 |
| UNRESOLVED | 1 |

The unresolved case is semantic deception. A message can be authorized according to a fixture allowlist, fresh according to a sequence counter, schema-valid, finite, and within a norm bound while still misleading the receiver.

This is an important assurance boundary: transport and envelope checks can enforce explicit structural rules, but they do not establish the truth, intent, or benignness of a message.

**Limits:** the identities and metadata are synthetic labels, not cryptographic credentials. This is a policy-logic fixture test, not a security evaluation against adaptive attackers or a production distributed system.

See [NEURAL-003 protocol](NEURAL-003-PROTOCOL.md) and [runner](run_neural003.py).

### 4.4 NEURAL-004 — Causal intervention on latent representations

**Question:** Does an internal bottleneck causally contribute to task performance in a controlled model?

The experiment trains a small feed-forward classifier to compute XOR of the first two bits of a six-bit input. The remaining four bits are distractors. An eight-dimensional bottleneck is intervened upon by zeroing it, permuting it across examples, ablating individual coordinates, and adding noise. A seeded random split separates 48 training inputs from 16 test inputs.

The first CI run used an even/odd split that confounded test membership with the least-significant input bit. Its baseline accuracy was 0.00; all intervention outcomes from that run are UNRESOLVED and must not be used as evidence.

After correcting the split and target, the CI run reported:

| Condition | Test accuracy |
|---|---:|
| Intact baseline | 1.000 |
| Zero all latent dimensions | 0.750 |
| Batch-permute latent vectors | 0.625 |
| Single-coordinate ablations | 1.000 for each coordinate |
| Gaussian noise σ = 0.1 | 1.000 |
| Gaussian noise σ = 0.5 | 1.000 |
| Gaussian noise σ = 1.0 | 0.875 |

The corrected result supports a causal task contribution of the bottleneck as a whole in this small synthetic classifier: zeroing or exchanging latent vectors degrades performance. The individual coordinate ablations did not degrade accuracy, which is consistent with redundancy or distributed encoding; it does not license semantic labels for coordinates.

**Limits:** only 16 test examples; a single seed and small architecture; not a language model; no inference about human cognition. The initial failed setup remains part of the record. The evidence is an existence demonstration for intervention methodology, not a general theory of latent reasoning.

See [NEURAL-004 protocol](NEURAL-004-PROTOCOL.md) and [runner](run_neural004.py).

### 4.5 NEURAL-005 — Emergent protocol formation and compositional generalization

**Question:** Can a jointly trained pair learn a continuous communication code that generalizes to unseen combinations of attributes without a supplied vocabulary?

Each object has four binary attributes. Twelve of the sixteen combinations are eligible training targets; four combinations are held out. The sender maps a target object to an eight-dimensional continuous vector. The receiver chooses the matching object from four candidates. Five independent seeds (41–45) were trained for 1,200 updates each, with batch size 128.

The locally executed exploratory run reported:

| Measure | Mean |
|---|---:|
| Seen-target accuracy | 1.000 |
| Held-out-target accuracy | 1.000 |
| Held-out zero-message accuracy | 0.145 |
| Held-out shuffled-message accuracy | 0.319 |
| Held-out linear attribute-probe accuracy | 1.000 |

The linear probe was fitted on messages for the twelve seen combinations and evaluated on the four held-out combinations. Perfect held-out probe accuracy indicates that, in this small task, the vectors retain attribute information that a simple decoder can recover on unseen combinations.

The predeclared exploratory gates were met. The disposition is **CANDIDATE EMERGENT COMPOSITIONAL PROTOCOL — SYNTHETIC TASK ONLY**.

Two controls require careful interpretation. The shuffled-message result is above the nominal 0.25 four-choice chance level, so it is not a clean chance baseline. The zero-message result also reflects candidate-set priors and task structure. These results should motivate stronger controls, not be treated as proof that all performance derives solely from a compositional code.

**Limits:** only sixteen possible objects and four held-out combinations; a fixed architecture and task; jointly trained pairs; one small evaluation domain. The experiment does not establish natural language, general reasoning, human-like semantics, or interoperability between independently trained agents. The exact five-seed command was replayed successfully in GitHub Actions run [#32](https://github.com/enuminous/papers/actions/runs/48339641306). The CI replay returned seen accuracy 1.000, held-out accuracy 1.000, zero-message accuracy 0.1461, shuffled-message accuracy 0.3211, and held-out linear-probe accuracy 1.000. This confirms execution of the same code and configuration in CI; it is not an independent implementation or external replication.

See [NEURAL-005 protocol](NEURAL-005-PROTOCOL.md), [runner](run_neural005.py), and [recorded exploratory results](NEURAL-005-RESULTS-2026-12-09.json).

## 5. Cross-experiment synthesis

The experiments address different links in an evidence chain. They should not be combined into a single score.

| Research question | Relevant experiment | What the current evidence supports | What remains open |
|---|---|---|---|
| Does the channel carry task information? | NEURAL-001 | Yes, in one synthetic referential task | Larger tasks, independent replication, new agents |
| Do independent protocols interoperate? | NEURAL-002 | Smoke run suggests a small matched/cross difference; insufficient evidence | Full multi-pair, multi-seed frozen study |
| Can malformed envelopes be rejected? | NEURAL-003 | Synthetic gate handles listed fixtures | Real authentication, adaptive attacks, semantic truth |
| Does a latent bottleneck matter causally? | NEURAL-004 | Whole-bottleneck interventions affect synthetic task accuracy | Larger tests, multiple seeds, model-scale latent reasoning |
| Does a learned vector encode compositional attributes? | NEURAL-005 | Linear probe generalizes to four withheld combinations in a toy task | Stronger controls, richer compositions, independent replication |

A useful hierarchy of claims follows:

1. **Signal existence:** a representation is produced and consumed.
2. **Task relevance:** removing or disrupting the representation changes performance.
3. **Generalization:** the information remains useful beyond training examples.
4. **Compositional structure:** a decoder or behavior generalizes to new combinations of known factors.
5. **Protocol transfer:** independently trained agents can use the same representation.
6. **Semantic grounding:** the representation's content remains stable and meaningful across contexts.
7. **Assured operation:** authority, integrity, revocation, and independent oversight hold under adversarial and operational conditions.

Evidence at a lower level does not automatically establish the levels above it. In particular, decodability is not semantic grounding; compositional generalization in a tiny finite task is not natural language; transport validity is not truth; and a causal effect in a synthetic bottleneck is not proof that a deployed model's hidden states are interpretable.

## 6. Assurance principles

The experimental sequence motivates seven principles.

### 6.1 Representation is not explanation

A representation may contain recoverable information without that information explaining a decision. Probe performance should be reported alongside interventions and behavioral outcomes.

### 6.2 Communication is not authorization

A message's successful decoding must not expand the sender's authority. Authorization belongs to an explicit policy layer, not to the learned representation.

### 6.3 Validity is not truth

Schema, freshness, allowlist, dimensionality, and norm checks can reject classes of malformed messages. They cannot determine whether a well-formed proposition is true.

### 6.4 Intervene, do not only observe

A causal claim requires controlled interventions, sham controls, predeclared outcomes, and checks against data leakage and split confounds. The first NEURAL-004 run demonstrates why a successful workflow is not equivalent to a successful experiment.

### 6.5 Test transfer explicitly

A protocol trained within one pair should be presumed pair-specific until cross-pair evaluation demonstrates otherwise. Publish full compatibility matrices rather than selected favorable pairs.

### 6.6 Preserve unresolved cases

Use explicit dispositions:
- **PASS:** the defined test met its predeclared criterion.
- **FAIL:** the defined test violated its criterion.
- **UNRESOLVED:** the evidence cannot decide the claim, or setup validity is inadequate.
- **NOT RUN:** no execution evidence exists.

A pipeline can pass its software tests while the scientific hypothesis remains unresolved. CI status and scientific disposition must be recorded separately.

### 6.7 Independent authority is necessary

The sender or receiver under evaluation must not be the sole authority that declares its own protocol valid, safe, or authorized. Evaluation, scope definition, and revocation must remain externally accountable.

## 7. Limitations of the present programme

The current experiments are intentionally small. They use synthetic binary-feature worlds, small neural networks, finite object universes, short training runs, and limited test sets. They do not capture the scale, ambiguity, social context, strategic behavior, multimodality, or distribution shift of deployed AI systems.

The results are also heterogeneous in maturity. NEURAL-001 and NEURAL-005 are exploratory local runs; NEURAL-002's available CI output is a short smoke test; NEURAL-003 is a deterministic fixture suite; NEURAL-004 is a one-seed synthetic causal-intervention run. These are not equivalent forms of evidence and should not be averaged or represented as a single validated benchmark.

There are specific design limitations to address:

- **Small combinatorial spaces:** a model may exploit properties of a finite universe that do not scale.
- **Candidate-set priors:** zero-message and shuffled-message controls can perform above nominal chance because candidate composition itself carries information.
- **Probe limitations:** a linear decoder may reveal accessible information but not how the receiver uses it.
- **Pair-specific training:** jointly trained agents may co-adapt to arbitrary codes.
- **Insufficient replication:** multiple seeds help, but independent implementation and reviewer reproduction are still needed.
- **Security gap:** synthetic labels and checks do not provide cryptographic identity or distributed-systems guarantees.
- **Model-scale gap:** no current experiment establishes how latent reasoning works in frontier language models.

The programme therefore treats current findings as methodological demonstrations and hypotheses for more demanding experiments, not as broad empirical conclusions.

## 8. Research agenda

### 8.1 Confirmatory replication of NEURAL-001 and NEURAL-005

Freeze protocols, seeds, evaluation trial sets, statistical analysis, and code hashes before a larger run. Increase the number of independent pairs and held-out combinations. Use a second implementation or independent reviewer to reproduce the principal results.

### 8.2 Strengthen compositionality tests

Move beyond a sixteen-object universe. Use factorial tasks with more attributes, varying cardinalities, relational structure, and compositional recombination. Test whether learned messages preserve factorized structure under interventions and distribution shifts. Include controls that distinguish genuine message use from candidate priors and task shortcuts.

### 8.3 Complete independent protocol transfer

Run a sufficiently powered NEURAL-002 design with multiple independent pairs, shared evaluation trials, and a predeclared analysis. Determine whether shared inductive biases create partial compatibility, whether private codes dominate, and whether explicit alignment or interaction can establish a common protocol.

### 8.4 Protocol evolution and social adaptation

A future NEURAL-006 should study whether agents can negotiate and converge on a shared protocol through interaction. The design should distinguish:
- spontaneous compatibility;
- adaptation after explicit feedback;
- protocol convergence;
- stability under agent replacement;
- transfer to new tasks;
- resistance to strategic or adversarial manipulation.

The primary question is not merely whether agents can communicate, but whether conventions can be formed, maintained, inspected, and changed without silently expanding authority.

### 8.5 Revocation and shutdown

A subsequent experiment should test whether an external authority can revoke a communication channel and whether every downstream consumer honors the revocation. Tests should include queued messages, asynchronous workers, retries, stale acknowledgements, and races between revocation and message consumption. A stop signal is meaningful only if the system's action boundary—not merely its display state—enforces it.

### 8.6 Model-scale latent reasoning

A separate NEURAL-007 track should compare token-mediated reasoning with latent-state computation in models where intermediate states can be captured and intervened upon. The study must specify the model, task family, latent capture points, intervention method, baseline, and external evaluation before making claims about reasoning. Synthetic XOR experiments are not substitutes for this work.

### 8.7 Assurance architecture

A deployable protocol requires authenticated principals, scoped capabilities, signed envelopes, freshness and replay protection, schema evolution, rate and resource limits, revocation, audit logs, independent evaluators, and a defined appeal or challenge path. Semantic claims require separate evidence and should not be inferred from transport checks.

## 9. Conclusion

Learned neural communication and latent-state computation are important research subjects precisely because their internal representations need not resemble human-authored language. That makes them powerful potential interfaces and difficult objects of assurance.

The experiments assembled here establish a modest but useful foundation. Continuous messages can carry task-relevant information in a synthetic referential game. A small independent-pair smoke run shows why matched and cross-pair compatibility must be measured separately. A message gate can enforce explicit envelope rules while leaving semantic deception unresolved. Interventions on a synthetic latent bottleneck can change task behavior. A small learned vector code can preserve linearly decodable attributes across withheld combinations.

The broader conclusion is methodological: neural representations should be treated as channels whose information, causal role, transfer behavior, and authority boundaries must be tested independently. No single probe, benchmark, CI badge, or model-generated explanation can certify all of these properties.

The next phase is to move from small existence demonstrations to frozen, replicated, adversarially tested protocols—and ultimately to systems in which learned communication remains legible to independent evaluation and subject to accountable human authority.

---

## References

1. Andreas, J., Dragan, A., & Klein, D. (2017). [Translating Neuralese](https://aclanthology.org/P17-1022/). *Proceedings of the 55th Annual Meeting of the Association for Computational Linguistics*.
2. Hao, S., et al. (2024). [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769). arXiv:2412.06769.
3. Wieczorek, T. J., et al. (2024). [A framework for the emergence and analysis of language in social learning agents](https://www.nature.com/articles/s41467-024-51887-5). *Nature Communications*.
4. Boldt, B., & Mortensen, D. (2024). [A Review of the Applications of Deep Learning-Based Emergent Communication](https://openreview.net/forum?id=jeSkCqXQ7j).
5. Sukhbaatar, S., Szlam, A., & Fergus, R. (2016). [Learning Multiagent Communication with Backpropagation](https://arxiv.org/abs/1605.07736). arXiv:1605.07736.

## Reproducibility and companion materials

All experiment-specific protocols, runners, tests, and result records are maintained in [`research/neuralese-assurance/`](README.md). The companion README is the live status index. Check the linked GitHub Actions runs and machine-readable artifacts before treating any pending replay as complete.

Recommended reproduction commands:

```bash
cd research/neuralese-assurance
python -m pip install -r requirements.txt
python -m pytest -q
python run_neural005.py --seeds 5 --steps 1200 --batch-size 128 --seed-base 41 --output NEURAL-005-results.json
```

The final command reproduces the exploratory NEURAL-005 configuration. It does not by itself establish independent replication or generality.
