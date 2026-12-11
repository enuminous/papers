#!/usr/bin/env python3
"""RB-001 v0.1: transparent synthetic dual-projection benchmark.

Standard-library only. Outputs SIMULATION results, not empirical evidence.
"""
from __future__ import annotations
import argparse
import json
import random
from collections import Counter, defaultdict
from typing import Iterable

Pair = tuple[int, int]
Row = tuple[int, int, int]


def make_rows(n: int, rng: random.Random) -> list[Row]:
    """Balanced independent marginals; target records cross-view equality."""
    rows: list[Row] = []
    for _ in range(n):
        left = rng.randrange(4)
        right = rng.randrange(4)
        rows.append((left, right, int(left == right)))
    return rows


def accuracy(predictions: Iterable[int], labels: Iterable[int]) -> float:
    pairs = list(zip(predictions, labels))
    return sum(p == y for p, y in pairs) / len(pairs) if pairs else 0.0


def balanced_accuracy(predictions: list[int], labels: list[int]) -> float:
    recalls = []
    for klass in (0, 1):
        indices = [i for i, y in enumerate(labels) if y == klass]
        if not indices:
            return float("nan")
        recalls.append(sum(predictions[i] == klass for i in indices) / len(indices))
    return sum(recalls) / 2


def majority_lookup(keys, labels):
    counts = defaultdict(Counter)
    for key, label in zip(keys, labels):
        counts[key][label] += 1
    global_majority = Counter(labels).most_common(1)[0][0]
    return {key: (c[1] > c[0]) for key, c in counts.items()}, global_majority


def predict_lookup(model, keys, fallback):
    return [int(model.get(key, fallback)) for key in keys]


def evaluate(train: list[Row], test: list[Row]) -> dict:
    train_y = [r[2] for r in train]
    test_y = [r[2] for r in test]
    train_l = [r[0] for r in train]
    train_m = [r[1] for r in train]
    test_l = [r[0] for r in test]
    test_m = [r[1] for r in test]

    # Single-view baselines: estimate P(Y | L) and P(Y | M).
    l_model, fallback = majority_lookup(train_l, train_y)
    l_pred = predict_lookup(l_model, test_l, fallback)
    m_model, fallback = majority_lookup(train_m, train_y)
    m_pred = predict_lookup(m_model, test_m, fallback)

    # Joint intact model: estimate P(Y | (L,M)).
    joint_model, fallback = majority_lookup(
        [(r[0], r[1]) for r in train], train_y
    )
    joint_pred = predict_lookup(
        joint_model, [(r[0], r[1]) for r in test], fallback
    )

    # Correspondence-destroyed control: permute M across training rows,
    # preserving the M marginal and all labels but breaking rowwise pairing.
    rng = random.Random(8675309)
    shuffled_m = train_m[:]
    rng.shuffle(shuffled_m)
    shuffled_model, fallback = majority_lookup(
        list(zip(train_l, shuffled_m)), train_y
    )
    shuffled_pred = predict_lookup(
        shuffled_model, list(zip(test_l, test_m)), fallback
    )

    def metrics(pred):
        return {
            "accuracy": round(accuracy(pred, test_y), 6),
            "balanced_accuracy": round(balanced_accuracy(pred, test_y), 6),
        }

    return {
        "language_only": metrics(l_pred),
        "measurement_only": metrics(m_pred),
        "joint_intact": metrics(joint_pred),
        "joint_shuffled_correspondence": metrics(shuffled_pred),
        "test_positive_rate": round(sum(test_y) / len(test_y), 6),
    }


def run(seed: int, n_train: int, n_test: int) -> dict:
    rng = random.Random(seed)
    train = make_rows(n_train, rng)
    test = make_rows(n_test, rng)
    return {
        "study": "RB-001",
        "version": "0.1",
        "status": "SIMULATION",
        "seed": seed,
        "n_train": n_train,
        "n_test": n_test,
        "alphabet_size": 4,
        "target": "1[left_symbol == measurement_symbol]",
        "results": evaluate(train, test),
        "interpretation": (
            "Synthetic manipulation check only; no claim about human cognition, "
            "natural language, Voynich, or physical dimensions."
        ),
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--seed", type=int, default=20261211)
    parser.add_argument("--n-train", type=int, default=20000)
    parser.add_argument("--n-test", type=int, default=10000)
    args = parser.parse_args()
    if args.n_train < 16 or args.n_test < 1:
        parser.error("--n-train must be >= 16 and --n-test must be >= 1")
    print(json.dumps(run(args.seed, args.n_train, args.n_test), indent=2))


if __name__ == "__main__":
    main()
