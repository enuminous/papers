# EFMW-NEURAL-001 — Neuralese Assurance and Interpretability

**Monolithic LLC · Research programme · 9 December 2026**

Status: **NEURAL-001 EXPLORATORY PILOT REPORTED / NEURAL-002 PROTOCOL AND SOURCE ADDED / NEURAL-002 NOT RUN**

## Current research sequence

- [NEURAL-001 pilot report](NEURAL-001-PILOT-2026-12-09.md) — three-seed synthetic pilot report. Its claims are limited to the toy referential task; confirmatory replication and CI remain outstanding.
- [NEURAL-002 protocol](NEURAL-002-PROTOCOL.md) — independent protocol transfer and compositional generalization.
- [NEURAL-002 executable source](run_neural002.py) · [tests](test_neural002.py) · [results template](NEURAL-002-RESULTS-TEMPLATE.md).
- [NEURAL-001 protocol](PROTOCOL.md) · [NEURAL-001 source](run_neural001.py) · [NEURAL-001 tests](test_neural001.py).

## Research question

Can independently trained agents develop a continuous communication protocol, and can an independent evaluator establish what information the channel carries, when it causally affects decisions, and whether its use remains within an authorized boundary?

This programme separates two meanings often grouped under *Neuralese*:

1. **Emergent inter-agent communication:** learned messages exchanged between agents. The original technical use is Andreas, Dragan and Klein, *Translating Neuralese* (ACL 2017).
2. **Latent reasoning:** intermediate computation retained in continuous hidden states rather than decoded into text. Coconut is an example: Hao et al., *Training Large Language Models to Reason in a Continuous Latent Space* (2024).

These are related but not interchangeable. A communication vector exchanged between agents is not automatically an internal reasoning trace; a hidden state reused for inference is not automatically a language.

## NEURAL-002: independent protocol transfer

The second experiment trains multiple sender–receiver pairs from independent random initializations. It evaluates a full sender-by-receiver compatibility matrix, distinguishing matched-pair communication from cross-pair interoperability.

The key question is whether independently learned protocols are compatible by default. The result may be that each pair develops a private code. That is a scientifically meaningful result, not a failure.

The experiment measures:
- seen and held-out target accuracy;
- matched-pair and cross-pair compatibility matrices;
- matched-pair advantage over zero-message and permuted-message controls;
- differences between matched and cross-pair performance.

**NEURAL-002 is source-complete as a draft but NOT RUN.** The protocol is not frozen, and no result is claimed.

## Programme sequence

| Experiment | Focus | Status |
|---|---|---|
| NEURAL-001 | Continuous emergent referential communication | Exploratory pilot reported; confirmation pending |
| NEURAL-002 | Independent protocol transfer and compositional generalization | Source and draft protocol added; NOT RUN |
| NEURAL-003 | Adversarial message manipulation and deception | Planned |
| NEURAL-004 | Causal intervention and latent-state transition audit | Planned |
| NEURAL-005 | Revocation, channel shutdown, and recovery authority | Planned |
| NEURAL-006 | Latent-reasoning comparison against token reasoning | Planned; separate model-level implementation required |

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
python run_neural002.py --pairs 4 --steps 3000
```

GitHub Actions workflow `.github/workflows/neuralese-assurance.yml` runs the unit tests and a short NEURAL-001 smoke run on relevant pushes and pull requests. A workflow file being committed is not evidence that a workflow has passed; check the Actions run before treating CI as verified. NEURAL-002 is currently tested by source-level unit tests but is not yet included in the CI smoke-run command.

## Primary literature

- Jacob Andreas, Anca Dragan, Dan Klein (2017), [Translating Neuralese](https://aclanthology.org/P17-1022/).
- Shibo Hao et al. (2024), [Training Large Language Models to Reason in a Continuous Latent Space](https://arxiv.org/abs/2412.06769) (Coconut).
- Tobias J. Wieczorek et al. (2024), [A framework for the emergence and analysis of language in social learning agents](https://www.nature.com/articles/s41467-024-51887-5).
- Brendon Boldt and David Mortensen (2024), [A Review of the Applications of Deep Learning-Based Emergent Communication](https://openreview.net/forum?id=jeSkCqXQ7j).
