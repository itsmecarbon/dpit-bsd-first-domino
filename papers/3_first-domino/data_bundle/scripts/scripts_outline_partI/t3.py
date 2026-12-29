# Numerical test of the Gaussian-smoothed explicit formula (3.8) for K=Q (d=1, r(rho)=-1)
import numpy as np, mpmath as mp
from math import log, exp, sqrt, erf
NMAX=int(3.0e7)
s=np.ones(NMAX+1,dtype=bool); s[:2]=False
for i in range(2,int(NMAX**0.5)+1):
    if s[i]: s[i*i::i]=False
primes=np.nonzero(s)[0]
# prime powers with log p / p^nu
terms_logn=[];terms_w=[]
for nu in range(1,30):
    pp=primes.astype(np.float64)**nu
    mask=pp<=NMAX
    if not mask.any(): break
    terms_logn.append(nu*np.log(primes[mask])); terms_w.append(np.log(primes[mask])/pp[mask])
logn=np.concatenate(terms_logn); wgt=np.concatenate(terms_w)
from scipy.special import ndtr
zeros=[mp.zetazero(k) for k in range(1,201)]
def What(z,b,s2): return (mp.e**(b*z)-1)/z*mp.e**(s2*z*z/2)
def run(t,b,s2):
    sig=sqrt(s2)
    assert t+b+8*sig < log(NMAX)
    u=logn-t
    W=ndtr(u/sig)-ndtr((u-b)/sig)
    lhs=float(np.sum(wgt*W))
    zs=mp.mpf(0)
    for r in zeros:
        for rr in (r, mp.conj(r)):
            z=rr-1
            zs+= -What(z,b,s2)*mp.e**(z*t)
    triv=sum(-What(mp.mpf(-2*k-1),b,s2)*mp.e**((-2*k-1)*t) for k in range(1,20))
    rhs=b+zs+triv
    return lhs, float(mp.re(rhs)), float(mp.re(zs)), float(mp.im(zs))
for (t,b,s2) in [(12,log(3),0.02),(14,log(3),0.02),(14,log(5),0.01),(15,log(3),0.03),(13,log(2),0.005)]:
    lhs,rhs,zs,zi=run(t,b,s2)
    print(f't={t} b={b:.4f} var={s2}: prime side={lhs:.12f}  b+zeros+trivial={rhs:.12f}  diff={lhs-rhs:.2e}  zero-part={zs:.3e} (imag {zi:.1e})')
