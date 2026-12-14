import unittest, run_orion_lcl005 as m
class T(unittest.TestCase):
 @classmethod
 def setUpClass(c): c.r=m.run()
 def test_quorum(self): self.assertTrue(self.r["quorum"]["three_of_four"] and self.r["quorum"]["two_of_four_rejected"])
 def test_forgery(self): self.assertTrue(self.r["single_authority_forgery_rejected"])
 def test_log(self): self.assertTrue(self.r["log"]["chain_valid"] and self.r["log"]["tamper_rejected"])
 def test_partition(self): self.assertTrue(all(self.r["partition"].values()))
 def test_equivocation(self): self.assertTrue(self.r["equivocation"]["both_quorums"] and self.r["equivocation"]["detected"])
 def test_conflict(self): self.assertIsNone(self.r["concurrent_writes"]["automatic_winner"])
 def test_key_revocation(self): self.assertTrue(self.r["key_compromise"]["old_key_rejected"])
 def test_deletion(self): self.assertEqual(self.r["deletion"]["deleted"],3)
 def test_rollback(self): self.assertTrue(self.r["rollback"]["external_checkpoint_detects_rollback"])
 def test_split_brain(self): self.assertTrue(self.r["split_brain"]["both_candidates_preserved"])
 def test_final_log(self): self.assertTrue(self.r["final_log"]["valid"])
if __name__=="__main__": unittest.main()
