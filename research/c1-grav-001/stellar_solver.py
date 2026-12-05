import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq
from scipy.interpolate import CubicSpline
from functools import lru_cache
# Einstein units G*=c=M_sun=1. Jordan rest density rho, p=K rho^2,
# epsilon=rho+p. DEF scalar v=chi/(sqrt(2) Mpl).
K=200.; MSUN_KM=1.4766250385
class Model:
 def __init__(self,b=.1,tol=2e-9,rmax=1e4,step=.12):
  self.b=b;self.tol=tol;self.rmax=rmax;self.step=step
  if b:
   def rhs(v,F):return [-2*np.sqrt(2)*b*F[0]/np.sqrt(F[0]+6*b*b)]
   a=solve_ivp(rhs,(0,-.5),[1.],rtol=1e-12,atol=1e-14,dense_output=True)
   c=solve_ivp(rhs,(0,.5),[1.],rtol=1e-12,atol=1e-14,dense_output=True)
   x=np.linspace(-.5,.5,2001); y=np.where(x<0,a.sol(x)[0],c.sol(x)[0]);self.F=CubicSpline(x,y)
 def coupling(self,v):
  if not self.b:return 1.,0.
  F=float(self.F(v))
  if F<=0 or abs(v)>.49:raise ValueError('field domain')
  return F**-.5,np.sqrt(2)*self.b/np.sqrt(F+6*self.b*self.b)
 def integrate(self,rhoc,vc=0):
  # enthalpy h=ln(1+2K rho) avoids a pressure surface floor.
  hc=np.log1p(2*K*rhoc); A,alpha=self.coupling(vc);ec=rhoc+K*rhoc**2;pc=K*rhoc**2;r0=1e-5
  ps=4*np.pi*A**4*alpha*(ec-3*pc)*r0/3
  initial=[4*np.pi*A**4*ec*r0**3/3,vc+ps*r0/2,ps,hc,4*np.pi*A**3*rhoc*r0**3/3]
  def rhs(r,y):
   mass,v,psi,h,mb=y;rho=np.expm1(max(h,0))/(2*K);p=K*rho*rho;e=rho+p;A,alpha=self.coupling(v)
   nup=2*(mass+4*np.pi*r**3*A**4*p)/(r*(r-2*mass))+r*psi*psi
   return [4*np.pi*r*r*A**4*e+.5*r*(r-2*mass)*psi*psi,psi,
    4*np.pi*r*A**4/(r-2*mass)*(alpha*(e-3*p)+r*psi*(e-p))-2*(r-mass)/(r*(r-2*mass))*psi,
    -.5*nup-alpha*psi,4*np.pi*r*r*A**3*rho/np.sqrt(1-2*mass/r)]
  def surface(r,y):return y[3]
  surface.terminal=True;surface.direction=-1
  sol=solve_ivp(rhs,(r0,100),initial,events=surface,rtol=self.tol,atol=self.tol*1e-3,max_step=self.step)
  if not sol.success or not len(sol.t_events[0]):raise RuntimeError('surface failed')
  R=sol.t[-1];ms,vs,ps,_,mb=sol.y[:,-1];A,_=self.coupling(vs)
  nu=2*ms/(R*(R-2*ms))+R*ps*ps
  alpha_s=2*ps/nu
  def vac(t,y):
   r=np.exp(t);mass,v,w=y
   return [.5*r*(1-2*mass/r)*w*w,w,-r/(r-2*mass)*w]
  ext=solve_ivp(vac,(np.log(R),np.log(self.rmax)),[ms,vs,R*ps],rtol=self.tol,atol=self.tol*1e-4,max_step=.15)
  mass,v,w=ext.y[:,-1];q=self.rmax*w*(1-2*mass/self.rmax)
  Minf=mass+.5*q*q/self.rmax;vinf=v+w*(1-mass/self.rmax)
  return dict(rhoc=rhoc,vc=vc,vinf=vinf,M=Minf,Mb=mb,R_E=R,R_J=A*R,R_J_km=A*R*MSUN_KM,alpha_DEF=alpha_s,alpha_canonical=alpha_s/np.sqrt(2),q=q,charge_flux_check=q/Minf,central_F=self.coupling(vc)[0]**-2,sound_speed2_c=2*K*rhoc/(1+2*K*rhoc),steps=len(sol.t),profile=sol)
 def star(self,rhoc,vinf=0):
  if not self.b:return self.integrate(rhoc)
  def fun(vc):return self.integrate(rhoc,vc)['vinf']-vinf
  vc=brentq(fun,vinf-.15,vinf+.05,xtol=2e-12)
  return self.integrate(rhoc,vc)
 def target(self,mass,vinf=0,kind='M',bracket=(1e-5,1e-3)):
  rho=brentq(lambda l:self.star(np.exp(l),vinf)[kind]-mass,np.log(bracket[0]),np.log(bracket[1]),xtol=2e-10)
  return self.star(np.exp(rho),vinf)
def clean(s):return {k:float(v) if isinstance(v,(float,np.floating)) else v for k,v in s.items() if k!='profile'}
if __name__=='__main__':
 import json,time
 t=__import__('time').time();m=Model()
 for rho in [1e-5,.0001,.0003,.0006,.001]:
  s=m.star(rho);print(json.dumps(clean(s)),flush=True)
 print('seconds',__import__('time').time()-t)
