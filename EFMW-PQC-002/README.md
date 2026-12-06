# EFMW-PQC-002 — Cryptographic Assurance Under Incomplete Observability

**Matthew Chenoweth Wright — Monolithic LLC / EFMW research program**  
**Published:** December 6, 2026  
**Disposition:** EXECUTED; conditional assurance result supported in the synthetic model; distinct advantage over equivalent conventional quorum not established.

## Abstract

This exploratory synthetic follow-up to [EFMW-PQC-001](../EFMW-PQC-001) examines complete, current manifest corroboration across three modeled sources. Ten thousand generated systems, five checkpoints and five matched policy arms yield 250,000 authorization decisions. Compared with current single-source assurance, the EFMW-inspired quorum reduces false authorization from 10,422/18,789 (55.47%) to 4,191/18,789 (22.31%), while reducing false rejection from 4,281/31,211 (13.72%) to 2,257/31,211 (7.23%). An equivalent independently implemented conventional quorum algorithm matches all 50,000 dispositions. All 37,000 decision situations satisfying the two-truthful-current-records assumption agree with the complete-graph oracle. The candidate and conventional quorum fail under two correlated false reporters, and every arm fails under unanimous common-mode blindness. These results concern the modeled evidence policy, not real post-quantum cryptographic security.

## Artifacts

- [Original research report](REPORT.md)
- [Original exploratory protocol](PROTOCOL.md)
- [Executable Python source](run.py)
- [Original aggregate results](results.csv)
- [Original SHA-256 manifest](SHA256SUMS.txt)

The original report's prepublication status language is preserved as a historical record. The protocol was recorded before execution in-session, not externally preregistered. The four source research artifacts and manifest are preserved without numerical or editorial modification. The manifest covers the original archive, including results.json, per_decision.csv and execution.log, which are not committed here. The original complete ZIP remains a separate artifact. Raw deterministic decision records can be regenerated using the original runner and compatible Python version. Elapsed-time measurements naturally differ between replays.

## Reproduction

Copy the directory into a separate writable location; the script overwrites its output CSV and JSON files. Use Python 3.13.5 (standard library only).

```sh
python run.py
```

Expected counts: 10,000 systems, 50,000 checkpoints, 250,000 arm decisions; 6,231 fewer unsafe authorizations than the current single-source arm; 2,024 net fewer false rejections; zero C/D disposition mismatches; 8,000 local vote configurations and 262,144 bounded graph configurations checked; zero candidate errors in the 37,000 checkpoints satisfying the specified trust bound. The original same-environment replay matched all deterministic JSON fields and reproduced the per-decision CSV byte-for-byte; this is not external replication.

## Limits and next investigation

No actual cryptographic signatures, authenticated independence, PQC primitives, production migration, or universal Lean proof were tested. The standard quorum/reachability theorem is conditional on truthful complete current manifests, stable snapshots and known authoritative epoch, and is not claimed as novel mathematics. The next proposed experiment, EFMW-PQC-003, addresses recursively traced provenance and common-mode evidence failure, with equally informed conventional controls. No evidence in this experiment establishes superior EFMW decision quality over the equivalent baseline.
