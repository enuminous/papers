#!/usr/bin/env python3
"""ORION-LCL-004: Ed25519 provenance, key lifecycle, and two-store fault tests.
Requires Python 3.10+ and cryptography. Synthetic local benchmark only.
"""
import base64, hashlib, json, tempfile
from pathlib import Path
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey, Ed25519PublicKey
from cryptography.hazmat.primitives.serialization import Encoding, PublicFormat

def canon(x): return json.dumps(x,sort_keys=True,separators=(",",":"),ensure_ascii=False).encode()
def b64(x): return base64.b64encode(x).decode()
def unb64(x): return base64.b64decode(x.encode(),validate=True)
def digest(x): return hashlib.sha256(x).hexdigest()

class Keyring:
    def __init__(self): self.private={}; self.public={}; self.revoked=set()
    def add(self,k): self.private[k]=Ed25519PrivateKey.generate(); self.public[k]=self.private[k].public_key().public_bytes(Encoding.Raw,PublicFormat.Raw)
    def sign(self,k,p): return b64(self.private[k].sign(canon(p)))
    def verify(self,k,p,s):
        if k in self.revoked or k not in self.public: return False
        try: Ed25519PublicKey.from_public_bytes(self.public[k]).verify(unb64(s),canon(p)); return True
        except Exception: return False
    def rotate(self,old,new):
        self.add(new); p={"type":"KEY_ROTATION","old_key":old,"new_key":new,"new_public_key":b64(self.public[new])}
        return p,self.sign(old,p)
    def accept_rotation(self,p,s):
        if not self.verify(p["old_key"],p,s): return False
        self.public[p["new_key"]]=unb64(p["new_public_key"]); return True

def envelope(r,k,rid,ver,value,status="VERIFIED",supersedes=None):
    p={"record_id":rid,"version":ver,"value":value,"status":status,"source":"primary","key_id":k,"supersedes":supersedes}
    return {"payload":p,"signature":r.sign(k,p)}
def valid(r,e): return r.verify(e["payload"]["key_id"],e["payload"],e["signature"])
def write(path,items):
    Path(path).mkdir(parents=True,exist_ok=True)
    for e in items: (Path(path)/(e["payload"]["record_id"]+".json")).write_bytes(canon(e)+b"\n")
def read(path):
    p=Path(path)
    return [json.loads(x.read_text()) for x in sorted(p.glob("*.json"))] if p.exists() else []
def select(r,items,min_version=None):
    xs=[e for e in items if valid(r,e) and e["payload"]["status"]=="VERIFIED"]
    if not xs: return None
    x=max(xs,key=lambda z:z["payload"]["version"])
    return None if min_version is not None and x["payload"]["version"]<min_version else x

def run():
    r=Keyring(); r.add("issuer-v1")
    original=[envelope(r,"issuer-v1",f"topic-{i:03}",1,f"value-{i:03}") for i in range(40)]
    with tempfile.TemporaryDirectory() as td:
        root=Path(td); a=root/"store-A"; b=root/"store-B"; write(a,original); write(b,original)
        baseline=sum(valid(r,x) for x in read(a))
        damaged=json.loads((a/"topic-000.json").read_text()); damaged["payload"]["value"]="attacker-value"
        (a/"topic-000.json").write_bytes(canon(damaged)+b"\n")
        detected=not valid(r,read(a)[0]); mirror_valid=sum(valid(r,x) for x in read(b))
        (a/"topic-000.json").write_bytes((b/"topic-000.json").read_bytes())
        restored=valid(r,read(a)[0])
        b_records=read(b)
        export=canon(b_records); imported=json.loads(export)
        roundtrip=canon(imported)==export
        hash_match=sorted(digest(canon(x)) for x in b_records)==sorted(digest(canon(x)) for x in imported)
        a.rename(root/"store-A-offline"); recovered=sum(valid(r,x) for x in read(b))
        correction=envelope(r,"issuer-v1","topic-001",2,"corrected-value",supersedes="topic-001@1")
        write(a if a.exists() else root/"store-A-restored",[correction])
        selected=select(r,[original[1],correction])
        rollback=select(r,[original[1]],min_version=2) is None
        rot,rsig=r.rotate("issuer-v1","issuer-v2"); rotation=r.accept_rotation(rot,rsig)
        new=envelope(r,"issuer-v2","new-key",1,"new-key-value")
        new_valid=valid(r,new); r.revoked.add("issuer-v1")
        old_rejected=not valid(r,original[2]); new_survives=valid(r,new)
        tomb=envelope(r,"issuer-v2","topic-002",2,"","REVOKED",supersedes="topic-002@1")
        revoked_not_selected=select(r,[tomb]) is None
        (b).rename(root/"store-B-offline")
        result={
          "fixture":{"records":40,"stores":"two separate local filesystem directories","signature":"Ed25519","hash":"SHA-256"},
          "baseline_signatures":{"valid":baseline,"of":40},
          "tamper":{"detected":detected,"mirror_valid":mirror_valid,"restored":restored},
          "correction":{"new_version_selected":selected["payload"]["value"]=="corrected-value"},
          "rollback":{"rejected_with_pinned_minimum_version":rollback},
          "key_lifecycle":{"rotation_accepted":rotation,"new_key_valid":new_valid,"old_key_rejected_after_revocation":old_rejected,"new_key_survives":new_survives},
          "record_revocation":{"revoked_record_not_selected":revoked_not_selected},
          "outage":{"records_recovered_from_store_B":recovered,"of":40,"total_outage_readable_records":len(read(root/"no-stores"))},
          "export_import":{"canonical_roundtrip":roundtrip,"hashes_match":hash_match,"records":len(imported)},
          "limitations":["Stores are separate directories on one host, not independent machines or administrators.","Keyring and revocation state are in-process; no HSM or transparency log.","Rollback protection requires an externally pinned minimum version.","No network partition, concurrent writer, distributed consensus, production load, privacy or human-subject test.","A signature proves possession of a key and message integrity, not truth or authority."]
        }
        return result
if __name__=="__main__": print(json.dumps(run(),indent=2))
