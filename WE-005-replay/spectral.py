from pathlib import Path
import json,csv,hashlib
import numpy as np,scipy
from scipy.integrate import solve_ivp
from scipy.optimize import least_squares
P=Path(__file__).resolve().parent;rng=np.random.default_rng(20261205);S={}
def write(name,rows):
 with (P/name).open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
f=P/'we004_hidden_witness.npz';w=np.load(f);C=w['C'];M=np.column_stack([w['M2'],w['M4']])/np.sqrt(12)
U,s,Vh=np.linalg.svd(M,full_matrices=True);rank=np.sum(s>1e-10);assert rank==5
A=U[:,:rank].T@M
# Complex 14-component state; real Jacobian for 28 initial coordinates.
def dyn(z):
 a,b=z[:5],z[5:];B=np.einsum('kij,k->ij',C,b)
 return -1j*np.r_[B@a.conj(),np.einsum('kij,i,j->k',C,a,a)]
def extended(t,v):
 z=v[:14];W=v[14:].reshape(14,28);a,b=z[:5],z[5:];Wa,Wb=W[:5],W[5:];B=np.einsum('kij,k->ij',C,b)
 DWa=-1j*(B@Wa.conj()+np.einsum('kij,j,kl->il',C,a.conj(),Wb))
 DWb=-2j*np.einsum('kij,i,jl->kl',C,a,Wa)
 return np.r_[dyn(z),np.concatenate([DWa,DWb]).ravel()]
def predict(z,times,sensitivity=True,rtol=2e-10):
 if sensitivity:
  W=np.c_[np.eye(14),1j*np.eye(14)];v=np.r_[z,W.ravel()];rhs=extended
 else:v=z;rhs=lambda t,z:dyn(z)
 so=solve_ivp(rhs,(0,times[-1]),v,method='DOP853',t_eval=times,rtol=rtol,atol=rtol*.01);assert so.success
 y=(A@so.y[:14]).T;values=np.concatenate([y.real,y.imag],axis=1).ravel()
 if not sensitivity:return values
 jac=np.array([A@v.reshape(14,28) for v in so.y[14:].T]);jac=np.concatenate([jac.real,jac.imag],axis=1).reshape(-1,28)
 return values,jac
def randstate():
 z=rng.normal(size=14)+1j*rng.normal(size=14);return z/np.linalg.norm(z)
Z=[('generic',randstate()) for _ in range(16)]
for j in range(4):
 z=randstate();z[:5]=0;Z.append(('high_only',z/np.linalg.norm(z)))
Z.append(('zero',np.zeros(14,complex)))
rows=[]
for trial,(typ,z) in enumerate(Z):
 for dt in (.05,.2,.5):
  t=np.arange(6)*dt;val,jac=predict(z,t)
  for L in range(1,7):
   sv=np.linalg.svd(jac[:10*L],compute_uv=False);r=int(np.sum(sv>1e-8))
   rows.append(dict(trial=trial,kind=typ,dt=dt,history=L,rank=r,min_singular=float(sv[-1]) if len(sv)==28 else 0,condition=float(sv[0]/sv[-1]) if len(sv)==28 and sv[-1]>1e-14 else 'inf'))
write('G_spectral_rank.csv',rows)
S['rank']={str(dt):{typ:{str(L):dict(full_rank=sum(r['rank']==28 for r in rows if r['dt']==dt and r['kind']==typ and r['history']==L),rank_range=[min(r['rank'] for r in rows if r['dt']==dt and r['kind']==typ and r['history']==L),max(r['rank'] for r in rows if r['dt']==dt and r['kind']==typ and r['history']==L)],min_sv_median=float(np.median([r['min_singular'] for r in rows if r['dt']==dt and r['kind']==typ and r['history']==L]))) for L in range(1,7)} for typ in ('generic','high_only','zero')} for dt in (.05,.2,.5)}
z=Z[0][1];t=np.arange(6)*.2;val,J=predict(z,t);v=rng.normal(size=28);v/=np.linalg.norm(v);d=v[:14]+1j*v[14:];eps=1e-5
fd=(predict(z+eps*d,t,False)-predict(z-eps*d,t,False))/(2*eps);err=float(np.linalg.norm(fd-J@v)/max(1,np.linalg.norm(fd)));assert err<1e-6;S['fd_error']=err
# local inverse with approximate starting point, not blind recovery
rows=[]
for i in range(6):
 z=randstate();t=np.arange(6)*.5;target=predict(z,t,False);q=np.r_[z.real,z.imag];d=rng.normal(size=28);d*=.05/np.linalg.norm(d);guess=q+d
 for noise in (0.,1e-5,1e-3):
  y=target+noise*rng.normal(size=target.shape);cache={}
  def ev(q):
   if 'q' not in cache or not np.array_equal(q,cache['q']):
    yhat,j=predict(q[:14]+1j*q[14:],t);cache.update(q=q.copy(),r=yhat-y,j=j)
   return cache['r'],cache['j']
  fit=least_squares(lambda q:ev(q)[0],guess,jac=lambda q:ev(q)[1],max_nfev=40,gtol=1e-11,ftol=1e-11,xtol=1e-11)
  rows.append(dict(trial=i,noise_std=noise,initial_error=.05,final_state_error=float(np.linalg.norm(fit.x-q)),residual=float(np.linalg.norm(fit.fun)),nfev=fit.nfev,success=bool(fit.success)))
write('G_local_inverse.csv',rows);S['inverse']={str(noise):dict(max_error=max(r['final_state_error'] for r in rows if r['noise_std']==noise),median_error=float(np.median([r['final_state_error'] for r in rows if r['noise_std']==noise])),success=sum(r['success'] for r in rows if r['noise_std']==noise)) for noise in (0.,1e-5,1e-3)}
h=w['h'];z1=np.r_[np.zeros(5),np.zeros(9)].astype(complex);z2=np.r_[np.zeros(5),h].astype(complex)
assert np.linalg.norm(dyn(z1))+np.linalg.norm(dyn(z2))==0 and np.linalg.norm(M@(z2-z1))<1e-12
S['stationary_witness']=dict(state_distance=float(np.linalg.norm(z2-z1)),observation_difference=float(np.linalg.norm(M@(z2-z1))),derivative_norm=0)
S['provenance']=dict(witness_sha256=hashlib.sha256(f.read_bytes()).hexdigest(),numpy=np.__version__,scipy=scipy.__version__,seed=20261205)
(P/'spectral_summary.json').write_text(json.dumps(S,indent=2)+'\n');print(json.dumps(S,indent=2))
