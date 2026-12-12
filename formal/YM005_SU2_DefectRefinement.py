#!/usr/bin/env python3
"""YM-005 finite-volume SU(2) central-link defect refinement diagnostic.

Builds the spatial periodic cubic complex (Z/LZ)^3 and computes the Hessian
H_S = -2 B^T diag(z) B for one Lie-algebra component. One link is -I and all
others are I. This is a finite-slice numerical diagnostic, not a 4D YM
simulation or a continuum mass-gap calculation.

Requires NumPy. Eigenvalue sign tolerance: 1e-8.
"""
import numpy as np


def build(L: int):
    if L < 3:
        raise ValueError("L must be >= 3")
    sites = [(x, y, z) for x in range(L) for y in range(L) for z in range(L)]
    edges = [(s, mu) for s in sites for mu in range(3)]
    ei = {edge: i for i, edge in enumerate(edges)}
    rows = []
    for s in sites:
        for mu in range(3):
            for nu in range(mu + 1, 3):
                smu = tuple((s[j] + (j == mu)) % L for j in range(3))
                snu = tuple((s[j] + (j == nu)) % L for j in range(3))
                r = np.zeros(len(edges))
                r[ei[(s, mu)]] += 1
                r[ei[(smu, nu)]] += 1
                r[ei[(snu, mu)]] -= 1
                r[ei[(s, nu)]] -= 1
                rows.append(r)
    B = np.stack(rows)
    defect = ei[((0, 0, 0), 0)]
    z = np.ones(len(rows))
    z[np.flatnonzero(B[:, defect])] = -1.0
    return B, z, defect


def diagnostic(L: int, tol: float = 1e-8):
    B, z, defect = build(L)
    H = -2.0 * B.T @ (z[:, None] * B)
    ev = np.linalg.eigvalsh(H)
    neg = ev[ev < -tol]
    zero = ev[np.abs(ev) <= tol]
    pos = ev[ev > tol]
    x = np.zeros(H.shape[0])
    x[defect] = 1.0
    return {
        "L": L,
        "vertices": L**3,
        "links": H.shape[0],
        "plaquettes": B.shape[0],
        "defect_plaquettes": int(np.count_nonzero(B[:, defect])),
        "negative": len(neg),
        "zero": len(zero),
        "positive": len(pos),
        "largest_negative": float(neg[-1]),
        "smallest_positive": float(pos[0]),
        "one_link_D2S": float(x @ H @ x),
        "kernel_formula_check": len(zero) == L**3 + 2,
        "positive_modes_per_su2_component": len(pos),
    }


if __name__ == "__main__":
    import json
    print(json.dumps([diagnostic(L) for L in (3, 4, 5)], indent=2))
