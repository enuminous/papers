import numpy as np
import torch

from run_neural002 import (
    N_CANDIDATES, N_FEATURES, MESSAGE_DIM, Receiver, Sender, batch, pool
)


def test_train_and_heldout_object_pools_are_disjoint_and_complete():
    seen, held = pool(False), pool(True)
    assert len(seen) + len(held) == 2 ** N_FEATURES
    assert set(map(tuple, seen)).isdisjoint(set(map(tuple, held)))
    assert set(held.sum(axis=1)) == {3}


def test_candidate_batch_has_exactly_one_target_at_label():
    objects = pool(False)
    target, candidates, labels = batch(np.random.default_rng(9), objects, 64)
    selected = candidates[torch.arange(64), labels]
    assert torch.equal(selected, target)
    for row in candidates.numpy():
        assert len({tuple(x) for x in row}) == N_CANDIDATES


def test_model_message_and_score_shapes():
    sender, receiver = Sender(), Receiver()
    target = torch.zeros((7, N_FEATURES))
    candidates = torch.zeros((7, N_CANDIDATES, N_FEATURES))
    msg = sender(target)
    assert msg.shape == (7, MESSAGE_DIM)
    assert receiver(candidates, msg).shape == (7, N_CANDIDATES)
