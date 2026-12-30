"""Toy model of the size recursion behind (10.2): per-slot cost in log2 space.
c(h,w) = C_amp * Nslots_ratio * c(h',w') + K*w*(log h)^3 + K*h^{1+r'}*(log h)^3   (a in [1+kappa, A])
c(h,w) = K * w * h^{r'}                                                          (a in [1, 1+kappa], narrow base)
c(h,w) = w * h  (exact)                                                          (h below threshold)
with h' = T h, w' = Y w (split into slices if w' > h'^A: same total allowance since u is constant there).
Nslots_ratio = 7 c* = 154 T^{-p} (slots of children per parent slot, from Lemma 10.5 proof).
Checks that c(h,w) / (w h^{u(a)}) stays bounded (this is what D_cost must dominate)."""
import math, sys
sys.path.insert(0, __file__.rsplit('\\', 1)[0].rsplit('/', 1)[0])
from blockC_tests import make_u  # noqa: E402  (re-runs tests' prints; acceptable)

lg = math.log2

def run(rs, p, W, Camp, K, label):
    b0 = 1 - rs / 2; t = min(0.1, rs / 4); e0 = 0.5 * (rs + b0 - 1) * t
    u, du, a_end, plateau = make_u(rs, b0, t, e0)
    rp = rs + e0 / 2
    kappa = 0.5 * (u(1) - rp) / b0
    A = a_end + 1
    lT = -W; lY = -p * W
    lslot = lg(154) + p * W          # log2 of 7c* = 154 T^{-p}
    Lsmall = 3 * W                   # below this log2 h, use exact networks
    def logcost(Lh, a):              # returns log2 of per-slot cost; h = 2^Lh, w = h^a
        lw = a * Lh
        if Lh < Lsmall:
            return lw + Lh           # exact: w*h per slot (log2 h = Lh)
        if a <= 1 + kappa:
            return lg(K) + lw + rp * Lh
        Lhp = Lh + lT
        lwp = lw + lY
        ap = lwp / Lhp
        if ap > A:                   # split into slices of exponent A; allowance is additive in width
            child = logcost(Lhp, A) + (lwp - A * Lhp)
        else:
            child = logcost(Lhp, ap)
        terms = [lg(Camp) + lslot + child,
                 lg(K) + lw + 3 * lg(Lh),
                 lg(K) + (1 + rp) * Lh + 3 * lg(Lh)]
        m = max(terms)
        return m + lg(sum(2 ** (x - m) for x in terms))
    worst = -1e9; worst_at = None
    rows = []
    for Lh in range(Lsmall, 60 * W, max(1, W // 4)):
        for a in [1 + kappa * 1.01, 1.01, 1.03, 1.05, 1.1, 1.2, 1.5, 2.0, A]:
            if a > A: continue
            r = logcost(Lh, a) - (a * Lh + u(a) * Lh)
            if r > worst: worst, worst_at = r, (Lh, a)
        rows.append((Lh, max(logcost(Lh, a) - (a * Lh + u(a) * Lh) for a in [1.01, 1.1, 1.5, A])))
    tail = rows[-5:]
    print(f"{label}: r*={rs}, p={p}, W={W}, C_amp={Camp}, K={K}: max over grid of log2(c/(w h^u(a))) = {worst:.2f} at (log2 h, a)={worst_at};"
          f" last rows (log2 h, max log2 ratio): " + ", ".join(f"({x},{y:.2f})" for x, y in tail))

print("\n=== Toy induction (size) ===")
run(0.5, 1.1, 80, 10, 100, "admissible (154 T^(v-pb) <= 1/(4 C_amp))")
run(0.5, 1.1, 120, 1000, 100, "admissible, larger C_amp")
run(0.5, 1.1, 20, 10, 100, "W too small (154 T^(v-pb) > 1/(4C_amp))")

print("\n=== Base-case constant D_cost (exact networks below threshold) vs max ratio above threshold ===")
for (rs, p, W, Camp) in [(0.5, 1.1, 80, 10), (0.5, 1.1, 120, 1000), (0.5, 1.1, 20, 10)]:
    b0 = 1 - rs / 2; t = min(0.1, rs / 4); e0 = 0.5 * (rs + b0 - 1) * t
    u, du, a_end, plateau = make_u(rs, b0, t, e0)
    Lsmall = 3 * W
    base = max(Lh * (1 - u(a)) for Lh in range(1, Lsmall) for a in [1.0, 1.5, 2.0, a_end + 1])
    factor = lg(Camp) + lg(154) - W * min(u(a) + (a - p) * (-du(a)) for a in [1 + i / 1000 for i in range(int((a_end) * 1000))])
    print(f"W={W}, C_amp={Camp}: log2 D_cost(base) = {base:.1f};  log2 of per-level factor C_amp*7c*T^(v-b)Y^(1-b) <= {factor:.2f}"
          f"  ({'contracting' if factor < -1 else 'NOT contracting'})")
