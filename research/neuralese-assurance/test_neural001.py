import numpy as np
import torch

from run_neural001 import (
    MESSAGE_DIM, N_CANDIDATES, N_FEATURES, Receiver, Sender,
    make_batch, object_pool,
)


def test_object_pools_partition_binary_feature_space():
    seen = object_pool(False)
    held = object_pool(True)
    assert seen.shape[1] == N_FEATURES
    assert held.shape[1] == N_FEATURES
    assert len(seen) + len(held) == 2 ** N_FEATURES
    assert set(seen.sum(axis=1).astype(int)).isdisjoint({3})
    assert set(held.sum(axis=1).astype(int)) == {3}


def test_batch_contains_target_at_declared_random_index():
    pool = object_pool(False)
    target, candidates, labels = make_batch(np.random.default_rng(7), pool, 32)
    assert candidates.shape == (32, N_CANDIDATES, N_FEATURES)
    assert labels.shape == (32,)
    selected = candidates[torch.arange(32), labels]
    assert torch.equal(selected, target)


def test_sender_receiver_shapes():
    sender, receiver = Sender(), Receiver()
    target = torch.zeros((5, N_FEATURES))
    candidates = torch.zeros((5, N_CANDIDATES, N_FEATURES))
    message = sender(target)
    scores = receiver(candidates, message)
    assert message.shape == (5, MESSAGE_DIM)
    assert scores.shape == (5, N_CANDIDATES)


def test_receiver_output_changes_shape_only_with_candidate_count():
    sender, receiver = Sender(), Receiver()
    target = torch.zeros((2, N_FEATURES))
    candidates = torch.zeros((2, 3, N_FEATURES))
    assert receiver(candidates, sender(target)).shape == (2, 3)
