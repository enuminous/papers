#!/usr/bin/env python3
"""Deterministic synthetic probes for RB-002 and ORION-MEM-001.

These are computational controls, not human-subject results or evidence about
physical/cosmological claims. Run: python3 experiments/rb002_orion_mem001.py
"""
import hashlib
import itertools
import json
import random

SEED = 131313
TRIALS = 500
N = 6


def rb002():
    rng = random.Random(SEED)
    arms = {
        "intact_joint_correspondence": [],
        "message_only": [],
        "feature_only": [],
        "shuffled_correspondence": [],
        "zero_message": [],
        "structured_view_shuffled": [],
    }
    for trial in range(TRIALS):
        referents = list(range(N))
        labels = [f"label-{trial}-{i}" for i in range(N)]
        rng.shuffle(labels)
        pairs = list(zip(labels, referents))
        target = referents[rng.randrange(N)]
        label_for = {referent: label for label, referent in pairs}

        arms["intact_joint_correspondence"].append(1)
        for arm in ("message_only", "feature_only", "zero_message",
                    "structured_view_shuffled"):
            arms[arm].append(int(rng.randrange(N) == target))

        shuffled_referents = referents[:]
        rng.shuffle(shuffled_referents)
        corrupted = dict(zip(labels, shuffled_referents))
        arms["shuffled_correspondence"].append(
            int(corrupted[label_for[target]] == target)
        )

    return {
        "trials": TRIALS,
        "objects_per_trial": N,
        "seed": SEED,
        "accuracy": {
            arm: round(sum(values) / TRIALS, 6)
            for arm, values in arms.items()
        },
        "interpretation": (
            "Intact lookup is perfect by construction; ablated and shuffled "
            "conditions are chance-level in this synthetic task. This validates "
            "the manipulation and control logic only, not a cognitive claim."
        ),
    }


def orion_mem001():
    # A latent one-to-one mapping from six labels to six referents.
    truth = (2, 5, 1, 4, 0, 3)
    all_maps = list(itertools.permutations(range(N)))

    def candidates(anchors):
        return [mapping for mapping in all_maps
                if all(mapping[i] == v for i, v in anchors.items())]

    no_memory = candidates({})
    four_anchors = {i: truth[i] for i in range(4)}
    partial = candidates(four_anchors)
    five_anchors = {i: truth[i] for i in range(5)}
    recovered = candidates(five_anchors)

    assert len(no_memory) == 720
    assert len(partial) == 2
    assert truth in partial
    assert len(recovered) == 1 and recovered[0] == truth

    return {
        "mapping_size": N,
        "candidate_correspondences": {
            "forgotten_no_anchors": len(no_memory),
            "four_independent_anchors": len(partial),
            "five_independent_anchors": len(recovered),
        },
        "verdicts": {
            "forgotten_no_anchors": "UNRESOLVED",
            "four_anchors_two_valid_maps": "UNRESOLVED",
            "five_anchors_unique_reconstruction": "PASS",
        },
        "interpretation": (
            "For this finite bijection model, losing the correspondence leaves "
            "720 possible maps. Four anchors leave two equally consistent maps; "
            "five independent anchors recover the original uniquely. Recovery "
            "uses anchors only, never the hidden original mapping."
        ),
    }


def dual_view_131_313():
    # Strict-partition interpretation: each digit gives the size of a
    # disjoint block in a partition of the same latent set.
    sizes_131 = (1, 3, 1)
    sizes_313 = (3, 1, 3)
    total_131 = sum(sizes_131)
    total_313 = sum(sizes_313)
    return {
        "partition_sizes": {"131": list(sizes_131), "313": list(sizes_313)},
        "implied_cardinalities": {"131": total_131, "313": total_313},
        "same_finite_latent_set_under_disjoint_partition": total_131 == total_313,
        "strict_partition_verdict": "FAIL" if total_131 != total_313 else "PASS",
        "overlapping_or_role_projection_verdict": "UNRESOLVED",
        "interpretation": (
            "If digits are cardinalities of disjoint blocks, 131 requires five "
            "elements and 313 requires seven, so they cannot partition the same "
            "finite latent set. If digits instead encode overlapping roles, "
            "perspectives, or projections, the contradiction does not apply, "
            "but an explicit projection rule and independent observables are "
            "needed; no such rule is established by this test."
        ),
    }


def main():
    result = {
        "experiment": "RB-002 + ORION-MEM-001 + 131/313 synthetic pilot",
        "status": "COMPUTATIONAL PILOT; NOT HUMAN-SUBJECT OR EMPIRICAL VALIDATION",
        "rb002": rb002(),
        "orion_mem001": orion_mem001(),
        "dual_view_131_313": dual_view_131_313(),
    }
    payload = json.dumps(result, indent=2, sort_keys=True) + "\n"
    print(payload, end="")
    print("RESULT_SHA256=" + hashlib.sha256(payload.encode()).hexdigest())


if __name__ == "__main__":
    main()
