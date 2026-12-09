import numpy as np
import torch
from run_neural005 import HELDOUT_IDS, Sender, Receiver, batch_game, objects, probe_compositionality

def test_train_and_heldout_objects_are_disjoint():
    train = {i for i in range(16) if i not in HELDOUT_IDS}
    assert train.isdisjoint(set(HELDOUT_IDS))
    assert len(train) == 12 and len(HELDOUT_IDS) == 4

def test_sender_receiver_shapes():
    sender, receiver = Sender(), Receiver()
    msg = sender(torch.zeros((7, 4)))
    assert msg.shape == (7, 8)
    assert receiver(msg, torch.zeros((7, 4, 4))).shape == (7, 4)

def test_batch_game_places_target_at_labelled_position():
    obj = objects()
    ids = np.array([i for i in range(16) if i not in HELDOUT_IDS])
    targets, candidates, positions, target_ids = batch_game(obj, ids, 32, np.random.default_rng(7))
    assert torch.equal(candidates[torch.arange(32), positions], targets)
    assert torch.equal(targets, obj[target_ids])

def test_linear_probe_is_bounded():
    torch.manual_seed(1)
    score = probe_compositionality(Sender(), objects(),
        np.array([i for i in range(16) if i not in HELDOUT_IDS]), np.array(HELDOUT_IDS))
    assert 0.0 <= score <= 1.0
