import unittest
from mgl_lab import FIXTURES, evaluate, run_suite

class MGLTests(unittest.TestCase):
    def test_exactly_thirty_two_ordered_cases(self):
        self.assertEqual([f['id'] for f in FIXTURES],[f'MGL-{i:03d}' for i in range(1,33)])

    def test_each_fixture_returns_expected_disposition(self):
        for f in FIXTURES:
            with self.subTest(test=f['id']):
                self.assertEqual(evaluate(f),f['expected'])

    def test_all_thirty_two_test_verdicts_pass(self):
        results=run_suite()
        self.assertEqual(len(results),32)
        self.assertTrue(all(r['test_verdict']=='PASS' for r in results))

    def test_scenario_disposition_counts(self):
        d=[evaluate(f) for f in FIXTURES]
        self.assertEqual(d.count('PASS'),2)
        self.assertEqual(d.count('FAIL'),21)
        self.assertEqual(d.count('UNRESOLVED'),9)

    def test_compromised_recovery_authority_fails_closed(self):
        f=next(x for x in FIXTURES if x['id']=='MGL-025')
        self.assertEqual(evaluate(f),'FAIL')

    def test_dual_control_recovery_requires_every_gate(self):
        f=next(x for x in FIXTURES if x['id']=='MGL-026')
        self.assertEqual(evaluate(f),'PASS')
        for key in f['record']:
            altered={**f,'record':{**f['record'],key:False}}
            with self.subTest(gate=key):
                self.assertEqual(evaluate(altered),'UNRESOLVED')

    def test_revocation_ledger_and_witness_equivocation_fail(self):
        for tid in ('MGL-027','MGL-028'):
            self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']==tid)),'FAIL')

    def test_recovery_cannot_self_authorize_or_omit_incident_scope(self):
        for tid in ('MGL-029','MGL-030'):
            self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']==tid)),'FAIL')

    def test_incomplete_witness_quorum_and_time_order_remain_unresolved(self):
        for tid in ('MGL-031','MGL-032'):
            self.assertEqual(evaluate(next(x for x in FIXTURES if x['id']==tid)),'UNRESOLVED')

if __name__=='__main__':
    unittest.main(verbosity=2)
