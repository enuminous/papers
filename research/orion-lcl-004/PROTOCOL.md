# ORION-LCL-004 — Cryptographic Provenance and Storage Resilience

**Date:** 14 December 2026. **Status:** Synthetic local benchmark executed; 14 regression tests passed in the local implementation.

## Design
Python 3 + cryptography Ed25519 signatures over canonical JSON records; SHA-256 integrity digests; 40 versioned records; two distinct local filesystem directories; signed correction and record revocation; old-key-authorized key rotation; old-key revocation; pinned minimum-version rollback guard; corruption and outage simulation; canonical export/import.

## Reproduction
```bash
python -m pip install cryptography
python run_orion_lcl004.py
python -m unittest -v test_orion_lcl004.py
```

## Results
- 40/40 baseline signatures valid.
- Tampering detected; second copy remained valid; restoration succeeded.
- Signed correction selected; stale version rejected when a minimum version is pinned.
- Key rotation accepted; old key rejected after revocation; new-key signature remains valid.
- Record-level revocation prevents selection as verified.
- 40/40 records recovered from the second local store during primary outage; zero readable records during total outage.
- Canonical export/import passed.

## Limits
The stores are separate directories on one host, not independently administered machines. Keyring and revocation state are in-process. No HSM, transparency log, consensus, network partitions, concurrent writers, real provider failures, production load, privacy, energy, or human-subject evaluation. A signature proves that a key signed a payload; it does not prove truth or signer legitimacy. Rollback protection requires an externally pinned version.

## Next
LCL-005 should use independently administered hosts and trust roots; append-only signed revocation/rotation events; key-compromise recovery; split-brain and partition tests; deletion propagation; access control; blind non-templated queries; and production-like load measurements.
