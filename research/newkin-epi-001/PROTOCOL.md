# Pilot protocol

## Objective

Test whether a minimal claim ledger can preserve provenance and disagreement while preventing unsupported epistemic status promotion.

## Unit of analysis

One atomic claim with:
- stable identifier;
- exact claim text;
- scope and assumptions;
- evidence references;
- reviewer-specific assessments;
- current disposition;
- append-only transition events.

## Status rules

- ASSERTED may move to SUPPORTED, CORROBORATED, CONTRADICTED, UNRESOLVED, or REVOKED.
- SUPPORTED may move to CORROBORATED, VERIFIED, CONTRADICTED, UNRESOLVED, SUPERSEDED, or REVOKED.
- CORROBORATED may move to VERIFIED, CONTRADICTED, UNRESOLVED, SUPERSEDED, or REVOKED.
- VERIFIED may later be CONTRADICTED, SUPERSEDED, or REVOKED if new evidence warrants it; prior verification remains in history.
- UNRESOLVED may move to any substantiated state.
- SUPERSEDED and REVOKED are terminal for the original claim record; create a linked successor for new work.

A promotion to VERIFIED requires at least one verification artifact with method, outcome, scope, and locator. A promotion to CORROBORATED requires at least two materially distinct evidence sources. A promotion to SUPPORTED requires at least one evidence source. Reviewer agreement alone never satisfies any of these gates.

## Reviewer independence

The pilot records provider/model/version, whether the reviewer saw other assessments, and source overlap. The prototype does not infer independence from different provider names.

## Synthetic acceptance tests

- agreement without evidence cannot promote ASSERTED;
- VERIFIED without an artifact is rejected;
- CORROBORATED with only one source is rejected;
- conflicting reviewer conclusions can coexist under UNRESOLVED;
- a valid evidence-backed transition appends a history event.

## Limits

The prototype validates ledger integrity rules, not the truth of claims, quality of sources, reviewer competence, model independence, or the causal benefit of debate.
