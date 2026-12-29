import numpy as np, itertools, random, math
TH=np.linspace(0,2*np.pi,400001)[:-1]; dth=TH[1]-TH[0]
S=np.cos(TH); Rr=np.sin(TH)
def h(K): K=np.array(K,float); return np.max(K[:,0:1]*S+K[:,1:2]*Rr,axis=0)
def W(K): return h(K).sum()*dth/2   # integral against half arc measure
def mu(f): return f.sum()*dth/2
# 1. Delta
Delta=0.5*(3/math.sqrt(10)-2/math.sqrt(5))
t=Rr/np.where(S>0,S,1); Om=(S>0)&(t>=2)&(t<=3)
print("Delta closed",Delta,"numeric",mu(np.where(Om,S,0)))
# 2. Section 14.1 profile F and I_F - Delta for L0
for L0 in [10,100,1000]:
    a=L0*np.array([2,-1.]); b=L0*np.array([-3,1.]); D=np.array([1,0.])
    hKy=h([[0,0],a,b]); sp=np.maximum(S,0)
    F=np.minimum.reduce([sp,np.maximum(2*S-(a[0]*S+a[1]*Rr),0),np.maximum(2*S-(b[0]*S+b[1]*Rr),0)])
    F2=np.where(S>0,S*np.minimum(1,np.maximum(2-hKy/np.where(S>0,S,1),0)),0)
    print("L0",L0,"F formula match",np.abs(F-F2).max(),"IF-Delta",mu(F)-Delta,"*L0",(mu(F)-Delta)*L0,
          "hKy=0 on Omega",np.abs(hKy[Om]).max(), "F=s on Omega",np.abs(F[Om]-S[Om]).max(),
          "F=0 off Omega+",np.abs(F[~((S>0)&(t>=1.9)&(t<=3.1))]).max())
    # Lemma 14.1: s=1 normalised: points with hKy/s<=3/4 must be in Omega+ and pairings>=1
    m=(S>0)&(hKy<=0.75*S)
    tt=t[m]; print("   hKy<=3/4 slopes range",tt.min(),tt.max(),
      "min pairing (2D-a).P/s",((2*S-(a[0]*S+a[1]*Rr))/S)[m].min(),"(2D-b)",((2*S-(b[0]*S+b[1]*Rr))/S)[m].min())
# 3. Mirror bound (16.1)
for T in [1.5,3,10,100]:
    reg=(S>0)&(Rr>S)&(Rr<=T*S)
    print("T",T,"numeric",mu(np.where(reg,Rr-S,0)),"closed",0.5*(math.sqrt(2)-(T+1)/math.sqrt(T*T+1)),
      "loss",mu(np.where((S>0)&(Rr>S),Rr-S,0))-0.5*(math.sqrt(2)-(T+1)/math.sqrt(T*T+1)),"<=1/(2T)",1/(2*T))
# example after Cor 16.9
O=[0,0];V=[-1,1];Vp=[-1,-1]
print("triangle increment",W([O,V,Vp])-W([O,V]))
# 4. Thm 16.1 proof: W(D*|K1)-W(D*|K0,V') vs formula, with K0,Kin of Sec 17.3.1 (scaled-down W0,T0)
for W0,T0 in [(20,3),(50,5)]:
    K0=[[0,0],[-W0,0],[W0,W0]]; Kc=[[0,0],[-W0,0],[-W0*T0,-W0]]; K1=K0+Kc[2:]
    Ds=[T0-1,0]
    lhs=(W(K1+[Ds])-W(K1))-(W(K0+[Vp,Ds])-W(K0+[Vp]))
    print("W0,T0",W0,T0,"difference",lhs,"bound",0.5*(math.sqrt(2)-(T0+1)/math.sqrt(T0*T0+1)))
# 5. Cor 16.9 gluing identity random tests
random.seed(1); worst=0
for it in range(200):
    A=[[random.uniform(-3,3),random.uniform(0,3)] for _ in range(random.randint(1,4))]
    B=[[random.uniform(-3,3),random.uniform(0,3)] for _ in range(random.randint(1,4))]
    Bp=[[x,-y] for x,y in B]
    # E: endpoints of conv(A u B') cap axis -> compute via hull edges crossing y=0
    P=np.array(A+Bp); xs=[]
    for p,q in itertools.combinations(P,2):
        if (p[1]>=0)!=(q[1]>=0) or p[1]==0 or q[1]==0:
            if p[1]==q[1]: 
                if p[1]==0: xs+= [p[0],q[0]]
                continue
            lam=p[1]/(p[1]-q[1]); xs.append(p[0]+lam*(q[0]-p[0]))
    E=[[min(xs),0],[max(xs),0]]
    Bu=B
    val=W(A+E)+W(Bu+E)-W(E); tgt=W(A+Bp); worst=max(worst,abs(val-tgt))
print("Cor16.9 gluing max err",worst)
# 6. Lemma 15.1 width identity
worst=0
for it in range(100):
    U=[[0,0]]+[[random.uniform(-2,2),random.uniform(-2,2)] for _ in range(3)]
    A=[[random.uniform(-5,5),random.uniform(-5,5)] for _ in range(2)]
    B=[[random.uniform(-5,5),random.uniform(-5,5)] for _ in range(2)]
    l=W(U+A)+W(U+B)-W(U)-W(U+A+B); r=mu(np.maximum(np.minimum(h(A),h(B))-h(U),0)); worst=max(worst,abs(l-r))
print("Lemma15.1 identity max err",worst)
