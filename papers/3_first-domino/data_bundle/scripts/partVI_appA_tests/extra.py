import sys; sys.argv=['x']
_src=open('lemma19.py').read()
exec(_src.split('# ---------- Lemma 19.1')[0]+_src.split('# ---------- Lemma 19.3 bit identity ----------')[1].split('for k in [2,3]:')[0])
from math import comb
# nontriviality + Lemma 19.4 recursion for fast factor at threshold u
k=2; n=3; sl=list(range(n))
random.seed(7)
U=unimod(J); Ui=invint(U); Dg=[[1 if (i==j and i<2) else 0 for j in range(J)] for i in range(J)]
M=mul(mul(U,Dg),Ui)
E=polexp({i:M for i in sl},J); v0=Fr(1,5)
F,_=factor(E,sl,J,t,[v0]); W=inverse(F[1],sl,J)
print("M:",M)
print("W_1,W_2,W_3 nonzero:",[not iszero(W[frozenset(range(i))]) for i in (1,2,3)])
print("S_1..S_3 nonzero:",[not iszero(F[0][frozenset(range(i))]) for i in (1,2,3)])
# recursion: F_B = -pi_{u,|B|}( sum_{B1 nonempty subset B} (-1)^{|B1|} E_{B1} F_{B\B1} )
Ffast=F[1]; ok=True
for B in subsets(sl):
    if not B: continue
    acc=zeros(J)
    for B1 in subsets(B):
        if not B1: continue
        acc=add(acc,scal((-1)**len(B1),mul(E[B1],Ffast[B-B1])))
    proj=[[(-acc[D][C] if t[D]-t[C]>=len(B)*v0 else 0) for C in range(J)] for D in range(J)]
    ok&= proj==Ffast[B]
print("19.4 recursion for fast factor:",ok)
# coefficient bound of Lemma 19.3 for k up to 15, and a_i=0 for i<k, d_{2k-1}=0
for k in range(2,16):
    a=Pcoeffs(k)
    assert all(x==0 for x in a[:k]); 
    assert sum(abs(x) for x in a)<=3**(2*k-1)
    # P(X)+P(1-X)=1 check via coefficients: evaluate at several rationals
    for x in [Fr(1,3),Fr(2,7),Fr(5,4)]:
        P=lambda X: sum(c*X**i for i,c in enumerate(a))
        assert P(x)+P(1-x)==1
print("19.3 coefficient facts verified for k=2..15")
