# Honesty audit of First Domino v2: the new claims in §6

The v1 audit (HONESTY_AUDIT_v1.md) still covers §§1–5, 7 and 8; nothing it lists changed in v2.

| # | Claim in v2 | Evidence | Risk if worded wrong | Status |
|---|---|---|---|---|
| 25 | The 14 [AAC] archives are the released ones | All 14 SHA-256 sums match `original/tarballs.sha256` (30 Dec) | Low | OK |
| 26 | [AAC] defines a Euclidean flat on ℝ², with d = dist, and the mean-width functional | M82827.lean, read directly | Low | Quoted in Table 4 |
| 27 | That flat is [Geom]'s object | Structural reading of the definitions; names are codes | **High if called proved** | Limit (i): "our structural reading, not a proof" |
| 28 | Existence is proved by contradiction, with no open hypothesis | `w423685` and the chain `w481863`, `w284285`, `w549186`; no `sorry` and no `axiom` in `P` or `Q` | Medium: reported from the text, not from a Lean build | Says "no hypothesis is left open in this chain"; the decisive check is named |
| 29 | The ERH proof uses it | Import closure: 3,707 of 6,525 modules, every Table 4 module included; named use in M44547, three steps below | **High if called "used by the final theorem"** | Says "imports" and "named use"; limit (ii) |
| 30 | gln carries the file unchanged | Token ratio 1.000 in 13 of 15 projects; two variants at 0.633 with identical statements | Low | Both numbers given |
| 31 | 94.1% reuse | Third-party audit [FOR] | Medium: not recomputed here | Attributed to [FOR] |
| 32 | [AAC] passes the checkers | [AAC-R] README: "all checks pass" | Medium: second-hand | Attributed to [AAC-R]; for [GLN], "under way" |
| 33 | Half perimeter: 1.5 bits on the unit triangle | Limit of `w458088`, proved as `w682330` | Low | OK |
| 34 | How the releases relate to OpenAI or to the author | Not known | **High if implied** | Limit (iv); §8 not-claimed list includes the author's papers and DPIT |
| 35 | Table 5 "our side" | v1 checks of other authors' prose | **High if called "our proofs"** | Table 5 says neither route is this paper's own proof |
| 36 | gln's headline results use the first domino | `Results.Main` imports 128,001 modules | High: says little | Limit (v); not claimed |
