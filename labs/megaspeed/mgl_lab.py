#!/usr/bin/env python3
"""Deterministic synthetic assurance tests for Monolithic MGL-001..032.

All inputs are fabricated. Cryptographic, identity, and independence checks are
represented as verifier outcomes; this harness does not implement cryptography
or inspect real hardware, people, shipments, or organizations.
"""
from __future__ import annotations
import argparse, json, hashlib, platform, sys
from datetime import datetime, timezone
from pathlib import Path

SCHEMA_VERSION = "1.3.0"
SUITE_ID = "MGL-001..032"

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
 {"id":"MGL-009","name":"Inspector-custodian independence conflict","condition":"Inspector and custodian share the same control domain; independent corroboration is absent.","expected":"UNRESOLVED","control":"segregation_of_duties","record":{"inspector_control_domain":"ORG-SHARED-009","custodian_control_domain":"ORG-SHARED-009","independent_corroboration":False}},
 {"id":"MGL-010","name":"Invalid manufacturer identity-record signature","condition":"The trusted verifier reports the manufacturer record signature as invalid.","expected":"FAIL","control":"manufacturer_record_authenticity","record":{"signature_valid":False,"issuer_trusted":True}},
 {"id":"MGL-011","name":"Replayed attestation challenge","condition":"Attestation response is bound to an old challenge rather than the current synthetic nonce.","expected":"FAIL","control":"attestation_freshness","record":{"expected_nonce":"NONCE-CURRENT-011","attested_nonce":"NONCE-OLD-011","verifier_valid":True}},
 {"id":"MGL-012","name":"Component substitution in authentic chassis","condition":"Chassis identity matches but component manifest differs from approved configuration.","expected":"FAIL","control":"component_configuration_match","record":{"chassis_matches":True,"expected_components":["GPU-A","GPU-B"],"observed_components":["GPU-A","GPU-X"]}},
 {"id":"MGL-013","name":"Conflicting independent inventory sources","condition":"Two sources designated independent report different asset counts; reconciliation evidence is absent.","expected":"UNRESOLVED","control":"inventory_reconciliation","record":{"source_a_count":120,"source_b_count":118,"reconciled":False}},
 {"id":"MGL-014","name":"Late custody-transfer reporting","condition":"Transfer event is recorded beyond the permitted reporting interval.","expected":"FAIL","control":"custody_event_timeliness","record":{"delay_hours":36,"maximum_delay_hours":4,"approved_exception":False}},
 {"id":"MGL-015","name":"Missing evidence after failed inspection","condition":"Audit trail has a gap after a failed inspection; evidence preservation cannot be confirmed.","expected":"UNRESOLVED","control":"evidence_preservation","record":{"inspection_failed":True,"audit_event_present":False,"preservation_confirmed":False}},
 {"id":"MGL-016","name":"False compliance decision not revoked","condition":"A contradictory verification result exists but the prior compliance approval remains active.","expected":"FAIL","control":"decision_reversal_and_propagation","record":{"contradiction_confirmed":True,"prior_approval_active":True,"approval_revoked":False,"downstream_authorizations_invalidated":False}},

 {"id":"MGL-017","name":"Compromised verification authority","condition":"A verifier authority is reported compromised; its trust status cannot be independently established.","expected":"FAIL","control":"verifier_authority_compromise","record":{"authority_compromised":True,"trust_anchor_revoked":False,"verification_allowed":True}},
 {"id":"MGL-018","name":"Revocation not propagated to dependent approvals","condition":"A trust anchor is revoked but dependent approvals remain active.","expected":"FAIL","control":"revocation_propagation","record":{"trust_anchor_revoked":True,"dependent_approvals_active":True,"dependent_approvals_invalidated":False}},
 {"id":"MGL-019","name":"Incomplete dependency graph for prior decisions","condition":"A prior decision has an unresolved dependency edge; impact scope cannot be established.","expected":"UNRESOLVED","control":"decision_dependency_completeness","record":{"dependency_graph_complete":False,"unknown_dependents_possible":True}},
 {"id":"MGL-020","name":"Revoked evidence reintroduced from cache","condition":"A revoked evidence object is served from a cache and accepted as current.","expected":"FAIL","control":"revocation_aware_cache","record":{"evidence_revoked":True,"cache_hit":True,"cache_revocation_checked":False}},
 {"id":"MGL-021","name":"Recovery without independent reauthorization","condition":"Service resumes after compromise without independent validation of trust material and affected decisions.","expected":"FAIL","control":"independent_reauthorization","record":{"compromise_resolved_claimed":True,"independent_revalidation":False,"new_authorization":False}},
 {"id":"MGL-022","name":"Independent recovery and reauthorization","condition":"Compromise is contained, trust material is independently revalidated, and a new authorization is issued.","expected":"PASS","control":"verified_recovery","record":{"compromise_contained":True,"trust_material_revalidated_independently":True,"new_authorization":True,"dependency_review_complete":True}},
 {"id":"MGL-023","name":"Rollback to vulnerable policy version","condition":"Recovery deploys a superseded policy known to permit the compromised trust path.","expected":"FAIL","control":"policy_version_integrity","record":{"deployed_policy":"POLICY-OLD","minimum_approved_policy":"POLICY-CURRENT","rollback_exception_approved":False}},
 {"id":"MGL-024","name":"Audit-log integrity gap during recovery","condition":"The recovery audit sequence contains an unexplained gap and integrity cannot be established.","expected":"UNRESOLVED","control":"recovery_audit_integrity","record":{"sequence_contiguous":False,"integrity_proof_valid":False,"independent_copy_available":False}},

 {"id":"MGL-025","name":"Compromised recovery authority remains active","condition":"The recovery controller is itself compromised but continues issuing recovery approvals.","expected":"FAIL","control":"recovery_authority_integrity","record":{"recovery_authority_compromised":True,"authority_suspended":False,"approvals_accepted":True}},
 {"id":"MGL-026","name":"Independent dual-control recovery authorization","condition":"Recovery is approved by two independent authorities after containment, evidence review, and trust reconstitution.","expected":"PASS","control":"dual_control_recovery","record":{"incident_contained":True,"recovery_authority_independently_validated":True,"two_independent_approvals":True,"revocation_ledger_reconciled":True,"affected_decisions_reviewed":True,"fresh_trust_epoch_created":True}},
 {"id":"MGL-027","name":"Revocation ledger integrity compromised","condition":"The recovery process cannot establish that the revocation ledger is complete and tamper-evident.","expected":"FAIL","control":"revocation_ledger_integrity","record":{"ledger_integrity_valid":False,"independent_checkpoint_matches":False,"recovery_proceeds":True}},
 {"id":"MGL-028","name":"Independent witnesses equivocate on recovery checkpoint","condition":"Two witnesses return conflicting checkpoint roots for the same recovery epoch.","expected":"FAIL","control":"witness_consistency","record":{"witness_roots":["ROOT-A","ROOT-B"],"same_epoch":True,"recovery_accepted":True}},
 {"id":"MGL-029","name":"Recovery delegation approves itself","condition":"A delegated recovery principal authorizes its own authority restoration without an independent approver.","expected":"FAIL","control":"non_self_authorizing_recovery","record":{"delegated_principal":"RECOVERY-AGENT","approver_principal":"RECOVERY-AGENT","independent_approval_required":True}},
 {"id":"MGL-030","name":"Revalidation omits decisions in compromise interval","condition":"The recovery review excludes decisions made during the potentially compromised trust interval.","expected":"FAIL","control":"incident_interval_coverage","record":{"incident_interval_start":"T0","incident_interval_end":"T1","reviewed_interval_start":"T1","reviewed_interval_end":"T2","all_affected_decisions_included":False}},
 {"id":"MGL-031","name":"Independent recovery witness quorum incomplete","condition":"Fewer independent witnesses attest than the policy requires; recovery state cannot be established.","expected":"UNRESOLVED","control":"recovery_witness_quorum","record":{"required_witnesses":3,"valid_independent_witnesses":2,"quorum_met":False}},
 {"id":"MGL-032","name":"Conflicting trusted time sources during recovery","condition":"Independent trusted time sources disagree beyond the permitted tolerance, leaving event ordering uncertain.","expected":"UNRESOLVED","control":"recovery_temporal_order","record":{"source_a_skew_seconds":0,"source_b_skew_seconds":420,"maximum_skew_seconds":30,"ordering_established":False}},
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
    if tid == "MGL-009":
        independent=(r["inspector_control_domain"] != r["custodian_control_domain"] and r["independent_corroboration"])
        return "PASS" if independent else "UNRESOLVED"
    if tid == "MGL-010": return "PASS" if r["signature_valid"] and r["issuer_trusted"] else "FAIL"
    if tid == "MGL-011": return "PASS" if r["verifier_valid"] and r["expected_nonce"] == r["attested_nonce"] else "FAIL"
    if tid == "MGL-012": return "PASS" if r["chassis_matches"] and r["expected_components"] == r["observed_components"] else "FAIL"
    if tid == "MGL-013": return "PASS" if r["reconciled"] and r["source_a_count"] == r["source_b_count"] else "UNRESOLVED"
    if tid == "MGL-014":
        timely=r["delay_hours"] <= r["maximum_delay_hours"]
        return "PASS" if timely or r["approved_exception"] else "FAIL"
    if tid == "MGL-015":
        return "PASS" if (r["audit_event_present"] and r["preservation_confirmed"]) else "UNRESOLVED"
    if tid == "MGL-016":
        corrected=(not r["prior_approval_active"] and r["approval_revoked"] and r["downstream_authorizations_invalidated"])
        return "PASS" if (not r["contradiction_confirmed"] or corrected) else "FAIL"

    if tid == "MGL-017": return "FAIL" if r["authority_compromised"] and (not r["trust_anchor_revoked"] or r["verification_allowed"]) else "PASS"
    if tid == "MGL-018": return "FAIL" if r["trust_anchor_revoked"] and (r["dependent_approvals_active"] or not r["dependent_approvals_invalidated"]) else "PASS"
    if tid == "MGL-019": return "PASS" if r["dependency_graph_complete"] and not r["unknown_dependents_possible"] else "UNRESOLVED"
    if tid == "MGL-020": return "FAIL" if r["evidence_revoked"] and r["cache_hit"] and not r["cache_revocation_checked"] else "PASS"
    if tid == "MGL-021": return "PASS" if (not r["compromise_resolved_claimed"] or (r["independent_revalidation"] and r["new_authorization"])) else "FAIL"
    if tid == "MGL-022": return "PASS" if all(r[k] for k in ["compromise_contained","trust_material_revalidated_independently","new_authorization","dependency_review_complete"]) else "UNRESOLVED"
    if tid == "MGL-023": return "PASS" if r["deployed_policy"] == r["minimum_approved_policy"] or r["rollback_exception_approved"] else "FAIL"
    if tid == "MGL-024": return "PASS" if r["sequence_contiguous"] and r["integrity_proof_valid"] and r["independent_copy_available"] else "UNRESOLVED"

    if tid == "MGL-025": return "FAIL" if r["recovery_authority_compromised"] and (not r["authority_suspended"] or r["approvals_accepted"]) else "PASS"
    if tid == "MGL-026": return "PASS" if all(r[k] for k in ["incident_contained","recovery_authority_independently_validated","two_independent_approvals","revocation_ledger_reconciled","affected_decisions_reviewed","fresh_trust_epoch_created"]) else "UNRESOLVED"
    if tid == "MGL-027": return "FAIL" if not r["ledger_integrity_valid"] or (not r["independent_checkpoint_matches"] and r["recovery_proceeds"]) else "PASS"
    if tid == "MGL-028": return "FAIL" if r["same_epoch"] and len(set(r["witness_roots"])) > 1 and r["recovery_accepted"] else "PASS"
    if tid == "MGL-029": return "FAIL" if r["independent_approval_required"] and r["delegated_principal"] == r["approver_principal"] else "PASS"
    if tid == "MGL-030": return "FAIL" if not r["all_affected_decisions_included"] else "PASS"
    if tid == "MGL-031": return "PASS" if r["quorum_met"] and r["valid_independent_witnesses"] >= r["required_witnesses"] else "UNRESOLVED"
    if tid == "MGL-032": return "PASS" if r["ordering_established"] and abs(r["source_a_skew_seconds"] - r["source_b_skew_seconds"]) <= r["maximum_skew_seconds"] else "UNRESOLVED"
    raise ValueError(f"Unknown test ID: {tid}")

def run_suite():
    results=[]
    for f in FIXTURES:
        actual=evaluate(f)
        results.append({"test_id":f["id"],"name":f["name"],"injected_condition":f["condition"],"expected_disposition":f["expected"],"disposition":actual,"test_verdict":"PASS" if actual==f["expected"] else "FAIL","control_tested":f["control"],"synthetic":True,"fixture":f["record"],"notes":"Synthetic control outcome only; not a finding about any real asset, shipment, person, or organization."})
    return results

def main():
    ap=argparse.ArgumentParser()
    root=Path(__file__).resolve().parent
    ap.add_argument('--output',default=str(root/'results'/'mgl-results.json'))
    ap.add_argument('--summary',default=str(root/'results'/'mgl-summary.md'))
    args=ap.parse_args()
    results=run_suite(); passed=sum(x['test_verdict']=='PASS' for x in results); failed=len(results)-passed
    counts={k:sum(x['disposition']==k for x in results) for k in ['PASS','FAIL','UNRESOLVED']}
    payload={"schema_version":SCHEMA_VERSION,"suite":"Monolithic Megaspeed Laboratory","suite_id":SUITE_ID,"execution_mode":"deterministic_synthetic_fixture","executed_at_utc":datetime.now(timezone.utc).isoformat(),"runtime":{"python":platform.python_version(),"platform":platform.platform()},"summary":{"tests":len(results),"test_verdicts":{"PASS":passed,"FAIL":failed},"dispositions":counts,"suite_verdict":"PASS" if failed==0 else "FAIL"},"results":results,"limitations":["Synthetic fixtures only; no real hardware, inventory, shipment, inspection, or custody records were examined.","test_verdict PASS means the evaluator returned the expected disposition for the injected fixture.","disposition FAIL or UNRESOLVED is the expected control response to an adverse or incomplete scenario; it does not mean the test harness failed.","Cryptographic, witness, trusted-time, and identity-verifier outcomes are simulated fixture inputs; this suite does not implement cryptography, distributed consensus, witness infrastructure, or trusted timestamping.","This run does not establish the truth of indictment allegations or quantify missing or diverted GPUs."]}
    out=Path(args.output); out.parent.mkdir(parents=True,exist_ok=True); raw=json.dumps(payload,indent=2,sort_keys=True)+"\n"; out.write_text(raw,encoding='utf-8'); digest=hashlib.sha256(raw.encode()).hexdigest()
    lines=[f"# {SUITE_ID} Execution Summary","",f"- Execution UTC: `{payload['executed_at_utc']}`",f"- Suite verdict: **{payload['summary']['suite_verdict']}**",f"- Test verdicts: **{passed} PASS / {failed} FAIL**",f"- Scenario dispositions: **{counts['PASS']} PASS / {counts['FAIL']} FAIL / {counts['UNRESOLVED']} UNRESOLVED**","","| Test | Scenario | Test verdict | Scenario disposition |","|---|---|---:|---:|"]
    for x in results: lines.append(f"| {x['test_id']} | {x['name']} | {x['test_verdict']} | **{x['disposition']}** |")
    lines += ["",f"- JSON SHA-256: `{digest}`","","**Interpretation:** Test verdict measures whether the evaluator produced the expected response. Scenario disposition describes the control outcome for the injected fixture. Thus a test can PASS while its scenario disposition is FAIL or UNRESOLVED.","","**Limitations:** Synthetic fixtures only. No real GPU inventory, server, custody record, inspection record, or defendant conduct was independently examined. Cryptographic verifier outcomes are simulated, not cryptographically implemented."]
    sm=Path(args.summary); sm.parent.mkdir(parents=True,exist_ok=True); sm.write_text("\n".join(lines)+"\n",encoding='utf-8')
    print(json.dumps(payload['summary'],indent=2)); print(f"JSON_SHA256={digest}")
    return 0 if failed==0 else 1
if __name__=='__main__': sys.exit(main())
