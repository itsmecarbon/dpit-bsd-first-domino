"""Shortest dependency chains from every declaration down to the three tensor-step theorems (gln solution export).
Exploratory follow-up to rerun_2027-01-02 (not a pre-registered test).
  python -I path_pass.py CHUNK_DIR OUT_PREFIX [--max-lines N] [--sources a,b,c] [--cap N]
For each expression that depends on a source we keep, per source, the constant inside it with the smallest distance
to that source. A declaration's distance is 1 + the smallest distance among the constants in its type and value."""
import sys, os, io, re, json, time, hashlib, array, gzip
from compression import zstd
import numpy as np
from numba import njit
def arg(k, d): return sys.argv[sys.argv.index(k)+1] if k in sys.argv else d
SRC = arg("--sources", "PlaneNet.hasNonTreeFunctional,GaussianFoundations.Seed.claim,RamanujanBound.HardFields.not_crossingBuilt").split(",")
MAXL = int(arg("--max-lines", "0")); CAP = int(arg("--cap", "700000000")); NE = 1_750_000_000; NN = 21_000_000; INF = 65535
SHA = "257599ce1ff67123c6f83d8e811325f8a4a8e78fc0b979e37ea6f631adcb9594"

class Chain(io.RawIOBase):
    def __init__(s, paths): s.p, s.i, s.f, s.h, s.n = paths, 0, None, hashlib.sha256(), 0
    def readable(s): return True
    def readinto(s, b):
        while True:
            if s.f is None:
                if s.i >= len(s.p): return 0
                s.f = open(s.p[s.i], "rb"); s.i += 1
            k = s.f.readinto(b)
            if k: s.h.update(memoryview(b)[:k]); s.n += k; return k
            s.f.close(); s.f = None

@njit
def pop(x):
    x = x - ((x >> np.uint64(1)) & np.uint64(0x5555555555555555))
    x = (x & np.uint64(0x3333333333333333)) + ((x >> np.uint64(2)) & np.uint64(0x3333333333333333))
    x = (x + (x >> np.uint64(4))) & np.uint64(0x0f0f0f0f0f0f0f0f)
    return np.int64((x * np.uint64(0x0101010101010101)) >> np.uint64(56))
@njit
def rank(i, bits, cum):
    w = i >> 6; b = np.uint64(i & 63)
    if not (bits[w] >> b) & np.uint64(1): return -1
    return np.int64(cum[w]) + pop(bits[w] & ((np.uint64(1) << b) - np.uint64(1)))
@njit
def push(t, st, bits, cum, W):           # st = [n_expr, n_tainted]
    n = st[0]
    if n & 63 == 0: cum[n >> 6] = st[1]
    if t[0] or t[1] or t[2]:
        bits[n >> 6] |= np.uint64(1) << np.uint64(n & 63)
        if st[1] >= W.shape[0]: raise MemoryError("cap")
        W[st[1]] = t; st[1] += 1
    st[0] = n + 1
@njit
def merge(i, t, bits, cum, W, dist):
    r = rank(i, bits, cum)
    if r >= 0:
        for g in range(3):
            w = W[r, g]
            if w and (t[g] == 0 or dist[w, g] < dist[t[g], g]): t[g] = w
@njit(boundscheck=False)
def fast(buf, pos, end, st, bits, cum, W, dist, left):
    lines = 0; nums = np.zeros(4, np.int64); t = np.zeros(3, np.uint32)
    while pos < end and lines < left:
        if end - pos < 24 or buf[pos] != 123: break
        c = buf[pos+2]
        if c == 97 and buf[pos+3] == 112 and buf[pos+4] == 112 and buf[pos+5] == 34: want = 3
        elif c == 108 and buf[pos+3] == 97 and buf[pos+4] == 109 and buf[pos+5] == 34: want = 4
        elif c == 102 and buf[pos+3] == 111 and buf[pos+9] == 34: want = 4
        else: break
        p = pos; k = 0; cur = 0; ind = False
        while p < end and buf[p] != 10:
            ch = buf[p]
            if 48 <= ch <= 57: cur = cur*10 + (ch-48) if ind else ch-48; ind = True
            elif ind:
                if k < 4: nums[k] = cur
                k += 1; ind = False
            p += 1
        if p >= end or k != want: break
        a = nums[0]; b = nums[1] if want == 3 else nums[2]
        if nums[want-1] != st[0] or a >= st[0] or b >= st[0]: break
        t[:] = 0; merge(a, t, bits, cum, W, dist); merge(b, t, bits, cum, W, dist)
        push(t, st, bits, cum, W); lines += 1; pos = p+1
    return pos, lines

def main():
    d, out = sys.argv[1], sys.argv[2]
    raw = Chain(sorted(os.path.join(d, p) for p in os.listdir(d) if p.startswith("part_")))
    zf = zstd.ZstdFile(io.BufferedReader(raw, 8 << 20))
    pre = array.array("I", [0]); comp = array.array("I", [0]); inter = [""]; ix = {"": 0}
    def full(i):
        q = []
        while i: q.append(inter[comp[i]]); i = pre[i]
        return ".".join(reversed(q))
    bits = np.zeros((NE >> 6)+2, np.uint64); cum = np.zeros((NE >> 6)+2, np.uint32); W = np.zeros((CAP, 3), np.uint32)
    dist = np.full((NN, 3), INF, np.uint16); nxt = np.zeros((NN, 3), np.uint32); st = np.zeros(2, np.int64); t = np.zeros(3, np.uint32)
    last = {s.rsplit(".", 1)[-1] for s in SRC}; found = {}; kind = {}
    def mg(ids):
        for i in ids:
            if i >= st[0]: raise RuntimeError("forward child")
            merge(i, t, bits, cum, W, dist)
    rec = []; pend = set(); declared = bytearray(NN)   # expressions since the first mention of an undeclared constant
    def add(ch, n):
        """append one expression with children ch, or the constant n"""
        t[:] = 0
        if n is None: mg(ch)
        else:
            for g in range(3):
                if dist[n, g] != INF: t[g] = n
        push(t, st, bits, cum, W)
    def decl(k, names, ex):
        t[:] = 0; mg(ex); hit = [(n, inter[comp[n]]) for n in names]
        for g in range(3):
            if t[g]:
                v = min(int(dist[t[g], g])+1, INF-1)
                for n in names: dist[n, g] = v; nxt[n, g] = t[g]
        for n, c in hit:
            if c in last:
                f = full(n)
                if f in SRC: g = SRC.index(f); dist[n, g] = 0; nxt[n, g] = 0; found[f] = n
        for n in names: declared[n] = 1
        if any(dist[n, g] != INF for n in names for g in range(3)):
            for n in names: kind[n] = k
        if pend:                                     # the group is complete: redo what was built on its early mentions
            if not pend <= set(names): raise RuntimeError("early mention outside its own group")
            i0 = rec[0][0]; n0 = int(st[0]); r0 = int(cum[i0 >> 6]) + int(pop(bits[i0 >> 6] & np.uint64((1 << (i0 & 63)) - 1)))
            bits[i0 >> 6] &= np.uint64((1 << (i0 & 63)) - 1); bits[(i0 >> 6)+1:(n0 >> 6)+1] = 0
            st[0] = i0; st[1] = r0; todo = rec[:]; rec.clear(); pend.clear()
            for _, ch, n in todo: add(ch, n)
            assert st[0] == n0
    def gen(o):
        if "ie" in o:
            if o["ie"] != st[0]: raise RuntimeError("expr order")
            k = next(x for x in o if x != "ie"); v = o[k]; ch = (); n = None
            if k == "app": ch = (v["fn"], v["arg"])
            elif k in ("lam", "forallE"): ch = (v["type"], v["body"])
            elif k == "letE": ch = (v["type"], v["value"], v["body"])
            elif k == "proj": ch = (v["struct"],)
            elif k == "mdata": ch = (v["expr"],)
            elif k == "const":
                n = v["name"]
                if not declared[n]: pend.add(n)
            if pend: rec.append((o["ie"], ch, n))
            add(ch, n)
        elif "in" in o:
            if o["in"] != len(pre): raise RuntimeError("name order")
            if "str" in o: p, s = o["str"]["pre"], o["str"]["str"]
            else: p, s = o["num"]["pre"], "#"+str(o["num"]["i"])
            j = ix.get(s)
            if j is None: j = ix[s] = len(inter); inter.append(s)
            pre.append(p); comp.append(j)
        elif "il" in o or "meta" in o: pass
        else:
            k = next(iter(o)); v = o[k]
            if k in ("thm", "def", "opaque"): decl(k, [v["name"]], [v["type"], v["value"]])
            elif k in ("axiom", "quot"): decl(k, [v["name"]], [v["type"]])
            elif k == "inductive":
                its = v["types"]+v["ctors"]+v["recs"]
                decl(k, [x["name"] for x in its], [x["type"] for x in its]+[r["rhs"] for q in v["recs"] for r in q.get("rules", [])])
            else: raise RuntimeError(k)
    t0 = time.time(); B = 80 << 20; store = bytearray(B); mv = memoryview(store); arr = np.frombuffer(store, np.uint8)
    end = lines = 0; eof = stop = False; nl = 50_000_000; log = open(out+".log", "a", buffering=1)
    while not eof and not stop:
        g = zf.readinto(mv[end:B])
        if not g: eof = True
        end += g or 0; pos = 0
        while pos < end:
            left = MAXL-lines if MAXL else 1 << 62
            if left <= 0: stop = True; break
            k = 0
            if not pend: pos, k = fast(arr, pos, end, st, bits, cum, W, dist, left); lines += k
            if pos >= end or k >= left: continue
            e = store.find(b"\n", pos, end)
            if e < 0: break
            gen(json.loads(store[pos:e])); lines += 1; pos = e+1
        r = end-pos; store[:r] = store[pos:end]; end = r
        if lines >= nl:
            nl = lines+50_000_000; log.write(f"{lines:,} lines {(time.time()-t0)/60:.1f} min exprs {st[0]:,} tainted {st[1]:,}\n")
    if eof and end: raise RuntimeError("tail")
    N = len(pre); ids = np.nonzero((dist[:N] != INF).any(1))[0]
    with gzip.open(out+".next.tsv.gz", "wt", encoding="utf-8") as fh:
        for i in ids:
            i = int(i); fh.write("\t".join([str(i), kind.get(i, "src"), full(i)]+[("-" if dist[i, g] == INF else f"{dist[i, g]}:{nxt[i, g]}") for g in range(3)])+"\n")
    ok = raw.h.hexdigest() == SHA
    json.dump({"lines": lines, "exprs": int(st[0]), "names": N, "tainted_exprs": int(st[1]), "sha_ok": ok, "found": found, "minutes": (time.time()-t0)/60}, open(out+".json", "w"), indent=1)
    print("done", lines, int(st[0]), int(st[1]), "sha_ok", ok, found, round((time.time()-t0)/60, 1), "min")
main()
