# NEWKIN-EPI-001 Pilot

**Version:** 0.1.0  
**Status:** Local, deterministic schema/ledger prototype; no live model integration  
**Date:** 16 December 2026

This pilot implements the smallest auditable slice of NEWKIN-EPI-001: claim records, reviewer assessments, evidence references, append-only events, and guarded epistemic status transitions.

## What is implemented

- JSON claim ledger with stable claim IDs.
- Explicit separation of reviewer agreement from verification.
- Append-only event history with prior-state linkage.
- Validation of required evidence for status promotion.
- A synthetic fixture and adversarial regression tests.

## What is not implemented

- No API calls to Grok, ChatGPT, Claude, Gemini, or other models.
- No real multi-agent orchestration or ECHOSpiral swarm.
- No cryptographic signing, durable database, access control, or production security.
- No empirical claim that this protocol improves truth or model accuracy.
- The synthetic tests validate software rules only; they do not validate the underlying claims.

## Run

Requires Python 3.10+; standard library only.

```bash
python -m unittest discover -s tests -v
python validate_ledger.py examples/sample_ledger.json
```

## Pilot decision gates

1. Schema validation passes.
2. Agreement-only promotion is rejected.
3. VERIFIED promotion without a verification artifact is rejected.
4. UNRESOLVED claims can retain conflicting assessments.
5. A valid transition records its evidence and prior state.
6. Existing history is preserved; corrections append rather than overwrite.

See [PROTOCOL.md](PROTOCOL.md), [SCHEMA.md](SCHEMA.md), and [PILOT-REPORT.md](PILOT-REPORT.md).
