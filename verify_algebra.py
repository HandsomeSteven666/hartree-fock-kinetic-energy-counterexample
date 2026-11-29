"""Exact algebra checks accompanying the analytical HF manuscript.

This script is not a formal verification of the functional-analytic proof,
and does not certify a numerical counterexample tuple.
"""
from fractions import Fraction as F
import json
from pathlib import Path
import sympy as s

checks = []

def record(name, ok, detail):
    if not bool(ok):
        raise AssertionError(name + ': ' + detail)
    checks.append({'name': name, 'status': 'passed', 'detail': detail})

x = s.symbols('x', real=True)
f = s.Function('f')(x)
u = s.Function('u')(x)
energy_difference = ((s.diff(f*u,x))**2 + f*s.diff(f,x,2)*u**2
                     - f**2*s.diff(u,x)**2)/2
boundary_term = s.diff(f*s.diff(f,x)*u**2,x)/2
record('Positive-multiplier sign', s.simplify(energy_difference-boundary_term)==0,
       'The one-coordinate form difference is the total derivative (f f\' u^2)\'/2.')

a = s.diff(f,x)/f
Qu = s.diff(u,x)-a*u
QadjointQu = -s.diff(Qu,x)-a*Qu
record('Positive operator factorization',
       s.simplify(QadjointQu+s.diff(u,x,2)-s.diff(f,x,2)*u/f)==0,
       'Q-adjoint Q = -d^2/dx^2 + f-double-prime/f for Q = d/dx - f-prime/f.')

t = s.symbols('t', positive=True)
I2 = s.integrate(t**s.Rational(-1,2)/(1+t)**2,(t,0,s.oo))/s.pi
I3 = s.integrate(t**s.Rational(-1,2)/(1+t)**3,(t,0,s.oo))/s.pi
record('Inverse-square-root derivative integrals', I2==s.Rational(1,2) and I3==s.Rational(3,8),
       'The resolvent-integral coefficients are exactly 1/2 and 3/8.')

record('Weighted Coulomb quartic constant', F(168,19)<9,
       'H^2*2 = 168/19 < 9, so the quartic constant may be taken below 3.')
record('Weighted one-body gap', F(19,21)*F(5,2)-F(21,19)*F(3,2)>F(1,2),
       'The min-max lower gap exceeds 1/2 for weights in [19/20,21/20].')
record('Coulomb frame Hessian constant',3*(4*9*3**3+12*4**2*3**2)==8100,
       'The four-slot second-derivative bound is exactly 8100.')
curvature=F(59,42)-F(8100,20000)
record('Uniform HF curvature',curvature==F(4199,4200) and curvature>F(1,2),
       'The remaining graph curvature is at least 4199/4200 > 1/2.')
record('Approximate-minimizer chart radius',2*(F(5,20000)+F(1,200))<F(1,40),
       'The approximate-minimizer graph radius squared is at most 21/2000 < 1/40.')
record('Rayleigh-quotient perturbation constant',F(4096*17**7,15**9)<44,
       'The endpoint derivative of ((1+epsilon)/(1-epsilon))^8 is strictly below 44.')
record('Small-coupling seed range',F(1,2**16)<F(1,20000),
       'Every lambda_j=2^(-j-16), j>=0, is below the uniform coupling threshold.')
record('Finite-frequency stability range',F(176,10**6)<F(1,200),
       'For k>=10^12, the base near-minimizer energy error is below 1/200.')
record('Conservative kinetic constants',350+27+18+8==403 and 65+27+18+8==118,
       'The derived HF and exact normalized-error constants are 403 and 118, both below 1000.')

r=s.symbols('r',positive=True)
relative=s.exp(-r*r/8)*(1+r/2)
relative_residual=-(s.diff(relative,r,2)+2*s.diff(relative,r)/r)+(r*r/16+1/r)*relative
record('Solvable relative-coordinate eigenfunction',
       s.simplify(relative_residual-s.Rational(5,4)*relative)==0,
       'The relative-coordinate energy is 5/4; adding center energy 3/4 gives 2.')
P=r*r/4+r+s.Rational(7,4)+1/r
logder=-r/2+s.diff(P,r)/(2*P)
residual=-(s.diff(logder,r)+logder**2+2*logder/r)/2+r*r/8+1/r
expected=s.Rational(5,4)-1/(2*r*r)+4/r**3-10/r**4
expansion=s.series(residual,r,s.oo,5).removeO()
record('Solvable-density Hartree residual',s.simplify(expansion-expected)==0,
       'The residual is 5/4 - 1/(2r^2) + 4/r^3 - 10/r^4 + O(r^-5), hence nonconstant.')

result={
 'scope':'Selected exact algebra and rational constants; not a formal theorem certificate.',
 'check_count':len(checks),
 'checks':checks,
 'all_passed':True,
}
destination=Path(__file__).with_name('verification_results.json')
destination.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2))
