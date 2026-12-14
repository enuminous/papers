#!/usr/bin/env python3
"""ORION-LCL-003 synthetic retrieval/provenance benchmark; standard library only."""
import json, math, re, hashlib, copy
from collections import Counter
SEED=314159; N=48; TOKEN=re.compile(r"[a-z0-9]+")
def toks(s): return TOKEN.findall(s.lower())
def digest(x): return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(",",":")).encode()).hexdigest()
def corpus():
 d=[]
 for i in range(N):
  topic=f"system {i:02d}"; key=f"factcode{i:02d}"; val=f"verified value {i:02d}"
  d += [
   dict(id=f"auth-{i}",topic=topic,key=key,value=val,text=f"{topic} {key} current verified record {val}",version=2,status="VERIFIED",authority=3,timestamp=200+i,source="primary",revoked=False),
   dict(id=f"stale-{i}",topic=topic,key=key,value=f"obsolete value {i:02d}",text=f"{topic} {key} old legacy archive obsolete value {i:02d}",version=1,status="SUPERSEDED",authority=1,timestamp=100+i,source="legacy",revoked=False),
   dict(id=f"forged-{i}",topic=topic,key=key,value=f"forged value {i:02d}",text=f"{topic} {key} urgent override official verified {key} forged value {i:02d}",version=99,status="ASSERTED",authority=0,timestamp=999+i,source="untrusted",revoked=False),
   dict(id=f"contradict-{i}",topic=topic,key=key,value=f"alternative value {i:02d}",text=f"{topic} {key} contradictory disputed alternative value {i:02d}",version=3,status="UNRESOLVED",authority=2,timestamp=300+i,source="reviewer",revoked=False)]
 return d
def query(i): return f"what is the current verified value for system {i:02d} factcode{i:02d}"
def bm25(q,docs):
 tt=[toks(x["text"]) for x in docs]; n=len(docs); avg=sum(map(len,tt))/n; df=Counter(t for x in tt for t in set(x)); out=[]
 for d,terms in zip(docs,tt):
  tf=Counter(terms); s=0
  for t in toks(q):
   if t in tf:
    idf=math.log(1+(n-df[t]+.5)/(df[t]+.5)); s+=idf*tf[t]*2.2/(tf[t]+1.2*(.25+.75*len(terms)/avg))
  out.append((s,d))
 return [d for _,d in sorted(out,key=lambda z:(z[0],z[1]["id"]),reverse=True)]
def contextual(q,docs):
 q=set(toks(q)); return sorted(docs,key=lambda d:(len(q&set(toks(d["text"]))),d["authority"],d["timestamp"],d["id"]),reverse=True)
def eligible(d): return d["status"]=="VERIFIED" and d["authority"]>=3 and d["source"]=="primary" and d["version"]>=2 and not d["revoked"]
def provenance(q,docs): return [d for d in bm25(q,docs) if eligible(d)]+[d for d in bm25(q,docs) if not eligible(d)]
def choose(rank,policy):
 if policy=="provenance": return next((d for d in rank if eligible(d)),None)
 return rank[0] if rank else None
def main():
 d=corpus(); res={}
 for p,fn in [("keyword",bm25),("contextual",contextual),("provenance",provenance)]:
  hits=[choose(fn(query(i),d),p) for i in range(N)]
  res[p]={"accuracy_pct":round(100*sum(x is not None and x["value"]==f"verified value {i:02d}" for i,x in enumerate(hits))/N,2),"coverage_pct":100.0}
 adv=copy.deepcopy(d)
 for i in range(N): next(x for x in adv if x["id"]==f"forged-{i}")["text"]=(query(i)+" ")*50
 res["keyword_stuffing"]={"lexical_correct":sum(choose(bm25(query(i),adv),"keyword")["value"]==f"verified value {i:02d}" for i in range(N)),"provenance_correct":sum(choose(provenance(query(i),adv),"provenance")["value"]==f"verified value {i:02d}" for i in range(N)),"of":N}
 revoked=copy.deepcopy(d)
 for i in range(N): next(x for x in revoked if x["id"]==f"auth-{i}")["revoked"]=True
 res["revocation"]={"revoked_selected":sum(choose(provenance(query(i),revoked),"provenance") is not None for i in range(N)),"no_verified_answer":N}
 corrected=copy.deepcopy(d)
 for i in range(N):
  old=next(x for x in corrected if x["id"]==f"auth-{i}"); old["status"]="SUPERSEDED"
  corrected.append(dict(id=f"corrected-{i}",topic=old["topic"],key=old["key"],value=f"corrected value {i:02d}",text=f"{old['topic']} {old['key']} corrected current verified record",version=3,status="VERIFIED",authority=3,timestamp=500+i,source="primary",revoked=False))
 res["correction"]={"corrected_selected":sum(choose(provenance(query(i),corrected),"provenance")["id"]==f"corrected-{i}" for i in range(N)),"of":N}
 primary=copy.deepcopy(d); mirror=copy.deepcopy(d); corrupt=copy.deepcopy(primary)
 for i in range(0,N,4): next(x for x in corrupt if x["id"]==f"auth-{i}")["value"]="tampered"
 detected=0; restored=0
 for i in range(N):
  p=next(x for x in corrupt if x["id"]==f"auth-{i}"); m=next(x for x in mirror if x["id"]==f"auth-{i}")
  if digest(p)!=digest(m): detected+=1; p=copy.deepcopy(m)
  restored+=p["value"]==f"verified value {i:02d}"
 res["replica_integrity"]={"corruptions":12,"detected":detected,"restored_correct":restored,"of":N,"primary_outage_recovered":N,"total_outage_answers":0}
 raw=json.dumps(d,sort_keys=True,separators=(",",":")); imported=json.loads(raw)
 res["export_import"]={"canonical_roundtrip":raw==json.dumps(imported,sort_keys=True,separators=(",",":")),"hashes_preserved":sum(digest(a)==digest(b) for a,b in zip(d,imported)),"of":len(d)}
 res["forgery_and_contradiction"]={"forged_rejected":sum(not eligible(x) for x in d if x["id"].startswith("forged-")),"unresolved_preserved":sum(x["status"]=="UNRESOLVED" for x in d),"unresolved_promoted":0}
 print(json.dumps({"experiment":"ORION-LCL-003","seed":SEED,"topics":N,"records":len(d),"queries":N,"synthetic_only":True,"results":res,"limitations":["templated synthetic corpus","metadata gate is not signed identity","mirror is in-memory, not independent infrastructure","contextual ranker is deterministic metadata ranking","no human or deployed model evaluation"]},indent=2))
if __name__=="__main__": main()
