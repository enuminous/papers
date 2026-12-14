import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from run_leads import capacity_models, landauer_accounting, phase_field_kz, classical_erasure_reconstruction


def test_capacity_scalings():
    x=capacity_models([1,2,3])
    assert x['volume_relative']==[1.0,8.0,27.0]
    assert x['area_relative']==[1.0,4.0,9.0]


def test_landauer_bound():
    x=landauer_accounting(1,300)
    assert abs(x['ideal_minimum_heat_J']-1.380649e-23*300*__import__('math').log(2))<1e-35


def test_kz_toy_is_reproducible():
    a=phase_field_kz(quench_times=(5,10),seed=42,n=12,steps_per_quench=12,dt=.02)
    b=phase_field_kz(quench_times=(5,10),seed=42,n=12,steps_per_quench=12,dt=.02)
    assert a==b and len(a['results'])==2


def test_erasure_threshold_edges():
    x=classical_erasure_reconstruction(n_shards=5,k_required=3,trials=1000,p_loss=0,seed=2)
    assert x['recovery_fraction']==1
    y=classical_erasure_reconstruction(n_shards=5,k_required=3,trials=1000,p_loss=1,seed=2)
    assert y['recovery_fraction']==0
