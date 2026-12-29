# Numeric checks of constants and inequalities in Part VI / Thm 5.6 of erh384.pdf
from math import *
q=1009
# Delta (p.87): (1/2)∫_2^3 dt/(1+t^2)^{3/2} = (1/2)(3/sqrt10 - 2/sqrt5)
from scipy.integrate import quad
D=0.5*quad(lambda t:(1+t*t)**-1.5,2,3)[0]; print("Delta numeric",D,"closed",0.5*(3/sqrt(10)-2/sqrt(5)))
# Lipschitz (p.130-131): 100M+20000M^4 <= M^7 for M>=1000q
M=1000*q; print("Lipschitz ok:",100*M+20000*M**4<=M**7)
# (20.1) needs 128 s_i < q s_i
print("(20.1) q>128:",q>128)
# step-time bound (p.138): 1/0.8 + 1.2/(0.8^2 q^2) < 2 ; and lower bound 1/1.2 >= 1/2
print("step bound:",1/0.8+1.2/(0.64*q*q)<2)
# exhaustive-ish check of time-change bounds: random P_{i-1}, Q in allowed region
import random; random.seed(0); worst=[1e9,-1e9]
for _ in range(200000):
    s0=random.uniform(0.8,1.2); l0=random.uniform(0.8,1.2)
    sQ=random.uniform(1e-6,0.05); lQ=-random.uniform(0,sQ/q**2)
    s1,l1=s0+sQ,l0+lQ
    if not(0.8<=s1<=1.2 and 0.8<=l1<=1.2): continue
    dt=s1/l1-s0/l0; r=dt/sQ; worst=[min(worst[0],r),max(worst[1],r)]
print("ratio dt/s(Q) range:",worst," within [1/2,2]:",worst[0]>=0.5 and worst[1]<=2)
# (20.6): initial time <=1, end >= 1/(1-1/(2q)); difference >= 1/(3q) after 2 sampling errors
print("(20.6):",1/(1-1/(2*q))-1, ">= 1/(3q)=",1/(3*q))
# l(P) >= 0.9(1-2/q) > 0.7 ; 0.8 <= s,l bounds
print("ell lower:",0.9*(1-2/q))
# slope perturbation p.136: (1+M)M^-10/(0.9-M^-10) < g/(2q) with g>=1/M
print("slope perturb:",(1+M)*M**-10/(0.9-M**-10) < 1/(M*2*q))
# window/dyadic counts: k/Df >= 2 m Dc
def counts(m,q,xi):
    k=ceil(m*log(m)**3); v0=1/(100*q*k)
    Df=floor(log2(32/v0))+1
    Dc=max(1,ceil(2*xi*log2(m)))
    return k,Df,Dc,k/Df>=2*m*Dc
for lm in [10,20,50,100,1e3,1e6,1e8]:
    m=exp(lm) if lm<700 else None
    if m: print("ln m=",lm,counts(m,q,1e-6))
# asymptotic regime: m^xi vs (log m)^4 with xi=1e-6 (needed for m*eta >> k polylog m)
xi=1e-6
for L in [1e6,1e7,1e8]:  # L = ln m
    print("ln m=%g: m^xi=%.3g  (ln m)^4=%.3g"%(L,exp(xi*L),L**4))
