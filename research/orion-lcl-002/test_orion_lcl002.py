"""Regression tests for ORION-LCL-002's deterministic fixture.

Run from this directory with:
    python -m unittest -v test_orion_lcl002.py

These tests validate fixture behavior only. They do not validate a deployed
retrieval service, real replica storage, human outcomes, or measured costs.
"""
import unittest
import run_orion_lcl002 as bench


class OrionLCL002Tests(unittest.TestCase):
    def task(self, i, contaminated=False):
        return {"fact_id": i, "contaminated": contaminated}

    def test_declared_arms_dispatch(self):
        for arm in bench.ARMS:
            with self.subTest(arm=arm):
                self.assertEqual(len(bench.run_arm(self.task(1), arm)), 5)

    def test_unknown_arm_rejected(self):
        with self.assertRaises(ValueError):
            bench.run_arm(self.task(1), "unknown")

    def test_internal_only_returns_one_quarter(self):
        hits = sum(bench.run_arm(self.task(i), "internal_only")[0] is not None
                   for i in range(bench.N_FACTS))
        self.assertEqual(hits, 60)

    def test_archive_two_thirds_contamination(self):
        correct = sum(bench.run_arm(self.task(i, i % 3 != 0), "archive")[1]
                      for i in range(bench.N_FACTS))
        self.assertEqual(correct, 80)

    def test_contextual_returns_constructed_current_value(self):
        for i in range(bench.N_FACTS):
            value, correct, _, provenance, context = bench.run_arm(
                self.task(i, True), "contextual")
            self.assertEqual(value, f"VALUE_{i:03d}")
            self.assertTrue(correct and provenance and context)

    def test_distributed_primary_returns_constructed_current_value(self):
        for i in range(bench.N_FACTS):
            value, correct, _, provenance, context = bench.run_arm(
                self.task(i, True), "distributed")
            self.assertEqual(value, f"VALUE_{i:03d}")
            self.assertTrue(correct and provenance and context)

    def test_distributed_outage_coverage_is_eighty_percent(self):
        hits = sum(bench.run_arm(self.task(i), "distributed", False)[0] is not None
                   for i in range(bench.N_FACTS))
        self.assertEqual(hits, 192)

    def test_outage_omits_every_fifth_fact(self):
        for i in range(bench.N_FACTS):
            missing = bench.run_arm(self.task(i), "distributed", False)[0] is None
            self.assertEqual(missing, i % 5 == 0)

    def test_archive_sensitivity_curve(self):
        observed = []
        for pct in (0, 25, 50, 75, 100):
            correct = sum(
                bench.run_arm(self.task(i, i / bench.N_FACTS < pct / 100),
                              "archive")[1]
                for i in range(bench.N_FACTS))
            observed.append(correct)
        self.assertEqual(observed, [240, 180, 120, 60, 0])

    def test_summary_hand_calculated_fixture(self):
        rows = [
            {"correct": True, "unsupported": False, "provenance": True,
             "cost": 1.0, "answerable": True},
            {"correct": False, "unsupported": True, "provenance": False,
             "cost": 3.0, "answerable": True},
        ]
        self.assertEqual(bench.summarize(rows), {
            "accuracy_pct": 50.0,
            "unsupported_assertion_pct": 50.0,
            "provenance_available_pct": 50.0,
            "mean_relative_cost": 2.0,
            "answer_coverage_pct": 100.0,
        })

    def test_outage_never_returns_wrong_nonempty_value(self):
        for i in range(bench.N_FACTS):
            value, correct, *_ = bench.run_arm(
                self.task(i), "distributed", False)
            if value is not None:
                self.assertTrue(correct)

    def test_cost_is_constant_within_each_arm(self):
        for arm in bench.ARMS:
            costs = {bench.run_arm(self.task(i), arm)[2]
                     for i in range(bench.N_FACTS)}
            self.assertEqual(len(costs), 1)

    def test_seed_is_metadata_not_randomization(self):
        # The fixture is deterministic; this test documents that the seed
        # currently does not drive an RNG or randomized assignment.
        self.assertEqual(bench.SEED, 20261214)


if __name__ == "__main__":
    unittest.main()
