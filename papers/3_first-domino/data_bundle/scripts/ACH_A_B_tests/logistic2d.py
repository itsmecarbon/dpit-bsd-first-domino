# Rotation-invariant planar law with standard logistic projections: Z = 2K*G (K Kolmogorov, G std 2D normal).
# Check (i) marginal is logistic, (ii) E[Zy^2 | Zx < -a]/a -> 1, supporting Lemma B.14's N(0,c) wire law.
import numpy as np
from scipy import integrate, stats
def kolm_pdf(k):
    j=np.arange(1,200)[:,None]
    return np.sum(8*(-1)**(j-1)*j**2*k*np.exp(-2*j**2*k**2),axis=0)
ks=np.linspace(1e-3,40,400001); pk=kolm_pdf(ks); pk=np.maximum(pk,0)
print("pdf mass",np.trapezoid(pk,ks))
for z in [0.5,2,5]:
    tail=np.trapezoid(pk*stats.norm.sf(z/(2*ks)),ks); print("P(Zx>%g)"%z,tail,"logistic",1/(1+np.exp(z)))
for a in [5,10,20,40,80]:
    num=np.trapezoid(pk*(4*ks**2)*stats.norm.cdf(-a/(2*ks)),ks)
    den=1/(1+np.exp(a))
    print("a=%g  E[Zy^2|Zx<-a]/a = %.4f"%(a,num/den/a))
