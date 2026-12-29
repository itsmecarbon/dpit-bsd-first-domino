# Check of "Adelic comparison for tensors and Hodge filtrations" (OpenAI, 9 Dec 2026): Introduction, Sections A and B (pp. 1–53)

**Verdict: no arithmetic, sign or normalisation error found in pp. 1–53. Every formula I could test numerically passed. But Theorem A.1 is only as sound as one unrefereed outside claim: that a "Euclidean" family of spectral points exists (Lemma A.5, from OpenAI's own [32]/[34]). That claim would go beyond anything currently known about the asymptotic spectrum, and I could not check it.**

Source: `<scratch>\openai_math\ach.pdf` (218 pp.). PDF page index i (0-based) = printed page i+1, so printed page 1 is PDF index 0. Test scripts are in `<project>\17_foundations_check\ACH_A_B_tests\`.

## 1. Further hand-checking of ACH §A–B: stop

**Estimated outcome:** if we keep going, we will most likely reconfirm what is already in the paper (a consistent, highly compressed proof). The decisive question can't be settled from this paper.

**Evidence:** I followed the algebra of all 53 blocks in range. 25 are fully checked, 26 are checked with a gap I could not close, and 2 were not checked. Four numerical tests passed (matrix case of A.1(3), bridge inequality A.12, complementary-row identity B.10, the 2-D logistic conditioning behind B.14). Every gap is a step that is either too compressed to verify or rests on OpenAI preprints [32], [33], [34], which are not available here.

**Best case of going further:** reading [32]/[34] (Thm 5.8, Thm A.1, Thm B.1, §5.1, §8.2) is the only step that could move this from "plausible" to "verified". It would be worth doing only if those preprints can be obtained.

---

## 2. Theorem A.1: exact statement (p. 6) and where its proof lies

**Setting (pp. 5–6, verbatim content).** K is a totally imaginary number field. Each completion K_v has the absolute value extending the usual one on Q_{v0}, and n_v = [K_v : Q_{v0}]/[K:Q]. One embedding is chosen per archimedean place. F_v(T) is the Euclidean norm of the coefficient array at an archimedean place and the maximum norm at a finite place, with the corresponding operator norms ‖L‖_v. A *placed tensor* has finitely many legs, each a based finite-dimensional space at a point of an auxiliary plane R². Legs at one point may be grouped, and trivial legs may be inserted or removed. A *direct sum on S* (S finite, nonempty, containing all nontrivial points of the summands) gives the summands separate coordinate blocks at every point of S, and DS(q) = Σ_{j=1}^q ⊗_{x∈S} e_j is the shared label (GHZ tensor). The mean width is W(S) = √(2π) E max_{x∈S}⟨x,g⟩, with g a standard Gaussian in R². This normalisation gives a segment its length and equals half the perimeter of the convex hull. soft_w(a_j) = w log Σ_j e^{a_j/w}, with soft_0 = max. Both functionals take the value −∞ at 0. The *uniform increase* under a linear operation L is the supremum of (output value − input value) when L⊗1 is applied to a nonzero input, with arbitrary extra legs allowed.

> **Theorem A.1 (Adelic comparison theorem for tensors).** There is a geometric tensor functional H on placed tensors over K, and for each λ > 0 there is at each place v a translation-invariant Borel probability distribution on tensor functionals P_v over K_v, with the following properties.
> (1) The geometric functional H is invariant under nonzero scalar multiplication, homogeneous of degree one under positive dilations of the plane, and additive on products. Tensor restrictions cannot increase it. It combines values of H under direct sum on S by soft_{W(S)}.
> (2) Each P_v is additive on products and takes the value λ log|c|_v for a scalar c. Maps at a single point of operator norm at most one cannot increase it. Its direct sum rule on S is soft_{W(S)+λ/2} at infinity and soft_{W(S)} at finite places. In particular DS(q) has value (W(S)+λ/2) log q at infinity and W(S) log q elsewhere. The exponential of P_v is continuous in the coefficients, and at infinity P_v is plurisubharmonic. For either H or P_v, moving a leg of dimension q increases its value by at most the distance moved times log q.
> (3) For every nonzero T over K,
>  P_v(T) ≤ H(T) + λ log F_v(T),  Σ_v n_v ( E P_v(T) − H(T) ) ≥ 0.
> (4) If a K-linear operation L gives a uniform increase in H of at most a, the uniform increase in P_v is at most a + λ log‖L‖_v.

These are the added conventions on p. 6. The rules hold throughout the supports, with the pointwise-convergence topology. The sum in (3) has nonpositive terms outside finitely many places, so (3) includes convergence.

**Role of λ.** λ weights the coefficient norms. H does not depend on λ, but the law of P_v does. Scalars are treated exactly: P_v(c) = λ log|c|_v, and the product formula makes the sum in (3) vanish. Equivalently (p. 7): Σ_v n_v E[gap_v] ≤ λ·h(T), where gap_v = H + λ log F_v − P_v ≥ 0 and h is the log height (L² at ∞, max norm at finite places). The extra λ/2 at infinity is sharp. For a GHZ label, (3) forces equality P_v = H + λ log F_v (p. 24). In Section B, λ = B^{-1/2} → 0, and the "cold model" takes λ → 0 first.

**Where the proof lies.** The whole proof of Theorem A.1 is in my range:
- A2–A6 (pp. 7–20): construction of H (Lemma A.5) and the height estimate (Lemma A.6).
- A7–A8 (pp. 20–25): envelope p_v, the product inequality, shared bits, simultaneous selection, direct-sum rule.
- A9 (p. 25): continuity, translation invariance, plurisubharmonicity.

None of it is in Section C. Section C (pp. 54–97) *uses* A.1 and Section B, for transport energy. A10 (Prop. A.12) and all of B are consequences of A.1 that later sections need.

---

## 3. Block-by-block status

Legend: **C** = checked (I followed every step), **G** = checked with gap (step and page given), **N** = not checked (reason). External = outside papers. **OAI** marks OpenAI preprints, none of them peer reviewed.

| # | Block (page) | One-sentence content | Dependencies | Status |
|---|---|---|---|---|
| 1 | Intro product inequality (pp. 1–2) | States (3) and the scalar case; the expected gaps sum to ≤ λ·height. | A.1 | C |
| 2 | **Theorem A.1** (p. 6) | As above. | A2–A9 | G (it inherits the gaps of rows 7–23, especially row 9) |
| 3 | Remarks after A.1 (pp. 6–7) | Gap sum ≤ λh(T). Two points: W = \|x−y\|. diag(1,p^m) at v\|p: P_v = log(1+p^{−mλ}). A wire at ∞ has value \|x−y\| log q + (λ/2) log q. | — | C (all four recomputed; W of a segment checked via E g₊ = 1/√(2π); half-perimeter formula rederived) |
| 4 | Spectral-point background (p. 8, three bullets) | Strict comparison gives restrictions; spectral spaces; CAT(0) embedding; width = W(S) on the plane; translation invariance. | **[32] OAI** Prop 3.3, Cor 3.4, Thms 4.3, 5.3; **[34] OAI** Prop 3.1, Lemma 3.2, Prop 3.3, Thms 3.4, 4.2; [38] Strassen | N: these are imported results, with no proofs here |
| 5 | CN inequality (p. 8) | Bruhat–Tits midpoint inequality characterises CAT(0). | [9] | C (standard) |
| 6 | Definition A.2 (pp. 8–9) | Blocked comparison X ⪯ Y: X^n = P_n + E_high (∈ 2^{cn}O_K) + E_low (≤ 2^{−cn} at ∞), with e^{εn} terms acting on bounded blocks that coarsen the seeds. | [34] §5.1 | C (well formed; the rounding remark checked) |
| 7 | Lemma A.3 (pp. 9–10) | ⪯ is a semiring preorder, compatible with merging/trivial legs, and implies modular comparison on Q-tensors. | [34] §5.1 | G: the direct-sum step (grouping words by count patterns in groups of size [d,3d], p. 9) is argued at sketch level. The count bound (3d+1)^{n/d} is right, but the claim that "the same terms act simultaneously on every word of this pattern" is not spelled out |
| 8 | Lemma A.4 (pp. 10–11) | X ⪯ Y iff φ(X) ≤ φ(Y) at all modular points; rational modular points extend to K. | [38]; [42] Defs 2.4, 3.1, Thm 3.22, Thm 4.16; **[34] OAI** Lemma 5.3 | G: batching with prescribed seeds (p. 10) adapts [34, L5.3], not seen. The Stone–Weierstrass separation (pp. 10–11) is standard and plausible |
| 9 | **Lemma A.5** (pp. 11–12) | Finite modular spectral spaces embed in complete CAT(0) ones. A homogeneous, minimal modular spectral functional H exists on the Euclidean plane. | **[34] OAI** Thm 5.8 (d=2), Lemma 5.5, Prop 5.7 | G, and this is the **load-bearing external input**. I checked the multiplicity arithmetic (2s variants; (1+σ)^e > 8s; 2s·2r f(T)/(4s) = r f(T)), the shrinking/homogenisation step and the Zorn-type minimality. Not checked: "the comparison descends to these modified tensors" (p. 11, lines "In each product replace…"), and the existence of the rational modular *plane* itself, which is only cited. See §4 |
| 10 | Lemma A.6, statement and set-up (p. 12) | Height estimate: one cannot have T₀^m = E_v + Z_v with H(Z_v) ≤ m(H(T₀)−δ) and log F_v(E_v) ≤ m a_v when Σ n_v a_v < 0. | S-unit theorem | C. The S-unit with log sizes −m(a_v+2η)+O(1) lies on the product-formula hyperplane because Σn_v a_v = −2ηΣn_v. This gives log F_v(E_v) ≤ −ηm. The choice of α and the two "−100" inequalities follow for large m |
| 11 | Microscopic convergence (pp. 14–15) | For nearly 1-Lipschitz maps into CAT(0) spectral spaces, J-scaled distances and values converge to Euclidean/H. | CAT(0) comparison; Lemma A.5 | G. I verified the displayed CAT(0) bound (1−t)(1+o(1))\|w\|² − 2fD/δ + tD² + f²/δ² by expanding the comparison inequality with t = 1/(Jδ). The diagonal-limit contradiction with A.5 is a sketch |
| 12 | Smoothing the placement (p. 15) | Barycentre smoothing gives an o(1)-close, (1+o(1))-Lipschitz map. | [39] Sturm, Props 4.3–4.4, Thms 6.2–6.3 | G: the reflection-coupling Lipschitz argument is plausible but compressed |
| 13 | Lemma A.7 (pp. 14–16) | Square estimates: modular full extensions give p(G_J) ≥ (N−1)J. Ordinary ones admit extensions with scaffold ≤ (2A+1)J, tile width ≤ W*/J and average excess ≤ 1. | rows 11–12; A.5 | G: the lower-bound step "grid values have mean distance o(1) from anchors" (p. 16) is a sketch |
| 14 | Lemma A.8 (pp. 16–17) | Choice of C, D, Y, m₀ with H(Y) < H(D), D^J ⪯ R, and Y dominating all chunk closures of nonnegative weight. | A.4, A.7 | C, given A.4 and A.7. The table checks out: (N−2±¼) vs (N−5±¼); < N−1, > N−10; < 0, > M; and the bound −100W* + W* log 2 + 2 ≤ −10 |
| 15 | Corollary A.9 (pp. 17–18) | Products of chunk closures of nonnegative weight are sums of ≤ C_ε e^{εL} bounded-block terms from Y^{JL}. | Gordan's lemma; **[34] OAI** Prop 3.1 | G: rests on [34, Prop 3.1] (exact strict comparison) |
| 16 | R^n = F_v + C_v, F_v(F_v) ≤ e^{−10J²n} (p. 18) | The discarded low-Z terms are tiny. | A3 | C (by linearity in t of the "−100" bound: ≤ (−100 + log 2)·m₀J²n + o(J²)n) |
| 17 | A6, conclusion of Lemma A.6 (pp. 18–20) | Random integral lifts to L/K (mean zero at the non-distinguished embeddings), a second-moment bound, an unnormalised trace and CRT combine into D ⪯ Y, a contradiction. | unit theorem; A.9 | G. Checked: the RMS bound e^{−10J²n}e^{C′θn}e^{(s+1)δn}, with cross terms vanishing because they are independent and centred; the union bound; U − V ∈ 2^{hn}O_K; the archimedean assembly P = (U−V) + V − A_v + O(2^{−hn}). Not fully checked: existence of lifts with tolerance e^{−B′l} at the distinguished embedding and e^{δl} elsewhere "for all sufficiently large l" (p. 19). The unit-theorem argument is stated in two sentences |
| 18 | r, p_v and short decompositions (p. 21) | Envelope p_v = lim r(T^n)/n with λ log F_v ≤ p_v ≤ H + λ log F_v; there are e^{o(n)}-term near-optimal decompositions. | — | C (including Σ F_i^{λ/w} ≥ (ΣF_i)^{λ/w} for λ/w ≤ 1) |
| 19 | Lemma A.10 (pp. 21–22) | p_v is the pointwise maximum of admissible additive local functionals (via gradients of a convex Lipschitz exponent function). | **[33] OAI** §5.2 proof of Thm 5.1 | G. The derivative step (maximiser t = e^{a/w}/(e^{a/w}+e^{b/w}) gives soft_w) is checked. The limiting argument for "scaled r converges to p of the limit" (p. 22) is compressed |
| 20 | First product inequality (p. 22) | Σ n_v(p_v − H) ≥ 0, from A.6 via short decompositions. | A.6 | C (the a_v and δ bookkeeping is right) |
| 21 | Lemma A.11 (pp. 23–24) | Each shared binary label adds ≥ ½λ log 2 to Σ n_v(p_v − H) (parity-check network). | **[34] OAI** §8.2, Thm A.1 (Gaussian cut formula) | G. The cut formula is cited, not proved; with it, GHZ gives W(S) log 2 (checked). The squared-norm multiplier Π 2^{\|S_a\|−1−b_a} per power and the count "−Mk + o(M)" (p. 24) are not fully derived |
| 22 | Simultaneous selection (p. 24) | Compactness plus separation give one family of laws with E P_v satisfying all constraints. | **[34] OAI** Cor 8.4 | G: the separation/minimax argument is checked in outline (convex compact set meets the orthant); its details are in [34] |
| 23 | Shared-label equality and direct-sum rule (pp. 24–25) | A GHZ test forces equality. The multinomial type argument gives soft_{W+λ/2} at ∞ and soft_W at finite places. | **[33] OAI** §5.1 | G: consistent (checked that the type maximisation gives the soft sum); the argument itself is from [33] |
| 24 | A9: continuity, sum bounds, translation averaging, plurisubharmonicity (p. 25) | e^{P/w} satisfies a triangle inequality. The √p_i-weighted contraction gives soft_{W(S′)+(s+1)λ/2}. Markov–Kakutani averaging. Roots-of-unity maximum principle. | [39]-type compactness | C. The optimisation p_i ∝ e^{a_i/(w′+sλ/2)} gives soft_{w′+sλ/2} exactly. The averaging of T(ζ)^n over ζ^{dn+1} = 1 extracts T(0)^n |
| 25 | **Prop. A.12** (bridge inequality) (pp. 26–27) | Separating matched legs by 2g recovers (λ/2) log d minus 2m and a log cosh loss at v\|2. | A.1 | C (algebra). The value soft_{g/2}(0, −λ log 2) is verified, the Smith form of [[1,1],[1,−1]] is diag(1,2), and the place accounting matches. Small gap: "recovery increases H by at most g log 2" (p. 26) is asserted. **Numerically tested** (row T2) |
| 26 | Def. B.1 and v(T) (pp. 27–28) | Normalised log volume, with the hub sent to infinity; for a matrix v = (λ/d)Σ log σ_i. | A.1 | C |
| 27 | Lemma B.2 (p. 28) | v is plurisubharmonic, follows a determinant rule, and has a direct-sum rule Σ p_i v(T_i) + w·H(p) with w = (max t − min t)/(2√B). | A.1, A2 width | C (the expansion re-derived; the half-perimeter gives w) |
| 28 | Negligible-increase bound (pp. 28–29) | Sums of m restrictions with norm ≤ L cost O(B^{−1/2} log m) + λ log L. | A.1 | C |
| 29 | Def. B.3, f, V_tot, v (p. 29) | Positive-primitive presentations and total/normalised volume. | **[31] OAI** §9.2 (comparison only) | C (definition) |
| 30 | Prop. B.4 (pp. 30–31) | Gap Δ, order, modular lattice, valuation, submodularity. | B.2 | G: the "literal inclusion ⇒ Δ = 0" shear with negligible increase (p. 30) is plausible but compressed. The valuation and modular-law steps are checked |
| 31 | A[s], origin, generator comparisons, L(A) ⊂ C (p. 31) | Shift automorphism; inclusion calculus. | B.4 | G |
| 32 | F_AC, X_AC, d (p. 32) | Tail integral F_AC(s) = E(X_AC − s)₊ and d = ‖X_AC‖₂. | B.4 | C (reflection identity and ½d² = ∫₀^∞(F_AC+F_CA) checked; two-block example gives \|t₁\|) |
| 33 | Lemma B.5 (pp. 32–33) | d is a metric; relative laws extend to the W₂ completion. | — | C (comonotone inf-convolution ⇒ convex order ⇒ Minkowski) |
| 34 | Lemma B.6 (p. 33) | Two-chain (subgraph) model. | Birkhoff–Dedekind | G: the downset-valuation argument is standard but compressed |
| 35 | Theorem B.7 (pp. 33–34) | The completion is CAT(0); geodesics are uξ. | B.6, [9] | C (verified ∫l(D[s])ds = L(v(Z)−v(A)) + ½(d(D,Z)² − d(D,A)²) and the resulting convexity inequality; sorting-network quantiles in the overlap are s + uξ) |
| 36 | Lemma B.8 (p. 34) | Equality case of convexity propagates isometry. | — | C |
| 37 | Prop. B.9 (pp. 34–35) | (A,B′) ↦ (A∨B′, A∧B′) is nonexpanding. | B.4 | C |
| 38 | Unbounded presentations; row actions (p. 35) | Origin component; relative law O→gO is the law of λ log σ_i(g). | B.2 | G ("up to (λ/2) log 2" Gram-matrix step asserted) |
| 39 | Lemma B.10 (pp. 36–37) | Complementary rows: f_Q(S) = f_Q^opp(S^c) + λ log\|det G\| mod o(D). | A.1 | C (sector values and the correction ≤ λ/(2e) checked; Gram–Schmidt signs checked). **Numerically tested** in the single-wire case (row T3) |
| 40 | Dual presentations (p. 37) | Duality is an isometric order-reversing involution. | B.10 | G |
| 41 | Prop. B.11 (pp. 37–38) | Interchange: V_tot(A⊗A′) = dim A′·V_tot(A) + dim A·V_tot(A′). | B.10 | G (the final inclusion–exclusion gives exactly \|j\|V_tot(A) + \|i\|V_tot(A′), checked). "Strip equality persists under deletions" (p. 38) is argued in one sentence |
| 42 | Theorem B.12 (pp. 39–40) | The centre map is affine and 1-Lipschitz into a Hilbert space; the cross term b is the inner product of centres. | **[32] OAI** §4.3; [39] Prop 2.4; [6] | G (the Reshetnyak 2ab bound and the n-copy cancellation are checked; the box seminorm argument follows [32]) |
| 43 | Centre remarks (p. 40) | Unitary and \|det\| = 1 register changes do not move the centre. | B.12 | C (the O(n) vs n² argument) |
| 44 | Theorem B.13 (pp. 40–41) | Template theorem: wire law N(0, c(t−u)²); apartments have squared distance (c/2)Σ((b_i−b′_i)² + (t_i−t′_i)²); control of permutations. | B7–B10 | G (via rows 45–53; (1) and (3) are mutually consistent: c/2·2(u−t)² = c(u−t)²) |
| 45 | Cold model H* (p. 42) | As λ → 0 the scored value converges to H*. | A.1 | G |
| 46 | Scored exterior-power formula (pp. 42–43) | lim (1/N) max_k(...) = E max_I Σ(s_i + x_i·Z), Z logistic in every direction, with error ≤ nW log(N+1). | **[34] OAI** Thm B.1 | N: external and not reproduced; load-bearing for B.14 |
| 47 | Lemma B.14 (pp. 43–45) | Cold wire law: switch volume → E max_i(s_i + t_i G_c), G_c ~ N(0,c). | row 46; [3], [5] | G. Checked: E max(Z,−a) = log(1+e^{−a}); a = log((1−p)/p); error terms g(µ)/(µ√B) = O(log B/√B) and C√Bµ; entropy ≤ g(µ). **Numerically tested** that E[Z_y² \| Z_x < −a]/a → 1 (row T4) |
| 48 | Lemma B.15 (pp. 45–47) | Mask generator volume (log d/√B)(2Mn + (Σb − Σt)/2); its lattice is the template product. | **[34] OAI** Thm A.1 | G (the volume integral is recomputed exactly: ∫(j/2 + n/2)du gives the formula, and per coordinate 2M + (b−t)/2 matches both cases; the lattice identification is a sketch) |
| 49 | Convexity, finite distance, quadratic form (pp. 47–48) | Apartment maps are affine; the cold quadratic form has coefficients c/2, with no mixed term. | B.12, B.15 | G |
| 50 | Thermal ≤ cold (pp. 48–49) | P(switch) ≤ H* + λ log √(2D), so F^thermal ≤ F^cold. | A.1 | C |
| 51 | Lemma B.16 (p. 49) | Balanced switches: F^cold ≤ lim Σ n_v E F^thermal + C√(lim log D/B). | A.12 | C (bridge bookkeeping; g = λ√log D gives the error) |
| 52 | Limiting distributions (p. 50) | Weak ultralimit of tail-integral laws; tuples in the support are realisable. | — | C |
| 53 | B10: equality of thermal and cold distances (pp. 50–53) | Long-path deficit is o(n), so every repeated step has zero deficit; coordinate lines and wall crossings become isometric; selection at all widths. | B.8, B.16 | G (deficit additivity, E d²/n² → cγ²/2 ⇒ mean deficit o(n), endpoint O(√n) replacement and the wall argument are checked; the all-width selection on p. 52 is compressed) |

**Counts: 25 checked, 26 checked with gap, 2 not checked (53 blocks).**

### Numerical tests (all passed)

- **T1. Matrix case of A.1(3)** (`matrix_test.py`). For a matrix with legs a unit distance apart, the theorem forces the local values: unitary invariance plus the direct-sum rule give P_∞ = soft_{1+λ/2}(λ log σ_i), and GL(O_p) invariance gives P_p = soft_1(λ log\|d_i\|_p) with d_i the Smith invariant factors. Also H = log rank. On 3000 random and low-rank integer matrices up to 5×5, λ ∈ [0.01, 20], both inequalities in (3) held. The minimum of the weighted sum was 0, attained at scalars. There is also an elementary proof. By Jensen, soft_w(x) ≥ w log r + mean(x). Cauchy–Binet gives Πσ_i ≥ Π d_i. So the sum is ≥ (λ/2) log r ≥ 0. The upper bound at ∞ is sharp at equal singular values, which is where λ/2 is forced.
- **T2. Prop. A.12** (`bridge_test.py`), square integer matrices, distances D ∈ {0, …, 3}, all g and λ tested: LHS − RHS ≥ 0 (minimum 0 at scalars).
- **T3. Lemma B.10** (`complementary.py`): Vol(G_S) = \|det G\|·Vol((G^{−T})_{S^c}) holds to 4·10⁻¹³ for random complex G up to 6×6 and all S.
- **T4. Lemma B.14 input** (`logistic2d.py`): the rotation-invariant planar law with logistic projections (2K·G, K Kolmogorov) reproduces the logistic tails. E[Z_y² \| Z_x < −a]/a = 1.41, 1.20, 1.10, 1.05, 1.025 for a = 5, 10, 20, 40, 80, which tends to 1. That supports G_c ~ N(0,c).

---

## 4. Suspected errors, irregularities and unstated assumptions

1. **No mathematical error found** in the algebra I could follow (pp. 1–53).
2. **Load-bearing outside claim (Lemma A.5, p. 11–12; background p. 8).** The construction of H needs a spectral functional on *every* finite configuration of the Euclidean plane whose wire lengths are Euclidean distances and whose GHZ width is the mean width. For three points this is achievable with known functionals: H = W·log F_θ, where F_θ is a quantum functional with θ_x = (W − d_yz)/W (I checked this). For four points it is not. For the unit square, known functionals (quantum and support functionals) give pair "distances" of the form θ_x + θ_y, a star metric. The square needs adjacent sides 1 and diagonals √2 with W = 2, which forces θ₁ = θ₃ ≈ 0.354 and θ₂ = θ₄ ≈ 0.146. Those values contradict the second diagonal. So H must restrict, on four or more points, to spectral points of a genuinely new kind. Christandl–Vrana–Zuiddam [11] state that quantum functionals are the only known universal spectral points for complex tensors. The existence of these new points is supplied only by OpenAI preprints [32] ("Euclidean geometry in the asymptotic spectrum of tensors") and [34, Thm 5.8], plus an unseen arXiv item [43]. None of the three is peer reviewed. If that claim fails, Theorem A.1 has no H.
3. **Other OAI dependencies.** [34] Thm A.1 (Gaussian cut formula: Lemma A.11, B.15), Thm B.1 (scored exterior powers: Lemma B.14), §8.2 and Cor 8.4 (A.11, selection), Prop 3.1 (A.9), Lemma 5.3/5.5, Prop 5.7 (A.4, A.5). [33] (ω = 9/4 paper) §5.1–5.2 is used only for proof *techniques* in Lemma A.10 and the direct-sum rule, so the claim ω = 9/4 itself is not used. [31] §9.2–9.3 is cited only as an analogy. [32] §4.3 is used in Theorem B.12.
4. **Date irregularity.** The paper is dated 9 Dec 2026 but cites [34] and [35] dated 11 Dec 2026 (p. 218).
5. **Compression.** Roughly half the blocks are proofs at sketch level (often one sentence per nontrivial step). The pages with the largest unverifiable gaps are p. 9 (A.3, direct sums), p. 11 (A.5, "the comparison descends"), p. 16 (A.7, lower bound), p. 19 (existence of lifts), p. 24 (parity-check norm multiplier), p. 38 (strip equality with deletions) and p. 52 (all-width selection).
6. **Unstated but harmless conventions.** Σ_{v|∞} n_v = Σ_{v|2} n_v = 1 is used tacitly in A.11 and A.12; it is correct for n_v as defined. Leg movement for P_v follows from (4) applied to the identity map; supplying a wire would cost an extra λ log q, so (4) is the right route. Section B6 needs √2 ∈ K, which is adjoined.

---

## 5. Plain-language account

**What the theorem is about.** For a single nonzero number c in a number field, the "product formula" says that the sizes of c measured at every place (the ordinary absolute value, and a p-adic size for every prime p) multiply to exactly 1. Taking logarithms, the local measurements sum to zero. For a vector you take the largest coordinate at each place, and the sum becomes nonnegative. That sum is the vector's height, a measure of arithmetic complexity.

The paper asks what replaces this when the object is a *tensor*: an array with several indices, whose indices are placed at points of a plane. The "global" measurement H(T) depends only on the shape of the tensor and the geometry of where its indices sit. For an ordinary matrix whose two indices are one unit apart, H is the logarithm of the rank. H adds under tensor products and cannot increase under the operations allowed at each point.

**What it claims.** For each weight λ > 0 there is, at every place v, a random local measurement P_v that mixes the shape with the sizes of the coefficients at that place. It never exceeds the global value plus λ times the log of the coefficient size. On average, summed over all places with the usual weights, it is never less than the global value. For a single number, both statements reduce to the product formula. So the theorem is a "product formula for tensors". The total shortfall over all places is bounded by λ times the tensor's height.

**What I checked.** For matrices, the theorem fixes the local measurements completely. At infinity they are a soft maximum of the logs of the singular values. At a prime p they come from the Smith normal form. I verified the theorem in that case numerically on thousands of matrices, and also found a short proof of it. The constant λ/2 at infinity is exactly what the singular values require. The bridge inequality, the duality identity of Section B and the Gaussian wire law also pass numerical tests. I followed most of the proof skeleton line by line: the unit-theorem scaling that brings in the product formula, the random-lifting and trace trick, the envelope argument, and the CAT(0) metric on "presented lattices" in Section B. I found no arithmetic or sign mistakes.

**What I could not check, and why it matters.** The proof needs a global functional H that behaves like Euclidean geometry: wires between points cost their straight-line length, and fully shared labels cost the mean width of the point set. I showed above that no known tensor functional can do this once there are four or more points; already a square fails. The paper takes the existence of such an H from two other OpenAI preprints, [32] and [34]. Those are not peer reviewed and not available here, and the result would be a significant new theorem about the asymptotic spectrum of tensors. Several other key ingredients are imported from the same preprints: the Gaussian cut formula, the scored exterior-power formula and the selection argument. In short, Sections A–B are internally consistent, but Theorem A.1 is not independently verified, and it cannot be from this paper alone. Its truth hangs on [32]/[34].

**Relevance to the RH claim.** Theorem A.1 is used in the RH preprint as its Theorem 4.2 / eq. (2.6). Any confidence in that step must therefore rest on [32]/[34], not on this paper.

---

## What this means

I found nothing wrong in pp. 1–53, and every testable formula passed. The theorem the RH proof leans on still rests on an unverified, apparently new result in OpenAI's own preprints, which I could not check.

**Run, sent, changed:** I ran four local Python tests (in `ACH_A_B_tests\`). I created only this report and that test folder. I sent nothing, published nothing and changed no other file.

**Next:** do you want me to try to obtain and check [32] "Euclidean geometry in the asymptotic spectrum of tensors" and [34] Thm 5.8? That is the one step that could settle Theorem A.1.
