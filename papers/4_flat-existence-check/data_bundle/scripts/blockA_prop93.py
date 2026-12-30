# Numerical checks of the convex-analysis steps in Prop 9.3 (pp.34-37)
import random, math
random.seed(7)
n=12; Mv=2.0
a=[random.choice([1.0,3.0,Mv+1]) for _ in range(n)]
c0=0.3; kap=1.7; beta=0.4
mu=2*c0
def ip(u,v): return sum(x*y for x,y in zip(u,v))/n
def f(x):
    q=sum(xi*xi for xi in x)/n
    return c0*q + kap*sum(max(xi-Mv,0)**2 for xi in x)/n + beta*q*q
def grad(x):  # gradient w.r.t. normalized inner product: n * partial
    q=sum(xi*xi for xi in x)/n
    return [2*c0*xi + 2*kap*max(xi-Mv,0) + 4*beta*q*xi for xi in x]
def argmax(z,s,iters=6000):
    x=[ai/2 for ai in a]; L=s*(2*c0+2*kap+4*beta*max(a)**2*3)+1e-9; step=1/L
    for _ in range(iters):
        g=grad(x)
        x=[min(max(xi+step*(zi-s*gi),0.0),ai) for xi,zi,gi,ai in zip(x,z,g,a)]
    return x
def F(z,s):
    x=argmax(z,s); return ip(z,x)-s*f(x), x
def Df(y,x): return f(y)-f(x)-ip(grad(x),[yi-xi for yi,xi in zip(y,x)])
bad={k:0 for k in ["stock","cap","lip","dz","ds","half","feed","route","fgrad0"]}
for trial in range(40):
    s=random.choice([0.2,0.5,1.0]); z=[random.choice([0,0,random.uniform(0,4)]) for _ in range(n)]
    Fz,x=F(z,s); g=grad(x)
    for i in range(n):
        if z[i] < s*g[i]-1e-6 or s*g[i] < s*mu*x[i]-1e-6: bad["stock"]+=1
        # cap: B > every gradient coordinate bound -> z_i>=B gives x_i=a_i
    B=max(2*c0*ai+2*kap*max(ai-Mv,0)+4*beta*(sum(t*t for t in a)/n)*ai for ai in a)+0.01
    zc=list(z); j=random.randrange(n); zc[j]=B+random.uniform(0,2)
    _,xc=F(zc,s)
    if abs(xc[j]-a[j])>1e-6: bad["cap"]+=1
    # Lipschitz estimate ||x_s(z)-x_s'(z')|| <= (||z-z'|| + C|s-s'|)/(mu min(s,s'))
    s2=s*random.uniform(0.7,1.0); z2=[max(0,zi+random.uniform(-0.3,0.3)) for zi in z]
    _,x2=F(z2,s2)
    G=math.sqrt(sum(t*t for t in grad(a))/n)+1   # bound on ||grad f|| over box
    lhs=math.sqrt(ip([p-q for p,q in zip(x,x2)],[p-q for p,q in zip(x,x2)]))
    rhs=(math.sqrt(ip([p-q for p,q in zip(z,z2)],[p-q for p,q in zip(z,z2)]))+G*abs(s-s2))/(mu*min(s,s2))
    if lhs>rhs+1e-6: bad["lip"]+=1
    # envelope: grad_z F = x (normalized), d_s F = -f(x)
    h=1e-4; i=random.randrange(n); zp=list(z); zp[i]+=h
    num=(F(zp,s)[0]-Fz)/h*n
    if abs(num-x[i])>1e-2: bad["dz"]+=1
    nums=(F(z,s+h)[0]-F(z,s-h)[0])/(2*h)
    if abs(nums+f(x))>1e-2: bad["ds"]+=1
    # homogeneity F_{s/2}(z/2)=F_s(z)/2
    if abs(F([zi/2 for zi in z],s/2)[0]-Fz/2)>1e-6: bad["half"]+=1
    # feed inequality <z/s,x'>-f(x') <= F_s(z)/s - D_f(x',x) for arbitrary x' in box
    for _ in range(50):
        xp=[random.uniform(0,ai) for ai in a]
        if ip([zi/s for zi in z],xp)-f(xp) > Fz/s-Df(xp,x)+1e-6: bad["feed"]+=1
    # final routing bound <a,z> <= F_s0(z)+s0 f(a)
    if ip(a,z) > Fz + s*f(a)+1e-9: bad["route"]+=1
# grad_i f = 0 on face x_i=0
x=[random.uniform(0,ai) for ai in a]; x[3]=0.0
if abs(grad(x)[3])>1e-12: bad["fgrad0"]+=1
print("violations per check:",bad)
