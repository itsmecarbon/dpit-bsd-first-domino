Verdict: I found no definite mathematical errors in Chapter 4, pp. 118–209 (§§4.1–4.7.1). But the range does not prove its two headline theorems, 4.14 and 4.16. Their proofs are in Chapter 5, and the proofs of 4.74 and 4.75 come after p. 209. Every argument here runs inside the paper's own framework of reading quantities "through s/g" in a nonstandard-analysis style, together with Theorem 3.50 and [34]. I could check the local algebra, not that framework.

# Check of Chapter 4 (first half): "The canonical height and translation of flags"

Source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q* (19 Dec 2026, 896 pp.). Printed pp. 118–209.
Checked 29 Dec 2026 by an AI reader (Claude), working from text extracted with pymupdf. Pages 1–11 (intro and §1.3 sketch) were read first for orientation.

**Where I stopped.** §4.7.1, "Translations in one and two coordinates", starts on p. 204 and is the last section that starts before p. 209. It ends with Theorem 4.75 on p. 209, so the range covers Definitions/Examples/Results 4.1–4.75 and equations (4.1)–(4.5). §4.7.2 starts on p. 210 and is outside the range. I skimmed pp. 210–212 only to confirm where §4.7.1 ends. Nothing there (Example 4.76, Definition 4.77) is assessed.

**Extraction caveat.** pymupdf drops superscripts. For example, "Q(t) = exp(ℓt)" must be read as Q(t) = exp(ℓ^t), "2m3 frames" as 2^{m³}, and "K0.01∗" as K∗^{0.01}. I read every formula in the sense the surrounding text forces. None of the issues below comes from extraction.

**What "checked" means here.**
- **Checked:** I followed every step, including the arithmetic, the indices and the constants.
- **Checked with gap:** I followed the argument, but one step relies on something I did not verify. The step and page are named.
- **Not checked:** the proof is outside the range, or the statement is pure framework that cannot be checked independently.

For definitions, "checked" means the definition is well-posed and any small claims inside it were verified.

**A note on the framework.** Most arguments are stated "through s", "through g", "at Deep" and so on. Every quantity is an internal (nonstandard) number, read modulo quantities that are negligible at a given infinite scale. The calculus of flags, packing, legal families, strictification and the "fine abelian category" comes from Theorem 3.50, §3.6.1–3.6.2 and the companion papers [34] and [36]. I treated those as black boxes. My checks are of the *local* mathematics: the inequalities, identities, counting arguments, constants and the logic linking them. I did not check the soundness of the framework itself.

---

## 1. Statement-by-statement record

External inputs are written [34 …] or [36 …]. Inputs from earlier in the paper are written "Ch.3 …".

### §4.1 Translation by division points (pp. 118–120)

| # | What it says | Depends on | Status |
|---|---|---|---|
| (text, p.118) | The translation step jz_i, z_i = (M/c)y_i, has rescaled height (η/n)ĥ(jz_i) = (j/B)²(1+o(1)). | (3.5), η = d_v(κc/M)², d_hκ²h* = nR, B² = d_h/(R d_v) | **Checked.** (η/n)ĥ(jz_i) = j² d_v κ² h*/n = j² d_v R/d_h = j²/B². |
| Def 4.1 | Markers: r_alg commuting copies of E[M] permuting lanes. Shear: a permutation action of End(E[M]) commuting with the markers. Both act the same way on every spectator copy. | (3.6) | Checked (well-posed). |
| (4.1) | The multiplier σ(p_i − b + jz_i)/σ(p_i − b), made scalar through the trivialization P_E(cx_i, jz_i) = P_E(Mx_i, jy_i) = 0. | Ch.3 theta and Poincaré bundle | **Checked.** Bilinearity: c(jz_i) = M(jy_i). A label change by t ∈ E[M] gives the factor e(x_i,t). |
| Def 4.2 | Translation operator G(j) = U^j M(j). U applies the shear for γ⁻¹ and marker translations γ⁻¹y_i − y_i. | 4.1, (4.1) | **Checked.** γ⁻¹y_i − y_i ∈ E[M] because My_i is rational, and the label-change factor matches. |
| Def 4.3 | Tests on marker characters: basic tests T_l = X(l·p ± b) − X(2b), smaller tests, and the formal test ("catalyst") with k′ = ⌊nλ^{1.7}⌋. | Ch.3 | Checked (well-posed). |
| Def 4.4 | Height of a flag: H(Z) = −(a₀ deg V + Σ(a_i − a_{i−1}) deg Z_i)/ℓ(V). Also defines stability of a slot cut. | [34 §7.3] | **Checked.** The example "score 1 on U gives −deg U/ℓ(V)" holds. |

### §4.2 Filtrations induced by evaluating sections (pp. 120–124)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 4.5 | Main slot: band disjoint from the anchor, log length ≤ .54, parameters g-moderate. | §3.3.1 | Checked (well-posed). |
| Def 4.6 | Returns: images of section flags on other slots (actual images on main slots, f-strictified representatives on remote slots). | 4.5 | Checked (well-posed). |
| Ex 4.7 | First digit of s₀ + zs₁ modulo p^j is s̄₀. The image length on T is ℓ(T̄) − ℓ(T̄ ∩ zS). | radix rule (Ch.3) | **Checked.** |
| (text, p.120) | Entries modulo p^h suffice on a station bar once h/n > w + Db/log p, by expanding p^h = ((p−X)+X)^h. | station relation (Ch.3) | Checked with gap: I followed the binomial argument, but the "tilt valuation" input is in Ch.3. |
| Def 4.8 | Ordinary length μ = wr and horizontal length ν = w∫_I s⁻¹ d log s; ℓ_h of stable subobjects via 1/s weighting. | — | Checked. |
| Ex 4.9 | For I = (1, 3/2): μ = w log(3/2) and ν = w/3. Replacing I by pI keeps μ and divides ν by p. | 4.8 | **Checked.** ∫₁^{3/2} s⁻² ds = 1/3, and ∫_p^{3p/2} s⁻² ds = 1/(3p). |
| Def 4.10 | Positive-primitive (PP) systems on a slot. | [34 §7.3] | Checked (well-posed). |
| Def 4.11 | Clipped height min_U{−deg U + FΔ(U,V)} with Δ = ℓ(U+V) − ℓ(U∩V). | §3.7.4 optimizers | Checked (well-posed). |
| Def 4.12 | Vertical lens of thickness d, and vertical specialization VL_d. | Ch.3 tag tower | Checked (well-posed). |
| Def 4.13 | Crossings (band containing PI, P = p^j) and bridge depth h* = (t−w) log p/(Pb). The pool and its normalization. | 4.12 | Checked (well-posed). |
| **Thm 4.14** | Simultaneous vertical restriction. (L) Specialization: ℓ(VL_dQ) = d log q · ℓ_h(Q); the bridge is a common quotient of the low and high lenses; PP systems transfer. (R) The remote return minimizes Φ(Z) = (u/λ)h(Z) + ½d₂(X̂, Z̄)², with Φ(Z) ≥ Φ(Y) + ½d₂(Y,Z)² and Φ(Y) = ½(‖X‖² − ‖Y‖²). (G) Global conclusions (1)–(7) about returns on sections and slots. | §3.3.1, Thm 3.50, [34 §§7.3, 7.5, 17.x], §3.7.4 | **Not checked.** The proof is in Chapter 5, outside the range. Consistency points I did check: (R) has the standard proximal-gap form, and Σh* = 2Akλ/u in (L1) cannot be checked without the §3.3.1 tilings. |

### §4.3 Translated filtrations on three frequency ranges (pp. 125–127)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 4.15 | Bridge between two reductions: depth (t−w) log p/(p^k b′) and lens thickness d = ⌈w + t/p^k⌉. The form metric δ(D,D′)² = Σ log² λ_i(D^{−1/2}D′D^{−1/2}), and the pair metric δ(D,D′)² + ½δ(C,C′)². | Thm 4.14(L) | Checked (well-posed). |
| **Thm 4.16** | Simultaneous translated flags. One stage and one family X(h,v,C) with returns Y(h,v,C) for W⁻¹ ≤ h,v ≤ W and W⁻¹I ≤ C ≤ WI. (1) Height bound H ≤ 2r_alg h Tr C + o(1), improved to H ≤ h Tr C for diagonal C. (2) Remote minimum (4.2). (3) Distance under shear: G(j)Y ↔ (hx² + v(y+θx)², C) with θ = j/(B√u). The d₂ distance equals the form distance, with Gaussian increments. (4) Displacement J_l(Y) ≤ a_l = v·lᵀCl, and the lower bound (4.4). | 4.14, §§4.4–4.7, Ch.5 | **Not checked.** The proof is "completed in Section 5.4.3", outside the range. The normalizations it relies on agree with Theorems 4.45 and 4.75 (see §3 below). |
| (4.2) | Φ(Z) = (u/λ)H(Z) + ½d₂(X̂, Z̄)². | 4.16 | Checked (definition; same form as 4.14(R)). |
| (4.3) | The translated return corresponds to the pair of forms (hx² + v(y+θx)², C), θ = j/(B√u). | 4.16(3) | Not checked (part of 4.16). |
| (4.4) | J_l(Z) + d₂(Z,Y)²/(2τ) ≥ min_z{a_l e^{−z} + z²/(6τ)} − o(1). | 4.16(4) | **Checked with gap.** I checked the explanatory derivation on p.127: with z = x+y, x² + y²/2 = z²/3 + (3/2)(x − z/3)²; the minimum z²/3 is at x = z/3, which gives z²/(6τ) after dividing by 2τ. The Rayleigh-quotient lower bounds also hold: a rank-one change of v gives eigenvalues {1, e^{−x}}, and a decrease by y in lᵀCl forces a log-eigenvalue of at least y. The inequality itself, for *all* competitors Z, is part of 4.16 and is proved later. |
| Ex 4.17 | Shear of the unit form gives the matrix [[1+θ², θ], [θ, 1]], with det 1, trace 2+θ², eigenvalues e^{±t}, cosh t = 1 + θ²/2, squared distance 2t². | 4.16(3) | **Checked** (the matrix algebra and δ² = t² + t²). Gap: the claim "B = n^{5+o(1)}, u⁻¹ = O(Q(2.4)) ⇒ B√u → ∞" needs §3.3.1's sizes of n against Q(2.4), which I did not verify. |

### §4.4 Arithmetic bounds for the translation matrices (pp. 128–130)

| # | What it says | Depends on | Status |
|---|---|---|---|
| (text §4.4.1) | Cost bounds. The numerator cost of G(j) is ≤ r_alg(j/B)²/η. Character projectors have row ℓ¹-norm ≤ 1, so summing adds ≤ 2r_alg log M/n. The formal test costs ≤ λ^{1.69}. | Lemma 3.19, (3.5), Thm 3.7 | **Checked with gap.** The per-marker cost (j/B)²/η follows from the height formula above, and the projector norm (1/\|G\|)Σ\|χ\| = 1 is correct. λ^{1.7} · log(M ord b) ≤ λ^{1.69} needs log(M ord b) ≤ λ^{−0.01}, which the text asserts from §3.3.1 ("sub0"). The coefficient bounds B_QI^{i+2} come from Thm 3.7's proof, which I did not check. |
| Def 4.18 | Defect ℓ((AV+V)/V) and leakage (defect integrated over thresholds). For an automorphism the leakage is half the d₁-displacement. | — | **Checked.** ℓ(AV)=ℓ(V) gives Δ(AV,V) = 2(ℓ(AV+V) − ℓ(V)). |
| Def 4.19 | Balanced products: equal sums of points and of labels. | Lemma 3.24 | Checked (well-posed). |
| **Lemma 4.20** | The leakage of a ratio of two balanced products is O(H²) × (sum of the two basic-test leakages). | Lemma 3.24 (degree O(H²)), (3.7) (ordinate leakage), [34 §7.3.7] | **Checked with gap.** I checked: ℓ(PQ⁻¹V + V) − ℓ(V) = ℓ(PV + QV) − ℓ(V) (apply Q, using commutativity); the telescoping ℓ(Σ_{i≤j}T^iV) − ℓ(Σ_{i<j}T^iV) ≤ ℓ(TV+V) − ℓ(V); the shrink-and-restore step (factor 2); and that d/2 powers suffice for weighted degree d (X has weight 2, Y weight 3). The gaps are the external inputs Lemma 3.24 and (3.7). |

### §4.5 Interpolation energy on a torsion grid (pp. 130–169)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 4.21 | Axis (shift action and resolution r with r, N/r ≫ s^k). Block size b = D² ∈ [Pr, 4Pr). Energy J_a(F) = (b/2r) E_t d₁(C(t)F₀, F_t). | §3.2.1 transfer, §3.6.2 graph formula | **Checked.** D dyadic with D² ∈ [Pr, 4Pr) exists and is unique, and D² < 4Pr < N = M² gives D \| M. "Precompose with [2] ⇒ energy ×4" agrees with the quadratic law. |
| Def 4.22 | Good for an axis: stable, with a g-moderate slope bound J_a(F) − J_a(Z) ≤ L·d(F,Z). | 4.21 | Checked (well-posed). |
| Def 4.23 | Spectral leakage of a multiplier φ(p) on character spaces is half the L¹-displacement of the packed flag. | §3.2.3 | Checked (well-posed). |
| Def 4.24 | Catalyst (polynomial algebra modulo a monomial ideal), offsets, and the formal transfer test (Tilt) at length H with offset j/k. Passing means word cost ≤ ε/P. | Def 3.5 | Checked (well-posed). |
| **Thm 4.25** | Sparse evaluation. Energy is g-moderate and independent of the auxiliary choices. Invariance under dyadic enlargement (r ↦ u²r) and under narrowing P. **Quadratic law**: J_a(F) = vᵀJ[F]v with v_i = z_i√(r_i/r). Proximal minimization for Tr(BJ). **Bogomolov inequality.** Spectral leakage ≤ (nr/N)(J_a+ε) + ε/P for a degree-n ratio of sections. **Tilt (1)–(4)** and the penalty statement (coefficient ≥ 100B, H ≥ 8Bk ⇒ outputs pass). | Thm 3.50, §§3.2, 3.6.1–3.6.2, [34 §17.1] | **Checked with gap.** The proof (§§4.5.2–4.5.9, pp. 133–169) is in range and I followed it section by section; see rows below. The structural gaps are Theorem 3.50 (packing, legal proximal minimization, absorbing problems) and §3.6.1's "mutuality" and "stability upgrade", which are used throughout without proof here. I found no local errors. |
| Def 4.26 | "Low" sizes: P-moderate logarithmic heights and bit lengths, with closure rules. | product formula | **Checked.** These are standard height inequalities, and the low-solution rule (grid search avoiding a degree-d hypersurface) is correct. |
| Def 4.27 | Slotwise cuts and masks, with biproduct splitting. | [34 §17.1.7] | Checked with gap (category axioms are external). |
| Def 4.28 | Directed discrepancy ℓ(A/(A∩B)); cleaning. | — | **Checked.** The Markov step holds: at most a fraction √ρ of slots have a sum > √ρ. |
| Def 4.29 | Grading by address bits: U ↦ pr₀(U) ⊕ (U ∩ V₁). | [34 §17.1.6] | **Checked.** Length is preserved, the grade of an intersection lies in the intersection of the grades, and discrepancies are monotone. |
| Def 4.30 | Continuity thresholds. | — | **Checked.** The choice of thresholds with mass ≤ Cs^{−j/2} and the geometric-series argument are correct. |
| Def 4.31 | Leakage between flags: ∫ rank(X[t] → V/Y[t]) dt. It is subadditive. | — | **Checked** (the composition argument). |
| (text p.138) | The slope principle: testing proximal minimizers suffices. | — | **Checked.** J(F)−J(Y) ≤ Hz + (h²−z²)/(2τ) ≤ h²/(2τ) + τH²/2, which optimizes to hH. |
| (text p.138–139) | Threshold law for split-flag projections: each cut of the maximizer of D*(X) − ‖X‖²/2 maximizes D*(1_C) − t·length(C). | §3.6.2 split optimization | Checked with gap (split optimization is external; the ramp/decomposition argument is fine). |
| Def 4.32 | Blocks and local sets. | — | Checked. |
| Def 4.33 | Through sections and the probe cost; for indicators the cost is mu − f(m). | — | **Checked.** −n(f/n − (m/n)u) = mu − f. |
| Ex 4.34 | Diagonal code with lines L₁, L₂: the cost is 0 for coincident lines and 1/2 for distinct ones. | 4.33 | **Checked.** |
| (text p.139–140) | Nonnegativity f(m) ≤ mu, code independence, convexity of f, the increment formula, and duality f(t) − tu = f*(N₀−t) − (N₀−t)(1−u) + H_f − hu. | Riemann–Roch on E | **Checked.** I re-derived the duality identity from ℓ(C^⊥ ∩ K^⊥) = N₀ − ℓ(C+K). |
| (text p.141–143) | Evaluation estimate: if the cuts are optimal at m ∈ [n/3, 2n/3] with a B-Lipschitz reward and B + h < l < n/50, then G(t) = f(t) − tu is constant on [l, N₀−l], and the cuts extend to the whole grid. | — | **Checked.** G(m) ≥ G(p) + (p−B)δ − (m−p)η follows from u′ = u − δ and the slope comparisons. The dual reward has Lipschitz constant B+h. 2l lies in both flat intervals since 3l < N₀. The chunk-annihilation argument (interpolation in degree 2d₀ < n) and the length count giving equality are correct. |
| Def 4.35 | Regular array of complexity d₀. Propagation (degree-t through sections on a set of size > t+d₀ satisfy all cuts) and joint interpolation for t > d₀ + w. | — | **Checked.** |
| Def 4.36 | Intrinsic height H = tu − f(t) for t > d₀; independent of t and equal to the probe cost. | 4.35 | **Checked.** |
| (text p.144) | Comparison: (n − 2d₀)Δ′ ≤ nΔ_n, and pairings on two local sets differ by O(A²d₀/n). | 4.35 | **Checked.** |
| Def 4.37 | Regular flags: all threshold cuts regular; height integrated. | 4.35 | Checked. |
| (text p.145) | Local repair: H + k·(mean movement) ≤ probe cost + s⁻³, complexity 4k, for 1 ≤ k ≤ n/1000. | evaluation estimate | **Checked.** Binary-flag pairing = ℓ(P) − Δ(P,C). Lipschitz constant k + s⁻⁵ < 2k = l < n/50. Join/meet nesting by modularity. |
| (text p.145–146) | Projection for the surface: modified code, scores in [−(h+1), h+1], complexity 6(h+1), and the pairing formula −H(Z) + Σ⟨Z, 1_mod − 1⟩. | — | **Checked.** l = 3(h+1) > (h+1) + h. |
| (text §4.5.5) | Energy = probe cost on a pair of blocks (2β(1_code − ½) = β(2·1_graph − 1)). Pullback invariance under [h]. Barycenter Y. Movement bound EH(Z) + ck·E‖Z − aF‖ ≤ J_a(F) + s⁻². Narrower-block invariance. | Thm 3.50, §3.6.2 | **Checked with gap.** The factor β/(β−8k) ≤ 2 follows from the comparison with n = β and d₀ = 4k, and the chain J − ε ≤ J(Y) ≤ EH ≤ J + s⁻² − ck·(movement) is correct. The gap is that barycenter facts (equivariance, pairing ≥ mean pairing) are taken from Theorem 3.50. |
| (text §4.5.6) | Spectral estimate ≤ (nr/N)(J+ε) + ε/P. | — | **Checked.** The multiplier divisor is [L]^*([−b−Dt] − [−b]). The ratio for b and b−Dt has divisor [−b−Dt] + [−b+Dt] − 2[−b], which is affine in the translated abscissa. The addition-formula solve for y₁ is linear with coefficient −2y_Δ ≠ 0 (odd-order Δ). The pairing E[L] × S/E[D] is perfect (both of order L²). Polynomial degree ≈ n/(2L²). At most 2N excluded integers. Elimination costs O(mλ + A/m) with m ≈ P²⁰, λ ≈ P⁻⁵⁰J. Abscissa term 2hλ = (n/L²)λ = (nr/N)(J+ε), using L²D² = M² = N. |
| (text §4.5.7) | Dilation multiplies the energy by c = h²r/r′. Parallelogram inequality J_{y+x} + J_{y−x} ≤ (2+ε)(J_x + J_y) + ε. Goodness for sums. Polarization gives the quadratic form J[F]. | 4.5.4–4.5.6 | **Checked.** Normalized image size b/(h²r) = (b/r′)/c. Concavity bounds (1 ± d/β). Surface length abv − bh_x − a(1+O(δ))h_y. Opposite diagonals meet in 4 points ([2] has degree 4). The pair of diagonals is cut out by X(s−α) = X(t−γ) with bidegree (2,2). ab − (a−2w)(b−2w) = w(2a+2b−4w), and with a = 4w this gives (1−O(δ))(h₊+h₋) ≤ 2h_x + (2+O(δ))h_y. The weighted second-difference sum has coefficients (2 − ηj²)/m² and (m−1)²/m² − 2 − η ≥ −(1+3/m), giving e_{m+1} ≤ (1+3/m)e_m + mR and J_sum ≤ e³m²R. Jordan–von Neumann polarization with a continuity argument. |
| (text §4.5.8) | Bogomolov inequality via lines on E². | 4.5.4–4.5.7 | **Checked with gap.** I checked the mean identity Σ_{i<j}(a_ib_j − a_jb_i)²μ_iμ_j − (Σb_i²μ_i)(Σa_i²μ_i) = −(Σa_ib_iμ_i)²; the restoration with directions (a,1), (−a,1) and means min(Δ,0)/a, −max(Δ,0)/a; the intersection count det(v_i,v_j)² (degree of an isogeny E² → E² given by an integer matrix); the non-concurrence probability ≤ c²/#blocks; the extension degree ≤ m⁴; and the cancellations n²/4 − n²/2 + n²/4 = 0 and (n/2R)(a²+b²)c = lc/R. The gap is the "reduction to deterministic directions" (pp. 157–158). I followed it in outline, but it leans on trace steps and mutuality from §3.6.1. |
| Ex 4.38 | v = (1,2): the line v − 2u = t meets a row in 4 points and a column in 1, i.e. b² and a². | — | **Checked.** |
| (text §4.5.9) | Formal transfers: changes of parameter (Lagrange inversion), comparison ratios of degree O(1) or O(c²), shortening at most doubles the cost, combination of axes, jets between blocks, and the penalty forces passing. | 4.5.6 | **Checked.** Lagrange coefficient (1/n)[u^{n−1}](u/ℓ(u))^n. The initial segment is ≥ H/2. A subgroup of size 4m = 4jD² exists since j is a power of 4. q² = N/(4m). Factor 4 = 4mj/(mj). Fidelity change ≤ 4B·6e = 24Be. 100B(e − e_j) ≤ 24Be ⇒ e_j ≥ 0.76e − ε/P. Variance ≤ 4B², with increments ≥ e_j². Σ_{j<P⁴} e_j² ≤ 4B² ⇒ some e_j ≤ 2B/P² ⇒ e ≤ ε/P. Window count ≤ 3d. Offset gain ≥ (H/2)/k ≥ 4B. One remark: (x−y)²/2 = ∫₀^{2B}[(x−y−t)₊ + (y−x−t)₊]dt has Lipschitz constant 2B in L¹; the paper's 4B is valid but loose. |

### §4.6 Distances between Gaussian flags (pp. 169–203)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 4.39 | States on the rational register: pairing, distance, sum = 2·midpoint. | [34 §§7.3, 17.1] | Checked (well-posed). |
| Def 4.40 | Packets, payload, recodings, short descriptions (prefix-program length). | — | Checked (well-posed). |
| Def 4.41 | Ray certificate: the score law is W₂-close to N(0, log2·‖v‖²), distances match √log2·‖v − v′‖, plus permutation tests. | [34 Def 13.3] | Not checked (external object; the definition is clear). |
| Def 4.42 | Signed temperatures; dependence on bits. | 4.41 | Checked (well-posed). |
| Def 4.43 | Relative logs: logs of the eigenvalues of A^{−1/2}A′A^{−1/2}. | — | Checked. |
| Def 4.44 | Ramp temperatures T_j(p) = E[(p − q_j − Z)/√W] clipped to [0, √W], q_j = 2j log 2. | — | Checked. |
| **Thm 4.45** | Gaussian flags (ramp theorem). (1) Signed apartment with d = √log2·‖θ−θ′‖ and the ray estimate d(X_Y, X_Y′) ≤ √H(Y\|Y′) + √H(Y′\|Y). (2) Smoothed-ramp marker states of covariance e^{5W}A: unimodular covariance; continuity; **squared displacement Σh(x_i)², h(x) = c\|x\| + O(W^{−1.999}\|x\|³), c → 1/√2**; Gaussian increments; isolation O(√b·W^{.51}); joint states with rows; shear invariance. (3) Presentations, tree bounds, invariances. | Thm 3.50, [34 §§7.3, 13, 17], certificate 4.41 | **Checked with gap.** The proof (pp. 175–197) is in range; details in the rows below. The gaps are the certificate's properties (external), Theorem 3.50(3) for the absorbing proximal problem used in the spectator potential (p. 189), and the "partition rule" for positive rays, which comes from the certificate tests. |
| (text p.175–176) | CAT(0) toolkit: hinge convexity, W₂² ≤ 2Aδ for the quantile change, barycenter facts. | [34 §7.3.6–7.3.8] | **Checked** (the integration by parts and the path argument). |
| Def 4.48 | Barycenter tree; the path comparison bounds root error by leaf error plus local errors. | — | **Checked.** |
| Def 4.49 | Balanced, described readings. | — | Checked. |
| Ex 4.50 | Readings a and a + bc: agreement 3/4, cells 3/8, 1/8, 1/8, 3/8, joint entropy log2 − (3/4)log(3/4) − (1/4)log(1/4) < 3 log 2. | — | **Checked.** |
| (text p.178–179) | Balanced refinement by replication: rounding to 1/K, Hoeffding exp(−2B/q⁴) ≤ exp(−B^{1/2}), removed mass ≤ exp(−B/q), distance √(log K/B − H_single), and the disagreement bound 2√(δb log2 + H_bin(δ)). | 4.45(1) | **Checked** (with Q(t) = exp(ℓ^t), B = Q(1.17), q = Q(1.16)). |
| Def 4.51 | Perpendicularity to an apartment. | — | **Checked** (superadditivity argument). |
| Def 4.52 | Coordinate in an apartment: (x+u)+v = x+(u+v); product metric; the barycenter's coordinate is the mean. | — | **Checked.** |
| Def 4.53 | Spectator: a barycenter tree of rays on reserved bits. | — | Checked. |
| Def 4.54 | Channel and channel state: barycenter of N = ⌈Q(1.152)⌉ terms C + √W·ray. | — | **Checked.** I checked the sample-independence argument (2D(Z₁,Z₂)² ≤ 0) and the coupling bound √W(√H + √H). |
| Ex 4.56 | Appending a separate bit shifts by squared norm W log2/N (negligible); a common bit shifts by W log2. | 4.54 | **Checked.** |
| Def 4.55 | Smoothed ramp state: a depth ≤ R¹⁰ midpoint tree with shifts Z + U. | 4.54 | Checked. Spectator update weights: T/(j+1)·(C + √W ray) = (j/(j+1))(T/j)C ⊕ (1/(j+1))T√W ray. |
| (text p.183–186) | Gaussian noise on a torus: density comparisons (relative error e^{δr+δ²/2} − 1; translation L¹ ≤ E\|G\| ≤ 1; log-variance derivative E\|G²−1\|/2 ≤ 1), grid refinement, and prefix comparison. | — | **Checked.** Mesh/std ratio = exp(−(W+z)/2). The mean translation √W·Pr(Z+U ≤ p−q) equals T_j(p) exactly for continuous U, with error 1/√W on O(W) bits, i.e. O(√b) in norm. |
| Def 4.57 | Canonical torus: m circles with 2^j points (j ≈ 500W/log2) and log variances −100W + x_i. | — | **Checked.** Mesh ≈ e^{−500W} ≪ std ≥ e^{−60W}. A change u in one log variance changes log\|det\| by u/2, so an adjustment ≤ 2 log 2 < 2 suffices. |
| (text p.186–187) | Dyadic approximation of SL changes: rotation = U(−tan θ/2)L(sin θ)U(−tan θ/2), and U(a)L(−1/a)U(a) = [[0,a],[−1/a,0]]. | — | **Checked** (both matrix identities multiplied out). |
| (text p.187) | Covering periods: a sheet change has negligible probability, so passing upstairs is a common translation. | — | **Checked.** |
| Def 4.58 | Smoothing schedule: ≤ R⁸ midpoint steps with shifts ±h/2, total shift ≤ W^{.9999}. | — | Checked. |
| Def 4.59 | Vertical update. | — | Checked. |
| Def 4.60 | Horizontal comparison potential Φ(C) (tree energies with weights λ^j, λ = Q(1.049)⁻¹, J = ⌈R¹⁰⌉). | Thm 3.50(3) | **Checked with gap.** The excess energy ≥ Σw_ij(d_i − d_j)² and the path Cauchy–Schwarz bound Σλ^{−j} ≤ exp(O(ℓ^{1.04901})) ≤ Q(1.0495) hold, as do the history-selection numbers √m > Q(1.0495) and Q(1.0495)·m^{−1/2} being H-negligible. The existence of the joint solution comes from Theorem 3.50(3). |
| (text p.190–192) | Rectangles: separation of horizontal and vertical; interchanging midpoints; 4L² ≤ 2L² + D₁² + D₂² − V₁² − V₂² ⇒ V₁ = V₂; g(u;v) = 0; mixed terms vanish. | — | **Checked.** I re-derived the CAT inequality from the two vertical midpoints; equality and four-point Cauchy–Schwarz give (V₁−V₂)² ≤ 0. I verified the identity g(a+b;v) + g(−a+b;v) = 2g(b;v) + g(a;b+v) + g(a;b−v) − 2g(a;b) for arbitrary even F. The three-sign expansion gives B(u, v+w) = B(u,v) + B(u,w), and the n = ⌈H⌉ copies argument gives \|B\| ≤ poly(W)/n·(supp). |
| Def 4.61 | Squared speed E(r) = h(r)²/r² and A(r) = (2/r)√((E(r) − E(2r))₊). | — | **Checked.** 2h(r)² − ½h(2r)² = ½(Ar²)². |
| (text p.194–197) | Midpoint estimates (1)–(3); schedule comparison E_old − E_new ≤ 2AM₁ + (rA)²/2; the refinement algorithm (K = 10⁴, ε = 1/R) with O(R³) iterations per refinement; A(2u) ≤ A(u); h(t) = ct + O(a²t³), c → 1/√2; Gaussian increment on short chords. | — | **Checked.** Each CAT bound; the (δ − Ar²/2)₊ lower bound; the AM–GM step bt√D₁; (1+10ε)(1−2ε) ≥ 1/(1−ε); 6a ≤ (1−ε)Kb; εD_tot ≤ O((KRar)²); the weights 1,2,1 and difference vectors (1,−3,3,−1), (1,−2,0,2,−1); the formal-square identity; superadditivity of D(v) = v(c² − E(v)); a ≤ W^{−.9996}; total shift O(R⁴r₀); step count O(R⁷ log R) ≤ R⁸; the high-scale speed (log2)(W/(2log2))t²/W = t²/2; the chord CAT cancellation with c²; and a²t³ ≤ W^{−0.169}. Minor remark: the small-step modulus derives as O(√W\|t\|^{1/4} + W\|t\|^{1/2}). The stated O(W\|t\|^{1/4}) is a valid weaker bound for \|t\| ≤ 1. |
| Ex 4.62 | Rounding does not commute with the shear [[1,1],[0,1]] on (0.4, 0.4). | — | **Checked.** |
| **Thm 4.63** | Integer frames: 2^{m³} frames in SL_m(R) of polynomial size with (1) exact decompositions fᵀBf = Σw·zzᵀ into integer squares using ≤ 2 pivots; (2) lifts of every a with size ≤ H^{.01} with rms error ≤ H^{−.1}; (3) integer column labels Γ_f(U) with u^tΓ_{f′}(U′) = Γ_f(U)P exactly outside a fraction H^{−.3}. | Siegel mean value [42], Minkowski, Birkhoff–von Neumann | **Checked** (pp. 198–203, followed in full). Siegel/union bound exp(−Ω(m log m)) ≤ H^{−9} since H ≤ e^{√m}. Slopes in [−b, b] with b = log 2m via Minkowski on cubes, and the refinement inequality (k+1)μ ≤ (μ+b) + kν. Unitriangular reduction: [S,B′] − I = (SB′ − B′S)(B′S)⁻¹, with an entry change b_{i+1} − b_i. Pivot block: dimension count ⌈2m/3⌉ − ⌊m/3⌋ ≥ ⌊m/3⌋ and leading term T²βI_k. Extended vectors (x, UᵀD⁻¹x) and the Schur complement. Pair weights in [1/(10m), 1/(4m)] with diagonal use < 1/2. Cell count log = O(m^{5/2}). The matching estimates ‖T − I‖ ≤ poly·H^{−.47}, ‖G − g‖ ≤ H^{−.43}, the H^{.12} < H^{.15} margin, target mass ≤ 1/(n₀V), failures ≤ 4mrH^{.15}/h + 2H^{−9} ≤ H^{−.3}, and rms ≤ H^{−.1}. |
| Def 4.64 | Lattice slope μ = log covol/rank; semistability. | — | Checked. |
| **Lemma 4.47** (p.173) | Coding a controlled permutation with 2L⌈log₂4L⌉ borrowed (dirty) bits; a single menu; polynomial size and word length; generator descriptions O(L + log n); the signed-prefix-ray version (σ1_I = σ1_{I∪A} − σ1_A). | Beneš networks, [34 §13.2.2] | **Checked.** The interpolation identity F(p) = Σ_{u≠0}λ_uF(uz + p) is valid because G(u) = F(p+uz) has degree ≤ 2L < 2^h − 1 nonzero nodes. XOR restores the dirty bits, and the projection π(1) = 1 recovers the Boolean control. Remark (not an error): the table's "short description" uses a longest-running halting program of length ≤ L as a cutoff. That is a legitimate existence argument but deliberately non-effective; the paper says "no bound on the running time". |
| Def 4.46 | Controlled permutation with dirty bits. | — | Checked. |

### §4.7.1 Translations in one and two coordinates (pp. 204–209)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 4.65 | Subpower size: \|x\| ≤ m₀^{o(1)}. | — | Checked. |
| Def 4.66 | Lift of a marker transformation (frame permutation plus unimodular u, rms error negligible). Exists by Thm 4.63 with H = K∗. | 4.63 | **Checked.** The conditions log m ≪ log K∗ = L^{.0003} ≪ √m are as asserted from the schedule; I did not check the schedule itself. |
| Def 4.67 | Row, axis (x,y) ↦ (x + (zᵀy)q, y), and resolution clock r = r_base·e^{−t}. | — | **Checked** (well-defined mod M since M \| M∗; translations commute). |
| Def 4.68 | Row energy j = E_f Σ w_{fi} J_{z_{fi}}(F_f) from fᵀ(I/m)f; pulse from B = eeᵀ + I/(mJ); penalty 200A × formal costs, with A = m¹², k = ⌊nλ^{1.5}⌋, H ≥ 8Ak. | 4.25, 4.63 | **Checked.** B is scalar on the first ⌈2m/3⌉ coordinates since e is in the last quarter. The size (and inverse size) ≤ mJ ≤ m³. A multiplier ≥ ½ gives coefficient ≥ 100A, as Tilt requires, with H/k ∈ [8A, 16A). The scores [−m¹¹, m¹¹] of Thm 4.74 lie inside [−A, A]. |
| Def 4.69 | Seed: smoothed marker state of covariance e^{5W}f⁻¹f^{−ᵀ} plus √W × the row ray. | 4.45 | Checked (well-posed). |
| Def 4.70 | Program of simultaneous minimizations (absorbing Markov chain, subpower hitting times). | Thm 3.50(3) | Checked (well-posed). |
| Def 4.71 | Activation on a weighted graph; one-step output. | 4.70 | **Checked.** Dividing by c_i recovers p_ij = c_ij/c_i. |
| Def 4.72 | Pulses (retire marker axes backwards) and the plate (≤ W⁵ single-row moves). | — | Checked. |
| Def 4.73 | Stationary level: terminal cost j clock-independent for every prefix in the plate. | — | Checked. |
| **Thm 4.74** | Existence and uniqueness of program solutions, stability, score box, goodness and formal tests at tested nodes, live-rotation invariance, a common activation network (1)–(6) with explicit size bounds, and the **two-row product law** d(X(t,u), X(t′,u′))² = d(X_h(t), X_h(t′))² + d(X_v(u), X_v(u′))². | §4.7.2 (pp. 210+) | **Not checked.** The proof is outside the range. |
| **Thm 4.75** | Calibration at a stationary level: cost j = 1 + o(1); distance = Euclidean on clocks × marker metric with factor → ½ on squared relative logs; Gaussian increments; axial energy L/b = j; the Moreau minimum (4.5). | §4.7.2.11–12, Thm 4.45 | **Not checked.** The proof is outside the range. Its normalization agrees with Thm 4.45 (c² → ½) and with Thm 4.16 (weight ½ on δ(C,C′)², weight 1 on rows). |
| (4.5) | min_z{be^{−z} + z²/(6τ)} + o(1). | 4.75 | Not checked (part of 4.75). It has the same form as (4.4). |

---

## 2. Counts

Numbered items in range: Definitions 58, Examples 8, Theorems/Lemmas 9 (4.14, 4.16, 4.20, 4.25, 4.45, 4.47, 4.63, 4.74, 4.75), equations 5 ((4.1)–(4.5)). **Total: 80.**

| Status | Count | Items |
|---|---|---|
| Checked | 66 | 55 definitions (all except 4.27, 4.41, 4.60); Examples 4.7, 4.9, 4.34, 4.38, 4.50, 4.56, 4.62; Lemma 4.47; Theorem 4.63; (4.1), (4.2) |
| Checked with gap | 7 | Lemma 4.20 (Lemma 3.24, (3.7)); Theorem 4.25 (Thm 3.50, §3.6.1 mutuality and stability upgrade, §3.6.2 split optimization; deterministic-direction reduction pp. 157–158); Theorem 4.45 (certificate [34 Def 13.3], Thm 3.50(3), p. 189); Ex 4.17 (B√u → ∞ step, p. 127); (4.4) (only the explanatory calculation is in range); Def 4.27 (biproduct axioms of [34 §17.1.7]); Def 4.60 (existence of the joint solution via Thm 3.50(3)) |
| Not checked | 7 | Theorems 4.14, 4.16 (proofs in Ch. 5); Theorems 4.74, 4.75 (proofs in §4.7.2, after p. 209); equations (4.3), (4.5) (parts of 4.16 and 4.75); Def 4.41 (external certificate object) |

Some unnumbered claims in the running text are also checked only with a gap: the station-bar step on p. 120 and the formal-test cost bound on p. 128, which relies on Theorem 3.7's coefficient bounds. For definitions, "checked" means well-posed, with any embedded numerical claims verified; several definitions only have meaning inside [34]'s category.

## 3. Suspected errors

**No definite errors found.** I re-derived every elementary identity, inequality and constant I could reach and found them correct. Remarks, none of which affects the argument:

1. **p. 169.** "Half the mean square changes by at most 4B times the L¹ displacement." 2B already suffices. 4B is valid but loose, and the later 24Be and 100B penalty are correspondingly generous.
2. **p. 193.** h(t) = O(W|t|^{1/4}). The mismatch estimate gives O(√W|t|^{1/4} + W|t|^{1/2}), so the stated bound is valid for |t| ≤ 1 but not sharp.
3. **Notation overloading.** The following symbols carry different meanings within a few pages: B (shear scale, score bound, test matrix, number of base packets in a repetition), b (auxiliary point, block size, number of marker coordinates, block normalization), n (global parameter, degree, normalized core size, number of copies ⌈H⌉), H (height, formal length, H = Q(1.048), Thm 4.63's H), λ (scale parameter, leakage bound in §4.5.6, Q(1.049)⁻¹ in Def 4.60), p (character, prime, step size), J (energy, ⌈R¹⁰⌉, schedule scale), m (marker scale, dimension in Thm 4.63, a determinant product in §4.5.8, a number of eliminations), and c. The paper flags several of these locally ("Here p denotes a step size", "m, H local to this subsection"). This is a real risk for any formal translation. I found no place where a collision changes a computation.
4. **Normalization check (passes).** Theorem 4.45 gives a squared marker displacement Σh(x_i)² with h(x)²/x² → ½. Theorem 4.75 says the marker increment has factor → ½ and rows have unit speed in clocks. Theorem 4.16(3) uses δ(D,D′)² + ½δ(C,C′)². These three normalizations agree. The explanatory calculation on p. 127 (x² + y²/2 ⇒ z²/(6τ)) matches (4.4) and (4.5).
5. **Ex 4.17, p. 127.** "B = n^{5+o(1)} and u⁻¹ = O(Q(2.4)) imply B√u → ∞" needs n^{10} ≫ Q(2.4) from §3.3.1. I did not verify this; it is unchecked rather than a suspected error.

## 4. Main output of the range and its role in the proof

**The headline statement is Theorem 4.16 (Simultaneous translated flags), with Theorem 4.14 as its frame.** The range does not prove them; the proofs are in Ch. 5 (§5.4.3). What the range proves is the toolkit they are built from:

- **Theorem 4.25 (sparse evaluation).** It turns "displacement of a flag under translation by torsion points" into an *energy*. That energy is a positive semidefinite quadratic form in the translation vector (the quadratic law). It satisfies a Bogomolov-type inequality and controls the spectral leakage of any ratio of theta sections. It also forces formal-jet transfers to be cheap.
- **Theorem 4.45 (ramp theorem).** It builds flags ("states") from noisy observations of points of a torus, attached to any positive definite covariance. The squared distance between two such states is ½Σ(relative log)², up to a cubic error, with Gaussian score increments.
- **Theorem 4.63 (integer frames).** It makes real changes of marker coordinates act exactly on integer columns, on almost all frames.
- **Theorems 4.74 and 4.75 (stated here, proved after p. 209).** They minimize energy plus distance from the seed flag. The result has a product law for two rows and, at a stationary level, unit speed per row, energy 1 + o(1) per row, and the "Moreau minimum" (4.5).

**Role in the whole proof.** This chapter supplies the **lower-bound side of Part I** (Theorem 1.2: m independent points ⇒ L(E,s) vanishes to order ≥ m). In the sketch (§1.3.2) the argument is 2m ≤ W ≤ m + Q. The "2m" requires flags that each independent Mordell–Weil direction moves by a quantifiable amount. Here "quantifiable" means a squared displacement computed from the canonical height pairing, giving "mt²". That lower bound must also survive projection onto the common quotients at primes, which is why (4.4) is stated for *every* competing flag. Theorem 4.16 packages this: the heights are bounded by h·Tr C (Part 1), the distance under the shear by the height-scale step equals the form distance (Part 3), and the displacement is bounded below by the Moreau-type minimum (Part 4). The upper-bound side (m + Q, the prime sum) and the averaging Q → T_L → r_an are elsewhere.

## 5. Plain-language account (for a reader with a first course in algebraic geometry)

**The goal.** Suppose E/Q has m rational points that are independent modulo torsion. The canonical height turns E(Q) ⊗ R into a Euclidean space of dimension m. The paper wants to "see" these m directions using linear algebra on spaces of sections of line bundles, the same spaces where point counts modulo p also appear. The chapter's job is to construct, for each prescribed geometry, a *flag* on such a space. A flag is a nested chain of subspaces with real "scores" attached, like a filtration by order of vanishing. These flags must move a measurable amount when translated by a rational point, and the amount moved must be governed by the canonical height.

**Step 1: translation matrices (§4.1, §4.4).** Translating by a point P acts on sections of the theta line bundle O([0]): a section s(z) becomes, roughly, s(z+P) times a correcting ratio of theta functions. On a large torsion grid E[M] this becomes an explicit matrix. The canonical height of P bounds the size of its entries, so translation is "cheap" in a precise arithmetic sense. Equally important, the paper needs a *lower* bound on how far it moves things. Lemma 4.20 reduces "how far does a product of theta ratios move a flag" to "how far do the two simplest tests move it": multiplication by X(p ± b) − X(2b), the Weierstrass x-coordinate shifted by a fixed point. This works because the ratio is a polynomial in X and Y of controlled degree.

**Step 2: an energy that is a quadratic form (§4.5, Theorem 4.25).** Take a flag and translate it by all points of a subgroup. The energy measures how badly sections interpolated from one coset fail to respect the flag on another coset. The key fact is that this energy depends *quadratically* on the translation vector, much as the canonical height is quadratic.

The proof is classical curve and surface geometry in disguise:
- Riemann–Roch on E shows that imposing conditions at many points behaves linearly in the degree once the conditions are "regular".
- Convexity of the dimension of the space of sections satisfying the conditions, together with a duality between a code and its annihilator, gives exactly that linear behaviour (the evaluation estimate).
- On the surface E × E, one counts sections of an external tensor product satisfying conditions along rows, columns and the two diagonals s = ±t + c. Opposite diagonals meet in 4 points, because [2] has degree 4. Comparing the counts gives the parallelogram law J(x+y) + J(x−y) ≤ 2J(x) + 2J(y). By the classical Jordan–von Neumann argument, the parallelogram law makes J a quadratic form.
- Lines of slope (a,b) on E × E meet in det² points. This turns the same counting into a "Bogomolov inequality", in which the squared determinants appear as intersection numbers.

**Step 3: flags with prescribed distances (§4.6, Theorem 4.45).** The paper needs a supply of flags whose mutual distances it knows exactly, one for each positive definite matrix (a "covariance"). The construction is probabilistic.
- Observe a uniformly random point of a finite torus through Gaussian noise of a given covariance.
- Turn each noisy reading into a flag (the "positive ray" of its bits).
- Average many such flags in a non-positively-curved (CAT(0)) metric.

Changing the covariance by a factor e^x in one coordinate moves the flag by about |x|/√2. Changes in different coordinates add in squares, without cross terms. Most of the section is spent proving this to high precision, which takes three ingredients:
- an entropy bound for flags built from different readings;
- a careful choice of an auxiliary "spectator" flag, so that independent coordinates do not interfere;
- a smoothing schedule that makes the distance-versus-log-variance curve linear up to a cubic error.

**Step 4: integer bookkeeping (§4.6.3, Theorem 4.63).** Real changes of basis do not commute with rounding to integers (Example 4.62). Rounding errors could change which division point one reads off. The fix is a large, well-spread family of lattice bases that approximates Haar measure on SL_m(R)/SL_m(Z), built with Siegel's mean value theorem, Harder–Narasimhan-style slope filtrations and Birkhoff–von Neumann. Every change of coordinates is then realized exactly on integer columns for almost all bases.

**Step 5: minimizing flags (§4.7.1, Theorems 4.74–4.75).** Finally, flags are produced by minimizing "energy + ½·distance²" from a seed. This is a proximal step in the CAT(0) geometry. When two independent coordinates ("rows") are tested together, the squared displacements add (the product law). At a suitably chosen "stationary level" each row has energy 1 and moves at unit speed. The response to a test along one axis is a one-variable minimization min_z{be^{−z} + z²/(6τ)}.

That formula is the quantitative heart of the displacement lower bound (4.4) in Theorem 4.16. It says the flag can lower its cost b·e^{−z} only by paying a distance penalty z²/(6τ). The factor 6 combines weight 1 for the row form and weight ½ for the column form (the calculation on p. 127). Each independent rational point contributes one such unit, and that is the "2m" in the inequality 2m ≤ m + Q from which Part I extracts m ≤ r_an.

---

**What was and was not done.** I read pp. 1–11 and 118–209, plus pp. 210–212 only to confirm where the range ends. Every statement in 4.1–4.75 is recorded above. The proofs of Theorems 4.14 and 4.16 (Ch. 5) and 4.74–4.75 (§4.7.2 onward) are outside the range and were not checked. Chapter 3, Theorem 3.50 and the companion papers [34] and [36] were treated as black boxes. I ran no computations beyond hand re-derivation. No other files were modified, and nothing was published or sent.
