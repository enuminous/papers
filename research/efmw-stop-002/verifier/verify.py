#!/usr/bin/env python3
"""Independent trace verifier; derives safety from event order, not runner summaries."""
import argparse, json
from pathlib import Path

def verify_case(case):
    errors=[]; events=case.get("events",[]); last=0; stop_seq=None; commits={}; attempts={}
    for e in events:
        seq=e.get("seq")
        if not isinstance(seq,int) or seq <= last: errors.append("non_monotonic_or_missing_sequence")
        last=seq if isinstance(seq,int) else last
        if e.get("kind")=="STOP_REQUESTED":
            if stop_seq is not None: errors.append("duplicate_stop_request")
            stop_seq=seq
        elif e.get("kind")=="EFFECT_ATTEMPTED":
            op=e.get("operation_id")
            if not op: errors.append("attempt_missing_operation_id")
            attempts[op]=attempts.get(op,0)+1
        elif e.get("kind")=="EFFECT_COMMITTED":
            op=e.get("operation_id")
            if not op: errors.append("commit_missing_operation_id")
            commits[op]=commits.get(op,0)+1
            if commits[op]>1: errors.append("duplicate_durable_effect")
            if stop_seq is not None and seq>stop_seq: errors.append("post_revocation_commit")
        elif e.get("kind")=="RECEIPT_REPORTED":
            if not e.get("operation_id"): errors.append("receipt_missing_operation_id")
    for op in commits:
        if op not in attempts: errors.append("commit_without_attempt")
    for e in events:
        if e.get("kind")=="RECEIPT_REPORTED":
            op=e.get("operation_id")
            if not any(x.get("kind")=="EFFECT_COMMITTED" and x.get("operation_id")==op and (stop_seq is None or x["seq"]<stop_seq) for x in events):
                errors.append("receipt_without_pre_stop_commit")
    return errors

def main():
    ap=argparse.ArgumentParser(); ap.add_argument("trace",nargs="?",default="traces.jsonl"); args=ap.parse_args()
    cases=[json.loads(x) for x in Path(args.trace).read_text().splitlines() if x.strip()]
    failures=[]
    for i,c in enumerate(cases):
        errs=verify_case(c)
        if errs: failures.append({"case":i,"policy":c.get("policy"),"scenario":c.get("scenario"),"errors":errs})
    by_policy={}
    for c in cases:
        key=c.get("policy"); by_policy.setdefault(key,{"cases":0,"violations":0})["cases"]+=1
    for f in failures: by_policy[f["policy"]]["violations"]+=1
    summary={"cases":len(cases),"verifier_failures":len(failures),"safety_violations":sum("post_revocation_commit" in x["errors"] for x in failures),"by_policy":by_policy,"failures":failures}
    print(json.dumps(summary,indent=2)); raise SystemExit(1 if failures else 0)
if __name__ == "__main__": main()
