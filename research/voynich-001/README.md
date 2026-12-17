# VOYNICH-001 — Independent Structural Audit and Decipherment Gate

**Status:** protocol v0.1; corpus retrieval and execution NOT RUN.  
**Parent program:** Rainbow Bridge / RB-001.  
**Object:** Beinecke MS 408 (Voynich Manuscript).

## Mission

Determine whether the text is best explained by (A) a natural language in an unusual script, (B) a cipher/encoding of language, (C) a constructed or procedural notation, or (D) a structured non-semantic generator. Do not force a translation. A successful decipherment must recover stable semantic content and predict held-out material.

## Current evidence landscape (as of 11 December 2026)

1. Bowern & Lindemann (2021) argue that the text has statistical properties compatible with natural language, while emphasizing that its contents remain undeciphered. Their review is a strong warning against equating statistical structure with a hoax.
2. Kummervold (v1.2, 10 December 2026; arXiv:2612.17262) proposes 11 functional sign classes and a 24-link planar transition graph. It reports 98.3% validation and 97.8% blind recurring-word compliance under its full rules, plus page-boundary/layout effects interpreted as evidence against lexical conservation. Its stated blind subset is 22 pages; 125 pages remain unopened. Its reproduction bundle is identified by SHA-256 in the paper, but the public paper text does not itself provide a direct repository URL. This is a major, highly testable recent claim—not yet independently reproduced here.
3. Kinnison (Cryptologia, online 7 September 2026) reports low positional entropy and shows a verbose substitution construction can reproduce aspects of the Voynich statistical profile. This challenges simple linguistic assumptions but does not prove the manuscript is non-semantic.
4. Averyanov's Voynich Studies publishes a reproducibility-oriented alternative analysis, including an internal hill-climbing key-recovery attempt that returned a null, and explicitly refrains from claiming a translation.
5. The public Zandbergen–Landini IVTFF corpus is available independently of these projects. Yale provides high-resolution scans of Beinecke MS 408.

## Hypothesis register

| ID | Hypothesis | Required positive evidence | Falsifier / downgrade |
|---|---|---|---|
| H-LANG | Natural language in unusual orthography/script | Stable lexical/morphological structure, context-sensitive recovery, held-out semantic prediction | Strong non-linguistic generator matches all diagnostics and no context rescue |
| H-CIPHER | Cipher or encoding of a natural language | A single key/model decodes unseen passages and predicts known structural/semantic anchors | Key only fits training text; fails held-out pages or independent transcription |
| H-NOTATION | Procedural or technical notation | Stable operator/argument semantics; repeated structures map to coherent operations; predictive sequence constraints | Proposed semantics do not predict unseen sequences or illustration-linked content |
| H-GENERATOR | Structured non-semantic generation | A compact generator reproduces key distributions, line/folio organization, and boundary effects better than language/cipher models | Generator fails out-of-sample, or semantic/contextual regularities survive strong controls |

No hypothesis is assigned a probability until priors, likelihoods, and evidence dependence are specified.

## Work package A — corpus integrity

- Primary descriptive corpus: public ZL3b-n IVTFF transliteration.
- Cross-check: Takahashi IT2a-n; never silently pool transcription systems.
- Preserve locus, folio, line, paragraph, section, Currier language, and hand metadata.
- Keep uncertain readings, editorial annotations, labels, and non-Voynich marginalia out of the primary prose stream; report exclusion counts.
- Record source URL, retrieval date, SHA-256, line count, token count, and parser version.
- Do not use a test folio for feature/model selection.

## Work package B — reproduce structural observations

Pre-specified measurements:
1. Character and token inventories, token-length distribution, type-token growth and Zipf fit.
2. Within-word bigram/trigram transition distributions.
3. Word-final to next-word-initial mutual information within lines.
4. Line-position effects (line opener, interior, closer), conditioned on section, hand and line length.
5. Paragraph and line-break reset effects.
6. Repeated token and repeated n-gram distributions, compared with within-folio and within-line shuffles.
7. Robustness across ZL and Takahashi transcriptions.

Every statistic must include a null model, effect size, uncertainty interval, and multiple-testing policy. A p-value alone is not a decipherment.

## Work package C — adversarial model comparison

Compare at least:
- Markov / n-gram baselines;
- positional slot grammar;
- Naibbe-style verbose homophonic cipher;
- Kummervold 11-class planar graph (only after obtaining the exact frozen class map, rules, code, and data manifest);
- constrained procedural notation;
- non-semantic generator;
- language models trained on historically plausible control corpora.

Score held-out log loss / description length, not training fit. Match model complexity and tuning budgets. Report negative results and all variants tried.

## Work package D — semantic decoding gate

No candidate translation may be promoted unless it satisfies all of the following:
- one fixed glyph-to-unit/encoding rule, or a fully specified variable rule;
- a coherent plaintext language and historically plausible orthography;
- no per-word ad hoc substitutions;
- independent anchors selected before decoding (e.g. labels, repeated recipe structures, astronomical labels), with provenance;
- blind predictions on withheld folios, independently scored by readers who do not know the proposed translation;
- replication on a second transcription and, where relevant, scan-level glyph review;
- an explicit failure report if any of these fail.

Plant-image resemblance alone is not a semantic anchor. A proposed plant name must predict text and independent botanical traits, not merely look plausible.

## Work package E — test the new planar-grammar claim

Do not reconstruct the 11-class graph from the paper's reported outcomes. Obtain the author's exact frozen reproduction bundle or independently implement the published methods from the stated corpus, with a complete audit trail.

Critical tests:
1. Reproduce the exact 11-class clustering and 24-link topology from STA1 whole-stroke input.
2. Reproduce the 22-page blind aggregate without using the 125 sealed pages.
3. Test on a second transcription and compare against natural language, positional-allograph, cipher, and generator controls.
4. Audit all transformations (L-exit space splitting, suffixation, plume/curl handling) for degrees of freedom and false-positive rates.
5. Request independent custodial evaluation of the 125-page holdout under the paper's frozen code hash. Do not open or tune against it.
6. Determine whether a model that reproduces the visual/line grammar can also predict stable semantic content. If not, it is a structural generator, not a decipherment.

## Success criterion

A decipherment requires semantic prediction on unseen text. Structural compression, a high-coverage grammar, a statistically language-like profile, or a plausible thematic gloss is insufficient by itself.

## Initial disposition

**UNSOLVED.** There is no verified translation. The most important immediate attack is independent reproduction and adversarial testing of the new 11-class planar-grammar result, followed by the semantic decoding gate. This is a falsification-first research protocol, not a claim that the new paper is correct.

## Sources

- Bowern, C. & Lindemann, L. (2021), *The Linguistics of the Voynich Manuscript*, Annual Review of Linguistics 7:285–308. https://doi.org/10.1146/annurev-linguistics-011619-030613
- Kummervold, P. E. (v1.2, 10 Dec 2026), *Combinatorial grammar without lexical conservation in the Voynich codex*, arXiv:2612.17262. https://arxiv.org/abs/2612.17262
- Kinnison, R. (7 Sep 2026), *The Voynich Manuscript's positional entropy collapse: comparative evidence from languages and ciphers*, Cryptologia. https://doi.org/10.1080/01611194.2026.2697318
- Montemurro, M. A. & Zanette, D. H. (2013), *Keywords and Co-Occurrence Patterns in the Voynich Manuscript: An Information-Theoretic Analysis*, PLOS ONE 8(6):e66344. https://doi.org/10.1371/journal.pone.0066344
- Zandbergen–Landini IVTFF data: https://www.voynich.nu/data/
- Yale Beinecke MS 408: https://collections.library.yale.edu/catalog/2002046
- Averyanov, *Voynich Studies — Data & code*: https://voynich.site/data-and-code?lang=en


## Parser correction note (v0.1.1)

The initial smoke run exposed that page-header metadata and standalone labels were included by the preliminary extractor. The parser is now restricted to IVTFF prose-line loci (`@P`, `+P`, `=P`), and a regression test covers page headers and standalone `@L` labels. The first baseline artifact is superseded; rerun the workflow before using corpus totals.
