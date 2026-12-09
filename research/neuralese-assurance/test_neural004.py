import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).parent))
from run_neural004 import run

def test_reproducible_sham_and_baseline():
    r=run(seed=41,epochs=80)
    assert r["sham"]["identical_logits_and_predictions"] is True
    assert 0.0 <= r["baseline"]["accuracy"] <= 1.0

def test_intervention_suite_present():
    r=run(seed=41,epochs=40)
    names={x["intervention"] for x in r["interventions"]}
    assert "zero_all_latents" in names
    assert "batch_permute_latents" in names
    assert "ablate_coordinate_7" in names
    assert "gaussian_noise_sigma_1.0" in names
