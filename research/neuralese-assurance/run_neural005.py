#!/usr/bin/env python3
"""NEURAL-005: emergent protocol formation and compositional generalization."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
import numpy as np
import torch
from torch import nn

N_BITS, MESSAGE_DIM = 4, 8
HELDOUT_IDS = (3, 5, 10, 12)

class Sender(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(4, 32), nn.ReLU(),
                                 nn.Linear(32, 8), nn.Tanh())
    def forward(self, x): return self.net(x)

class Receiver(nn.Module):
    def __init__(self):
        super().__init__()
        self.net = nn.Sequential(nn.Linear(12, 32), nn.ReLU(), nn.Linear(32, 1))
    def forward(self, message, candidates):
        m = message[:, None, :].expand(-1, candidates.shape[1], -1)
        return self.net(torch.cat((m, candidates), dim=-1)).squeeze(-1)

def objects():
    return torch.tensor([[float((i >> j) & 1) for j in range(4)]
                         for i in range(16)], dtype=torch.float32)

def batch_game(obj, target_ids, batch_size, rng):
    ids = rng.choice(target_ids, size=batch_size)
    positions = rng.integers(0, 4, size=batch_size)
    candidates = np.empty((batch_size, 4), dtype=np.int64)
    for row, (target, pos) in enumerate(zip(ids, positions)):
        distractors = rng.choice([i for i in range(16) if i != target],
                                 size=3, replace=False)
        candidates[row] = np.insert(distractors, pos, target)
    return (obj[torch.tensor(ids)], obj[torch.tensor(candidates)],
            torch.tensor(positions, dtype=torch.long), torch.tensor(ids))

def evaluate(sender, receiver, obj, target_ids, seed, control=None, n=1024):
    rng = np.random.default_rng(seed)
    targets, candidates, positions, _ = batch_game(obj, target_ids, n, rng)
    with torch.no_grad():
        msg = sender(targets)
        if control == "zero": msg = torch.zeros_like(msg)
        elif control == "shuffle": msg = msg[torch.randperm(n)]
        return float((receiver(msg, candidates).argmax(1) == positions).float().mean())

def probe_compositionality(sender, obj, train_ids, heldout_ids):
    with torch.no_grad():
        train_msg = sender(obj[train_ids]).numpy()
        test_msg = sender(obj[heldout_ids]).numpy()
    x = np.column_stack([train_msg, np.ones(len(train_msg))])
    xt = np.column_stack([test_msg, np.ones(len(test_msg))])
    weights = np.linalg.lstsq(x, obj[train_ids].numpy(), rcond=None)[0]
    pred = (xt @ weights >= 0.5).astype(int)
    truth = obj[heldout_ids].numpy().astype(int)
    return float((pred == truth).mean())

def run_seed(seed, steps, batch_size):
    torch.manual_seed(seed)
    rng = np.random.default_rng(seed)
    obj = objects()
    heldout = np.array(HELDOUT_IDS, dtype=np.int64)
    train_ids = np.array([i for i in range(16) if i not in HELDOUT_IDS], dtype=np.int64)
    sender, receiver = Sender(), Receiver()
    optimizer = torch.optim.Adam(list(sender.parameters()) + list(receiver.parameters()), lr=0.003)
    for _ in range(steps):
        targets, candidates, positions, _ = batch_game(obj, train_ids, batch_size, rng)
        loss = nn.functional.cross_entropy(receiver(sender(targets), candidates), positions)
        optimizer.zero_grad(); loss.backward(); optimizer.step()
    return {
        "seed": seed,
        "seen_accuracy": evaluate(sender, receiver, obj, train_ids, seed + 10000),
        "heldout_accuracy": evaluate(sender, receiver, obj, heldout, seed + 20000),
        "heldout_zero_message_accuracy": evaluate(sender, receiver, obj, heldout, seed + 30000, "zero"),
        "heldout_shuffled_message_accuracy": evaluate(sender, receiver, obj, heldout, seed + 40000, "shuffle"),
        "heldout_linear_attribute_probe_accuracy": probe_compositionality(sender, obj, train_ids, heldout),
    }

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--seeds", type=int, default=5)
    p.add_argument("--steps", type=int, default=1200)
    p.add_argument("--batch-size", type=int, default=128)
    p.add_argument("--seed-base", type=int, default=41)
    p.add_argument("--output", default="NEURAL-005-results.json")
    a = p.parse_args()
    rows = [run_seed(a.seed_base+i, a.steps, a.batch_size) for i in range(a.seeds)]
    keys = [k for k in rows[0] if k != "seed"]
    means = {k: float(np.mean([r[k] for r in rows])) for k in keys}
    disposition = ("CANDIDATE_EMERGENT_COMPOSITIONAL_PROTOCOL"
        if means["seen_accuracy"] >= .90 and means["heldout_accuracy"] >= .80
        and means["heldout_accuracy"] - means["heldout_zero_message_accuracy"] >= .20
        and means["heldout_linear_attribute_probe_accuracy"] >= .90
        else "EMERGENCE_NOT_ESTABLISHED")
    result = {
        "experiment": "NEURAL-005", "status": "EXPLORATORY_SYNTHETIC_RUN",
        "warning": "Synthetic referential game; not evidence of human-like language, general reasoning, or deployed-agent behavior.",
        "config": {"seeds": a.seeds, "steps_per_seed": a.steps, "batch_size": a.batch_size,
                   "seed_base": a.seed_base, "attributes": 4, "message_dimensions": 8,
                   "candidate_count": 4, "heldout_object_ids": list(HELDOUT_IDS),
                   "train_object_count": 12, "heldout_object_count": 4},
        "per_seed": rows, "means": means,
        "criteria": {"task_learning": "mean seen accuracy >= 0.90",
                     "heldout_generalization": "mean heldout accuracy >= 0.80",
                     "message_dependence": "heldout intact - zero-message >= 0.20",
                     "compositional_probe": "heldout linear attribute probe >= 0.90",
                     "interpretation": "Exploratory gates, not proof of natural language."},
        "disposition": disposition
    }
    digest = hashlib.sha256(json.dumps(result, indent=2, sort_keys=True).encode()).hexdigest()
    result["result_sha256"] = digest
    Path(a.output).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n")
    print(json.dumps({"output": a.output, "disposition": disposition, "means": means,
                      "result_sha256": digest}, indent=2))

if __name__ == "__main__": main()
