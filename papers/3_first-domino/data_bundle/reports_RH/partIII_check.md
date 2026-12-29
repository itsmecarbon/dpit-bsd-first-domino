# Part III check: "Multiplicity and the product formula" (OpenAI ERH preprint, 11 Dec 2026)

**Verdict: I found no arithmetic, sign, index or normalization error in Part III (printed pp. 62–86). Its proof of Theorem 5.5 is internally consistent and holds together. But it rests on results this Part cannot certify: Part II's pressure machinery (Theorems 7.8 and 7.12, Remark 7.13, Lemmas 7.2, 7.4 and 7.14), the tensor product formula Theorem 4.2 (taken from the unrefereed OpenAI preprint [ACH]), and the tag test, which Part IV must satisfy. So Part III is "consistent where checkable". It is not "verified".**

Source: `erh384.pdf` (145 pp.). PDF index = printed page − 1 (checked: PDF page 61 shows printed "62"). Part III runs from printed p. 62 (§9 starts mid-page) to p. 86 (end of the proof of Corollary 12.3).

## 1. Part III check: stop/go — go (as a check). Stop as a basis for any DPIT claim.
**Estimated outcome:** confirmation that Part III is internally consistent. That is not a discovery. RH itself is decided elsewhere: Theorem 4.2/[ACH], Part II and Part IV.
**Evidence:** about 40 statements traced (table in §A). All the closed-form identities were verified symbolically. The Dwork/Artin–Hasse valuation bound was verified exactly up to degree 120. All the numerical constants were rechecked (scripts in §D).
**Best case of going further:** a referee-grade check of Part III would need Part II (§§6–8) and [ACH] Theorem A.1. The latter is not available here.

Meaning of the statuses below. **checked**: I followed every step written in Part III, taking the cited earlier results (listed under "Depends on") as given. **checked with gap**: a step is asserted rather than argued, or is too terse to follow fully; the exact step and page are given. **not checked**: not followed, with the reason.

---

## A. Statement-by-statement table

### §9 Frobenius and the pressure of a product (pp. 62–69)

| # | Item (page) | What it says | Depends on | Status |
|---|---|---|---|---|
| 1 | Def. 9.1 + eq. (9.1) (pp. 62–63) | Rules for certifying a PL profile L on a signal at tag n: actual reads; Frobenius x^p≡z gives tag 1 on M(pP)/p; sum = min, max for one signal; one-sided product L∗K; two-sided product (9.1) with the third entry K_x(0)+K_y(P). | §7.6 reads, Lemma 7.4 | checked. The two follow-on claims also hold: certificates stay valid at smaller tags (induction on the derivation), and an integral scalar preserves profiles (convolution with C‖P‖∞). |
| 2 | Thm 9.2, eq. (9.2) (p. 63) | Tag pressure inequality: lowering every new mask's intercepts by nβ_p (β_p = c·d_p·log p, d_p=(p−1)/p²) keeps R_P(+) ≤ R_H(−) + O(t⁻¹log(2+t)), uniformly over the functionals P at v with λ=c/t. | (4.3), Thms 7.8 and 7.12, Lemmas 7.2 and 7.4, Remark 7.5 | **checked with gap.** Gaps a and b below. The rest is items 3–15. |
| 3 | Marker count k = Σ n(d−Σr_i) (p. 64) | The only nonzero marker degree. Charging β_p/t per marker degree gives R_P(+); charging zero gives R_H(−). | Example 7.3 | checked |
| 4 | Exchange identity (p. 64): [U^d]e(SⁿxU)(−U)^{Σr_i} = (c_d/∏c_{r_i})[Y^r](Sⁿx−ΣY_i)^d | Swapping rows and taps turns powers of x into the phase e(SⁿxU), at the cost of diagonal factors. | — | checked; **verified symbolically** for n=1,2, several r, d≤6 |
| 5 | Legendre: v_p(c_j)=s_p(j)/(p−1); eq. (9.3) (p. 64) | The diagonal factors change P by at most Cλ Σ log(1+D_i/N) per copy. | concavity | checked; Legendre's formula **verified** for p≤7, j<300 |
| 6 | Degree bound near the optimum (p. 64) | Sectors within one unit of the local optimum have Σd/(tN) ≤ (1+C log(2+t))/ε, so (9.3) = O(t⁻¹ log(2+t)). | Thm 7.12 (valid at finite places, p. 54), Thm 7.8, ν_t bound p. 51 | checked. I first worried that R_H − R_P was not bounded. It is not needed: Thm 7.12's upper bound applies to the *local* pressure directly, and R_P(+) ≥ R_P(start). |
| 7 | (9.4), (9.5) (p. 65) | Reduction target: every phase becomes a factor W with v_p([S^k]W) ≥ k·d_p. That cancels the marker charge kβ_p/t through (4.3). | (4.3) | checked |
| 8 | Reduction: sums and maxima (p. 65) | A phase factors over summands. For a maximum, the testing signal is split by an auxiliary mask that adds exactly the dummy pressure on both sides. | Thm 7.12, Remark 7.5 | checked |
| 9 | Reduction: actual reads (p. 65) | The phase can be inserted or removed through a redundant tap of xη. The coefficients ∏(±π)^{r_h}/r_h! are integral. | Remark 7.5, Lemma 7.2 | **checked with gap (gap a):** the score bookkeeping needed for Lemma 7.2 "in both directions" across copies is asserted, not shown. I checked that the coefficients are integral: v_p(π^j/j!) = s_p(j)/(p−1) ≥ 0. |
| 10 | Multiples of p (p. 65) | If p∣x, the degree-nj term has valuation ≥ j ≥ nj·d_p, because m·d_p < 1. | m<p | checked (m·d_p<1 for m<p verified) |
| 11 | Frobenius step, Dwork/Artin–Hasse (p. 66) | e(Z−Z^p) = E_p(πZ)∏_{j≥2}exp(−(πZ)^{p^j}/p^j). Its coefficients have valuation slope ≥ d_p. The error factor e(S^p(x^p−z)η^p) is fine because p·d_p<1. | [Dw], [ArHa] (classical) | checked; **verified exactly**: min_j v(λ_j)/j ≥ d_p for p=2,3,5,7 (j≤80/120, minimum at j=p², e.g. p=3: 0.2407 vs d_3=0.2222). The j≥2 bound r((p^j−1)/(p−1)−j) ≥ r·p^j·d_p holds with equality at j=2, and the stated increment (2p−1)p^{j−2}−1 is correct. The phase splitting identity was checked symbolically. |
| 12 | One-sided products (p. 66) | inf((L_x∗K_y)+G(−·)) = inf(L_x+(K_y∗G)(−·)). | regrouping | checked |
| 13 | eq. (9.6) (p. 66) | −(u−Sᵃx)(v−Sᵇyη)+S^{a+b}xyη = −uv+Sᵃxv+Sᵇyηu | — | checked; **verified symbolically** |
| 14 | Lemma 9.3 (Paired rows) (pp. 66–67) | Rows u, v with weight e(−uv) and A(0)+B(0)>0 give 0 ≤ R_H−R_P ≤ Ct⁻¹log(2+t). | Thm 7.8, (9.3) | checked; the exchange identity [z^r](−u+Σz_i)^d = (∏c_{r_i}/c_d)[v^d]e(−uv)v^{Σr_i} was **verified symbolically**, and the strictness −B(0)<A(0) checked. |
| 15 | §9.3.1: separating phases; substitution invariance; conclusion (pp. 67–68) | The third entry of (9.1) gives K_x(0)+(K_y∗G)(0) > (a+b)β_p. Each new phase passes its test, losing bβ_p or aβ_p respectively. The substitutions u←u−Sᵃx and v←v−Sᵇyη preserve both pressures. | Lemma 7.4, Lemma 7.2 | **checked with gap (gap b):** the source gain jaβ_p (p. 67) is correct. But the claim "all degrees remain linear in the copy count along admissible sequences" and "reversing the signs gives the reverse comparisons" (p. 68), which Lemma 7.2 needs, are asserted without argument. The two phase tests (x against v; y against ηu) I verified line by line. |
| 16 | Cor. 9.4 (Comparison of envelopes) (pp. 68–69) | N_P(+) − N_H(−) ≤ Σ_z ∫(E⁺_z − B_z)₊ dν_t + o(1). A tag n covers the increase lying below both L_{z,n} and E⁻+nβ_p. | Thm 9.2, Remark 7.13, Thm 7.12 | checked (including that the unperturbed positive difference is exactly (E⁺−B_z)₊, and the ε/2-perturbation that gives Thm 9.2's form) |

### §10 From spectral cuts to finite certificates (pp. 69–73)

| # | Item | What it says | Depends on | Status |
|---|---|---|---|---|
| 17 | Thm 10.1 (Transfer) (p. 69) | If at every P∈D₀ the initial constraints force z mod p to pass tag n in every virtual spectral algebra (Def. 5.1), then a virtual program with arbitrarily small integral bound gives z one certificate L_z > g on all of D₀. | Def. 5.1, Lemma 10.2, ultraproducts | checked (proof is items 18–21) |
| 18 | "Algebra at gap G" (p. 70) | Σ_j(x) is closed, nested and subadditive. {Σ_j=∅} is an ideal. The quotient by the tag-m ideal is a k-algebra (unramified, so R_v/pR_v=k) satisfying axiom group (1) of Def. 5.1, including Σ_m(1)⊆{0}. | rules of Def. 9.1 | checked |
| 19 | Lemma 10.2 (Splitting by cuts) (p. 70–71) | One mask splits any signal into pieces x_σ whose reads exceed G_max outside the cells C_σ, with ∫f₊dν_t ≤ (4C²/M)Σ|u_i|/b_i². | Lemma 7.7, Thm 7.12 | checked; signs at 0 (central clause <0, others >0 when M ≥ 2C/min|b_i|) checked; the strip integral bound **verified numerically** (300 random cases) |
| 20 | (10.1) and uniqueness (p. 71) | Σ_j(x_σ) ⊆ Σ_j(x)∩C_σ, and splits respect linear relations. | subadditivity | checked |
| 21 | §10.3–10.4 limiting algebra and product rule, (10.2) (pp. 71–73) | The ultraproduct of failing algebras satisfies the cut axioms and the product rule, including the 0=0+0 exception. That contradicts the hypothesis. | (9.1), Lemma 10.2 | checked. The key step works: when one cell omits 0, the third entry of (9.1) already exceeds the gap, so tags add (p. 72). Separating the limits by cuts with nonzero offset is legitimate. The net/subnet argument in M (p. 73) is terse but valid, because the K_i are ≥0 and extend continuously to M. |

### §11 The activation inequality for powers (pp. 73–78)

| # | Item | What it says | Depends on | Status |
|---|---|---|---|---|
| 22 | Sensor, eq. (11.1) (p. 73) | Two-clause mask: the read is W=min(f,g) and the dummy is ∫(max(f,g)−g₀)dν_t. | Thm 7.8 (one row) | checked: with one row, the bases are single forms, so w=max(f,g) and the row term is g₀ |
| 23 | Coefficient formula and 0≤k≤D_f (p. 74) | [Y^e](z+Y)^aY^b = C(a,a+b−e)z^{a+b−e}. | — | checked; **verified symbolically** |
| 24 | Lemma 11.1, eq. (11.2) (p. 74) | D_f ≤ 1/s₀, the sector is integral, and log F_v(A)/(tN) ≤ Σ(k̄h_z + k̄log(eD_f/k̄)). | Lemma 7.7, Remark 7.13 | checked (ν_t{s>s₀}=1/(t(e^{s₀/t}−1)) ≤ 1/s₀ ✓; the Vandermonde product bound ∏C(a_i,k_i) ≤ C(Σa,Σk) **verified**; composition count gives o_t(1)) |
| 25 | §11.2.1: Σ_i b_i = k̄; (11.3); b_i=0 on inactive facets (p. 75) | At a differentiability point (Rademacher), the derivatives of the barred increment B in the facet intercepts sum to the limiting activation. | Remark 7.13 | checked (two-sided shift argument, no interchange of limits needed) |
| 26 | (11.4) (p. 75) | 0 ≤ B ≤ Σ k̄·P_W with P_W = sup(W−G_z)₊. | Thm 7.12 | checked |
| 27 | Thm 11.2, (11.5), (11.6) (pp. 76–77) | **Activation inequality** Σ_i b_iγ_i ≤ Σ(k̄h_z + k̄log(eD_f/k̄)), where γ_i = Σ_v n_v n_i(v) d_p log p. Proof: compare pressures at the selected places (Cor. 9.4 + virtual programs), then apply the tensor product formula (4.4) to one H-near-optimal sector A. | Thm 4.2 (4.3)/(4.4), Cor. 9.4, Thm 10.1, Lemma 11.1 | checked. The chain 0 ≤ Σ n_v(B′_v−B) + cU_all, then divide by c and let c↓0 to get the derivative −d_p log p Σ n_i(v)b_i, is correct. The step (P(A)−H(A))/N ≤ R_P−R_H+o is correct because A is near-optimal for H and the scores agree. |
| 28 | (11.7) (p. 77) | k log(eD/k) ≤ Rk + De^{−R} for all real R. | calculus | checked; **verified** (max at k=De^{−R}; 20 000 random cases) |
| 29 | Cor. 11.3, (11.8), (11.9) (p. 77) | If every active facet gains Γ_W ≥ h_z + r, then (r/2)Σk̄ ≤ U + e^{−r/2}ΣD_f. | Thm 11.2, (11.7) | checked |
| 30 | Remark after Cor. 11.3 (p. 78) | B ≪ (SU + n e^{−r/2})/r for n sensors of peak O(S) and D_f ≤ 2/S. | (11.4), (11.9) | checked |

### §12 From prime excess to exact copies (pp. 78–86)

| # | Item | What it says | Depends on | Status |
|---|---|---|---|---|
| 31 | Tents and (12.1) (pp. 78–79) | Low tents W_a reach v_i s on S_i (|1−a/s| ≤ e^{2ρ}−1 < η²). Their total increment is ≤ (log q)Σ∫(v_i s−h_{K_i})₊dµ + o(n) = B_low + o(n). | Remark 7.13, Lemma 7.7, polar formula with ∫_{S_i}ds/s=log q | checked (∫s₊dµ=1 ✓; QP error bookkeeping ✓) |
| 32 | Lemma 12.1 (p. 79) | The low sensors contribute ≤ n·m^{2+60ξ} to the right side of (11.2). | (5.3), Lemma 11.1, (11.7) | checked (the region {s≥s_i/2, 2v_i s≥h_K} gives (2/s_i)∫s dµ, matching (5.3)) |
| 33 | Lemma 12.2 (pp. 79–80) | For eligible s (ps within ρ of L°), the h(y) have tag-m certificates > 3s/4. Uses h(x_i)^p ≡ x_i (Frob_v = h⁻¹) → tag-1 profile max_a W_a(ps)/p ≥ V_i·P, which is (5.4), then (5.5) and Thm 10.1. | Thm 10.1, Def. 5.3 (tag test = admissibility) | checked. The rescaling by σ preserves both initial conditions: support functions are homogeneous and ps = (pσ/l)(ls/σ). Direction: the test quantifies over *more* algebras than Thm 10.1's hypothesis, so the test implies the hypothesis ✓ |
| 34 | §12.2 stage table, §12.2.1 batch shape (p. 80) | Depths 1/2, 1/5, 1/16. W<1.1as everywhere and W>0.8as on the core. f<0, f<g on s≤S/2. D_f≤2/S. | — | checked (0.8·½>1.1·⅕; 0.8·⅕>1.1/16; 1.1·½<¾; the tent S(ax−C|x−1|) splits into f,g with the right slopes for C>a) |
| 35 | §12.2.2 stage 1: **the only use of the prime excess** (p. 81) | Γ_W ≥ m(log q/d + m^{−1+ξ}) against h_z ≤ m log q/d + o(log m), so r = m^ξ/2 and the increment is ≪ (m^ξ/(Xr))(n m^{2+60ξ} + e^{−r/2}nXm^ξ log m) = o(n). | (3.4), Lemma 12.1, Lemma 12.2, (11.4), (11.9) | checked (p ≥ Xm^{−2ξ} ≥ X/m^{5ξ} ✓; m^{2+60ξ}=o(X) ⇔ (2+60ξ)(½−δ)<1 ✓) |
| 36 | (12.2) (p. 81) | Later stages: gain ≥ m log q/d − 1 + κB₀ with κ=r₁/(2d), from (1) the h⁻¹-Frobenius primes at tag m and (2) completely split primes in the old cores at tag 1 (w^p≡w). | Chebotarev [LO (1.1)], (3.3) | checked. Conservative: the split-prime term is really r₁/d per core (factor 2 to spare), and "−1" is generous against m·m^{−3}/d. The two prime sets are disjoint (cores at O(m^ξ/X) ≪ min L° ≥ m^{−ξ}) ✓ |
| 37 | (12.3) (p. 81) | Increment ≪ (C′/r)(SU + ne^{−r/2}) ≪ C′ne^{−r/2}/r once S is small. | Cor. 11.3 | checked |
| 38 | §12.2.4, (12.4) (p. 82) | C₀ > 12/κ gives e^{−r/2} ≤ m^{−3}. O(m²) third-stage batches cover R₊ mod ℓ^Z, with ℓ split and m² ≤ log ℓ ≤ 2m². | Chebotarev | checked |
| 39 | (12.5) catalyst (p. 82) | C − C_dum ≥ |V| log|Z| − o_t(1): reduction above ℓ is injective on a box of radius e^{C₁m}. | Lemmas 4.3, 7.14, Thm 7.12 | checked ((C_K e^{C₁m})^d < ℓ for large m ✓) |
| 40 | Interpolation with a shared index (p. 83) | B=m³ copies share one index c ≤ BM+1 (cost O(m)). Weights a_c with Σ a_c c^i = 1_{i=Σe_j} extract ∏w_j^{e_j}, giving R′−R ≤ |V|log(|Z′|/|Z|)+O(m/B) = O(e^{−m}+m^{−2}). | Lemma 7.4, Thm 7.12 | checked; extraction **verified symbolically** (B=2, M=3, every exponent vector). Note: the weights have denominators (4, 12, 16, 18, …), which is harmless because only H (char 0, all local maps allowed) is applied before reduction. The reduce-after-interpolate order is essential and is respected. |
| 41 | §12.3.2 proof of Thm 5.5 (p. 83) | Total: H(T) + B_low + o(n). Reduce at (α) (J ≤ H sectorwise, same dummies), add the low residue copies through Lemma 7.14 in characteristic q, delete the sensors. The result is J(T⁺) ≤ H(T) + B_low + o(n), i.e. (5.6). | items 31–40, Lemmas 4.3 and 7.14, Thm 7.12 | checked |
| 42 | Cor. 12.3 (12.6) (pp. 84–86) | Full depth u* = 3τ/4 is reached through J* passes with ε_j = m^{−2j/J*}. The telescoping low envelopes recover the original budget. Moving the last 5m^{−2} costs O(n/m). | everything above, Lemma 6.1, (4.1) | checked (depth separations a±ε/4 against 3θ_j/4 and u_j **verified** numerically; exponents m^{2/J*}X^{−ω/2}, m^{2/J*−c₂/2}, m^{2+2/J*−c₃C₀/2} ✓; c₂, c₃ are independent of J* ✓). Not needed for the main theorem, which uses depth 1/100. |

**Count: 42 statements. 39 checked, 3 checked with gap (#2, #9, #15; the gap in #2 is the union of those in #9 and #15), 0 not checked.** "Checked" is conditional on the dependencies listed. Those dependencies were *not* checked by me and are listed in §C.

### Gaps (exact places)
- **Gap a (p. 65, "Actual reads"):** "Lemma 7.2 applies in both directions, with at most 1+⌊k/n⌋ totals". The per-copy score comparison (source score ≥ target score − Nη) is not written out for the redundant tap of xη, especially for removing the phase. It is plausible, because the tap score covers the marker charge by (9.4), but it is unproven in the text.
- **Gap b (pp. 67–68, "Invariance under the two substitutions"):** "Only polynomially many totals occur, and all degrees remain linear in the copy count along admissible sequences. … reversing the signs gives the reverse comparisons." Both are preconditions of Lemma 7.2, and neither is argued.

### Suspected errors
**None found** at the level of arithmetic, signs, indices or normalizations. Minor issues that are not errors:
- p. 81: κ = r₁/(2d) loses a factor 2 against the r₁/d the argument actually gives. It is conservative, so harmless.
- Notation is overloaded: W means both width (§4) and sensor profile (§11; the paper flags this); H means both the band and the functional; s means both dilation (3.4) and horizontal coordinate (§12); B means increment, batch count, copy count, and Bombieri's b; d means both [K:Q] and degree. This invites misreading but is not an error.
- p. 64: "The pressure of the perturbed system exceeds that of the starting system by at most C log(2+t)" does not say which pressure. It must be the *local* one for the argument to close. That works because Thm 7.12 covers finite places (p. 54).

---

## B. Role of Part III in excluding an off-line zero

The proof is a contradiction between two bounds on the **excess per output** (5.1), p. 33:

  e(T) = (J(T⁺) − H(T) − B_low)/n,  B_low = (log q) Σ_i ∫ (V_i·P − h_{K_i}(P))₊ dµ.

- **Part IV, Thm 5.6 (p. 36):** without any arithmetic input, some admissible family has e(T) ≥ (Δ log q/100)·A − o(A), with A = ⌊√log m⌋ → ∞.
- **Part III, Thm 5.5 (p. 36):** if the prime excess (3.4) holds, *every* admissible family has e(T) ≤ o(1).

**Where the zero enters.** A zero of ζ_K with real part greater than ½ gives, through Lemma 3.3 (p. 20), a Frobenius class C ∋ h⁻¹, a trimmed fundamental domain L° for q^ℤ, and an interval band H such that for every s ∈ H:

  Σ_{sp/X ∈ L°} d_p log p · Σ_{v|p, Frob_v=h⁻¹} [K_v:Q_p]/d ≥ (log q)/d + m^{−1+ξ},  m ≍ X^{1/2−δ}.  (3.4)

Under ERH the same sum is ≤ |E|_log(1/d + O(X^{−1/2}m^ξ)) (3.1, p. 19). Multiplied by m, that excess is o(1), far below the needed surplus ≫ log m.

**What Part III does with (3.4), step by step.**
1. **Congruence → saving (§9, Thm 9.2, p. 63).** At a place v | p with Frob_v = h⁻¹, h(x)^p ≡ x (mod v). Dwork's splitting function exp(π(Z−Z^p)) has coefficient valuations ≥ j·d_p (p. 66). So each "tag" lets the local functional P lower the score by d_p log p per power of the signal. This is where the weight d_p = (p−1)/p² in (2.3)/(3.4) comes from. Products add tags through paired rows (Lemma 9.3, (9.6)).
2. **Tag test → certificates (§10, Thm 10.1; Lemma 12.2, p. 79).** Admissibility (Def. 5.3) is an abstract statement about virtual spectral algebras: low signals pass 1 tag in bands, and the outputs h(y) pass m tags at s(P)=1. An ultraproduct compactness argument converts it into concrete tag-m certificates for h(y) above 3s/4, at each eligible prime.
3. **Product formula → activation inequality (§11, Thm 11.2, (11.5), p. 76).** The tensor product formula (4.4) is applied to one H-near-optimal sector at all places. The result is
   Σ_i b_i γ_i ≤ Σ_sensors (k̄ h_z + k̄ log(e D_f/k̄)),  γ_i = Σ_v n_v n_i(v) d_p log p.
   This is the analogue of "total order of zeros ≤ degree of poles" in Stepanov/Bombieri (Table 2.1, p. 17). The binomial term is the price of using few powers. Corollary 11.3 (p. 77): if the gain Γ_W beats the log-height h_z by r, then the activation is ≲ e^{−r/2}, so adding the sensor costs almost no pressure.
4. **Stage 1 is the only place the zero is used (§12.2.2, p. 81).** With m tags at every prime counted in (3.4):
   Γ_W ≥ m((log q)/d + m^{−1+ξ}),  h_z ≤ m(log q)/d + o(log m)  ⟹  surplus r = m^ξ/2,
   and the increment is ≪ (m^ξ/(Xr))(n m^{2+60ξ} + e^{−r/2} n X m^ξ log m) = o(n). The low-sensor height cost n·m^{2+60ξ} must be o(X·n·…). That is exactly why m must stay below √X: the analogue of Bombieri's r = √Q.
5. **Bootstrapping (§12.2.3–12.2.4, pp. 81–82).** Smaller scales get their surplus from stage-1 reads, through completely split primes (w^p ≡ w, tag 1) via Chebotarev, with no further use of the zero: gain m(log q)/d − 1 + κB₀ (12.2). Three stages then cover every scale modulo log ℓ.
6. **Exact outputs (§12.3, pp. 82–83).** A catalyst plus shared-index Vandermonde interpolation in characteristic 0 recovers the exact output legs at cost O(m⁻²) each. Only then are coefficients reduced at (α). The low residue copies come almost free from the Frobenius read over F_q (Lemma 7.14). The result is (5.6): J(T⁺) ≤ H(T) + B_low + o(n).

Put 5.5 and 5.6 together: c₀A − o(A) ≤ o(1) with A → ∞, a contradiction. Hence (3.4) fails, hence no off-line zero (Theorem 3.1). Part III is therefore the **entire arithmetic half** of the proof: the only place where primes, congruences and the product formula enter.

---

## C. External and earlier inputs that Part III relies on (not verified here)

- **Theorem 4.2 / (4.3)–(4.4)**, the adelic product formula for placed tensors with a *single* geometric functional H over Q̄. Its proof (pp. 29–30) cites **[ACH] Theorem A.1**, an OpenAI preprint of the same date, unrefereed and not available to me. This is the most load-bearing unverified input. Thm 11.2 is exactly "apply (4.4) to one sector". A sanity check is consistent: for matrices, Smith-normal-form local functionals satisfy (4.4) by AM–GM plus Hadamard. But that is not a proof for tensors.
- **Part II:** Thm 7.8 (Bose pressure formula, including at finite places "if reduction preserves bases"); Thm 7.12 (mask theorem, both functionals); Remark 7.13; Lemmas 7.2, 7.4, 7.7 and 7.14; Lemma 6.1; Remark 7.5.
- **Lemma 4.3** (J ≤ P ≤ H); **[Geom]** and **[ATG]** (OpenAI preprints).
- **Lemma 3.3 / (3.3)** (Part I) and **admissibility / the tag test (Def. 5.3)**, which Part IV must establish for the family used.
- Classical inputs used correctly: Dwork [Dw], Artin–Hasse [ArHa], Chebotarev / Lagarias–Odlyzko [LO (1.1)], Legendre, Rademacher.

---

## D. Numerical and symbolic tests run

Scripts (Python, run with `-I`):
- `<scratch>\p3check\dwork.py`: exact valuations of exp(π(T−T^p)) in Q(π), π^{p−1}=−p, for p=2,3,5,7 up to degree 80/120. Bound ≥ j·d_p holds, with the minimum ratio at j=p². Also checked: Legendre v_p(π^j/j!) = s_p(j)/(p−1); the Artin–Hasse j≥2 bound with equality at j=2 and the stated increment; m·d_p<1.
- `<scratch>\p3check\idents.py`: the exchange identity (p. 64), the paired-row identity (Lemma 9.3), (9.6), the sensor coefficient formula, and the Frobenius phase splitting. All true.
- `<scratch>\p3check\nums.py`: (11.7); the ν_t tail bound (a float-rounding false alarm was rechecked with expm1 and is true); the Lemma 10.2 strip integral; the interpolation weights (12.3.1); the stage-depth inequalities; m^{2+60ξ}=o(X); the Cor. 12.3 depth separations; the Vandermonde product bound. All true.

---

## E. Plain-language account (for a reader with a first course in analytic number theory)

**The overall plan.** Suppose a Dedekind zeta function had a zero ρ with Re ρ > ½. The explicit formula then makes primes in a chosen Frobenius class slightly too numerous, on a well-chosen union of intervals of logarithmic length log q. Concretely, the weighted sum Σ (log p)/p over those primes exceeds its expected value (log q)/d by about m^{−1+ξ}, with m a bit below √X (Part I, Lemma 3.3). Part III's job is to show that such an excess, *if it existed*, would force a certain number e(T) attached to tensors to be essentially ≤ 0. Part IV then builds a tensor with e(T) large. The two cannot both hold, so the excess cannot exist, and the zero cannot exist.

**The model: Stepanov's method and the product formula.** For an integer n ≠ 0, Σ_p v_p(n) log p = log|n|: divisibility at primes cannot exceed size at infinity. Stepanov and Bombieri proved RH for curves by building an auxiliary function vanishing to high order r at every rational point. Then "number of points × r ≤ degree of poles", and a clever choice makes the main terms cancel exactly, leaving a bound on the error. The paper copies this with tensors (multi-index arrays) in place of functions, and a "product formula for tensors" (Theorem 4.2) in place of Σ v_p(n) log p = log|n|. This tensor product formula comes from a companion OpenAI preprint. Part III takes it as given.

**Step 1: a congruence buys a saving (§9).** Fermat's little theorem in the form z^p ≡ z (mod p) is the analogue of "the function vanishes at the point". To turn one congruence into a quantitative saving that survives taking many powers, the paper uses a classical p-adic tool, Dwork's exponential exp(π(Z − Z^p)) with π^{p−1} = −p. Its j-th coefficient is divisible by p^{j(p−1)/p²}. That is why each prime gets weight d_p log p = (1 − 1/p)(log p)/p, which is essentially (log p)/p, as in Mertens' theorem. One unit of this saving is called a *tag*. The section then shows how tags of two factors add up in a product. This is delicate, because a product only tells you the *sum* of two "momenta", much as the coefficient of X^d in F(X)² involves every split d = j + k.

**Step 2: from an abstract test to concrete certificates (§10).** The construction in Part IV can check a clean, abstract "tag test" (Definition 5.3) without computing anything at p. Section 10 proves, by a compactness (ultraproduct) argument, that whenever the abstract test passes, concrete certificates exist at each prime.

**Step 3: "zeros ≤ poles" for tensors (§11).** Apply the tensor product formula to one well-chosen piece of a large tensor power. The total saving from tags at all primes is then at most the size of the coefficients at infinity: the logarithm of an output's size, plus a binomial-coefficient term. This is the activation inequality (11.5). Its corollary says: if the savings beat the size by a margin r, the "auxiliary function" can only use an exponentially small fraction (about e^{−r/2}) of what it is allowed to. That is the tensor counterpart of "too many zeros forces the function to vanish".

**Step 4: where the zero is used (§12.2.2).** With m tags at every prime of the excess set, the saving is m·[(log q)/d + m^{−1+ξ}]. The size of an output is m·(log q)/d plus something tiny, so the margin is r ≈ m^ξ, which is huge. If RH were true, the margin would be essentially 0 and this step would fail. This is the one place the hypothetical zero matters. The constraint m < √X comes from the same place: some unavoidable costs grow like m², and they must stay below X. This mirrors Bombieri's choice r = √Q.

**Step 5: bootstrapping and finishing (§12.2.3–12.3).** Once the largest scales are under control, smaller scales get their margin from ordinary Chebotarev-density arguments using completely split primes, with no further use of the zero. Finally, a Vandermonde interpolation trick in characteristic 0 recovers the exact output values. Only then does the argument reduce modulo the prime above q, because reducing earlier would merge 0 and q. The conclusion is e(T) ≤ o(1) (Theorem 5.5).

**What the check found.** Every computation I could isolate is correct: the Dwork valuation bound, the algebraic identities, the inequalities, the asymptotic exponents and the stage constants. The architecture of the Stepanov-style comparison is coherent, and the zero is used in exactly one place, at the right strength. Two passages assert without argument that certain degree counts stay linear (pp. 65, 67–68). More importantly, Part III's validity depends on three things outside it: the tensor product formula (Theorem 4.2, from an unrefereed companion preprint), the pressure calculus of Part II, and Part IV's ability to pass the tag test while keeping e(T) large. A check of Part III alone cannot establish RH. It can only say that this link of the chain shows no visible break.

---

**What this means.** I ran read-only checks on Part III (pp. 62–86) and small symbolic/numeric tests in the scratchpad. Nothing was sent or published, and no other files were changed.
