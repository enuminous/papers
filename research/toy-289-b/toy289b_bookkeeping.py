"""Toy 289-B: specification-level homology and assimilation bookkeeping.

This script does not construct curves or calculate homology from geometry.
It checks only the algebraic bookkeeping rules stated in the companion paper.
"""

from dataclasses import dataclass
from collections import Counter
from typing import Optional, Tuple

Winding = Tuple[int, int, int]
ALLOWED = {"string", "knot", "bead", "bubble"}


@dataclass(frozen=True)
class Cycle:
    winding: Winding
    labels: Tuple[str, ...]

    def __post_init__(self):
        if len(self.winding) != 3:
            raise ValueError("winding must have three integer components")
        if not all(isinstance(n, int) for n in self.winding):
            raise TypeError("winding components must be integers")
        if not set(self.labels).issubset(ALLOWED):
            raise ValueError("unknown state label")


def add_winding(*vectors: Winding) -> Winding:
    return tuple(sum(v[i] for v in vectors) for i in range(3))


def assimilate_labels(cycle: Cycle) -> Cycle:
    """Relabel knot/bead/bubble segments as string; preserve carrier class."""
    labels = tuple(
        "string" if state in {"knot", "bead", "bubble"} else state
        for state in cycle.labels
    )
    return Cycle(cycle.winding, labels)


def homologous_reconnection(
    cycle_a: Cycle, cycle_b: Cycle, new_labels: Tuple[str, ...]
) -> Cycle:
    """Represent a reconnection assumed to preserve total homology."""
    return Cycle(add_winding(cycle_a.winding, cycle_b.winding), new_labels)


def cancel_opposite_cycles(cycle_a: Cycle, cycle_b: Cycle) -> Optional[Cycle]:
    """Illustrative cancellation when total winding is exactly zero."""
    total = add_winding(cycle_a.winding, cycle_b.winding)
    if total != (0, 0, 0):
        raise ValueError("total winding does not cancel")
    return None


def quadratic_energy_lower_bound(
    winding: Winding, tension: float, box_length: float
) -> float:
    """Bound tau * L^2 * |n|^2 / 2 for the paper's toy energy."""
    if tension <= 0 or box_length <= 0:
        raise ValueError("tension and box_length must be positive")
    norm_sq = sum(n * n for n in winding)
    return tension * box_length**2 * norm_sq / 2


def run_checks() -> None:
    original = Cycle((1, 0, 0), ("string", "bead", "bubble", "knot"))
    assimilated = assimilate_labels(original)
    assert assimilated.winding == original.winding
    assert Counter(assimilated.labels) == Counter({"string": 4})

    second = Cycle((0, 1, 0), ("bead",))
    joined = homologous_reconnection(original, second, ("string", "string"))
    assert joined.winding == (1, 1, 0)

    opposite = Cycle((-1, 0, 0), ("bubble",))
    assert cancel_opposite_cycles(original, opposite) is None

    assert quadratic_energy_lower_bound((1, 0, 0), 1.0, 1.0) > 0
    assert quadratic_energy_lower_bound((0, 0, 0), 1.0, 1.0) == 0

    print("D-01/D-02 relabelling: PASS")
    print("D-04 homology-preserving reconnection: PASS")
    print("D-05 opposite-winding cancellation: PASS")
    print("D-07 quadratic energy lower bound: PASS")
    print("Scope: toy bookkeeping only; no physical simulation.")


if __name__ == "__main__":
    run_checks()
