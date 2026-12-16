# Ledger schema (pilot)

The JSON shape is intentionally small and versioned. It is not yet a formal JSON Schema standard.

## Claim object

- `schema_version`: currently `0.1.0`.
- `claim_id`: stable identifier.
- `claim`: atomic proposition.
- `claim_type`: declared domain.
- `scope`: assumptions and boundaries.
- `status`: epistemic disposition.
- `evidence`: array of evidence objects, each with ID, description, source locator, and source kind.
- `assessments`: reviewer-specific records; disagreement is preserved.
- `history`: append-only transition events.

## Verification artifact

A verification artifact records method, outcome, scope, and locator. A model's prose assertion that it verified a claim is not itself an artifact.

## Transition event

Each event records from/to states, reason, evidence IDs, verification artifact IDs, timestamp, and actor. Production implementation should add cryptographic signatures, immutable storage, authorization, and schema migration controls.
