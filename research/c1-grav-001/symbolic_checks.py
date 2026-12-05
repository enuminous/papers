"""Algebraic checks independent of numerical integrators."""
import sympy as s
from pathlib import Path
import json
Z,k,mu,dotA,A0,A=s.symbols('Z k mu dotA A0 A',positive=True,real=True)
L=Z*(dotA-k*A0)**2/2+mu**2*A0**2/2-mu**2*A**2/2
constraint=s.solve(s.diff(L,A0),A0)[0]
reduced=s.simplify(L.subs(A0,constraint))
K=s.simplify(s.diff(reduced,dotA,2))
assert s.simplify(K-Z*mu**2/(Z*k**2+mu**2))==0
z=s.symbols('z',real=True)
xi=s.Rational(1,6); F=1-xi*z*z
dv2=s.simplify(1/(2*F)+s.Rational(3,4)*(s.diff(F,z)/F)**2)
assert s.simplify(dv2-1/(2*F**2))==0
r=s.symbols('r',positive=True)
w=s.sqrt(1+r*r)*s.exp(-r*r)
assert s.simplify(s.diff(s.log(w),r)+r*(1+2*r*r)/(1+r*r))==0
# Elimination and positivity are identities with declared Z>0, mu>0.
result={'longitudinal_constraint':str(constraint),'K_L':str(K),
 'canonical_conformal_scalar_dv_dz_squared':str(dv2),
 'weight_log_derivative':str(s.simplify(s.diff(s.log(w),r))),
 'checks_passed':3,'scope':'symbolic algebra under stated assumptions; no formal proof-assistant verification'}
(Path(__file__).parent/'results'/'symbolic_checks.json').write_text(json.dumps(result,indent=2))
print(json.dumps(result))
