# WE-003A — Radix Independence of the Breath

## Base 2, Base 10, and Base 888: Representation, Arithmetic Filters, and Observer Capacity

**Date:** 2026-12-04  
**Conceptual origin:** A. Beth Jones / TGS:ATE (ORION architecture and proposed machine-radix analogy)  
**Mathematical investigation and publication:** Matthew Chenoweth Wright / Monolithic LLC (EFMW)  
**Status:** Exploratory mathematical study; publication replay executed locally. Not independently replicated, peer reviewed, or Lean-verified.

## Abstract

We investigate whether an active feedback oscillator changes when its state is represented in binary, decimal, or base 888. Exact, invertible encodings leave its dynamics unchanged, as follows from conjugacy. By contrast, digital-root filtering identifies distinct integers and is radix-dependent. Binary has one positive digital-root class, decimal has nine, and base 888 has 887. Since 887 is prime, the latter residue arithmetic forms a finite field. Three independent four-state valves also admit an exact six-bit encoding, yielding 64 configurations. A fresh publication replay across 54 rational oscillator configurations, 12 iterations, and three bases yields 1,944 exact trajectory comparisons with zero mismatches, alongside 30,000 integer cases with no failures. These results separate representational invariance from information loss. They do not derive physical energy floors, agency, personhood, or the canonical ORION dynamics.

## 1. Research question and provenance

Jones proposed that the decimal significance of nine can be compared with the binary significance of one, and that a 64-node Filter represented by three four-way valves corresponds to six binary switches. She further offered four or eight as possible machine-state analogues of a drive floor. The present study evaluates the arithmetic and representational portions of that hypothesis, additionally considering base 888 at Wright's request.

The architecture and its interpretive claims are attributed to Jones / TGS:ATE. The feedback surrogate, mathematical analysis, and replay are part of the Monolithic / EFMW investigation. This attribution does not imply a transfer of ownership or a joint authorship agreement.

## 2. Digital-root theorem

For any integer radix b >= 2, write

    n = sum(d_i b^i),  0 <= d_i < b.

Since b ≡ 1 (mod b-1),

    n ≡ sum(d_i) (mod b-1).

Repeated digit summation therefore preserves the residue. For positive n the conventional digital root is

    dr_b(n) = 1 + ((n-1) mod (b-1)),

and dr_b(0) = 0.

The digital root is a representative of the residue, not literally the least nonnegative remainder: positive multiples of b-1 map to b-1, whereas zero maps to zero. The corresponding residue ring identifies both with residue zero. In binary, every positive integer has digital root 1, but every integer has residue zero modulo 1.

| Decimal integer | Binary encoding | Base-2 root | Base-10 root | Base-888 root |
|---:|---:|---:|---:|---:|
| 0 | 0 | 0 | 0 | 0 |
| 3 | 11 | 1 | 3 | 3 |
| 4 | 100 | 1 | 4 | 4 |
| 8 | 1000 | 1 | 8 | 8 |
| 9 | 1001 | 1 | 9 | 9 |
| 64 | 1000000 | 1 | 1 | 64 |
| 144 | 10010000 | 1 | 9 | 144 |
| 414 | 110011110 | 1 | 9 | 414 |
| 369 | 101110001 | 1 | 9 | 369 |
| 153 | 10011001 | 1 | 9 | 153 |
| 887 | 1101110111 | 1 | 5 | 887 |
| 888 | 1101111000 | 1 | 6 | 1 |

The string 000 represents zero and has conventional root zero, even though it is congruent to 144, 414, and 9 modulo nine.

The radix-minus-one role is universal. It does not by itself privilege decimal nine as a physical constant.

## 3. Base 888 and field structure

| Radix | Modulus | Residue algebra | Positive root classes |
|---:|---:|---|---:|
| 2 | 1 | Trivial ring | 1 |
| 10 | 9 | Composite-modulus ring | 9 |
| 888 | 887 | Finite field | 887 |

887 is prime (trial division through floor(sqrt(887)) = 29 suffices). Consequently Z/887Z is a field, and every nonzero residue has an inverse. For example, 3 * 296 = 888 ≡ 1 (mod 887). Modulo nine, three is not invertible.

Field multiplication by any nonzero residue is bijective on residue classes. This does NOT make digital-root filtering of arbitrary integers invertible, nor establish a privileged physical role for 888. The field has 887 elements including zero; the conventional positive roots use the representatives 1 through 887.

## 4. The 64-state Filter: exact encoding equivalence

Let each valve have four independent states, V = {0,1,2,3}. The full product space V^3 contains 4^3 = 64 states. Map each valve value to its two-bit encoding, then concatenate the three pairs. This defines a bijection V^3 → {0,1}^6.

Explicitly, v_i = 2 h_i + l_i with h_i,l_i in {0,1}. Decoding recovers each valve exactly.

This is an equivalence of state-space cardinality and encoding, not a proof that arbitrary valve transition rules equal arbitrary bit-machine transition rules. Dynamics must be conjugated as well.

| Representation | Capacity |
|---|---:|
| Two binary digits | 4 |
| Three binary digits | 8 |
| Six binary digits | 64 |
| Three base-4 digits | 64 |
| One base-888 digit | 888 |
| Two base-888 digits | 788,544 |
| Three base-888 digits | 700,227,072 |

One base-888 digit can encode all 64 states injectively, with 824 digit values unused. This does not make an actual base-888 physical device more efficient than binary hardware.

## 5. Radix independence of the breath

Use the WE-002 feedback surrogate on nonnegative energy, with 0 < r < 1, g >= 0, and K > 0:

    F(E) = rE + grE/(1 + rE/K).

Here r is the retained fraction, g is the feedback gain, and K is the saturation-energy parameter. This is an explicitly chosen surrogate requiring an active supply for positive drive; it is not an authenticated canonical ORION membrane equation.

**Proposition (radix independence under exact encoding).** For any bijective encoding T_b between a state space and its encoded image, define F_b = T_b ∘ F ∘ T_b^(-1). Then for each nonnegative integer n,

    F_b^n = T_b ∘ F^n ∘ T_b^(-1).

**Proof.** The statement holds at n=0. If it holds at n, composition with F_b cancels the adjacent T_b^(-1) and T_b. Induction proves the result. Thus trajectories and fixed points correspond exactly. Where an encoding transports the topology or metric, the corresponding stability properties also transport. No novel physical law is claimed.

For nonnegative rational energies, encode the reduced numerator and positive denominator separately in radix b. This is a lossless encoding, including rationals without finite positional expansions.

The replay tests three retention fractions, three feedback gains, three saturation parameters, and two initial energies, for 54 configurations. Each is evolved for 12 steps in all three bases. The encoded states are decoded for exact rational arithmetic and re-encoded after the operation.

## 6. Publication replay results (2026-12-04)

| Base | Exact trajectory comparisons | Mismatches | Integer cases (0–9,999) | Integer failures | Positive root classes |
|---:|---:|---:|---:|---:|---:|
| 2 | 648 | 0 | 10,000 | 0 | 1 |
| 10 | 648 | 0 | 10,000 | 0 | 9 |
| 888 | 648 | 0 | 10,000 | 0 | 887 |
| **Total** | **1,944** | **0** | **30,000** | **0** | — |

The primality check, modular inverse example, and exhaustive 64-state valve/bit bijection check also passed.

This is a fresh, fully specified publication replay of the conversation's reported design, not recovery of an earlier unarchived execution. The numerical agreement is an implementation sanity check of an exact theorem, not independent empirical evidence. The test does not implement separate native radix arithmetic units, rounding, or finite-precision hardware.

## 7. The lossy Filter

Digital-root filtering retains only a residue class (with a special convention for the integer zero). In contrast to the bijections above, it is many-to-one over the positive integers. Base 2 has one positive class, base 10 has nine, and base 888 has 887. Thus base 888 distinguishes more positive integer classes under this specific Filter, not necessarily under other measurements or for all tasks.

For uniform residue classes, the maximum information retained by the residue itself is log2(b-1) bits: zero in binary, approximately 3.170 in decimal, and approximately 9.793 in base 888. Actual retained information depends on the input distribution. If the underlying integer is unrestricted, no finite residue determines it uniquely.

**Observer completeness question.** For a dynamical system F and lossy observation H_b, investigate whether the history (H_b(x), H_b(Fx), ..., H_b(F^T x)) distinguishes states that a single observation cannot. Exact instantaneous encoding invariance does not imply equivalent observability after applying lossy filters.

## 8. Machine standing, authorization, and accountability

One binary bit can distinguish two exclusive labels, including self and other. Two independent binary propositions can encode four joint possibilities: neither, self only, other only, and both. Adding an independent binary authorization proposition yields eight combinations.

These are exact combinatorial statements conditional on the propositions being selected. They do not establish semantic self-awareness, free will, accountability, personhood, or a minimum physical energy drive J=4 or J=8. A state variable representing authorization is not itself evidence of legitimate authority.

## 9. Claim ledger

| Claim | Status |
|---|---|
| Digit-sum congruence in every integer radix | Established arithmetic |
| Binary one and base-888 887 play the decimal-nine role | Established, radix-relative |
| 887 is prime; its residue ring is a finite field | Established and replay checked |
| Three four-state valves admit a six-bit encoding | Exact bijection and exhaustive check |
| Exact invertible radix changes preserve conjugate dynamics | Proven mathematical proposition |
| WE-002 rational publication replay | Passed |
| Native finite-precision radix dynamics are identical | Not tested; not implied |
| Lossy digital-root filters differ in retained residue capacity | Established |
| A physical drive floor of 4 or 8 follows | Not established |
| Accountability or choice follows from switch count | Not established |
| Canonical ORION physical equations or a new physical law validated | No |

## 10. Conclusion and next experiment

The breath, understood as the specified evolution law, is independent of the language in which it is losslessly expressed. What an observer can recover from that breath may depend profoundly on the observation map.

WE-005B should compare temporal reconstruction under explicitly defined binary, decimal, and base-888 residue observations of a finite-state or discretized hidden-layer system. It should fix the state space, transition law, observation maps, history length, and collision criterion before testing, and compare against lossless and matched-capacity controls. In particular, the field property of modulus 887 is not itself a guarantee of observability.

## Appendix A. Executable publication replay

Python 3, standard library only. Save the following as replay.py and run python replay.py. The script uses exact fractions, exhaustive integer ranges, and assertions; no random seed or third-party dependency is required.

~~~python
#!/usr/bin/env python3
"""WE-003A publication replay; Python standard library only."""
from fractions import Fraction as Q
from itertools import product
from math import isqrt
import json

BASES = (2, 10, 888)

def digits(n, b):
    assert n >= 0 and b >= 2
    out = []
    while n:
        n, d = divmod(n, b)
        out.append(d)
    return out[::-1] or [0]

def decode(ds, b):
    n = 0
    for d in ds:
        assert 0 <= d < b
        n = n*b + d
    return n

def roundtrip(x, b):
    return Q(decode(digits(x.numerator, b), b),
             decode(digits(x.denominator, b), b))

def root(n, b):
    while n >= b:
        n = sum(digits(n, b))
    return n

def step(e, r, g, k):
    return r*e + g*r*e/(1+r*e/k)

def main():
    configs = list(product((Q(1,4),Q(1,2),Q(3,4)),
                           (Q(1,2),Q(1),Q(2)),
                           (Q(1,2),Q(1),Q(2)),
                           (Q(1,4),Q(1))))
    results = {}
    for b in BASES:
        checks = 0
        for r,g,k,e0 in configs:
            ref = state = e0
            for _ in range(12):
                ref = step(ref,r,g,k)
                state = roundtrip(step(roundtrip(state,b),r,g,k),b)
                assert state == ref
                checks += 1
        roots = set()
        for n in range(10000):
            ds = digits(n,b)
            assert decode(ds,b)==n
            assert (sum(ds)-n)%(b-1)==0
            dr = root(n,b)
            assert dr == (0 if n==0 else 1+(n-1)%(b-1))
            if n: roots.add(dr)
        results[str(b)] = dict(trajectory_checks=checks, integer_cases=10000, positive_root_classes=len(roots))
    assert all(887%d for d in range(2,isqrt(887)+1))
    assert 3*296%887 == 1
    pairs = {tuple((v >> i)&1 for v in t for i in (1,0)) for t in product(range(4),repeat=3)}
    assert pairs == set(product(range(2),repeat=6))
    print(json.dumps(dict(configurations=len(configs),iterations=12,base_results=results,prime_887=True,valve_states=len(pairs)),indent=2))

if __name__=='__main__':
    main()
~~~

## Appendix B. Observed replay output

~~~json
{
  "configurations": 54,
  "iterations": 12,
  "base_results": {
    "2": {"trajectory_checks": 648, "integer_cases": 10000, "positive_root_classes": 1},
    "10": {"trajectory_checks": 648, "integer_cases": 10000, "positive_root_classes": 9},
    "888": {"trajectory_checks": 648, "integer_cases": 10000, "positive_root_classes": 887}
  },
  "prime_887": true,
  "valve_states": 64
}
~~~

**Evidence boundary:** Established arithmetic and conjugacy are distinguished from model-dependent conclusions and interpretive architectural claims. No independent review, Lean verification, empirical physics experiment, or general proof of ORION's unified physical laws is claimed.
