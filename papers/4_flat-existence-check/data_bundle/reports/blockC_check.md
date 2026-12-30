Verdict: within Block C, the proof of Thm 10.1 holds. Its overall structure, its closing argument (p. 54) and the strong induction (10.2) (pp. 53–54) were followed step by step, and all their numerical and asymptotic claims check out; I found no Error and no Gap. The result is conditional on Prop 10.4, Lemma 10.5 (Block B), the construction in Lemma 10.3 and Lemma 8.2, none of which I checked here.

Checker: Claude (AI agent), 30 Dec 2026, working under PREREGISTRATION.md. I read the formulas from the PDF pages rendered at 150 dpi (pp. 47–54) and used the text extraction only for search. No human has checked this report.

## Step table

Notation as in the paper: n = 2^h, L(h) = log(2h), r_* = r(1), r_inf = inf_a r(a). For a = log_h w: b = −u'(a) and v = u(a) + ab.

| Step | Statement | Depends on | Verdict | Note |
|---|---|---|---|---|
| C1 | Thm 10.1 statement (p. 47) is the same as r_* = 0 in the width profile; "in particular" gap 2^h 2^{−C'√h} | Def. of r(a) (p. 49) | Holds | Size O(nwh^r) with w = h equals O(2^h h^{1+r}). C log²(2h) ≤ √h for large h. |
| C2 | r(a) is well defined, with 0 ≤ r(a) ≤ 1 | exact test O(nwh) (p. 48); port count | Holds | The defining set is non-empty (exact network: r = 1, infinite gap) and upward closed, so r' > r_* gives an estimate at r' with some constant C'. |
| C3 | Overall structure: assume r_* > 0, build an admissible u, (10.2) gives r(a) ≤ u(a), Prop 10.4 then gives r_* < r_*, so r_* = 0 | C4–C19, Prop 10.4 | Holds (conditional) | The logic is sound. It is conditional on Prop 10.4, Lemma 10.5 and Lemma 10.3 being true as stated. |
| C4 | Closing: u = r_* + e0 − b0(a−1) on [1,1+t], extended smoothly to the plateau r_*/3 with 0 ≤ −u' < 1; u(1) > r_*, u > 0, eventually constant | — | Holds | Such a C^∞ extension exists: take −u' = b0·ψ with ψ a smooth step from 1 to 0 whose integral is fixed by the drop. I built one explicitly (Test 1). |
| C5 | (t + u(1+t))/(1+t) < r_* if and only if e0 < (r_* + b0 − 1)t; and t/(1+t) + r_*/3 < r_* for small t | algebra | Holds | Clearing denominators gives the equivalence exactly. The boundary case is tested (Test 1b). Both inequalities need b0 > 1 − r_*, which is the stated choice. |
| C6 | Prop 10.4 at a = 1+t with r(1+t) ≤ u(1+t) and r_inf ≤ r(A) ≤ u(A) = r_*/3 gives RHS = max{(t+u(1+t))/(1+t), t/(1+t)+r_*/3} < r_* | Prop 10.4 (hypothesis a > 1 fixed: met) | Holds | RHS evaluated for r_* in {1, 0.5, 0.2, 0.05, 0.01}: always < r_* (Test 1). |
| C7 | (10.2) with A in the plateau gives r(a) ≤ u(a) for each fixed a in [1, A] | (10.2) | Holds | For w = ⌈h^a⌉ the exponent gap u(log_h w) − u(a) is O(h^{−a}/ln h), so h^{u(log_h w)} = (1+o(1))h^{u(a)}. Gap form n2^{−C_gap L(h)^2}, with C_gap independent of a. |
| C8 | Order of parameter choices: u → r' with r_* < r' < u(1), κ → C_gap > max(3, C'(r')) → A → ε with C_amp ε < 1/4 → p, W (Lemma 10.5) → thresholds h_1 → D_cost | — | Holds | No circularity. C_amp is absolute, so ε is fixed before W. W depends on min(v − pb) over [1+κ, A], which is positive because u > 0 and b ≥ 0. One T works for all a (Test 6). |
| C9 | Narrow base a in [1, 1+κ]: slicing into ⌈w/h⌉ padded width-h tests gives (10.2) for large h with any D_cost ≥ 1 | r' estimate; Lemma 8.2; slice/product argument (p. 49) | Holds | Size ≤ 2C'_0·nwh^{r'} + O(nw) ≤ nwh^{u(a)}, since u(a) − r' ≥ δ > 0 on [1, 1+κ]. Gap ≥ 2^h 2^{−C'L²} − 2k(h^κ+1) ≥ D_h, since C_gap > C'. |
| C10 | Base for small h: exact networks for the finitely many formats with h < h_1 and h ≤ w ≤ h^A, absorbed by enlarging D_cost; every step threshold is independent of D_cost | C9, C18, C19 | Holds | Exact networks have infinite gap. Children below h_1 are exact and can be powered directly (Lemma 10.3, "Exact X can be powered directly"). The inductive inequality is homogeneous in D_cost, so h_1 does not depend on D_cost. |
| C11 | Children: h' = Th + o(h) < h; w' = ⌈Yw⌉ > h'; if w' > h'^A, split into a bounded number of slices with exponent A − O(1/log h'), inside the plateau | Lemma 10.5 item 1 | Holds | Number of slices ≤ ⌈YT^{−A}(1+o(1))⌉ + 1, since a ≤ A. If a' drops below 1+κ, the hypothesis is still (10.2) at h' < h, covered by C9/C10. |
| C12 | Lemma 10.3 hypotheses for each child batch: w' ≥ h'; D_{h'} ≥ 4k(log h' + 3); log s ≤ h = O(h') (C' = 2 works); h' large; exposed data | Lemma 10.3 | Holds | All met. s = number of modules = ⌈6c_* n/K⌉, an integer ≥ 1. |
| C13 | Batch gap: sD_{h'}/(2h') ≥ 3c_*·n·2^{−C_gap L(h')²}/h' = ω(D_h), using L(h)² − L(h')² ≥ (2 − o(1)) log h | C12 | Holds | L(h) − L(h') = −log T + o(1) ≥ 1 − o(1), and L(h) + L(h') = 2 log h + O(1). The ratio grows like h^{2C_gap(1−o(1))}/h'. C_gap > 1/2 would already suffice; > 3 is a wide margin. Uniform in a (Test 3). |
| C14 | Control calls Tag(H,H), with H = h + O(log h) ≥ h, use the r' estimate; their gap is ω(D_h); size O(n·polylog h·h^{1+r'}) | r' estimate; Lemma 10.5 item 2 | Holds | 2^H ≥ 2^h and L(H)² − L(h)² = o(1), so the ratio is ≥ 2^{(C_gap − C')L(h)² − o(1)} (Test 4). These calls are longer than h, so they correctly come from the r' estimate, not the induction. |
| C15 | Combination: pruned gap Ω(nw); each amplified batch counts as one product gate; Lemma 8.2 charges 2k per type and slice and per control call; bounded count, so final gap ≥ D_h | Lemma 8.2; pruning (p. 51) | Holds (conditional) | min(Ω(nw), ω(D_h), ω(D_h)) − O(1) ≥ D_h. Treating f^{⊗s} as one data tensor is a regrouping of a multilinear contraction. Lemma 8.2 is stated for arbitrary data tensors, and the new catalyst pairs (s copies of X) are kept open. This grouping is essential: ungrouped, min D_i would be D_{h'}, which is far below D_h. |
| C16 | Per-slot ratio C_amp·w'(h')^{u(log_{h'} w')}/(w h^{u(a)}) = (1+o(1))·C_amp·T^v·Y^{1−b}, uniformly | u smooth (u'' bounded on the compact interval) | Holds | Re-derived: a' − a = (log Y − a log T + o(1))/log h. The exponent difference is v log T − b log Y + o(1). Exact evaluation at log2 h up to 3000 converges to the formula (Test 2). |
| C17 | Split case: the plateau exponent is constant and the slice widths sum to w', so the allowance is unchanged | C11, C16 | Holds | Here a' > A and a ≥ A − O(1/log h); both lie in the plateau, where b = 0. Same formula. |
| C18 | Shorter-call work ≤ C_amp·D_cost·(1+o(1))·Σ S_{T,Y} T^v Y^{1−b}·w h^{u(a)} ≤ (1/4)(1+o(1))·D_cost·nwh^{u(a)} ≤ half the allowance | Lemma 10.5 (Σ ≤ εn); Lemma 10.3 size C_amp·s·S | Holds | s·2^{h'} = S_{T,Y}. The toy recursion confirms the per-level factor C_amp·7c_*·T^v·Y^{1−b} = 154·C_amp·T^{v−pb} ≤ 2^{−2.7} < 1/4 for admissible W (Test 8). |
| C19 | Remaining work nw·polylog h + nh^{1+r'}·polylog h = o(nwh^{u(a)}) | 0 ≤ −u' < 1 | Holds | a + u(a) is non-decreasing, so a + u(a) ≥ 1 + u(1) > 1 + r' strictly, and min u > 0 (Test 7). This also covers tag copying for slices, O(nh). |
| N1 | Proof of Prop 10.4 | — | Not checked | Block B (another checker). |
| N2 | Proof of Lemma 10.5 (including (10.1), c_* = 22T^{−p} and the module layout) | — | Not checked | Block B. Only its use was checked (C8, C11, C18). |
| N3 | Lemma 10.3: size construction (switchable modules, compaction, RAM-trace control) | Lemma 10.2 | Not checked | Outside Block C. Its hypotheses (C12) and the arithmetic of its gap discount (Test 5) were checked. |
| N4 | Lemma 8.2, the definition of gap/approximation (Section 8), the pruning (p. 51) and Thm 9.2 | — | Not checked | Outside Block C (Thm 9.2 is Block A). Used as stated. |

Counts: Holds 19 (C1–C19; C3 and C15 hold conditionally on the dependencies named), Gap 0, Error 0, Not checked 4 (N1–N4).

## Candidate errors and gaps

I report none. These are the candidates I examined and repaired from the paper:

1. **Is the narrow-width base covered at the start of the induction?** (p. 53, para. 1.) Yes. It is not proved by the induction: it comes directly from the r' estimate, by slicing. It holds for all h ≥ h_2 with any D_cost ≥ 1; smaller h are covered by exact networks. Severity: none.
2. **Does the gap degrade along the induction?** (p. 53 display.) No. Amplification multiplies the child gap by s ≈ n/2^{h'}, which restores the factor n. The remaining loss, a factor 1/h', is beaten by 2^{C_gap(L(h)² − L(h')²)} ≥ h^{2C_gap(1−o(1))}. Uniform in a and on the fixed menu. Severity: none.
3. **Would the Lemma 8.2 charge be fatal if each call were substituted separately?** (p. 53, last lines of the gap paragraph.) Separately, min D_i = D_{h'} would be ≪ D_h. The paper groups each batch as one product gate, and Lemma 8.2 as stated allows any data tensor. This is legitimate, and the same device appears in Prop 10.4. Severity: none, conditional on Lemma 8.2 (N4).
4. **Do the control calls (address length > h) break strong induction?** No. They use the r' estimate from the definition of r_*, not the induction hypothesis, and 2^H ≥ 2^h keeps their gap ω(D_h). Severity: none.
5. **Children near a = 1+κ with a' < 1+κ, and children with a' > A.** Both are covered: the first by (10.2) at h' < h (narrow base), the second by splitting into a bounded number of plateau slices with the same allowance. Severity: none.
6. **Smoothness of u.** The induction needs u'' bounded on the compact range for the Taylor step. The closing's "extend it smoothly" can be done in C^∞ while keeping 0 ≤ −u' < 1 (constructed explicitly in Test 1). Severity: none; the paper leaves it implicit.
7. **Do the thresholds depend on D_cost?** No. Both the shorter-call and remaining-work inequalities are homogeneous or uniform in D_cost ≥ 1 (p. 54). Severity: none.

Minor presentation points (not Gaps): the paper writes the denominator of log_{h'} w' − a as log h instead of log h'; the difference is O(1/log² h) and immaterial. "Width exponent A + o(1)" for slices is really A − O(1/log h'); also immaterial.

## Numerical tests

Scripts (run with `python -I`):
- scripts/blockC_tests.py
- scripts/blockC_toy_induction.py

**Test 1 (closing, p. 54).** For r_* in {1.0, 0.5, 0.2, 0.05, 0.01}, with b0 = 1 − r_*/2, t = min(0.1, r_*/4) and e0 = ½(r_* + b0 − 1)t, I built u explicitly (linear piece plus a C^∞ smooth-step transition to the exact plateau r_*/3).
- In every case: u(1) > r_*; 0 ≤ −u' < 1 on a 4000-point grid; u > 0; a + u(a) non-decreasing; (t + u(1+t))/(1+t) < r_*; t/(1+t) + r_*/3 < r_*.
- Prop 10.4 RHS = 0.97727, 0.48864, 0.19762, 0.04985, 0.00999, each < r_*.

**Test 1b.** r_* = 0.3, b0 = 0.9, t = 0.05. The inequality (t + u(1+t))/(1+t) < r_* holds at e0/crit = 0.5 and 0.999, and fails at exactly 1.000 and 1.001. So the stated condition e0 < (r_* + b0 − 1)t is sharp.

**Test 2 (per-slot ratio).** T = 2^{−6}, Y = T^{1.1}, a in {1.05, 1.1, 1.3, 1.6, 2.5}, log2 h = 20…3000. log2(exact ratio) − log2(T^v Y^{1−b}) → 0. Largest value: +0.0615 at a = 1.3 (the curved part of u) when log2 h = 20, falling to +0.0000 by log2 h = 1000. All other a: |difference| < 10^{−4}.

**Test 3 (gap comparison).**
- T = 1/2: (L(h)² − L(h')²)/log h = 2.100, 2.050, 2.025, 2.013, 2.005, 2.001 for log2 h = 10…1000, consistent with (2 − o(1)) log h.
- T = 2^{−6}: ≈ 12 (= 2W).
- log2(batch gap / D_h) grows without bound: e.g. 61 → 5031 (T = 1/2, C_gap = 3.01). It still grows at C_gap = 0.51 (8.9 → 28.7).

**Test 4 (control calls).** H = h + 3 log h, C' = 2, C_gap = 3.01: log2(control gap / D_h) = 37, 150, 505, 1818 for h = 2^5, 2^10, 2^20, 2^40.

**Test 5 (Lemma 10.3 discount).** Over k in {1,2,5,20}, h = 2^1…2^32 and c ≤ 2k, with D = 4k(log h + 3): z ≤ 1/h, log(1+z+1/h) < 3/h, and the exact discount ≥ sD/(2h) in every case. Minimum ratio 1.138.

**Test 6 (parameter chain, Lemma 10.5 constants).**
- r_* = 0.5: κ = 0.0042, A = 2.64, min(v − b) = 0.1667. For p in {1.5, 1.1, 1.01}, a W exists with 154·T^{v−pb} ≤ ε < 1/(4C_amp): e.g. W = 80 for C_amp = 10, W = 120 for C_amp = 1000.
- r_* = 0.1: p = 1.5 is not admissible (min(v − pb) = −0.374), which confirms that p must be close to 1. p = 1.01 works with W = 400 (C_amp = 10) or W = 600 (C_amp = 1000).

**Test 7.** min_a (a + u(a)) − (1 + r') = 0.00625 > 0.

**Test 8 (toy size recursion; a model, not the paper's network).** Per-slot cost c = C_amp·7c_*·c(child) + K·w·log³h + K·h^{1+r'}·log³h, with the narrow base K·w·h^{r'} and exact w·h below log2 h = 3W.
- Admissible parameters (r_* = 0.5, p = 1.1, W = 80, C_amp = 10): the per-level factor is ≤ 2^{−2.74} < 1/4. max log2(c/(w h^{u(a)})) above the threshold = 180.6, below the base constant log2 D_cost = 199.2. Likewise W = 120, C_amp = 1000: 272.2 < 299.2. The induction closes with D_cost set by the base.
- Inadmissible W = 20: factor 2^{+7.26}. The ratio grows without bound (459 at log2 h = 1195, against a base of 49). This shows the condition C_amp ε < 1/4 with W large is what makes the induction close, as the paper says.

## Confidence and limits

- High confidence that the closing argument and the arithmetic and asymptotics of (10.2) are correct as written: re-derived by hand and checked numerically.
- Moderate overall confidence in Thm 10.1, because it rests on unchecked components: Prop 10.4 and Lemma 10.5 (Block B); the construction in Lemma 10.3; Lemma 8.2, including the product-gate grouping; the pruning bound Ω(nw) and (10.1); and Thm 9.2 (Block A). An error in any of these would carry into Thm 10.1. This report does not cover them.
- I checked uses, not proofs: the hypotheses of Lemmas 10.3 and 10.5 are met, and the parameters (T, p, v, b, Y, C_gap, C_amp, ε, κ, A, h' versus h, D_cost) can be chosen consistently in the order given in C8.
- The toy recursion models only the size bookkeeping. It does not model the tensor-network constructions.
- No web sources were consulted. The earlier check (Geom_I_II_check.md) was read only to see which items it had flagged; its verdicts were not reused. Under the pre-registration, a human mathematician has to confirm this before anyone relies on it.
