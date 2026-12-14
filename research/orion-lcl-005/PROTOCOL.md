# ORION-LCL-005 — Independent Trust and Distributed Governance

**Date:** 14 December 2026. **Status:** Local cryptographic governance simulation.

## Design
Four Ed25519 authorities; 3-of-4 quorum; quorum-witnessed hash-linked event log; key revocation; partition and equivocation scenarios; concurrent conflicting updates; deletion tombstones; externally pinned log-head rollback detection.

## Run
```bash
python -m pip install cryptography
python run_orion_lcl005.py
python -m unittest -v test_orion_lcl005.py
```

## Findings
- 3-of-4 accepted; 2-of-4 and single-authority proposals rejected.
- Log chain validates; edited entries rejected.
- Neither side of a 2/2 partition can commit.
- Overlapping signers B and C can equivocate across two 3-of-4 quorums; the conflict is detectable.
- Concurrent conflicting updates are preserved for adjudication, not silently resolved.
- Quorum revocation disables a compromised authority.
- Deletion tombstone applied to all three simulated replicas.
- External pinned checkpoint detects rollback; without an independent checkpoint whole-log rollback may evade detection.

## Limitations
All authorities and replicas are simulated in one process on one machine. This is not a Raft/PBFT implementation, real network partition, independently administered trust domain, or production transparency service. Deletion does not establish backup erasure, cache expiry, legal retention, or third-party provider deletion. Signatures prove key possession, not truth or legitimate authority.
