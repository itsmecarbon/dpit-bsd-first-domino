**Verdict: I found no arithmetic, index, sign or normalization error in Chapters 12–13 (printed pp. 756–827).** These chapters cannot be fully checked on their own. Every step inside them that I could follow holds, but they rest heavily on the companion preprint [36] (cited as "I.x.y") and on Chapters 8–11 of this paper, and I did not read those.

Estimated outcome (set before starting): at best this confirms someone else's claimed result. It is not a discovery in Ajay's own line. It is due diligence on one part of a long proof.

Source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, 19 Dec 2026, 896 pp. (local copy `scratchpad/openai_math/paper.pdf`). PDF page index = printed page − 1. I read pp. 1–11 for orientation, then pp. 756–827 in full.

**What "checked" means here.** I followed every step made inside the range, including the arithmetic, and took cited results (from [36] = "I.", from Chapters 8–11, and from [8], [24], [34], [47]) as black boxes. "Checked with gap" names the exact step I could not fully verify. "Not checked" means the content comes entirely from outside the range.

---

## 1. Statement-by-statement record

### Chapter 12: "A basis compatible with Frobenius" (pp. 756–792)

| # | What it says (plain) | Depends on | External inputs | Status |
|---|---|---|---|---|
| Thm 12.1 (p.756) | Simultaneous alignment: after one strong extension, there are r_an quaternionic "axes". On each axis, four horizontal marks on E represent the basis 1,i,j,ij of one copy of H inside H^{r_an}, with the Hermitian Gram matrix and semistability on all external products. One vertical mark gives a translation s with real pairings s_j = Re(s ē_j). All of this works with one ultrafilter for all axes. | 12.6, 12.12, 12.15, 12.17, 12.18, (12.13)–(12.18) | Thm 10.14, 11.16, Def 11.18, §11.1, Lemma 10.6, 10.10, Thm 10.8; I.9.1, I.6.50, I.7.2, I.7.12, I.8.2, I.8.7, I.8.39, I.5.9, I.5.62/63, I.10.19; [36] Prop 4.21, Thm 11.4, Cor 10.20 | **checked with gap**: the assembly in §12.14 (pp. 791–792) depends on representation bookkeeping (clear replacements, inner boundedness, the relaxed-degree chain d(Γ)=lim lim b ≤ lim lim d ≤ d(Γ) on p.792). I followed its logic, but it depends on Lemma 10.6/§11.1, which I did not read. |
| Def 12.2 (p.757) | A label is a map from Borel sets to clear cuts that preserves the lattice operations, with masses forming a probability measure. | — | — | checked |
| Def 12.3 (p.757) | Cocycle Z_ij (Z_ii=1, Z_ji=Z_ij^{-1}, Z_ij Z_jk = Z_ik a.s.); it splits if Z_ij = U_i^{-1}U_j. | 12.2 | — | checked |
| Ex 12.4 (p.758) | Sign cocycle Z_ij = s_i s_j on (1⊕1)^{⊗n} splits by the sign label or its negative. | 12.3 | — | checked |
| Def 12.5 (p.758) | Finite ensembles of neutral bundles and their metric ultralimits (distance m(X∨Y) − m(X∧Y)). | 12.2 | — | checked |
| Thm 12.6 (p.758) | Splitting: any compact-metrizable-group cocycle splits in such rank limits, given existential closure and infinitely many coprime places. | 12.7, §12.8 | I.8.21, I.8.30, I.8.5; [36] §8.4 Consequence 2, Thm 8.30(2) | checked (proof in §12.8, pp. 774–775). The reduction from U(d) to a compact K via Peter–Weyl, the coset correction, and "two splittings differ by a constant" (V₁U₁⁻¹ = V₂U₂⁻¹ plus independence) all verified. |
| Lemma 12.7 (p.759) | A limiting U(d) cocycle can be realized exactly at each outer index after tensoring with spectators and taking an auxiliary limit. | (12.1)–(12.12), 12.8–12.11 | [24] (expanders), [47] (Singer synchronization, motivation only), [36] §5.5, §6.2, I.5.9, I.8.5 | **checked with gap**: (a) p.772, the "Cauchy assertion" that blocks of f(H) have L² limits independent of the finite set. It is argued in four sentences (distinct-interior paths, exchangeability). I accept it, but it is compressed: the uniform control of overlapping-path pairs is not written out. (b) p.761, lifting partitions "slowly enough along the outer filter" is a standard diagonal choice and is only sketched. Everything else verified, including all arithmetic listed below. |
| (12.1) (p.760) | Adding a new evaluation row to a polynomial kernel has rank k_b − k_{b−1}. | — | — | checked (divisibility by the linear factor; the old rows act on the quotient through invertible scalars c_i − a) |
| Split-epi step (pp.760–761) | Final kernel / \|V\|^t = E(b − Bin(t,θ))₊ = O(√t) for b = ⌊θt⌋; scaled by 1/(t\|V\|^{t−1}) this gives O(\|V\|/√t), so πE is an isomorphism in the limit. | (12.1) | — | checked (the recursion k ↦ (1−θ)k_b + θk_{b−1} matches the Bernoulli/binomial expectation; source length b vs target θt differ by <1) |
| Expander claim (p.762) | 8 random permutations give degree ≤16, ≤8n edges, and every k ≤ n/2 set has ≥ k/10 boundary edges. | — | [24] | checked: binom(k,⌈9k/10⌉) ≤ e^{k/3} since H(0.1,0.9) = 0.325 nats < 1/3. The eighth power times (en/k)^k gives exp{(11/3)k − (31/5)k log(n/k)}, and 36/5 − 1 = 31/5. At k ≤ n/2: (31/5)log 2 = 4.30 > 11/3, so the bound is dominated by a geometric series and its sum → 0. |
| (12.2) (p.762) | Σ\|f − med f\| ≤ 10 Σ_edges \|f(i) − f(j)\|. | expander | — | checked (coarea over level sets of size ≤ n/2) |
| Def 12.8 (p.761) | Finite measurement = direct sum with distinct group values. | — | — | checked |
| Def 12.9 (p.762) | Negligible error: lim_outer L^c lim_n \|e\| = 0 for all c. | — | — | checked |
| Def 12.10 + (12.3)–(12.5) (p.763) | Admissible subobjects (mass ≥ (2L)^{−9n−o(n)}, almost all edges in one outcome). θ minimizes the mean link-projector image ratio, and 1 ≤ Lθ ≤ 1 + negligible. | 12.8, 12.9 | — | checked: the induction "adding an edge costs ≤ 2L" (3 vertices × degree 16 = 48 edges to put back; ≤ 32L commutators each ≤ (2L)^{48}α_L, with α_L = exp(−e^L), so ≥ half remains, so some image ≥ 1/(2L)). This gives mass ≥ (2L)^{−8n} < the admissibility threshold. |
| Simultaneous outcomes (pp.764–765) | Products of copies of A contain direct sums of simultaneous outcome summands of relative length 1 − negligible. | (12.3)–(12.5) | — | checked: Jensen bound ½e^L EN ≤ O(n log L) + k log(1 + C₀α_L e^{e^L/2}), so the fraction is O(log L·e^{−L}), which is negligible; retention probability ≥ ½ for small c |
| (12.6) (p.765) | Deterministic conjugators g_ji with E dist(Y_j(T′), g_ji Y_i(H) g_ji^{−1}) → 0. | (12.2), §12.3 | — | checked (edge comparison within 2δ; quotient of K^k by conjugation; net/median argument; uniform LLN over a finite net) |
| (12.7) (p.768) | D = U^{−1}V; two such operators on disjoint blocks commute. | (12.1), minimality | — | checked (recursion k_{j+1,r} ≤ (1−θ)k_{j,r} + θk_{j,r−1}; t^{−1}E(b − Bin)₊ → 0; collision probability ≤ t²/n; the chain U¹₂U₁D₁D₂ = … = V¹₂V₁) |
| (12.8) (p.768) | Prediction of L_{A,j,T′} by g_ji(l L_{B,i,H}^{−1})g_ji^{−1} L_{B,j,T′}. | (12.6) | — | checked (consistent with Y = L_A L_B^{−1}; relative rank of D − M ≤ (ε/L + η)/θ ≤ ε + Lη using θ ≥ 1/L) |
| Def 12.11 + (12.9) (pp.769–770) | Pair tests via the path T′₁←A₁→H←A₂→T′₂; R₁₂ = l₁^{−1}m₁m₂^{−1}l₂. | (12.7), (12.8) | — | checked: orientation convention consistent with Z_ij Z_jk = Z_ik and with the triangle law L_{i,H} ≈ e_ij L_{j,H}. Block length b/t from (T^{⊗t})^{⊕b(nL)^t} at scale (t(nL)^t\|T\|^t)^{−1}. Fitting decomposition: \|ker u^k ∩ im u^k\| = \|ker u^{2k}\| − \|ker u^k\| → 0. Loss ≤ 4N⁵·max rank → 0. |
| (12.10)–(12.12) (pp.771–773) | Spectral rounding G = f(H) of the Hermitian part. On {e_m ≤ 1/8} it is a rank-d projector, and Z′_ij = G_ii^{−1/2}G_ij G_jj^{−1/2} is an exact unitary cocycle. | (12.9) | [47] | checked: Q_ij = R_ik R_jk^* is a rank-d projector (V*V = Id); ‖H − Q‖_HS ≤ e_m; Weyl gives eigenvalues within 1/8; nearest projector so ‖G − H‖ ≤ e_m; 3e_m bound; (12.11): (1/m)Σ‖G_ii − Id‖₂ ≤ ‖G − Q‖_tr ≤ 2√(2d)e_m (rank ≤ 2d); Gram-realization argument for the cocycle |
| Lemma 12.12 (p.776) | Nearest clear cut: rank distance to clear cuts is attained and preserved by strong extension. | — | I.5.9 (calls preserved); upper semicontinuity of degree | checked: L_n = \|X\| − n sup(d(Y) − \|Y\|/n + 2\|X∩Y\|/n) from ρ = \|X\| + \|Y\| − 2\|X∩Y\|. Submodularity of ρ(X,·) and supermodularity of d give a Cauchy sequence; excess ranks sum to ρ(Y,Y′). |
| §12.9 descent (pp.776–777) | The common HN prefix has a clear representative in the source; ρ(Y⁰_i, Y_i) ≤ 2ρ(X_{i,j(i)}, Y_i). | 12.12 | Thm 10.14(4), Cor I.5.63, [36] Cor 10.20 | checked |
| Def 12.13 + (12.13), (12.14) (pp.778–779) | Degree densities t^T A t. Conditioning gives E[A \| Y₁,Y₂,R₁₂] = C^T C, so A = C^T Q C with one constant PSD form Q. | 12.6, Thm 10.14 | Lemma 10.10 | checked: C_l^T C_m = Y_l^T R_lm Y_m is measurable; E tr(AΠ) = 0 gives AΠ = 0; Q = B_l^T A_ll B_l with B_l = C_l^T(C_l C_l^T)^{−1}; a function of two independent labels is constant |
| Ex 12.14 (p.779) | Singular Q = 4·(projection to the real axis) with U uniform on {±1, ±i, ±j, ±ij} still has conditional mean I. | (12.14) | — | checked (conjugates give each coordinate projection twice, so the average is 4·(1/4)Σ = I) |
| Lemma 12.15 + (12.15) (pp.780–781) | Slope law of a word on an event equals the conditional law of h. The strict HN prefix is {h > u}. | (12.14) | Lemma 10.10 (5‖y‖² quantile bound), §10.2 (theorem of the cube), Thm 10.8 | checked: E\|S_n\| ≤ C_w(1 + n²δ²) (2n difference terms O(δ²) each; P-terms O(1 + n²δ²)). Lower Khintchine with constant 3^{−1/2} (Hölder ‖Z‖₂ ≤ ‖Z‖₁^{1/3}‖Z‖₄^{2/3}, ‖Z‖₄⁴ ≤ 3‖Z‖₂⁴). Hence √(n/3)E\|X − EX\| ≤ 2E\|S_n\|, and n = ⌈1/δ⌉ gives O(√δ). |
| Metric identification (pp.781–782) | Q equals the original inner product. | 12.15, (10.3) | Thm 10.14(4) | checked: E(Z−u)₊ ≤ E(Z₀−u)₊ plus conditional Jensen gives equality; 2∫(x−u)₊du = x² gives EZ² = EZ₀²; E(ZZ₀) = EZ₀²; hence E(Z−Z₀)² = 0 |
| §12.11 + (12.16) (pp.782–784) | Division tower: [N]_*[N]^*L = L ⊗ [N]_*O splits into N^{2b} torsion lines of score 0. The width scaling N²W cancels 1/N², and conditioning near (Y*,U*) makes the slope law concentrated at W[(vz₁,…,vz_d)]. | 12.15 | I.8.7, I.8.1, Lemma 10.6 | **checked with gap**: the projection formula, the N^{2b} count and the cancellation (Nt)^T A_new (Nt) = ‖Ct‖² hold, and so does the O_W(1/n) support estimate. Not checked: the ring-of-bounds / maximal-ideal paragraph on pp. 783–784, which needs the Lemma 10.6 hypotheses. |
| Def 12.16 (p.785) | Diagonal condition: P_{E⊠E}((x₁−x₂)²) = 0. | — | — | checked |
| (12.17) (p.784) | −2Re(qH(x,y)) = (w_q(x,y)P_E)(0) recovers the quaternionic Hermitian form. | — | I.8.2, Prop I.8.13 | **not checked**: the normalization and sign come entirely from [36] |
| Lemma 12.17 (p.785) | For elliptic families, rank is constant and normalized degree is linear. H is PSD with H(x,x) = P_E(x²). Families with the diagonal condition embed in one left-quaternionic space, and values are semistable at every width. | 12.16, (12.17) | I.8.7, I.8.13, I.8.14 | checked: affine + nonnegative on a line gives constant. A negative derivative would embed F(W−sD) ↪ F(W)^{⊕2} with unbounded degree. Identity x² − y² ⪯ (1+ε^{−1})(x−y)² + εy² verified (the difference is ε^{−1}(x−y−εy)²). Semistability via W ⊕ (−W). |
| Lemma 12.18 (pp.786–789) | Changing the curve: a one-mark family of either type whose vector is q·x, with the diagonal condition and rank 2L. | 12.17 | I.8.7, I.8.14, [8] Prop 7.6, Cor 3.6, [36] §5.2, §8.2 | checked: D₀ + x² − u²/2 = (2x−u)²/2; test coefficients t/2 − c, c with sum t/2, room η < t/4. Rank 2Lt and slope σ along the ray. Domination W_t − block = (t−ε)D₀ + ε(2x−u)²/2. Kernel rank periodic + convex gives a constant, which must be 0. Cofinality with c = t/4: W_t ⪰ (t/4)I. Extension needs n > 4C. |
| §12.13 + (12.18) (pp.789–791) | Commuting left (H) and right (phase G) actions make W a module over H⊗H^op ≅ M₄(R). The r_an orthonormal ξ_α in E₁₁W give an isometric copy of H^{r_an}, and u_{l,h,p} = (v_l h)s(p). | 12.17, 12.18, (12.16) | I.9.1, I.10.19(i), I.8.39, Lemma 10.6 | checked: P(z) = ¼(z − izi − jzj − e₄ze₄) is the real-axis projection (computed for z = 1 and z = i); E_rs(e_t) = δ_st e_r; dim 16 = 16; transpose = adjoint; dim E₁₁W = dim W/4 ≥ dim V/4 = r_an; every real number is a finite sum of e^{iθ} + e^{−iθ} |

### Chapter 13: "The cost of translating several variables together" (pp. 793–827)

| # | What it says (plain) | Depends on | External inputs | Status |
|---|---|---|---|---|
| Def 13.1 (p.793) | Dual jets at P. For P ≠ Q and k + l < b the dual-jet spaces meet only in 0, so for 2k < b any nonzero subspace determines P. Fails at equality (b = 2, L = O(P+Q)). | — | Riemann–Roch | checked (deg L(−kP−lQ) > 0 gives H¹ = 0; in the counterexample both kernels are spanned by the section with divisor P+Q) |
| Def 13.2 (p.795) | Packets: rank \|B\|−\|X\|, cost d(B) − d(X) (∞ if not rational); call C(B) = sup d(U), put P = C − d; deficit = cost + put ≥ 0. | — | [36] §5.1, Lemma 5.9 | checked |
| Def 13.3 + (13.1), (13.2) (pp.796) | Matched cone: pair vertical label g with ±g+τ; join of rectangles with Lu + Σ(νh_i + k_i) ≤ e; threshold range e < ¼ min(1/(ν₋a_i) + 1/c_i)^{−1}. | 13.2 | I.9.1, I.9.2 | checked (H_i(ν) is increasing in ν, so the minimum is at ν₋ and e < H_i(ν) everywhere). Remark: only e < H_i is used in this range; the factor ¼ is not needed inside Ch. 12–13. Harmless. |
| Def 13.4 (p.796) | Normal depths ξ_i ~ U[0, H_i(ν)], H_i = (1/(νa_i) + 1/c_i)^{−1}. | 13.3 | Prop I.9.6 | checked |
| Ex 13.5 (p.796) | One pair: rank density (e−Lu)₊(νa₁ + c₁)/ν, linear in the two widths. | 13.4 | — | checked (a₁c₁·(1/(νa₁) + 1/c₁) = (νa₁ + c₁)/ν) |
| Thm 13.6 + (13.3), (13.4) (pp.796–798) | Simultaneous translation: (1) rank-one horizontal families with orthonormal Gram; (2–3) translated packets in the original bundles keep generic ranks and local lengths; (4) single packet cost ≤ 2^d(B_raw(2a) + 2ν₊Σa_i t_i²) + εν₊, → 0 as frequency → 0; (5) for positive matchings with equal centers, the cost changes by ≤ εν₊, and the deficit is ≤ Π n_i(g_i+h′_i)(c_i+δ_i)/(a_i c_i) × deficit at the changed widths (≤ 2 under the 0.3/d ratios). | 12.1, 13.12, 13.18, (13.22)–(13.26) | Thm 11.16 (incl. (iv)), I.9.x (Lemma I.9.10, Prop I.9.11, (I.9.3), (I.9.13), (I.9.33), Prop I.9.14), I.6.52, I.6.58, I.5.62, I.8.7, I.8.39, [36] Thm 10.19(iii), §9.9 | **checked with gap**: parts 4 and 5 verified (see §13.9 and §13.10 rows). Not checked: parts 2–3 transfer the packet estimates through Theorem 11.16(iv) and the I.9 machinery (pp. 820–821, 823–824), which I could not see. The "2d" in (13.3) is 2^d in the PDF (superscript confirmed from font size). |
| Def 13.7 (p.798) | Division tower and widths (rational symmetric matrices; v² = vv^T). | — | I.8.1 | checked |
| Def 13.8 (p.798) | Marker grid, open tail, positive category; contains every line with marker block A > A₀; recentering y_i ↦ y_i − p_i preserves positivity. | 13.7 | I.8.7 | checked |
| Def 13.9 (p.799) | Pencil module: exact 0→F[Q]→F[Q+J]²→F[Q+2J]→0. | 13.8 | I.8.7 | checked |
| Def 13.10 + §13.2 claims (pp.799–801) | Compatible cuts and the column test. A transformation of elliptic families is determined at zero, and invertible there implies invertible everywhere. The monomial row F[by²]^{⊕n} → F[nby²] is a bundle isomorphism, and separate extensions glue to a joint pencil module and joint cut system. | 13.9 | I.8.7, I.5.1–I.5.4 | checked (kernel of the monomial row = n−1 copies of the width-0 line, which vanishes generically; equal rank and degree since both are ∝ Πa_i; constant-rank convexity argument) |
| Def 13.11 (p.801) | Pole degree d(U) − d(graph f); rank distance \|X+Y\| − \|X∩Y\|. | — | [36] §5.1 | checked |
| Thm 13.12 + (13.5), (13.6) (pp.801–804) | Change of center: rank depends only on a; d = d(F(a,0,0)) + Nℓ_F(R); S_n has pole degree ≤ (N/4n)Σa_iℓ_F(δ_i²); M_n moves cuts within 2dN/n; and the call bound (13.6). | 13.9–13.11 | I.8.7, I.5.1–I.5.4, [36] §5.3 | checked: D(R,p) ≤ D(R + bp²/2, p/2) from target 2b(y−p/2)² + R + bp²/2, so the linear term vanishes. Midpoint b/2(u²+v²) = b((u+v)/2)² + (b/4)(u−v)², hence pole Nbℓ((u−v)²)/4 per step and /n after n steps. M_n: q_uv ± q_vu = u+v, n(u−v); D = bu² − b′q_uv² = bv² − b′q_vu²; B_u = b′(u − ((n−1)²/2)(u−v))² − b′n(n−1)((n−1)/2)²(u−v)² (expanded and verified). Rank excess ≤ N/n per marker by convexity, so 2dN/n. (13.6): a(y−p)² + a(y+p)² = 2ay² + 2ap². |
| Def 13.13 + PP/join matching (p.804) | Cuts match if dist(M_nX, X′) → 0; PP formulas and arbitrary joins/meets preserve matching. | 13.12 | — | checked |
| Def 13.14 (p.805) | Flat system: finite degree with generically exact pencils on cuts. | 13.9 | I.8.7 | checked |
| Def 13.15 (p.805) | Cells of refining flat filtrations, path space, rank measure R_X. | 13.14 | — | checked |
| Def 13.16 + (13.8), (13.9) (p.806) | Mixed contraction c = −½∂_{2xx′}∂_{2yy′}(rank polynomial), and four auxiliary tests with c(P_j,P_k) = δ_jk, c_d(P_j, H[µ_ik, µ_i]) = h₀δ_jk. | — | — | (13.8) checked (definition). (13.9) **checked with gap**: verified in §13.8 (pp. 822–823) with h₀ = 1, given H_deg(µ_ik, µ_i) = e_k from Thm 12.1 (consistent with (u,v) = Σuv̄). c(P_j,P_k) = δ_jk and the sign cancellation of the two brackets come from (I.8.4)/Prop I.8.13/[36] (8.8), which I could not inspect. |
| Def 13.17 + (13.10), (13.11) (p.806) | Calibration: R_{B/X} = (νa_i + c_i)κ_X, R_{W/U} = (νa_i + c_i)κ_U, and c(gr_J(W/U), P_j) = ∫_J s_j dκ_U. | 13.15, 13.16 | — | (13.10) checked (verified via (13.26)). (13.11) **checked with gap**: its verification rests on (13.25), which is imported from (I.9.3). |
| Thm 13.18 + (13.12)–(13.16) (pp.807–820) | Conservation: the degree of any intersection of calibrated flat systems is independent of the centers t (possibly −∞). Amplification: f·N(a,w′) ⊆ M(N(b+β, w′+δ)^{⊕(r₀+1)}) and D(N(a,w′)) ≤ (r₀+1)D(N(b+β, w′+δ)). | 13.12–13.17, (13.17)–(13.23) | I.8.7, I.8.13, [36] §5.2–5.3 | checked. Unrestricted term (13.16): E_J(ξ) = ξv′² + (1+ξ^{−1})(v−v′)² dominates C − C′ for both signs (discriminants −8ξ and a perfect square). The convex function with sublinear bounds on both ends is constant. Cross term: second differences give ∆²F = 2∂⁻g. Lower bound via (13.18) rules out degree > 2. Conservation in Ex 13.22. Lift and corank O(2^l/n²) → 0. Deficit via m′D(N(a,w)) ≤ (m′+1)D(U). The −∞ case is handled correctly: the inclusion is proved for finite intersections, which have finite degree by supermodularity, then passed to limits. |
| Def 13.19 (p.808) | C_u(X) = sup_{Y⊆X}(d(Y) + u\|Y\|), the call at strike −u; C_u − u\|X\| ↓ d(X). | — | — | checked. Note the strike sign is opposite to Def 13.2 (strike v there, −u here). The paper flags this; it is a notational hazard, not an error. P_u = C_u − u\|X\| − d is consistent. |
| Def 13.20 (p.811) | Defect d_u(f) = C_u(V) + C_u(ker f) − C_u(U) ≥ 0, with d_u(g) ≤ d_u(gf) ≤ d_u(f) + d_u(g). | 13.19 | — | checked |
| (13.17) (p.811) | Expansion of C_u at (A+σhp², B, (θ/h)v²) with mixed term θσ∂⁻_{p²}g. | 13.18 | — | checked (first-order left expansion of the coefficient of the twist; error → 0 in the iterated limit) |
| Mixed-row factorization (pp.811–812) | P = 5hp², V = 5v²/h, J = h(p+v/h)², P + V − 2J = h[[3,−2],[−2,3]] > 0, so the mixed row factors through the pure rows. | 13.20 | — | checked (matrix and triples verified: second difference of θσ on (−2,18), (−1,19), (0,20) is −36 + 38 + 0 = 2) |
| (13.18) (p.812) | (A, B, −B^TB/τ) ⪯ (A + τI, 0, 0). | — | — | checked (the difference τ^{−1}(τI; −B^T)(τI, −B) multiplied out) |
| (13.19) (p.813) | Q_{X,A}(B) − g_{X,A}(C) is affine along every square for flat X. | 13.18 | — | checked (a negative semidefinite quadratic part with a spanning null set vanishes) |
| Ex 13.21 (p.814) | det on 2×2 vanishes on rank one, but the polarization on E₁₁, E₂₂ is ½. | — | — | checked |
| (13.20) (p.814) | Q_{F⊠H}(y⊗µ_ij, z⊗µ_i) = h₀c(F, P_j). | (13.9), (13.19) | Prop I.8.13 (the 5×5 determinant identity) | **checked with gap**: the Schur-complement step (det = Q − h₀c(F,P_j)) and the reduction to split widths are verified. The determinant identity itself, and the claim that the bracket signs cancel, come from I.8.13. |
| (13.21) (p.815) | 0 ⪯ Q^X_J ⪯ Q^T_J on each cell, hence κ_X ≤ h₀κ_U and the null vectors of q_T are null for q_X. | (13.15) | — | checked |
| Ex 13.22 (p.816) | Two displacements on one pair: the t² coefficient density is −νa_ic_i(r−r′)², so it cancels when r = r′. | (13.21) | — | checked ((νar + cr′)² − (νa+c)(νar² + cr′²) = −νac(r−r′)²; Gram [[ν², ν],[ν, 1]] has rank one) |
| (13.22), (13.23) (p.818) | Choice p = a/b, k₀ = ((w+δ′)p − w)/δ′, S = L(a,w,n) + n²C with C = a(p−1)λ² − w(w+δ′)(p−1)²µ²/δ′, g(C) ≥ c₀ > 0; monomial sequence (13.23). | (13.12) | — | checked (cross terms match; the µ² coefficient −w(w+δ′)(p−1)²/δ′ expanded and verified; g(C) = a(p−1)(ν − w(w+δ′)(1/b − 1/a)/δ′) > 0 is exactly (13.12) with δ′; the identity (r₀+1)D₁ − D_{r₀+1} − r₀D₀ = −Σ(r₀+1−k)∆²D_k checked for r₀ = 1, 2 and in general) |
| §13.9 translation and return (pp.823–824) | Horizontal: Schur complement ct² − (ct)²/c = 0, so neutral of rank c. Vertical return by S_N^{−1} with Σa_it_i² ≤ 4Nε gives degree change ≤ εE_v·rank. Ambient call bound C(B[Q_t]) ≤ C(B[Q₀]). Part 4 arithmetic. | 13.12 | (I.5.22), I.5.2–I.5.3 | checked: (N_rank/4N)Σa_i t_i² E_v ≤ ε E_v N_rank; doubling widths multiplies rank by 2^d; ℓ_V((tλ)²) = t²E_v ≤ t²ν₊; ν₊ = ν₋e^ℓ → 0 |
| (13.24) (p.822) | c(−, P_j) = Re(ē_j H_rk(p,q)). | — | Prop I.8.13, [36] (8.8), Prop I.8.39 | **checked with gap**: the conjugation/ordering convention comes from [36] (8.8). The paper's own "reversing one comparison conjugates the phase" is consistent with it. |
| (13.25) (p.823) | Contraction on an elementary cell = (Π_{l≠i}a_l)∫_J s_j (e−Lu)₊/ν dθ. | (13.24) | (I.9.3) | **not checked**: comes directly from (I.9.3) |
| (13.26) (p.825) | Rank of a cone cell with j pairs = (Π unpaired widths)∫_J (e−Lu)₊^j/j! Π(a_i + c_i/ν) dθ. | 13.4, (13.2) | Lemma I.9.10 | checked (simplex volume E^j/(j!ΠH_i) when E < min H_i; a_ic_i/H_i = a_i + c_i/ν; dividing by νa_i + c_i gives 1/ν, which yields κ_X, κ_U independent of a_i, c_i). Part 5 product: n(g+h′)/(g+nh′) ≤ 1 + g/h′, so the product ≤ (1+0.3/d)^{2d} ≤ e^{0.6} ≈ 1.82 < 2. |

---

## 2. Counts

| | Statements | Checked | Checked with gap | Not checked |
|---|---|---|---|---|
| Ch 12 numbered (12.1–12.18) | 18 | 16 | 2 (Thm 12.1, Lemma 12.7) | 0 |
| Ch 12 equation blocks (12.1)–(12.18) | 18 | 16 | 1 ((12.16)) | 1 ((12.17)) |
| Ch 13 numbered (13.1–13.22) | 22 | 21 | 1 (Thm 13.6) | 0 |
| Ch 13 equation blocks (13.1)–(13.26) | 26 | 21 | 4 ((13.9), (13.11), (13.20), (13.24)) | 1 ((13.25)) |
| **Total** | **84** | **74** | **8** | **2** |

Some of the rows in §1 are grouped (for example a definition and the equation blocks it introduces). The count above treats every numbered environment and every numbered equation block as one statement.

## 3. Suspected errors

**None found.** I checked every displayed identity and inequality in the range that can be verified by hand (listed in the tables); all are correct. Points worth recording, none of them errors:

1. **p.797 (13.3), p.824**: the extracted text reads "2d", but it is 2^d in the PDF. The superscript was confirmed from the font size (8 pt, raised). Anyone transcribing from text extraction must use 2^d.
2. **p.795 (13.2)**: the factor ¼ is said to be explained "in the calculation of the rank of the cone". Inside this range, that calculation (pp. 796, 826) needs only e < H_i(ν). The ¼ is stronger than needed here; it may be used in Ch. 14–15, which I did not check.
3. **p.795 vs p.808**: Def 13.2 uses calls at strike v, while Def 13.19 uses C_u = call at strike −u. The paper states the change, but it is easy to misread.
4. **p.772 (inside Lemma 12.7)**: the path-average Cauchy argument is very compressed. It is the least explicit step in Chapter 12.
5. **Dependency on [36].** Every key normalization that turns geometry into numbers comes from [36]: (12.17), (13.9), (13.20), (13.24), (13.25). The same goes for the existence of the systems themselves (Thm I.9.1, I.8.7, I.8.13, I.8.30). Chapters 12–13 are only as sound as those results.

## 4. Main output and its role

- **Chapter 12 → Theorem 12.1 (Simultaneous alignment).** Chapter 10 (Thm 10.14) gives a *random* real basis of a space of dimension 4·r_an, known only up to relative isometries between copies. Chapter 12 turns this into r_an *fixed* quaternionic axes of marks on the given curve E. The Frobenius phase acts by right multiplication, the marks have the standard Hermitian Gram matrix, and all external products are semistable. This lets Theorem 11.16 apply to every restriction family at once.
- **Chapter 13 → Theorem 13.6 (Simultaneous translation).** Along each axis one can move the "center" of a horizontal elliptic variable by a rational multiple t_i of the mark and carry the vertical vanishing conditions along with it. There are three conclusions:
  - A single packet costs at most quadratically in t (13.3).
  - For *positively matched* cones the quadratic terms cancel, so the cost is conserved up to εν₊ (Thm 13.18, Ex 13.22).
  - Widths can be traded with a factor ≤ 2 (13.4).
- **Role in the whole proof.** Both chapters belong to Part II, Theorem 1.3 (points from vanishing). They supply the large translations t_i with small cost. Chapter 14 uses these for recurrence at one prime p and comparison at a second prime q, and Chapter 15 then extracts rational points and proves they are independent. The analytic rank r_an enters this range only through the dimension 4r_an delivered by Theorem 10.14.

## 5. Plain-language account (for a reader with a first course in algebraic geometry)

**The setting.** The paper builds an arithmetic imitation of intersection theory on a surface such as C × C over a finite field. It does this for the elliptic curve E over Q, using "families" of vector bundles indexed by *widths* (symmetric matrices that play the role of degrees of line bundles on a product of copies of E). A family has a degree and a rank at each width, and the slope (degree / rank) behaves like the value of a quadratic form. In this setting a "mark" is a formal variable on which you can evaluate a quadratic form by reading off a slope. The idea is that a mark behaves like a vector in a Euclidean space whose inner products are visible only through degrees. Chapter 10 showed that the order of vanishing r_an of L(E,s) at s = 1 shows up as the dimension, 4r_an, of such a space of hidden vectors. Each quaternion contributes 4 real coordinates because Frobenius acts through unit quaternions, the "phases".

**Chapter 12: fixing coordinates.** The difficulty is that Chapter 10's vectors are random and only *relative* positions are known. For any two copies you know the rotation R₁₂ that carries one copy's coordinates to the other's, but no copy has coordinates of its own. This is the familiar problem of a 1-cocycle: you know transition functions R_ij satisfying R_ij R_jk = R_ik and want to write R_ij = U_i^{−1}U_j. Over a point this is trivial: fix U₁ and solve. In the paper's setting, though, "values" are not points but direct-sum decompositions of bundles (labels), which exist only in a limit. Chapter 12 proves the splitting in this setting (Theorem 12.6).

The proof is a long approximation argument:
- It builds near-commuting projections on many tensor copies indexed by the vertices of an expander graph. The expander ensures that local consistency along edges forces global consistency.
- It uses polynomial evaluation (a Vandermonde trick) to turn "nearly commuting" into "exactly commuting".
- It recovers an exact cocycle by spectral rounding of a big matrix of relative rotations, the same idea as Singer's synchronization method in data science.

Once a fixed frame U exists, a separate argument shows that the metric seen in this frame is the original one:
- Lemma 12.15 shows that slopes concentrate when the vectors barely vary.
- A Jensen-type comparison identifies the form.

Finally, the paper uses two commuting quaternion actions on the same space. One is left multiplication, built by "changing the curve" with a test family (Lemma 12.18). The other is right multiplication by Frobenius phases. Since H ⊗ H^op ≅ M₄(R), the space splits into 4 equal pieces, and one obtains r_an honest orthonormal quaternionic axes of marks on E itself.

**Chapter 13: moving the center.** Each axis should eventually produce a rational point of E. Before that, one needs to translate: replace a variable y by y − tλ, the arithmetic analogue of translating a divisor by t times a point. On a line bundle of width a, translating the center by t changes the degree by a quadratic amount, roughly a·t² times a slope coefficient, just as the height of a translated divisor grows quadratically. If this cost were unavoidable, large translations would be useless.

The key observation is in Example 13.22. Pair a vertical condition with a horizontal one and translate *both* centers by the same amount. Two contributions then appear:
- a cross term with density (νa r + c r′)²;
- an unrestricted term with density (νa + c)(νa r² + c r′²).

Their difference is −νac(r − r′)², so at equal rates r = r′ they cancel exactly. Theorem 13.18 makes this rigorous for arbitrary intersections of such conditions. It does so by showing that the negative degree is a quadratic polynomial in the cross block, whose quadratic part can be computed from rank measures and four reference tests (the "calibration"). It then uses convexity and boundedness to force the polynomial to be constant in the centers.

Theorem 13.12 provides the tools for actually moving bundles:
- S_n moves a bundle between centers in n small steps, costing only O(1/n) in degree.
- M_n preserves almost all of the rank of any compatible subspace.

A final amplification step (the second half of Theorem 13.18) lets one trade a little width for a bounded factor in the deficit. The output, Theorem 13.6, says that arbitrarily large translations along each axis are nearly free for the matched cones that matter later. This is what Chapters 14–15 need to find a translate that returns close to the origin at a prime, and from that to recover an actual rational point.

---

## What this means

Within pp. 756–827 I found the arithmetic, index, sign and normalization bookkeeping consistent everywhere I could check it by hand. This is a check of 72 pages out of 896. It does **not** validate the proof: the range depends on [36] for every key normalization and on Chapters 8–11 for its inputs, and I did not read either.

Run: text extraction and a hand check of pp. 1–11 and 756–827, plus one font-size query to confirm 2^d. This is the only file written; nothing else was changed, sent or published.

Next topic: should the [36] inputs cited here ((I.8.4), (I.9.3), Prop I.8.13, Thm I.8.7, I.8.30) be checked next, or the Chapters 10–11 inputs (Thm 10.14, Lemma 10.6, Thm 11.16)?
