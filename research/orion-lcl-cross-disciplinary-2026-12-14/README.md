# ORION–LCL Cross-Disciplinary Follow-Through

See [PROTOCOL.md](PROTOCOL.md) for the research plan, evidence boundaries, references, and experiment definitions.

## Run

```bash
python -m pip install numpy pytest
python run_leads.py --output ORION-LCL-LEADS-RESULTS.json
pytest -q
```

## Included models

- normalized volume-versus-area scaling comparison;
- Landauer lower-bound calculator;
- 2D complex-order-parameter quench toy with phase-winding defect count;
- classical `k-of-n` erasure reconstruction toy.

**All outputs are synthetic or theoretical calculations. None is an empirical measurement, a quantum simulation, a holographic reconstruction, or validation of TriSphere/LCL.**
