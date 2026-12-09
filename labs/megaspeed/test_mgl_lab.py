import unittest
from mgl_lab import FIXTURES, evaluate, run_suite

class MGLTests(unittest.TestCase):
    def test_exactly_twenty_four_ordered_cases(self):
        self.assertEqual([f['id'] for f in FIXTURES],[f'MGL-{i:03d}' for i in range(1,25)])
    def test_each_fixture_returns_expected_disposition(self):
        for f in FIXTURES:
            with self.subTest(test=f['id']): self.assertEqual(evaluate(f),f['expected'])
    def test_all_twenty_four_test_verdicts_pass(self):
        results=run_suite(); self.assertEqual(len(results),24)
        self.assertTrue(all(r['test_verdict']=='PASS' for r in results))
    def test_scenario_disposition_counts(self):
        d=[evaluate(f) for f in FIXTURES]
        self.assertEqual(d.count('PASS'),1); self.assertEqual(d.count('FAIL'),16); self.assertEqual(d.count('UNRESOLVED'),7)
    def test_fail_closed_and_revocation_controls(self):
        for tid,expected in [('MGL-002','UNRESOLVED'),('MGL-008','UNRESOLVED'),('MGL-017','FAIL'),('MGL-018','FAIL'),('MGL-019','UNRESOLVED'),('MGL-020','FAIL'),('MGL-024','UNRESOLVED')]:
            self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']==tid)),expected)
    def test_recovery_requires_independent_reauthorization(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-021')),'FAIL')
    def test_valid_recovery_requires_all_gates(self):
        f=next(x for x in FIXTURES if x['id']=='MGL-022')
        self.assertEqual(evaluate(f),'PASS')
        for key in f['record']:
            altered={**f,'record':{**f['record'],key:False}}
            self.assertNotEqual(evaluate(altered),'PASS')
    def test_vulnerable_policy_rollback_fails(self):
        self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']=='MGL-023')),'FAIL')

if __name__=='__main__': unittest.main(verbosity=2)
