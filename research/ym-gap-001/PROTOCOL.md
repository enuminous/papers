# YM-GAP-001 — Execution and Evidence Protocol

**Version:** 1.0  
**Date:** 19 December 2026  
**Status:** Research protocol; no Yang–Mills proof run is claimed.

## Objective

Test the elementary implications used in the YM-GAP-001 paper and preserve the distinction between reproducible diagnostics and the unproved four-dimensional estimate.

## Frozen questions

1. Does positive conditional fine precision imply positive coarse precision? **No; exact counterexample required.**
2. Does positivity of every cutoff gap imply a positive uniform lower bound? **No; exact sequence required.**
3. Does a selected spectral channel with a gap imply a global gap? **No without a density/spanning hypothesis.**
4. Has the Wilson-measure full-sector estimate been established? **Not by this package.**
5. Has a nontrivial continuum OS reconstruction been supplied by this package? **No.**

## Execution

From repository root:

```bash
python -m unittest discover -s research/ym-gap-001/tests -v
python research/ym-gap-001/diagnostics.py
```

The script uses Python's standard library and exact `fractions.Fraction` arithmetic. The tests are deterministic.

## Expected results

- Schur complement: exactly zero for S(x,y)=1/2(x+y)^2.
- Fine conditional precision: exactly one.
- Cutoff gaps: positive at each finite n; infimum over n is zero.
- Selected-channel countermodel: visible spectrum {1}; full toy spectrum additionally contains 1/(n+1), n≥0.

## Status rules

- **PASS:** the executable reproduces the stated elementary identity or counterexample.
- **FAIL:** implementation contradicts an exact expected value.
- **UNRESOLVED:** a result depends on numerical tolerance, unverified external assumptions, or a missing mathematical derivation.
- A passing diagnostic does not upgrade any Yang–Mills proof obligation.

## Required next mathematical input

A proof of a uniform gauge-invariant physical transfer/Poincaré estimate along the asymptotically-free continuum tuning, plus nontrivial OS reconstruction and limit stability. No finite-dimensional surrogate can substitute for this.
