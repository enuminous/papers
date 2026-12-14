# ORION-LCL-004 — Validation Report

**Date:** 14 December 2026

The local implementation uses Ed25519 signed canonical records and SHA-256 integrity checks. It tests two separate local filesystem replicas, signed correction and revocation, key rotation and revocation, pinned rollback rejection, corruption restoration, outage recovery, and export/import.

| Check | Result |
|---|---:|
| Baseline signatures | 40/40 |
| Tampering | Detected |
| Mirror restore | Passed |
| Correction selection | Passed |
| Pinned rollback rejection | Passed |
| Key rotation | Passed |
| Old-key revocation | Passed |
| New-key signature | Valid |
| Record revocation | Fail-closed |
| Primary outage | 40/40 recovered |
| Total outage | 0 readable |
| Export/import | Canonical roundtrip |

**Interpretation:** The test demonstrates cryptographic integrity and recovery from a second local copy under this fixture. It does not demonstrate production-grade distributed resilience. Both directories are on one host; key and revocation state are local; rollback defense depends on an external version pin. Signatures authenticate a key's message, not the truth of the claim.

