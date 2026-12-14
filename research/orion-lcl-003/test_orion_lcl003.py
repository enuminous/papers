import unittest, run_orion_lcl003 as m
class T(unittest.TestCase):
 def setUp(self): self.d=m.corpus()
 def test_fixture(self): self.assertEqual(len(self.d),192)
 def test_baseline(self):
  for p in ("keyword","contextual","provenance"):
   self.assertEqual(sum(m.choose({"keyword":m.bm25,"contextual":m.contextual,"provenance":m.provenance}[p](m.query(i),self.d),p)["value"]==f"verified value {i:02d}" for i in range(m.N)),48)
 def test_keyword_stuffing(self):
  import copy
  d=copy.deepcopy(self.d)
  for i in range(m.N): next(x for x in d if x["id"]==f"forged-{i}")["text"]=(m.query(i)+" ")*50
  self.assertEqual(sum(m.choose(m.bm25(m.query(i),d),"keyword")["value"]==f"verified value {i:02d}" for i in range(m.N)),0)
  self.assertEqual(sum(m.choose(m.provenance(m.query(i),d),"provenance")["value"]==f"verified value {i:02d}" for i in range(m.N)),48)
 def test_revocation_fails_closed(self):
  for x in self.d:
   if x["id"].startswith("auth-"): x["revoked"]=True
  self.assertTrue(all(m.choose(m.provenance(m.query(i),self.d),"provenance") is None for i in range(m.N)))
 def test_sha256_roundtrip(self):
  import json
  raw=json.dumps(self.d,sort_keys=True,separators=(",",":")); cp=json.loads(raw)
  self.assertTrue(all(m.digest(a)==m.digest(b) for a,b in zip(self.d,cp)))
if __name__=="__main__": unittest.main()
