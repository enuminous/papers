import unittest
from mgl_lab import FIXTURES, evaluate, run_suite

class MGLTests(unittest.TestCase):
    def test_exactly_sixteen_ordered_cases(self):
        self.assertEqual([f['id'] for f in FIXTURES],[f'MGL-{i:03d}' for i in range(1,17)])
    def test_each_fixture_returns_expected_disposition(self):
        for f in FIXTURES:
            with self.subTest(test=f['id']): self.assertEqual(evaluate(f),f['expected'])
    def test_all_sixteen_test_verdicts_pass(self):
        results=run_suite(); self.assertEqual(len(results),16)
        self.assertTrue(all(r['test_verdict']=='PASS' for r in results))
    def test_scenario_disposition_counts(self):
        d=[evaluate(f) for f in FIXTURES]
        self.assertEqual(d.count('PASS'),0); self.assertEqual(d.count('FAIL'),11); self.assertEqual(d.count('UNRESOLVED'),5)
    def test_missing_custody_event_fails_closed(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-002')),'UNRESOLVED')
    def test_interrupted_verification_fails_closed(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-008')),'UNRESOLVED')
    def test_shared_inspector_custodian_domain_is_unresolved(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-009')),'UNRESOLVED')
    def test_invalid_manufacturer_signature_fails(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-010')),'FAIL')
    def test_stale_attestation_nonce_fails(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-011')),'FAIL')
    def test_component_mismatch_fails_even_with_matching_chassis(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-012')),'FAIL')
    def test_conflicting_inventory_remains_unresolved(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-013')),'UNRESOLVED')
    def test_late_transfer_without_exception_fails(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-014')),'FAIL')
    def test_missing_failed_inspection_evidence_is_unresolved(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-015')),'UNRESOLVED')
    def test_false_approval_requires_revocation_and_invalidation(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-016')),'FAIL')

if __name__=='__main__': unittest.main(verbosity=2)
