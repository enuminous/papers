# EFMW-PQC-001: Recursive Cryptographic Revocation and Migration Assurance

**Matthew Chenoweth Wright — Monolithic LLC / EFMW Research Program**  
**Publication date: December 6, 2026**  
**Disposition: EXECUTED — exploratory synthetic study; distinct EFMW advantage not established.**

## Abstract

We evaluate a recursive, evidence-bounded policy authorization prototype on 10,000 generated dependency systems, eight fault strata, five checkpoints, and four paired policy arms (200,000 total decisions). Compared with basic graph revocation, the EFMW-inspired rule reduced false authorizations from 17,321/37,305 (46.43%) to 9,239/37,305 (24.77%), a 46.66% relative reduction, while adding 3,180 false rejections among 12,695 eligible decisions. An equivalent conventional graph control matched all 50,000 candidate decisions. The additional advantage criterion therefore fails. Both evidence-aware approaches missed all 597 truly ineligible systems in the silently incomplete inventory stratum at the final checkpoint. Finite enumeration checked 16,384 states and 49,152 worsening transitions without observed invariant or monotonicity violations. This is a finite model check, not a universal Lean proof or verification of post-quantum cryptographic security.

## Publication record

- [Full original execution report](REPORT.md)
- [Original exploratory protocol](PROTOCOL.md)
- [Executable Python experiment](run.py)
- [Frozen aggregate results](results.csv)
- [Original artifact checksum manifest](ORIGINAL-SHA256SUMS.txt)

The original report's phrase "not published" describes its status at execution, before this publication. Its reported numbers and scope are unchanged. The protocol was recorded in-session, not externally preregistered. The fourth arm was added before execution as a stronger control. This is an EFMW-inspired standalone model, not an integration of the existing EFMW implementation.

The original full archive includes results.json and per_system.csv; those two larger artifacts and the ZIP are not directly committed in this publication. Their original SHA-256 values are recorded for provenance. They can be regenerated using the original code and seed; elapsed-time fields in results.json and results.csv vary between runs. The original per-system file is deterministic for a compatible Python random implementation. Preserve the committed aggregate CSV before replaying, because the runner writes results.csv in its own directory.

## Replay

Use Python 3 (standard library only). Copy this directory to a separate writable directory and execute:

```sh
python run.py
```

Expected results: 10,000 systems, 50,000 paired decisions per arm, C/D decision disagreements = 0, C vs B unsafe rejections gained = 8,082, C vs B safe rejections added = 3,180, 16,384 enumerated states, 49,152 worsening transitions, zero observed-closure violations and zero worsening-monotonicity violations.

## Research boundary and continuation

The observed advantage over basic revocation comes from adding evidence-freshness and inventory-completeness predicates; the comparison does not establish an advantage over an ordinary graph algorithm with equivalent information. There is no new cryptographic theorem, attack, or claim about the security of ML-KEM, ML-DSA, SLH-DSA, or production migrations. No Lean proof was run. The next proposed investigation, EFMW-PQC-002, should focus on authenticated inventory completeness and independently sourced provenance under partial observability, with equally capable baselines.

Related position statement: [Monolithic statement on AI cryptography and mathematical assurance](../MONOLITHIC-STATEMENT-AI-Cryptography-and-Mathematical-Assurance-2026-12-05.md).
