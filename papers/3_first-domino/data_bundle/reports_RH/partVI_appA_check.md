# Check of Part VI ("The high digits"), Appendix A and the reference list
Source: OpenAI, "The extended Riemann hypothesis for Dedekind zeta functions", 11 Dec 2026, 145 pp. (`erh384.pdf`).
PDF page index = printed page − 1 (checked: idx 0 = p. 1, idx 123 = p. 124). Page numbers below are **printed** pages.
Checked 29 Dec 2026. Method: a line-by-line read, exact-arithmetic tests in Python, and page renders where overlines or fractions mattered.

**Verdict first:** I found no error in Part VI or Appendix A. The algebra of §19 passes exact numerical tests. Every concrete inequality I could compute in §20 holds. Part VI is the construction half of the proof and never uses the primes. So it cannot by itself exclude a zero: it only supplies "high digits" to Theorem 13.2, and hence to Theorem 5.6. The proof stands or falls with Part III (Theorem 5.5), with the framework definitions (Def. 5.1, 5.3, Thm 6.6, Cor. 15.2, Def. 15.3, Thm 17.1), and with three unrefereed OpenAI preprints ([Geom], [ATG], [ACH]). None of these was in my range. Appendix A is a downstream *consequence* of Theorem 1.1 and is not used anywhere in the proof, so **there is no circularity**.

---

## 1. Statement-by-statement table

Status key: **checked** = I followed every step. **checked with gap** = followed, except the step named. **not checked** = reason given. "Framework" means Def. 5.1 (virtual spectral algebra), Def. 5.3 (tag test), Thm 6.6 (knowledge rules), Cor. 15.2 (fan split), Def. 13.1 (full digit circuit) and Def. 15.3 (high seed), all outside my range. I read their statements but did not check their proofs.

| # | Item (page) | What it says, in one sentence | Depends on | Status |
|---|---|---|---|---|
| 1 | **Lemma 19.1**, ordered factorization (p. 126) | A series E with constant term 1, with coefficients on squarefree slot monomials, factors uniquely as ∏_{I decreasing} F_I. Each block of F_I (and of W_I = F_I⁻¹) of degree n has slope (t(D)−t(C))/n in I, and refining a partition refines only its own factor. | elementary; [EGK] cited for context only | **checked**. Proof followed. Exact integer test: 4 cells, 4 slots, noncommuting random letters, 4 intervals. Product reproduces E, factors and inverses have the right slope support, and refinement is consistent. |
| 2 | **Lemma 19.2**, cancellation in one slot (p. 126–127) | For commuting letters, each block of W_I has a path expression in which slot i never uses a block whose displacement lies strictly on a chosen side of I. If all of M_i lies on that side, the coefficient vanishes. | 19.1 | **checked**. Proof followed. 30 + 30 random trials with commuting letters (polynomials in a cell shift, uneven times) confirm vanishing on both sides. A negative control is nonzero. |
| 3 | **Lemma 19.3**, bit identity (19.1) (p. 127–128) | If M² = M, then M = Σ_{n≤2k−1} a_n S_n + Σ_{i=k}^{2k−1} W_i(c_i + d_i M), with a_i = [Xⁱ]P and P(X) = Σ_{u≥k} C(2k−1,u) Xᵘ(1−X)^{2k−1−u}. Coefficients are at most 2·3^{2k−1}, and every term uses at most 2k−1 letters. | 19.1; Hasse derivatives [DKSS] | **checked**. Every step re-derived: P(1+Y) = 1 − P(−Y) because P(X) + P(1−X) = 1, f(M) = f(0)(1−M) + f(1)M, and d_{2k−1} = 0. The k = 2 example (P = 3X² − 2X³) was recomputed by hand. Exact matrix test with a non-trivial integer idempotent M, k = 2 and 3, gives the identity exactly, with W_1, W_2, W_3 and S_n nonzero. Coefficient facts verified for k = 2…15. |
| 4 | **(19.2)** (p. 128) | W_i = Σ_{ΣnI=i} multinomial · ∏_{I increasing} W_{I,nI}(M). | 19.1 | **checked**. Inversion reverses order, and the multinomial comes from slot symmetry. Exact test with 3 fast windows: equal. |
| 5 | **Lemma 19.4**, window circuits (p. 128–129) | A window coefficient on r slots with B₀ colours is computed by a multihomogeneous vector circuit of size poly(J₀(r+1)^{B₀}). Paths have length O(r) and edge weight O(r log 2r). | 19.1 | **checked with gap**. The two recursions F_η = −π_{u,|η|}(Σ_{|ρ|>0} C(η,ρ)(−1)^{|ρ|} E_ρ F_σ) and (F⁻¹)_η = −Σ … are correct (re-derived, and the first tested exactly). W_{[a,b)} = F(a)⁻¹F(b) is correct. **Gap (p. 129):** the size and weight bookkeeping ("at most D² recurrence pairs …, weight at most j log(2r)") is a sketch. It is plausible, but I did not reconstruct the circuit node by node. |
| 6 | **Theorem 20.1**, construction of a high digit (p. 129) | For N/2 ≤ j < N, any high seed (Def. 15.3) extends to a full digit circuit (Def. 13.1). This is done by replacing β_j o with z = β_j o − R, where max_σ\|σ(R)\| = o(q^{j/d}) and R mod α^N is known on s₊. | 19.1–19.4, 20.2–20.4, framework, Thm 6.6, Cor. 15.2 | **checked with gap**. Its proof is items 7–16 below, and I followed all of them. Gaps: (a) p. 135, "the excess over the increase in H(T) from adding the pad is **exactly** (log q)∫(Vs−h_U)₊dµ", and the "nominal increment" bookkeeping, rest on §6/§13.3 and [Geom] formulas for independent diagonals (not checked). (b) p. 139, the auxiliary splits of §20.7.1 use ε = exp(−m³), so Cor. 15.2 gives wall points of norm Q^C = exp(O(m³)). That is far outside "QP". The admissibility definition (§5) imposes QP only on *low* data, so this seems allowed, but whether Part III silently needs bounded geometry for all copies should be confirmed. (c) item 15's minor gap. |
| 7 | **(20.1)** (p. 131) | For l ∈ [d₀, 2d₀] and s_i = d₀v/8: l[v/4, 8v] ⊆ [2s_i, 128s_i] ⊂ (s_i, q s_i). | q ≥ 1000 | **checked**. Arithmetic; needs q > 128. |
| 8 | Clock bounds, §20.1 (p. 130–131), unnumbered | On the sectors: Ix gives −s/q² ≤ ℓ ≤ 0; Iy gives ℓ/s ∈ [1, 1+q⁻²]; Iw gives ℓ/s ∈ [1−2/q, 1−1/(2q)]. t is M⁷-Lipschitz on the circle, and cell sampling error is ≤ (mM)⁻²⁰. | Def. 15.3(2) | **checked**. Each bound re-derived from \|Ix\| ≤ g/q² and the seed ratio condition with a_x = max Ix, a_y = min Iy. 100M + 20000M⁴ ≤ M⁷ verified numerically for M ≥ 1000q. Arc length 2π/(2⌈π(mM)³⁰⌉) ≤ (mM)⁻³⁰. |
| 9 | **Budget**, §20.2 (p. 132), unnumbered | The (5.3) budget of the new low signals is ≤ n k m^{2ξ} polylog m ≤ n m^{1+10ξ}. | (5.3), Def. 15.3(4), Z > 2V | **checked**. Σ_{v,d₀} 8/(d₀v) ≈ 32 m^ξ/v₀ = 3200 q k m^ξ, times (1+h_i) = O(m^ξ), times polylog bits, with k = m(log m)³. |
| 10 | **(20.2)** (p. 133) | T_b = Σ a_n S_n + Σ_Keep C_eΦ_e + Σ_Correction C_eΦ_e. There are exp(O((log m)²)) grouped terms, \|C_e\| ≤ exp(O(k log k)), and each term has d_e = 2mD_c scaled letters. | 19.3, (19.2), multilinearity | **checked**. The window of maximal degree has ≥ k/D_f ≥ 2mD_c slots (verified numerically for ln m = 10…100 with q = 1009, ξ = 10⁻⁶). Counts and coefficient bounds re-derived. |
| 11 | **(20.3)** and widths, §20.4 (p. 133–134) | The scalar β_j w becomes β_j w − Σ_b c_b Σ_Corr C_e (β_j/γ^{d_e}) R_e. The multiplier is integral, and each correction is ≤ exp(j log q/d − mη + k polylog m). | (3.10), Cor. 15.2, 19.4 | **checked**. r₀d_e ≤ 2kr₀ = O(m^{1+ξ}(log m)³) = o(N) with N = ⌊m^{1+2ξ}⌋ (p. 86), and j ≥ N/2. (β_j/γ^{d_e}) = (α)^{j−r₀d_e} is an ideal statement, which is enough because β_j need not satisfy β_{j+1} = αβ_j (p. 20). The width propagation (O((log m)⁵) per split, since log Q = O((log m)⁴)) and the sharpened bound (at least m pads per Correction term, so ≤ d_e − m letters L_A on any path) are re-derived. mη ≍ m^{1+ξ} beats k·polylog m asymptotically. |
| 12 | **(20.4)** (p. 135–136) | On E_w = {0.9 ≤ s ≤ 1.1, r/s ∈ Iw}, w, xy and x₊y = Σ c_b b y agree. | Def. 15.3(3), compactification M | **checked**. Slope perturbation (1+M)M⁻¹⁰/(0.9−M⁻¹⁰) < g/(2q) verified, and Iw is separated from Iy by ≥ g/(2q) by seed (2). |
| 13 | **Lemma 20.2**, comparison of the two computations, (20.5) (p. 136–137) | At every P ∈ E_w, the normalized integral output γ^{−d_e}R_e agrees with Σ_{end cells}(Φ_e Dy)_C. | Def. 5.1(1)–(3), 19.4, held ⇒ tag m (Def. 5.3(1)) | **checked** (relative to the framework). The discrepancy identity v_C − D_CΣv = Σ_{B≠C}(D_Bv_C − D_Cv_B) and the recurrence v′ − ṽ′ = (v′ − DΣv′) + T_u(v − ṽ) were verified. The induction gives ℓ ≤ (d*+1)‖ℓ‖/Z, which is < 0.7 ≤ ℓ on E_w. |
| 14 | **(20.6)** and step bound, §20.6.1 (p. 137–138) | Any contributing path has t(C_{h0}) − t(C₀) ≥ 1/(3q). Each sector-letter step changes time by between s(Q)/2 and 2s(Q). | 8, Def. 15.3 | **checked**. Rendered p. 138 to read the fraction correctly. Bounds 0.8 ≤ s, ℓ ≤ 1.2 and ‖P_i‖ ≤ 6M re-derived. Random test (2·10⁵ samples): ratio Δt/s(Q) ∈ [0.833, 1.250] ⊂ [1/2, 2]. Margin 1/(1−1/(2q)) − 1 ≈ 4.96·10⁻⁴ > 1/(3q) ≈ 3.30·10⁻⁴ for q = 1009. |
| 15 | **Lemma 20.3**, Keep terms vanish (p. 138) | For each Keep term, every component of Φ_e Dy has spectrum missing E_w. | 19.2, (20.1), (5.4), product rule (Def. 5.1(2)) | **checked**. Side pieces are excluded by Lemma 19.2 (displacement ≤ v/2 + o(v₀) < v, or ≥ 4v − o(v₀) > 2v). The m middle pieces each pass tag 1 everywhere and avoid the origin, so the product passes tag m everywhere and is 0. Slow terms: displacement < 2kv₀ = 1/(50q) < 1/(3q). |
| 16 | **§20.6.3** cancellation, tag condition (p. 139) | z = Σ ± π(adjusted packets) passes tag m on s = 1. | 10–15, Def. 15.3(1) | **checked**. Permutation entries have spectrum in \|s\| ≤ G/1000. The constants c_b and β_j act as scalars in k, so agreement is preserved. |
| 17 | **Directness in Q**, §20.7.2 (p. 140), unnumbered claim | Σ_C Q_C is direct in Q = S/{known on H₀}, so cell classes do not depend on the splits. The letters give commuting operators on E = ⊕_{i≤2k} E_i. | Thm 6.6 (min, max, convolution, decrease rules) | **checked**. Uses Z ≥ 10‖ℓ‖ and H₀∗H₀ = H₀. |
| 18 | **Lemma 20.4**, displacement of a pad (p. 141) | On E, the block of M_A from cell C to C′ vanishes if \|t(C′) − t(C)\| ≥ v₀. | 17, Thm 6.6, clock Lipschitz | **checked with gap**. Numbers verified (ε = 20M²u⁻³⁵, chord ≤ 2ε, arc ≤ πε, 2u⁻²⁰ + 20πM⁹u⁻³⁵ = o(1/(qk))). **Minor unstated assumption (p. 141):** going from f_C(P′) + f_A(Q) < 10ℓ(P)₊ to ‖Q‖ < ε‖P‖ needs f_C ≥ 0. This is true if profiles are support functions of sets containing O, as in Thm 6.6(1), but it is not stated. Also, A mod α^N being known on max(h_U, Vs) uses a *non-additive* function (residue ↦ chosen representative). That is legitimate only because the residue copy is a relabelled copy of the pad label itself (L_A ≡ A mod α, one representative per residue), which the text does say. |
| 19 | **§20.8**, proof of Theorem 1.1 (p. 142) | Theorems 17.1 + 20.1 ⇒ Theorem 13.2 ⇒ (Section 14) Theorem 5.6: e(T) ≥ (Δ log q/100)A − o(A). Lemma 3.3 + Theorem 5.5 ⇒ e(T) ≤ o(1). Contradiction as A = ⌊√log m⌋ → ∞. | 5.5, 5.6, 13.2, 17.1, 3.3 | **checked as a deduction only**. The logic is valid, and Δ = ½(3/√10 − 2/√5) ≈ 0.02713 > 0 was verified numerically. The inputs (Part III, Thm 17.1, Section 14) are **not checked** (out of range). |
| 20 | **Proof of Corollary 1.2** (p. 142) | ERH for all ζ_K ⇒ zeros of finite-order Hecke L-functions and zeros and poles of Artin L-functions in the strip lie on ℜs = ½. | Thm 1.1, class field theory, Brauer [Br], [Neu] | **checked**. Standard: ζ_K = ∏_χ L(s,χ), all factors holomorphic in the strip; omitted Euler factors vanish only on ℜs = 0; Brauer induction with integer exponents. |
| 21 | **Corollary A.1**, primes in short intervals (p. 142–144) | Assuming Theorem 1.1: (1/δ_C)Σ_{𝔭∈P_C} w((N𝔭−x)/(ηx)) log N𝔭 = ηx∫w + O_w(√x(H_L + n_L log(1/η))). Hence #{𝔭 ∈ P_C : x < N𝔭 < x+h} ≫ δ_C h/log 2x for h ≥ c√x(H_L + n_L log(x/h)), and for h = x it suffices that x ≥ c²H_L². | **Theorem 1.1 (explicitly, p. 143)**, [LO] Lemma 4.1 and 5.4, conductor–discriminant formula | **checked**. Deuring reduction to U = ⟨g⟩; lift count \|Z_G(g)\|·1_C = δ_C⁻¹1_C; zero density from Re Ξ′/Ξ(2+it) with each nearby zero ≥ 2/5 > 1/5; Mellin bound (1+η\|t\|)⁻³; line ℜs = −½; deletion of prime powers and ramified primes, with the positivity argument when x < H_L² (that regime is vacuous for the counting statement, since then c√xH_L > x ≥ h). Rendered p. 143: D(s) uses the **conjugate** χ̄(g), as orthogonality requires (the text extraction had dropped the bar). |

**Totals:** 21 items (16 numbered statements or equation blocks and 5 substantive unnumbered claims). **Checked: 18.** Item 13 is checked relative to the framework definitions, and item 19 only as a deduction from out-of-range inputs. **Checked with gap: 3** (items 5, 6, 18). **Not checked: 0** inside the range. The out-of-range dependencies are listed as "not checked" in item 19.

### Suspected errors
- **No mathematical error found** in pp. 124–145.
- Minor presentation points, not errors:
  - p. 141: nonnegativity of the profile f_C is used but not stated (item 18).
  - p. 139: the auxiliary splits produce non-QP geometry, exp(O(m³)). This should be confirmed as harmless for Part III (item 6b).
  - Notation is heavily overloaded: η (r₀log q/d in §20.4, interval ratio in App. A, count vector in 19.4); M (letter, seed bound, compactified plane); H (functional, band, profile H₀); k (filtered-power exponent, then fast-slot count).
- **Effectivity remark (not an error):** several steps need m^ξ ≫ (log m)^C with ξ = δ/1000 < 10⁻⁶. For example mη ≫ k·polylog m (p. 134) first holds around ln m ≳ 10⁸ (computed). The argument is purely asymptotic, which is legitimate for a contradiction proof, but no step can be tested at realistic sizes.

---

## 2. What Part VI does in excluding an off-line zero

The proof (p. 12–13, Fig. 2.2; p. 36–37, §5.4) compares two bounds on one quantity, the **excess per output**

  e(T) = (J(T⁺) − H(T) − B_low)/n  (5.1, p. 33).

- **Upper bound (uses the zero), Theorem 5.5 (Part III):** if ERH fails, Lemma 3.3 gives regular data with the prime excess (3.4), Σ_{sp/X∈L°} d_p log p · (Frobenius weight) ≥ log q/d + m^{−1+ξ} for all s ∈ H. Then every *admissible* family has e(T) ≤ o(1).
- **Lower bound (no primes used), Theorem 5.6 (Parts IV–VI):** for any regular data there is an admissible family with e(T) ≥ (Δ log q/100)·A − o(A), with A = ⌊√log m⌋ and Δ = ½∫₂³ dt/(1+t²)^{3/2} (p. 36).

Together these give (Δ log q/100)A − o(A) ≤ o(1), which is impossible as A → ∞ (p. 142, §20.8).

**Where Part VI sits:** Theorem 5.6 is proved in Section 14 by combining independent digit circuits, one for each position j ∈ [m, N) with N = ⌊m^{1+2ξ}⌋ (p. 86). Theorem 13.2 (p. 89) asks for a full digit circuit (Def. 13.1, p. 88) at each j. Each circuit must have four properties:
1. **Tag:** h(z) passes tag m at s = 1. This is the multiplicity m that the prime side needs.
2. **Initial values:** J(T*) ≥ H(T) + B − O(n/R).
3. **Free correction:** z − β_j o mod α^N is known on F.
4. **Residue read:** reading o mod α gains n(τΔ log q − O(1/R)).

Theorem 17.1 (Part V) provides the low digits j < N/2 and, for high j, only a **seed** (Def. 15.3). The seed has property 4 but only q factors, so it lacks the tag property. Part VI (Theorem 20.1) upgrades each seed to a full circuit:

- **Multiplicity (§19, §20.3–20.6).** Each packet w ≈ x·y is written via bits b of x₊. The bit identity (19.1) rewrites T_b as slow terms, plus terms with ≥ k = ⌈m(log m)³⌉ "fast" slots. Fast means an average angular-clock displacement ≥ v₀ = 1/(100qk) per factor. Slow terms cannot reach the output sector, since they move the clock by < 1/(50q) while ≥ 1/(3q) is needed (20.6). In a window [v, 2v) one substitutes b = (γb+A)/γ − A/γ, with γ = β_{r₀}, r₀ = ⌊m^ξ⌋, and A a bounded "pad". "Keep" terms have ≥ m factors γb+A, and these give m tags through the low-signal bands (20.1), so they vanish at the target (Lemma 20.3). The remaining "Correction" terms are subtracted. Hence z = β_j o − R passes tag m.
- **Size (§20.4).** Each Correction term has ≥ m pads, so ‖R‖ ≤ q^{j/d}·exp(−m^{1+ξ}log q/d + m polylog m) = o(q^{j/d}). The width bound (5.2) of the output survives. Clearing the γ-denominators needs β_j/γ^{d_e} to be integral, which holds because r₀d_e = o(N) ≤ 2j. **This is why the method is confined to high digits** (p. 133).
- **No cost at q (§20.7).** Modulo α^N, once the pad residues are copied at VD, each pad can move the clock by < v₀ (Lemma 20.4). The window containing it is therefore zero (Lemma 19.2), so R is "known" for free on s₊ and property 3 holds. Properties 2 and 4 are inherited from the seed up to O(n/R).

So Part VI contributes **no inequality about primes or zeros**. It supplies the high-digit half of the unconditional lower bound e(T) ≥ cA. Its correctness is necessary but far from sufficient. The decisive step that turns a zero into a contradiction is Theorem 5.5, together with the claim that the admissibility test of Def. 5.3 is both (i) strong enough for Part III's local p-adic estimates and (ii) weak enough to be met by the construction. Part VI is precisely where (ii) is verified for high digits. I found the verification consistent with the definitions as stated.

---

## 3. Plain-language account (first course in analytic number theory)

**The overall plan.** Classical analytic number theory shows that a zero ρ = β + iγ of ζ with β > ½ makes the primes irregular: sums such as Σ_{x<p≤qx} (log p)/p oscillate around log q by roughly x^{β−1}, much more than the x^{−1/2} that RH allows. The paper turns this round. It builds an auxiliary algebraic object and proves two things. First, the primes can only "pay" for that object if their sums never exceed log q by more than a tiny amount. Second, the object really exists and costs more than that tiny amount. So an RH-violating excess would have to be both present and absent.

The model is Stepanov's and Bombieri's proof of the Riemann hypothesis for curves over finite fields. There you build a nonzero function vanishing to high order r at every rational point. Its pole order then bounds r × (number of points). The integer analogue of "vanishing at p" is "divisible by p". The analogue of "pole order" is log |n|, and the product formula Σ_p v_p(n) log p = log |n| replaces "zeros = poles". The paper replaces the single integer n by a *tensor*, an array of numbers. In place of log |n| it uses functionals H and J from Strassen's theory of asymptotic spectra of tensors, as extended in OpenAI's own preprints [Geom], [ATG] and [ACH], where tensor indices sit at points in a plane.

**The two sides.** The "prime side" (Part III) shows that if the primes in a range near X had an RH-violating surplus, every suitably tested tensor family would have excess e(T) ≤ o(1). The "construction side" (Parts IV–VI) builds a family with e(T) ≥ c·A, where A ≈ √(log m) is the number of extra base-q digits. To be admissible, the family must give each output "multiplicity m" at the test primes. The paper calls this passing m "tags". The idea mirrors Bombieri's function being an r-th power.

**What Part VI does.** Outputs are built digit by digit in base q (more precisely, base α, a prime above q). For the top half of the digit positions, the earlier construction (Part V) gives the right "information" at q but not enough multiplicity at the test primes. Part VI repairs this with three ideas.

1. *An angular clock.* Each signal carries a "momentum" in the plane. A cleverly chosen function of direction t(P) acts like a clock: multiplying by a factor advances the clock by roughly that factor's horizontal momentum. To reach the output region the clock must advance by ≥ 1/(3q).
2. *A bit identity.* A bit b (0 or 1) satisfies b = b^k, but naively one factor could take all the momentum and supply only one tag. Using a polynomial P with P ≡ 0 mod X^k and P ≡ 1 mod (1−X)^k (the upper half of a binomial expansion), and an exact factorization of the multiplication series by "speed" (Lemmas 19.1–19.3), the authors show this: every term that can reach the output either has many fast factors, or moves the clock too little. Many fast factors means many tags.
3. *Pads.* In the fast factors they write b = (γb+A)/γ − A/γ with γ a large power of α and A small. Terms with many γb+A factors give all m tags automatically. Terms with many A's are tiny in absolute value, because each A/γ is small, so they can be subtracted without spoiling the size bound. And once A's residue is revealed, they are "free" at q, because a revealed pad cannot move the clock. The subtraction needs to divide by powers of γ, which works only when the digit position j is large. Hence the name "the high digits".

I checked the algebra of ideas 1–3 line by line and with exact computer tests. It holds up. What Part VI does *not* do is touch the primes. Whether the whole proof is right depends on Part III and on the new, unrefereed tensor theory.

**Appendix A** goes the other way. *Assuming* the theorem (all zeros on the line), a standard explicit-formula argument gives primes of any Chebotarev class in intervals [x, x+h] with h ≈ √x log(discriminant · x). The proof says outright that it uses Theorem 1.1, and nothing earlier in the paper cites it. It matches known GRH-conditional results (Lagarias–Odlyzko 1977; least prime in a class ≪ (log D_L)²). Unconditionally, nothing like this is known: even for ordinary primes, the best unconditional result is intervals of length x^{0.525} (Baker–Harman–Pintz).

---

## 4. Appendix A and circularity

- The input is Theorem 1.1, stated on p. 143 ("we obtain from Theorem 1.1 Σ_ρ |x^ρ M(ρ)| ≪ √x(H_L + n_L log(1/η))"). Without it, the zero sum is only ≪ x^{β_max}·(…), and the result fails at this strength.
- **Not used upstream:** a search of the whole text finds "Corollary A.1" and "Appendix A" only in the table of contents and in the appendix itself. The prime-excess side (§3, Lemma 3.3) uses its own explicit formula (3.8) in the *opposite* direction: an off-line zero gives an excess.
- **Verdict:** RH-strength, explicitly conditional on the paper's main theorem, and downstream only. **No circularity.**

---

## 5. References: what is imported

**OpenAI preprints, unrefereed, "OpenAI Math Release" identifiers, Nov–Dec 2026.** These carry essential load:
- **[Geom]** "Euclidean geometry in the asymptotic spectrum of tensors" (24 Nov 2026). It defines the geometric tensor functional H itself. Used: Thm 1.1 and 5.3 (half-perimeter formula, used for J and H values, Lemma 16.2); Lemmas 2.1–2.3 (Zariski closure, extension of spectral points); Prop. 3.3, Cor. 3.4, Thm 4.3 (plane extension preserving J, behind the reflection Corollary 16.9); Prop. 5.2; proof of Lemma 4.4; Section 2 (spectral spaces). **Essential.**
- **[ATG]** "Arithmetic tensor geometry" (11 Dec 2026, same day). Used: definition of tensor restriction (§§1.1, 3.1); the bound on the increase from a copy (§A.1, (A.3)); Gaussian cut formula for abelian codes (Thm A.1); exterior-algebra calculations (App. B). **Essential.**
- **[ACH]** "Adelic comparison for tensors and Hodge filtrations" (11 Dec 2026, same day). Theorem A.1(1)–(3), §A1 gives the global functional H_E with local functionals P_w satisfying the tensor product formula (2.6) (Theorem 4.2), plus §§B7–B8. **Essential: this is the "product formula for tensors" on which the whole arithmetic upper bound rests.**
- **[HC]** "Circuit lower bounds for Hamiltonian cycle and the permanent" (24 Nov 2026). Proof of its Lemma 2.2 is used for widths on convex regions (Lemma 16.2). Supporting.
- **[MM]** "The matrix multiplication exponent is nine fourths" (24 Nov 2026). Illustration only (§2.4). It claims ω = 9/4 by a lower-bound method, itself an extraordinary and unrefereed claim. Not used logically.
- **[QRH]** "The Quasi-Riemann Hypothesis: a zero-free half-plane Re s > 7/8" (30 Sep 2026). Cited as earlier work. Not used.

**Other recent or unrefereed items:**
- [Zho] H. Zhou (preprint 2026), §3.2: remark on binary diagonals. Supporting.
- [Lü] H. Lü, arXiv 2610.18914: Prop. 2.1. Supporting.
- [CHNVZ] Christandl et al., STOC 2025: closed sublevel sets of spectral points. Supporting, refereed.

**Competing claims, cited but not used:** [Alp] Alpöge's announcement of GRH via Claude (Nov 2026); [AlpS] a Lean "statements only" archive, ExtendedRiemannHypothesis.lean; [Twe] Alpöge et al., 41 Lean statement files, draft 0.5 (7 Dec 2026); [Ax] Axiom Math report on ERH for totally real fields; [Liu] B. Liu, arXiv 2612.00545 (totally real and CM fields). **No Lean formalization of this paper is cited or claimed.** The only Lean items cited belong to other parties' announcements, and they are statements only.

**Classical inputs, standard:**
- [LO] Lagarias–Odlyzko: Deuring reduction Lemma 4.1, zero-density Lemma 5.4, conductor–discriminant.
- [Heil], [Sta], [FM]: Heilbronn characters and Foote–Murty, in §3.
- [Art24], [Br], [Neu], [Che], [Hec], [Ded]: Artin, Brauer, Neukirch, Chebotarev, Hecke, Dedekind.
- [Bom], [Ste]: Bombieri, Stepanov (the model).
- [Str]: Strassen (the spectrum).
- [Dw], [ArHa], [Hes]: Dwork splitting, Artin–Hasse exponential, Witt vectors (local p-adic estimate).
- [EGK], [DKSS], [Hall], [Edm], [Hoe], [BT], [BH], [IK], [Mer], [Rie].

---

## 6. Tests run (all exact unless stated)

The scripts are in `<project>\16_RH_check\partVI_appA_tests\`:
- `lemma19.py`: Lemmas 19.1, 19.2 (both sides plus a control), 19.3 (k = 2, 3), and (19.2), with integer block matrices over 4 cells. All True.
- `extra.py`: nontriviality of S_n and W_i, the Lemma 19.4 recursion for F_η, and Lemma 19.3 coefficient facts for k ≤ 15. All True.
- `constants.py`: Δ, the Lipschitz bound, (20.1), the step-time ratio (random, floating point), the (20.6) margin, the slope perturbation, k/D_f ≥ 2mD_c, and the m^ξ vs (log m)⁴ crossover. All hold. The crossover is at ln m ≈ 10⁷–10⁸.

Page renders were used to confirm χ̄(g) in D(s) on p. 143 and the time-change formula on p. 138.
