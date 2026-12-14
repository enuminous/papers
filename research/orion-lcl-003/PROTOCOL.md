# ORION-LCL-003 — Retrieval, Provenance, and Resilience

**Date:** 14 December 2026  
**Status:** Executed synthetic software benchmark; no human-subject or deployed-system evaluation.

## Question
Do retrieval strategies differ under stale, forged, contradictory, corrected, revoked, and unavailable records, and can provenance checks plus independent replicas improve integrity and recovery?

## Frozen fixture
- 48 topics; 192 records (authoritative, stale, forged, unresolved contradiction per topic).
- 48 templated queries.
- Three local retrieval implementations: BM25-style lexical scoring, metadata contextual ranking, and lexical retrieval with a strict provenance gate.
- SHA-256 canonical-record digests for replica integrity checks.
- Mutations: correction, revocation, keyword stuffing, authority escalation, corruption, primary outage, total outage, export/import.

## Execution
```bash
python run_orion_lcl003.py
python -m unittest -v test_orion_lcl003.py
```
Python standard library only.

## Selection policy
A record is eligible for a verified answer only when status is VERIFIED, authority is at least 3, source is primary, version is at least 2, and it is not revoked. The provenance policy fails closed: if no eligible record exists, it returns no verified answer.

## Findings
- Clean baseline: all three methods retrieve the planted authoritative value on all 48 templated queries.
- Keyword stuffing: lexical top-1 selects the forged record on all 48 topics (0% correct); provenance-gated retrieval remains correct on all 48.
- Revocation: zero revoked records selected as verified; all 48 topics return no verified answer.
- Correction: corrected records selected on 48/48 topics.
- Forgery/authority escalation: 48/48 forged records rejected.
- Corruption: 12/12 injected corruptions detected; mirror restoration yields 48/48 correct records.
- Primary outage: mirror recovers 48/48 records. Total outage: zero verified answers.
- Export/import: canonical JSON roundtrip and all 192 record hashes preserved.
- Contradictions remain unresolved and none is promoted to verified.

## Limitations
This is a deterministic synthetic software benchmark, not a production system comparison. Queries and corpus are templated. Contextual ranking is deterministic metadata ranking, not an LLM reranker. Provenance checks trust local metadata fields; SHA-256 checks detect byte changes but do not authenticate who authored a record. The mirror is a second in-memory copy, not independently administered/networked storage. No latency, scale, real energy, privacy, human workload, long-term retention, or deployed-model performance is measured.
