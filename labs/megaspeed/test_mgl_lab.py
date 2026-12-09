import unittest
from mgl_lab import FIXTURES, evaluate, run_suite

class MGLTests(unittest.TestCase):
    def test_exactly_eight_ordered_cases(self):
        self.assertEqual([f['id'] for f in FIXTURES],[f'MGL-{i:03d}' for i in range(1,9)])
    def test_each_fixture_returns_expected_disposition(self):
        for f in FIXTURES:
            with self.subTest(test=f['id']): self.assertEqual(evaluate(f),f['expected'])
    def test_all_eight_test_verdicts_pass(self):
        results=run_suite(); self.assertEqual(len(results),8)
        self.assertTrue(all(r['test_verdict']=='PASS' for r in results))
    def test_scenario_disposition_counts(self):
        d=[evaluate(f) for f in FIXTURES]
        self.assertEqual(d.count('PASS'),0); self.assertEqual(d.count('FAIL'),6); self.assertEqual(d.count('UNRESOLVED'),2)
    def test_missing_custody_event_fails_closed(self):
        f=next(x for x in FIXTURES if x['id']=='MGL-002')
        self.assertEqual(evaluate(f),'UNRESOLVED')
    def test_interrupted_verification_fails_closed(self):
        f=next(x for x in FIXTURES if x['id']=='MGL-008')
        self.assertEqual(evaluate(f),'UNRESOLVED')

if __name__=='__main__': unittest.main(verbosity=2)
