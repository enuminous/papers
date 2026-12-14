#!/usr/bin/env python3
"""CIG-001 coordinate-assisted synthetic pilot; not a blind causal-set reconstruction."""
import json, math, pathlib, sys
import numpy as np

SEED = 20261213
rng = np.random.default_rng(SEED)
eps, k = 0.2, 1.0
Lx, T = 2*math.pi, 2.0
N = 200_000
nbins = 32

def sigma(x): return eps*np.cos(k*x)
def rho(x): return np.exp(2*sigma(x))
def curvature_2d(x):
    # For ds^2=e^(2 sigma(x))(-dt^2+dx^2), R=-2 e^(-2 sigma) sigma''.
    return 2*eps*k*k*np.exp(-2*sigma(x))*np.cos(k*x)

# Test 1: causal-order invariance under positive conformal rescaling.
M = 5000
chart = 2.0
x1 = rng.uniform(0, chart, M); t1 = rng.uniform(0, T, M)
x2 = rng.uniform(0, chart, M); t2 = rng.uniform(0, T, M)
dt = t2-t1; dx = np.abs(x2-x1)
causal_flat = (dt > 0) & (dt > dx)
causal_conf = (dt > 0) & (dt > dx)  # positive conformal factor preserves future light cones.
causal_agreement = float(np.mean(causal_flat == causal_conf))

# Test 2: exact volume scaling and recovery of sigma from the local volume ratio.
xgrid = np.linspace(0, Lx, 10001)
ratio = np.exp(2*sigma(xgrid))
sigma_recovered = 0.5*np.log(ratio)
scale_rmse_exact = float(np.sqrt(np.mean((sigma_recovered-sigma(xgrid))**2)))

# Test 3: Monte Carlo density reconstruction using spatial bins (coordinate-assisted).
xx = np.linspace(0, Lx, 20001)
weights = rho(xx)
cdf = np.cumsum(weights); cdf = (cdf-cdf[0])/(cdf[-1]-cdf[0])
samples = np.interp(rng.random(N), cdf, xx)
counts, edges = np.histogram(samples, bins=nbins, range=(0,Lx))
centres = 0.5*(edges[:-1]+edges[1:])
width = edges[1]-edges[0]
emp_density = counts/(N*width)
sigma_hat = 0.5*np.log(np.maximum(emp_density, 1e-15))
sigma_true = sigma(centres)
sigma_hat -= np.mean(sigma_hat)
sigma_true_c = sigma_true - np.mean(sigma_true)
rmse_mc = float(np.sqrt(np.mean((sigma_hat-sigma_true_c)**2)))
corr_mc = float(np.corrcoef(sigma_hat, sigma_true_c)[0,1])

# Test 4: curvature formula against independent finite differences.
h = 1e-4
sig = sigma(xgrid)
sigpp_fd = (sigma(xgrid+h)-2*sig+sigma(xgrid-h))/(h*h)
R_fd = -2*np.exp(-2*sig)*sigpp_fd
R_exact = curvature_2d(xgrid)
curv_rmse = float(np.sqrt(np.mean((R_fd-R_exact)**2)))
curv_corr = float(np.corrcoef(R_fd,R_exact)[0,1])

# Test 5: causal-relation relabeling invariance.
P = 100
xt = rng.uniform(0, chart, P); tt = rng.uniform(0,T,P)
C = (tt[None,:] > tt[:,None]) & (np.abs(xt[None,:]-xt[:,None]) < (tt[None,:]-tt[:,None]))
perm = rng.permutation(P)
Cp = C[np.ix_(perm,perm)]
inv = np.argsort(perm)
permutation_recovery = bool(np.array_equal(C, Cp[np.ix_(inv,inv)]))

tests = {
  "causal_order_conformal_invariance": {"pass": causal_agreement == 1.0, "agreement_fraction": causal_agreement, "pairs": M},
  "analytic_volume_scale_recovery": {"pass": scale_rmse_exact < 1e-12, "sigma_rmse": scale_rmse_exact, "grid_points": len(xgrid)},
  "monte_carlo_volume_density_recovery": {"pass": bool(corr_mc > 0.9), "events": N, "bins": nbins, "sigma_rmse_up_to_global_offset": rmse_mc, "correlation": corr_mc, "note": "Coordinate-binned event density; not blind causal-order-only reconstruction."},
  "curvature_formula_finite_difference_check": {"pass": bool(curv_rmse < 1e-6 and curv_corr > 0.999999), "rmse": curv_rmse, "correlation": curv_corr},
  "causal_relation_relabeling_invariance": {"pass": permutation_recovery}
}
results = {
  "experiment": "CIG-001 coordinate-assisted synthetic pilot",
  "status": "COMPLETED_SYNTHETIC_PILOT_NOT_BLIND_RECONSTRUCTION",
  "seed": SEED,
  "model": {"dimension": 2, "metric": "ds^2=exp(2 sigma(x))(-dt^2+dx^2)", "sigma": "0.2 cos(x)", "spatial_chart_length": Lx, "time_extent": T},
  "tests": tests,
  "limitations": ["Synthetic 1+1D conformal model only.", "No blind causal-set embedding or manifold-likeness test.", "No quantum entanglement observables.", "No dynamical law or Einstein-equation derivation.", "Monte Carlo density estimate uses coordinate bins and is not a blind causal-set reconstruction."],
  "interpretation": "Mathematical identities and a coordinate-assisted sampling estimator pass. This does not demonstrate that information generates spacetime or gravity."
}
out = pathlib.Path("results.json")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps(results, indent=2) + "\n")
print(json.dumps(results, indent=2))
if not all(v["pass"] for v in tests.values()):
    sys.exit(1)
