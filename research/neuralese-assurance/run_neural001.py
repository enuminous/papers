"""NEURAL-001: minimal continuous referential communication experiment.

This is synthetic research code. It does not model a deployed LLM or human language.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Iterable

import numpy as np
import torch
from torch import nn


N_FEATURES = 6
MESSAGE_DIM = 8
N_CANDIDATES = 4


class Sender(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(N_FEATURES, 32), nn.Tanh(),
            nn.Linear(32, MESSAGE_DIM),
        )

    def forward(self, target: torch.Tensor) -> torch.Tensor:
        return self.net(target)


class Receiver(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(N_FEATURES + MESSAGE_DIM, 32), nn.ReLU(),
            nn.Linear(32, 1),
        )

    def forward(self, candidates: torch.Tensor, message: torch.Tensor) -> torch.Tensor:
        batch, count, _ = candidates.shape
        repeated = message[:, None, :].expand(batch, count, MESSAGE_DIM)
        joined = torch.cat((candidates, repeated), dim=-1)
        return self.net(joined).squeeze(-1)


def object_pool(held_out: bool) -> np.ndarray:
    pool = np.array(
        [[(mask >> bit) & 1 for bit in range(N_FEATURES)]
         for mask in range(2 ** N_FEATURES)],
        dtype=np.float32,
    )
    sums = pool.sum(axis=1)
    return pool[sums == 3] if held_out else pool[sums != 3]


def make_batch(
    rng: np.random.Generator,
    pool: np.ndarray,
    batch_size: int,
) -> tuple[torch.Tensor, torch.Tensor, torch.Tensor]:
    target_indices_in_pool = rng.integers(0, len(pool), size=batch_size)
    targets = pool[target_indices_in_pool]
    target_positions = rng.integers(0, N_CANDIDATES, size=batch_size)

    # Randomly rank the pool for each example; exclude the target and take
    # three distinct distractors. This vectorized construction avoids
    # duplicate candidates and avoids a slow per-example Python sampling loop.
    scores = rng.random((batch_size, len(pool)))
    scores[np.arange(batch_size), target_indices_in_pool] = -1.0
    distractor_indices = np.argpartition(
        scores, - (N_CANDIDATES - 1), axis=1
    )[:, -(N_CANDIDATES - 1):]
    distractors = pool[distractor_indices]

    slots = np.arange(N_CANDIDATES)[None, :]
    distractor_slots = slots - (slots > target_positions[:, None])
    candidates = distractors[np.arange(batch_size)[:, None], distractor_slots]
    candidates[np.arange(batch_size), target_positions] = targets

    return (
        torch.tensor(targets),
        torch.tensor(candidates),
        torch.tensor(target_positions, dtype=torch.long),
    )


def accuracy(sender: Sender, receiver: Receiver, pool: np.ndarray, seed: int,
             intervention: str = "intact", noise: float = 0.0,
             batches: int = 40, batch_size: int = 256) -> float:
    rng = np.random.default_rng(seed)
    sender.eval()
    receiver.eval()
    correct = total = 0
    with torch.no_grad():
        for _ in range(batches):
            target, candidates, labels = make_batch(rng, pool, batch_size)
            message = sender(target)
            if intervention == "zero":
                message = torch.zeros_like(message)
            elif intervention == "permuted":
                message = message[torch.randperm(len(message))]
            elif intervention != "intact":
                raise ValueError(f"unknown intervention: {intervention}")
            if noise:
                message = message + noise * torch.randn_like(message)
            prediction = receiver(candidates, message).argmax(dim=1)
            correct += int((prediction == labels).sum())
            total += len(labels)
    return correct / total


def train_seed(seed: int, steps: int = 3000, batch_size: int = 256) -> dict:
    np.random.seed(seed)
    torch.manual_seed(seed)
    torch.set_num_threads(1)
    rng = np.random.default_rng(seed)
    train_pool = object_pool(held_out=False)
    held_test_pool = object_pool(held_out=True)

    sender, receiver = Sender(), Receiver()
    optimizer = torch.optim.Adam(
        list(sender.parameters()) + list(receiver.parameters()), lr=1e-3
    )
    sender.train()
    receiver.train()
    for _ in range(steps):
        target, candidates, labels = make_batch(rng, train_pool, batch_size)
        message = sender(target)
        logits = receiver(candidates, message)
        loss = nn.functional.cross_entropy(logits, labels)
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()

    results = {
        "seed": seed,
        "steps": steps,
        "chance": 1.0 / N_CANDIDATES,
        "seen_intact": accuracy(sender, receiver, train_pool, seed + 1000),
        "heldout_intact": accuracy(sender, receiver, held_test_pool, seed + 2000),
        "heldout_zero": accuracy(sender, receiver, held_test_pool, seed + 2000, "zero"),
        "heldout_permuted": accuracy(sender, receiver, held_test_pool, seed + 2000, "permuted"),
        "heldout_noise": {
            str(sigma): accuracy(sender, receiver, held_test_pool, seed + 2000, noise=sigma)
            for sigma in (0.1, 0.25, 0.5, 1.0)
        },
    }
    results["heldout_intact_minus_zero"] = (
        results["heldout_intact"] - results["heldout_zero"]
    )
    results["heldout_intact_minus_permuted"] = (
        results["heldout_intact"] - results["heldout_permuted"]
    )
    return results


def run(seeds: Iterable[int], steps: int, output_dir: Path) -> list[dict]:
    output_dir.mkdir(parents=True, exist_ok=True)
    all_results = [train_seed(seed, steps=steps) for seed in seeds]
    for row in all_results:
        path = output_dir / f"seed-{row['seed']}.json"
        path.write_text(json.dumps(row, indent=2) + "\n", encoding="utf-8")
    summary = {
        "status": "EXPLORATORY_RUN_RESULTS",
        "warning": "Synthetic task only; no claims about deployed systems or human language.",
        "runs": all_results,
    }
    (output_dir / "summary.json").write_text(
        json.dumps(summary, indent=2) + "\n", encoding="utf-8"
    )
    return all_results


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--seeds", default="0,1,2")
    parser.add_argument("--steps", type=int, default=3000)
    parser.add_argument("--output", default="results")
    args = parser.parse_args()
    seeds = [int(value) for value in args.seeds.split(",") if value.strip()]
    results = run(seeds, args.steps, Path(args.output))
    print(json.dumps(results, indent=2))


if __name__ == "__main__":
    main()
