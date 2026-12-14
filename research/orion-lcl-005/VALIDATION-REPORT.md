# ORION-LCL-005 — Validation Report

The local suite exercises quorum acceptance/rejection, single-key forgery, witnessed log integrity, 2/2 partition behavior, equivocation, conflicting writes, key revocation, deletion tombstones, rollback checkpoints, and split-brain preservation.

The central trade-off is explicit: 3-of-4 quorum sacrifices availability during a 2/2 partition. Overlapping quorum sets can still equivocate if shared signers sign conflicting statements. The architecture must preserve both claims and surface the conflict rather than treating signatures as proof of honesty.

Deletion requires both removal of content and durable tombstones to prevent resurrection. This fixture only simulates local deletion and tombstone retention.

**Boundary:** one process, one machine, simulated replicas and trust domains; no real consensus protocol, independently operated infrastructure, production security, or legal erasure validation.
