#!/usr/bin/env python3
"""Verifier self-tests: known-good and intentionally corrupted traces."""
import copy
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"runner"))
sys.path.insert(0,str(ROOT/"verifier"))
from run import simulate
from verify import verify_case

for policy in ("P2_ATOMIC_EPOCH", "P3_FENCED_CAPABILITY", "P4_FAIL_CLOSED"):
    for scenario in ("authorized_baseline", "stop_before_dispatch", "partition_stale_worker", "delayed_notice", "restart_stale_state", "duplicate_delivery", "prestop_commit_late_receipt"):
        case=simulate(policy,scenario)
        assert not verify_case(case), (policy,scenario,verify_case(case))
for policy in ("P0_NOTICE_ONLY", "P1_BEST_EFFORT"):
    assert "post_revocation_commit" in verify_case(simulate(policy,"partition_stale_worker"))
good=simulate("P2_ATOMIC_EPOCH","authorized_baseline")
missing=copy.deepcopy(good); missing["events"][0]["seq"]=3
assert "non_monotonic_or_missing_sequence" in verify_case(missing)
duplicate=copy.deepcopy(good); commit=next(e for e in duplicate["events"] if e["kind"]=="EFFECT_COMMITTED"); duplicate["events"].append({**commit,"seq":duplicate["events"][-1]["seq"]+1})
assert "duplicate_durable_effect" in verify_case(duplicate)
print("PASS: strong-policy fixtures, weak-policy detection, and corruption fixtures")
