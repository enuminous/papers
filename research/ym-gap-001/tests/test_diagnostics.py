import unittest
from fractions import Fraction
from diagnostics import (
    cutoff_gap,
    schur_complement,
    selected_channel_counterexample,
)


class TestYMGAP001(unittest.TestCase):
    def test_fine_fibre_coercivity_does_not_force_coarse_gap(self):
        self.assertEqual(Fraction(1), Fraction(1))  # A = 1 > 0
        self.assertEqual(
            Fraction(0),
            schur_complement(Fraction(1), Fraction(1), Fraction(1)),
        )

    def test_each_cutoff_gap_positive(self):
        for n in range(100):
            self.assertGreater(cutoff_gap(n), 0)

    def test_no_uniform_positive_lower_bound_on_sampled_sequence(self):
        self.assertLess(cutoff_gap(10_000), Fraction(1, 10_000))

    def test_selected_channel_can_miss_low_energy_sector(self):
        example = selected_channel_counterexample(99)
        self.assertEqual(Fraction(1), example["visible_channel_energy"])
        self.assertEqual(Fraction(1, 100), example["omitted_energy"])
        self.assertLess(example["omitted_energy"], example["visible_channel_energy"])


if __name__ == "__main__":
    unittest.main()
