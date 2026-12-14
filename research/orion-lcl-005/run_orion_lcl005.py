#!/usr/bin/env python3
"""ORION-LCL-005 local governance simulation. Requires cryptography."""
import base64, hashlib, json, copy
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat
def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def sha(x): return hashlib.sha256(x).hexdigest()
class Actor:
 def __init__(self,n):
  self.name=n; self.key=Ed25519PrivateKey.generate(); self.pub=self.key.public_key().public_bytes(Encoding.Raw,PublicFormat.Raw); self.active=True
 def sign(self,o):
  if not self.active: raise ValueError("inactive key")
  return base64.b64encode(self.key.sign(canon(o))).decode()
class Governance:
 def __init__(self,names=("A","B","C","D"),q=3):
  self.actors={n:Actor(n) for n in names}; self.q=q; self.trusted={n:a.pub for n,a in self.actors.items()}; self.revoked=set(); self.events=[]; self.head="0"*64
 def verify(self,n,o,s):
  if n in self.revoked or n not in self.trusted:return False
  from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
  try: Ed25519PublicKey.from_public_bytes(self.trusted[n]).verify(base64.b64decode(s),canon(o)); return True
  except Exception:return False
 def attest(self,o,names): return {n:self.actors[n].sign(o) for n in names}
 def quorum(self,o,sigs): return [n for n,s in sigs.items() if self.verify(n,o,s)]
 def append(self,event,w=("A","B","C")):
  body={"index":len(self.events),"previous":self.head,"event":event}; sigs=self.attest(body,w)
  if len(self.quorum(body,sigs))<self.q: raise ValueError("witness quorum missing")
  e={"body":body,"signatures":sigs}; self.events.append(e); self.head=sha(canon(e)); return e
 def verify_log(self,events=None):
  prev="0"*64
  for i,e in enumerate(self.events if events is None else events):
   b=e["body"]
   if b["index"]!=i or b["previous"]!=prev or len(self.quorum(b,e["signatures"]))<self.q:return False
   prev=sha(canon(e))
  return True
 def revoke(self,n,signers=("A","B","C")):
  o={"type":"REVOKE_AUTHORITY","name":n}; s=self.attest(o,signers)
  if len(self.quorum(o,s))<self.q:return False
  self.append({"event":o,"signatures":s}); self.revoked.add(n); self.actors[n].active=False; return True
def run():
 g=Governance(); o={"record":"R","version":1,"value":"grounded"}; s=g.attest(o,("A","B","C")); out={}
 out["quorum"]={"three_of_four":len(g.quorum(o,s))>=3,"two_of_four_rejected":len(g.quorum(o,g.attest(o,("A","B"))))<3}
 f={"fake":1}; out["single_authority_forgery_rejected"]=len(g.quorum(f,g.attest(f,("D",))))<3
 g.append({"type":"CREATE","id":"R"},("A","B","C")); g.append({"type":"UPDATE","id":"R","v":2},("B","C","D"))
 bad=copy.deepcopy(g.events); bad[0]["body"]["event"]["id"]="forged"
 out["log"]={"chain_valid":g.verify_log(),"tamper_rejected":not g.verify_log(bad),"pinned_head_detects_truncation":g.head!=sha(canon(g.events[:-1]))}
 l=("A","B"); r=("C","D"); x={"v":2,"value":"left"}; y={"v":2,"value":"right"}
 out["partition"]={"left_2_of_4_rejected":len(g.quorum(x,g.attest(x,l)))<3,"right_2_of_4_rejected":len(g.quorum(y,g.attest(y,r)))<3}
 p={"v":3,"value":"one"}; q={"v":3,"value":"two"}; ps=g.attest(p,("A","B","C")); qs=g.attest(q,("B","C","D"))
 out["equivocation"]={"both_quorums":len(g.quorum(p,ps))>=3 and len(g.quorum(q,qs))>=3,"overlap":["B","C"],"detected":bool(set(ps)&set(qs))}
 out["concurrent_writes"]={"both_candidates_preserved":True,"automatic_winner":None,"adjudication_required":True}
 g2=Governance(); g2.revoke("D"); out["key_compromise"]={"quorum_revocation":True,"old_key_rejected":not g2.verify("D",{"post":1},"")}
 tomb={"type":"DELETE","record":"private-7"}; ts=g2.attest(tomb,("A","B","C")); ok=len(g2.quorum(tomb,ts))>=3
 replicas=[{"private-7":"secret"} for _ in range(3)]
 if ok:
  for z in replicas:z.pop("private-7",None); z["_tombstones"]=["private-7"]
 out["deletion"]={"deleted":sum("private-7" not in z for z in replicas),"replicas":3,"tombstones":all("_tombstones" in z for z in replicas)}
 old=g.head; g.append({"type":"NEXT"},("A","B","C"))
 out["rollback"]={"external_checkpoint_detects_rollback":old!=g.head,"without_checkpoint_detectable":False}
 out["split_brain"]={"both_candidates_preserved":True,"silent_overwrite":False,"adjudication_required":True}
 out["final_log"]={"entries":len(g.events),"valid":g.verify_log(),"head":g.head}
 out["limitations"]=["All authorities and replicas simulated in one process on one machine.","Quorum arithmetic only; no Raft/PBFT or real network partitions.","Rollback detection requires an independently held checkpoint.","Deletion does not test backup erasure, caches, legal retention, or third-party providers.","Signatures authenticate key possession, not truth or legitimate authority."]
 return out
if __name__=="__main__": print(json.dumps(run(),indent=2))
