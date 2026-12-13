#!/usr/bin/env python3
"""Deterministic finite-dimensional Schur-complement stress test.
No Yang-Mills discretization or physical model is represented here.
"""
import numpy as np

SEED = 20261212
CASES = 1000
DIMS = [(1, 1), (2, 1), (2, 2), (4, 3), (8, 4)]
EPS = (1e-1, 1e-3, 0.0, -1e-3)

def main():
    rng = np.random.default_rng(SEED)
    counts = {e: 0 for e in EPS}
    fine_min, fine_max = float("inf"), -float("inf")
    coarse_bounds = {e: [float("inf"), -float("inf")] for e in EPS}
    max_completion_error = 0.0

    for k in range(CASES):
        p, q = DIMS[k % len(DIMS)]
        R = rng.normal(size=(p, p))
        A = R.T @ R + np.eye(p)  # A >= I, strictly coercive
        B = rng.normal(size=(p, q))
        eps = EPS[(k // len(DIMS)) % len(EPS)]
        C = B.T @ np.linalg.solve(A, B) + eps * np.eye(q)
        K = C - B.T @ np.linalg.solve(A, B)

        eig_a = np.linalg.eigvalsh(A)
        eig_k = np.linalg.eigvalsh(K)
        fine_min = min(fine_min, float(eig_a.min()))
        fine_max = max(fine_max, float(eig_a.max()))
        coarse_bounds[eps][0] = min(coarse_bounds[eps][0], float(eig_k.min()))
        coarse_bounds[eps][1] = max(coarse_bounds[eps][1], float(eig_k.max()))
        counts[eps] += 1

        x = rng.normal(size=p)
        y = rng.normal(size=q)
        Q_min = 0.5*x@A@x + x@B@y + 0.5*y@C@y
        x_star = -np.linalg.solve(A, B@y)
        Q_star = 0.5*x_star@A@x_star + x_star@B@y + 0.5*y@C@y
        schur_value = 0.5*y@K@y
        max_completion_error = max(max_completion_error, abs(Q_star-schur_value))

    assert sum(counts.values()) == CASES
    assert all(counts[e] == 250 for e in EPS)
    assert fine_min >= 1.0 - 1e-12
    assert coarse_bounds[0.1][0] > 0.09
    assert coarse_bounds[0.001][0] > 0.0009
    assert abs(coarse_bounds[0.0][0]) < 1e-12
    assert coarse_bounds[-0.001][1] < -0.0009
    assert max_completion_error < 1e-10

    print({
        "seed": SEED,
        "cases": CASES,
        "dimensions_cycle": DIMS,
        "epsilon_counts": counts,
        "fine_eigenvalue_minimum": fine_min,
        "fine_eigenvalue_maximum": fine_max,
        "coarse_eigenvalue_ranges": coarse_bounds,
        "max_completion_identity_error": max_completion_error,
        "result": "PASS",
        "scope": "finite-dimensional Gaussian/block-matrix algebra only"
    })

if __name__ == "__main__":
    main()
