import unittest
from rb001 import make_rows, run, evaluate
import random


class RB001Tests(unittest.TestCase):
    def test_target_is_pairwise_equality(self):
        rows = make_rows(1000, random.Random(1))
        self.assertTrue(all(y == int(l == m) for l, m, y in rows))

    def test_each_marginal_is_not_the_target(self):
        rows = make_rows(20000, random.Random(2))
        for column in (0, 1):
            rates = []
            for value in range(4):
                subset = [r[2] for r in rows if r[column] == value]
                rates.append(sum(subset) / len(subset))
            self.assertTrue(all(0.20 < rate < 0.30 for rate in rates))

    def test_joint_intact_beats_single_views(self):
        report = run(20261211, 20000, 10000)["results"]
        self.assertGreater(
            report["joint_intact"]["balanced_accuracy"],
            report["language_only"]["balanced_accuracy"] + 0.30,
        )
        self.assertGreater(
            report["joint_intact"]["balanced_accuracy"],
            report["measurement_only"]["balanced_accuracy"] + 0.30,
        )

    def test_shuffled_control_loses_advantage(self):
        report = run(20261211, 20000, 10000)["results"]
        self.assertLess(
            abs(report["joint_shuffled_correspondence"]["balanced_accuracy"] - 0.5),
            0.08,
        )


if __name__ == "__main__":
    unittest.main()
