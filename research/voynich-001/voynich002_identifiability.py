#!/usr/bin/env python3
"""VOYNICH-002: demonstrate observational equivalence under unknown semantics.

This is a mathematical toy, not a model of the actual Voynich glyphs.
It shows that the same observed symbol stream can admit incompatible
latent semantic assignments when no independent anchor constrains the key.
"""
from __future__ import annotations
import json


def decode(stream, codebook):
    return [codebook[symbol] for symbol in stream]


def main():
    # A surface sequence stands in for a transliterated manuscript passage.
    observed = ["qo", "chedy", "dain", "qo", "dain"]

    # Two incompatible latent interpretations. Both are bijections over
    # the same observed vocabulary and therefore fit the surface data exactly.
    interpretation_a = {
        "qo": "WATER",
        "chedy": "HEAT",
        "dain": "PLANT",
    }
    interpretation_b = {
        "qo": "KING",
        "chedy": "BENEATH",
        "dain": "STAR",
    }

    decoded_a = decode(observed, interpretation_a)
    decoded_b = decode(observed, interpretation_b)

    # Both deterministic encoders reproduce the exact observed sequence.
    reencoded_a = [next(k for k, v in interpretation_a.items() if v == token)
                   for token in decoded_a]
    reencoded_b = [next(k for k, v in interpretation_b.items() if v == token)
                   for token in decoded_b]

    result = {
        "experiment": "VOYNICH-002-TOY-IDENTIFIABILITY",
        "observed_stream": observed,
        "interpretation_A": decoded_a,
        "interpretation_B": decoded_b,
        "interpretations_semantically_distinct": decoded_a != decoded_b,
        "both_reencode_exactly": reencoded_a == observed and reencoded_b == observed,
        "surface_fit_A": 1.0,
        "surface_fit_B": 1.0,
        "conclusion": (
            "Without independent semantic anchors or constraints on the codebook, "
            "surface fit alone cannot identify which latent interpretation is intended."
        ),
        "limitations": [
            "Toy demonstration only; not fitted to Voynich data.",
            "Does not show that the historical manuscript is untranslatable.",
            "Shows a general identifiability problem when latent labels are unconstrained."
        ]
    }
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
