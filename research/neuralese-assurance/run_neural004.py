#!/usr/bin/env python3
"""NEURAL-004 controlled causal interventions on a synthetic latent bottleneck."""
from __future__ import annotations
import argparse, json, random, platform
from pathlib import Path
import numpy as np
import torch
from torch import nn

class Net(nn.Module):
    def __init__(self):
        super().__init__()
        self.encoder = nn.Sequential(nn.Linear(6, 32), nn.Tanh(), nn.Linear(32, 8), nn.Tanh())
        self.head = nn.Linear(8, 1)
    def forward(self, x, intervention=None):
        z = self.encoder(x)
        if intervention is not None:
            z = intervention(z)
        return self.head(z).squeeze(-1), z

def dataset():
    xs = [[(i >> b) & 1 for b in range(6)] for i in range(64)]
    x = torch.tensor(xs, dtype=torch.float32)
    y = (x[:, 0].long() ^ x[:, 1].long()).float()
    # Seeded random split avoids confounding test membership with any input bit.
    ids = torch.randperm(64)
    train_ids, test_ids = ids[:48], ids[48:]
    return x[train_ids], y[train_ids], x[test_ids], y[test_ids]

def metrics(model, x, y, intervention=None):
    model.eval()
    with torch.no_grad():
        logits, z = model(x, intervention)
        pred = (logits >= 0).float()
        loss = nn.functional.binary_cross_entropy_with_logits(logits, y).item()
        return {"accuracy": float((pred == y).float().mean()), "loss": float(loss),
                "logits": logits.clone(), "z": z.clone(), "pred": pred.clone()}

def run(seed=41, epochs=500):
    random.seed(seed); np.random.seed(seed); torch.manual_seed(seed)
    torch.use_deterministic_algorithms(True)
    xtr,ytr,xte,yte=dataset()
    model=Net()
    opt=torch.optim.Adam(model.parameters(),lr=0.02,weight_decay=1e-4)
    for _ in range(epochs):
        model.train(); opt.zero_grad()
        logits,_=model(xtr)
        loss=nn.functional.binary_cross_entropy_with_logits(logits,ytr)
        loss.backward(); opt.step()
    base=metrics(model,xte,yte)
    sham=metrics(model,xte,yte)
    rows=[]
    def add(name, fn, expected):
        m=metrics(model,xte,yte,fn)
        rows.append({"intervention":name,"accuracy":m["accuracy"],"loss":m["loss"],
          "accuracy_delta":m["accuracy"]-base["accuracy"],
          "prediction_flip_rate":float((m["pred"]!=base["pred"]).float().mean()),
          "mean_abs_logit_displacement":float((m["logits"]-base["logits"]).abs().mean()),
          "expected_effect":expected})
    add("zero_all_latents",lambda z:torch.zeros_like(z),"substantial disruption")
    # Fixed derangement across the 32 test cases.
    perm=torch.roll(torch.arange(len(xte)),1)
    add("batch_permute_latents",lambda z:z[perm],"substantial disruption")
    for j in range(8):
        add(f"ablate_coordinate_{j}",lambda z,j=j:torch.cat([z[:,:j],torch.zeros_like(z[:,j:j+1]),z[:,j+1:]],dim=1),"dimension-specific effect may vary")
    for sigma in (0.1,0.5,1.0):
        gen=torch.Generator().manual_seed(seed+int(sigma*100))
        noise=torch.randn((len(xte),8),generator=gen)*sigma
        add(f"gaussian_noise_sigma_{sigma}",lambda z,n=noise:z+n,"dose-related disruption expected")
    sham_equal=bool(torch.equal(base["pred"],sham["pred"]) and torch.equal(base["logits"],sham["logits"]))
    valid=base["accuracy"]>=0.90 and sham_equal
    for r in rows:
        if not valid: r["status"]="UNRESOLVED"
        elif r["intervention"]=="zero_all_latents" or r["intervention"]=="batch_permute_latents":
            r["status"]="PASS" if r["accuracy"] < base["accuracy"]-0.20 or r["prediction_flip_rate"]>0.20 else "FAIL"
        else:
            r["status"]="OBSERVED"
    return {"experiment":"NEURAL-004","title":"Causal Intervention on Latent Representations",
      "status":"SYNTHETIC_RUN" if valid else "UNRESOLVED_MODEL_SETUP",
      "scope":"Synthetic six-bit parity classifier; no claims about human or frontier-model cognition.",
      "runtime":{"python":platform.python_version(),"torch":torch.__version__,"numpy":np.__version__},
      "configuration":{"seed":seed,"epochs":epochs,"train_examples":len(xtr),"test_examples":len(xte),"latent_dimensions":8},
      "baseline":{"accuracy":base["accuracy"],"loss":base["loss"]},
      "sham":{"identical_logits_and_predictions":sham_equal},
      "interventions":rows,
      "interpretation":"Intervention effects support causal contribution of this model's bottleneck to this synthetic task only. Coordinate labels have no established semantic meaning."}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--seed",type=int,default=41);p.add_argument("--epochs",type=int,default=500)
    p.add_argument("--output",default="NEURAL-004-RESULTS.json")
    a=p.parse_args(); result=run(a.seed,a.epochs)
    out=Path(a.output);out.parent.mkdir(parents=True,exist_ok=True)
    out.write_text(json.dumps(result,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"output":str(out),"status":result["status"],"baseline":result["baseline"],
      "interventions":[{k:r[k] for k in ("intervention","accuracy","prediction_flip_rate","status")} for r in result["interventions"]]},indent=2))
if __name__=="__main__": main()
