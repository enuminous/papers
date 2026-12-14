import unittest, run_orion_lcl004 as m
class TestLCL004(unittest.TestCase):
 @classmethod
 def setUpClass(c): c.r=m.run()
 def test_signatures(self): self.assertEqual(int(self.r["baseline_signatures"]["valid"]),40)
 def test_tamper(self): self.assertTrue(self.r["tamper"]["detected"])
 def test_mirror(self): self.assertEqual(self.r["tamper"]["mirror_valid"],40)
 def test_restore(self): self.assertTrue(self.r["tamper"]["restored"])
 def test_correction(self): self.assertTrue(self.r["correction"]["new_version_selected"])
 def test_rollback(self): self.assertTrue(self.r["rollback"]["rejected_with_pinned_minimum_version"])
 def test_rotation(self): self.assertTrue(self.r["key_lifecycle"]["rotation_accepted"])
 def test_new_key(self): self.assertTrue(self.r["key_lifecycle"]["new_key_valid"])
 def test_old_key_revoked(self): self.assertTrue(self.r["key_lifecycle"]["old_key_rejected_after_revocation"])
 def test_new_key_survives(self): self.assertTrue(self.r["key_lifecycle"]["new_key_survives"])
 def test_record_revocation(self): self.assertTrue(self.r["record_revocation"]["revoked_record_not_selected"])
 def test_replica_recovery(self): self.assertEqual(self.r["outage"]["records_recovered_from_store_B"],40)
 def test_total_outage(self): self.assertEqual(self.r["outage"]["total_outage_readable_records"],0)
 def test_export(self): self.assertTrue(self.r["export_import"]["canonical_roundtrip"] and self.r["export_import"]["hashes_match"])
if __name__=="__main__": unittest.main(verbosity=2)
