Verdict: every step of Block B (the pruning step (10.1), Proposition 10.4 and Lemma 10.5) holds as written. 33 steps were checked, there are no Errors and no Gaps, and a few cited results outside the block were not re-checked (listed below).

# Block B check: Prop 10.4 (packing wide records), pruning (10.1), Lemma 10.5 (shorter calls)

Source: [Geom] OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", 24 Nov 2026, pp. 44–54 (read with earlier definitions: §2.2 eq. (2.3), Def. 8.1, §8.1 eq. (8.1), Lemma 8.2, Def. 9.1 eq. (9.1), Thm 9.2, Lemma 10.2, Lemma 10.3, §10.3 width profile).
Decision rule: PREREGISTRATION.md (Error / Gap / Holds / Not checked).
Checker: Claude (AI), one pass, 30 Dec 2026. No human has checked this.

How the text was read: the Read tool could not render PDF pages because pdftoppm is not installed. All formulas were read from `pdftotext -layout` output of the sealed PDF, which keeps symbols such as λ, κ, ϵ, ∗, ⌈ ⌉ and π but flattens superscripts. One superscript ambiguity matters. In (9.1)/(10.1) the slot-pair cost is printed "tp". I read it as t^p, not t^{-p}, for three reasons: (i) p. 32 says "at scale t it leaves capacity for at most O(n/t^p) chunks of width t^p w"; (ii) P_core = n^{-1} Σ t_e^p ≤ 1; (iii) only t^p reproduces the paper's constant c* = 22T^{-p} (step L4). Under the reading t^{-p}, the constant c* = 22T^{-p} would not follow from (10.1) in the stated form.

## Step table

Notation: n = 2^h; T = T0 = 2^{-W}; Y = T^p; u is the trial profile; a = log_h w; b = -u'(a); v = u(a) + ab.

### Pruning the routing identity (p. 51), giving (10.1)

| step | statement | depends on | verdict | note |
|---|---|---|---|---|
| Q1 | Σ_{π∈S_n} δ_π ⊗ M_π ⊗ I = Tag(h,w) ⊗ I | Def 8.1 | Holds | Tag entry = 1 iff tags form a permutation π and q_i = p_{π(i)}; exactly one π contributes. |
| Q2 | A discarded term (Σ_cross λy < 2MN_c/w − n) has price < 2N_c − nw/M at the unit catalyst frame | (2.2) wire price = distance; subadditivity over contractions (§2.2); Def 9.1(3) "cross-layer charge ≥ Euclidean layer distance" | Holds | Sites go to (layer coordinate)/M. A cross-layer link of yw bits has length ≤ λ/M, so price ≤ λyw/M. Same-layer links and local tensors sit at one point and cost 0; δ_π at the origin costs 0. Sum < (2MN_c/w − n)·w/M. |
| Q3 | Sum of the discarded terms has price ≤ 2N_c − nw/M + O_k(nh polylog h), so the gap is Ω(nw) relative to the through price 2N_c | (2.3); selector length O(nh polylog h) (Def 9.1(2)); n! ≤ 2^{nh}; w ≥ h^{1+κ} | Holds | 2^{O(nh polylog h)} terms; δ(S) is bounded on {0, ±e_j}. nh polylog h / (nh^{1+κ}) → 0 (very slowly for small κ, test T8). Matches (8.1) with h_X = 2N_c. All terms share the exposed ports, as the paper notes. |
| Q4 | Each surviving term satisfies Σ_{t>0}(λy + t^p) ≤ 11n, i.e. (10.1) | (9.1); cross-layer links have scale 0 (Def 9.1(3)); λ, y ≥ 0 | Holds | Σ_{t>0} ≤ 10n + 2MN_c/w − Σ_cross λy ≤ 10n + n. Random test T1: 8136 admissible instances, 0 violations. |
| Q5 | The pruning test costs linear word work | fixed rational charges | Holds | It is a sum of O(n) fixed rationals compared with a threshold. |

### Lead-in to Lemma 10.5 (p. 51)

| step | statement | depends on | verdict | note |
|---|---|---|---|---|
| R1 | A child call at (T, Y) has per-slot allowance (w′h′^{u(a′)})/(wh^{u(a)}) ~ T^v Y^{1−b} | smoothness of u; h′ = Th(1+o(1)) | Holds | a′ − a = (log Y − a log T + o(1))/log h. A first-order Taylor expansion gives exponent u(a) log T − b(log Y − a log T) + log Y; the second-order term is O(1/log h). Numerical test T3: ratio → 1 at rate O(1/log h). |
| R2 | v − b = u(a) + (a−1)b > 0, so p > 1 can be chosen with v − pb > 0; n/Y slots then cost O(T^{v−pb}) | u > 0, 0 ≤ b < 1 | Holds | (n/Y)·T^v Y^{1−b} = nT^{v−pb}. |

### Lemma 10.5 (pp. 51–53)

| step | statement | depends on | verdict | note |
|---|---|---|---|---|
| L1 | v − b has a positive minimum on [1+κ, A]; a rational p > 1 keeps v − pb positive | u smooth, u > 0, b ≥ 0 | Holds | Any p with (p−1)·max b < min(v−b) works. Example in T4: min(v−b) = 0.2243 → p = 1.2065, min(v−pb) = 0.2234. |
| L2 | W is large for Thm 9.2 with pW integral; T = 2^{-W}, Y = T^p dyadic, T ≤ 1/2 | Thm 9.2 | Holds | Thm 9.2 allows all sufficiently large W with pW integral, so a later enlargement of W (L5) is compatible. |
| L3 | Scale-zero groups have bounded size and are wired with switches at O(nw) cost | Def 9.1(3) | Holds | |
| L4 | Splitting positive-scale links into chunks of width ⌈Yw⌉ uses at most c*n transports per summand, c* = 22T^{-p} | (10.1), λ = 1 at positive scale | Holds | #chunks ≤ Σ(y/Y + 1) = Σ(y + T^p)/T^p ≤ 11nT^{-p}. So 22 is a factor 2 above the sharp constant (harmless). Test T2: worst observed chunks/(T^{-p}n) = 10.97. A fixed number of sub-slots per slot suffices because slot capacity is O(w). |
| L5 | 7c*T^vY^{1−b} ≤ ϵ uniformly in a, for W large | L1, L4 | Holds | 7c*T^vY^{1−b} = 154·T^{v−pb} ≤ 154·2^{−W·min(v−pb)} → 0. The constant 11 in (10.1) does not depend on W (it comes from the fixed 10n in (9.1)). The order of choices is consistent: u, κ, A → p → ϵ (needs only the absolute C_amp) → W. Test T4 gives the required W, e.g. W ≥ 140 for min(v−pb) = 0.1 and ϵ = 0.01. |
| L6 | Next-fit packing of whole groups into dyadic supergroups of size H0 = 2^{Th+o(h)} (≥ twice the largest group after duplication) uses O(n/H0 + 1) supergroups | Def 9.1(3) group size ≤ 2^{th+o(h)} | Holds | Every bin except the last is more than half full. H0 = o(n) because T ≤ 1/2. |
| L7 | Batches of ≤ K/2 transports, K = θH0, use ≤ 2c*n + O((n/H0+1)K) ≤ 3c*n positions | L4, L6 | Holds | The second term is ≤ 2θ·C_slots·n + K. It is ≤ c*n once θ ≤ c*/(4C_slots) and K = o(n). The paper credits "the uniform lower bound on c*". Strictly, what is needed is that θ is chosen after W (so after C_slots and c*), which the paper allows ("sufficiently small fixed fraction"). Wording issue, not a gap. Test T5 confirms. |
| L8 | Per candidate batch, Lemma 10.2 assigns ≤ K/2 active source (resp. destination) sub-slots injectively to a K-slot list | Lemma 10.2 with m = O(H0) ≤ (1/θ)·K | Holds | Both ends of a link lie in one group, hence in one supergroup. There are O(1/θ) candidate batches per supergroup, so slot degrees stay bounded. |
| L9 | Lemma 10.2 again assigns the nonempty batches to ⌈6c*n/K⌉ modules; at most half are needed | L7, Lemma 10.2 | Holds | Nonempty batches ≤ 3c*n/K, which is half the modules. Candidates O(n/H0 + 1) = O(1)·(modules), so the hypothesis m ≤ CK holds with C fixed. |
| L10 | One Tag(log K, ⌈Yw⌉) per module, tags = actual matching plus canonical completion of vacant slots; idle modules use identity and zero data; every link is enforced with its multiplicity, with a unique witness | Def 8.1 | Holds | Tag enforces q_i = p_{a_i} on every pair, i.e. the equality links. The completion is unique, so the network sum equals the pruned sum exactly. |
| L11 | Installed slots S_{T,Y} = K⌈6c*n/K⌉ ∈ [6c*n, 7c*n]; S = Ω(n); Σ S T^vY^{1−b} ≤ ϵn | L5, L9 | Holds | Upper end: 6c*n + K ≤ 7c*n since K = o(n). |
| L12 | Address length h′ = log K = Th + o(h), width w′ = ⌈Yw⌉ | L6 | Holds | |
| L13 | Switch and incidence costs are O(nw): whole-batch switches carry O(K⌈Yw⌉) bits, slot switches O(⌈Yw⌉) bits | L8, L9 | Holds | Total sub-slot bits O(n/Y·Yw) = O(nw). Batch switches: O((n/H0+1)·K·Yw) = O(nw). Call ports: 7c*n·Yw = 154nw. |
| L14 | Protocol control by guessed timed RAM history, verified by a bounded number of stable sorts (address/time), plus tag validity by one sort. This gives a bounded number of control calls of address length h + O(log h), width = address length, O(n polylog h) slots in total, and O(nh polylog h) extra size | Def 9.1(2); stable sort via one Tag call (p. 48); standard memory-checking by sorting ([5]) | Holds | Standard technique, followed at the level written. Records of O(h) bits are split into a bounded number of slices with shared tags (same device as §10.3). Uniqueness of the history comes from the canonical padding and tie rules. |
| L15 | All other gates (site networks, shifts O(w log 2w) per site, pins, selector copies, catalyst ports) cost O(nw polylog h) | Def 9.1(3) | Holds | |

### Proposition 10.4 (p. 50): r* ≤ 1 − 1/a + max{r(a)/a, r∞}

| step | statement | depends on | verdict | note |
|---|---|---|---|---|
| P1 | Tag(h,h) = [stable sort of sources (j, p_j) and targets (a_i, q_i) by h-bit key, then a scan checking one source and one equal-payload target per key], with a unique witness | Def 8.1 | Holds | "Each key has exactly one target" is equivalent to "a is a permutation". The stable sort output is determined, so the witness is unique. |
| P2 | LSD radix sort with k0 = ⌊h^{1/a}⌋ digit bits per pass, O(h^{1−1/a}) passes | a > 1 | Holds | Stability of each pass gives correctness of the LSD sort. |
| P3 | Each block of 2^{2k0} slots is sorted stably on its digit (dummies last) by one tagged call + O(2^d(d+v)) | p. 48 stable-sort construction | Holds | Guessing input positions and checking keys with ties by position gives one witness. |
| P4 | Digit runs are rounded up to multiples of P and aligned by a second in-block tagged transport; padding sources fill vacancies in increasing order (positions carried in the payload); power-of-two padding is pinned uniquely | Def 8.1 | Holds | Extra slots per block are O((2^{k0}+1)P) ≪ 2^{2k0}, so the in-block call keeps address length 2k0 + O(1). The transposed perspective (destination as tag) is a valid use of Tag. |
| P5 | The stable pack sort by pack key (empty packs last) yields the stable digit sort of the real records | P3, P4 | Holds | Equal-digit records keep (block, in-block) order, which is the original order. |
| P6 | Length grows by a fraction O(2^{−k0}P) and an additive O(2^{2k0} + 2^{k0}P) per pass, and stays Θ(n) over O(h/k0) passes, fixed in advance | arithmetic | Holds | (1 + O(2^{−k0}P))^{h/k0} → 1 because 2^{−h^{1/a}}·h^B → 0. Test T6 shows this needs large h: for a = 3, B = 2 the factor is still about 5.7·10^4 at h = 6400. That is irrelevant for an asymptotic statement. |
| P7 | Each collection of block calls costs O(nh·h^{(r(a)+e)/a}) | def. of r(a); constant-factor width adjustment (§10.3); Lemma 10.3 with s = Θ(n/2^l), log s ≤ h = l^{O_a(1)} | Holds | Block width Θ(h) = Θ(l^a), and l^{r(a)+e} = Θ(h^{(r(a)+e)/a}). Size C_amp·s·O(2^l·h·l^{r+e}). |
| P8 | Collection gap ≥ Ω(n2^{−CL(l)²}/l) | Lemma 10.3 (D = 2^l 2^{−CL(l)²} ≥ 4k(log l + 3) for large l) | Holds | sD/(2l). |
| P9 | The pack sort (Θ(n/P) slots, address h − O(log h), width Θ(hP) ≈ Θ(h″^B)) costs O(nh·h^{r(B)+e}); its gap n2^{−C1L(h)²} after absorbing P | def. of r(B), constant-factor width | Holds | (n/P)·hP·h^{r(B)+e}. P ≤ 2h^{B−1} = 2^{O(log h)} is absorbed into the constant C1. |
| P10 | Scans, tag copying and stable-sort overhead are O(nh) per pass | p. 48 | Holds | |
| P11 | Substituting all approximations: Lemma 8.2 with m = O(h^{1−1/a}) product gates; loss 2km ≪ n2^{−C1L(h)²}; the result is admissible for r(1) | Lemma 8.2 | Holds | Treating an amplified collection as one product gate is legitimate: Lemma 10.3 gives an approximation of the data tensor f^{⊗s}, and Lemma 8.2 applies to any exact data tensor occurrence. |
| P12 | Multiply by passes O(h^{1−1/a}), let e → 0, take inf over B > 1: r* ≤ 1 − 1/a + max{r(a)/a, inf_{B>1} r(B)} = 1 − 1/a + max{r(a)/a, r∞} | P7–P11; monotonicity P13 | Holds | Since r is nonincreasing, inf_{B>1} r(B) = lim_{a→∞} r(a) = r∞. The paper uses this without saying so; it follows from P13. |
| P13 | 0 ≤ r(a) − r(a′) ≤ a′ − a for a′ ≥ a, and constant-factor width changes at fixed a are free | pinning (upper bound), slicing + Lemma 8.2 (lower bound) | Holds | Pinning gives r(a) ≤ r(a′) + a′ − a. Slicing into h^{a′−a} pieces gives r(a′) ≤ r(a), with a polynomial gap loss absorbed into C. |

### Dependencies outside the block (status)

| item | status | note |
|---|---|---|
| Lemma 8.2 (substitution) | Holds (re-derived) | 2^m error terms; (2.3) with the star bound δ ≤ 2k gives a loss of 2km. |
| Lemma 10.2 (compaction) | Holds (re-derived) | Greedy side: ≥ 3K/4 − K/2 ≥ K/5 targets stay free; union bound (4/5)^{d⌈ΔK⌉}·2^{(C+1)K}. Reserve side: C(m,l)C(R,4l)(4l/R)^{8l} ≤ [e^5·C·16^4·(l/K)^3]^l with R = ⌊K/4⌋, so C1 depends only on C; split the sum at √K. Peeling works because >4l neighbours and 8l incidences force a degree-1 target. Block permutations bound target degrees. |
| Lemma 10.3 (amplification) | Price part Holds (re-derived); size part followed at the level written | Omitted mass ≤ Σ_{j>p} C(s,j) z^j (1+z)^{s−j} ≤ (hz)^{p+1}(1+z+1/h)^s. z ≤ 2^{−2(log h+3)} ≤ 1/h. log2(1+2/h) ≤ 2.885/h < 3/h (T7). Discount ≥ (s/h)(D − c(log h+3)) ≥ sD/(2h) when D ≥ 4k(log h+3) and c ≤ 2k. |
| (2.3) and the wire-price/subadditivity facts of §2 | Not checked (outside block; foundational §2 material) | Used as stated. |
| Def 9.1 / Thm 9.2 (existence of the protocol, the bound (9.1)) | Not checked here (Block A) | Block B uses only the stated interface: layers, groups, scales, λ = 1 at positive scale, (9.1), control bounds. |
| AKS / Batcher networks, RAM verification by sorting [1,3,5] | Not checked (standard cited results) | |

## Candidate errors and gaps

None found. Each item below was examined as a candidate and resolved. None is an Error or a Gap under the pre-registered rule, so none was sent for adversarial verification.

1. **c* = 22T^{-p} (p. 52, line "By (10.1) at most c*n transports ...").** Correct, with slack: the sharp bound from (10.1) is 11T^{-p}n (L4, T2). This could only make Thm 10.1 easier.
2. **"This choice uses the uniform lower bound on c*" (p. 52, end of first paragraph of the proof).** What the inequality O((n/H0+1)K) ≤ c*n actually needs is that θ = K/H0 is chosen after W, small compared with c*/(slot-count constant), plus K = o(n). The paper's "sufficiently small fixed dyadic fraction" permits this. This is a wording imprecision, not a gap.
3. **inf over B > 1 equals r∞ (p. 50, last line of the proof of Prop 10.4).** This needs r to be nonincreasing. That is not restated there, but it follows from the inequality 0 ≤ r(a) − r(a′) proved on p. 49 (P13).
4. **Superscript reading of "tp" in (9.1)/(10.1).** I resolved it to t^p by internal consistency (see the note at the top). If a rendered PDF showed t^{-p}, step L4 would need re-examination. A human with the rendered PDF should confirm this one glyph.
5. **Uniformity of the T^vY^{1−b} asymptotics in a (R1).** The error is O(1/log h) uniformly on the compact a-interval for one fixed (T, Y) (T3). Its use inside the induction belongs to Block C.

Severity for Thm 10.1: none of the above affects it.

## Numerical tests

Script: scripts/blockB_tests.py (run with `python -I`, Python 3.15.2, seed 20261230). Full output: scripts/blockB_tests_output.txt.

- **T1, (9.1) + pruning ⇒ (10.1):** random link sets with cross-layer (scale 0), same-layer and positive-scale links. 8136 instances satisfied (9.1) and the retention rule; 0 violated Σ_{t>0}(λy + t^p) ≤ 11n.
- **T2, transport count:** adversarial and random positive-scale link sets under (10.1), split into ⌈yw/⌈Yw⌉⌉ chunks. Maximum chunks/(T^{-p}n) = 10.97, against the paper's bound 22 (analytic sharp bound 11).
- **T3, allowance ratio:** u(a) = 0.2 + 0.6e^{−(a−1)}. The ratio [w′h′^{u(a′)}/(wh^{u(a)})]/(T^vY^{1−b}) at h = 2^10, 2^16, 2^24, 2^40, 2^60 is 1.0208 … 1.0024 (a = 1.2, W = 3, p = 1.5) and 1.2700 … 1.0391 (a = 3.5, W = 5, p = 1.2). It converges to 1 at rate about 1/log h.
- **T4, 154·T^{v−pb} ≤ ϵ:** the smallest W is W ≥ ⌈log2(154/ϵ)/min(v−pb)⌉. For example, min = 0.1 and ϵ = 0.01 give W ≥ 140, and min = 0.02 and ϵ = 0.01 give W ≥ 696. Large but finite, as required. For the test u: min(v−b) = 0.2243, p = 1.2065, min(v−pb) = 0.2234 > 0.
- **T5, batching:** n = 2^20, H0 = 2^12, θ = 1/64, c* = 176 (W = 2, p = 1.5), adversarial spread of c*n transports. Positions 3.86·10^8 ≤ 3c*n = 5.54·10^8. Batches 6.03·10^6 ≤ modules/2 = 8.65·10^6. Installed slots/(c*n) = 6.0000 ∈ [6, 7].
- **T6, Prop 10.4:** the exponent algebra reproduces 1 − 1/a + max(r(a)/a, r(B)). The list-growth factor (1 + P/2^{k0})^{h/k0} tends to 1, but only at large h: for a = 2, B = 2 it is 1.01 at h = 400; for a = 3, B = 2 it is still 5.7·10^4 at h = 6400. The additive term is negligible against 2^h in all cases.
- **T7:** log2(1+2/h) ≤ 2·log2(e)/h = 2.885/h < 3/h holds for h = 2 … 99999.
- **T8:** nh·log²h/(nw) with w = h^{1+κ} tends to 0. It does so very slowly for κ = 0.1 (still about 111 at h = 2^32). Only the asymptotic statement is claimed.

## Confidence and limits

- Confidence that Block B holds as written: fairly high for the bookkeeping (pruning, (10.1), c*, the 7c*T^vY^{1−b} → 0 step, the weighted slot count ≤ ϵn, and the exponent algebra of Prop 10.4). All of these were re-derived and tested numerically. Confidence is moderate for the network-implementation details (alignment padding conventions, RAM-history verification, switch wiring). There I followed the construction at the level of detail the paper gives and found nothing inconsistent, but I did not write out a full gate-level network.
- This was a single pass by one AI checker. No adversarial second pass was run, because the pre-registration requires one only for an Error or Gap. No human mathematician has checked it.
- The PDF was read as text extraction (pdftotext -layout), not as rendered pages; superscripts are flattened. One glyph (t^p in (9.1)/(10.1)) was resolved by consistency, and a human should confirm it on the rendered PDF.
- Not checked, because outside the block: the §2 spectral-space facts including (2.3); Def 9.1 / Thm 9.2 (Block A); the induction (10.2) and the closing argument (Block C); the cited AKS, Batcher and RAM-verification results.
- The asymptotic thresholds ("sufficiently large h, W") are very large in practice (T4, T6, T8). This does not affect correctness.
- I did not search the web or use other people's opinions; I did not copy the earlier check's verdicts.
