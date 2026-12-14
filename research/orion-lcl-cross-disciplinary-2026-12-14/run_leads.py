#!/usr/bin/env python3
"""Reproducible, explicitly synthetic models for four ORION/LCL research leads.

These are research-design simulations, not physical measurements, quantum
simulations, or validations of the TriSphere/LCL architecture.
"""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
from typing import Any
import numpy as np

K_B = 1.380649e-23


def capacity_models(radii: list[float] | None = None) -> dict[str, Any]:
    """Compare V and A scalings after normalization at the first radius.

    This is a dimensional scaling comparison only. It does not compute a
    gravitational entropy bound or assert that a software store is holographic.
    """
    r = np.asarray(radii or [1., 1.5, 2., 3., 4.], dtype=float)
    if np.any(r <= 0): raise ValueError("radii must be positive")
    v, a = r**3, r**2
    return {"model":"capacity_scaling_comparison", "status":"synthetic_scaling_only",
            "radii":r.tolist(), "volume_relative":(v/v[0]).tolist(),
            "area_relative":(a/a[0]).tolist(),
            "interpretation":"Compare candidate exponents; neither curve is a measured capacity.",
            "physics_note":"Bekenstein S<=2*pi*k_B*E*R/(hbar*c) is energy-size dependent; area scaling belongs to holographic/black-hole entropy bounds under their assumptions."}


def landauer_accounting(bits_erased: float, temperature_K: float, measured_energy_J: float | None = None) -> dict[str, Any]:
    """Calculate the ideal Landauer lower bound and optional excess ratio."""
    if bits_erased < 0 or temperature_K <= 0: raise ValueError("invalid bits or temperature")
    bound = bits_erased * K_B * temperature_K * math.log(2)
    result = {"model":"landauer_accounting", "status":"theoretical_lower_bound_not_measurement",
              "bits_erased":bits_erased, "temperature_K":temperature_K,
              "ideal_minimum_heat_J":bound,
              "assumptions":"classical bit reset; initially unbiased bit; isothermal bath; ideal quasistatic limit"}
    if measured_energy_J is not None:
        if measured_energy_J < 0: raise ValueError("measured energy must be nonnegative")
        result["measured_energy_J"] = measured_energy_J
        result["ratio_to_ideal_bound"] = None if bound == 0 else measured_energy_J / bound
        result["warning"] = "A system-level energy reading is not automatically attributable to logical erasure alone."
    return result


def phase_field_kz(quench_times=(20, 40, 80), seed=20261214, n=32, steps_per_quench=120,
                   dt=0.025, noise=0.22) -> dict[str, Any]:
    """2D complex Ginzburg-Landau toy quench; count plaquette winding defects.

    This is a qualitative numerical analogue. It is not a liquid-crystal model,
    and no Kibble-Zurek exponent is claimed from this small lattice.
    """
    if n < 8 or steps_per_quench < 2 or dt <= 0: raise ValueError("invalid simulation parameters")
    rng = np.random.default_rng(seed)
    outcomes=[]
    for tq in quench_times:
        if tq <= 0: raise ValueError("quench times must be positive")
        psi = noise*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        total_steps=max(steps_per_quench, int(round(tq/dt)))
        for k in range(total_steps):
            s=k/(total_steps-1)
            mass=-1.0+2.0*s
            lap=(np.roll(psi,1,0)+np.roll(psi,-1,0)+np.roll(psi,1,1)+np.roll(psi,-1,1)-4*psi)
            dpsi=lap + mass*psi - (np.abs(psi)**2)*psi
            psi=psi+dt*dpsi
        phase=np.angle(psi)
        def wrap(x): return (x+np.pi)%(2*np.pi)-np.pi
        dx=wrap(np.roll(phase,-1,axis=1)-phase)
        dy=wrap(np.roll(phase,-1,axis=0)-phase)
        circulation=dx + np.roll(dy,-1,axis=1) - np.roll(dx,-1,axis=0) - dy
        winding=np.rint(circulation/(2*np.pi)).astype(int)
        defect_count=int(np.count_nonzero(winding))
        outcomes.append({"quench_time":float(tq),"defect_count":defect_count,
                         "defect_density_per_plaquette":defect_count/(n*n),
                         "mean_order_parameter":float(np.mean(np.abs(psi)))})
    return {"model":"2d_complex_ginzburg_landau_quench", "status":"synthetic_analogue_only",
            "seed":seed,"lattice_n":n,"dt":dt,"steps_per_quench_min":steps_per_quench,
            "results":outcomes,
            "limitations":["not a calibrated liquid-crystal model","small lattice and one realization per rate",
                            "no universality-class fit or KZ exponent inference","defect count depends on discretization and detection rule"]}


def classical_erasure_reconstruction(n_shards=9, k_required=5, trials=2000, p_loss=0.25, seed=20261214) -> dict[str, Any]:
    """Classical threshold erasure-code analogue, not holographic QEC."""
    if not (1 <= k_required <= n_shards) or trials < 1 or not (0 <= p_loss <= 1):
        raise ValueError("invalid code or loss parameters")
    rng=np.random.default_rng(seed)
    survivors=rng.binomial(n_shards,1-p_loss,size=trials)
    recovered=int(np.count_nonzero(survivors>=k_required))
    return {"model":"classical_threshold_erasure_code", "status":"synthetic_classical_analogue_not_quantum_or_holographic",
            "n_shards":n_shards,"k_required":k_required,"trials":trials,"independent_shard_loss_probability":p_loss,
            "recovery_fraction":recovered/trials,"survivor_count_histogram":np.bincount(survivors,minlength=n_shards+1).tolist(),
            "limitations":["independent identical shard losses only","no entanglement or quantum channel",
                            "no holographic bulk/boundary map","no authenticated provenance or Byzantine behavior",
                            "threshold is imposed by toy code, not derived from architecture"]}


def run_all() -> dict[str, Any]:
    return {"suite":"ORION-LCL cross-disciplinary leads", "date":"2026-12-14",
            "global_status":"synthetic research-design package; not empirical validation",
            "capacity":capacity_models(),
            "landauer":landauer_accounting(1000,300),
            "kibble_zurek_analogue":phase_field_kz(),
            "reconstruction":classical_erasure_reconstruction()}


if __name__ == "__main__":
    p=argparse.ArgumentParser(); p.add_argument("--output",default="ORION-LCL-LEADS-RESULTS.json")
    args=p.parse_args(); result=run_all(); Path(args.output).write_text(json.dumps(result,indent=2)+"\\n")
    print(json.dumps(result,indent=2))
