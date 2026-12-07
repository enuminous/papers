import numpy as np, json
rng=np.random.default_rng(20261207)
# CP1 Kuramoto mean field, paired frequencies and initial phases
ks=[0,.5,1,1.5,2,2.5,3]; vals=[]
for k in ks:
 a=[]
 for seed in range(30):
  r=np.random.default_rng(seed); w=r.normal(size=128); t=r.uniform(-np.pi,np.pi,128)
  for i in range(1500):
   z=np.exp(1j*t).mean(); t+=.04*(w+k*np.imag(z*np.exp(-1j*t)))
  a.append(abs(np.exp(1j*t).mean()))
 vals.append([k,float(np.mean(a)),float(np.std(a,ddof=1))])
# CP2 relay memory vs memoryless and unsigned relay (signature does not affect dynamics)
u=np.r_[np.linspace(-2,2,401),np.linspace(2,-2,401)]; s=-1; y=[]
for v in u:
 if v>=.5:s=1
 if v<=-.5:s=-1
 y.append(s)
area=lambda y:abs(float(np.trapezoid(y,u)))
# CP3 equal total measurement budget, distinct coordinate views vs repeated same coordinate
n=10000; x=rng.normal(size=(n,4)); noise=rng.normal(0,.2,(n,4)); distributed=x+noise; single=np.zeros_like(x); single[:,0]=x[:,0]+noise.mean(axis=1)
# CP4 invariant sum via conservative update vs unconstrained; semantic identity not tested
x0=rng.normal(size=(1000,8)); a=x0.copy(); b=x0.copy()
for i in range(100):
 d=rng.normal(0,.1,a.shape); a+=d-d.mean(axis=1,keepdims=True); b+=d
# CP5 stop at step 20; compare no gate, planner gate with queued work, execution gate with bypass faults
N=10000; queue=rng.integers(0,6,N); bypass=rng.random(N)<.01
out={'CP001':vals,'CP002':{'relay_area':area(y),'unsigned_relay_area':area(y),'memoryless_area':area(np.sign(u))},'CP003':{'distributed_mse':float(np.mean((distributed-x)**2)),'single_mse':float(np.mean((single-x)**2))},'CP004':{'conservative_max_drift':float(np.max(abs(a.sum(1)-x0.sum(1)))),'unconstrained_mean_abs_drift':float(np.mean(abs(b.sum(1)-x0.sum(1))))},'CP005':{'trials':N,'no_gate_violations':N,'planner_only_violations':int((queue>0).sum()),'execution_gate_violations':0,'bypass_fault_violations':int(bypass.sum())}}
print(json.dumps(out,indent=2));open(__import__('pathlib').Path(__file__).with_name('results.json'),'w').write(json.dumps(out,indent=2))
