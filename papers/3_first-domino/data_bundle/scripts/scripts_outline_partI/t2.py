# Dwork splitting function theta(X)=exp(pi(X-X^p)), pi^(p-1)=-p: check ord_p(coeff_j) >= j(p-1)/p^2
from fractions import Fraction as F
def vp(n,p):
    if n==0: return 10**9
    v=0
    while n%p==0: n//=p; v+=1
    return v
def vfrac(c,p): return vp(c.numerator,p)-vp(c.denominator,p)
for p in [2,3,5,7]:
    N=4*p*p+5
    # elements of Q(pi): list of p-1 rational coeffs, reduce pi^(p-1) = -p
    def mul(a,b):
        r=[F(0)]*(2*(p-1))
        for i,x in enumerate(a):
            if x==0: continue
            for j,y in enumerate(b):
                if y: r[i+j]+=x*y
        for k in range(2*(p-1)-1,p-2,-1):
            if r[k]: r[k-(p-1)]+= -p*r[k]; r[k]=F(0)
        return r[:p-1]
    zero=[F(0)]*(p-1); one=[F(1)]+[F(0)]*(p-2)
    pi=[F(0),F(1)]+[F(0)]*(p-3) if p>2 else [F(-2)]  # p=2: pi = -2
    # f(X)=pi*(X - X^p) as series; exp via recurrence: E' = f' E
    fcoef=[zero[:] for _ in range(N)]
    fcoef[1]=pi[:]; fcoef[p]=[ -c for c in pi]
    E=[zero[:] for _ in range(N)]; E[0]=one[:]
    for n in range(1,N):
        acc=zero[:]
        for k in range(1,n+1):
            if any(fcoef[k]):
                t=mul([c*k for c in fcoef[k]],E[n-k])
                acc=[a+b for a,b in zip(acc,t)]
        E[n]=[c/n for c in acc]
    bad=[]; minratio=10
    for j in range(1,N):
        val=min((k/(p-1)+vfrac(c,p)) for k,c in enumerate(E[j]) if c!=0) if any(E[j]) else 99
        bound=j*(p-1)/p**2
        minratio=min(minratio,val-bound)
        if val<bound-1e-12: bad.append((j,val,bound))
    print('p',p,'coeffs checked',N-1,'violations',bad[:3],'min(val-bound)',round(minratio,4))
