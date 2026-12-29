# Independent recomputation of the W-tensor consequence (29-30 Dec 2026)
import itertools, math
import numpy as np
# (a) Over GF(2): parity-code tensor P = sum_{a,b} e_a x e_b x e_{a+b} vs W = e001+e010+e100.
P=np.zeros((2,2,2),int)
for a in range(2):
    for b in range(2): P[a,b,(a+b)%2]=1
W=np.zeros((2,2,2),int); W[0,0,1]=W[0,1,0]=W[1,0,0]=1
GL=[np.array(m).reshape(2,2) for m in itertools.product(range(2),repeat=4)]
GL=[g for g in GL if (g[0,0]*g[1,1]-g[0,1]*g[1,0])%2==1]
def act(T,A,B,C): return np.einsum('ia,jb,kc,abc->ijk',A,B,C,T)%2
hits=sum(1 for A in GL for B in GL for C in GL if np.array_equal(act(P,A,B,C),W))
print("GL2(F2)^3 elements mapping parity tensor to W:",hits,"of",len(GL)**3)
# (b) Mean width of a unit equilateral triangle, normalised W(S)=sqrt(2pi) E max<x,g>
rng=np.random.default_rng(1); g=rng.standard_normal((2_000_000,2))
S=np.array([[0,0],[1,0],[0.5,math.sqrt(3)/2]])
print("W(unit triangle) =",round(math.sqrt(2*math.pi)*np.max(g@S.T,axis=1).mean(),4),"(half perimeter = 1.5)")
# (c) Strassen support functional on W with weights theta=(1/2,1/2,1/2) (unit tensor <2> gets 1.5 bits):
#     max over P on supp(W) of sum_i theta_i H(P_i); W is oblique, so this is a spectral value.
h=lambda p:0 if p<=1e-12 or p>=1-1e-12 else -p*math.log2(p)-(1-p)*math.log2(1-p)
best=max((0.5*(h(p1)+h(p2)+h(1-p1-p2)),p1,p2) for p1 in np.linspace(0,1,301) for p2 in np.linspace(0,1,301) if p1+p2<=1)
print("support-functional value of W (bits):",round(best[0],4),"at p =",round(best[1],3),round(best[2],3),"; 1.5*h(1/3) =",round(1.5*h(1/3),4))
