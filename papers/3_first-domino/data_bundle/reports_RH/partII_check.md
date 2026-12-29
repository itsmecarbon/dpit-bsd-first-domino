**Verdict:** I found no arithmetic, index, sign or normalisation error in Part II (printed pp. 37–62). It is a self-contained toolkit of tensor-functional calculus. It never mentions ζ. All its steps that I could follow hold, provided the external inputs hold. Most of those inputs are unrefereed OpenAI preprints ([Geom], [ATG], [ACH]), and I did not check them.

Source: OpenAI, *The extended Riemann hypothesis for Dedekind zeta functions*, 11 Dec 2026, 145 pp. (erh384.pdf). The PDF index equals the printed page minus 1, and page numbers below are printed pages. Part II starts at the foot of p. 37 and ends on p. 62, where Part III begins.

## 1. Part II line-by-line check: stop after this report

**Estimated outcome (stated before reading):** at best this confirms that one part of a long argument is internally consistent. A check of one Part cannot settle RH, and it is not a new discovery for Ajay. **Actual outcome:** the same. Part II is internally consistent. The load-bearing risks sit outside it, in Theorem 4.2 / [ACH], [Geom], Part III and Parts V–VI.
**Best case of going further inside Part II:** small. The remaining value lies in Parts III–VI and in the external preprints.

---

## 2. Statement-by-statement table

Status key: **checked** means I followed every step as written. That is conditional on the listed external inputs, which I did not check. **gap** means checked with a gap, and the exact step is named. **not checked** means I did not follow it.

Numerical tests were run with `<scratch>\p2checks\checks.py`, and every one passed. The results are quoted in the rows.

Common standing inputs used throughout:
- the axioms for geometric tensor functionals H, J and for local functionals P (§4.2, p. 28);
- the existence of H (Theorem 4.2, built on [ACH, Thm A.1]);
- J from Lemma 4.3.

### Section 6: Reading a finite value (pp. 37–44)

| # | What it says (one sentence) | Depends on | Status / notes |
|---|---|---|---|
| **Lemma 6.1 (Reveal)**, p. 38 | If a d-valued value is available at every point of S ⊆ T, copying it to all of T raises H or J by at most (W(T)−W(S))·log d. | §4.2 axioms. External: [Geom, Lemmas 2.1, 2.3] (spectral points extend to F̄ and are monotone on Zariski closures), [CHNVZ, Cor. 2.4]. Alternative route: [ATG, (A.3)], [Geom, Prop. 5.2]. | **checked.** I verified the interpolation degeneration A^{⊗n}⊗Δ_T(M) ⇝ A'^{⊗n}⊗Δ_S(D) with D=d^n and M=(1+\|T\|)D. The degree bound (\|T\|−1)(D−1) < M holds. The Lagrange substitution y=u+λx holds. The limit at λ^{-1}=0 gives v(u) on S\{o} and v(x) on T\S. Bookkeeping: n(p(A')−p(A)) ≤ W(T)(log M) − W(S) log D = (W(T)−W(S))log D + W(T)log(1+\|T\|). Worry I checked: the degeneration order grows with n. That is harmless, because a spectral point satisfies f(target) ≤ f(source) for every single degeneration (Strassen, by powering the fixed degeneration), so no log(e+1) loss arises. |
| **(6.1)**, p. 39 | Submodularity: W(B∪T)−W(B) ≤ W(T)−W(S) when ∅≠S⊆B∩T. | Lemma 6.1 | **checked.** In the plane it is immediate from h_{B∪T}+h_S ≤ max(h_B,h_T)+min(h_B,h_T). Tested on 200 random configurations with 0 violations. |
| **Definition 6.2 (finite read / mask, baseline)**, p. 39 | A read of x on profile f = min_i h_{K_i} sums over all share tuples (u_i) with Σu_i = x, copying u_i on K_i. The baseline is the same construction for x=0. | — | **checked.** The claim that every profile is such a minimum holds (polyhedral-norm majorant plus LP). The worked example "segments to (1,0),(0,1) give (1−1/√2)log\|G\|" is numerically confirmed: ∫min(h1,h2)dµ = 0.292893 = 1−1/√2, with µ = half arc length. W({x,y}) = \|x−y\| is also confirmed. |
| **Theorem 6.3 (normalised increments)**, pp. 40–41, incl. **(6.2)** B = log\|G\|·∫(Σh_{K_i} − f)dµ | (1) Normalised increment ≥ 0. (2) Baseline formula (6.2). (3) The increment depends only on f, is monotone, and is 1-Lipschitz in ∫(g−f)_+. (4) It is jointly convex in scale factors. | Lemma 6.1; §4.2 convexity, homogeneity, movement bound | **checked.** Nonnegativity follows because a convex function of scale that vanishes on [0,ε] is ≥ 0. Lower bound B ≥ C: the Minkowski-addition step adds exactly (k−1)W(Z) to both sides. Z is built from min(a,b)=a+b−max(a,b). Each enlargement step costs ∫(max(h',g)−max(h,g)), and the change in C is the same quantity. Upper bound B ≤ C: the induction closes, since max(g,h_k)−g = h_k−min(g,h_k). Sanity check: for k=2, (6.2) equals W(K1∪K2)log\|G\| (numerically equal, 2.75360 = 2.75360). |
| **Corollary 6.4**, p. 41 | A free label x∈G held as a diagonal on U: reading it on f has normalised increment log\|G\|·∫(f−h_U)_+ dµ. | Thm 6.3(2) | **checked.** It follows from (6.2) for the list (K_1..K_k,U). |
| **Lemma 6.5 (marginal bound)** with **(6.3)**, pp. 42–43 | For J and G=Z/q^e: appending copies of integer linear forms of x raises J by at most the amount it would for a fresh free tuple with the same copies. | Lemma 6.1 technique. External: Witt-vector facts [Hes, Lemmas 8, 12] (q = V∘F; Teichmüller scaling (z_i)↦(λ^{q^i}z_i)), which are standard. | **checked.** G^n ≅ W_e(F_{q^n}) as a Z/q^e-module. The degrees in y are ≤ C(q^n−1) with C independent of n, so choosing q^c > C makes Lagrange interpolation on the larger grid valid. L(y)−[λ]L(x) at y=u+[λ]x equals L(u), and [λ^{-1}]L(y) equals L(x)+[λ^{-1}]L(u), both regular at λ^{-1}=0. The error term is cJ(F1)/n → 0. |
| **Theorem 6.6 (knowledge rules)**, pp. 43–44 | Rules (copies; homomorphisms; sums → min; biadditive → infimal convolution; max of two profiles) certify reads with zero normalised J-increment, stable under extension of the context. | Thm 6.3, Cor 6.4, Lemma 6.5; LP duality h_A∗h_B = h_{A∩B} | **gap (p. 43, first paragraph of proof).** The reduction "it suffices to prove each rule when the inputs are already given as sums of shares", and the persistence "after any allowed extension", are argued in a few lines by reordering. I accept them but did not verify every ordering case. The rest is **checked**: h_A∗h_B = h_{A∩B} was confirmed numerically (1.21 vs 1.21), and the max rule works out to a fresh computation equal to ∫max(f,g) plus Lemma 6.5 with the left inverse by projection (no division by q). |

### Section 7: Pressure and masks (pp. 44–57)

| # | What it says | Depends on | Status / notes |
|---|---|---|---|
| **Definition 7.1** (sector, rate, pressure R_Q), p. 45 | Pressure = sup over sector sequences of limsup (Q(sector) + score)/N, with degrees O(N). | — | **checked** (definition). The claim R > −∞ for nonzero arrays holds. |
| *Unnumbered (p. 45–46): additivity of pressure* | R is additive under tensor products when at most one factor is marked. | padding argument | **checked.** |
| *Unnumbered (p. 46): marker removal* | If T_{N,D}(S) = S^{k(D)}U_{N,D}, the pressure is that of U with charge added to the scores. | — | **checked.** |
| *Unnumbered (p. 46): convexity/homogeneity of pressure* | Pressure is jointly convex in placements and scores, and homogeneous for geometric functionals. | §4.2 | **checked.** Sector-wise convexity passes to limsup and sup. |
| **Lemma 7.2 (sector comparison)**, p. 46 | If each target sector is a sum of e^{o(N)} local images of source sectors with score loss ≤ Nη+o(N), then R(target) ≤ R(source)+η. | (4.2) sum bound | **checked.** The sum error W(E)log M = o(N). |
| **(7.1)** Bose system entries, p. 46 | Entry = [Y^d](T_ℓ Π u_j^{n_j}), score Σb_j n_j − Σσ_i d_i. | — | definition. Sign conventions are consistent with Example 7.3. |
| **Example 7.3**, p. 47 | Row Y and tap z−Y: the entries are C(n_i,d_i) z^{n_i−d_i} up to sign. Shifting both intercepts by ε changes the score by ε(n−d), the exponent of z. | (7.1) | **checked.** |
| **Lemma 7.4 (tap rules)**, pp. 47–48 | Adding taps never lowers pressure. Duplicates, dominated pairs, row taps, linear combinations, products and locally held values come free. | Lemma 7.2; convexity | **checked.** A pair below the max of available affine functions lies in conv + downward ray (separation), so convexity lets the duplicate move. The binomial local map 1_{n=r+s}ΠC(n_h,r_h) gives polynomially many totals. |
| **Remark 7.5 (products of profiles)**, p. 48 | Product of reads on F, G is read on F∗G. Every PL function is a finite min of convex PL functions. | LP duality | **checked.** |
| **Lemma 7.6 (universal increment)**, pp. 48–49 | R(T⁺)+R(M) ≤ R(T)+R(M⁺): new taps add no more pressure in the real system than in the free linear model. | Lemma 7.2, 7.4; additivity | **gap (p. 49, final paragraph of proof).** The translation identity [Z^n]G(Z+z)=Σ_j C(n+j,j) z^j[Z^{n+j}]G is checked, as are the cancelling row/tap scores and the polynomial count of totals. The claim "the sectors so obtained include every nonzero sector of T⁺⊗M with unchanged scores" is asserted in two sentences, and I did not reconstruct the full sector correspondence. |
| **(7.2) and the Bose measure ν**, pp. 49–50 | The unique measure ν with ∫A(P)_+dν = F(A) = \|x\|log(1/(1−e^{−a/\|x\|})). Line density Σn e^{−n\|y\|} = 1/(4sinh²(y/2)). ν = 2Σ_n law(U/n), U = √(2E)·G. | wire value \|x\|log C(N+d−1,d) | **checked.** Numerically: sup_d (1/N)log[C(N+d−1,d)e^{−ad}] → 0.68575 at N=10⁴ vs log(1/(1−e^{−0.7})) = 0.68634. The density identity is exact. ∫(y−a)_+ density = F(A) to 16 digits. Monte Carlo E(U₁)_+ = 0.5009 (claim 1/2). The uniqueness argument via the second moment and Fourier is accepted. |
| **Lemma 7.7 (sharp radial bound)**, pp. 50–51 | 0 < dν_t/dΛ ↑ 1 as t→∞, with Λ = dµ dr/r². Projected density ≤ \|u\|/x². ν_t{s>s₀} = 1/(t(e^{s₀/t}−1)) ≤ 1/s₀. | ν | **checked.** Numerically: the ratio 4h³Σn²ρ(nh) with ρ = K₀/(2π) is 0.299, 0.879, 0.982, 0.9976, 0.99998 at h = 5, 2, 1, 0.5, 0.1, so it increases to 1 as h = r/t ↓ 0. y³cosh y/sinh³y is decreasing from 1. 4∫v²ρ = 1.0000000. The tail formula is confirmed (1.090732 = 1.090732 at t=3, s₀=0.8). |
| **Theorem 7.8 (Bose pressure)** with **(7.3)**, pp. 51–53 | For linear models with strict intercept gaps, R = ∫(w(P) − ΣB_i(P))dν, where w is the max basis weight. This holds for every geometric functional, and for local functionals when reduction preserves bases. | Lemmas 7.6, 7.9, 7.10; Lemma 4.3; matroid greedy [Edm] | **checked.** Insertion step: the pointwise gain of the max-weight basis is (A−g)_+, tested on 300 random matroid instances with 0 violations. Convexification by Z works because each downward kink is cancelled by a segment's upward kink. The equality argument works because "integral − pressure" is nondecreasing and 0 at both ends. |
| **Lemma 7.9 (extrusion)**, pp. 51–52 | Translating a layer of taps by A raises pressure by exactly rF(A). | Lemma 7.6, subadditivity | **checked.** Upper bound by splitting the placement. Lower bound by R_j−R_{j−1} ≤ R₁−R₀ and R_k ≥ krF(A). |
| **Lemma 7.10 (one row)**, pp. 52–53 | For one row, R(h) = ∫h dν for every convex tap profile h. | Lemma 7.9; Hahn–Banach; Riesz | **checked.** Sublinearity of L, L(h₀)=R(h₀) and L(−Z)=−R(Z) all verified. There is no equatorial mass because F(x,−a)→0. |
| **Definition 7.11 (read by decomposition; mask; dummy)**, p. 54 | A read of z on g ≤ max_i min_j g_ij. A mask with clauses f_0..f_r. Normalised pressure subtracts the dummy pressure. | Thm 7.8 (finiteness of dummy) | **checked** (definition plus finiteness). |
| **Theorem 7.12 (mask theorem)**, pp. 54–55 | Adding a mask of profile f, given a read on g with f(0)<g(0): R₀+R_d ≤ R₁ ≤ R₀+R_d+∫(f−g)_+dν. | Lemma 7.6, Thm 7.8; graphic matroids | **checked.** Lower bound: sectors with equal mask row and tap totals contain no power of z. Upper bound: potentials and a path model, with a maximum spanning tree for strictness. The rank difference 1{g*<b≤f} matches Fig. 7.1 (enlarged path +1 rank exactly when the old terminals are disconnected). |
| **Remark 7.13 (envelope principle)**, pp. 55–56 | Normalised increments depend only on the envelope E: C₁−C₂ ≤ ∫(E₁−E₂)_+dν. | Thm 7.12 | **checked.** |
| **Lemma 7.14 (Frobenius read)**, pp. 56–57 | In characteristic ℓ, an F_ℓ-valued z read on F ≥ v·s on a band S covering (0,∞) mod ℓ^ℤ can be copied to vD at pressure cost O(1/t). | z^ℓ=z; Thm 7.12; Lemma 7.2 | **checked.** The dilates ℓ^aS with a≥1 cover s>max S. Tap vs−C, then Vandermonde in powers 0..ℓ−1 with 1+N(ℓ−1) totals gives loss N(ℓ−1)C/t. |

### Section 8: Radial probes (pp. 57–62)

| # | What it says | Depends on | Status / notes |
|---|---|---|---|
| **Definition 8.1 (probes, depth rules)**, pp. 57–58 | Depth bounds derived from copies, probes, min/max, linear combinations, products (∗), q^j-powers (hf(P/h)) and splits. | — | **checked** (definition). The remark that u^q≠u for split indeterminates is correct and is respected later. |
| **Theorem 8.2 (probe rules)** with **(8.1), (8.2)**, pp. 58–62 | Probe increments C(L) exist and are order-independent. (1) 0 ≤ C(L,(x,f))−C(L) ≤ ∫(f−g)_+dΛ. (2) Convex in scales. (3) Bounded by finite-read increments. (4) J(T′)−J(T) ≤ C(L)+Σ∫_D(V_i·P−g_i)_+dΛ. | Thms 6.3, 7.12, Lemma 7.7, Lemma 7.2, x^{q^j}=x | **(1), (2), (4): checked.** Mask approximation error ≤ εν_t(supp f). Domination ν_t ≤ Λ. Completion via taps at (V_i,−A/t), Vandermonde in powers 0..q−1 with ((q−1)N+1)^l sectors, loss l(q−1)A/t. Deficit probes p_{i,ε} then dominated convergence. **(3): gap (p. 61, §8.3.1, "add the finite reads one copy at a time").** This applies Thm 6.3(1) inside sectors of a Bose system whose degree legs sit at the same points as the share legs. The text asserts this is allowed ("arbitrary tensor depending on the current label"). I believe it, but it is the one place where the finite theory of §6 is imported into the infinite/degree setting without a separate lemma. |
| **Corollary 8.3 (joint copies on one shell)**, p. 58 | 0 ≤ J(T′)−J(T)−C(L) ≤ Σ∫_D(H_i−f_i)_+dΛ. | Thm 8.2(1),(3),(4) | **checked.** |
| **Example 8.4**, p. 59 | ∫_D(V·P)_+dΛ = ‖V‖log q for any shell D. A single free label gives increment ‖V‖log q. | Λ | **checked.** Numerically 2.277629 = 2.277629 with a deliberately irregular ρ. |

### Counts

- **Total statements in range: 38.** That is 34 numbered blocks (definitions, lemmas, theorems, corollaries, examples, remarks and numbered equations) plus 4 unnumbered claims (additivity, marker removal, convexity of pressure, existence and uniqueness of ν).
- **Checked: 35.** This includes 5 definitions, whose claims were checked.
- **Checked with gap: 3.** Theorem 6.6, reduction and persistence paragraph (p. 43). Lemma 7.6, sector correspondence (p. 49). Theorem 8.2(3), sector-wise use of Thm 6.3 (p. 61).
- **Not checked: 0 within the range.** The external inputs listed below were not checked.
- **Suspected errors: none found.** There are no arithmetic, index, sign or normalisation errors. All 12 numerical tests agree to numerical precision. Only presentation points came up: the letter D is used for (1,0), for degree totals and for the shell, and N, R are redefined in §7. Neither is a mathematical error.

### External inputs that Part II relies on (not verified here)
- [Geom] OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (Nov 2026, unrefereed): Lemmas 2.1–2.3, Prop. 3.3, Prop. 5.2, Thm 5.3.
- [ATG] OpenAI, *Arithmetic tensor geometry* (Dec 2026, unrefereed): (A.3), Thm A.1 (Gaussian cut formula), App. B.
- [ACH] OpenAI, *Adelic comparison for tensors and Hodge filtrations* (Dec 2026, unrefereed): Thm A.1, via Theorem 4.2. This gives the existence of the single H with the product formula (4.4). It is the most load-bearing external input.
- [CHNVZ] Christandl–Hoeberechts–Nieuwboer–Vrana–Zuiddam (STOC 2025): Cor. 2.4 (closedness of sublevel sets).
- [Strassen 1988], [Edmonds 1971], [Hesselholt, Witt vectors]: standard.
- [HC], [Lü]: cited only for comparison.

---

## 3. What Part II does in the proof that no zero lies off the line

The proof is a contradiction between two bounds for the same quantity, the **excess per output** (5.1), p. 33:

  e(T) = ( J(T⁺) − H(T) − B_low ) / n,  B_low = (log q) Σ_i ∫ (V_i·P − h_{K_i}(P))_+ dµ(P).

- **Theorem 5.5 (Part III), p. 36.** If ζ_K has a zero with ½ < Re s < 1, Lemma 3.3 gives a persistent prime excess m·S(X,s;E) ≥ m log q + m^ξ ((2.4), p. 9, and (3.4)). Every admissible family then satisfies J(T⁺) ≤ H(T) + B_low + o(n), so e(T) ≤ o(1).
- **Theorem 5.6 (Parts IV–VI), p. 36.** For one admissible family, e(T) ≥ (Δ log q/100)·A − o(A), with A = ⌊√log m⌋ → ∞ and Δ = ½∫_2^3 dt/(1+t²)^{3/2} > 0 (= ½(3/√10 − 2/√5) ≈ 0.0271).
- **Proof of Thm 1.1, p. 37.** Apply 5.5 to the family of 5.6, which forces c₀A ≤ o(1), which is impossible.

Part II supplies the calculus used on **both** sides. Fig. 2.2, p. 13, says so explicitly: "Both use the theory of powers in Part II." Concretely:

1. **Making the allowance B_low legitimate (Lemma 6.1).** The definition of e(T) subtracts B_low as the maximum possible gain from the residue copies of the low signals. Lemma 6.1 is what makes J(T_low) ≤ J(T) + B_low ≤ H(T) + B_low true (p. 33, after (5.1)). It gives ne(T) ≤ J(T⁺) − J(T_low). Without it, B_low would not be an upper bound, and Theorem 5.5 would not mean e ≤ o(1). Lemma 6.1 is used again for free intermediate copies (p. 84) and for extending copies to V_i (p. 86).

2. **Turning Frobenius congruences into savings in the product formula (§7, used in Part III, pp. 63–86).**
   - The product formula (2.6)/(4.4) states 0 ≤ Σ_p (H(U) − B_p(U)) ≤ log‖U‖₂. It is applied to a *sector* of a Bose system chosen to nearly maximise the H-pressure R = sup (H(sector)+score)/N (Def. 7.1).
   - Example 7.3 shows that shifting intercepts measures the exponent n−d of a signal z. That is how "m tags at each prime p ∈ (X/s)E" becomes a saving of k·m·S(X,s;E) against the height k(m log q + o(log m)) (p. 14).
   - The **mask theorem 7.12** and **envelope principle 7.13** give the upper bounds ∫(f−g)_+ dν_t on the cost of each new read or power request. The Bose formula (7.3) computes dummy pressures exactly. Lemma 7.7's ν_t ↑ Λ = dµ dr/r² is the measure in which every such cost is paid (used on pp. 64–75, 79, 84).
   - **Lemma 7.14** finally recovers the exact residue copies from powers on a band covering (0,∞) mod q^ℤ, at cost O(1/t) (used pp. 82–83, 86). The last step of Thm 5.5 is "apply Lemma 7.14 … delete all sensors … leaving precisely T⁺. This gives (5.6)" (p. 83).

   In short, every inequality "pressure increase ≤ ∫(…)_+ dν_t" that Part III sums over primes is a Part II statement. If any of them were too optimistic, the upper bound J(T⁺) ≤ H(T)+B_low+o(n) could be false.

3. **Computing the lower bound exactly (§6 and §8, used in Parts IV–VI).**
   - Theorem 6.3, (6.2) and Corollary 6.4 give the exact normalised increment of a fresh digit: log|G|·∫f dµ. This is the source of the "nm(log q)…" and "ΔA log q" gains (pp. 88–92).
   - The knowledge rules (Thm 6.6) let reads that the construction already "knows" cost nothing (pp. 86, 89–92, 115, 139).
   - Theorem 8.2, through (8.1)–(8.2), bounds the increase from a reflected copy below by the probe increment minus a deficit integral over a shell D = {1 ≤ ρ ≤ q} (Section 18, pp. 117–119). This is where the gain c₀A per output is certified.

So Part II does not exclude a zero by itself. It is the exchange rate between "information made available" and "value of H or J". Part III spends it on the prime side and Parts IV–VI on the digit side. The two sides can be compared only because Part II's statements hold for **every** pair H, J satisfying the §4 axioms, with the same H and J throughout (Thms 5.5, 5.6 both say "fix any H … any associated J").

---

## 4. Plain-language account (for a reader with one course in analytic number theory)

**The overall strategy.** You know the classical picture: if ζ had a zero ρ = β + iγ with β > ½, the explicit formula would make primes in some ranges noticeably more frequent than the prime number theorem predicts, by about x^{β}. The paper turns this into an "excess of primes" in a union of intervals of total logarithmic length log q. It then tries to show such an excess is impossible, by an argument modelled on the Stepanov–Bombieri proof of the Riemann hypothesis for curves over finite fields.

In Bombieri's proof, one builds an auxiliary function that vanishes to high order r at every rational point, but whose poles are controlled. Counting zeros against poles gives the bound. Over the integers, the analogue of "vanishing at a point" is "divisible by a prime p". The analogue of "degree of poles" is "logarithm of the size". The bridge between them is the product formula: for a nonzero integer n, Σ_p v_p(n) log p = log|n|.

**Why tensors appear.** A single integer cannot carry enough "multiplicity" at all primes at once while staying small. The paper replaces the integer by a *tensor*, a multi-index array of numbers. It replaces "log of the size" and "p-adic valuation" by *tensor functionals*: H (characteristic zero), J (over the finite field F_q), and local functionals P at each prime. These come from Strassen's theory of the asymptotic spectrum of tensors, the same theory used to study fast matrix multiplication. The authors place each index of the tensor at a point in an auxiliary plane, and the functionals then behave like geometry. A shared label with r values at two points a distance ℓ apart is worth ℓ·log r. A label shared by several points is worth log r times half the perimeter of their convex hull. Theorem 4.2 (outside this Part) asserts a product formula for tensors: savings at the primes cannot exceed the size at infinity.

**What Part II does.** Part II is the bookkeeping manual for these functionals. It answers three questions.

1. *How much does it cost to make a value visible at new places?* (Section 6.) Copying a label from a set S to a larger set T costs at most (mean width of T − mean width of S)·log(number of values) (Lemma 6.1). If you want a value visible "in different directions", you split it into random shares, put one share on each region, and pay a computable amount. Theorem 6.3 gives the exact formula, and the formula is an integral over directions of a minimum of support functions. Theorem 6.6 lists cases where the cost is exactly zero because the information is already "known".

2. *How much does it cost to ask for powers of a value?* (Section 7.) This is the analogue of asking that a polynomial vanish to order m. Instead of the value z itself, one works with all powers z^n at once, each with a "score". The best achievable value per copy, the *pressure*, turns out to be an integral against one universal measure ν on the plane. On each line ν has density Σ_{n≥1} n e^{−n|y|} = 1/(4 sinh²(y/2)). This explicit formula (Theorem 7.8) is attractive and verifiable: it is the large-deviation rate of a sum of geometric random variables, written as an integral. The mask theorem (7.12) says that asking for a new power profile f, when you already have g, costs at most ∫(f − g)₊ dν. That one inequality carries most of the weight.

3. *How do you get back from powers to the actual value?* (Sections 7.7 and 8.) In a field with ℓ elements every value satisfies z^ℓ = z, which is Fermat's little theorem again. So knowing the powers of z on one band of scales gives them on all scales (Lemma 7.14). That recovers an honest copy of z cheaply. Section 8 packages this as "probes on a shell".

**What this means for RH.** Part II contains no number theory and no ζ. It is a toolbox of inequalities about these tensor functionals. I checked its 38 statements and found no error. The formulas I could test numerically agreed exactly with the paper.

But the decisive questions lie elsewhere:
- (a) Do functionals H with the claimed product formula (Theorem 4.2) really exist? That rests on an unrefereed companion preprint [ACH].
- (b) Does Part III really turn a zero off the line into savings at enough primes?
- (c) Does the construction in Parts IV–VI really achieve a gain growing with A?

A clean Part II is necessary, but it gives little evidence that the whole argument is correct.

---

## What this means

- **Run:** a full read of pp. 1–18 (orientation), pp. 26–36 (§§4–5, for definitions) and Part II pp. 37–62. I also ran 12 numerical tests (script: `<scratch>\p2checks\checks.py`).
- **Not run:** checks of [ACH], [Geom] or [ATG], and of Parts I, III–VI.
- **Not sent or changed:** nothing was published, sent or contacted, and no other files were modified.

Next topic: which part should be checked next? Part III (Theorem 5.5), where the zero off the line is actually used, or the companion preprint [ACH] behind Theorem 4.2?
