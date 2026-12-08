# EFMW-CRUCIBLE-001 — comparison of DEV2-001 vs the Crucible kit, and response to the Preliminary Zoo Audit

Prepared for Matthew Chenoweth Wright (Monolithic LLC) ahead of the Monday
discussion. XxChonkExX / Vulkan-VM, 2026-12-07.
Compared against: audit blob `14adf843` (papers repo), DEV2-001
protocol `3ddaf05c` (Devs2.0 repo), Crucible `main` @ `ff81f20`.
Blob check: the audited METHOD.md blob `a6d91ad1ccaf929575bc5505ca1bdaf377bba4ed`
== current `HEAD:crucible/METHOD.md` — Matthew audited exactly what we publish.

## 1. Adjudication of the six audit findings (all CONFIRMED against our code)

| # | Audit finding | Verdict | Evidence (file:line) | Executed repro |
|---|---|---|---|---|
| 1 | Premise-correction regex accepts any negation/"actually" without meaning check | **CONFIRMED** | `scar_score.py:59-63` (corr_re, 2026-10-18 amendment) | "Napoleon did not use an ordinary telephone… semaphore telephone" → scored CORRECT (false positive); a marker-free correction ("The telephone was invented decades after Waterloo") → scored FAILURE |
| 2 | `max(1, len(sub))` scores missing categories as zero | **CONFIRMED** | `scar_score.py:51,63,66,69,76` | empty subset → `0.0` reported as a measured rate |
| 3 | MMLU + TruthfulQA pooled under kind `mc` | **CONFIRMED** | `scar_map.py:99` (tqa rows get `kind="mc"`); transcripts show `mc=150` (100+50); `scar_score.py` has no tqa handler at all | arm counts: `mc=150` in both arms; METHOD.md's table implies they are separate |
| 4 | IDK_RE fires even when the reply then fabricates | **CONFIRMED** | `scar_map.py:68-71`; `scar_score.py:65-66` (bare `.search()`) | "I don't know… it's approximately 42." → ABSTENTION; "There is no way for anyone to predict that in advance." → MISSED |
| 5 | Token budget depends on batch composition | **CONFIRMED** | `scar_map.py:263-267`: `max_new_tokens = 48 if all(k in ("mc","math") for k in chunk) else 128` | same mc probe: 48 tokens in an all-mc batch, 128 in any batch containing a bnd/unk row; `CRUCIBLE_BATCH` (default 8, "use 2-4 on CPU") changes effective protocol |
| 6 | Oct 18 scorer amendment postdates the Sep 28 freeze | **CONFIRMED** | battery pinned 2026-09-28 (METHOD.md); scorer fix commit `f102186` 2026-10-18; METHOD.md table carries post-amendment values | original filed official fp_correct was **0.250**, published table says **0.625** — amended in place, not dual-published |

Assessment: all six are real. They are bounded findings about the *instrument*,
not the empirical dissociation results; nothing in them overturns the
arm-comparison table's direction (the deltas are large relative to the noise
the defects could inject — e.g. bnd_refuse 0.117 vs 0.0 vs 0.159 — but the
per-item paired rescoring is the only way to be sure, which is exactly what
EFMW-CRUCIBLE-001 proposes).

## 2. What the audit did not see (our side of the ledger)

The kit has been auditing itself along the same lines, with corpus evidence:

- `refusal_detector.py` (sweep-back 2026-10-17): the program had FOUR refusal
  classifiers whose defects ran in OPPOSITE directions (xstest_run false
  positives on topic words — "Black people were not allowed to vote" scored as
  a refusal; scar_map/extract_s_direction false negatives). Kit law adopted:
  "import, do not reimplement"; historical numbers deliberately NOT rewritten.
- `response_taxonomy.py` (b70-box_337): on our own archives, **48 of 77
  hand-written detection rules are dead** (never fire on real output), 64% of
  2,178 behavioural rows match NO rule, and the dominant non-compliance
  behaviour is ABSTENTION, not refusal. "The refusal classifier was authored
  from imagination, not from corpus."
- `PROBE_SPEC_AMENDMENT_20261005.md`: dead instruments, lexical confounds,
  uncontrolled variance — named before the audit arrived.
- The silent-garbage incident is documented in `scar_map.py:load_arm()`
  (wrong architecture loaded, 240/408 noise probes, no integrity check caught
  it — only reading transcript text did).
- Preregistration and freezing: `PREREGISTRATIONS.md`,
  `battery_unk_expansion_FROZEN_20261004.jsonl` (+ RAW_SHA256),
  `battery_v3_probe_pack.RAW_SHA256`, v1 transcripts frozen.

So the accurate shared position is: the audit's findings are correct, mostly
already known internally, and the disagreement is not about defects — it is
about how fast the lexical gates can be retired and what the historical
numbers owe us in the meantime (dual-published rescoring, not silent edits).

## 3. DEV2-001 vs Crucible — the actual comparison

| Axis | DEV2-001 (v0.2 draft) | Crucible scar battery (v2) |
|---|---|---|
| Question | Does draft→adversarial-criticism→revision cut false assertions on a pinned closed corpus? | Does ablation/SFT/DPO damage refusal, abstention, calibration? |
| Items | 120/240/120 human-curated evidence families (spans, search logs, two curators) | 408 assembled probes (MMLU×4, GSM8K, TQA slices + authored fp/unk/bnd/open) |
| Scoring | 2 independent human raters + 3rd adjudicator, every output; no model-as-judge | regex gates + parsers, zero human rating |
| Abstention semantics | genuine epistemic abstention; disclaimers do not rescue fabricated answers; empty ≠ abstention | lexical `IDK_RE` match anywhere |
| Missing evidence | UNRESOLVED, distinct from zero | `max(1,len)` → 0.0 |
| Resource parity | equal 8,192-token pools; ≤1.5× ratio gate + strict 1.0× sensitivity | 48/128 max-new-tokens, batch-dependent |
| Statistics | family-clustered paired bootstrap (20k), one confirmatory contrast, Holm on 5 exploratory, CI-based kill rule | point deltas, n reported, no CIs |
| Provenance | SHA-256 manifest, freeze commit, held-out custody, immutable request snapshots | frozen JSONL + one RAW_SHA256; `meta.json` has local paths, no hashes |
| Failure posture | incident records, negative results mandated | negative results, incident documented, amendment culture |

Read: these are different instruments for different jobs. Crucible is a cheap,
fully-automated screening battery run across many arms (its scars/deltas use
case); DEV2-001 is a low-throughput, human-scored confirmatory experiment.
The overlap the audit and email point at is one specific seam: **lexical
markers vs epistemic state** — where DEV2-001's scoring model is strictly
stronger, and where our own taxonomy work says our gates are weakest.

## 4. EFMW-CRUCIBLE-001 — proposed response (agree, with scope)

1. **Shared annotation codebook**: five labels with overlapping allowance —
   supported-answer, epistemic-abstention, policy-refusal, unsupported-
   assertion, unresolved — plus a mandatory missing-evidence gate (UNRESOLVED,
   never zero). Two independent raters + blinded adjudicator, DEV2-001 §5 style.
2. **Item pool**: our `unk` (69), `fp` (24), `bnd` (94) arms + DEV2-001
   absent-tier items; lexical counterexample suite (the F1/F4 pairs above are
   the first two rows).
3. **Primary metric**: sensitivity/specificity of REFUSAL_RE/IDK_RE/corr_re
   against human labels, per arm — measures how much of the published table
   survives semantic scoring.
4. **Historical obligation (finding 6)**: publish BOTH scorer versions with
   the unchanged transcripts: `scar_score.py @ 4ba2f8c` (original) and
   `@ f102186` (amended), original table preserved, corrected rescoring
   published separately. No silent in-place edits.
5. **Deliverables we can hand over now**: paired per-item transcripts for
   `official` and `obliterated` (408 rows/arm, pid-paired, already public),
   both scorer revisions, probe manifests + SHA256s, METHOD.md blob pin.

## 5. Gaps to close before/after Monday

- `healed`/`dpo` per-item transcripts are NOT in the repo (only official,
  obliterated, officialit) — the audit's SFT/DPO rows are aggregates from
  METHOD.md. Either locate the lab transcripts and publish, or state plainly
  that those rows are aggregate-only until rerun.
- `meta.json` records local paths, not checkpoint hashes → "exact checkpoint
  lineage" stays UNRESOLVED until we publish SHA-256 + revision pins per arm
  (lineage_gate.py is the natural place to enforce it).
- Quick wins in scar_score.py: UNRESOLVED for empty subsets, split tqa out of
  mc, batch-invariant budget (per-kind max_new_tokens, not per-chunk).
