"""Numerical tests for block B (Prop 10.4, pruning (10.1), Lemma 10.5) of [Geom]."""
import math, random
from fractions import Fraction

random.seed(20261230)
log2 = math.log2

print("=== T1: derivation of (10.1) from (9.1) + pruning condition (random instances) ===")
# Terms: links with (scale, cross_layer, lam, y). (9.1): sum(lam*y + t^p) <= 10n + 2M Nc/w.
# Retained: sum_{cross} lam*y >= 2M Nc/w - n.  Claim: sum_{t>0}(lam*y + t^p) <= 11n.
viol = 0; tested = 0
for trial in range(20000):
    n = random.randint(1, 50); p = 1 + random.random(); T = 2.0 ** -random.randint(1, 6)
    budget_cat = random.uniform(0, 100)          # 2 M Nc / w
    links = []
    for _ in range(random.randint(0, 60)):
        kind = random.choice(["cross", "same0", "pos"])
        lam = 1.0 if kind == "pos" else random.choice([0, 0.5, 1, 2, 3])
        y = random.choice([0.25, 0.5, 1, 2, 3])
        links.append((kind, lam, y))
    tot = sum(l*y + (T**p if k == "pos" else 0.0) for k, l, y in links)
    cross = sum(l*y for k, l, y in links if k == "cross")
    if tot <= 10*n + budget_cat and cross >= budget_cat - n:
        tested += 1
        pos = sum(l*y + T**p for k, l, y in links if k == "pos")
        if pos > 11*n + 1e-9:
            viol += 1
print(f"accepted+retained instances: {tested}, violations of (10.1): {viol}")

print("\n=== T2: transport count <= c* n with c* = 22 T^-p (worst case and random) ===")
# Each positive-scale link of width y*w split into ceil(y*w / ceil(Y*w)) chunks, Y = T^p.
worst_ratio = 0.0
for trial in range(20000):
    W = random.randint(1, 6); p = Fraction(random.randint(11, 20), 10)
    if (p*W).denominator != 1:
        continue
    T = 2.0 ** -W; Y = 2.0 ** -float(p*W); n = random.randint(1, 30)
    w = random.randint(50, 5000)
    budget = 11*n
    links = []; used = 0.0
    while True:
        # adversary: many tiny links or few wide ones
        y = random.choice([1.0/w, Y*0.999, Y*1.001, 0.5, 1.0, 2.0]) if random.random() < 0.7 else random.uniform(0, 3)
        y = max(1.0/w, round(y*w)/w)     # integer width y*w
        if used + y + T**float(p) > budget:
            break
        links.append(y); used += y + T**float(p)
    chunks = sum(math.ceil(round(y*w)/math.ceil(Y*w)) for y in links)
    ratio = chunks / (T**-float(p) * n)
    worst_ratio = max(worst_ratio, ratio)
print(f"max observed chunks / (T^-p n) = {worst_ratio:.4f}  (paper bound 22; analytic bound 11 + o(1))")
# analytic: chunks <= sum(y/Y + 1) = sum(y + T^p)/T^p <= 11 n T^-p

print("\n=== T3: per-slot allowance ratio  w'(h')^{u(a')} / (w h^{u(a)})  ->  T^v Y^{1-b} ===")
def u(a):   # smooth, decreasing, 0 <= -u' < 1, eventually ~constant
    return 0.2 + 0.6*math.exp(-(a-1))
def du(a):
    return -0.6*math.exp(-(a-1))
for a in [1.2, 2.0, 3.5]:
    for (W, p) in [(3, 1.5), (5, 1.2)]:
        T = 2.0**-W; Y = T**p
        b = -du(a); v = u(a) + a*b
        target = T**v * Y**(1-b)
        row = []
        for h in [2**10, 2**16, 2**24, 2**40, 2**60]:
            w = h**a
            hp = T*h; wp = Y*w
            ap = math.log(wp)/math.log(hp)
            lr = (math.log(wp) + u(ap)*math.log(hp)) - (math.log(w) + u(a)*math.log(h))
            row.append(math.exp(lr)/target)
        print(f"a={a} W={W} p={p}: ratio/target at h=2^10,16,24,40,60: " + ", ".join(f"{r:.4f}" for r in row))

print("\n=== T4: 7 c* T^v Y^{1-b} = 154 T^{v-pb}; smallest W making it <= eps ===")
for m in [0.5, 0.1, 0.02]:          # m = min (v - p b) on [1+kappa, A]
    for eps in [0.25, 0.05, 0.01]:
        Wmin = math.ceil(log2(154/eps)/m)
        print(f"min(v-pb)={m:5}, eps={eps:5}: W >= {Wmin}  (check: {154*2**(-m*Wmin):.4g} <= {eps})")
# uniformity check of v - b > 0 and choice of p for the test u on [1.1, 6]
grid = [1.1 + i*(6-1.1)/2000 for i in range(2001)]
mvb = min(u(a) + (a-1)*(-du(a)) for a in grid)
bmax = max(-du(a) for a in grid)
p_ok = 1 + 0.5*mvb/bmax
mvpb = min(u(a) + a*(-du(a)) - p_ok*(-du(a)) for a in grid)
print(f"test u: min(v-b)={mvb:.4f}, max b={bmax:.4f}, p={p_ok:.4f} gives min(v-pb)={mvpb:.4f} > 0")

print("\n=== T5: batching / compaction bookkeeping in Lemma 10.5 ===")
# supergroups of H0 sub-slots, K = theta*H0, transports per summand <= c* n, batches of <= K/2.
for trial in range(5):
    W = 2; p = 1.5; T = 2**-W; cstar = 22 * T**-p
    n = 2**20; H0 = 2**12; theta = 1/64; K = int(theta*H0)
    Cslots = int(4*cstar)           # total sub-slots = Cslots*n; sub-slots per slot ~ 1/Y so Cslots ~ T^-p
    nsg = 2*Cslots*n//H0 + 1        # next-fit bound
    # adversarial distribution of c* n transports over supergroups: 1 transport in as many sg as possible, rest packed
    total_tr = int(cstar*n)
    per = [0]*nsg
    left = total_tr
    for i in range(nsg):
        per[i] = 1; left -= 1
    i = 0
    while left > 0 and i < nsg:
        add = min(left, H0//2 - per[i]); per[i] += add; left -= add; i += 1
    batches = sum(math.ceil(x/(K/2)) for x in per if x > 0)
    positions = K*batches
    modules = math.ceil(6*cstar*n/K)
    slots = K*modules
    print(f"c*={cstar:.1f} K={K} sg={nsg}: positions={positions} vs 3c*n={3*cstar*n:.0f}; batches={batches} vs modules/2={modules/2:.0f}; installed slots/(c* n)={slots/(cstar*n):.4f}")
    break
# condition needed: theta * 2*Cslots <= c*  (plus K = o(n))
print("needed: 2*theta*Cslots + K/n <= c*  ->", 2*theta*Cslots + K/n, "<=", cstar)

print("\n=== T6: Prop 10.4 exponent algebra and list growth ===")
# size = passes * per-pass;  passes = h/k0 ~ h^{1-1/a}; per pass n h h^{max((r(a)+e)/a, r(B)+e)}
for a in [1.5, 2, 4]:
    for (ra, rB) in [(0.5, 0.3), (0.9, 0.1)]:
        # overhead exponent above nw = nh at w = h:
        r = (1 - 1/a) + max(ra/a, rB)
        print(f"a={a} r(a)={ra} rB={rB}: bound r* <= {r:.4f}")
for (a, B) in [(2, 2), (2, 3), (3, 2)]:
    for h in [100, 400, 1600, 6400]:
        k0 = int(h**(1/a)); P = 2**math.ceil(log2(h**(B-1)))
        passes = math.ceil(h/k0)
        frac = P/2**k0
        growth = math.exp(passes*math.log1p(frac)) if frac < 1e300 else float('inf')
        addl = passes*(2**(2*k0) + 2**k0*P)
        print(f"a={a} B={B} h={h}: k0={k0}, P={P}, passes={passes}, multiplicative growth={growth:.4g}, additive/n=2^({log2(addl):.1f}-{h})")

print("\n=== T7: Lemma 10.3 constant used by Prop 10.4: log2(1+z+1/h) <= 2 log2(e)/h < 3/h for z<=1/h ===")
ok = all(log2(1+2/h) <= 2*log2(math.e)/h < 3/h for h in range(2, 100000))
print("holds for h = 2..99999:", ok, "; 2*log2(e) =", 2*log2(math.e))

print("\n=== T8: pruning arithmetic: price of discarded term < 2Nc - nw/M; o(nw) of the sum term ===")
for kappa in [0.1, 0.5]:
    for h in [2**8, 2**16, 2**32]:
        w = h**(1+kappa)
        print(f"kappa={kappa} h=2^{int(log2(h))}: nh*log(h)^2/(nw) = {h*math.log2(h)**2/w:.3e}")
