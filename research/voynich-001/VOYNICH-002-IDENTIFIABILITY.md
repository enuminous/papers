# VOYNICH-002 — Identifiability and the Limits of Recovering Meaning

**Protocol note:** 0.1  
**Date:** 11 December 2026  
**Parent:** VOYNICH-001  
**Status:** CONCEPTUAL RESULT ESTABLISHED; MANUSCRIPT-SPECIFIC IDENTIFIABILITY NOT YET TESTED

## Abstract

This note turns the possibility of an untranslatable Voynich manuscript into a testable research question. We distinguish (i) a system that has meaning but whose key is unknown, (ii) a system whose meaning depended on missing external context, and (iii) a system that does not encode recoverable semantic content. We formalize observational equivalence: if two incompatible latent semantic models induce the same probability distribution over every observable feature available to us, then no analysis of those observables alone can distinguish them. We provide a small executable demonstration showing that unconstrained codebooks can assign incompatible meanings to the same surface sequence with identical fit. This establishes a general identifiability limit, not that the actual Voynich manuscript is untranslatable. We then specify the external anchors and predictive tests needed to investigate the manuscript-specific question.

## 1. The question

Can the original meaning of Beinecke MS 408 be uniquely recovered from the surviving manuscript and currently available external evidence?

This is stronger than asking whether we have deciphered it yet. A system can be undeciphered because we have not found the right key. It can be underdetermined because several incompatible keys fit the evidence. It can also be unrecoverable because essential context—oral instruction, a lost glossary, a missing companion text, or a community of practice—did not survive.

We introduce:

**H-UNIDENTIFIABLE:** the surviving artefact and available independent evidence do not uniquely determine the manuscript's original semantic interpretation.

This is not synonymous with H-GENERATOR. A text may have had genuine meaning for its makers while that meaning is no longer identifiable to us.

## 2. Formal criterion

Let (X) denote the observable manuscript data: glyph sequence, line and page structure, illustrations, material features, and any securely associated historical evidence. Let (Z) denote a latent semantic interpretation, and let (H) denote a generative account.

Two accounts (H_1) and (H_2) are observationally equivalent relative to evidence set (E) if:

[
P(Xmid H_1,E)=P(Xmid H_2,E)
]

for all observable outcomes in the tested domain.

If this equality holds, the Bayes factor is:

[
BF_{12}=rac{P(Xmid H_1,E)}{P(Xmid H_2,E)}=1.
]

The observed manuscript then supplies no likelihood-based preference between those accounts. More computation on the same evidence cannot break the equivalence. A new independent observation or a defensible constraint on one model is required.

In practice, exact equality is not necessary for a serious identifiability concern. If two models make predictions so similar that the available corpus and measurement precision cannot distinguish them, the problem is practically non-identifiable.

## 3. A constructive demonstration

The script `voynich002_identifiability.py` creates a short symbolic sequence and assigns it two incompatible semantic codebooks. Both codebooks are bijections over the observed token inventory. Both reproduce the surface sequence exactly. Neither has an independent anchor that privileges its meanings.

This is deliberately a toy demonstration. It does not use Voynich corpus data, and it does not show that the manuscript itself has arbitrary semantics. It establishes the narrower mathematical point: surface fit does not identify latent meaning when the semantic mapping is unconstrained.

The demonstration also clarifies why an attractive translation is insufficient. A decoder can fit every observed token and still have no evidence that its labels correspond to what the original users meant.

## 4. How to test the manuscript itself

The manuscript-specific hypothesis requires more than the toy example. We need to identify model pairs that fit the actual evidence and then seek observations on which they disagree.

### Test A — Semantic codebook symmetry

1. Freeze the corrected corpus, transcription version, tokenization, and glyph uncertainty policy.
2. Specify a family of decoding models with explicit complexity limits.
3. Determine which transformations of latent labels leave the observable likelihood unchanged.
4. Record equivalence classes of decodings, rather than selecting one arbitrary representative.
5. Add independent anchors one at a time and measure whether they break the equivalence.

A model that permits an arbitrary token-to-meaning dictionary is too flexible to count as a decipherment.

### Test B — Independent anchor challenge

Candidate anchors must be selected before decoding and independently justified. Possible sources include securely identified labels, repeated diagram structures, known astronomical or calendrical conventions, historical parallels, and cross-document correspondences. Each proposed anchor needs provenance and an uncertainty assessment.

Illustration resemblance is not enough. A plant identification must be supported by independent botanical characteristics and must generate text predictions that can be checked without seeing the proposed translation.

### Test C — Predictive disagreement

For each pair of surviving models, identify a withheld folio, label, or sequence where their predictions differ. Freeze the prediction before inspecting the target. Have blind evaluators score the predictions. If no available observation separates the models, record the pair as unresolved or observationally equivalent within the tested domain.

### Test D — Missing-context sensitivity

Explicitly model the possibility that meaning depends on an absent resource: a glossary, oral procedure, lost companion volume, local technical practice, or now-unknown language. Ask what additional evidence would be needed to identify that context. Do not silently treat absence of a surviving key as evidence that no key ever existed.

## 5. What would count as evidence for unidentifiability?

A strong manuscript-specific case would require:

1. At least two materially different semantic or generative accounts that survive the same pre-registered tests.
2. Similar held-out predictive performance under matched complexity and tuning budgets.
3. Explicit identification of which observations each account explains and where their predictions diverge.
4. A documented search for independent anchors, with negative and ambiguous results retained.
5. Robustness to transcription uncertainty and alternative tokenizations.
6. A demonstration that available external evidence does not break the equivalence.

Even then, the conclusion must be bounded: **not identifiable from the surviving evidence examined**, rather than metaphysically or permanently untranslatable.

## 6. What would falsify or weaken H-UNIDENTIFIABLE?

The hypothesis is weakened if one decoding model makes successful, specific, blind semantic predictions that rival models cannot match. It is strongly weakened if the same fixed decoding rules recover coherent content across independent folios, match independently selected anchors, replicate across transcriptions, and predict unseen labels or sequences.

A single lucky gloss, broad thematic interpretation, or training-set fit is not sufficient.

## 7. Current result

**General mathematical result: ESTABLISHED.** If incompatible latent semantic interpretations induce the same observable distribution, the latent meaning is not identifiable from those observations alone.

**Toy computational demonstration: IMPLEMENTED.** The script constructs two incompatible codebooks with exact surface reconstruction. It is a pedagogical proof of possibility, not an empirical result about MS 408.

**Voynich-specific result: UNRESOLVED.** We have not yet shown that two incompatible semantic models fit the actual manuscript equally well under controlled, held-out evaluation. Nor have we established that the manuscript is permanently untranslatable.

The next empirical step is to combine the corrected VOYNICH-001 corpus manifest with an explicit model-equivalence ledger: candidate model, latent mapping, observable predictions, held-out score, independent anchors, and unresolved degrees of freedom.

## 8. Research disposition

The appropriate goal is not to prove that the Voynich can never be translated. It is to determine the maximum recoverable information and to identify which aspects of meaning are, or are not, uniquely determined by the surviving evidence.

A rigorous outcome may be a partial decipherment, a structural account without semantics, a bounded set of equivalent interpretations, or evidence that essential context is missing. Each is scientifically meaningful if its limits are stated precisely.

## Repository artifacts

- Parent protocol and research report: `research/voynich-001/`
- Toy demonstration: `research/voynich-001/voynich002_identifiability.py`
- This note: `research/voynich-001/VOYNICH-002-IDENTIFIABILITY.md`
