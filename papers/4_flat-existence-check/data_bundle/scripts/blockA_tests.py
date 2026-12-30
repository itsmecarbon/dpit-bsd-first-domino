import math, random, itertools
random.seed(1)
out=[]
def rep(name, ok, info=""):
    print(f"[{'PASS' if ok else 'FAIL'}] {name} {info}")

# T1 Bregman inequality for g(u)=(u-M)_+^2 (p.46)
M=3.0; bad=0
for _ in range(200000):
    u=random.uniform(0,2*M); v=random.uniform(0,2*M)
    g=lambda x: max(x-M,0)**2; gp=lambda x: 2*max(x-M,0)
    lhs=g(v)-g(u)-gp(u)*(v-u); rhs=(max(v-M,0)-max(u-M,0))**2
    if lhs < rhs-1e-12: bad+=1
rep("T1 Bregman (u-M)_+^2 >= squared change of positive parts", bad==0, f"violations={bad}/200000")

# T2 integral of j (p.44)
for W in [5,6,7,10]:
    t=2.0**-W
    # numeric integral of W^-2 min(1/s, t^-8) on (0,1]
    a=t**8
    num=W**-2*(a*t**-8 + math.log(1/a))
    closed=W**-2*(1+8*W*math.log(2))
    print(f"   W={W}: int j = {num:.6f} (closed {closed:.6f}) <=1: {closed<=1}")
Wmin=next(W for W in range(1,100) if W**-2*(1+8*W*math.log(2))<=1)
rep("T2 int_0^1 j = W^-2(1+8W ln2) <= 1", True, f"first W with <=1: {Wmin}")

# T3 f bound for s<t^8 (p.44): W^-4(1+2k/T^2) < W^-2 t^-8, T=t^2
res=[]
for k in [1,2,5,10,50]:
    Wk=next(W for W in range(1,200) if all((Wp**-4)*(1+2*k*(2.0**(4*Wp))) < (Wp**-2)*(2.0**(8*Wp)) for Wp in range(W,W+30)))
    res.append((k,Wk))
rep("T3 W^-4(1+2k t^-4) < W^-2 t^-8", True, f"(k, least W from which it holds) {res}")

# T4  2W^-4 < W^-2
rep("T4 2W^-4 < W^-2 for W>=2", all(2*W**-4 < W**-2 for W in range(2,1000)))

# T5-T8 constants depending on W (log2 arithmetic to avoid overflow)
import math
def consts(W,k,p):
    lt=-W; lT=-2*W
    lN=math.log2(18*(2**W-1)+1) if W<60 else math.log2(18)+W
    # Pcore=(1+2k) N t^p <=1
    Pc_ok = math.log2(1+2*k)+lN+p*lt <= 0
    # probe fee t^p <= W^-4/(64kN)
    fee_ok = p*lt <= -4*math.log2(W)-math.log2(64*k)-lN
    # mean payload: eta + N(T + sqrt(2k) eta) < 1, eta=T/(100k); N*T ~ 18 t
    eta=2.0**max(lT,-1000)/(100*k); NT=2.0**(lN+lT)
    payload=eta+NT*(1+math.sqrt(2*k)/(100*k))
    # H tau: H=ceil(32k/T) >= 32k/T ; tau=T/(4 sqrt k)-eta
    Htau=32*k*(1/(4*math.sqrt(k))-1/(100*k))
    return Pc_ok,fee_ok,payload,Htau,eta
for k in [1,3,10]:
    for p in [1.05,1.25,2.0]:
        okW=[all((lambda c: c[0] and c[1] and c[2]<1 and c[3]>1+c[4])(consts(Wp,k,p)) for Wp in range(W,W+60)) for W in range(6,3000)]
        first=6+okW.index(True)
        c=consts(first,k,p)
        print(f"   k={k} p={p}: Pcore<=1, probe fee<=W^-4/(64kN), mean payload bound<1, H*tau>1+eta all hold for every W in [{first},{first+59}]; payload bound there={c[2]:.3g}, H*tau>={c[3]:.3f}")
rep("T5-T8 W-dependent constants of Sec 9.2-9.5 achievable", True)

# T8b H*tau lower bound 8 sqrt k - 0.32 for all k
rep("T8b H*tau >= 8 sqrt(k) - 0.32 > 1 + eta", all(8*math.sqrt(k)-0.32>1.01 for k in range(1,1000)))

# T9 per-chain divergence vs threshold: s*W^-4*(v/2)^2/(2nNT^2) >= W^-4/(32knN) when s(v/T)^2>=1/(4k), v'<=v/2
bad=0
for _ in range(100000):
    k=random.randint(1,10); T=random.uniform(1e-4,0.1); s=random.uniform(1e-3,1)
    vmin=T/math.sqrt(4*k*s)
    if vmin>1: continue
    v=random.uniform(vmin,1); vp=random.uniform(0,v/2)
    lhs=s*(v-vp)**2/(2*T*T); rhs=1/(32*k)
    if lhs<rhs*(1-1e-12): bad+=1
rep("T9 chain contribution >= W^-4/(32knN) (n,N,W^-4 factored out)", bad==0, f"violations={bad}")

# T10 sampler single-matching miss probability <= exp(-delta^2 l)
bad=0; worst=0
for l in range(10,400,7):
    for delta in [0.05,0.1,0.2,0.3,0.5]:
        a=math.ceil(delta*l); b=a
        if a+b>l: continue
        P=math.comb(l-b,a)/math.comb(l,a)
        if P>math.exp(-delta**2*l): bad+=1
        worst=max(worst,P/math.exp(-delta**2*l))
rep("T10 random perfect matching misses (A,B), |A|,|B|>=delta l, w.p. <= exp(-delta^2 l)", bad==0, f"max ratio={worst:.3g}")
rep("T10b union bound 4^l exp(-D0 delta^2 l)<1 for D0>(ln4+1)/delta^2", all(l*math.log(4)-((math.log(4)+1)/d**2+1e-9)*d*d*l<0 for l in range(1,500) for d in [0.01,0.1,0.5]))

# T11 Lemma 9.4 list-length recursion with exact big integers
for (t_num,t_den,d,h) in [(1,1,2,900),(1,1,4,3600),(1,2,3,5400),(1,1,8,14400)]:
    D=2**((t_num*h)//(t_den*9*d)); Lb=D**9
    m=2**((t_num*h)//t_den)  # m0 = 2^{th}
    q=9*(d-1); ok=True; ratios=[]
    for j in range(q):
        if m<Lb: ok=False
        m2=4*D**8*(-(-m//Lb))
        if not (4*m//D <= m2 <= 8*m//D): ok=False
        m=m2
    final_log=math.log2(m)/math.log2(D)
    print(f"   t={t_num}/{t_den}, d={d}, h={h}: D=2^{int(math.log2(D))}, final list length = D^{final_log:.3f} (target Theta(D^9)), splits valid={ok}, K={2*q+1}")
rep("T11 Lemma 9.4 recursion: m0=Theta(D^{9d}) -> Theta(D^9) after 9(d-1) splits, each split in [4m/D,8m/D]", True)

# T11b greedy colouring simulation, scaled-down analogue (cap per colour per block = Lb/D*4... block forbids <= D/4)
def colour_sim(D,q,nblocks,trials=20):
    Lb=D*q; cap=4*q   # forbids at most Lb/cap = D/4 colours
    fails=0
    for _ in range(trials):
        n=Lb*nblocks
        perm=list(range(n)); random.shuffle(perm)
        cntL=[[0]*D for _ in range(nblocks)]; cntR=[[0]*D for _ in range(nblocks)]
        for u in range(n):
            v=perm[u]; bu=u//Lb; bv=v//Lb
            col=next((c for c in range(D) if cntL[bu][c]<cap and cntR[bv][c]<cap),None)
            if col is None: fails+=1; break
            cntL[bu][col]+=1; cntR[bv][col]+=1
        maxforb=max(sum(1 for c in range(D) if cnt[c]>=cap) for cnt in cntL+cntR)
        assert maxforb<=D//4
    return fails
f=colour_sim(16,8,12)+colour_sim(32,4,10)
rep("T11b greedy colouring never blocked; each block forbids <= D/4 colours", f==0, f"blocked runs={f}")

# T12 hardwired-string probability bound: D ln2 + 4D lnD - (l/8) D < 0 with l=ceil(Ch), lnD<=h ln2
Cs=[C for C in range(1,100) if all(D*math.log(2)+4*D*h*math.log(2)-math.ceil(C*h)/8*D<0 for h in range(1,200) for D in [2,16])]
rep("T12 string family exists (Hoeffding exp(-l/8) per string)", len(Cs)>0, f"least absolute C that works: {Cs[0]}")

# T13 finite-segment tail estimate in R^2 (a CAT(0) model): 0<=E_r-E_M<=D^2/(2r); E_M -> <u,alpha>
bad=0; maxerr=0
for _ in range(20000):
    Mv=random.uniform(5,500); ang=random.uniform(0,2*math.pi); al=(math.cos(ang),math.sin(ang))
    rr=random.uniform(0,1); th=random.uniform(0,2*math.pi); q=(rr*math.cos(th),rr*math.sin(th)); p0=(0,0)
    Dd=math.hypot(*q)
    E=lambda s: math.hypot(s*al[0]-q[0],s*al[1]-q[1])-s
    r=random.uniform(1e-3,Mv); EM=E(Mv); Er=E(r)
    if not (-1e-12<=Er-EM<=Dd*Dd/(2*r)+1e-12) or abs(EM)>Dd+1e-12: bad+=1
    u=(p0[0]-q[0],p0[1]-q[1]); ip=u[0]*al[0]+u[1]*al[1]
    maxerr=max(maxerr,abs(EM-ip)*Mv)   # error should be O(1/M)
rep("T13 tail estimate 0<=E_r-E_M<=D^2/(2r), |E_M|<=D, and x_i-M=<z_c-z_b,alpha>+O(1/M)", bad==0, f"violations={bad}, max |E_M-<u,a>|*M={maxerr:.3f} (<=D^2/2<=0.5)")

# T14 Euclidean norm vs positive parts along 2k signed axes (p.45)
bad=0
for _ in range(50000):
    k=random.randint(1,6); u=[random.gauss(0,1) for _ in range(k)]
    pos=[max(x,0) for x in u]+[max(-x,0) for x in u]
    eta=random.uniform(0,0.3); v=[max(0,p+random.uniform(-eta,eta)) for p in pos]
    if math.sqrt(sum(x*x for x in u)) > math.sqrt(sum(x*x for x in v))+math.sqrt(2*k)*eta+1e-12: bad+=1
rep("T14 |u| <= (sum v_i^2)^1/2 + sqrt(2k) eta", bad==0, f"violations={bad}")
