from fractions import Fraction as F
from math import factorial
import json
from pathlib import Path
def rise(q,n):
    z=F(1)
    for j in range(n): z*=q+j
    return z
def series(N, weight, shift=0):
    return [sum((weight(n)*(-1)**m*rise(F(3,2)+m,n-shift-m)/(factorial(n-shift-m)*factorial(m)) for n in range(max(1,m+shift),N+1)),F(0)) for m in range(N+1-shift)]
def bilinear(a,b,moment):
    m=[moment(i) for i in range(len(a)+len(b)-1)]
    return sum((s*t*m[i+j] for i,s in enumerate(a) for j,t in enumerate(b)),F(0))
def G(a,beta):
    return lambda j: rise(F(3,2),j)/(F(beta)**j)
a=series(128,lambda n:F(1,2*n*(2*n+1)))
b=series(32,lambda n:F(1,2*n*4**n))
c=series(20,lambda n:F(1,2*n*(2*n+1)*2**n))
d=series(32,lambda n:F(1,2*n*2**n))
e=series(20,lambda n:F(1,2*n*n*(2*n+1)*2**n),1)
g=G(0,1)
B_E=bilinear(a,a,G(0,F(4,3)))-bilinear(a,a,g)+2*bilinear(a,b,lambda j:factorial(j)-g(j))
B_H=bilinear(c,c,G(0,2))-bilinear(c,c,g)+2*bilinear(c,d,lambda j:factorial(j)*sum(rise(F(1,2),l)/(factorial(l)*2**l) for l in range(j+1))-g(j))+bilinear(d,e,G(0,2))
D=json.loads(Path('certificate.json').read_text())
assert B_E==F(D['rational_B_E'])
assert B_H==F(D['rational_B_H'])
assert F(49,110)*(B_H-B_E)>F(7,5000)
print('Independent closed-form Laguerre sums: exact coefficient and margin agree.')
