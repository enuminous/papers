#!/usr/bin/env python3
"""YM-GAP-001 exact logical diagnostics; not a Yang-Mills simulation."""
from fractions import Fraction
import json


def schur_complement(a: Fraction, b: Fraction, c: Fraction) -> Fraction:
    if a <= 0:
        raise ValueError("fine precision A must be positive")
    return c - b * b / a


def cutoff_gap(n: int) -> Fraction:
    if n < 0:
        raise ValueError("n must be nonnegative")
    return Fraction(1, n + 1)


def selected_channel_counterexample(n: int) -> dict:
    """Visible channel has threshold 1; omitted sector has energy 1/(n+1)."""
    return {
        "visible_channel_energy": Fraction(1, 1),
        "omitted_energy": cutoff_gap(n),
    }


def run() -> dict:
    fine_precision = Fraction(1, 1)
    coarse_precision = schur_complement(Fraction(1), Fraction(1), Fraction(1))
    sample_n = 99
    return {
        "package": "YM-GAP-001",
        "status": "ELEMENTARY_DIAGNOSTICS_ONLY",
        "fine_conditional_precision": str(fine_precision),
        "effective_coarse_precision": str(coarse_precision),
        "coarse_mode_is_massless": coarse_precision == 0,
        "cutoff_gap_at_n_99": str(cutoff_gap(sample_n)),
        "cutoff_gap_is_positive_at_n_99": cutoff_gap(sample_n) > 0,
        "visible_channel_energy": "1",
        "omitted_low_energy_at_n_99": str(selected_channel_counterexample(sample_n)["omitted_energy"]),
        "yang_mills_estimate_proved": False,
        "continuum_reconstruction_proved": False,
        "clay_problem_solved": False,
    }


if __name__ == "__main__":
    print(json.dumps(run(), indent=2))
