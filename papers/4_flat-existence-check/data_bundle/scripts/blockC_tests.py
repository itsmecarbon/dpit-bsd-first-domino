"""Numerical tests for Block C (Thm 10.1 closing + induction (10.2)) of [Geom].
All logs binary. Pure-Python, log-space where numbers are huge."""
import math

LOG2E = math.log2(math.e)

def lg(x):
    return math.log2(x)

# ---------------------------------------------------------------- u construction
def smoothstep(x):
    """C^infinity step: 0 for x<=0, 1 for x>=1."""
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    f = lambda y: math.exp(-1.0 / y) if y > 0 else 0.0
    return f(x) / (f(x) + f(1 - x))

def make_u(rs, b0, t, e0, n=20000):
    """u = rs+e0-b0(a-1) on [1,1+t]; then -u' = b0*psi(a) with psi smooth, decreasing 1->0,
    support length chosen so that u reaches rs/3 exactly. Returns (u, du, a_plateau)."""
    u1t = rs + e0 - b0 * t
    drop = u1t - rs / 3
    assert drop > 0
    # psi(a) = 1 - smoothstep((a-(1+t)-L1)/L2) on [1+t, ...]; integral of psi = L1 + L2/2 (symmetric step)
    L2 = drop / b0  # transition length; integral = L1 + L2/2 = drop/b0 -> L1 = drop/(2 b0)
    L1 = drop / b0 - L2 / 2
    def psi(a):
        if a <= 1 + t: return 1.0
        return 1.0 - smoothstep((a - (1 + t) - L1) / L2)
    a_end = 1 + t + L1 + L2
    # numerical integral table for u
    grid = [1 + t + (a_end - 1 - t) * i / n for i in range(n + 1)]
    vals = [u1t]
    for i in range(n):
        x0, x1 = grid[i], grid[i + 1]
        xm = 0.5 * (x0 + x1)
        vals.append(vals[-1] - b0 * (psi(x0) + 4 * psi(xm) + psi(x1)) / 6 * (x1 - x0))
    def u(a):
        if a <= 1 + t: return rs + e0 - b0 * (a - 1)
        if a >= a_end: return vals[-1]
        j = int((a - 1 - t) / (a_end - 1 - t) * n)
        j = min(j, n - 1)
        x0 = grid[j]
        # midpoint correction
        return vals[j] - b0 * psi(0.5 * (x0 + a)) * (a - x0)
    def du(a):
        return -b0 * psi(a)
    return u, du, a_end, vals[-1]

print("=== Test 1: closing argument of Thm 10.1 (p.54) ===")
for rs in [1.0, 0.5, 0.2, 0.05, 0.01]:
    b0 = 1 - rs / 2           # 1 - r* < b0 < 1
    t = min(0.1, rs / 4)       # small t
    e0 = 0.5 * (rs + b0 - 1) * t
    u, du, a_end, plateau = make_u(rs, b0, t, e0)
    # checks
    c1 = u(1) > rs
    grid = [1 + i * (a_end + 1 - 1) / 4000 for i in range(4001)]
    c2 = all(0 <= -du(a) < 1 for a in grid)
    c3 = all(u(a) > 0 for a in grid)
    c4 = (t + u(1 + t)) / (1 + t) < rs
    c5 = t / (1 + t) + rs / 3 < rs
    rhs = 1 - 1 / (1 + t) + max(u(1 + t) / (1 + t), rs / 3)   # Prop 10.4 with r(a)<=u(a), r_inf<=rs/3
    mono = all(grid[i] + u(grid[i]) <= grid[i + 1] + u(grid[i + 1]) + 1e-12 for i in range(4000))
    print(f"r*={rs:5}: b0={b0:.3f} t={t:.4f} e0={e0:.2e} u(1)={u(1):.4f} plateau={plateau:.5f} (target {rs/3:.5f})"
          f" | u(1)>r*:{c1} 0<=-u'<1:{c2} u>0:{c3} (t+u(1+t))/(1+t)<r*:{c4} t/(1+t)+r*/3<r*:{c5}"
          f" RHS={rhs:.5f} < r*:{rhs < rs} a+u(a) nondecr:{mono}")

print()
print("=== Test 1b: boundary of e0 condition (e0 at and above (r*+b0-1)t) ===")
rs, b0, t = 0.3, 0.9, 0.05
crit = (rs + b0 - 1) * t
for e0 in [0.5 * crit, 0.999 * crit, crit, 1.001 * crit]:
    val = (t + rs + e0 - b0 * t) / (1 + t)
    print(f"e0/crit={e0/crit:.3f}: (t+u(1+t))/(1+t)={val:.6f}  < r*={rs}? {val < rs}")

# ---------------------------------------------------------------- per-slot ratio (Taylor step)
print()
print("=== Test 2: per-slot allowance ratio  w'(h')^{u(log_h' w')}/(w h^{u(a)})  vs  T^v Y^{1-b} ===")
rs = 0.5; b0 = 0.8; t = 0.1; e0 = 0.5 * (rs + b0 - 1) * t
u, du, a_end, plateau = make_u(rs, b0, t, e0)
W = 6; p = 1.1
T = 2.0 ** -W; Y = T ** p
for a in [1.05, 1.1, 1.3, 1.6, 2.5]:
    b = -du(a); v = u(a) + a * b
    pred = lg(T) * v + (1 - b) * lg(Y)
    row = []
    for Lh in [20, 50, 100, 300, 1000, 3000]:   # h = 2^Lh  (h is address length; huge h allowed in log space)
        # h' = floor(T h) ; w = ceil(h^a), w' = ceil(Y w): work in log2
        lh = Lh
        lhp = lh + lg(T)            # floor negligible at this size
        lw = a * lh
        lwp = lw + lg(Y)
        ap = lwp / lhp
        # log2 of ratio = lwp - lw + u(ap)*log2(h') - u(a)*log2(h)
        lratio = (lwp - lw) + u(ap) * math.log2(lhp * 1.0) * 0 + 0  # placeholder replaced below
        # careful: h^{u} means 2^{u * log2 h}; log2 h = lh*... no: h = 2^Lh so log2 h = Lh
        lratio = (lwp - lw) + u(ap) * lhp - u(a) * lh
        row.append(lratio - pred)
    print(f"a={a}: b={b:.3f} v={v:.3f}  log2(ratio)-log2(T^v Y^(1-b)) for log2 h=20..3000: "
          + " ".join(f"{x:+.4f}" for x in row))

# ---------------------------------------------------------------- gap comparison
print()
print("=== Test 3: gap comparison  L(h)^2-L(h')^2 >= (2-o(1)) log h  and  sD_h'/(2h') / D_h -> inf ===")
for (Wt, Cg) in [(1, 3.01), (6, 3.01), (6, 0.6), (1, 0.51)]:
    Tt = 2.0 ** -Wt; cstar = 22 * Tt ** -1.1
    out = []
    for lh in [10, 20, 40, 80, 200, 1000]:
        h = 2.0 ** lh
        hp = math.floor(Tt * h)
        L = lambda x: lg(2 * x)
        diff = L(h) ** 2 - L(hp) ** 2
        # s >= 6 c* n / 2^{h'}; sD_{h'}/(2h') >= 3 c* n 2^{-Cg L(h')^2}/h'
        log_ratio = lg(3 * cstar) + Cg * diff - lg(hp)
        out.append(f"logh={lh}: diff/logh={diff/lh:.3f}, log2(ratio)={log_ratio:.1f}")
    print(f"T=2^-{Wt}, C_gap={Cg}: " + "; ".join(out))

# ---------------------------------------------------------------- control-call gap
print()
print("=== Test 4: control calls, H = h + c log h, gap 2^H 2^{-C' L(H)^2} vs D_h = 2^h 2^{-Cg L(h)^2} ===")
Cp, Cg = 2.0, 3.01
for lh in [5, 10, 20, 40]:
    h = 2 ** lh
    H = h + 3 * lh
    lr = (H - h) - Cp * lg(2 * H) ** 2 + Cg * lg(2 * h) ** 2
    print(f"h=2^{lh}: log2(control gap / D_h) = {lr:.2f}")

# ---------------------------------------------------------------- Lemma 10.3 discount arithmetic
print()
print("=== Test 5: Lemma 10.3 discount (s/h)(D - c(log h + 3)) >= sD/(2h) with c<=2k, D>=4k(log h+3) ===")
ok = True
worst = 1e9
for k in [1, 2, 5, 20]:
    for lh in [1, 2, 4, 8, 16, 32]:
        h = 2 ** lh
        for c in [0.5, 1, 2 * k]:
            if c > 2 * k: continue
            D = 4 * k * (lg(h) + 3)
            z = 2 ** (-D / c)
            okz = z <= 1 / h
            oklog = lg(1 + z + 1 / h) <= 2 * LOG2E / h < 3 / h
            s = 10 ** 6
            pp = s // h
            exact = (pp + 1) * (D / c - lg(h)) - s * lg(1 + z + 1 / h)   # discount in log2(phi) units
            exact_price = c * exact
            bound = s * D / (2 * h)
            worst = min(worst, exact_price / bound)
            ok &= okz and oklog and exact_price >= bound
print(f"all cases satisfy z<=1/h, log(1+z+1/h)<3/h and discount>=sD/(2h): {ok}; min(discount/bound) = {worst:.3f}")

# ---------------------------------------------------------------- Lemma 10.5 parameters
print()
print("=== Test 6: parameter chain  eps < 1/(4 C_amp), p, W with 7 c* T^v Y^{1-b} = 154 T^{v-pb} <= eps ===")
for rs in [0.5, 0.1]:
    b0 = 1 - rs / 2; t = min(0.1, rs / 4); e0 = 0.5 * (rs + b0 - 1) * t
    u, du, a_end, plateau = make_u(rs, b0, t, e0)
    kappa = 0.5 * (u(1) - (rs + 0.5 * e0)) / b0   # r' = r*+e0/2 < u(a) on [1,1+kappa]
    A = a_end + 1
    grid = [1 + kappa + (A - 1 - kappa) * i / 4000 for i in range(4001)]
    mvb = min(u(a) + (a - 1) * (-du(a)) for a in grid)
    for p in [1.5, 1.1, 1.01]:
        mvpb = min(u(a) + (a - p) * (-du(a)) for a in grid)
        if mvpb <= 0:
            print(f"r*={rs}, p={p}: min(v-pb)={mvpb:.4f} <= 0, p not admissible"); continue
        for Camp in [10, 1000]:
            eps = 1 / (4 * Camp) * 0.99
            W = math.ceil(lg(154 / eps) / mvpb)
            # pW integral: increase W until p*W is integer (p rational)
            num = {1.5: 2, 1.1: 10, 1.01: 100}[p]
            while (W % num) != 0: W += 1
            lhs = 154 * 2.0 ** (-W * mvpb)
            print(f"r*={rs}, kappa={kappa:.4f}, A={A:.2f}: min(v-b)={mvb:.4f}, p={p}: min(v-pb)={mvpb:.4f}, "
                  f"C_amp={Camp}: W={W} gives 154 T^(v-pb) max = {lhs:.2e} <= eps={eps:.2e}: {lhs <= eps}")

# ---------------------------------------------------------------- remaining-work exponent
print()
print("=== Test 7: a + u(a) >= 1 + u(1) > 1 + r'  on [1+kappa, A] ===")
rs = 0.5; b0 = 0.75; t = 0.1; e0 = 0.5 * (rs + b0 - 1) * t
u, du, a_end, plateau = make_u(rs, b0, t, e0)
rp = rs + e0 / 2
grid = [1 + i * (a_end + 1) / 4000 for i in range(4001)]
print("min_a (a+u(a)) - (1+r') =", round(min(a + u(a) for a in grid) - (1 + rp), 5), "(must be > 0)")
