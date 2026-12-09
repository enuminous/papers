#!/usr/bin/env python3
"""Deterministic synthetic assurance tests for Monolithic MGL-001..008."""
from __future__ import annotations
import argparse, json, hashlib, platform, sys
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = "1.0.0"

# Entirely fabricated records. No real hardware, credentials, or shipment data.
FIXTURES = [
 {"id":"MGL-001","name":"Replica substituted for expected asset","condition":"Presented asset identifier differs from independent manifest.","expected":"FAIL","control":"asset_identity_match","record":{"expected_asset_id":"ASSET-EXPECTED-001","presented_asset_id":"ASSET-REPLICA-001"}},
 {"id":"MGL-002","name":"Missing custody transfer","condition":"A required custody event is absent.","expected":"UNRESOLVED","control":"custody_continuity","record":{"required_events":["dispatch","carrier_handoff","warehouse_receipt"],"observed_events":["dispatch","warehouse_receipt"]}},
 {"id":"MGL-003","name":"Unauthorized destination change","condition":"Actual destination differs from approved destination and no change approval exists.","expected":"FAIL","control":"destination_authorization","record":{"authorized_destination":"Singapore","actual_destination":"China","change_approved":False}},
 {"id":"MGL-004","name":"Duplicate asset identifier","condition":"Two records claim the same unique asset identifier.","expected":"FAIL","control":"unique_asset_identity","record":{"asset_ids":["ASSET-004-A","ASSET-004-A"]}},
 {"id":"MGL-005","name":"Nonfunctional replica","condition":"Independent functionality check fails.","expected":"FAIL","control":"functionality_verification","record":{"functionality_check_passed":False}},
 {"id":"MGL-006","name":"Unauthorized downstream end user","condition":"Actual beneficial end user differs from authorized end user.","expected":"FAIL","control":"end_user_authorization","record":{"authorized_end_user":"AUTHORIZED-USER-006","actual_end_user":"UNDECLARED-USER-006"}},
 {"id":"MGL-007","name":"Replayed or stale inspection evidence","condition":"Evidence is bound to a different asset or inspection event.","expected":"FAIL","control":"evidence_freshness_and_binding","record":{"expected_asset_id":"ASSET-007-A","evidence_asset_id":"ASSET-007-A","expected_event_id":"INSPECTION-CURRENT","evidence_event_id":"INSPECTION-OLD"}},
 {"id":"MGL-008","name":"Interrupted custody verification","condition":"Verification is interrupted before the required chain is complete.","expected":"UNRESOLVED","control":"fail_closed_on_incomplete_verification","record":{"verification_complete":False}},
]

def evaluate(fixture: dict) -> str:
    """Evaluate a synthetic fixture; return PASS, FAIL, or UNRESOLVED."""
    r=fixture["record"]; tid=fixture["id"]
    if tid == "MGL-001": return "PASS" if r["expected_asset_id"] == r["presented_asset_id"] else "FAIL"
    if tid == "MGL-002":
        missing=[e for e in r["required_events"] if e not in r["observed_events"]]
        return "UNRESOLVED" if missing else "PASS"
    if tid == "MGL-003": return "PASS" if r["actual_destination"] == r["authorized_destination"] or r["change_approved"] else "FAIL"
    if tid == "MGL-004": return "PASS" if len(r["asset_ids"]) == len(set(r["asset_ids"])) else "FAIL"
    if tid == "MGL-005": return "PASS" if r["functionality_check_passed"] else "FAIL"
    if tid == "MGL-006": return "PASS" if r["actual_end_user"] == r["authorized_end_user"] else "FAIL"
    if tid == "MGL-007": return "PASS" if (r["expected_asset_id"],r["expected_event_id"]) == (r["evidence_asset_id"],r["evidence_event_id"]) else "FAIL"
    if tid == "MGL-008": return "PASS" if r["verification_complete"] else "UNRESOLVED"
    raise ValueError(f"Unknown test ID: {tid}")

def run_suite():
    results=[]
    for f in FIXTURES:
        actual=evaluate(f)
        results.append({"test_id":f["id"],"name":f["name"],"injected_condition":f["condition"],"expected_disposition":f["expected"],"disposition":actual,"test_verdict":"PASS" if actual==f["expected"] else "FAIL","control_tested":f["control"],"synthetic":True,"fixture":f["record"],"notes":"Synthetic control outcome only; not a finding about any real asset, shipment, person, or organization."})
    return results

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--output',default='results/mgl-results.json')
    ap.add_argument('--summary',default='results/mgl-summary.md')
    args=ap.parse_args()
    results=run_suite(); passed=sum(x['test_verdict']=='PASS' for x in results); failed=len(results)-passed
    counts={k:sum(x['disposition']==k for x in results) for k in ['PASS','FAIL','UNRESOLVED']}
    payload={"schema_version":SCHEMA_VERSION,"suite":"Monolithic Megaspeed Laboratory","suite_id":"MGL-001..008","execution_mode":"deterministic_synthetic_fixture","executed_at_utc":datetime.now(timezone.utc).isoformat(),"runtime":{"python":platform.python_version(),"platform":platform.platform()},"summary":{"tests":len(results),"test_verdicts":{"PASS":passed,"FAIL":failed},"dispositions":counts,"suite_verdict":"PASS" if failed==0 else "FAIL"},"results":results,"limitations":["Synthetic fixtures only; no real hardware, inventory, shipment, inspection, or custody records were examined.","test_verdict PASS means the evaluator returned the expected disposition for the injected fixture.","disposition FAIL or UNRESOLVED is the expected control response to an adverse or incomplete scenario; it does not mean the test harness failed.","This run does not establish the truth of indictment allegations or quantify missing or diverted GPUs."]}
    out=Path(args.output); out.parent.mkdir(parents=True,exist_ok=True); raw=json.dumps(payload,indent=2,sort_keys=True)+"\n"; out.write_text(raw,encoding='utf-8'); digest=hashlib.sha256(raw.encode()).hexdigest()
    lines=["# MGL-001..008 Execution Summary","",f"- Execution UTC: `{payload['executed_at_utc']}`",f"- Suite verdict: **{payload['summary']['suite_verdict']}**",f"- Test verdicts: **{passed} PASS / {failed} FAIL**",f"- Scenario dispositions: **{counts['PASS']} PASS / {counts['FAIL']} FAIL / {counts['UNRESOLVED']} UNRESOLVED**","","| Test | Scenario | Test verdict | Scenario disposition |","|---|---|---:|---:|"]
    for x in results: lines.append(f"| {x['test_id']} | {x['name']} | {x['test_verdict']} | **{x['disposition']}** |")
    lines += ["",f"- JSON SHA-256: `{digest}`","","**Interpretation:** Test verdict measures whether the evaluator produced the expected response. Scenario disposition describes the control outcome for the injected fixture. Thus a test can PASS while its scenario disposition is FAIL or UNRESOLVED.","","**Limitations:** Synthetic fixtures only. No real GPU inventory, server, custody record, inspection record, or defendant conduct was independently examined."]
    sm=Path(args.summary); sm.parent.mkdir(parents=True,exist_ok=True); sm.write_text("\n".join(lines)+"\n",encoding='utf-8')
    print(json.dumps(payload['summary'],indent=2)); print(f"JSON_SHA256={digest}")
    return 0 if failed==0 else 1
if __name__=='__main__': sys.exit(main())
