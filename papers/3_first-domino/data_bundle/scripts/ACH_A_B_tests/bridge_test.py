# Test Proposition A.12 (bridge inequality) for square integer matrices with legs a distance D apart (D>=0), K=Q(i).
import random, math
import numpy as np
from sympy import Matrix, ZZ, factorint
from sympy.matrices.normalforms import smith_normal_form
def soft(w, xs):
    m=max(xs)
    if w==0: return m
    return m + w*math.log(sum(math.exp((x-m)/w) for x in xs))
def vp(n,p):
    n=abs(int(n)); k=0
    while n%p==0: n//=p; k+=1
    return k
random.seed(2); np.random.seed(2)
worst=(1e9,None)
for trial in range(1500):
    d=random.randint(1,5); R=random.choice([1,2,5,50])
    if random.random()<0.4:
        k=random.randint(1,d); A=(np.random.randint(-R,R+1,(d,k))@np.random.randint(-R,R+1,(k,d))).tolist()
    else: A=[[random.randint(-R,R) for _ in range(d)] for _ in range(d)]
    M=Matrix(A); r=M.rank()
    if r==0: continue
    S=smith_normal_form(M,domain=ZZ); dd=[abs(int(S[i,i])) for i in range(d) if S[i,i]!=0]
    sig=sorted(np.linalg.svd(np.array(A,float),compute_uv=False))[::-1][:r]
    ent=[abs(x) for row in A for x in row if x!=0]
    primes=set()
    for x in ent: primes|=set(factorint(x).keys())
    primes-= {2}
    Ff=math.sqrt(sum(x*x for x in ent))
    for D in [0,0.05,0.5,1,3]:
        H=D*math.log(r)
        for lam in [0.05,0.3,1,3]:
            Pinf=soft(D+lam/2,[lam*math.log(s) for s in sig])
            P2=soft(D,[-lam*vp(x,2)*math.log(2) for x in dd])
            lhs=(Pinf-H)+(P2-H)
            for p in primes:
                lhs+= lam*(-min(vp(x,p) for x in ent))*math.log(p)
            for g in [0.01,0.05,0.2,1,5]:
                Hp=(D+2*g)*math.log(r)
                m=H+2*g*math.log(d)-Hp
                rhs=lam/2*math.log(d)-2*m-g*math.log2(d)*math.log(math.cosh(lam*math.log(2)/g)) if d>1 else lam/2*math.log(d)-2*m
                if lhs-rhs<worst[0]: worst=(lhs-rhs,(A,D,lam,g,lhs,rhs))
print("min lhs-rhs:",worst[0]); print(worst[1])
