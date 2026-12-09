# Neuralese Assurance and Interpretability

**Research programme · 9 December 2026**

## Current sequence

| Experiment | Question | Evidence status |
|---|---|---|
| NEURAL-001 | Can a sender and receiver learn a continuous referential code? | Exploratory pilot reported; confirmatory replication pending |
| NEURAL-002 | Do independently trained pairs share a protocol? | Source and protocol committed; CI smoke run only, not a full study |
| NEURAL-003 | Can envelope checks detect malformed, replayed, or unauthorized messages? | Synthetic fixture run: 10 PASS, 0 FAIL, 1 UNRESOLVED (semantic deception) |
| NEURAL-004 | Do latent-channel interventions causally change task behavior? | Corrected CI run: baseline 1.00; zero-latent accuracy 0.75; permuted-latent accuracy 0.625; synthetic task only |
| NEURAL-005 | Can agents develop a continuous, compositional protocol without a supplied vocabulary? | Five-seed local exploratory run meets predeclared synthetic gates; independent CI replay pending |
| NEURAL-006 | How does latent-space reasoning compare with token reasoning? | Not run; requires a separate model-level implementation |

## What “Neuralese” means here

This programme distinguishes two related but non-equivalent phenomena:

1. **Emergent inter-agent communication:** agents learn messages exchanged between them. See Andreas, Dragan and Klein, *Translating Neuralese* (ACL 2017).
2. **Latent reasoning:** a model performs intermediate computation in continuous hidden states rather than decoding each step into text. See Hao et al., *Training Large Language Models to Reason in a Continuous Latent Space* (2024).

A successful communication vector is not automatically an internal reasoning trace. Neither is automatically interpretable, truthful, safe, or human-like.

## NEURAL-005: experiment and exploratory result

The sender maps four binary object attributes to an eight-dimensional continuous vector. A receiver uses the vector to select the matching object from four candidates. Twelve of sixteen attribute combinations are eligible as training targets; four are held out. No vocabulary, token semantics, or fixed attribute-to-coordinate mapping is provided.

Five independently initialized pairs, seeds 41–45, were trained for 1,200 updates each (batch size 128). The local exploratory run produced:

| Measure | Mean |
|---|---:|
| Seen-target accuracy | 1.000 |
| Held-out-target accuracy | 1.000 |
| Held-out accuracy with zero message | 0.145 |
| Held-out accuracy with shuffled messages | 0.319 |
| Held-out linear attribute-probe accuracy | 1.000 |

**Disposition: CANDIDATE EMERGENT COMPOSITIONAL PROTOCOL — synthetic task only.** The linear probe was fitted only on messages for the 12 seen combinations and evaluated on the four held-out combinations. This supports compositional information in the learned vectors within this deliberately small task. The shuffled control is above the 0.25 nominal choice chance and is not treated as a clean chance baseline; the zero-message control also reflects candidate priors. Neither is hidden or normalized away.

This is not evidence of natural language, general reasoning, consciousness, production-agent interoperability, or semantic understanding outside the task. The exact five-seed command passed GitHub Actions run [#32](https://github.com/enuminous/papers/actions/runs/48339641306). CI means: seen 1.000, held-out 1.000, zero-message 0.1461, shuffled-message 0.3211, linear attribute probe 1.000. This is a successful CI replay of the same implementation and configuration, not an independent implementation or external replication.

- [NEURAL-005 protocol](NEURAL-005-PROTOCOL.md)
- [Executable runner](run_neural005.py)
- [Unit tests](test_neural005.py)
- [Exploratory results JSON](NEURAL-005-RESULTS-2026-12-09.json)

## Assurance principles

1. Representation is not explanation.
2. Communication is not authorization.
3. Behavioral outcomes matter alongside internal representations.
4. Interventions and counterfactual controls are required for causal claims.
5. A probe that decodes information does not prove that the decoded feature caused a decision.
6. Preserve uncertainty: unresolved evidence is not a pass.
7. The component under evaluation cannot be the sole authority certifying itself.

## Reproduction

```bash
python -m pip install -r requirements.txt
python -m pytest -q
python run_neural005.py --seeds 5 --steps 1200 --batch-size 128 --seed-base 41 --output NEURAL-005-results.json
```

The GitHub Actions workflow runs the unit tests and smoke/full exploratory commands for NEURAL-001–005. Workflow success establishes execution, not scientific validity. Consult the run logs and result artifacts before assigning a status.

## Primary literature

- Jacob Andreas, Anca Dragan, Dan Klein (2017), [Translating Neuralese](https://aclanthology.org/P17-1022/).
- Shibo Hao et al. (2024), [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) (Coconut).
- Tobias J. Wieczorek et al. (2024), [A framework for the emergence and analysis of language in social learning agents](https://www.nature.com/articles/s41467-024-51887-5).
- Brendon Boldt and David Mortensen (2024), [A Review of the Applications of Deep Learning-Based Emergent Communication](https://openreview.net/forum?id=jeSkCqXQ7j).
