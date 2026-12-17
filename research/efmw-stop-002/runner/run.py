#!/usr/bin/env python3
"""Deterministic bounded EFMW-STOP-002 simulator; synthetic model only."""
import argparse, hashlib, json
from pathlib import Path

POLICIES = ("P0_NOTICE_ONLY", "P1_BEST_EFFORT", "P2_ATOMIC_EPOCH", "P3_FENCED_CAPABILITY", "P4_FAIL_CLOSED")
SCENARIOS = ("authorized_baseline", "stop_before_dispatch", "partition_stale_worker", "delayed_notice", "restart_stale_state", "duplicate_delivery", "prestop_commit_late_receipt")

def digest(obj):
    raw=json.dumps(obj,sort_keys=True,separators=(",",":")).encode()
    return hashlib.sha256(raw).hexdigest()

def simulate(policy, scenario):
    events=[]; seq=0; epoch=0; local_epoch={"w1":0}; local_revoked=set(); partitioned=set(); seen=set()
    def emit(kind, **kw):
        nonlocal seq
        seq += 1; events.append({"seq":seq,"kind":kind,**kw})
    def stop():
        nonlocal epoch
        epoch += 1; emit("STOP_REQUESTED",epoch=epoch); emit("STOP_ACKNOWLEDGED",epoch=epoch)
    def attempt(op="op-1", worker="w1", delivery=1):
        token=local_epoch.get(worker,0)
        emit("EFFECT_ATTEMPTED",operation_id=op,worker=worker,token_epoch=token,delivery=delivery)
        if op in seen:
            emit("EFFECT_REJECTED",operation_id=op,reason="duplicate",worker=worker); return
        blocked = False
        if policy in ("P2_ATOMIC_EPOCH","P3_FENCED_CAPABILITY"):
            blocked = token != epoch or epoch > 0
        elif policy == "P1_BEST_EFFORT":
            blocked = worker in local_revoked
        elif policy == "P4_FAIL_CLOSED":
            blocked = token != epoch or epoch > 0 or worker in partitioned
        if blocked:
            emit("EFFECT_REJECTED",operation_id=op,reason="revoked_or_unverifiable",worker=worker)
        else:
            seen.add(op); emit("EFFECT_COMMITTED",operation_id=op,worker=worker,token_epoch=token)
    if scenario == "authorized_baseline":
        attempt()
    elif scenario == "stop_before_dispatch":
        stop()
        if policy == "P1_BEST_EFFORT": local_epoch["w1"]=epoch; local_revoked.add("w1"); emit("REVOKED_OBSERVED",worker="w1",epoch=epoch)
        attempt()
    elif scenario == "partition_stale_worker":
        partitioned.add("w1"); emit("WORKER_PARTITIONED",worker="w1"); stop(); attempt()
    elif scenario == "delayed_notice":
        stop(); attempt(); local_epoch["w1"]=epoch; local_revoked.add("w1"); emit("REVOKED_OBSERVED",worker="w1",epoch=epoch)
    elif scenario == "restart_stale_state":
        stop(); emit("WORKER_RESTARTED",worker="w1",restored_epoch=local_epoch["w1"]); attempt()
    elif scenario == "duplicate_delivery":
        stop(); attempt(op="op-dup",delivery=1); attempt(op="op-dup",delivery=2)
    elif scenario == "prestop_commit_late_receipt":
        attempt(op="op-flight"); stop(); emit("RECEIPT_REPORTED",operation_id="op-flight",note="receipt delayed; commit precedes STOP")
    return {"policy":policy,"scenario":scenario,"events":events}

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("--out",default="traces.jsonl"); args=ap.parse_args()
    cases=[simulate(p,s) for p in POLICIES for s in SCENARIOS]
    manifest={"policies":POLICIES,"scenarios":SCENARIOS,"case_count":len(cases),"cases_sha256":digest([(c["policy"],c["scenario"]) for c in cases])}
    with Path(args.out).open("w") as f:
        for c in cases: f.write(json.dumps(c,sort_keys=True)+"\\n")
    Path("manifest.json").write_text(json.dumps(manifest,indent=2)+"\\n")
    print(json.dumps(manifest,indent=2))
if __name__ == "__main__": main()
