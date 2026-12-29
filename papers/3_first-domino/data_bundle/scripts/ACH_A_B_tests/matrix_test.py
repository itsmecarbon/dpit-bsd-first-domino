# Test Theorem A.1 (3) in the matrix case (two legs a unit distance apart), K = Q(i), real integer matrices.
# Forced values (by invariance under norm-<=1 maps at each point and the direct-sum rule):
#   P_inf(M) = soft_{1+lam/2}(lam*log sigma_i)  over nonzero singular values
#   P_p(M)   = soft_1(lam*log|d_i|_p)           over nonzero Smith invariant factors
#   H(M) = log rank
import random, math
import numpy as np
from sympy import Matrix, factorint
from sympy.matrices.normalforms import smith_normal_form
from sympy import ZZ
def soft(w, xs):
    m=max(xs); return m + w*math.log(sum(math.exp((x-m)/w) for x in xs))
def vp(n,p):
    n=abs(int(n)); k=0
    while n%p==0: n//=p; k+=1
    return k
random.seed(1)
worst=(1e9,None)
for trial in range(3000):
    m=random.randint(1,5); n=random.randint(1,5)
    R=random.choice([1,3,10,100,1000])
    A=[[random.randint(-R,R) for _ in range(n)] for _ in range(m)]
    if random.random()<0.3:  # make low rank / structured
        k=random.randint(1,min(m,n)); U=np.random.randint(-R,R+1,(m,k)); V=np.random.randint(-R,R+1,(k,n)); A=(U@V).tolist()
    M=Matrix(A)
    r=M.rank()
    if r==0: continue
    S=smith_normal_form(M,domain=ZZ)
    d=[abs(int(S[i,i])) for i in range(min(m,n)) if S[i,i]!=0]
    assert len(d)==r
    sig=[s for s in np.linalg.svd(np.array(A,dtype=float),compute_uv=False) if s>1e-9*max(1,np.abs(np.array(A)).max())][:r]
    primes=set()
    for x in d:
        primes|=set(factorint(x).keys())
    F_inf=math.sqrt(sum(float(x)**2 for row in A for x in row))
    for lam in [0.01,0.1,0.3,1,2,5,20]:
        Pinf=soft(1+lam/2,[lam*math.log(s) for s in sig])
        tot=Pinf-math.log(r)
        # first inequality at infinity
        assert Pinf <= math.log(r)+lam*math.log(F_inf)+1e-9, (A,lam)
        for p in primes:
            Pp=soft(1,[-lam*vp(x,p)*math.log(p) for x in d])
            Fp = p**(-min(vp(x,p) for row in A for x in row if x!=0))
            assert Pp <= math.log(r)+lam*math.log(Fp)+1e-9
            tot+=Pp-math.log(r)
        if tot<worst[0]: worst=(tot,(A,lam,sig,d))
print("min weighted sum over tests:",worst[0]); print(worst[1])
