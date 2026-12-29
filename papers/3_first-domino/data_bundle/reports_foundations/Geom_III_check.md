**Verdict: in Part III of [Geom] (pp. 54–83) I found no definite mathematical error at the level I could follow. The contradiction is logically coherent, and every numerical inequality I could test holds. But Part III is only as strong as its imports: Theorem 4.3 (CAT(0), Part I), cube exclusion (§7), Lemma 8.2 and Theorem 10.1 (Part II). Its four longest constructions are also written at sketch level (§§13.6, 14, 16.2, 16.3). So Theorem 1.1 is not confirmed by this check. Part III simply does not refute it.**

Source: OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", 24 Nov 2026, 86 pp. (`root379.pdf`). Page offset: printed page p = PDF index p−1. Checked 29 Dec 2026. The numerical tests are in `<scratch>\geomtests\` (t1–t4.py). That folder is scratch space and may be cleared.

---

## 1. How Part III completes the proof of Theorem 1.1: stop (no further work needed on the logic)

**Estimated outcome:** this confirms that the argument's logic holds together. It is not a discovery.

**Evidence.**

*What is assumed for the contradiction (p. 30, p. 77).* Theorem 1.1 needs Theorem 1.2: spectral flats exist in every finite dimension. Lemma 7.1 (field transfer) reduces a failure of Theorem 1.2 to a finite prime field F with a **largest** spectral-flat dimension k ≥ 1. §7 converts this into **cube exclusion**: the corner distance matrix of the unit (k+1)-cube is at positive max-norm distance from every distance matrix realisable, up to scale, in a complete CAT(0) spectral space over F. Part III derives a contradiction from that.

*The chain, with pages.*

1. **Ports (§11, pp. 54–58).** Cube exclusion gives a uniform strict gain on a Grassmannian (Lemma 11.3): B_m ≤ (m−η)B_1. Here B_r is the mean squared distance between images of m-subspaces of F₂^{2m} whose sum has dimension m+r. Equality would force an isometric Q_ℓ = {0,1}^{k+1}, which is excluded. The gain is turned into sparse matrices on D^{m^j} vertices whose Poincaré constant grows only like α^j, with α = (m−η)(1+ε) < m. A replacement-product step then gives bounded-degree regular graphs with V(x) ≤ γ E_G(x) **uniformly over all CAT(0) spectral spaces over F** (Prop. 11.2).
2. **Fixed wire identities (§12, pp. 58–62).** Theorem 12.1 uses Strassen duality (Lemma 2.2). If every spectral point satisfies the squared-distance comparison (12.1), Σ p_e d_e² ≤ H Σ q_e d_e², then for every H′ > H there is an exact ordinary-sum identity W_D(b) = Σ_α (⊗_v L_{v,α}) W_S(c_α) with ‖c_α‖_q² ≤ H′‖b‖_p² + O(1) (12.2). Lemma 12.2 proves such a comparison with H = 31/16 < 2 for a six-party motif, in any CAT(0) space (12.3).
3. **Compression (§13, pp. 62–70).** On a lane-structured wire network, the six-party identity, combined with choosing the cheaper of two layouts, gives L_new ≤ ρL + O(P²) with ρ = H′/(2(1−δ₀)) < 1 (13.3). The port graphs restore bounded degree at a cost factor C* = d₀ + 2H′ that does not depend on the intermediate degree (13.4). Iterating gives (13.2): Σ_final b_e ≤ 2^{−T}(√L₀ + O(P₀)). Every term of the exact expansion therefore has exponentially few wire bits.
4. **Exact descent (§14, pp. 70–74).** d copies of a trivalent network G of size m are realised exactly by a network of size O(d(m/h^a + e·polylog h)) that uses Tag(h,h) gates (Prop. 14.1), with sorting supplied by Leighton column-sort (Lemma 14.2).
5. **Amortised simulation (§15, pp. 74–77).** Replace each Tag gate by the Part II approximation (Theorem 10.1, size O(2^h h^{1+r}), gap 2^{h−C√h}). Bound the error with Lemma 8.2. Reuse catalyst wires along grid lines (Lemmas 15.2 and 15.3). Iterating L times gives Theorem 15.1: q ticks of size V are approximated by a network of size qV/w^A with price gap V^{1−o(1)}.
6. **Diagonal (§16, pp. 77–84).** The construction has these steps:
   - Build an exact grid tensor Z(a). It consists of g^k cells, each holding q universal weighted-RAM "ticks", wired by E external rail pairs whose ends sit at foci ±R e_j.
   - Build Ẑ(a) from Z(a) by putting the approximation X in every cell.
   - Lemma 15.2 then gives, at the foci of any spectral k-flat, the bound (16.1):
     H(Z(a) − Ẑ(a)) ≤ 2RE − D + O_k(Eg²/R) + 2kR(ℓ + g^k) < 2RE = H(I).
   - X is smaller, so its whole contraction (the evaluator for an entry of Ẑ(a)) fits inside the exact ticks' time budget. This holds because A > c₀ + c₁ + c₂, so the per-tick work is V·w^{c₀+c₁+c₂−A}·(1/m)·m = o(m) (p. 82).
   - Lemma 16.1 splits the evaluator's RAM trace into per-tick factors joined by a short shared string t, of length 2^{−s}U·w^{O(1)} = o(ℓ).
   - The controller a uses one selector to transmit the identity I. Every other selector (h, t) runs one term of the evaluator's expansion.
   - Summing over the selectors gives **Z(a) = Ẑ(a) + I** exactly over F (p. 83). Then H(Z(a) − Ẑ(a)) = H(I) = 2RE, which contradicts the strict inequality (16.1).
   - Hence flats exist in every dimension over each finite field. Lemma 7.1 extends this to every field, Theorem 6.1 builds the Hilbert-space price system, and Theorem 5.3 gives the mean-width formula. This completes Theorem 1.1 (p. 84).

*Why the diagonal is not circular.* The tick network and X are fixed before a, and the evaluator takes a as data. The controller reads a from its own input (p. 83), so no recursion theorem is needed. Both Z(a) and Ẑ(a) sum over the same ≤ 2^ℓ selectors, and that is exactly what the cℓ term in (15.1) pays for. I followed this logic and it holds.

**Best case of going further:** none from Part III alone. What remains open lives in Parts I and II and in the sketched constructions.

---

## 2. Item-by-item status (Part III, pp. 54–84): stop

**Estimated outcome:** 12 items checked, 12 checked with gap, 1 not checked. No definite errors. One minor parameter-choice gap is fixable.

| # | Item (page) | One-sentence content | Depends on | Status |
|---|---|---|---|---|
| 1 | Def. 11.1 "ports" (p. 54) + loopless/power-of-two conversion (pp. 54–55) | A field has ports if bounded-degree regular graphs satisfy V(x) ≤ γE_G(x) uniformly for all assignments into spectral spaces; duplication and doubling make them loopless with power-of-two order and degree. | Lemma 2.3, Thm 4.3 | **Checked with gap.** The definition and the connectedness remark are fine. The duplication argument ("probability ≤ 2/M", the doubling step) is only sketched, but it is standard and plausible. |
| 2 | Prop. 11.2 (p. 55) | A largest flat dimension implies ports. | Lemma 11.3, items 4–6, §7, Thm 4.3 | **Checked with gap.** All arithmetic in the three steps follows. Correctness depends on §7 and Thm 4.3 (outside my range). Note: it is known (Kondo 2012; Mendel–Naor 2015, from memory, not re-verified) that some Hadamard spaces admit no bounded-degree expanders. So the cube-exclusion hypothesis is genuinely needed here, as the paper uses it. |
| 3 | Lemma 11.3 (pp. 55–56) | Uniform strict gap B_m ≤ (m−η)B_1 on Gr(m, F₂^{2m}). | (4.5), Lemma 4.4, §2.3 ultralimits, §7 | **Checked with gap.** Verified: B_{r+s} ≤ B_r + B_s from (4.5), via the quadrilateral K+R_i+S_j with diagonals of type r+s and sides of types r and s; GL(W)-transitivity; the equality case forcing B_r = r; the realisation of Q_ℓ with Hamming squared distances (needs ℓ < m and m+ℓ ≤ 2m, both true). **Gap:** the "column-move connectivity" argument (p. 56, ll. 12–24) that all pairs of a given sum dimension have equal image distance is compressed into one paragraph. I believe it, but I did not reconstruct every move. η is non-effective (compactness), which is acceptable. Numerical sanity check: random Euclidean maps of Gr(2, F₂⁴) (35 subspaces) gave max B₂/B₁ = 1.26 ≤ 2. |
| 4 | §11.1.2 sparse matrices (pp. 56–57) | Matrices on D^{m^j} vertices with support C_jD and bound C′α^j. | Lemma 11.3 | **Checked.** E d(x_a,x_b)² ≤ (1+ε)γE_{G_UV} + (1+1/ε)E_{P_π} (Young's inequality with fibre-uniformity); combined bound αγ + (m−η)(1+1/ε); geometric growth; rounding to a regular multigraph costs a factor ≤ 2 (row sum ≤ h/2 + C_jD ≤ h). |
| 5 | §11.1.3 lazy-walk estimate (pp. 57–58) | For A = (I+G)/2 and S = t⁻¹Σ_{h≤t}A^h, the bound for S is ≤ max{12, 48γ/t}. | Barycentres in CAT(0) | **Checked**, including the backward barycentre telescoping E_{A^h} ≥ D_h + Σ_{g<h}E_g, the choice of g < t/2, E_G(x^g) ≤ 4E_g, and the use of max (not sum): it is correct because the bound D_g + (t/2)E_g ≤ 2E_S is joint. Euclidean test (cycles n = 16, 64; random 3-regular, n = 40): Poincaré constant of S always below the claimed bound (e.g. 17.7 vs 315; 1.83 vs 15.9). |
| 6 | §11.1.3 amplification (p. 58) | Clouds of Q ports carrying H, matched by an involution that realises S, keep a uniformly bounded Poincaré constant at fixed degree b. | items 4, 5 | **Checked.** V₀ ≤ βE_in; E_S(y) ≤ 3(2V₀ + E_match); V(x) ≤ 3(2V₀ + V(y)); new bound C₁β(1 + C₀(1+γ/t)); C₁C₀β/t = O((α/m)^j) < 1/2; t(2b)^t divides Q = D^{4t}. Minor: the symbols h and b are reused with different meanings (degree vs. walk length). Matching fixed points create loops, which item 1 removes. |
| 7 | Thm. 12.1 and (12.1)/(12.2) (pp. 59–60) | Squared-distance comparison for all spectral points gives an exact sum identity with supply energy ≤ H′·demand + O(1). | Lemma 2.2 (Strassen), compactness of spectrum | **Checked with gap.** The mathematics is fully followed: weighted Cauchy–Schwarz, positivity of the supply norm (spanning-tree argument), finite W by compactness, strict comparison giving K_z·Y^{⊗h} ≥ W_D(hBz), the selector/payload grouping (connected supply graph ⇒ a global sequence), and ‖c‖_q ≤ uhB(R + s‖1‖_q/(hB)). **Gap:** the bit-complexity claims (poly(log M) admission, O((M+2)² polylog) entry evaluation) were not checked in detail. |
| 8 | Lemma 12.2 and (12.3) (pp. 61–62) | (1/3)AB² + CD² ≤ (31/16)Σ q_e d_e² on the six-party motif. | (4.4), (4.3), Thm 4.3 | **Checked**, every step: coefficients 1/2, 1/4, 5/6, 1; (4.4) at s = 1/3; the midpoint inequality at O; UV ≤ MN/3; Cauchy–Schwarz with 25/27; group totals 31/12 → 4/3 = 1+r. **Numerics:** worst ratio LHS/RHS over 80k random Euclidean configurations 0.994; optimised 1.0000000 (the inequality is **sharp** in Euclidean space, so 31/16 has no slack in this proof, but < 2 is all that is needed). Cut metrics 0.571; quantum-functional star metrics 0.885; random tree metrics 0.997. No violation. |
| 9 | (13.1) local identity form (p. 63) | Expansion format: sum over term lists and new-arc strings of products of local kernels. | — | **Checked** (definition and format). |
| 10 | Thm. 13.1 and (13.2) (p. 63) | T compression blocks give an exact expansion with Σ b_e ≤ 2^{−T}(√L₀ + O(P₀)) and kernel sizes ≤ C₂^T(W₀+1). | items 11–14 | **Checked with gap.** The energy bound is checked (see item 14). The kernel-size and occurrence-count bounds are argued in one paragraph (p. 68). They are plausible but I did not trace them. |
| 11 | Lemma 13.2 packing (pp. 63–65) | Thick positions pack K = 2^{2d+1}d to one; each bundle gets Q = 3K/4 CD demands; A, B, D* have distinct bases and each role occurs dQ times. | greedy colouring | **Checked with gap.** Verified: K/4 per endpoint type (exact, because colour bits are distinct free coordinates); per bundle d·K/(2d) + d·K/(4d) = 3K/4; thick D* count dK/2; tag-offset bound J > 2d((d+1)+(d+1)²); rQ = K/4, so mass is conserved. **Gap:** the layout-2 count of thin D* roles (p. 65, ll. 1–5) is terse. |
| 12 | Energy step (13.3) (pp. 65–66) | L_new ≤ ρL + O(P²), ρ = H′/(2(1−δ₀)) < 1. | Thm 12.1, Lemma 12.2, item 11 | **Checked.** Rounding cost ≤ Q/(4rp) per bundle; O(1/p)·O(P) additive; the cheaper layout keeps ≤ ½; regularisation with m_e = ⌊pq_e/p′⌋ gives in-count = out-count = dQΣm_e ≤ d′ (each role occurs dQ times; each surviving type has one source role and one target role); loss 1/(1−δ₀). |
| 13 | Degree restoring (13.4) (p. 67) | L_new ≤ C*L + O_D(P²), C* = d₀ + 2H′, independent of D. | Prop 11.2, Thm 12.1 | **Checked.** External: (Σb_j)²/p′ ≤ d₀Σb_j²/p. Internal demand = 2 × all ordered port pairs, energy 2L; Poincaré gives 2pΣd² ≤ 2γ_H(d₀/d_H)Σp′d²; H′ = 2γ_H d₀/d_H + 1. Degree: 1 + d_H ≤ d₀. |
| 14 | Proof of Thm. 13.1 (p. 68) | L_{i+1} ≤ ¼L_i + cP_i² iterates to (13.2). | items 12, 13 | **Checked**, including L_T ≤ 4^{−T}(L₀ + 4cP₀²Σ(4/κ₀²)^i), κ₀ > 2, and Σb_e ≤ √L (since Σp = 1). |
| 15 | Lemma 13.3 descriptors (pp. 68–70) | A nondeterministic RAM builds all compression records in O(P polylog n) steps, with successful paths in bijection with term sequences. | Thm 13.1 | **Not checked.** Implementation sketch (three scans per substep); a line-by-line check would need a reference implementation. |
| 16 | Prop. 14.1 (p. 71) and its proof (pp. 72–74) | G^{⊗d} has an exact network of size O(d(m/h^a + e·polylog h)) with Tag(h,h) gates. | Thm 13.1, Lemma 13.3, Lemma 14.2, Lemma 10.3, §10 sort-by-Tag | **Checked with gap.** Parameters verified: s = ⌈2a log h⌉ ⇒ total width O(dm/h^{2a}); √L₀ = O(PB); Ph^{.1}, (P/R)h^{1.1} = O(S*) when a < 0.2; record length O(h^{.6}) < h/2; table ≤ √N entries; scatter O(S* + Nh) = O(S*) since R ≥ h⁴. (The construction gives d = h^{O(1)}, which is stronger than the stated log₂d = O((log h)²), so this is consistent.) **Gap:** the encoding (hosts, streams, bins, pattern selection, unique witnesses) is described at sketch level. I could not verify that every accepting configuration has exactly one witness. |
| 17 | Lemma 14.2 column-sort lifting (p. 71) | Sorts of length l from layers of length-b sorts, with C·u^C layers and C(l/b)u^C sorts. | 0–1 principle | **Checked.** The ≤ k² window argument and the four-pass correctness were simulated on 1,200 random inputs (k,b′) ∈ {(2,8), (4,32), (8,128), (16,512)}: 0 failures. Log-growth ratio ⌊(5/4)l⌋/l ≥ 8/7 for l ≥ 4 confirmed. |
| 18 | Thm. 15.1 (p. 74) and proof (pp. 76–77) | Ticks of size V with few pins are approximated at size qV/w^A per q copies, with gap V^{1−o(1)}. | Prop 14.1, **Thm 10.1, Lemma 8.2 (Part II)**, Lemma 15.3 | **Checked with gap.** Exponents verified: a − r = 3a/4 > b = a/2; A′ − r > bL; Tag calls V^{o(1)} (each has 3Nh incidences); gap loss V^{o(1)} per Lemma 8.2 application; catalysts per tick ≤ V/g after reuse; q_{i+1} = g^k d q_i ≤ V^{o(1)}. The validity of Thm 10.1 and Lemma 8.2 is not in my range. |
| 19 | Lemma 15.2 lens estimate and (15.1) (p. 75) | The error of the grid substitution has price ≤ 2RE − D + O_k(Eg²/R) + 2kR(ℓ + g^k). | (8.1), (2.1), (2.3), (2.2) | **Checked.** Rail longitudinal telescoping to 2R, end-link excess ≤ ‖u‖²/(2a) with a ≥ R/2 (needs R ≥ 6g+2, and R ≥ 8g is given), ‖u‖² ≤ 9(k−1)g², c ≤ 2kR via the star. Tested numerically for k = 1, 2, 3 and g = 1, 3, 7 (bound never exceeded). The exact algebra of (15.1) was confirmed numerically. |
| 20 | Lemma 15.3 grid reuse (p. 76) | Splicing g^k copies along lines keeps gap V^{1−o(1)} with g^{k−1}B external pairs. | Lemma 15.2, rescaling | **Checked** (B/D = V^{o(1)} so that R = V^{o(1)} exists; rescaling by R keeps unit frames induced by a k-flat; gap D/(2R)). |
| 21 | §16.1 parameter choices (pp. 78–79) | Choice of m, P, B, g, R, ℓ, U meeting the pin and time budgets. | Thm 15.1 | **Checked with gap.** **Minor issue (p. 78):** "Pw^c = o(V) for every fixed c" does not follow from the example P = ⌊D*/(Q²√w)⌋ unless D* ≤ V·w^{−ω(1)}. It does hold, because the gap is ≤ N·2^{−C√h} ≤ V·2^{−C√w}, and D* may always be taken smaller. This is a presentation gap, not an error. All other relations (QP = o(D*), Eg²/R = o(D), Rℓ = o(D), Rg^k = o(D), lines carrying B…3B pairs) check. |
| 22 | (16.1) (p. 79) | H(Z(a) − Ẑ(a)) < 2RE = H(I). | Lemma 15.2 | **Checked** (given the lemma and item 21's choices). |
| 23 | Lemma 16.1 paired-input distribution (pp. 80–82) | The RAM trace of time U splits as Σ_h Σ_t Π_j f_{h,j}(u\|J_{h,j}, t) with \|t\| ≤ 2^{−s}U w^{O(1)}, factors ≤ V^{0.6}, total work ≤ U w^{c₂}. | Thm 13.1, Lemma 13.3, BSCGTV memory checking, Batcher | **Checked with gap.** Counts verified (P₀ ≤ (U/S)w^{O(1)}, W₀ ≤ S w^{O(1)}, √L₀ ≤ d₀P₀W₀, per-factor V^{1/2+o(1)} since C^s = V^{o(1)} for s = o(w)). The trace-to-lane-network embedding (cursor cycles, XOR offsets) is sketch level. |
| 24 | §16.3 programming the contradiction (pp. 82–83) | The controller distributes the evaluator over ticks so that Z(a) = Ẑ(a) + I. | Lemma 16.1, item 21 | **Checked with gap.** Verified: A > c₀+c₁+c₂ gives o(1) relative load; the b = 2^{1/20} interval grouping gives line loads in [(2/b − o(1))B, (2b + o(1))B] ⊂ [B, 3B]; ≥ B untouched passages per cell; tick pins o(P); controller time o(g^kB). The logical structure (identity selector plus simulation selectors, rails forcing the touched bits) is sound. **Gap:** tick-level setup and interval-list handling are sketched. |
| 25 | Completion of Thm 1.1 (p. 84) | Unbounded flats ⇒ Thm 6.1 ⇒ Thm 5.3 ⇒ the mean-width formula. | Lemma 7.1, Thm 6.1, Thm 5.3 | **Checked with gap** (bookkeeping is correct; the imported theorems are outside my range). |

**Best case of going further:** further line-by-line work on Part III could at most turn the sketch-level items (15, 16, 23, 24) into full proofs. That would take weeks of expert work and gives a confirmation only.

---

## 3. Imported results and the reference list (pp. 84–86): stop

**Estimated outcome:** Part III's logical imports are internal to the paper or standard literature. The OpenAI and Anthropic preprints in the bibliography are not load-bearing in Part III.

**Evidence.**
- **Internal imports that carry Part III:**
  - Thm 4.3: every spectral wire metric embeds in a CAT(0) space. Used by Lemma 11.3, Lemma 12.2 and Prop. 11.2.
  - §7 cube exclusion (with the "flat rectangle theorem").
  - Lemma 2.2: Strassen strict comparison, proved in-paper on p. 10.
  - (2.1)–(2.3).
  - Lemma 8.2 (substitution) and (8.1).
  - Thm 10.1 (Tag approximation) and Lemma 10.3.
  - Lemma 7.1, Thm 5.3 and Thm 6.1.

  **Thm 10.1 and Thm 4.3 are the two places where the whole result can fail.**
- **Standard external results used:**
  - Strassen [36–38].
  - Batcher [3]: bitonic sort.
  - Leighton [18]: column-sort, re-proved in Lemma 14.2.
  - Ben-Sasson et al. [5]: sorting-based RAM memory checking.
  - Reingold–Vadhan–Wigderson [31]: the replacement product, used as a template; the paper gives its own estimate.
  - Mendel–Naor [20–22]: cited for context. The paper proves its own one-map lazy-walk bound (p. 57).
- **OpenAI preprints cited:**
  - [23] "The Exponential Time Hypothesis is False" (25 Oct 2026), App. D. Cited only as a "related packing / wire compression" method (pp. 5, 61). Not used logically.
  - [24] "An Upper Bound of 9/4 for the Matrix Multiplication Exponent" (2 Oct 2026). Cited as related to Prop. 5.2's copying argument (pp. 3, 23). Not used logically.
  - [25]–[30] (all 24 Nov 2026): logarithmic exponent of finite Fourier transforms; Valiant's hierarchy separation; ω = 9/4; circuit lower bounds for Hamiltonian cycle and the permanent; exponential sunflower bound; integer multiplication on tapes. These are **consumers** of this paper, cited in the Introduction only.
- **Other unrefereed preprints:**
  - [12] Claude (Anthropic), "A 2^{o(n)} time algorithm for 3-SAT", Hexagon preprint 2610.00577.
  - [17] Khoruzhii, "Crossing decomposition…", Lemmata, Nov 2026.

  Both are cited as the origin of the crossing construction behind Thm 4.1 (Part I). Thm 4.1 has its own proof in the paper (p. 17), so it is not imported, but its ideas come from these sources.
- **Consequence for the RH paper that cites [Geom]:** [Geom, Prop 5.2] and the CAT(0) extension are in Part I. Prop 5.2 is stated on any spectral space, so it may not need Part III. But Theorem 1.1, the existence of the Euclidean price H on Hilbert space, **does** need the whole Part II/III contradiction. If the RH paper uses H on a Hilbert space, it inherits every dependency listed above.

**Best case of going further:** checking Part II's Theorem 10.1 and Theorem 9.2 is where an error, if one exists, is most likely. That is assigned elsewhere (parallel checks), so this is a stop for this agent.

---

## 4. Plain-language account

**What the paper wants.** Tensors are multi-index arrays. Strassen's "asymptotic spectrum" consists of the ways of measuring tensors that multiply under tensor products, add under direct sums, and cannot grow under local linear maps. The paper places the indices of a tensor at points in space. It claims that some such measurement makes a simple "wire" (two indices sharing one bit) cost exactly the straight-line distance between its ends, in every dimension at once. That is Theorem 1.1. If it holds, it also gives exact costs for bits shared among several points (half the perimeter of a triangle, for example), and the companion papers build lower bounds on that.

**How Part III fits.** Parts I and II show that if such a Euclidean geometry stopped at some largest dimension k, the space of measurements would have two odd properties:
1. It could never contain anything close to a (k+1)-dimensional cube.
2. Tensors that route data (the "tagged permutation" gates) could be imitated cheaply, up to an error that is measurably cheaper than a set of "borrowed wires".

Part III shows that these two properties together are impossible. It does so in four moves.

1. **Expanders from the missing cube (§11).** Without the cube, the space behaves like a negatively curved space with no room for high-dimensional flat pieces. In such spaces one can build sparse graphs (expanders) whose short edges control all long distances, for every placement at once.
2. **Rewriting wire networks (§§12–13).** A tensor-theory duality (Strassen's) turns every inequality between squared distances into an exact algebraic identity: a bundle of wires equals a sum of other wire patterns that are cheaper in total. A small six-point gadget saves just under half of the "wire energy" at each step (its constant, 31/16 out of 2, is exactly tight in flat space; I checked this numerically). The expanders then repair the vertex degrees. Repeating this shrinks the bits that need to cross between vertices exponentially.
3. **Computing faster (§§14–15).** With that compression and the cheap imitation of routing gates, any computation could be re-implemented, per copy, at a size smaller by any fixed power of log. The errors stay "cheap", and borrowed wires are reused along grid lines so that they do not pile up.
4. **The diagonal trick (§16).** Set up a big grid of copies of a universal computer. Let Ẑ be the cheap imitation and Z the exact version. The imitation error Z − Ẑ is provably cheaper than the borrowed wires I. But because the imitation is so much smaller, the exact computers have time to compute the imitation's own output, and also to pass the borrowed wires through unchanged. With the right program, Z equals exactly Ẑ + I. Then Z − Ẑ = I, which costs the full price, a contradiction. The idea is close to Ryan Williams's "faster algorithms imply lower bounds" diagonalisation, which the paper cites.

**What I could and could not confirm.**
- *Confirmed:* the overall logic, which is not circular; all the numerical inequalities I could isolate (six-point inequality, random-walk averaging bound, Grassmannian average, rail geometry, sorting network, exponent bookkeeping); and the energy-shrinking recursion.
- *Not confirmed:* the four sketch-level constructions (record building, the Tag-gate network, splitting a RAM trace, programming the ticks), and everything Part III borrows from Parts I and II, above all Theorem 10.1 (cheap imitation of routing gates) and Theorem 4.3 (curvature).
- **Since the whole argument is a proof by contradiction, an error anywhere in Parts II or III would leave Theorem 1.1 unproved.** No surviving example lets us sanity-test the hypothetical world it rules out.

**Overstatement note.** This check is not evidence that Theorem 1.1, or any OpenAI result that depends on it, is correct. It only reports that Part III contains no error I could find.

---

## 5. Is Part III where the existence of H on every finite planar point set is completed? Yes, and I could follow it only conditionally: stop

**Estimated outcome:** I located where the existence is completed (bookkeeping only). The existence itself is not confirmed.

**Evidence.**
- **Where the existence is completed.** The functional H is first defined on a Hilbert space K, and its restriction to any finite planar set S gives H(∆_S(q)) = W(S)·log₂q, which is half the perimeter for a polygon. Its existence is completed on **p. 84**, in the "Completion of the proof of Theorem 1.1", and nowhere earlier. The chain is:
  1. §16 (pp. 77–84) contradicts the assumption of a largest flat dimension k over a finite field.
  2. Lemma 7.1 (p. 30) then gives spectral flats in every finite dimension over every field (Theorem 1.2).
  3. Theorem 6.1 (pp. 27–28) builds the compatible, isometry-invariant price system H on K.
  4. Theorem 5.3 (p. 25) evaluates it on shared labels as the mean width.
- **Parts I–II alone do not give H.** Theorem 6.1's hypothesis is "a spectral flat **in every finite dimension**" (p. 27). Its proof averages over random frames in R^N with N → ∞ to obtain invariance under congruence.
- **The planar case needs the same chain.** Lemma 5.1 and Theorem 5.3 already work on any single 2-flat. But the existence of even a spectral **2-flat** is not proved independently. The only unconditional flat is the line (p. 30). A 2-flat comes out of the same contradiction run with k = 1. So for planar sets too, H depends on all of Part III (and on Theorem 10.1 / Part II). Item 3 of Theorem 1.1 (prices depend only on distances) additionally needs Theorem 6.1, i.e. flats in every dimension.
- **Could I follow it?** The p. 84 bookkeeping, yes: Theorem 5.3 on a finite-dimensional affine span, with multiplier H(∆_S(2)) = W(S). The contradiction that feeds it I followed at the level summarised in §§1–2: logic and arithmetic yes; the sketch-level items 15, 16, 23 and 24 not in full. Its inputs from Parts I and II (Theorem 4.3, cube exclusion, Lemma 8.2, Theorem 10.1) I did not verify.
- **For the RH paper.** Any step that evaluates H on a planar configuration, or that uses the mirror/CAT(0) price on the plane, rests on this unverified chain. Prop 5.2 by itself is stated for any spectral space, but it needs an actual spectral flat to give Euclidean numbers.

**Best case of going further:** one targeted check could still pay off. It would be an independent construction of a spectral 2-flat (Euclidean prices on the plane) without the contradiction argument. That would make the planar part of H unconditional, but nothing in the paper supplies one.

---

**What this means.** Part III is internally consistent at every point I could check by hand or numerically. The risk sits in Part II (Thm 10.1), Part I (Thm 4.3) and four sketch-level constructions. For the RH paper, any use of the Hilbert-space price H depends on all of these. That includes uses on planar point sets: H's existence is completed only on p. 84, at the end of Part III (see §5).

**What was and wasn't run, sent or changed:** I read pp. 1–8, 9–11, 21–22, 30–32 and 54–86. I ran four local Python test scripts in the scratchpad. I wrote this file only. Nothing was sent, published or modified elsewhere.

**Next topic?** Should the Part II check (Thm 9.2 and 10.1) be the next topic, or has the parallel agent already covered it?
