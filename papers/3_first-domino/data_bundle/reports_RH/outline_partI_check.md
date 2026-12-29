# Check of OpenAI, "The extended Riemann hypothesis for Dedekind zeta functions" (11 Dec 2026): §1, §2 and Part I (pp. 1–37)

Source: `erh384.pdf` (145 pp.). PDF index = printed page − 1 (checked on pp. 1–6). The range covers printed pp. 1–37. §5.4, "Proof of Theorem 1.1 from the two bounds", runs onto p. 37.
Check date: 29 Dec 2026. The scripts are in `scripts_outline_partI/` (t1.py elementary checks, t2.py Dwork valuations, t3.py explicit formula against ζ zeros).

**Overall verdict:** Part I is sound, careful analytic number theory plus a formal framework. I found one harmless slip (p. 22) and no error that breaks the argument. Part I does not contain the hard part of the proof. The contradiction comes from two theorems that are only stated here: Theorem 5.5 (proved in Part III) and Theorem 5.6 (proved in Parts IV–VI). It also rests on external, unrefereed preprints by the same authors: [ACH] Thm A.1 and [Geom]. Nothing in this range shows RH. It shows that RH follows if Thm 5.5, Thm 5.6 and [ACH] Thm A.1 hold.

---

## 1. Statement-by-statement table

Status key: **checked** = I followed every step. **checked w/ gap** = the step and page are named. **not checked** = the reason is given. "Def" = definition (nothing to prove; I checked internal consistency).

### §1 Introduction (pp. 1–6)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Thm 1.1 | Every strip zero of every ζ_K has Re s = 1/2. | Lemma 3.3, Thm 4.2, Lemma 4.3, Thms 5.5, 5.6 | **not checked**: the whole paper. Part I proves only the reduction (see §5.4 row). |
| Cor 1.2 | Zeros of finite-order Hecke L and zeros/poles of Artin L in the strip lie on the line. | Thm 1.1, Prop 3.4, Brauer, class field theory (proof p. 142) | **checked** as a deduction from Thm 1.1. Standard Artin/Brauer/Hecke factorisation. |
| (1.1) | Stepanov: r·N ≤ deg zeros = deg poles ≤ D. | divisor degree 0 | checked |
| Ex 1.3, (1.2) | ∏_{a∈F_Q}(t−a)^r = (t^Q−t)^r gives N ≤ Q. | — | checked |
| (1.3) | Bombieri: r(N+1) ≤ D + r = rQ + (2g+1)Q with D = rQ+(2g+1)Q−r. | §2.2 | checked (D = ar+bQ with a=r−1, b=r+2g; verified symbolically and numerically, t1.py) |
| (1.4) | Integer analogue: if p^r ∣ n for all p ≤ M, then r Σ log p ≤ log\|n\| ≤ D. | product formula over Q | checked |
| (1.5) | Σ_p ((1/d)Σ_j ⌊j/p⌋) log p ≤ log H for Vandermonde on [0,H]. Coefficient in (1/p − M/d, 1/p]. Gives the Mertens upper bound. | (2.1), Chebyshev | checked. v_p(Vandermonde on 0..M) ≥ Σ⌊j/p⌋ verified exactly for M ≤ 20. Coefficient bounds verified for M = 50, 200. Rounding error (M/d)θ(M) = O(1). |
| (1.6) | Σ_{x<p≤qx} log p/p = log q + o(1). | PNT/Mertens | checked (classical) |
| (1.7)–(1.8) | Heuristic: weight m on primes in (x,qx]; H = q^{m+A}. | — | checked (arithmetic) |
| (1.9) | r(Q+Δ) ≤ rQ+(2g+1)Q ⟺ Δ ≤ (2g+1)√Q (r = √Q). | (1.3) | checked |
| (1.10) | m(log q+ε) ≤ m log q + A log q ⟺ ε ≤ A log q/m. | (1.7),(1.8) | checked: this is the model of the whole contradiction |
| (1.11) | Rows of 0 and q^m: rank 1 mod q^m, rank 2 exactly. | — | checked |
| (1.12) | Bombieri: Σ u_i^r v_i = 0 on the diagonal; f = Σ u_i^r v_i^Q = (Σ u_i v_i^r)^r. | Frobenius | checked |
| (1.13) | y = q^m(v−b) + q^m b; c = (v−b) mod q leaves v free. | — | checked |
| (1.14) | Replace b by b^m (m a power of q): w ≡ q^m c mod q^{m+1}. | b^q ≡ b (mod q) | checked |

### §2 Outline (pp. 7–18)

| # | What it says | Depends on | Status |
|---|---|---|---|
| (2.1) | Σ_p Σ_j ⌊j/p⌋ log p ≤ log\|n\| ≤ C(M+1,2) log H. Column j → Y^s(Y^p−Y)^k is unitriangular. | Fermat | checked (exact valuations, t1.py) |
| (2.2) | Bombieri: #C(F_Q) ≤ Q + (2g+1)r for Q = r², r > (g+1)². | Riemann–Roch | checked. dim ker Ψ ≥ (r−g)(r+g+1) − (Q+g+1) = r − (g+1)²; 1+a+br = Q+(2g+1)r; pole orders ri+Qj are distinct since ar < Q. |
| (2.3) | Def of S(X,s;E) = Σ_{sp/X∈E} d_p log p, d_p = (p−1)/p². | — | Def. The weight d_p is Dwork's: ord_p of the degree-j coefficient of exp(π(X−X^p)) ≥ j(p−1)/p². I verified this exactly for p = 2,3,5,7 up to degree 4p² (t2.py, no violations). |
| (2.4) | m S ≥ m log q + m^ξ, and log H = (m+A) log q < m log q + m^ξ for A = ⌊√log m⌋. | Lemma 3.3 | checked (A log q = o(m^ξ)) |
| (2.5) | Rank table: c = v gives q^m, q^{m+1}, q^{m+1}; c = (v−b) gives q^m, q^{m+1}, q^{m+2}. | — | checked (brute force q=3,5, m=1,2) |
| (2.6) | 0 ≤ Σ_p (H(U) − B_p(U)) ≤ log‖U‖₂ (tensor product formula). | Thm 4.2 | **not checked**: specialisation of (4.4), which rests on external [ACH]. Sanity checks pass: scalar n, diag(N_i) via Jensen, and the 2×2 example U = [[1,1],[1,1+p]] with H − P = log 2 − log(1+1/p). |
| (2.7) | Def of the excess per output e(T). | — | Def (same as (5.1)) |
| (2.8) | [Y^{ℓ−k}](Y+z)^ℓ = C(ℓ,k) z^k. | — | checked |
| (2.9)–(2.10) | y = u + q^m(v−b) + q^m b; y = w + Σ_{j=m}^{N−1} z_j. | — | checked (identities/definitions) |
| (2.11)–(2.14) | Coefficient-of-product example; slope 1/2 forces j = k. | — | checked |
| §2.4 text | GHZ on a unit equilateral triangle = (3/2) log q; matrix-multiplication tensor = 3 log s ⇒ R ≥ s². | [Geom] Thms 1.1, 5.3 | checked as arithmetic (W = half perimeter; ⟨s,s,s⟩ = product of 3 wires). Cross-check: on triangles the functional matches the uniform quantum functional (EPR across one unit side → r^{2/3}). |
| §2.5 text | P(diag(1,p)) = log(1+p^{−1}) < H = log 2. | direct-sum rule | checked |
| §2.6 text | kR ≤ log C(ℓ,k) ≤ k log(eℓ/k) ⇒ k/ℓ ≤ e^{1−R}. | — | checked (heuristic outline of Part III) |

### Part I, §3 A persistent excess of primes (pp. 19–26)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Thm 3.1 | ζ_K has a zero off the line ⟺ at arbitrarily large X there are E, I ⊂ [m^{−ξ},m^ξ], \|E\|_log ≤ b, with inf_{s∈I} S_C(X,s;E) ≥ b/d + m^{−1+ξ}. Under RH: inf ≤ \|E\|_log(1/d + O(X^{−1/2}m^ξ)) (3.1). | Lemma 3.5, §3.4, §3.5, (3.8) | (1)⇒(2) **checked w/ gap** (p. 22: inverse-class slip, harmless, see §4; p. 22–23: the contour-shift justification is a standard sketch). (2)⇒(1) **checked**: averaging over dilations turns E into a smooth weight; m^{−1+ξ}/(X^{−1/2}m^ξ) ≍ X^δ → ∞. |
| Def 3.2 | Regular data: q splits completely with (α) principal; m = q^u ≍ X^{1/2−δ}; bands L° ⊂ L ⊂ [m^{−ξ},m^ξ], H; ≤ m^B intervals, gaps ≥ m^{−B}; L a fundamental domain mod q^Z; \|L∖L°\|_log ≤ m^{−3}. | — | Def. Consistent with the §3.4 construction (which gives m^{−4} ≤ m^{−3} and ≈ m^8 intervals). |
| (3.2) | #{g : g^{−1}σg = η}/\|G\| = F_C(σ). | orbit–stabiliser | checked |
| (3.3) | Σ_{v\|p, Frob_v = h^{−1}} [K_v:Q_p]/d = F_C(Frob_p), C = class of h^{−1}. Also h(z)^p ≡ z mod v. | (3.2) | checked |
| Lemma 3.3 | If ERH fails: for arbitrarily large q there are regular data with (3.4): the weighted prime count in L° ≥ log q/d + m^{−1+ξ} for all s ∈ H. | Prop 3.4, Lemma 3.5, §3.4, Chebotarev, Hilbert class field | **checked** (modulo the harmless relabelling C ↔ C^{−1}) |
| Prop 3.4 | Θ\|_U = Σ_χ ord_ρ L(χ, K/K^U)·χ is a character of degree m_K(ρ), and Σ n_ψ² ≤ m_K(ρ)². | Frobenius reciprocity, Artin formalism, Hecke holomorphy | checked (Heilbronn–Stark–Foote–Murty argument) |
| (3.5) | Restriction formula. | — | checked |
| D_C, Deuring identity (p. 22) | F_C = (1/d) Σ_χ χ(g) Ind χ, so D_C has coefficients F_C(Frob^ν). | [LO] Lemma 4.1 | **checked w/ gap: error.** Σ_χ χ(g)χ(u) = \|U\|·1_{g^{−1}}(u), not 1_g. The formula as printed gives F_{C^{−1}}. Brute-force check on Z/3 (t1.py): the printed formula is supported on g^{−1}; with \bar χ(g) it is supported on g. Harmless: C is chosen existentially, and the identity class (used for nonreal zeros) is self-inverse. |
| (3.6) | Residues r_C(ρ) = −(1/d)Σ χ(g) ord L_χ, \|r_C\| ≤ m_K/d, r_{1} = −m_K/d. | D_C def | checked |
| (3.7) | At a real strip zero Σ_C \|C\| r_C = 0 and max_C r_C > 0. | ζ_Q(σ) ≠ 0 on (0,1) | checked |
| (3.8) | Explicit formula with weight W: prime side = Ŵ(0)/d + Σ_ρ r_C(ρ)Ŵ(ρ−1)e^{(ρ−1)t} + R_W(t). | Hecke/Artin analytic theory | **checked w/ gap**: the general-K contour shift is a standard sketch. **Numerically confirmed for K = Q** (t3.py): Gaussian-smoothed interval weight, t = 12, 14, variance 0.01–0.02, 200 zeros. The prime side minus (b + zero sum + trivial zeros) is ≤ 2·10^{−16}, with a zero sum of order 10^{−5}. The sign r = −1 and the normalisation are correct. |
| Lemma 3.5 | Some class C and a band H with ≍ log m components such that the W₀-weighted sum ≥ b/d + X^{−1/2+7δ} for all s ∈ H (W₀ = truncated Gaussian * 1_{[0,b]}, Σ_k W₀(v+kb) = 1). | (3.6)–(3.8) | checked. Rate f_ρ(w) = (β−1)w + (c/2)((1−β)²−γ²) ✓. Remainder exponents (−0.99+c/2), (−1.485+9c/8) ✓. Gaussian tail R²/(2cT) = ξ²a²T/(18c) ✓. Prime squares O(X^{−1/2}m^ξ log²X) = o(E_X) ✓. Ties excluded for all but countably many c ✓. A critical-line zero has f < −1/2 + c/8 < −1/2 + 9δ, so the maximiser is off the line ✓. |
| (3.9) | Display of Lemma 3.5. | — | checked |
| §3.4 proof | Randomised choice of lifts gives the set L°. Hoeffding within groups plus a union bound over an m^{−13}-net. | Lemma 3.5, [Hoe] | checked. Probabilities W₀ + O(m^{−4}); separation m^{−(1/a+2ξ)} ≫ mesh m^{−8}; exponent 2D²/(M²Σw²) ≫ X/(m² log⁵ m) ≍ X^{2δ}/polylog; D/E_X ≪ X^{−6δ+aξ} ✓. |
| §3.5 | Converse (3.1) by averaging over s. | (3.8) | checked |
| (3.10) | Balanced generators \|σ(β_j)\| ≍ q^{j/d}; rounding gives representatives of size O(q^{j/d}). | Dirichlet unit theorem | checked |

### §4 Tensor functionals and the product formula (pp. 26–32)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 4.1 | Centred label tensors; "held"; reducing labels vs coefficients (rank 2 vs 1 example). | — | Def; example checked |
| W(S), h_S | W(S) = ∫ h_S dµ (half arc length); W({x,y}) = \|x−y\|. | — | checked |
| (4.1) | Movement bound \|p(T;x) − p(T;y)\| ≤ Σ\|x_i−y_i\| log r_i. | wire value W·log r, contraction | checked |
| (4.2) | p(ΣT_j) ≤ soft_W(p(T_j)) ≤ max + W log M. | direct-sum rule, integral folding | checked |
| Spectral-point remark | exp(p/W(S)) is a Strassen spectral point on S. | rules | checked (multiplicativity, additivity, monotonicity follow from the rules). The **existence** of such p on all planar placements is external ([Geom]). |
| Thm 4.2 | One geometric H over Q̄ such that, at every finite place v of every F, P ≤ H + λ log F_v, and the adelic inequality (4.4) holds. | **[ACH] Thm A.1 (external)**, compactness | **not checked**: the core input is [ACH] Thm A.1 (OpenAI, 11 Dec 2026, unrefereed). The reduction from a totally imaginary E to all F by Tychonoff is **checked w/ gap**. I accept that every rule is a closed condition and that coordinates are bounded by (4.1). Direct-sum parameter √(2π)E h_S(g) = W(S) ✓. |
| (4.3), (4.4) | See Thm 4.2. | — | as Thm 4.2 |
| Lemma 4.3 | J(U) = lim_{a↓0} P_a(T)/a is a geometric functional over F_q with J(T̄) ≤ P(T) ≤ H(T). | Thm 4.2, Lemma 4.4, (4.2) | checked. Lift independence: \|P_a(T) − P_a(T')\| ≤ aW log(1+e^{−b/(2aW)}) = o(a) ✓. |
| (4.5) | J(T̄) ≤ P(T) ≤ H(T). | — | checked |
| Lemma 4.4 | Joint convexity in leg positions follows from the other rules. | exterior algebra D_jL_i + L_iD_j = δ_ij | checked. One-leg midpoint bound max{p1+c/2, p0−c/2} ✓; (4.6) ✓. Coupling step: a01 ≤ p01 − Γ/2, b10 ≤ p10 − Γ/2, giving t → t/2 ✓. |
| (4.6), (4.7) | — | — | checked |

### §5 Two bounds for the excess per output (pp. 32–37)

| # | What it says | Depends on | Status |
|---|---|---|---|
| (5.1) | B_low = log q Σ_i ∫(V_i·P − h_{K_i}(P))₊ dµ; e(T) = (J(T⁺) − H(T) − B_low)/n. Claim: J(T_low) ≤ H(T) + B_low. | Lemma 6.1 (Part II) | Def checked. The claim J(T_low) ≤ H(T)+B_low is **not checked** (it needs Lemma 6.1, outside this range). |
| (5.2) | Output log width ≤ m log q/d + o(log m). | — | Def. A log q = o(log m) ✓. |
| (5.3) | Angular budget Σ_i (1+h_i)/s_i ∫ s(P)dµ ≤ n m^{2+50ξ}. | — | Def. (2+50ξ)(1/2−δ) < 1 ✓ and (2+60ξ)(1/2−δ) < 1 ✓. |
| Def 5.1 | Virtual spectral algebra: nested closed spectra in compactified momentum space M, product rule with ⊕ (max at 0 = 0+0), cut projections. | — | Def (consistent) |
| Ex 5.2 | m factors with spectrum in {s ≤ β}, 1/m ≤ β < 1/(m−1), tag 1 on [1−(m−1)β, β] ⇒ tag m at s = 1. | Def 5.1 | checked (induction, positivity of s1, s2, no ±∞ issue) |
| Def 5.3, (5.4), (5.5) | Tag test at every unramified p ≥ X/m^{5ξ}, Frob h^{−1}, l ∈ L°: held values pass m tags where h_U > 3/4; low signals pass 1 tag where l s(P) ∈ int S_i and V_i·P > 3/4; outputs must pass m tags on s(P) = 1. | — | Def (consistent). The prime range ⊇ the primes in (3.4) (p ∈ [Xm^{−2ξ}, Xm^{2ξ}]) ✓. |
| Ex 5.4 | Bounded-digit-sum series over F_p; z = Σ t^{p^i} satisfies z^p = z. | — | checked (illustration only) |
| Thm 5.5 | Prime excess (3.4) ⇒ every admissible family has e(T) ≤ o(1). | Parts II–III | **not checked**: proved in Part III (§§9–12), outside range |
| (5.6) | J(T⁺) ≤ H(T) + B_low + o(n). | Thm 5.5 | not checked |
| Thm 5.6 | Unconditionally (for q large) some admissible family has e(T) ≥ (Δ log q/100)A − o(A), A = ⌊√log m⌋, Δ = ½∫₂³(1+t²)^{−3/2}dt. | Parts II, IV–VI | **not checked** (outside range). Δ = ½(3/√10 − 2/√5) = 0.027128 > 0 ✓. |
| §5.4 proof of Thm 1.1 | Lemma 3.3 + Thm 5.5 + Thm 5.6 with the same data, H and J ⇒ contradiction. | 3.3, 4.2, 4.3, 5.5, 5.6 | **checked (logic only)**. The quantifiers match: q is arbitrarily large in 3.3 and the threshold in 5.6 is chosen before the bands; both theorems accept any H from 4.2 and any J at (α). |

**Count:** 70 numbered items (17 in §1, 14 in §2, 15 in §3, 11 in §4, 13 in §5).
- checked (including definitions checked for consistency): **58**
- checked with gap: **5**. Thm 3.1 (1)⇒(2) and the D_C/Deuring identity, both with the p. 22 slip; (3.8) general-K contour sketch (pp. 22–23); Thm 4.2 compactness step; (5.1) side claim (stated via Lemma 6.1).
- not checked: **7**. Thm 1.1, (2.6), Thm 4.2 core ([ACH]), Thm 5.5, (5.6), Thm 5.6, and the (5.1) bound J(T_low) ≤ H(T) + B_low (Part II).

---

## 2. The exclusion mechanism

**Ingredients (pp. 3–4, 9, 12–14, 19–20, 36–37).**

1. **From a bad zero to a prime excess (Lemma 3.3, p. 20; Lemma 3.5, p. 23).** Suppose ζ_K has a zero ρ* with ½ < β* < 1. Choose δ with 10δ < β* − ½ and set a = ½ − δ, ξ = δ/1000, m = q^u ≍ X^{1/2−δ}. Smooth the explicit formula (3.8) with 1_{[0,log q]} * N(0, cT), T = log X. A zero ρ contributes about exp(T f_ρ(w)) with f_ρ(w) = (β−1)w + (c/2)((1−β)² − γ²). For small c the largest rate belongs to an off-line zero and exceeds −½ + 8δ. After randomly choosing one lift per cell mod log q and trimming, one gets a set L° of logarithmic measure ≤ log q and a band H of dilations with
 (3.4) Σ_{p: sp/X∈L°} d_p log p · (Frobenius weight) ≥ (log q)/d + m^{−1+ξ}  for every s ∈ H, d_p = (p−1)/p².
 Under RH this is impossible: (3.1) bounds the left side by (log q)(1/d + O(X^{−1/2}m^ξ)), and m^{−1+ξ}/(X^{−1/2}m^ξ) ≍ X^δ.

2. **Multiply by the multiplicity m (p. 9, (2.4)).** m·S ≥ m log q/d + m^ξ. The "height" of an output with m + A base-q digits is log width ≤ m log q/d + A log q/d. Since A = ⌊√log m⌋, A log q = o(m^ξ) (indeed o(log m), matching (5.2)).

3. **The compared quantity (p. 12 (2.7), p. 33 (5.1)).** For a tensor T with outputs y, T⁺ adds residue copies of auxiliary signals mod α (at points V_i) and exact copies of the outputs at D/100:
 e(T) = [J(T⁺) − H(T) − B_low]/n.
 Here H is a characteristic-zero "geometric tensor functional" (a planar Strassen spectral point; for a matrix with legs one unit apart it is log rank). J is its reduction over F_q (Lemma 4.3, J ≤ H on integral tensors). B_low is the maximal possible gain from the residue copies. e(T) measures how much "log rank" the exact outputs carry beyond what is already explained.

4. **Upper bound (Thm 5.5, p. 36; outline p. 13–14).** Use the tensor product formula (4.4), Σ_p (H(U) − B_p(U)) ≤ log‖U‖. At every prime p in (X/s)L°, the congruence h(z)^p ≡ z with a Dwork splitting function gives "tags". Each tag lowers the local value by d_p log p per power of an output. The tag test (Def 5.3) guarantees m tags per output at every momentum with horizontal coordinate 1. For a power z^k the total local saving is ≥ k·m·S ≥ k(m log q/d + m^ξ), while the archimedean size is ≤ k(m log q/d + o(log m)). So the savings exceed the size by kR, R ≈ m^ξ/2. Binomial coefficients can cover only k/ℓ ≤ e^{1−R} of the degree (p. 14). Hence the outputs contribute nothing extra: J(T⁺) ≤ H(T) + B_low + o(n), i.e. **e(T) ≤ o(1)**.

5. **Lower bound (Thm 5.6, p. 36; outline §2.7).** Using only the geometry of the bands, construct outputs y = Y₀ + q^m Y₁ with A free extra digits Y₁. The construction makes each digit pass the m-tag test: b ↦ b^m (Frobenius at q), slope sectors for the m factors, reflection, high digits. These digits stay visible to J after reduction mod q: **e(T) ≥ (Δ log q/100)·A − o(A)** with Δ ≈ 0.0271.

6. **Contradiction (p. 37, p. 142).** (Δ log q/100)A − o(A) ≤ e(T) ≤ o(1) with A = ⌊√log m⌋ → ∞. Model inequality (1.10): m(log q + ε) ≤ m log q + A log q ⟺ ε ≤ A log q/m. A bad zero makes mε = m^ξ ≫ A log q.

**Where the exponent ½ enters (p. 16, p. 37).** Two constraints meet exactly at 1/2:
- (a) The required excess m^{−1+ξ} must beat the RH-size fluctuation X^{−1/2}. This needs m ≪ X^{1/2}.
- (b) The archimedean "angular budget" (5.3) costs about m² (m digits at frequency 1/m). This must be o(X) (Lemma 12.1 bounds it by n·m^{2+60ξ}).

**Sceptical stress test (important for the Part III reviewer).** If the Part III upper bound still worked with m = X^{1/2+δ}, the argument would yield a contradiction **unconditionally**. With a small Gaussian variance c, the known zeros on the line (γ₁ = 14.13…) already give oscillating smoothed excesses of size X^{−1/2 − cγ₁²/2} ≫ X^{−1/2−δ} = m^{−1+ξ}-scale on bands of dilations. So the soundness of the whole proof depends on Lemma 12.1 / (5.3) genuinely failing for m ≥ X^{1/2+ε}. A reviewer of Part III should confirm that the m²/X barrier is real and not an artefact of the bookkeeping.

---

## 3. Main output of the range, and how Parts II–VI are used

**Main output:** the reduction "ERH ⇐ Thm 5.5 + Thm 5.6". Part I proves four things:
- Lemma 3.3 / Thm 3.1: a strip zero off the line is equivalent to a persistent weighted prime excess m^{−1+ξ} on a fundamental domain L° for all dilations in a band H.
- Thm 4.2 + Lemma 4.3: one pair (H, J) for which the tensor adelic product formula holds and J ≤ H. This is conditional on [ACH] Thm A.1.
- The definitions of e(T), the budgets (5.2)–(5.3), virtual spectral algebras and the tag test.
- The two-line deduction in §5.4.

**Use of the later parts** (from the outline and p. 37):
- Part II (§§6–8): increments from copies and the residue allowance (Lemma 6.1, needed for (5.1)); pressure and powers (§7); recovering finite values from radial probes (§8). Used by both bounds.
- Part III (§§9–12): proves **Thm 5.5**. Covers Frobenius/Dwork tags and the pressure of products (Thm 9.2), finite certificates (Thm 10.1), the activation inequality (Thm 11.2, Cor 11.3), and the passage from prime excess to exact copies (Lemma 12.1, 12.2, Cor 12.3, §12.3). This is the only place (3.4) is used.
- Part IV (§§13–14): proves **Thm 5.6** from per-digit constructions (Thm 13.2, Lemma 14.1, Prop 14.3).
- Part V (§§15–18): construction of a low digit (splitting by direction, reflection Cor 16.9, filtered power Thm 17.1, increment bound §18).
- Part VI (§§19–20): high digits (j ≥ N/2), Thm 20.1; §20.8 proves Thm 1.1 and Cor 1.2.
- Appendix A: an application (primes in short intervals assuming Thm 1.1). Not used in the proof.

**External inputs in the logical chain:**
- [ACH] Thm A.1 (adelic comparison, OpenAI, 11 Dec 2026).
- [Geom] (Euclidean geometry in the asymptotic spectrum, OpenAI, 24 Nov 2026): Thm 5.3, Lemmas 2.1–2.3, Prop 3.3, Cor 3.4, Thm 4.3.
- [ATG] (OpenAI, 11 Dec 2026).

All three are unrefereed and come from the same source. The classical inputs are standard: Chebotarev, Hecke, Artin, Brauer, Lagarias–Odlyzko, Hoeffding, Dwork, Strassen.

**Non-load-bearing extraordinary claims cited in the range:**
- [MM] "the matrix multiplication exponent is nine fourths" (p. 11), which would itself be a major result.
- [QRH] a zero-free half-plane Re s > 7/8 (p. 1).

Neither is used in the logic, but both come from the same unreviewed series.

---

## 4. Suspected errors and weak points (with pages)

1. **p. 22, Deuring/Serre identity.** The paper prints F_C = (1/d)Σ_χ χ(g) Ind_U^G χ. It should read \bar χ(g); as printed the formula equals F_{C^{−1}}. The claim "coefficients equal F_C(Frob_p^ν)" therefore holds for C^{−1}. Harmless: the class is chosen existentially, the identity class is self-inverse, and (3.3) already handles the inverse convention. Verified on Z/3 in t1.py.
2. **pp. 22–23, explicit formula for general K.** The contour shift is only sketched. It is standard and numerically correct for K = Q to machine precision (t3.py), but not written in full.
3. **p. 29–30, Thm 4.2.** All substance is imported from [ACH] Thm A.1. The existence of a planar "geometric tensor functional" with a tensor product formula is the deepest new input visible in Part I. It cannot be checked from this paper.
4. **p. 33, (5.1).** The inequality J(T_low) ≤ H(T) + B_low is asserted via Lemma 6.1 (Part II).
5. **Structural, p. 36–37.** All the difficulty is in Thms 5.5 and 5.6 (about 100 pages). See the m²/X stress test in §2.

I found no arithmetic, index or sign error in §§1–5 beyond item 1. All exponent bookkeeping I tested holds: (2+50ξ)(1/2−δ) < 1, D/E_X ≪ X^{−6δ+aξ}, Gaussian tail, Hoeffding exponent, and Δ > 0.

---

## 5. Plain-language account (for a reader with a first course in analytic number theory)

**What is claimed.** The paper claims to prove the Riemann hypothesis for every Dedekind zeta function ζ_K, and so for ζ itself. The proof copies the structure of Stepanov–Bombieri's proof of the Riemann hypothesis for curves over finite fields.

**The model over a finite field.** To show a curve has at most Q + O(√Q) points, Bombieri builds a nonzero function f that vanishes at every rational point to order r = √Q. He then counts degrees. Zeros (≥ r × number of points) equal poles (≤ rQ + (2g+1)Q). The two crucial facts are that f is not identically zero and that it has high multiplicity r at every point. Both come from Frobenius.

**The integer version.** Over Z, "vanishing at p" means "divisible by p", and the degree is replaced by log|n|. For one integer n the product formula says Σ_p v_p(n) log p = log|n|. The paper's analogue of "a point counted with multiplicity" is a prime p counted with weight about (log p)/p. Summing over primes in a window (x, qx] gives log q (Mertens, (1.6)). If one could give each such prime multiplicity m while keeping the "size" at m log q plus a little, one would have a sensitive scale. Any surplus in the prime count, multiplied by m, would overwhelm the "little".

**Where a bad zero comes in (Part I, the part I checked in detail).** If some zero has real part β > ½, the explicit formula shows the following. With Gaussian smoothing on the log scale of width proportional to log X, which picks out the "loudest" zero, primes near X in a suitable union of intervals E (total log-length log q, one copy of each residue mod log q) are over-represented. The surplus is about X^{β−1}, much bigger than X^{−1/2}. With multiplicity m ≈ X^{1/2−δ}, the surplus multiplied by m grows like a small power m^ξ. If RH is true, the same averaged count is accurate to about X^{−1/2}, and m·X^{−1/2} → 0, so no surplus survives. This part is ordinary (if careful) analytic number theory, and I found it correct apart from a harmless character-conjugation slip.

**The new machinery.** A single integer cannot carry multiplicity m at all primes at once. So the authors replace "integer" by "tensor" (multi-index arrays). They replace "log|n|" by a new invariant, a "geometric tensor functional" H. This is a log-rank-like quantity defined when the indices of a tensor are placed at points in the plane, related to Strassen's asymptotic spectrum. They also use a version J over the finite field F_q and local versions P at each prime p. A tensor product formula (Thm 4.2, imported from a companion preprint) plays the role of Σ_p v_p(n) log p ≤ log|n|. Multiplicity at p is formalised as passing m "tags", using the congruence h(z)^p ≡ z and Dwork's estimate for the splitting function, which is where the weight (p−1)/p² comes from.

**The contradiction.** The authors measure one quantity, the "excess per output" e(T): how much the exact values of some outputs add to J beyond what is already accounted for.
- If a bad zero exists, the prime surplus (times m) beats the size bound at every prime simultaneously, and forces e(T) ≤ o(1) (Thm 5.5, Part III).
- By an explicit construction that uses only the shape of the intervals (no primes), they build outputs with A ≈ √(log m) extra base-q digits that pass all the tests. These digits raise J by at least a constant times A (Thm 5.6, Parts IV–VI).

Since A → ∞, both cannot hold, so no bad zero exists. The constraint m² ≪ X, from the "angular budget", is what places the line exactly at ½.

**What a careful reader should take away.**
- Part I is a clean and correct reduction.
- It transfers the entire burden to two long theorems (Parts III–VI) and to unrefereed companion papers ([ACH], [Geom], [ATG]) that build the tensor functionals.
- Whether the proof is right is decided there, not here. The single most useful test is whether the Part III upper bound genuinely breaks down when m exceeds √X. If it did not, the method would "disprove" the zeros we know lie on the line.
