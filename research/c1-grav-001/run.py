"""Reproduce C1-GRAV-001. This is model mathematics, not an observational fit."""
import json, csv, hashlib, platform
from pathlib import Path
import numpy as np
import scipy
from scipy.integrate import solve_ivp, simpson
from stellar_solver import Model, clean

ROOT=Path(__file__).resolve().parent
OUT=ROOT/'results'; OUT.mkdir(exist_ok=True)
gates=[]
def gate(name,value,limit,kind='abs_lt'):
    passed=abs(value)<limit if kind=='abs_lt' else value>limit
    gates.append(dict(name=name,value=float(value),criterion=kind,limit=float(limit),passed=bool(passed)))
def savecsv(name,header,rows):
    with (OUT/name).open('w') as f:
        w=csv.writer(f);w.writerow(header);w.writerows(rows)

def pulsar():
    b=.001
    m=Model(b=b,tol=2e-9,step=.12)
    s=m.target(1.46)
    t=Model(b=b,tol=2e-10,step=.06,rmax=2e4).target(1.46)
    a0=np.sqrt(2)*b/np.sqrt(1+6*b*b)
    a=s['alpha_DEF'];delta=a-a0
    p=.3547907398724*86400; e=.34e-6
    # Bare-G mass unit labels follow the frozen inherited solver; not measured-G calibrated.
    tsun=4.925490947e-6; M=1.46+.18; red=1.46*.18/M; eta=red/M
    n=2*np.pi/p
    fe=(1+e*e/2)/(1-e*e)**2.5
    d=-4*np.pi**2*tsun*red/p*delta**2*fe
    B=5/96*delta**2
    gr=-192*np.pi/5*(tsun*M*n)**(5/3)*eta*(1+73*e*e/24+37*e**4/96)/(1-e*e)**3.5
    Fpaper=(1+e*e/2)*(1-e*e)/(1+73*e*e/24+37*e**4/96)
    reconstructed=gr*B*(p/(2*np.pi*tsun*M))**(2/3)*Fpaper
    gate('pulsar_charge_tolerance_relative',(t['alpha_DEF']-a)/a,1e-5)
    gate('pulsar_mass_target',s['M']-1.46,1e-7)
    gate('pulsar_tail_charge_relative',(s['charge_flux_check']-a)/a,1e-5)
    zero=Model(b=0).target(1.46)
    gate('pulsar_GR_zero_charge',zero['alpha_DEF'],1e-14)
    gate('pulsar_two_dipole_formulas_relative',(d-reconstructed)/d,1e-12)
    # One checked perturbation of background scalar at fixed baryon mass.
    eps=5e-5
    plus=m.target(s['Mb'],vinf=eps,kind='Mb')
    minus=m.target(s['Mb'],vinf=-eps,kind='Mb')
    fd=(np.log(plus['M'])-np.log(minus['M']))/(2*eps)
    gate('pulsar_fixed_baryon_derivative_relative',(fd-a)/a,1e-3)
    gamma=-2*a0*a0/(1+a0*a0)
    # Gaussian 2-standard-uncertainty interval is only a reference diagnostic.
    cassini_z=(gamma-2.1e-5)/2.3e-5
    old0=np.sqrt(2)*.1/np.sqrt(1+6*.1**2)
    oldgamma=-2*old0*old0/(1+old0*old0)
    threshold=6.582119569e-16*n
    ratios=np.array([0,.25,.5,.75,.9,.99,1,1.1,2.])
    factors=np.maximum(1-ratios**2,0)**1.5
    savecsv('dipole_threshold_kinematics.csv',['ms_over_hbarOmega','phase_space_factor','status'],
            [(r,f,'illustrative fixed-charge circular factor; NOT massive-star solution') for r,f in zip(ratios,factors)])
    return dict(status='demonstrated within toy matter extension; no likelihood fit',b=b,
        star=clean(s),refined_star=clean(t),white_dwarf_DEF_charge_weak_limit=a0,
        delta_DEF_charge=delta,B=B,Pbdot_dipole_s_per_s=d,Pbdot_GR_reference_s_per_s=gr,
        dipole_over_3p2e_minus15_uncertainty=abs(d)/3.2e-15,
        dotG_over_G_per_year=0,gamma_minus_one=gamma,Cassini_standard_uncertainty_offset=cassini_z,
        old_b0p1_gamma_minus_one=oldgamma,fixed_baryon_charge=fd,
        hbarOmega_eV=threshold,G_N_over_Gstar=1+a0*a0,
        interpretation='WD charge is weak-body approximation; toy EOS and bare-G mass labels prevent calibrated inference. Nonzero dipole is a prediction of stipulated parameters, not detection. Massive thresholds are illustrative only.')

def energy_solve(rmax=12,tol=1e-10,step=.02):
    amp=.1;xi=1/6;k=np.sqrt(2*xi)
    def vf(r):
        v=amp*np.exp(-r*r); vp=-2*r*v;vpp=(4*r*r-2)*v
        return v,vp,vpp
    r0=1e-6
    def rhs(r,y):
        _,vp,_=vf(r)
        return [y[1],-2*y[1]/r-y[0]*vp*vp/4]
    sol=solve_ivp(rhs,(r0,rmax),[1.,0.],rtol=tol,atol=tol*1e-3,max_step=step,dense_output=True)
    # Keep diagnostic spacing fixed when expanding the exterior domain.
    rr=np.linspace(r0,rmax,int(rmax/.00025)+1)
    u,up=sol.sol(rr);C=u[-1]+rr[-1]*up[-1];ps=u/C; pp=up/C
    v,vp,vpp=vf(rr); F=1/np.cosh(k*v)**2
    z=np.tanh(k*v)/np.sqrt(xi);zp=np.sqrt(2)*F*vp
    zpp=np.sqrt(2)*F*(vpp-2*k*np.tanh(k*v)*vp*vp)
    s=np.cosh(k*v)**.5
    t=.5*k*np.tanh(k*v)*vp
    tp=.5*k*(k/np.cosh(k*v)**2*vp*vp+np.tanh(k*v)*vpp)
    pj=ps*s;lp=pp/ps+t
    lapj=s*(-ps*vp*vp/4+2*pp*t+ps*(tp+t*t+2*t/rr))
    Rj=-8*lapj/pj**5
    # Einstein G*=1 => kappa=8pi, phi=Mpl*z=z/sqrt(8pi).
    rho=Rj/(16*np.pi)
    gradz2=zp*zp/pj**4
    lapz=(zpp+(2/rr+2*lp)*zp)/pj**4
    rhs_density=(.5*(1-4*xi)*gradz2-2*xi*z*lapz)/(8*np.pi*F)
    mass=-2*rr[-1]**2*pp[-1]
    volume_mass=.5*simpson(rr*rr*ps*vp*vp,x=rr)
    # Independent finite-difference differential residual on the Einstein constraint.
    ppp_fd=np.gradient(pp,rr,edge_order=2)
    residual=ppp_fd+2*pp/rr+ps*vp*vp/4
    sl=(rr>.05)&(rr<4)
    fd_res=np.max(abs(residual[sl]))/max(np.max(abs(ps*vp*vp/4)),1e-30)
    # rho identity is algebraically separate Jordan Hamiltonian vs scalar stress construction.
    density_res=np.max(abs(rho-rhs_density))/np.max(abs(rho))
    weighted=np.max(np.sqrt(1+rr*rr)*abs(z))
    # tanh(x)<=x and sqrt(1+r^2)exp(-r^2)<=1 => analytic norm upper bound.
    norm_upper=np.sqrt(2)*amp
    return (dict(rmax=rmax,ADM_mass_over_L=mass,mass_volume_integral=volume_mass,
       min_F=float(F.min()),min_psi=float(pj.min()),min_Jordan_rho_L2=float(rho.min()),
       min_areal_radius_derivative=float(np.min(pj**2*(1+2*rr*lp))),
       finite_difference_constraint_relative=fd_res,Jordan_Hamiltonian_scalar_identity_relative=density_res,
       weighted_z_norm_sampled=weighted,weighted_z_norm_analytic_upper=norm_upper,
       kappa_C1_over2_upper=xi*norm_upper**2,regularity_lower_bound_u=1-amp*amp/8),
       np.column_stack([rr,v,F,ps,pj,rho]))

def energy():
    base,profile=energy_solve();tight,_=energy_solve(24,1e-12,.01)
    gate('energy_ADM_resolution_domain_relative',(tight['ADM_mass_over_L']-base['ADM_mass_over_L'])/base['ADM_mass_over_L'],1e-5)
    gate('energy_mass_surface_volume_relative',(base['ADM_mass_over_L']-base['mass_volume_integral'])/base['ADM_mass_over_L'],1e-6)
    # FD method is second order; protocol primary residual uses independent scalar-stress identity.
    gate('energy_Jordan_constraint_identity_relative',base['Jordan_Hamiltonian_scalar_identity_relative'],1e-6)
    gate('energy_independent_FD_constraint_relative',base['finite_difference_constraint_relative'],1e-6)
    gate('energy_F_positive',base['min_F'],0,'gt')
    gate('energy_ADM_positive',base['ADM_mass_over_L'],0,'gt')
    gate('energy_no_areal_turning_point',base['min_areal_radius_derivative'],0,'gt')
    gate('energy_theorem_smallness',base['kappa_C1_over2_upper'],1)
    savecsv('energy_profile.csv',['r_over_L','v_DEF','F','psi_E','psi_J','rho_J_L2'],profile[::100])
    return dict(status='supported classical Corollary 4.1 application with analytic norm bound; numerical constraint solution',
        base=base,refined=tight,
        theorem_check={'K_ij':0,'scalar_normal_derivative':0,'xi':1/6,'mass':0,'Lambda':0,
          'topology':'R^3, orientable and spin, regular centre, no inner boundary',
          'decay':'Gaussian scalar; conformal factors 1+M/(2r)+o(1/r)',
          'C0':0,'delta':.5,'q':.5,
          'smallness':'kappa*C1/2 <= 2*xi*amp^2=1/300<1; second inequality has zero left side',
          'scope':'time-symmetric Corollary4.1, not generic Theorem3.1; no quantum conjecture needed',
          'global_C1':'unresolved for interactions, matter, multiple fields, nonzero Lambda or non-time-symmetric data'},
        interpretation='Negative local Jordan rho can coexist with positive ADM. This is not a stability proof or empirical discovery.')

def params(t,eta,w,mu=1,k=.3,mode='T'):
    Z=1+eta*np.cos(w*t); Zp=-eta*w*np.sin(w*t); Zpp=-eta*w*w*np.cos(w*t)
    if Z<=0:raise ValueError('Z nonpositive: kinetic domain rejected')
    if mode=='T':
        K=Z; logp=Zp/Z;logpp=Zpp/Z-(Zp/Z)**2
    else:
        D=Z*k*k+mu*mu;K=Z*mu*mu/D
        logp=Zp/Z-k*k*Zp/D
        logpp=Zpp/Z-(Zp/Z)**2-k*k*Zpp/D+(k*k*Zp/D)**2
    Q=k*k+mu*mu/Z-.5*logpp-.25*logp*logp
    return Z,Zp,K,logp,Q

def floquet(eta,w,mode,tol=1e-10):
    if abs(eta)>=1:raise ValueError('Z crosses zero')
    T=2*np.pi/w
    def rhs(t,y):
        Q=params(t,eta,w,mode=mode)[-1];a,b,c,d=y
        return [c,d,-Q*a,-Q*b]
    sol=solve_ivp(rhs,(0,T),[1,0,0,1],method='DOP853',rtol=tol,atol=tol*1e-2,max_step=T/80)
    matrix=sol.y[:,-1].reshape(2,2);eig=np.linalg.eigvals(matrix)
    rate=max(0,float(np.log(max(abs(eig)))/T))
    return rate,float(np.linalg.det(matrix)),matrix

def vector():
    eta=.08;mu=1.;k=.3;omega0=np.sqrt(k*k+mu*mu);rows=[]
    for ratio in np.linspace(.8,1.2,81):
        w=2*omega0*ratio
        for mode in ['T','L']:
            rate,det,_=floquet(eta,w,mode);rows.append([ratio,w,mode,rate,det])
    savecsv('floquet_scan.csv',['omega_over_2Omega0','omega','mode','growth_rate','det_monodromy'],rows)
    peak=max((r for r in rows if r[2]=='T'),key=lambda r:r[3]);w=peak[1]
    fine=floquet(eta,w,'T',1e-12)
    gate('vector_monodromy_determinant',max(abs(r[4]-1) for r in rows),1e-7)
    gate('vector_Floquet_tolerance',fine[0]-peak[3],1e-5)
    controls=[floquet(0,2*omega0*r,mode)[0] for r in [.8,1,1.2] for mode in ['T','L']]
    gate('vector_no_drive_growth',max(controls),1e-9)
    try:floquet(1.1,w,'T');rejected=False
    except ValueError:rejected=True
    gate('vector_bad_Z_rejected',int(rejected),.5,'gt')
    # Prespecified scan selected peak is a resonance search, not a held-out test.
    # Cross-check through 20 drive periods in original and canonical coordinates.
    T=2*np.pi/w;tt=np.linspace(0,20*T,10001)
    def rhsA(t,y):
        A,Ad,pump=y;Z,Zp,_,_,_=params(t,eta,w)
        return [Ad,-Zp/Z*Ad-(k*k+mu*mu/Z)*A,.5*Zp*(k*k*A*A-Ad*Ad)]
    solA=solve_ivp(rhsA,(0,tt[-1]),[1.,0.,0.],t_eval=tt,method='DOP853',rtol=1e-11,atol=1e-13,max_step=T/100)
    def rhsY(t,y):return [y[1],-params(t,eta,w)[-1]*y[0]]
    solY=solve_ivp(rhsY,(0,tt[-1]),[np.sqrt(1+eta),0.],t_eval=tt,method='DOP853',rtol=1e-11,atol=1e-13,max_step=T/100)
    Z=1+eta*np.cos(w*tt);A,Ad,pump=solA.y
    E=.5*Z*(Ad*Ad+k*k*A*A)+.5*mu*mu*A*A
    gate('vector_original_canonical_relative',np.max(abs(A-solY.y[0]/np.sqrt(Z)))/max(abs(A)),1e-6)
    gate('vector_energy_pump_balance_relative',np.max(abs(E-E[0]-pump))/max(abs(E)),1e-6)
    savecsv('vector_pump.csv',['t','A_transverse','energy','pump_work'],zip(tt[::10],A[::10],E[::10],pump[::10]))
    return dict(status='linear prescribed-pump extension analyzed; not frozen C1 or full stellar simulation',
       eta=eta,mu=mu,k=k,peak_T={'ratio':peak[0],'omega':w,'Floquet_rate':peak[3]},
       peak_L=max(r[3] for r in rows if r[2]=='L'),no_drive_max_rate=max(controls),
       min_Z=1-eta,min_longitudinal_K=(1-eta)*mu**2/((1-eta)*k*k+mu*mu),
       high_frequency_speed_squared=1,
       action='-Z(phi) F^2/4 -mu^2 (A-dpi/mu)^2/2, Z=1+4g phi',
       constraints='Gauss constraint eliminates A0; divergence gives div(mu^2 B)=0; K_L=Z mu^2/(Z k^2+mu^2)',
       limitations='Positive quadratic kinetic terms and real principal cone on prescribed background only. Nonlinear scalar-vector-matter principal symbol and backreaction UNRESOLVED. Published Proca matter-conformal model not reproduced.')

if __name__=='__main__':
    results={}
    for name,func in [('pulsar',pulsar),('energy',energy),('vector',vector)]:
        print('RUN',name,flush=True);results[name]=func();print(json.dumps(results[name]),flush=True)
    results['gates']=gates
    results['environment']={'python':platform.python_version(),'numpy':np.__version__,'scipy':scipy.__version__}
    results['all_numeric_gates_pass']=all(g['passed'] for g in gates)
    (OUT/'results.json').write_text(json.dumps(results,indent=2))
    print('GATES',sum(g['passed'] for g in gates),'/',len(gates),flush=True)
    if not results['all_numeric_gates_pass']:raise SystemExit(1)
