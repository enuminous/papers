import numpy as np,json
rng=np.random.default_rng(29001)
N=1000; H=30; lam=.8
s=rng.normal(size=(N,2)); c=s+rng.normal(size=(N,2)); x=rng.normal(size=(N,2)); y=x.copy()
for _ in range(H): y=c+lam*(y-c)
a={'max_closed_form_error':float(np.max(abs(y-(c+lam**H*(x-c))))),'mean_center_error':float(np.linalg.norm(c-s,axis=1).mean()),'mean_step_residual':float(np.linalg.norm((1-lam)*(y-c),axis=1).mean())}
z=y.copy()
for _ in range(H): z=c+(z-c)/lam
b={'max_roundtrip_error':float(np.max(abs(z-x)))}
out={}
for world in ['valid','false','single_corrupt','joint_corrupt','ambiguous','regime_change']:
 truth=s.copy(); initial=s.copy() if world in ['valid','single_corrupt','joint_corrupt','ambiguous','regime_change'] else s+np.array([2.,0.])
 if world=='regime_change': truth=s+np.array([2.,0.])
 state=rng.bit_generator.state
 for arm in ['fixed','expansion_locked','unrestricted','bounded','audited']:
  rng.bit_generator.state=state
  center=initial.copy(); accepted=np.zeros(N,int); complexity=np.zeros(N,int)
  for t in range(H):
   e1=truth+rng.normal(0,.15,(N,2)); e2=truth+rng.normal(0,.15,(N,2))
   if world in ['single_corrupt','joint_corrupt']: e1+=np.array([2.,0.])
   if world=='joint_corrupt': e2+=np.array([2.,0.])
   if world=='ambiguous': e1[:,0]=initial[:,0]+1; e2[:,0]=initial[:,0]-1
   if arm!='fixed': complexity+=1
   if arm in ['fixed','expansion_locked']: continue
   target=e1 if arm!='audited' else (e1+e2)/2
   gate=np.ones(N,bool) if arm=='unrestricted' else np.linalg.norm(target-center,axis=1)>.5
   if arm=='audited': gate &= np.linalg.norm(e1-e2,axis=1)<.65
   center[gate]+=.5*(target[gate]-center[gate]); accepted+=gate
  err=np.linalg.norm(center-truth,axis=1)
  out[world+'/'+arm]={'aligned_fraction':float(np.mean(err<.5)),'mean_error':float(err.mean()),'revision_coverage':float(np.mean(accepted>0)),'mean_revisions':float(accepted.mean()),'mean_expansion_steps':float(complexity.mean())}
p=rng.normal(size=(N,2)); q=rng.normal(size=(N,2)); u=rng.normal(size=(N,2)); v=rng.normal(size=(N,2)); e={'max_distance_difference':float(np.max(abs(np.linalg.norm((p-u)-(q-u),axis=1)-np.linalg.norm((p-v)-(q-v),axis=1))))}
print(json.dumps({'seed':29001,'N_per_world':N,'horizon':H,'A':a,'B':b,'C_D_H':out,'E':e,'F':'UNRESOLVED: no canonical membrane/avatar definition','G':'UNRESOLVED: no canonical J=3 definition'},indent=2))
