"""NEURAL-002: independent sender/receiver protocol transfer.

Synthetic task only. No claims about human language or deployed AI systems.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

import numpy as np
import torch
from torch import nn

N_FEATURES = 6
MESSAGE_DIM = 8
N_CANDIDATES = 4


class Sender(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(N_FEATURES, 32), nn.Tanh(),
            nn.Linear(32, MESSAGE_DIM),
        )

    def forward(self, target):
        return self.net(target)


class Receiver(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(N_FEATURES + MESSAGE_DIM, 32), nn.ReLU(),
            nn.Linear(32, 1),
        )

    def forward(self, candidates, message):
        b, n, _ = candidates.shape
        msg = message[:, None, :].expand(b, n, MESSAGE_DIM)
        return self.net(torch.cat((candidates, msg), dim=-1)).squeeze(-1)


def pool(held_out: bool):
    x = np.array(
        [[(m >> bit) & 1 for bit in range(N_FEATURES)]
         for m in range(2 ** N_FEATURES)],
        dtype=np.float32,
    )
    sums = x.sum(axis=1)
    return x[sums == 3] if held_out else x[sums != 3]


def batch(rng, objects, size):
    target_idx = rng.integers(0, len(objects), size=size)
    target = objects[target_idx]
    positions = rng.integers(0, N_CANDIDATES, size=size)
    scores = rng.random((size, len(objects)))
    scores[np.arange(size), target_idx] = -1
    distractor_idx = np.argpartition(scores, -(N_CANDIDATES - 1), axis=1)[:, -(N_CANDIDATES - 1):]
    distractors = objects[distractor_idx]
    slots = np.arange(N_CANDIDATES)[None, :]
    dslots = np.clip(slots - (slots > positions[:, None]), 0, N_CANDIDATES - 2)
    candidates = distractors[np.arange(size)[:, None], dslots].copy()
    candidates[np.arange(size), positions] = target
    return (
        torch.tensor(target),
        torch.tensor(candidates),
        torch.tensor(positions, dtype=torch.long),
    )


def train_pair(seed, steps, batch_size):
    np.random.seed(seed)
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    train_objects = pool(False)
    sender, receiver = Sender(), Receiver()
    opt = torch.optim.Adam(
        list(sender.parameters()) + list(receiver.parameters()), lr=1e-3
    )
    sender.train()
    receiver.train()
    for _ in range(steps):
        target, candidates, labels = batch(rng, train_objects, batch_size)
        logits = receiver(candidates, sender(target))
        loss = nn.functional.cross_entropy(logits, labels)
        opt.zero_grad()
        loss.backward()
        opt.step()
    sender.eval()
    receiver.eval()
    return sender, receiver


def fixed_trials(seed, objects, n_batches, batch_size):
    rng = np.random.default_rng(seed)
    return [batch(rng, objects, batch_size) for _ in range(n_batches)]


def evaluate(sender, receiver, trials, mode="intact"):
    correct = total = 0
    with torch.no_grad():
        for target, candidates, labels in trials:
            msg = sender(target)
            if mode == "zero":
                msg = torch.zeros_like(msg)
            elif mode == "permuted":
                # Deterministic batch permutation, same across all pair evaluations.
                idx = torch.roll(torch.arange(len(msg)), shifts=1)
                msg = msg[idx]
            elif mode != "intact":
                raise ValueError(mode)
            pred = receiver(candidates, msg).argmax(dim=1)
            correct += int((pred == labels).sum())
            total += len(labels)
    return correct / total


def run(n_pairs=4, steps=3000, batch_size=256, n_batches=40, seed_base=100):
    pairs = [
        train_pair(seed_base + i, steps, batch_size)
        for i in range(n_pairs)
    ]
    seen_trials = fixed_trials(seed_base + 10000, pool(False), n_batches, batch_size)
    held_trials = fixed_trials(seed_base + 20000, pool(True), n_batches, batch_size)

    seen = [[evaluate(pairs[i][0], pairs[j][1], seen_trials) for j in range(n_pairs)]
            for i in range(n_pairs)]
    held = [[evaluate(pairs[i][0], pairs[j][1], held_trials) for j in range(n_pairs)]
            for i in range(n_pairs)]

    controls = []
    for i in range(n_pairs):
        controls.append({
            "receiver": i,
            "held_zero": evaluate(pairs[i][0], pairs[i][1], held_trials, "zero"),
            "held_permuted": evaluate(pairs[i][0], pairs[i][1], held_trials, "permuted"),
        })

    matched = [held[i][i] for i in range(n_pairs)]
    cross = [held[i][j] for i in range(n_pairs) for j in range(n_pairs) if i != j]
    return {
        "status": "EXPLORATORY_RESULTS",
        "warning": "Synthetic referential game only; not evidence of human language or deployed-agent interoperability.",
        "config": {
            "n_pairs": n_pairs, "steps": steps, "batch_size": batch_size,
            "n_batches": n_batches, "seed_base": seed_base,
            "n_features": N_FEATURES, "message_dim": MESSAGE_DIM,
            "n_candidates": N_CANDIDATES, "chance": 1 / N_CANDIDATES,
        },
        "seen_accuracy_matrix": seen,
        "heldout_accuracy_matrix": held,
        "controls": controls,
        "matched_heldout_mean": float(np.mean(matched)),
        "cross_pair_heldout_mean": float(np.mean(cross)) if cross else None,
        "matched_minus_cross": float(np.mean(matched) - np.mean(cross)) if cross else None,
    }


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--pairs", type=int, default=4)
    p.add_argument("--steps", type=int, default=3000)
    p.add_argument("--batch-size", type=int, default=256)
    p.add_argument("--batches", type=int, default=40)
    p.add_argument("--seed-base", type=int, default=100)
    p.add_argument("--output", default="results/neural002.json")
    args = p.parse_args()
    result = run(args.pairs, args.steps, args.batch_size, args.batches, args.seed_base)
    path = Path(args.output)
    path.parent.mkdir(parents=True, exist_ok=True)
    raw = json.dumps(result, indent=2, sort_keys=True) + "\n"
    path.write_text(raw, encoding="utf-8")
    result_hash = hashlib.sha256(raw.encode()).hexdigest()
    print(json.dumps({"result": result, "result_sha256": result_hash}, indent=2))


if __name__ == "__main__":
    main()
