# AB-001 Execution Log 001 — Gray Encoding Check

**Date:** 21 December 2026  
**Protocol:** AB-001 v0.1.0  
**Claim:** AB-C04  
**Disposition:** PASS for the stated finite combinatorial claim, under the definitions below  
**Execution type:** Fresh exhaustive computational check  
**Independent review:** NOT PERFORMED  
**Physical interpretation:** NONE

## 1. Definitions

Let the vertex set be (V=(\mathbb{Z}/4\mathbb{Z})^3). Each coordinate is encoded by the two-bit Gray map:

| x | g(x) |
|---:|:---:|
| 0 | 00 |
| 1 | 01 |
| 2 | 11 |
| 3 | 10 |

Concatenating the three blocks gives (G:V\to\{0,1\}^6).

Two vertices in (V) are adjacent iff exactly one coordinate differs by (+1) or (-1\pmod 4), with the other two coordinates equal. Two vertices in the binary image are adjacent iff their Hamming distance is exactly one.

## 2. Exhaustive checks

The independent script enumerated all 64 vertices and all unordered pairs.

| Check | Expected | Observed | Result |
|---|---:|---:|---|
| Domain vertices | 64 | 64 | PASS |
| Distinct encoded vertices | 64 | 64 | PASS |
| Undirected product-graph edges | 192 | 192 | PASS |
| Product edges mapped to Hamming-distance-one pairs | 192 | 192 | PASS |
| Adjacency equivalence over all unordered vertex pairs | 2,016 | 2,016 | PASS |

The 2,016 unordered pairs are \(\binom{64}{2}\). The adjacency-equivalence check tests both preservation and reflection, not merely that edges map to edges.

## 3. Reproduction code

```python
from itertools import product, combinations

gray = {0:(0,0), 1:(0,1), 2:(1,1), 3:(1,0)}
states = list(product(range(4), repeat=3))

def encode(v):
    return tuple(bit for x in v for bit in gray[x])

def cyc_adj(a, b):
    return (a-b) % 4 in (1, 3)

def q6_adj(a, b):
    return sum(x != y for x, y in zip(a, b)) == 1

enc = {v: encode(v) for v in states}
edges = set()
for v in states:
    for i in range(3):
        for d in (-1, 1):
            w = list(v)
            w[i] = (w[i] + d) % 4
            w = tuple(w)
            edges.add(tuple(sorted((v, w))))

injective = len(set(enc.values())) == 64
edge_preserve = all(q6_adj(enc[a], enc[b]) for a, b in edges)
pair_equiv = all(
    any(cyc_adj(a[i], b[i]) and
        all(a[j] == b[j] for j in range(3) if j != i)
        for i in range(3)) == q6_adj(enc[a], enc[b])
    for a, b in combinations(states, 2)
)

assert len(edges) == 192
assert injective and edge_preserve and pair_equiv
```

## 4. What this establishes

For the specified encoding and adjacency definitions, (G) is a bijection from the 64 vertices of the Cartesian product graph (C_4\square C_4\square C_4) to the 64 vertices of the six-dimensional hypercube (Q_6), and it preserves and reflects adjacency. This is a finite graph isomorphism.

## 5. What this does not establish

It does not establish a physical geometry, a unique spatial embedding, an interpretation of any framework layer, a physical Filter, or a common substrate for EFMW and ORION. It does not validate any physical or metaphysical interpretation attached to the graph.

## 6. Limitations

This was an independently written exhaustive check in a Python execution environment. The exact script and outputs are preserved above, but this log does not claim a pinned Python environment, external reviewer, or Lean proof. The mathematical statement can also be proved directly from the Gray map's cyclic adjacency property; that proof remains a separate formalization task.

## 7. Version history

- **0.1.0 — 2026-12-21:** First fresh exhaustive check for AB-C04.
