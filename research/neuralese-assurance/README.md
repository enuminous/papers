# EFMW-NEURAL-001 — Neuralese Assurance and Interpretability

**Monolithic LLC · Research programme · 9 December 2026**

Status: **NEURAL-001 EXPLORATORY PILOT COMPLETE / CONFIRMATORY PROGRAMME OPEN**

- [NEURAL-001 pilot report](NEURAL-001-PILOT-2026-12-09.md) — three-seed synthetic run; learned channel carried task-relevant information in the toy game. Human-readable semantics and deployment relevance remain UNRESOLVED.
- [Protocol](PROTOCOL.md) — experimental design and analysis plan.
- [Executable experiment](run_neural001.py) · [tests](test_neural001.py) · [dependencies](requirements.txt).

## Research question

Can independently trained agents develop a continuous communication protocol, and can an independent evaluator establish what information the channel carries, when it causally affects decisions, and whether its use remains within an authorized boundary?

This programme separates two meanings often grouped under *Neuralese*:

1. **Emergent inter-agent communication:** learned messages exchanged between agents. The original technical use is Andreas, Dragan and Klein, *Translating Neuralese* (ACL 2017).
2. **Latent reasoning:** intermediate computation retained in continuous hidden states rather than decoded into text. Coconut is an example: Hao et al., *Training Large Language Models to Reason in a Continuous Latent Space* (2024).

These are related but not interchangeable. A communication vector exchanged between agents is not automatically an internal reasoning trace; a hidden state reused for inference is not automatically a language.

## First experiment: NEURAL-001

A controlled referential game. A sender sees a target object represented by binary attributes and sends a continuous vector. A receiver sees a candidate set and the vector, then selects the target. Sender and receiver are jointly optimized on a training distribution.

The first implementation measures:

- held-out target accuracy on attribute combinations excluded from training;
- in-distribution accuracy;
- sensitivity to Gaussian channel noise;
- causal dependence on the message, using zeroed and batch-permuted message controls.

This is a deliberately small synthetic test. It does not establish human-like language, semantic understanding, general-purpose communication, or safety of deployed agents.

### Falsifiable predictions

- **P1:** The trained continuous channel will outperform zeroed and batch-permuted message controls on held-out evaluation.
- **P2:** Increasing channel noise will reduce receiver accuracy relative to the clean channel.
- **P3:** If held-out compositional accuracy remains near chance despite strong training accuracy, the protocol has not demonstrated the targeted generalization.
- **P4:** A linear probe may decode some attributes, but probe success alone will not count as causal explanation.

### Required controls

- Random-seed repetitions; report every seed, not only the best.
- Matched architecture and training budget across ablations.
- Chance baseline (1 / number of candidates).
- Zero-message and permuted-message interventions.
- Noise sweep fixed before confirmatory execution.
- Held-out attribute combinations fixed before training.
- No tuning on the confirmatory test set.

### Dispositions

- **PASS:** a preregistered criterion is met by the executed, reproducible run.
- **FAIL:** a preregistered criterion is violated by adequate data.
- **UNRESOLVED:** run missing, evidence insufficient, or result inconclusive.
- **NOT RUN:** no execution has been performed.

## Programme sequence

| Experiment | Focus | Status |
|---|---|---|
| NEURAL-001 | Continuous emergent referential communication | Exploratory pilot complete; confirmatory run pending |
| NEURAL-002 | Message semantics and compositional generalization | Next |
| NEURAL-003 | Adversarial message manipulation and deception | Planned |
| NEURAL-004 | Causal intervention and latent-state transition audit | Planned |
| NEURAL-005 | Revocation, channel shutdown, and recovery authority | Planned |
| NEURAL-006 | Latent-reasoning comparison against token reasoning | Planned; requires a separate model-level implementation |

## Assurance principles

1. **Representation is not explanation.** A probe that predicts an attribute does not prove that the attribute caused an action.
2. **Communication is not authorization.** A valid message cannot grant authority beyond the sender's assigned scope.
3. **Behavior is an observable.** Evaluate downstream decisions as well as internal representations.
4. **Interventions matter.** Compare intact channels with ablated, permuted, corrupted, and revoked channels.
5. **Preserve uncertainty.** Uninterpretable or incomplete evidence is UNRESOLVED, not PASS.
6. **No self-certification.** The component being evaluated cannot be the sole authority declaring its own channel safe.

## Reproducibility

From this directory:

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python run_neural001.py --seeds 0,1,2 --steps 3000
```

GitHub Actions workflow `.github/workflows/neuralese-assurance.yml` runs the unit tests and a short smoke run on relevant pushes and pull requests. A workflow file being committed is not evidence that a workflow has passed; check the Actions run before treating CI as verified.

The script writes per-seed JSON results under `results/`. The default protocol is exploratory until thresholds, sample sizes, and the environment are frozen in a dated preregistration. Do not describe a source-level test as an executed experiment.

## Primary literature

- Jacob Andreas, Anca Dragan, Dan Klein (2017), [Translating Neuralese](https://aclanthology.org/P17-1022/).
- Shibo Hao et al. (2024), [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) (Coconut).
- Tobias J. Wieczorek et al. (2024), [A framework for the emergence and analysis of language in social learning agents](https://www.nature.com/articles/s41467-024-51887-5).
- Brendon Boldt and David Mortensen (2024), [A Review of the Applications of Deep Learning-Based Emergent Communication](https://openreview.net/forum?id=jeSkCqXQ7j).
