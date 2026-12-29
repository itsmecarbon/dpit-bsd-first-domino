# Chapter 7 check: "The upper bound for the Mordell–Weil rank" (printed pp. 417–505)

**Overall verdict:** I found no arithmetic, sign or normalization error in the final assembly. The chain m ≤ liminf inf Q ≤ lim E Q = lim T_L = r_an is internally consistent: every weight, factor ½, factor 2/L, h_j-sum and error exponent I recomputed agrees with the text. It is **not** a verified proof, though. Most of the chapter's deep statements (Prop. 7.7, Thm. 7.12, Thm. 7.29, §7.6) rest on a nonstandard "restriction system" and flag calculus defined in the companion preprint [34] and in Chs. 3–6, and I could not follow those steps line by line. The chapter also uses two inputs that are **not established mathematics**:
1. a prime-number-theorem error term with a power saving, Σ_{p≤x} log p = x + O(x^{2/3}) (p. 419), taken from [36, Lemma 3.20] "with exponent .6";
2. (at the final step, via §2.5) the explicit-formula limit lim T_L = r_an from [36]. As far as I know (not checked against the literature here), that limit is only known under the Riemann hypothesis for L(E,s), which is the subject of [36].

Source: `<scratch>\openai_math\paper.pdf`. Text was extracted with pymupdf. Printed page = PDF index + 1. Context was read from pp. 1–11 (intro, §1.3) and pp. 15–23 (§§2.1–2.5, Prop. 3.1, §3.1.1), because the final assembly closes those statements.

Status key:
- **checked**: I followed every step.
- **checked with gap**: the exact unfollowed step is named.
- **not checked**: the reason is given.
- **def**: a pure definition with no proof obligation. I read it and checked that later uses are consistent with it. Definitions that contain a computable claim are graded like statements.

External inputs are named by their labels in the paper. The notation "Ch3–6" means results proved elsewhere in the same paper, outside this range.

---

## 1. Statement-by-statement record

### §7.1 Comparing local filtrations with a flag on sections (pp. 417–419)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 7.1 | The penalized height of a flag is P_X(F) = H(F) + (λ/2)ρ(F,X)², where H is minus the flag degree divided by the mass and ρ is RMS distance. The cap is A = m¹². | Thm 4.16 | def |
| Def 7.2 | Defines the global band (R′, R′e^{1/J′}) with thickness T′J′ and width T′, and the anchor slot at a₀ = 1/Q₀(1.13), with log length a₀^{1/20} and thickness √a₀. | Def 6.1, (1.13) | def |
| Def 7.3 | Remote primes √R′ < p < R′² specialize the band onto a slot. Each hit contributes tJ′(1−e^{−1/J′}) log p / R′, and summed over hits this gives total length ν = t(1/s₀ − 1/s₁). | (3.15); [36, Lemma 3.20] | **checked with gap**. I recomputed the per-hit integral and the substitution p/R′ = 1/s and both are correct. The step "weights log p/R′ give Lebesgue measure to the required precision" needs the power-saving prime estimate (see §3, issue A). |
| Ex 7.4 | Projections can merge lines: span(1,0) and span(1,1) both project onto the same line. | — | checked |
| Def 7.5 | Paired degree (7.1) = d_raw(U) − avg_i len(n(U)/(n(U)∩2ⁱN′)) − len N′/m′. The corrected degree is the max over masks N′. | [34 §7.5] | def |
| (7.1) | The formula for the paired degree. | — | def |
| Def 7.6 | A pair is balanced when the leakage under the remote unit actions is J′-negligible. | — | def |

### §7.2 Specialization to common quotients (pp. 419–430)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Prop 7.7 | Specialization to the comparison space. (1) The corrected subdegree is ≤ the original subdegree, with equality on deep cuts. (2) The node map measures horizontal length with weight 1/s. (3) Global cuts specialize with length multiplied by ν. (4) Both maps are equivariant. Deep subbundles have canonical balanced lifts. | [34 §§7.3, 7.5, 16.1–16.3]; Thms 3.34, 3.85; Lemma 3.87; §3.7.3 (class Q); [36, Lemma 3.20] | **checked with gap**. Pieces I verified: the interior-cell weight (1−4δ)/δ·(e^δ/s′ − 1/s) = (1+O(δ))/s (p. 427); h_± = γD(1±4δ) being sufficient (p. 422); the identity Δ(U,V) = 2r(U\|V) + \|V\| − \|U\| (p. 427); and the cancellation of the leading W-terms between (7.2)–(7.3) and the penalty. Steps I did not follow: the local ideal computations (p − X^p), (p − X)^{nD} in "the local model of [34 §16.3]" (pp. 421–422); the stabilized-cokernel additivity (p. 423); the polynomial-evaluation construction of maximizing masks (pp. 424–425); and every "legal / strictification / coarsening" step. All of these need [34]. The power-saving prime estimate is also used (issue A). |
| (7.2) | \|n(X)\|/T ≥ L(X) := Σ_j \|X_j\|/s_j. | above | checked with gap (same as Prop 7.7) |
| (7.3) | d_raw(X) ≤ d_raw(whole) − (W + w − µ)(ν − L(X)). | above | checked with gap. The slicing argument is followed. The "tower transition rule" comes from [34]. |

### §7.3 Interpolation on a single space of sections (pp. 430–433)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 7.8 | The relaxed height on the anchor is the inf of st(−d/ν) over nearby capped flags. | — | def |
| Prop 7.9 | Calibration. (1) Y_v minimizes P_{X_v} on sections, with minimum r_alg + (λ/2)ρ(X_v,Y_v)². (2) On the anchor, insertion gives relaxed height r_alg·c·v·st avg u². | Thm 7.29, Cor 7.32, §7.6, Thm 4.16 | **checked with gap**. I verified the minimum value: in Def 7.47 with ξ = −r/λ and ζ = −2/λ the gradient vanishes and the value is r + (r²+2r)/(2λ). I also checked that ρ²(X_v,Y_v) = (r/λ)² + ½·r·(2/λ)² = (r²+2r)/λ², so the two expressions agree. I verified (2) from Cor 7.32 and Def 7.47 (L(j) = j − O(j²/λ)). The transfer to all widths (§7.6.5) depends on Thm 4.16, the Ch. 6 motion and [34]. |
| Def 7.10 | A common insertion applies the same M(k) to X₁ and Y₁ everywhere. x_a and y_a are their anchor relaxed heights. | — | def |
| Def 7.11 | The Huber function H_r(d) = ½(d² − (\|d\|−r)₊²). The average of (d−δ)₊ over uniform δ ∈ [−r,r] equals H_r(d)/(2r) + d/2 + r/4. | — | **checked** (all three cases \|d\|≤r, d>r, d<−r) |
| Thm 7.12 | Interpolation identity (7.4). With D ≥ 0: D = λ(x_a−y_a)/ε² − L + H₁V₁ − C + O(J₀) + o(1). The one-slot form is L ≤ λ(x_a−y_a)/ε² + O(J₀) + o(1). | §7.4, Prop 7.7, Prop 7.9, §7.6, Lemma 3.87, [34] | **checked with gap**. See §7.4 below. The bookkeeping and normalizations check out. The sweep constructions (existence of responses and of nested legal maximizers, the selection argument, balance) depend on [34] and §3.7.3 and were not followed. |
| (7.4) | The identity above. | | checked with gap (as Thm 7.12) |
| Lemma 7.13 | Terminal shear. ε⁻²(P_X̃₁(I) − P_T̃(F)) ≤ −r e^{−r/λ} avg_{log s}(1/s) + O_λ(D(ζ²/(wl) + (w/S)log(2/l)) + B√ζ/S) + o(1). | §7.6.7, Thm 6.8, (7.12) | **checked with gap**. Main term: I verified (log a′)² − (log h*)² − (log(a′/h*))² = 2 log h*·log(a′/h*), that λ log h* = r, and that e⁻²log(1+e²/(sh*)) → e^{−r/λ}/s. Gap: the eigenvalue computation for the motion law ("eigenvalues a′/h, h*/(va′)", p. 489) relies on Prop 6.16 and Thm 6.8, which are outside this range. The bounded-exchange error terms were followed only at the level of orders of magnitude. |
| (7.5) | The displayed inequality of Lemma 7.13. | | checked with gap |

### §7.4 Proof of the interpolation theorem (pp. 433–450)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 7.14 | The directed distance E(F−G)₊ between flags. | — | def |
| Def 7.15 | Specialization at a crossing; the quotient N has length ∫ t_i t_j (log p)/s_high d log s. | Lemma 3.87 | def (length formula from Lemma 3.87, not checked) |
| Def 7.16 | A sweep of thresholds. | — | def |
| Def 7.17 | The overflow (excess beyond a margin t). | — | def |
| Def 7.18 | The global response maximizes degree + c·length − Σ E(leakage). Claims c = eH + (b+λ)r_a equals the leakage coefficient ½Σp_iν_i + ½p_aν_a. | §7.4.2 | **checked**. With p_a = 2r_aα_a = 2r_a(b+λ)/ν_a, the identity holds exactly. |
| Def 7.19 | The pilot option (radius r_a with probability 1/f). | — | def |
| (7.6) | First-order condition Σ α_iν_i mean_cmp(clamp − target) = 0. | Def 7.11, Lipschitz property of Huber' | checked with gap (needs existence and optimality of the response, from [34] and §3.7.3) |
| Def 7.20 | The interpolation defect D = e⁻² Σ_j (c_j)₊. | — | def |
| Def 7.21 | The allowance for resampling, A(U). The text bounds it by Σ p_iµ_iν_i ≤ e²J₀. | — | **checked** (Σp_iµ_iν_i = e²Σp_iw_i(ν_i/e)l_i ≤ e²J₀ because l_i ≤ .3 < log(2/l_i)) |
| Def 7.22 | The return at a tightening, C = L′ + (D₀ ∩ L″). | — | def; the cancellation r(A₀\|N₋) − r(A₀\|N₊) = \|N₋ + (A₀∩N₊)\| − \|N₋\| is checked (modularity) |
| Def 7.23 | The erasure length at a tightening. The text derives r(C*\|(L′)*+U) = r(C*\|U) − r((L′)*\|U). | — | checked (modularity and (L′)* ⊆ C*) |
| Proof, end of §7.4 (pp. 448–450) | Final accounting. I recomputed: α/2·(d+r)² = (p/2r)∫(d−u)₊du; the constant (r_i² + r_a² − (r_a−r_i)²)/2 = r_ar_i; α_iα_am* = α_iµ_i(b+λ); Σα_iµ_ir_i = eV; HV ≤ J₀ for one slot; and the anchor term (b+λ)E[−d(C_a)/ν_a − y] − λ(x−y). Every sign leads to 0 = e²D + e²L − e²HV + e²Cross − λ(x−y) + O(e²J₀) + o(e²), which is (7.4). | | **checked** (bookkeeping only) |

### §7.5 The effect of translation on the height of a flag (pp. 450–479)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 7.24 | Limiting flags, and the height h(F) as an inf of standard parts. | — | def |
| Def 7.25 | Energy J_l(F) = inf st(d₁(F̃, uF̃)/(4η)), where u = X(p±b) − X(2b). | Lemma 3.19 | def |
| Def 7.26 | Regular flag. | — | def |
| Def 7.27 | Parameters for point insertion, \|z\|² = st(ηĥ(z)/n). | §3.3.1, [46 Ch. VIII] | def |
| Def 7.28 | Insertion of a point matrix P, with height h_P(F). | Lemma 3.19 | def |
| Thm 7.29 | Point insertion. Costs are convex and lsc on CAT(0) components. Energies are sign-independent on regular flags. P ↦ h_P(F) is a polynomial of degree ≤ 2 with quadratic part at zlᵀ equal to \|z\|²J_l(F). The barycenter inequality (7.7) holds. | Lemmas 3.19, 3.21, 3.23, 3.24; [34 §§7.3, 7.5]; [7 II.1]; [17]; [19]; [46] | **checked with gap**. Verified: the parallelogram identity Σ_jπ_jr_ij = r_i + Σπ_jr_j (p. 465); the bar mass ĥ(z_i−z_j)/(nm²) = r_ij/T; the coefficient (1/T)·n_in_j·(r_ij/T)·(T/n_i)(T/n_j) = r_ij (p. 473); the centering ½Nc r_i/T − wc r_i/T = 0 with w = N/2; 2t·2η = 2ηĥ(z)/n (p. 465); and the full polarization algebra turning the pairing terms into S′J(X*) + E[(r_i+S′)d²]/(2τ) − E[r_ijd²]/(4τ) (p. 475), which uses E⟨V_i,V*⟩ − ‖V*‖² = τJ(X*) and J(τY+B) = τJ(Y). Also verified: the degree-≤2 descent argument (p. 475). Not followed: the existence and properties of clipped degrees, the Freyd/Serre-quotient heart (§7.5.6), the twist formula d^{D′} = d + tℓ (p. 462), the disjoint-support rule (p. 463), the cavity-trace estimate (pp. 469–470), and the degree lower bound (7.9). These need Lemmas 3.19–3.24 ("atlas") and [34]. |
| (7.7) | Barycenter inequality. | | checked with gap (as above) |
| Ex 7.30 | For opposite insertions ±z: h_{+z} + h_{−z} − 2h ≥ 2\|z\|²J, with equality. | (7.7), (7.8) | checked (given (7.7), (7.8)) |
| Def 7.31 | Moreau envelope and calibration. | — | def |
| Cor 7.32 | Calibration of shifted height. The quadratic part is v Tr(PCPᵀ), the linear part vanishes if h is bounded in v, and envelopes converge. | Thm 7.29, Def 7.46, (7.10) | **checked with gap**. Verified: the identity 4⟨a,b⟩ = ‖L‖²_HS (row computation: squared tangent norm 4\|u\|²\|q\|² + 8(uᵀq)² = 4 × pairing); E⟨G_z,w⟩ = 2⟨a,b⟩ − ½‖L‖² = 0; E′\|z−z′\|²w′ = G_z; the cancellation in the derivative of the right-hand side; and \|L\|² ≤ 4hQ ⇒ L = 0. Gap: the mixed-term vanishing argument via geodesics in C and the ultralimit and envelope convergence were followed only in outline. |
| Def 7.33 | Divisor bounds for scalars. | — | def |
| Def 7.34 | Clipped degree d_f. | [34 §7.5] | def |
| Def 7.35 | Completion at f. | — | def |
| Def 7.36 | Proximal step. Properties (1)–(4) are claimed: existence, contraction, invariance, test costs non-increasing. | [7 II.1], §3.7.3 | checked with gap. The standard CAT(0) proximal facts are fine; legality and representability need [34]. |
| Def 7.37 | Freyd category of A. | [17] | checked (standard construction; the alternating-sum invariance argument is correct) |
| Def 7.38 | The heart is the Serre quotient by length-zero objects, with length = deg + (f+1)·rank. | [19] | checked with gap (nonnegativity "degree ≥ −f·rank" relies on [34 §7.5]) |
| Def 7.39 | Twist V(D′). | — | def; the twist formula d^{D′}_f = d_f + tℓ was not checked ([34], Prop 7.7) |
| Def 7.40 | Good cut. | — | def |
| Def 7.41 | Reduction at a divisor; length of reduction = (deg δ)ℓ(U). | — | checked with gap (needs the twist formula) |
| (7.8) | h_{zlᵀ} + h_{−zlᵀ} ≤ 2h + 2\|z\|²J_l. | Lemma 3.19 (Bézout pencil), disjoint support rule | checked with gap (the arithmetic is checked; the pencil exactness and the inverse-pole bound need Lemma 3.19 and [34]) |
| Def 7.42 | Packets of division points (fibers of [m]). | Lemma 3.21 | def |
| Def 7.43 | Interpolation record; layering identity (n_i/T)E_q⟨D_i(q),Z⟩ = ⟨A_i,Z⟩. | — | **checked** |
| Def 7.44 | Cavity flag at a fresh sheet. | — | def |
| Def 7.45 | deg_mod with record conditions; supermodular. | — | checked with gap (heart calculus) |
| (7.9) | E deg_mod(centered)/T ≥ −Σ H(A_i) + Σ_{i<j} r_ij⟨W_i,W_j⟩. | Lemma 3.23, bar transport | checked with gap (coefficient checked; the collision-colength lower bound not followed) |
| Def 7.46 | First variation of distance [b, Z]. | — | def; concavity and homogeneity followed |
| (7.10) | Supporting inequality lim h_P(Z) ≥ Φ_P(Y) + [∇Φ_P(Y), Z]. | (7.7) | checked with gap (induction step followed; the "replace X by Y at loss O(τε²)" estimate followed in outline) |

### §7.6 Stability of the minimum height on sections (pp. 479–496)

| # | What it says | Depends on | Status |
|---|---|---|---|
| (7.11) | j = C₀t log(2/l)/s_left bounds the change between section height and corrected slot height. | degree formula §7.2 | checked with gap |
| §7.6.2 | Insertion adds vz²Tr C. With PᵀP = z²I this gives Tr(PCPᵀ) = z²Tr C = r c z² for C = cI. Family distance: (t/3)² + (2t/3)²/2 = t²/3. | Cor 7.32, Thm 4.16, (4.4) | **checked** (algebra); the input calibration from (4.4) is external |
| Def 7.47 | L(j) = min_{ξ,ζ} {je^{ξ+ζ} + (λ/2)(ξ² + (r/2)ζ²)}. The text shows j − (j²/2λ)(1+2/r) ≤ L(j) ≤ j. | — | **checked** (both bounds; replacing eigenvalue changes by their mean is justified by Jensen) |
| Def 7.48 | Bounded exchange of two flags at radius k. | — | def; the strictified description was checked on the line (Ex 7.49) |
| Ex 7.49 | Exchanging scores 0 and 3 at k = 1 gives 1 and 2. | — | checked (max(b−k, min(a, b+k)) = max(2, min(0,4)) = 2; first output 1) |
| §7.6.4–7.6.5 | The envelope on the thin slot is L(r c(h+vθ²)). The minimum transfers to all section widths (independence of width, depth of the optimal cut). | Prop 6.16, 6.17, Thm 4.16, Prop 7.7 | checked with gap (the convexity-on-a-line argument and the width-additivity argument were followed; the motion-family isometry and the node-length step were not) |
| §7.6.6 | The anchor envelope with varying shifts is st avg L(r c v u²). Relaxed height = p := r c v st avg u², and the lower bound is p − O(e²)ρ. | Lemma 6.12 swap/averaging, §6.2.2 | checked with gap (bound algebra checked: λ ∝ e²/ρ gives O(e²ρ); the swap-identity averaging is from Ch. 6) |
| (7.12) | P_T(Z) − P_X(Y) ≥ r avg_{log s} log(1 + e²/(sh*)) − jk. | §7.6.7 | checked with gap (as Lemma 7.13) |
| Def 7.50 | Matching digit rectangles for paired slots (s, s/P²), with m_i/(βν_i) → 1. | — | def; the limit was not checked |
| Prop 7.51 | Stability criterion: if bin and comparison-space moments agree and the shifted targets interpolate exactly, then global optimality holds (shortfall ≤ Σpνξρ/2). | (7.13), Prop 7.7, Prop 6.17 | **checked with gap**. Followed: the Huber-versus-square tail bound E(\|x\|−D)₊² ≤ d²_bin(Z,Y); the CAT(0) interpolation step; the final −ξd/2 bound; and the reduction PX(Z)−PX(Y) = O(e²) ⇒ d = O(1). Not followed: the simultaneous section inequality (7.13), the "fraction on each rectangle" argument (pp. 493–494), and the digit identification. |
| (7.13) | −deg(G₀)/T + Σ r_cmp(G₀\|mask_i) ≥ −deg K/T. | Prop 7.7, critical evaluation | checked with gap |

### §7.7 The local contributions of translated flags (pp. 496–498)

| # | What it says | Depends on | Status |
|---|---|---|---|
| (7.14) | Defines r_i, κ_i = p_i/(2r_i), (H,V), J₀ (the same as in Thm 7.12). | — | def |
| (7.15) | Crossing length m_e = ε²w_iw_j ∫ log p/s_high d log s_high. | Lemma 3.87 | def (formula external) |
| (7.16) | Crossing term X(F) as the κ-weighted directed-distance differences. | Thm 7.12 | checked (consistent with Thm 7.12's B_ik and C) |
| Prop 7.52 | Reference cuts are invariant under vertical scalars. The one-slot bound (7.17) holds. Under stability, X(F) = X(I) + o(1) and (7.19) holds. | Prop 7.7, Thm 7.12, Lemma 3.87 | **checked with gap**. Followed: the substitution estimate m_e d₁(F^e,I^e) ≤ b_eµ_iρ(F,I) = O(ε²)·o(ε) = o(ε³) against the ε⁻²κ_i = O(ε⁻³) prefactor; and "every residue is a sum of two units for p > 3". Gap: the bar bound "depth b_e = O(ε) suffices" (Lemma 3.87). |
| (7.17) | L ≤ λ(x_a−y_a)/ε² + O(J₀) + o(1). | Thm 7.12 | checked with gap |
| (7.18) | The perturbed global objective P_U(Z) + Σκ_iν_iEψ_{r_i}(π_iZ − π_iI_i). | — | def |
| (7.19) | 0 ≤ λ(x_a−y_a)/ε² − L + HV − X(I) + O(J₀) + o(1). | Thm 7.12 | checked with gap |

### §7.8 Proof of the rank inequality (pp. 498–505): the final assembly

| # | What it says | Depends on | Status |
|---|---|---|---|
| (7.20) | w_i = 2g√s/α, D_i = b/(N√s), Δ_i = ε/(N√S_i), C₀ᵢ = c(S_i), α = L^{−1/10}. | (2.3), (3.4) | **checked**. w_i and D_i are constant on slots because x − z is constant there. On the copy, w → w/P² and D → PD, so ν is unchanged. |
| (7.21) | λ(x_a−y_a)/ε² = 2r A_λ(h_j² + η²/(3N²)). | Prop 7.9(2), (6.2) | **checked**. λ(e^{2/λ}−1) = 2A_λ; avg(k/(B_sε))² = h² + (η/N)²·(1−n⁻²)/3 and the jitter mean is 0. |
| Def 7.53 / (7.22) | Ĝ_ij = (P_ij(R_ij) − P^end_ij(F_ij))/ε², G_ij = lim, W_j = Σ_iℓ_i(fs)_iG_ij. | — | def. Displacement ≤ ¼ radius was checked: 8C₀ᵢ ≤ 16Re^{.05} < B/4 = 2500R. |
| (7.23) | Σ_{j=0}^N Ĝ_ij ≥ −O(B/S_i·(N²H*w/√S + B/N + τ_i)) + o(1). | Thm 6.8(1)(2) | checked with gap. The conversion of "degree loss ≤ C₀NΔN²εwH*/S" and "distance increase O(Δ²NB(B+Nτ))" into the displayed form is checked. The two inputs come from Thm 6.8. |
| (7.24) | Σ_{j≥1}ℓ_i(fs)_iG_ij ≥ r e^{−r/λ}∫_i f dx − E_i. | Lemma 7.13, (7.23) | **checked** (fs constant on the slot cancels 1/s; the sign of the storage term is correct) |
| (7.25) | Σ_i E_i ≪ B²N²L^{1/20}/(αL) + B²/N + B(max τ + √η) + αLη². | (7.20), (2.3) | **checked**. Exponents: L^{2/200+6/200+10/200+20/200−1} = L^{−81/100}; B²/N = L^{−1/200}. The 1/(wℓ) term gives αη²/2 per slot. The clipping bound τ² ≤ e^{.05}E[Z²1{\|Z\|>Re^{−.025}}] is correct. |
| (3.1) via (7.24) | ΣW_j ≥ 2r e^{−r/λ}(1+1/P) − ΣE_i ≥ 2r e^{−r/λ} − O(L^{−1/200}). | ∫_I f = 2, ∫_{I′} f = 2/P | **checked** (∫_cell f = 2δ/L, so ∫_I f = 2: the "average 2/L" normalization) |
| (7.26) | The target label a_i (clipped velocity + jitter + layer term)/(N√S_i). | Thm 6.8(3) | not checked (it is the content of Thm 6.8(3)); \|a_i\| ≤ D_i was checked |
| (7.27) | a_i/D_i = −Y(s)/g(s) + 2C₀ᵢj(ξ−½)/(K_ib(S_i)). | (7.26), (2.3), Def 2.7 | **checked** ([V]_{C₀} = √(S/s)[U]_c, and b(s) = b(S)√(s/S)) |
| §7.8.3 stability | Mean scores agree (both terms centered). The copy cancellation U(s/P²) = −U(s) (a_P = 0) makes ω₊A₊ + ω₋A₋ = 0 with ω ∝ 1/D. | (2.1), Prop 7.51 | **checked** (label/D is −Y/g on the main slot and +Y/g on the copy; the weights 1/D cancel the factor D₋ = PD₊ exactly; ω₊x² + ω₋y² − ω₊ω₋(x−y)² = (ω₊x + ω₋y)² when ω₊ + ω₋ = 1) |
| (7.28) | The shifted label is −Y/g + o(1) in RMS. | (7.27) | checked |
| Def 7.54 | M(u,v) = ∫₀^v min(u,z)dz = (v² − (v−u)₊²)/2, M(u,v) + M(v,u) = uv. The offset average of (m′−v)₊ − (m′−v−m)₊ equals M(m,m′)/(2D′). | — | **checked** |
| Ex 7.55 | M(2,3) = 4, M(3,2) = 2, sum 6. | — | **checked** |
| (7.29) | g_ig_{i′}E[m_im_{i′}]/(D_iD_{i′}) = g_ig_{i′} + E(Y_iY_{i′}). | (7.27), independence in Thm 6.8(3) | checked (given Thm 6.8(3) independence of layers) |
| Crossing density (p. 503) | (hα)²w_iw_{i′}/(4D_iD_{i′})·(log p/s′)·EM = h²g_ig_{i′}(log p)p^{−k/2}EM/(DD′). Adding both directions gives h²(log p)p^{−k/2}(gg′ + EYY′), which is h² times the prime term of X in (2.4), each lag counted once. | (7.15), (7.16), (3.4) | **checked** |
| Partner-choice loss (p. 504) | The loss from allowing one partner is O((hB)²(L⁻¹+α)). The lost direction is low→high, with M/(DD′) ≤ 2D_high/D_low ≪ p^{−1/2}. | Chebyshev bound | **checked**. This is the step that keeps the exponentially large high→low terms (which cancel against HV) intact. The discarded k ≥ 3 terms, squares on I′ and squares joining I′→I were checked in order of magnitude. |
| H, V (p. 504) | H = h∫g e^{−x/2}, V = h∫g e^{x/2}, so HV = h²·(subtracted product in (2.4)). | (7.14), (7.20) | **checked** |
| L (p. 504) | κ_iµ_i = hαw_iℓ_i/(2D_i) = hNℓ_i(fs)_i, so lim L = hNW_j. | | **checked** |
| (7.30) | 0 ≤ 2h_j²(rA_λ + Q) − h_jNW_j + O(h_j²L^{−2/25}). | (7.19), (7.21), Q = −X/2 | **checked**. HV − X(I) = −h²X = 2h²Q; J₀/h² ≪ B²N/(αL) = L^{−7/8}; B²α = L^{−9/100} ≤ L^{−8/100}. |
| (3.2) | NW_j ≤ 2h_j(rA_λ + Q + O(L^{−2/25})). | (7.30) | **checked** (divide by h_j > 0) |
| Prop 3.1 (completed p. 505) | (3.1) and (3.2) hold for the same array G_ij. | all of the above | checked with gap: the arithmetic is fully checked. "Same array for both estimates" depends on the references being chosen before the sublist (Thm 7.12, §7.4 "order of choice"), which I could not verify independently of [34]. |
| (3.3) → Thm 2.8 → r_alg ≤ r_an (p. 505) | 2Σ_{j=1}^N h_j = N+5 ⇒ Q ≥ (2N/(N+5))r e^{−r/λ} − rA_λ − o(1). Then N → ∞ and λ → ∞ give 2r − r = r. The §2.5 mean tends to r_an and inf ≤ mean, so r_alg ≤ r_an. | §2.5, [36 Thm 12.3, Cor 12.5], Prop 2.16 | **checked with gap**. Σ(j+2)/N = (N+5)/2 ✓; A_λ = (λ/2)(e^{2/λ}−1) → 1 ✓; the inf ≤ mean logic is valid ✓. Gap: the step lim E Q = r_an is §2.5 plus [36], outside this range, and it carries an RH-type input (issue B). |

---

## 2. Main output of the range and its role

**Main output:** Proposition 3.1 (stated on p. 21 and proved in §7.8), i.e. the two estimates for one array of gains G_ij:
- row sum: Σ_j W_j ≥ 2 r_alg e^{−r_alg/λ} − o(1), from the point heights, using Thm 7.29/Cor 7.32, Prop 7.9 and Lemma 7.13;
- column bound: N W_j ≤ 2h_j(r_alg A_λ + Q + o(1)), from interpolation on one space of sections, using Thm 7.12, Prop 7.51 and Prop 7.52.

Their combination (3.3) gives Theorem 2.8 (liminf inf Q ≥ r_alg). Together with §2.5 (E Q → r_an), that gives **Theorem 1.2: r_alg ≤ r_an**, the "points force vanishing" half of the rank equality.

Normalizations asked about, all confirmed:
- **Weight with average 2/L.** ∫_I f = 2 (each cell gives 2δ/L). In the row sum this produces the factor 2 in 2r e^{−r/λ}. In the column sum, each end of a lag carries a factor of order 2/L, through g = fb and w ∝ g√s/α.
- **Factor −½.** Q = −X/2, so the crossing and mass terms HV − X(I) = −h²X equal +2h²Q. This is what makes the column bound read 2h_j(rA_λ + Q).
- **Corollary 7.32, m t².** With PᵀP = z²I_r and C = cI, Tr(PCPᵀ) = c·r·z². On the anchor this becomes λ(x_a − y_a)/ε² = r·λ(e^{2/λ}−1)·avg(u/ε)² = 2rA_λ(h_j² + η²/(3N²)). This is the "rA_λ" in (3.2), and A_λ → 1.
- **2m ≤ m + Q.** Summing (3.2) over j with 2Σh_j = N + 5 against (3.1) gives (2N/(N+5))·r e^{−r/λ} ≤ rA_λ + Q, which tends to 2r ≤ r + Q.

---

## 3. Suspected errors, unstated assumptions and gaps

**A. A power-saving prime number theorem is used as if known (p. 419; also pp. 422, 427, 447, 479).** The text says "For the rational primes we need the estimate Σ_{p≤x} log p = x + O(x^{2/3}). Over Q, [36, Lemma 3.20] gives this estimate with exponent .6." An error O(x^{0.6}) (or O(x^{2/3})) in the prime number theorem is equivalent to ζ(s) having no zeros with Re s > 0.6 (resp. 2/3). That is an open quasi-Riemann hypothesis; the best known error terms save only exp(−c(log x)^{3/5}(log log x)^{−1/5}). The chapter uses the power saving to make the remote-prime counts "negligible at J" (Def 7.3, Prop 7.7) and in the anchor multipliers (7.4.7: errors O(a^{1/3}), O(a^{−2/3}), relative O(a^{17/60})). Changing the scale gaps (taking R′ astronomically larger than J′) might make the de la Vallée-Poussin error enough, but the text does not do this. **As written, Chapter 7 depends on the unrefereed companion preprint [36] for a statement that is not known.** This is the most important finding in this range.

**B. The final equality lim E Q = r_an (p. 505, via §2.5 and intro p. 5) rests on [36].** [36] is titled "The Riemann hypothesis for elliptic curves over Q and their symmetric powers". The triangular-weight sum T_L converges to the central order only if no zeros lie off the critical line: an off-line zero ρ would contribute a term growing like e^{(Re ρ−1)L} (intro p. 2 itself cites Bober as recovering the limit *under* RH). So the "m ≤ … = r_an" chain is unconditional only if [36]'s claimed RH for L(E,s) is correct. This is outside the page range, but it is the last link of the assembly I was asked to check.

**C. Large unverified internal dependencies.** Thm 4.16 (translated returns), Thm 6.8(1)–(3) (costs and the Frobenius laws of the displacements, including N(0,2) marginals, the recurrence (2.1) and independence of layers), Props 6.10/6.16/6.17, Lemmas 3.19/3.21/3.23/3.24/3.87, §3.7.3 (class Q of objectives with legal maximizers), and [34] §§7.3, 7.5, 16.1–16.3 (flag calculus, degree rules, local model). The decisive arithmetic content, "the translation displacements obey the Frobenius recurrence", lives in Thm 6.8(3). Chapter 7 only consumes it.

**D. Uniformity assertions taken on trust (pp. 489, 505).** "The constants … are independent of the layout, slot, w, B and ζ" (Lemma 7.13) and "the errors remaining after passage to the limits are uniform even for arbitrarily short slots and arbitrarily large P or |b₀|" (p. 505). Theorem 2.8 needs uniformity in b₀ (the origin can be anywhere, so the frequencies s = e^x range over all scales). The error terms I checked are scale-invariant after weighting by ℓ_i(fs)_i, which supports the claim. The o(1) terms coming from the iterated ultrafilter limits are not shown to be uniform, and they do not need to be, because the limits are taken at a fixed layout before the inf. That is consistent, but it means the inf is over quantities defined through nonprincipal ultrafilters.

**E. Minor notation clashes (not errors):**
- T is used both for the band length T′ and for the terminal comparator in Lemma 7.13 (p. 433).
- M denotes the cap A in §7.4 and §7.6 and the grid order in §7.5.
- β is the stabilizer in §7.7 and the digit width in §7.6.8, and is also defined differently in §2.4.
- §7.6.1 (p. 479): "H ≤ 2r_alg h Tr C. For scalar C we may omit the factor 2r_alg." This is plausible (from Thm 4.16) but unverified, and the wording is odd.

**No arithmetic, index or sign error was found** in any formula I recomputed (about 45 separate computations, listed in the tables).

---

## 4. Plain-language account (for a reader with a first course in algebraic geometry)

**What is being proved.** E is an elliptic curve over Q, and its rational points form a finitely generated group of rank r_alg. Its L-function vanishes at s = 1 to some order r_an. Chapter 7 finishes the proof of one inequality, r_alg ≤ r_an. If you have m independent rational points, L(E,s) must vanish to order at least m.

**The bridge: one number Q computed two ways.** The paper attaches a number Q, the "score", to a choice of a long interval I of length L on the log-frequency line, chopped into short slots. Q is a weighted sum over prime powers p^j:
- each term is the product of a scalar weight g(x)g(x + j log p) and a correlation of random "velocities";
- the velocities obey the Frobenius recurrence U(x − log p) + U(x + log p) = 2cos θ_p·U(x), where a_p = 2√p cos θ_p.

Chapter 2 shows that if you average Q over random placements, the average tends to r_an. This is the explicit formula: the correlations are exactly the normalized traces of Frobenius, 2cos(jθ_p) = A(p^j)/p^{j/2}, and summing them with the triangular weight picks out the order of the zero at s = 1. That step uses the companion paper [36] (issue B). Chapter 7's job is the other side: **for every placement, Q is at least about r_alg.** Then r_alg ≤ inf Q ≤ average Q ≈ r_an.

**The geometric picture behind the lower bound.** Take sections of a line bundle on E and the subspaces cut out by vanishing conditions at points, much like the space of linear forms vanishing at a point of a plane cubic. Such a subspace has an arithmetic *height*, the log of the covolume of its integer lattice. Stacking conditions of increasing strength gives a *flag*, whose height is an average of these heights. Translating every condition by a rational point P changes the height, and the change is governed by the canonical (Néron–Tate) height of P. Chapter 7 makes this precise (Theorem 7.29 and Corollary 7.32): inserting points changes the height by a quadratic form in the points, v·Tr(PCPᵀ). If you translate by t in each of m orthonormal directions, the height rises by m·t². Dividing by t² **counts the independent points**. This is the "m t²" of the introduction.

**Two estimates for the same table of numbers.** Make a table: one row per slot, one column per round of translation. Each entry G_ij records how much the height of the slot's flag dropped in that round, with a penalty for wandering from a reference flag.
- *Along a row* (§7.8.2): keep one extra copy of the flag, the "auxiliary register", and translate it too. The extra copy is forced to gain height. Lemma 7.13 computes this gain, about r_alg per unit, weighted by 1/s. The total height can barely increase, so the other entries must lose at least as much. With the slot weights ℓ_i(fs)_i, the 1/s cancels and each row contributes r_alg·∫f. The weight f is chosen with average 2/L, so ∫_I f = 2 and the rows sum to **2 r_alg**.
- *Down a column* (§§7.3, 7.4, 7.7): compare the flags on all slots with **one** flag on the global space of sections (Theorem 7.12, "interpolation"). The local conditions at two slots whose frequencies differ by p^j can coincide modulo p. This is the arithmetic version of two curves meeting on a surface: one shared condition instead of two. Each coincidence saves degree. The saving equals the length of a "common quotient" (a factor log p/p^{j/2}) times how the two flags move together (a correlation of the velocities, another p^{−j/2}·A(p^j)). Adding these savings gives exactly the prime sum in Q, with the factor −½ and the (2/L)² making the coefficients match. The result is that each column is at most about h_j·(r_alg + Q), with Σ2h_j ≈ N.
- Comparing the two estimates: 2 r_alg ≤ r_alg + Q, so **Q ≥ r_alg**.

**Why the hard parts are hard.** Optimizing each slot separately would make the row bound easy but would destroy the column bound, which needs the flags to come from one space of sections. Most of the chapter's length goes to making the same flags serve both:
- a careful sweep through thresholds;
- randomized activation of slots;
- a supersingular prime P (a_P = 0), whose Frobenius flips the velocity sign, U(s/P²) = −U(s). Pairing each slot with a copy at s/P² cancels the leading terms, which proves the needed stability (§7.6.8, §7.8.3).

All of this runs in a nonstandard-analysis framework (infinitesimals, ultrafilters, "legal families") built in the companion preprint [34].

**What this check establishes.** The bookkeeping that turns these ingredients into r_alg ≤ r_an is consistent, and I found no numerical slip. It does not certify the ingredients. The chapter also uses a prime-number estimate that is stronger than anything currently proved (issue A), and the final limit uses an RH-type statement from [36] (issue B).

---

## 5. Tally

Numbered items in the range: 55 numbered definitions, examples, propositions, theorems, lemmas and corollaries (7.1–7.55); 30 displayed equations (7.1)–(7.30); plus the completion of Prop 3.1, (3.1), (3.2), and the closing deduction. **Total recorded: 87.** Some sub-results inside proofs are listed as separate rows (Def 7.18 identity, crossing density, partner loss, H·V, L, §7.6.2, §7.6.4–7.6.6, §7.8.3); they are folded into their parents in this count.

- **def** (pure definitions, read, use consistent): 33
- **checked** (followed every step): 24, including Defs 7.11, 7.18, 7.21, 7.43, 7.47, 7.54, Exs 7.4, 7.30, 7.49, 7.55, Def 7.37, (7.16), (7.20), (7.21), (7.24), (7.25), (7.27), (7.28), (7.29), (7.30), (3.1), (3.2) and the §7.4 end accounting
- **checked with gap**: 27, including Props 7.7, 7.9, 7.51, 7.52, Thms 7.12, 7.29, Lemma 7.13, Cor 7.32, Def 7.3, the completion of Prop 3.1 and the final deduction
- **not checked**: 3: (7.26) (the content of Thm 6.8(3)), the length formula in Def 7.15/(7.15) (Lemma 3.87), and the limit m_i/(βν_i) → 1 in Def 7.50

Counted strictly (definitions as not checked): checked 24 / with gap 27 / not checked 36.
