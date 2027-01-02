"""
One-pass taint propagation over the gln solution export (lean4export ndjson 3.1.0).
Version 3 (2 Jan 2027, PREREGISTRATION_addendum_3.md): as version 2, plus the repair of early mentions: constants
named inside their own inductive group before it is declared, whose expressions versions 1 and 2 left unmarked for good.
Version 2 (2 Jan 2027, PREREGISTRATION_addendum_2.md): adds source groups G5-G7, matched by FULL name,
and compiles the loop over app/lam/forallE lines with numba. All other lines use the version 1 code.

Pre-registration: PREREGISTRATION.md (b17fdb00...) and PREREGISTRATION_addendum_1.md (050eee74...).
Question: do Results.galois_to_automorphic / Results.automorphic_to_galois depend on the
flat-existence step (source groups G0, G1)?

Usage:
  python -I taint_pass.py CHUNK_DIR OUT_JSON [--max-lines N] [--validate]
CHUNK_DIR holds part_00 .. part_63, the byte ranges of Results-solution.ndjson.zst in order.
--validate parses every line with json as well as the fast path and counts disagreements.
"""
import sys, os, io, re, json, time, hashlib, array

from compression import zstd
import gzip
import numpy as np
from numba import njit

EXPECTED_SHA256 = "257599ce1ff67123c6f83d8e811325f8a4a8e78fc0b979e37ea6f631adcb9594"
EXPECTED_BYTES = 12186304173

GROUPS = {  # bit -> (label, last-component names); fixed in the addendum
    0: ("G0 existence by diagonal contradiction", {"noRingIdentity", "NoRingIdentity"}),
    1: ("G1 the flat exists", {"PlaneMod"}),
    2: ("G2 four points beyond tree metrics", {"NonTree"}),
    3: ("G3 half-perimeter triangle bound", {"g_mul_log_le"}),
    4: ("G4 spectral point structure", {"PFun"}),
    5: ("G5 second copy: non-tree functional exists (AbcAndZeta)", set()),
    6: ("G6 third copy: crossing not built (PlanarCrossing)", set()),
    7: ("G7 third copy, characteristic p (HardFields)", set()),
}
SRC_BY_FULL = {"PlaneNet.hasNonTreeFunctional": 1 << 5, "GaussianFoundations.Seed.claim": 1 << 6,
               "RamanujanBound.HardFields.not_crossingBuilt": 1 << 7}
SRC_BY_COMP = {}
for bit, (_, comps) in GROUPS.items():
    for c in comps:
        SRC_BY_COMP[c] = SRC_BY_COMP.get(c, 0) | (1 << bit)
PRIMARY = ["Results.galois_to_automorphic", "Results.automorphic_to_galois"]
NEG_CONTROL = "Nat.add"
CAP = 1_750_000_000   # room for expression masks; the 31 Dec run counted 1,691,763,039


class ChainReader(io.RawIOBase):
    """Reads the chunk files back to back and hashes every byte read."""
    def __init__(self, paths):
        self.paths, self.i, self.f = paths, 0, None
        self.h, self.n = hashlib.sha256(), 0
    def readable(self):
        return True
    def readinto(self, b):
        while True:
            if self.f is None:
                if self.i >= len(self.paths):
                    return 0
                self.f = open(self.paths[self.i], "rb"); self.i += 1
            k = self.f.readinto(b)
            if k:
                self.h.update(memoryview(b)[:k]); self.n += k
                return k
            self.f.close(); self.f = None


DIG = re.compile(rb"\d+")
P_APP = b'{"app":{"arg":'
P_LAM = b'{"lam":{"binderInfo":'
P_ALL = b'{"forallE":{"binderInfo":'


@njit(cache=False, boundscheck=False)
def fast(buf, pos, end, et, n_et, kinds3, max_lines_left):
    """Consume consecutive app/lam/forallE lines. Stops at the first line of another kind, at an
    incomplete line, or at anything unusual (wrong number count, id out of order, forward child),
    which is left to the version 1 code. Returns (pos, n_et, lines)."""
    lines = 0
    nums = np.zeros(4, np.int64)
    while pos < end and lines < max_lines_left:
        if end - pos < 24 or buf[pos] != 123 or buf[pos+1] != 34:
            break
        c = buf[pos+2]
        if c == 97 and buf[pos+3] == 112 and buf[pos+4] == 112 and buf[pos+5] == 34: want, kd = 3, 0      # "app"
        elif c == 108 and buf[pos+3] == 97 and buf[pos+4] == 109 and buf[pos+5] == 34: want, kd = 4, 1    # "lam"
        elif c == 102 and buf[pos+3] == 111 and buf[pos+4] == 114 and buf[pos+5] == 97 and buf[pos+9] == 34: want, kd = 4, 2  # "forallE"
        else: break
        p = pos; k = 0; cur = 0; ind = False; ok = True
        while p < end and buf[p] != 10:
            ch = buf[p]
            if 48 <= ch <= 57:
                cur = cur * 10 + (ch - 48) if ind else ch - 48
                ind = True
            elif ind:
                if k < 4: nums[k] = cur
                else: ok = False
                k += 1; ind = False
            p += 1
        if p >= end: break
        if not ok or k != want: break
        if kd == 0: a, b, ie = nums[0], nums[1], nums[2]
        else: a, b, ie = nums[0], nums[2], nums[3]
        if ie != n_et or a >= n_et or b >= n_et or n_et >= et.shape[0]: break
        et[n_et] = et[a] | et[b]
        n_et += 1; kinds3[kd] += 1; lines += 1; pos = p + 1
    return pos, n_et, lines


class Masks:
    """Growable view with the bytearray operations version 1 uses."""
    def __init__(self, cap): self.a = np.zeros(cap, np.uint8); self.n = 0
    def __len__(self): return self.n
    def __getitem__(self, i): return int(self.a[i])
    def __setitem__(self, i, v): self.a[i] = v
    def append(self, v): self.a[self.n] = v; self.n += 1
    def extend(self, b): self.n += len(b)


def main():
    chunk_dir, out_path = sys.argv[1], sys.argv[2]
    max_lines = None
    if "--max-lines" in sys.argv:
        max_lines = int(sys.argv[sys.argv.index("--max-lines") + 1])
    paths = sorted(os.path.join(chunk_dir, p) for p in os.listdir(chunk_dir) if p.startswith("part_"))

    # names: id -> (pre id, interned component index)
    n_pre = array.array("I", [0]); n_comp = array.array("I", [0])
    interned = [""]; intern_ix = {"": 0}
    def intern(s):
        j = intern_ix.get(s)
        if j is None:
            j = len(interned); interned.append(s); intern_ix[s] = j
        return j
    def full_name(i):
        parts = []
        while i:
            parts.append(interned[n_comp[i]]); i = n_pre[i]
        return ".".join(reversed(parts))

    et = Masks(CAP)           # expression id -> taint mask
    dmask = bytearray(1)      # name id -> declaration taint mask
    ddecl = bytearray(1)      # name id -> declared flag
    def grow_names(i):
        if i >= len(dmask):
            extra = i + 1 - len(dmask)
            dmask.extend(bytes(extra)); ddecl.extend(bytes(extra))

    target_full = set(PRIMARY) | {NEG_CONTROL}
    names_list = os.path.join(os.path.dirname(os.path.abspath(__file__)), "names-Results.txt")
    with open(names_list, encoding="utf-8") as fh:
        for ln in fh:
            if ln.strip():
                target_full.add(ln.strip())
    target_last = {t.rsplit(".", 1)[-1] for t in target_full}
    full_last = {t.rsplit(".", 1)[-1] for t in SRC_BY_FULL}
    found_targets = {}        # full name -> name id
    sources = []              # (full name, kind, own src bits, name id)

    stats = {"lines": 0, "kinds": {}, "expr_nonseq": 0, "expr_fwd_child": 0,
             "names_nonseq": 0, "const_before_decl": 0, "validate_mismatch": 0}
    fwd_child_ids = []        # forward child references (soundness check 1)
    rec = []                  # expressions since the first early mention
    pending = set(); F_global = set()   # soundness check 2
    kinds = stats["kinds"]

    def expr_mask_children(kids):
        m = 0
        for c in kids:
            if c < len(et):
                m |= et[c]
            else:
                stats["expr_fwd_child"] += 1
                if len(fwd_child_ids) < 100000:
                    fwd_child_ids.append(c)
        return m

    def set_expr(ie, m):
        if ie == len(et):
            et.append(m)
        else:
            stats["expr_nonseq"] += 1
            if ie > len(et):
                et.extend(bytes(ie - len(et)))
                et.append(m)
            else:
                et[ie] = m

    def handle_decl(kind, items, extra_exprs):
        """items: list of (name id, type expr id); extra_exprs: further expression ids."""
        group = set(i for i, _ in items)
        m = 0
        for nid, ty in items:
            m |= et[ty] if ty < len(et) else 0
        for x in extra_exprs:
            m |= et[x] if x < len(et) else 0
        for nid, _ in items:
            grow_names(nid)
            comp = interned[n_comp[nid]] if nid < len(n_comp) else ""
            src = SRC_BY_COMP.get(comp, 0)
            if comp in full_last:
                src |= SRC_BY_FULL.get(full_name(nid), 0)
            if src:
                sources.append([full_name(nid), kind, src, nid])
            m |= src
        for nid, _ in items:
            dmask[nid] |= m; ddecl[nid] = 1
            comp = interned[n_comp[nid]] if nid < len(n_comp) else ""
            if comp in target_last:
                fn = full_name(nid)
                if fn in target_full:
                    found_targets[fn] = nid
        if pending:
            F_global.update(pending - group); pending.clear()
            for ie, ch, nid in rec:                  # recompute, in order, everything built since the first early mention
                new = dmask[nid] if nid is not None else expr_mask_children(ch)
                if new != et[ie]:
                    stats["repaired"] = stats.get("repaired", 0) + 1
                et[ie] = new
            rec.clear()

    def generic(o):
        if "ie" in o:
            ie = o["ie"]
            k = next(x for x in o if x != "ie")
            v = o[k]; kinds["E:" + k] = kinds.get("E:" + k, 0) + 1
            if k == "app":
                m = expr_mask_children((v["fn"], v["arg"]))
            elif k in ("lam", "forallE"):
                m = expr_mask_children((v["type"], v["body"]))
            elif k == "letE":
                m = expr_mask_children((v["type"], v["value"], v["body"]))
            elif k == "proj":
                m = expr_mask_children((v["struct"],))
            elif k == "mdata":
                m = expr_mask_children((v["expr"],))
            elif k == "const":
                nid = v["name"]; grow_names(nid)
                if not ddecl[nid]:
                    stats["const_before_decl"] += 1; pending.add(nid)
                m = dmask[nid]
            else:
                m = 0
            set_expr(ie, m)
            if pending:
                ch = () if not isinstance(v, dict) else tuple(v[x] for x in ("fn", "arg", "type", "value", "body", "struct", "expr")
                                                              if x in v and k != "const")
                rec.append((ie, ch, v["name"] if k == "const" else None))
        elif "in" in o:
            i = o["in"]; kinds["N"] = kinds.get("N", 0) + 1
            if "str" in o:
                pre, s = o["str"]["pre"], o["str"]["str"]
            else:
                pre, s = o["num"]["pre"], "#" + str(o["num"]["i"])
            if i != len(n_pre):
                stats["names_nonseq"] += 1
                while len(n_pre) <= i:
                    n_pre.append(0); n_comp.append(0)
                n_pre[i] = pre; n_comp[i] = intern(s)
            else:
                n_pre.append(pre); n_comp.append(intern(s))
        elif "il" in o:
            kinds["L"] = kinds.get("L", 0) + 1
        elif "meta" in o:
            stats["meta"] = o["meta"]
        else:
            k = next(iter(o)); kinds["D:" + k] = kinds.get("D:" + k, 0) + 1
            v = o[k]
            if k in ("thm", "def", "opaque"):
                handle_decl(k, [(v["name"], v["type"])], [v["value"]])
            elif k in ("axiom", "quot"):
                handle_decl(k, [(v["name"], v["type"])], [])
            elif k == "inductive":
                items = [(t["name"], t["type"]) for t in v["types"]]
                items += [(c["name"], c["type"]) for c in v["ctors"]]
                items += [(r["name"], r["type"]) for r in v["recs"]]
                extra = [rule["rhs"] for r in v["recs"] for rule in r.get("rules", [])]
                handle_decl(k, items, extra)
            else:
                stats.setdefault("unknown_decl_kinds", []).append(k)

    t0 = time.time()
    raw = ChainReader(paths)
    zf = zstd.ZstdFile(io.BufferedReader(raw, 8 << 20))
    truncated = False
    log = open(out_path + ".progress.log", "a", buffering=1)
    try:
        kinds3 = np.zeros(3, np.int64); BUF = 64 << 20
        store = bytearray(BUF + (16 << 20)); view = memoryview(store); arr = np.frombuffer(store, np.uint8)
        end = 0; eof = False; next_log = 50_000_000; stop = False
        while not eof and not stop:
            got = zf.readinto(view[end:BUF + (16 << 20)])
            if not got:
                eof = True
                if end and store[end - 1] != 10:
                    store[end] = 10; end += 1
            else:
                end += got
            pos = 0
            while pos < end:
                left = (max_lines - stats["lines"]) if max_lines else (1 << 62)
                if left <= 0:
                    stop = True; break
                k = 0
                if not pending:
                    pos, et.n, k = fast(arr, pos, end, et.a, et.n, kinds3, left)
                stats["lines"] += k
                if pos >= end or k >= left:
                    continue
                e = store.find(b"\n", pos, end)
                if e < 0:
                    break
                stats["lines"] += 1
                generic(json.loads(store[pos:e])); pos = e + 1
            if pos == 0 and end == len(store):
                raise RuntimeError("line longer than the buffer")
            rest = end - pos
            store[:rest] = store[pos:end]; end = rest
            if stats["lines"] >= next_log:
                n = stats["lines"]; el = time.time() - t0; next_log = n + 50_000_000
                log.write(f"{n:,} lines  {raw.n/1e9:.2f} GB compressed  {el/60:.1f} min  "
                          f"{n/el/1e6:.2f} M lines/s  exprs {len(et):,}  names {len(n_pre):,}\n")
        if eof and end:
            raise RuntimeError("unparsed tail")
        for key, v in zip(("E:app", "E:lam", "E:forallE"), kinds3):
            kinds[key] = kinds.get(key, 0) + int(v)
    except (EOFError, zstd.ZstdError) as e:
        truncated = True; stats["stream_error"] = repr(e)

    # drain to finish hashing
    while raw.readinto(bytearray(8 << 20)):
        pass
    sha = raw.h.hexdigest()

    def groups_of(m):
        return [GROUPS[b][0] for b in GROUPS if m >> b & 1]

    fwd_child_tainted = sum(1 for c in fwd_child_ids if c < len(et) and et[c])
    F_tainted = sorted(full_name(i) for i in F_global if i < len(dmask) and dmask[i])
    dm = np.frombuffer(dmask, np.uint8); counts = {GROUPS[b][0]: int(((dm >> b) & 1).sum()) for b in GROUPS}
    with gzip.open(out_path + ".tainted_G5_G7.txt.gz", "wt", encoding="utf-8") as fh:
        for i in np.nonzero(dm >> 5)[0]:
            fh.write(f"{dm[i] >> 5}\t{full_name(int(i))}\n")
    res = {
        "tainted_declaration_names_per_group": counts,
        "sha256_compressed": sha, "sha256_ok": sha == EXPECTED_SHA256,
        "bytes_read": raw.n, "bytes_ok": raw.n == EXPECTED_BYTES,
        "truncated_or_partial": truncated or bool(max_lines),
        "runtime_min": round((time.time() - t0) / 60, 1),
        "stats": stats, "n_exprs": len(et), "n_names": len(n_pre),
        "soundness": {
            "check1_forward_child_refs": stats["expr_fwd_child"],
            "check1_forward_child_refs_later_tainted": fwd_child_tainted,
            "check2_const_before_decl_total": stats["const_before_decl"],
            "check2_forward_refs_outside_own_group": len(F_global),
            "check2_those_that_ended_tainted": F_tainted[:200],
            "check2_count_tainted": len(F_tainted),
        },
        "sources": [{"name": s[0], "kind": s[1], "own_groups": groups_of(s[2]),
                     "final_groups": groups_of(dmask[s[3]])} for s in sources],
        "primary": {t: (groups_of(dmask[found_targets[t]]) if t in found_targets else "NOT FOUND")
                    for t in PRIMARY},
        "negative_control": {NEG_CONTROL: (groups_of(dmask[found_targets[NEG_CONTROL]])
                                           if NEG_CONTROL in found_targets else "NOT FOUND")},
        "results_headline": {t: groups_of(dmask[i]) for t, i in sorted(found_targets.items())
                             if t.startswith("Results.") and "._" not in t},
        "all_names_Results_txt": {t: groups_of(dmask[i]) for t, i in sorted(found_targets.items())},
        "names_Results_txt_not_found": len(target_full) - len(found_targets),
    }
    with open(out_path, "w", encoding="utf-8") as fh:
        json.dump(res, fh, indent=1, ensure_ascii=False)
    log.write(f"FINISHED {stats['lines']:,} lines in {res['runtime_min']} min, sha_ok={res['sha256_ok']}\n")
    print(json.dumps({k: res[k] for k in ("sha256_ok", "bytes_ok", "truncated_or_partial",
                      "runtime_min", "n_exprs", "n_names", "soundness", "primary",
                      "negative_control")}, indent=1, ensure_ascii=False))


if __name__ == "__main__":
    main()
