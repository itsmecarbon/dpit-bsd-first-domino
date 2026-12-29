# Elementary checks for Sections 1-2
from math import comb, log, floor
from sympy import primerange, factorint
import itertools, numpy as np
# (2.1): Vandermonde on 0..M, v_p(n) >= sum_j floor(j/p)
for M in [6,10,15,20]:
    n=1
    for i in range(M+1):
        for j in range(i+1,M+1): n*= (j-i)
    for p in primerange(2,M+1):
        vp=factorint(n).get(p,0)
        lb=sum(j//p for j in range(1,M+1))
        assert vp>=lb, (M,p,vp,lb)
    d=comb(M+1,2)
    lhs=sum(sum(j//p for j in range(1,M+1))*log(p) for p in primerange(2,M+1))
    print('M',M,'lhs',round(lhs,2),'log|n|',round(log(n),2),'d log M',round(d*log(M),2))
# coefficient bounds 1/p - M/d <= coef <= 1/p
for M in [50,200]:
    d=comb(M+1,2)
    for p in primerange(2,M+1):
        c=sum(j//p for j in range(1,M+1))/d
        assert 1/p-M/d < c <= 1/p+1e-15
print('coef bounds ok')
# (2.5) ranks
for q,m in [(3,1),(3,2),(5,1)]:
    Q=q**m; rows=[]
    for u in range(Q):
        for v in range(q):
            for b in range(q):
                y=u+Q*v; rows.append((u,v,b,y))
    for name,cf in [('c=v',lambda u,v,b:v),('c=v-b',lambda u,v,b:(v-b)%q)]:
        r1=len({(u,) for u,v,b,y in rows}); r2=len({(u,cf(u,v,b)) for u,v,b,y in rows}); r3=len({(u,cf(u,v,b),y) for u,v,b,y in rows})
        print(q,m,name,r1,r2,r3,'expected',Q,Q*q,Q*q if name=='c=v' else Q*q*q)
# Bombieri arithmetic
for g in range(0,4):
    for r in [ (g+1)**2+1, (g+1)**2+7]:
        Q=r*r; a=r-1; b=r+2*g
        assert a*r+b==Q+2*g
        dimker=(a+1-g)*(b+1-g)-(Q+2*g+1-g)
        assert dimker==r-(g+1)**2
        assert 1+a+b*r==Q+(2*g+1)*r
        D=a*r+b*Q; assert D==r*Q+(2*g+1)*Q-r
print('Bombieri arithmetic ok')
# Deuring identity: Z/3, check (1/d) sum_chi chi(g) Ind chi  vs F_C
import cmath
q=3; w=cmath.exp(2j*cmath.pi/q)
g=1
for u in range(q):
    val=sum(w**(k*g)*w**(k*u) for k in range(q))/q   # G=U cyclic, Ind=identity, d=3
    valbar=sum((w**(k*g)).conjugate()*w**(k*u) for k in range(q))/q
    print('u',u,'paper formula',round(val.real,6),' with conjugate',round(valbar.real,6))
# Delta of Thm 5.6
import math
D=0.5*(3/math.sqrt(10)-2/math.sqrt(5)); print('Delta',D)
# Dwork: theta(X)=exp(pi(X-X^p)), pi^(p-1)=-p ; ord of coeff j >= j(p-1)/p^2 ; check via sympy p-adic of coefficients as poly in pi
import sympy as sp
for p in [2,3,5]:
    X,P=sp.symbols('X P')
    N=3*p*p
    ser=sp.series(sp.exp(P*(X-X**p)),X,0,N).removeO()
    worst=[]
    for j in range(1,N):
        cj=sp.expand(ser.coeff(X,j))
        # cj polynomial in P with rational coeffs; ord_pi of term c*P^k = k + (p-1)*v_p(c)
        poly=sp.Poly(cj,P); best=None
        # reduce P^(p-1) -> -p repeatedly to get exact valuation is messy; give lower bound min over terms
        for (k,),c in poly.terms():
            c=sp.Rational(c); num,den=c.p,c.q
            v=sp.multiplicity(p,num)-sp.multiplicity(p,den)
            o=k+(p-1)*v
            best=o if best is None else min(best,o)
        worst.append((j,best/(p-1), j*(p-1)/p**2))
    viol=[w for w in worst if w[1] < w[2]-1e-12]
    print('Dwork p',p,'naive termwise lower bound violations (expected some, cancellation needed):',len(viol), viol[:3])
