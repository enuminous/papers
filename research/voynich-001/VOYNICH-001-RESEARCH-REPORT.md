# VOYNICH-001 — A Falsification-First Attempt to Analyze the Voynich Manuscript

**Research report:** 0.1  
**Date:** 11 December 2026  
**Research program:** Monolithic / *papers*  
**Repository workstream:** `research/voynich-001-falsification`  
**Status:** IN PROGRESS — NO DECIPHERMENT; CORRECTED CORPUS BASELINE PENDING

## Abstract

This report records our initial attempt to investigate the Voynich manuscript (Yale Beinecke MS 408) computationally. Rather than begin with a proposed translation, we framed the problem as a comparison among four broad explanations: natural language in an unusual script, an encoding or cipher, a procedural or technical notation, and a structured non-semantic generator. We created a falsification-first protocol, a preliminary parser for the public Zandbergen–Landini IVTFF transcription, unit tests, and a GitHub Actions workflow. The first smoke run exposed a parser defect: page-header metadata and standalone labels were being counted as prose. The parser was narrowed to IVTFF prose-line loci and regression tests were added. The initial numerical baseline is therefore superseded and must not be cited as a valid corpus result. A corrected run has not yet been verified. The current evidence supports the conclusion that the manuscript has strong, nontrivial statistical structure, but does not establish whether that structure encodes language, cipher text, notation, or a designed generator. We have not deciphered the manuscript.

## 1. Research question and scope

The question is not whether the Voynich text looks language-like, nor whether a proposed gloss can be made to resemble an illustration. The question is which generative account best predicts observations that were not used to construct it—and, ultimately, whether any proposed decoding predicts stable semantic content in unseen text.

The object of study is Beinecke MS 408, a fifteenth-century illustrated codex whose text remains undeciphered. This work is computational and documentary. It is not a palaeographic examination of the original artefact, a new historical attribution, or a claim to have recovered its language.

We set four competing hypotheses:

- **H-LANG — Natural language:** the text represents a natural language in an unusual script or orthography.
- **H-CIPHER — Cipher/encoding:** the text encodes a natural language through a substitution, homophonic, transposition, or other transformation.
- **H-NOTATION — Procedural or technical notation:** signs represent operations, quantities, categories, or structured instructions rather than ordinary prose.
- **H-GENERATOR — Structured non-semantic generation:** a compact set of rules generates text-like sequences without preserving ordinary lexical meaning.

These hypotheses are deliberately broad. They are not mutually exclusive in every possible hybrid model. We assign no posterior probabilities: priors, likelihoods, and dependence among observations have not been specified well enough to justify numerical Bayesian claims.

## 2. What the literature currently tells us

### 2.1 Statistical structure is not a translation

Bowern and Lindemann's 2021 review argues that several statistical properties of the Voynich text are compatible with natural language, while emphasizing that the manuscript remains undeciphered. This is an important caution: regularity does not prove a hoax, but language-like statistics do not by themselves identify a language or yield a translation.

### 2.2 A new planar-grammar hypothesis

Kummervold's version 1.2 paper, dated 10 December 2026, proposes that the script can be reduced to eleven functional sign classes governed by a 24-link planar transition graph. The paper reports high within-word structural predictability and recurring-vocabulary compliance on validation and a 22-page blind subset. It interprets several page-boundary and layout effects as evidence that scribes altered or truncated word distinctions to fit the physical page, and therefore argues for rule-governed visual composition rather than preservation of an encoded lexical text.

The paper's stated partition is particularly relevant to our protocol: 79 pages are used as open working material, 22 pages are evaluated as a blind subset, and 125 pages are described as remaining unopened. The paper identifies a reproduction bundle by SHA-256, but the public paper text available to us did not expose a direct public repository URL for that bundle. We have not independently reproduced its clustering, graph, transformation rules, or blind aggregate. Its reported percentages are the author's results, not our measurements.

This is a strong and testable structural hypothesis. It is not a decipherment. Even if its structural claims reproduce, the further claim that the text does not conserve lexical meaning requires its own tests.

### 2.3 Positional entropy and generator alternatives

Kinnison's 2026 *Cryptologia* paper reports unusually low positional entropy and rigid positional constraints, and describes a verbose substitution construction that reproduces aspects of the manuscript's statistical profile. Such results motivate comparisons with constrained ciphers and generators. A constructed model matching selected statistics does not establish that it generated the historical manuscript; it must compete on held-out evidence and matched complexity.

A separate 2026 analysis by Timm argues that static-system assumptions may be inadequate for a dynamic text. Other open computational projects have reported line-level constraints and have revised or withdrawn some earlier claims after testing against rival generators and external controls. We treat those projects as sources of candidate tests, not authorities whose conclusions can simply be adopted.

## 3. Our implementation

### 3.1 Corpus choice

The initial primary source is the public Zandbergen–Landini ZL3b-n IVTFF transcription. The protocol names Takahashi IT2a-n as a separate cross-check. Different transcription systems must remain separate robustness tracks; they must not be silently pooled as if they were independent witnesses or identical readings.

The intended provenance record includes source URL, retrieval date, raw-file SHA-256, byte count, parser version, line count, token count, and exclusions. Yale's digitized Beinecke MS 408 scans are the appropriate reference for later scan-level glyph review.

### 3.2 Preliminary parser and measurements

The runner in `research/voynich-001/voynich001.py` downloads or reuses a cached ZL3b-n file, extracts alphabetic EVA-like token strings from selected IVTFF prose loci, preserves folio and line grouping, and emits JSON. Its descriptive measurements include:

- folio, line, token, and type counts;
- type-token ratio and word-length distribution;
- character entropy and within-word bigram entropy;
- line-initial and line-final glyph distributions;
- mutual information between adjacent word-final and word-initial glyphs within extracted lines;
- frequent tokens and folio token counts.

These are preliminary descriptive measurements. The extractor is not a complete IVTFF parser. It does not resolve uncertain glyph readings, all editorial markup, Currier language, scribal hand, or the full distinction between labels and prose. The output cannot be treated as a linguistic classification or semantic result.

### 3.3 Initial parser defect and correction

The first smoke run revealed that the initial line matcher was too permissive. It matched page-header metadata and standalone labels in addition to prose-line loci. As a result, the first extracted counts and statistics were contaminated by material outside the intended prose stream.

The parser was subsequently restricted to IVTFF loci marked `@P`, `+P`, or `=P`, and regression tests were added to ensure that page headers and standalone `@L` labels are excluded. The correction is recorded in the repository history and in the protocol README.

**Disposition of the first run:** SUPERSEDED / INVALID AS A PROSE-CORPUS BASELINE. The first run's figures must not be reused as manuscript-wide prose statistics. The corrected parser's output has not yet been independently verified by a fresh successful workflow run. Therefore this report intentionally publishes no corrected corpus totals.

## 4. Reproducibility record

The work is tracked in the public repository branch and pull request:

- Branch: `research/voynich-001-falsification`
- Pull request: https://github.com/enuminous/papers/pull/8
- Initial protocol commit: `307b0790ad1a53352631729815b04ac114248d42`
- Initial runner commit: `2ad557ea18d3fd72bf4cd2ac7a332acc1ffc474b`
- Initial tests commit: `599cf7815da1729a93d7b9006fa34a52a63047d8`
- Initial workflow commit: `88e95537c0aab1391a1d1e7daf5e2046baea0d86`
- Parser correction commit: `60dc3cbd0b1cdb3d3a7638d58b9e20018aa7b9ad`
- Regression-test commit: `e108206c676f4ad5b3989003e5a62d4165a4cdee`
- README correction note commit: `a8d7e17e2d221d4eaebea53d1fa673a04486105e`

An earlier GitHub Actions run (run ID `48821711507`) completed successfully and uploaded an artifact. However, it ran before the parser correction and its baseline is superseded. A successful run of the corrected parser has not been confirmed in this report. The existence of passing tests on the earlier version does not validate the corrected corpus output.

The pull request remains open and unmerged at the time of writing. The commit list above documents the initial implementation and corrections; it is not a claim that the current workflow has passed end-to-end validation.

## 5. What we have learned so far

The findings should be separated by evidential status.

### 5.1 Established about our own attempt

1. A falsification-first research protocol now exists, with explicit competing hypotheses and a semantic decoding gate.
2. A preliminary, executable corpus runner and unit tests have been added to the repository.
3. The first parser was defective for the intended corpus definition: it included page metadata and standalone labels.
4. The defect was identified, the extractor was narrowed to prose-line loci, and regression tests were added.
5. The first baseline is invalid for the intended purpose. The corrected baseline remains pending.
6. No translation, plaintext, key, or semantic mapping has been recovered by this work.

### 5.2 Supported by external published work, but not independently reproduced by us

1. The manuscript exhibits substantial statistical and positional structure.
2. Some analyses find properties compatible with natural language; other analyses show that constrained generators and cipher constructions can reproduce selected statistical features.
3. Kummervold's recent paper offers a detailed, testable planar-grammar account and reports a limited blind evaluation while preserving a larger unopened subset.
4. These findings sharpen the research question but do not settle it. In particular, structural regularity and compression are not equivalent to semantic decoding.

### 5.3 Not established

- That the manuscript is natural language.
- That it is a cipher.
- That it is non-semantic or a hoax.
- That Kummervold's planar graph is independently reproducible.
- That the text is generated by any specific procedural notation or algorithm.
- That any proposed translation is correct.

## 6. Experimental plan

### A. Validate the corpus before interpreting it

1. Run the corrected parser from a clean environment against the published ZL3b-n source.
2. Record retrieval date, raw SHA-256, byte count, parser commit, test results, parsed folios/lines/tokens/types, and exclusion counts.
3. Inspect representative accepted and rejected lines against the IVTFF specification.
4. Cross-check selected loci against IT2a-n without merging the two transcriptions.
5. Freeze the corpus manifest and parser version before model comparison.

### B. Measure structure with explicit null models

Pre-specified measurements include token inventory, type-token growth, Zipf-like scaling, word-length distributions, within-word transitions, word-boundary mutual information, line-position effects, paragraph and line-break resets, and repetition under within-line and within-folio shuffles. Each reported effect should include a null model, effect size, uncertainty interval, and multiple-testing policy.

### C. Compare rival models under matched conditions

Compare Markov and n-gram baselines, positional slot grammars, Naibbe-style verbose homophonic ciphers, the Kummervold eleven-class planar graph, constrained procedural notation, non-semantic generators, and historically plausible language controls. Models should be evaluated on held-out material using predictive log loss or description length. Complexity, tuning budget, and preprocessing must be controlled. All attempted variants and negative results should be retained.

### D. Reproduce the planar-grammar claim

Obtain the exact frozen class map, rules, code, data manifest, and versioned reproduction bundle. Reconstructing a graph from reported outcome percentages would not be an independent reproduction. Preserve the stated 125-page unopened reserve. Reproduce the 11-class clustering and 24-link topology, the 22-page blind aggregate, and robustness on a second transcription. Audit the degrees of freedom in L-exit splitting, suffixation, plume/curl handling, and other transformations. If the exact bundle cannot be obtained, document that limitation and implement only what is fully specified, labelling it an independent approximation rather than an exact reproduction.

### E. Require semantic prediction before claiming a decipherment

A candidate decoding must specify a fixed glyph-to-unit or fully specified variable encoding rule, produce coherent language or operational semantics, avoid per-word ad hoc substitutions, and predict independently selected anchors on withheld folios. Blind readers should score predictions without being shown the proposed translation. The result must replicate on a second transcription and, where relevant, be checked against Yale scans. A model that predicts form but not meaning may be a structural account; it is not a decipherment.

## 7. Decision rules

The project uses four outcome labels:

- **PASS:** the pre-registered test is met under its stated conditions.
- **FAIL:** the test contradicts the specified claim or fails its pre-registered threshold.
- **UNRESOLVED:** evidence is incomplete, ambiguous, underpowered, or not independently reproducible.
- **N/A:** the test does not apply to the hypothesis or available data.

A missing reproduction bundle is not a failed theory; it is an unresolved reproducibility dependency. A parser bug is not evidence about the manuscript; it is a failure of our measurement pipeline. A successful unit test is not evidence of decipherment.

## 8. Current disposition

**Overall status: UNSOLVED.**

Our most concrete discovery so far is about the research process, not the manuscript: the first extraction was not measuring only prose, and the error had to be corrected before its statistics could be trusted. We have established a reproducible direction of travel and a set of adversarial tests. We have not yet established a clean corrected corpus baseline, reproduced the new planar grammar, selected among the four hypotheses, or recovered semantic content.

The next milestone is therefore modest but essential: a clean, independently inspected corpus run with a frozen manifest. Only after that should model comparisons be treated as evidence.

## References

1. Bowern, C. & Lindemann, L. (2021). “The Linguistics of the Voynich Manuscript.” *Annual Review of Linguistics* 7: 285–308. https://doi.org/10.1146/annurev-linguistics-011619-030613
2. Kummervold, P. E. (v1.2, 10 December 2026). “Combinatorial Grammar Without Lexical Conservation in the Voynich Codex.” arXiv:2612.17262. https://arxiv.org/abs/2612.17262
3. Kinnison, R. (published online 7 September 2026). “The Voynich Manuscript's Positional Entropy Collapse: Comparative Evidence from Languages and Ciphers.” *Cryptologia*. https://doi.org/10.1080/01611194.2026.2697318
4. Timm, T. (published online 7 September 2026). “The Challenge of Analyzing a Dynamic Text: Why the Voynich Manuscript Resists Conventional Interpretation.” *Cryptologia*. https://doi.org/10.1080/01611194.2026.2693462
5. Zandbergen–Landini IVTFF corpus. https://www.voynich.nu/data/
6. Yale University Beinecke Rare Book & Manuscript Library, MS 408. https://collections.library.yale.edu/catalog/2002046
7. Averyanov, V. “Voynich Studies — Data & Code.” https://voynich.site/data-and-code?lang=en
8. “Voynich Manuscript Computational Analysis” (open project; current review and evidence ledger). https://github.com/epilectrik/voynich
9. Yoshida, K. (12 August 2026). “Multiscale Structural Constraints in the Voynich Manuscript: A Falsifiable Generative-Modeling Audit.” https://github.com/seeton/Voynich-public/blob/main/paper/voynich-multiscale-structural-model.md

## Repository artifacts

- Protocol and hypothesis register: `research/voynich-001/README.md`
- Corpus runner: `research/voynich-001/voynich001.py`
- Unit tests: `research/voynich-001/test_voynich001.py`
- GitHub Actions workflow: `.github/workflows/voynich-001.yml`
