#!/usr/bin/env python3
"""Finite-volume SU(2) central-link-defect Hessian diagnostic.

This script builds the spatial Wilson plaquette action on a periodic L^3
three-dimensional slice, with all links equal to identity except one link
equal to the SU(2) centre element -I.

It computes the Hessian of S = sum_p Re Tr(U_p) at that stationary
configuration.  The calculation is finite-volume and local to one slice;
it is not a simulation of the four-dimensional continuum limit.

Convention:
  q=(q0,q1,q2,q3) is a unit quaternion representing SU(2);
  Re Tr(q)=2*q0;
  a Lie-algebra perturbation is right multiplication by exp(epsilon X);
  Wilson action is proportional to -S, so Wilson gradient descent is
  gradient ascent for S.

The Hessian formula is
  D^2 S(X,X) = -2 sum_p z_p |(dX)_p|^2,
where z_p=+1 except for the four plaquettes incident to the defective link,
where z_p=-1.  This sign follows directly by expanding
  Re Tr(z exp(epsilon Y))
  = 2 z - epsilon^2 z |Y|^2 + O(epsilon^3)
for SU(2), with |Y|^2 the Euclidean norm squared of the quaternion Lie
algebra coordinate.

Requires NumPy only.
"""

import numpy as np


def build_periodic_3d_complex(L: int):
    if L < 3:
        raise ValueError("Use L >= 3 to avoid small-torus plaquette identifications.")
    sites = [(x, y, z) for x in range(L) for y in range(L) for z in range(L)]
    edges = [(site, mu) for site in sites for mu in range(3)]
    edge_index = {edge: i for i, edge in enumerate(edges)}
    plaquettes = []
    for site in sites:
        for mu in range(3):
            for nu in range(mu + 1, 3):
                smu = tuple((site[j] + (j == mu)) % L for j in range(3))
                snu = tuple((site[j] + (j == nu)) % L for j in range(3))
                row = np.zeros(len(edges))
                row[edge_index[(site, mu)]] += 1
                row[edge_index[(smu, nu)]] += 1
                row[edge_index[(snu, mu)]] -= 1
                row[edge_index[(site, nu)]] -= 1
                plaquettes.append((site, mu, nu, row))
    return edges, edge_index, plaquettes


def hessian_diagnostic(L: int = 4):
    edges, edge_index, plaquettes = build_periodic_3d_complex(L)
    B = np.stack([p[3] for p in plaquettes])
    defect_edge = edge_index[((0, 0, 0), 0)]
    z = np.ones(len(plaquettes))
    incident = []
    for j, (_, _, _, row) in enumerate(plaquettes):
        if row[defect_edge] != 0:
            z[j] = -1.0
            incident.append(j)

    # One Lie-algebra colour component. SU(2) has three identical copies.
    H_S = -2.0 * (B.T @ (z[:, None] * B))
    eig = np.linalg.eigvalsh(H_S)
    tol = 1e-8
    nneg = int(np.sum(eig < -tol))
    nzero = int(np.sum(np.abs(eig) <= tol))
    npos = int(np.sum(eig > tol))

    # Direct one-link perturbation: each of the four incident plaquettes
    # has Y_p = +/- X, z_p = -1, so D²S = +4 |X|².
    x = np.zeros(len(edges))
    x[defect_edge] = 1.0
    rayleigh = float(x @ H_S @ x)

    # Compare with the identity configuration, whose Hessian is negative
    # semidefinite for S and has only gauge/flat zero modes.
    H_identity = -2.0 * (B.T @ B)
    eig_identity = np.linalg.eigvalsh(H_identity)
    identity_positive = int(np.sum(eig_identity > tol))

    return {
        "L": L,
        "sites": L**3,
        "links": len(edges),
        "plaquettes": len(plaquettes),
        "defect_plaquettes": len(incident),
        "one_link_direction_D2S": rayleigh,
        "expected_one_link_D2S": 8.0,
        "hessian_inertia_per_su2_colour": {
            "negative": nneg,
            "zero": nzero,
            "positive": npos,
        },
        "full_su2_hessian_inertia": {
            "negative": 3 * nneg,
            "zero": 3 * nzero,
            "positive": 3 * npos,
        },
        "identity_hessian_positive_eigenvalues_per_colour": identity_positive,
        "smallest_eigenvalues": eig[:8].tolist(),
        "largest_eigenvalues": eig[-8:].tolist(),
        "interpretation": (
            "At this finite-volume central-link defect, the Hessian of S has "
            "both positive and negative directions (after quotienting neither "
            "gauge nor flat zero modes here). The defect is a saddle for "
            "gradient ascent of S, equivalently Wilson-action gradient descent. "
            "This is a linearized local result, not a nonlinear basin or "
            "Wilson-measure probability estimate."
        ),
    }


if __name__ == "__main__":
    import json
    print(json.dumps(hessian_diagnostic(4), indent=2))
