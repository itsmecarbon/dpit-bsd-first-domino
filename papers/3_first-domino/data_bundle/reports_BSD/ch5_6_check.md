# Check of Chapters 5–6 of OpenAI, "On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q" (19 Dec 2026)

Range: Chapter 5, "Translated flags on a common space of sections" (printed pp. 299–352), and Chapter 6, "Comparing translated flags at a prime" (pp. 353–416). Source: the local PDF, text extracted with pymupdf, so formulas were read from garbled text and checked by hand. The intro and proof sketch (pp. 1–11) were read first for orientation.

**Overall verdict: no definite error found in Chapters 5–6. No result in this range can be called fully verified.** Every main statement rests on definitions and theorems from Chapters 3–4 (for example Theorems 4.14, 4.16, 4.74, 4.75, 4.101, 4.118 and 4.121) and on the companion papers [34] and [36], none of which were reconstructed here. What was checked is the local mathematics: arithmetic, exponents, normalizations, inequalities, and the self-contained convex-geometry, probability and elliptic-curve steps. All of these passed. A small number of unstated assumptions are listed below.

## How the statuses are used

- **checked**: I followed every step that appears on the page, taking the cited earlier results as true. For a definition, "checked" means it is well formed and its normalizations agree with the formulas that use it.
- **checked with gap**: I followed the argument except at the named step.
- **not checked**: the proof is mostly a pointer to earlier chapters or to [34]/[36], or it uses machinery I did not rebuild. The reason is given.

The paper is written in a nonstandard-analysis style ("internal", "negligible at f/g/F/P/s", "strictification", "legal families"). It also uses a vocabulary of its own: slots, lenses, bridges, masks, returns, registers, pools, markers, leakage. Most "transfer", "legality" and "through scale X" claims depend on the calculus of [34, §§7.3, 7.5]. Wherever a step uses that calculus, it was taken on trust. This is the largest single source of "with gap" ratings below.

---

# Chapter 5: Translated flags on a common space of sections (pp. 299–352)

## 5A. Table

| No. | What it says | Depends on | Status | Notes |
|---|---|---|---|---|
| Ex. 5.1 (p.299) | Two cuts on the same section space meet in a space whose normalized length equals the joint mass of the two scores, independently of the width; successive differences in the thresholds recover the whole joint law. | (G) of Thm 4.14 | checked | Illustrative example. The step "successive differences recover the joint law" is elementary. |
| Def. 5.2 (p.299) | The critical representative of a return cut is the image of the section cut at width µ, the slot length. | (G)(4), §7.6 | checked (definition) | |
| Lemma 5.3 (p.300) | Mass of the common quotients: summed over first-power crossings, the high projections of a stable subobject Q have total length (µ/u)(ℓ(Q)+O(lmε)), so Σh* = (m/u)(1+O(ε)). | (L) single-prime part (§5.1.2), [36, Lemma 3.20] (prime number theorem with error x^{3/5}) | checked with gap | Verified: ∫_{PI}s^{-1}d log s = (e^r−1)/(Pb); the ratio to the bridge length µh* is exactly (1+t/(Pw))(1−w/t)^{-1}(e^r−1)/r = 1+O(ε); Σ_{s/b<q<s/u} log q = (s/u)(1−e^{-r})+O(N^{3/5}) = (sr/u)(1+O(ε)) because N^{-2/5}/r is in ε; the omission term N^{1/2}log N is smaller still. Direct check: Σh* ≈ (t−w)R′/b ≈ m/u. **Gap:** the boundary-strip bound (2ltr) and the "transfer to internal arguments" of the prime sum were not checked independently. |
| §5.1.2 degree bounds (p.301) | The slot degree is O((\|a\|+w log(2/r))µ/u); raising the offset increases degrees by at most ν per unit. | [34 §7.5] | not checked | External calculus. |
| Def. 5.4 (p.302) | An arrow specializes at a place if its graph reduces to a graph on every bar; containments up to zero rank error then specialize. | [34 §7.5] graph rule | checked with gap | The length argument (difference of nested reductions = depth × difference) depends on [34]. |
| Vertical restriction, p.302: ℓ(V_{L_d}Q) = d log q ℓ_h(Q) | The lens length equals depth × log q × horizontal length. | local diagram, [34 §7.5] | checked with gap | Additivity in d (from VQ∩(L_e/L_d)=p^{ne}V_{L_{d−e}}Q) and the scaling trick that removes the error are fine. The identification of L_0/L_d with the lens was not checked. |
| Bridge relations, p.303 | On the bridge, (p−X^P)^{nw}=0 and X^{n(t−w)}=0 imply (p−X)^{nt}=0 and p^{⌈n(w+t/P)⌉}=0. | — | checked | Binomial expansions verified. In the second, a term with i<nw factors of (p−X^P) carries X^{P(K−i)} with P(K−i) > nt ≥ n(t−w). |
| §5.1.2.2 PP transfer (p.304) | Transferring a projected linear system to the bridge changes solution lengths by at most the predicate heights plus O(system size × slot degree bound), which is negligible after normalization. | separation/rebates of [34 §7.5] | checked with gap | The discrepancy bookkeeping (projection deficit + meet excess, and cancellation of deg M) is correct. Parameters N≳λ^{-8}, w∼λ², r∼λ^{.1}, t∼2Akλ^{.98}, R′∼λ^{.04} make ε→0: r/R′=λ^{.06}, w/t≈λ^{1.02}/k, t/(Nw)≈kλ^{6.98}. With k=k_A=λ^{-.005} (§5.4.1) all of these are small. The anchor total t·λ^{.02}=2Akλ is consistent. |
| Def. 5.5 (p.305) | Low lattice modified by high cuts ("masks"): the preimage of the projected mask on each bridge. Sections that evaluate into the masks stay integral. Twists by two fixed primes shift degree by length × (s+O(Sr+w))/u. | [34 §7.5] | checked with gap | The integrality argument (graph lattice index = image in the lattice quotient, which is zero by agreement on the bridge) is fine. The twist formula is taken on trust. |
| Def. 5.6 (p.305) | T(a) = sections of width a that evaluate into all masks; r(a)=ℓ(T(a)). For a≥B, r(a)=a−C. | critical evaluation | checked (definition) | r(a)=a−C follows from surjectivity of critical evaluation onto the mask quotients. |
| Def. 5.7 (p.306) | Rank profile x(t)=(r(t)−r(t−δ))/δ ∈[0,1], nondecreasing; G_t(a) = sum of shifts of T(t). | radix rule §4.2.1 | checked (definition) | |
| (5.1) (p.306) | ℓ(G_t(a)) = r(t)+(a−t)x(t). | Def. 5.7 | checked | Each of the (a−t)/δ later shifts meets the previous sum exactly in z^iT(t−δ), adding δx(t). |
| (5.2) (p.307) | After adding test slots of total length µ (rounded to v): r′(t+v)=r(t), x′(t+v)=x(t), G′_{t+v}(a)⊆G_t(a). So the image on test slots occupies the fraction x(t). | (5.3)–(5.4), units-digit estimate | checked with gap | The subtraction ℓ(G_t(a))−ℓ(G′_{t+v}(a)) = v·x(t) is verified. The units-digit detection estimate is verified numerically: the auxiliary band (δ^{100}, qδ^{100}) has total length (δ/log q)·log q = δ, and the loss is O(δ^{50})+δ^{-5}/h with h∼δ^{-20}, giving ≤δ^{10}. **Gap:** the valuation argument that the shortened rectangle arrow factors through the auxiliary evaluation (p.307) was not checked. |
| Twist decomposition (p.308) | Each multiplier z^i is written as O(a*/δ) maps, each a vertical scalar of cost ≤δ followed by a twist at p, p₂. | CRT/coprimality | checked | Greedy remainder construction verified. |
| (5.3) (p.309) | y(s) ≥ max{x(s), x′(s+v)} − δ^9. | units-digit estimate | checked | δ^{10}/δ = δ^9. |
| (5.4) (p.309) | w*−a*+δΣ y(s) ≤ w*−C+O_f(δ). | supermodularity, summation by parts | checked with gap | The logic (both profiles already attain the bound, so y=x=x′ on average, then regularity gives pointwise equality) is fine. The count "O((a*/δ)^3) terms" and the summation-by-parts details were not recomputed. |
| Stabilized-image invariance (p.309–310) | Vertical scalars preserve the stabilized image; base-z expansion costs O((1+log[K:Q]+log‖B_K‖+log‖B_K^{-1}‖)/n). | Lemma 3.11 | checked with gap | The rounding-cost formula is standard. Lemma 3.11 was not checked. |
| §5.1.2.5 rounding and sampling (p.310–311) | Randomized rounding to the return grid; N∼λ^{-0.015} groups of k slots; E J/λ ≤ H. | — | checked | Group count: λ^{.02}/λ^{.04} = λ^{-.02} slots = N·k with k=λ^{-.005}. Selection bound Σσ P(t) ≤ (1+o)J/λ (minimum ≤ average over width λσ) verified. Section-flag height ≤ 2AJ/a + J/λ verified. |
| Def. 5.8 (p.312) | Modified degree d_ω = (u/λ)deg_mod + Aℓ and the flag functional D_ω(Z). Per unit length on the whole slot, d_ω = A − C/λ. | Lemma 5.3 | checked | The projected colength (µ/u)C gives −C/λ. |
| Def. 5.9 (p.312) | Seed of a remote return cut: the lifted section cut at width t+µ, evaluated and twisted back. Its quotients satisfy d_ω ≥ (A−t/λ)l − µe. | twist bound | checked with gap | The error expression was not recomputed. tr Y = −A + Σσx(t) = A − C/λ is verified from r(B)=B−C with B=2Aλ. |
| (5.5) (p.313) | Support inequality D_ω(Z) ≤ ⟨Y,Z⟩, with equality D_ω(Y)=‖Y‖². | Def. 5.8–5.9, supermodularity | checked with gap | Indicator case via adjoining layers is fine. It relies on modularity of d_ω from [34]. |
| (5.6) (p.313) | (ED)(Z) = −(u/λ)h(Z) + ⟨X̂,Z⟩. | Lemma 5.3, sampling | checked | (u/(λk))Σh* = (u/(λk))(2Akλ/u) = 2A, so the expected penalty is E[(A−x)z] = A trZ − ⟨X̂,Z⟩. |
| Concentration, choice of one sample (p.313–314) | d₂(Y,Y′) ≤ O(Ah); the statistics vary by O(A²h); McDiarmid gives deviation probability ≤ exp(−N^{1/3}) at threshold N^{-1/4}; E d₂(Y_ω,Y)² = 0, which proves (R). | McDiarmid | checked with gap | d₂² ≤ O(Ah)d₁ ≤ O(Ah)d₂ (uses d₁≤d₂) is fine. 2exp(−2N^{-1/2}/O(A^4/N)) = 2exp(−Ω(N^{1/2}/A^4)) is fine. Expanding E d₂(Y_ω,Y)² ≤ ‖Y‖²−2‖Y‖²+‖Y‖² = 0 is fine. Completing the square gives Φ(Z) ≥ ½‖X‖²−½‖Y‖²+½d₂(Y,Z)². **Unstated:** exp(−Ω(N^{1/2}/A^4)) ≤ exp(−N^{1/3}) needs A^4 ≪ N^{1/6}. This holds if A is bounded at the accuracy scale and N=λ^{-.015} is infinite, but it is not said here. |
| Proof of Thm 4.14 (§5.1, pp.299–316) | Filtrations on sections whose evaluations solve the remote minimization (R), satisfy the local comparison (L), and give the global laws (G). | all of the above, §§3.3.1, 3.7, 4.2, 7.6, [34 §§7.3, 7.5, 16.1, 17, 20.11], [36 L.3.20] | checked with gap | The chain of explicit estimates is consistent. Legality/transfer/strictification steps are taken on trust. Enlarging g→g′ (p.316) was not checked. |
| Def. 5.10 (p.316) | Points of a remote pool: the strictified mixture over all first-power crossings from one low remote slot into the anchor, normalized by the total bridge length. | [34 §7.3] | checked (definition) | |
| Def. 5.11 (p.317) | Cheap automorphism: on every branch a unit at crossing places, denominator prime to the crossing primes, costs/λ negligible at P. | — | checked (definition) | |
| Prop. 5.12 (p.317) | Transfer to anchor and pool: grid and local matrix actions mod p^{⌈2nw⌉}; Frobenius-twisted branches σ, σ∘Frob_p; Low representatives give stable high flags with negligible height; pair laws and PP systems agree at F. | Assumption 4.98, Def. 4.97, §§3.6.1, 3.7.4, 4.8.1, Thm 4.101 | checked with gap | Modulus: ⌈n(w+t/p)⌉ ≤ ⌈2nw⌉ because t/p<w (p ≳ λ^{-8} ≫ t/w). The rest of the proof (§5.3.1–5.3.3) was read. The gate-by-gate discrepancy bound O(S)(ε + (w log(2/r)+c)/µ′ + (t log(2/r′)+c)/(Nµ)) and the exponents c/µ′=O(λ^{.38}) and w log(2/r)/µ′=O(λ^{.98}log(1/λ)) were verified. The matching theorem and register comparisons are external. |
| Def. 5.13 (p.317) | D(x) = min over affordable lifts Z of (u/λ)h(Z) + ½d₂(Z̄,x)²; Π(x) = reduction of the minimizer. | — | checked (definition) | |
| Prop. 5.14 (p.318) | Minimization of lift cost: (1) the minimum is attained, the reduction is unique, D = ½(‖x‖²−‖Πx‖²) ≥ ½d₂(x,Πx)²; (2) Π contracts d₁, d₂ and convex hinge statistics; (3) D is convex, √(2D) is 1-Lipschitz, convexity gap ≥ ⅛(d(x,y)−d(Πx,Πy))² + ½d(Π(m),m(Πx,Πy))²; (4) D=0 on specializations and is invariant under cheap maps; (5) D at a sector minimizer ≤ mean of D on inputs; (6) agreement with the remote return. | §5.3.4; [34 §7.5] for convexity/homogeneity of cost | (1),(3),(5): checked; (2): checked with gap; (4): checked with gap; (6): not checked | (1): the scaling derivative gives C = ⟨x,Πx⟩−‖Πx‖², hence 2D = ‖x‖²−‖Πx‖². C≥0 (p.326) gives the inequality. (3): re-derived independently in the CAT(0) setting via the midpoint inequality twice plus Reshetnyak's quadruple inequality; the constant ⅛ is right. √(2D) Lipschitz follows from √(2C+d²) and C≥0. (5): the segment parameter t/(1+t), value t d²/(2(1+t)), and the test-monotonicity derivation 0 ≤ 2z(⟨UY,G⟩−⟨UX,G⟩)+z²‖G‖² are verified. (2): the sorting/injection argument (A∩V)/(A∩U) → (B∩V)/(B∩U) is fine, but the supermodularity of pairing "by summation by parts" was not checked. (4): the pole bound for cheap maps is external. (6): it repeats the proof of (R) at accuracy P with ⌈s⌉ gaps; only the exponent u k_A/µ = λ^{8−.005−2.1} = λ^{5.895} was checked (it is right). |
| Def. 5.15 (p.318) | Moreau envelope H(x) = min_z J(z)+d₂(x,z)²/(2τ) of a displacement penalty J. | — | checked (definition) | |
| Prop. 5.16 (p.318) | The minimum is attained; variance bound; H convex, √(2τH) 1-Lipschitz; the minimizer contracts d₁; and H is determined by lengths of projected linear systems, so it agrees on two spaces with the same such lengths. | §5.3.5; [34 §7.3.7] (submodularity/convexity of leakage) | checked with gap | Layer reduction L_b(I) = ⟨I,x⟩−τJ(I)−b·trace(I) is verified. Cumulative-join loss O(s^{-4})·s² is verified. Polynomial-evaluation sampling is verified: E[(B−h)f(B)] = h(1−h)(a₁−a₀); \|a₁−a₀\| ≤ 2/M₁ from the shifted uniform window; the final bound L(U) ≤ max L(X_i)+2/M₁+2M₁/N₁ with N₁=s^{20}, M₁=s^{10}. Symmetrization (1−diag(1,−1) = 2× projector) is fine. **Gap:** submodularity of leakage is from [34]. The integers j−i must be invertible at every crossing prime ("power gap", assumed). |
| Def. 5.17 (p.319) | Powered spectral test T = (X(p±b)−X(2b))^k, J = d₁(Z,TZ)/(4kη). | §3.3.1 | checked (definition) | Normalization agrees with "J = leakage/(2kη)" on p.332, since leakage = ½ d₁. The cost bound λ^{1.6} was not checked. |
| Thm. 5.18 (p.319) | Variational criterion: given a witness family x(C) on one pool with the stated metric, upper-bound and pulse hypotheses, every main-slot return satisfies J(Y) ≤ vC₀[l]+o(1) and J(Z)+d₂(Y,Z)²/(2τ) ≥ h_τ(vC₀[l])−o(1), with h_τ(a) = min_t{ae^{-t}+t²/(6τ)}. | Props 5.14, 5.16, (G), §3.3.1 | checked with gap | Verified: (i) (d−e)²/2 ≤ D(u)−D(w) from the two variance inequalities and Reshetnyak; (ii) \|D(w′)−D(w)\| ≤ √(2D(u))d₂(w,w′)+½d₂² and the role of the factor (1+D(u)); (iii) H(Πu) ≥ H(u)−o(1); (iv) "depends only on the first entry": congruence reduction, a convex function bounded above on a line is constant, and blocks RI rescaled by √R converge; (v) removing ξ: chord formula, the Riemann–Roch basis X^i (0≤i≤k), X^iY (0≤i<k) of L((2k+1)[0]), the one-dimensional denominator vanishing to order 2k at −S, its other zero at 2kS, the exclusions B=0 or (4k+1)B=0, the filtration W_j increments ≤ leak(A), and the final O(1/k)+O_k(\|ξ\|²). **Gaps:** (a) the chord formula (Y₁−Y₂)² = (X₁−X₂)²(X(P₁+P₂)+X₁+X₂) holds for a short Weierstrass model y²=x³+ax+b. A general model has a₁, a₂, a₃ terms. The model is not restated here (p.334). (b) "continuity of the model minimum by quadratic coercivity" (p.336) was not checked. |
| Def. 5.19 (p.337) | Data for horizontal insertion: anchor flags Z on the full box with leakage bounds mη_h (basic) and 2η_h(hC[e_i]+o(1)) (pencil), sign-symmetry permutations at designated indices, and on standard boxes remote laws, constancy and size bound of D, and witness families for Thm 5.18. | Lemma 3.19, (3.5), Thm 4.16 | checked (definition) | Normalization ĥ((M/c_h)y_i)/n = R/η_h checked against §4.1.1 (η = d_v(κc/M)², d_hκ²h* = nR, so η_h = d_hκ²c_h²/M²). |
| Prop. 5.20 (p.338) | With these data, one application of Thm 4.14 gives returns with the estimates of Thm 4.16. The mean input height is ≤ 2^{r_alg} h Tr C + o(1), and ≤ h Tr C + o(1) at designated indices. | Thm 4.14, 5.14, 5.18, Lemma 4.20, [34 §§7.5, 16.1] | checked with gap | Verified: the expected height increment per marker is (b/s)·2η_h(hC[e_i]) = (R/s)hC[e_i] ≤ hC[e_i] (b = R/(2η_h), s ≥ R), summing to h Tr C; the 2^{r_alg} factor for the all-positive pattern; ±(b/s)ℓ shifts giving (b/s)ε; the identity 2∫_K^∞E[(T−t)₊+(−T−t)₊]dt = E(\|T\|−K)₊² and T² ≤ 4(\|T\|−K)₊² on \|T\|>2K; equal second moments forcing equal laws; √(2D)=O(W^{.979}) with midpoint error O(W^{-.98}) giving O(W^{-.001}); and the scalar reduction x²+½y² = z²/3 + (3/2)(x−z/3)², giving z²/(6τ). **Gaps:** integrality of the inverse column on the kernel (Bézout rows with allowance at 2 and 3, p.338–339) was not checked. The coefficient 1 on (log v)² in the matrix/parameter metric of (4.4) is outside this range. |
| Prop. 5.21 (p.342) | Choice of insertion data: one stage with legal lookup on the full box gives the data of Def. 5.19. | Thms 4.74, 4.75, 4.101, 4.118, 4.121, Lemmas 3.19, 3.24, (3.7), §§4.9–4.12 | checked with gap | Verified: ⌈2nw⌉/k ∼ 2λ^{.5}; j²q d_v/d_h = θ²q/Q₀ = O(1) using B√u = √(d_h/(Q₀d_v)); Weil-pairing adjunction e(x,t)e(y,jπt) = e(x+jVy,t); jπ(Mγ^{-1}y_i) = M(jσ^{-1}y_i); clock-advance midpoint (normalized product (1−c²)I = e^{-2δ}I, midpoint diag(he^δ, ve^{-δ})); rank-one marker decrease (product d²I, congruence diag(1,d^{-1/2})); potential minimization exponents (T=O(W^{1.956}), \|t\|+depth=O(W^{2.456}), W^{.0005} steps with error O(W^{-.9795}), increase o(1), penalty change W^{.0005−.5}); rounding of C (O(1/J)=o(W^{-1}) vs eigenvalue ≥W^{-1}); pulse form C[y+tw] = C₀[y]+t²C₀[w]; a = M/(d₀c), ηa² = r₀/d₀²; Hasse step 2#k_p+1 ≥ #E(k_p) > D_*^4 ⇒ #k_p > M², so M² lines cannot cover the 2-dimensional section space; leakage bound (a²/(2k₀))L+O(η) ⇒ L/(2k₀η)+O(a^{-2}). **Gaps:** biextension/theta-trivialization coherence (p.344) and all of Thms 4.74–4.121 are taken on trust. a^{-2} ≍ Q(1.07)/Q(1.10) being m-negligible depends on Q from Ch.3. |
| Def. 5.22 (p.345) | T(p,t,Z) = D on the specialized single horizontal terminal at prefix p after insertion with columns of target K*ι√Z. | — | checked (definition) | |
| (5.7) (p.346) | √D(X) = √T(p′,t,e^{-s₀}C_active) through W, with lift matrix aa^T=C, a^Tι = ι√C_active. | Thm 4.74, lift matching (§4.9) | checked with gap | The Gram identity (a^Tι)^T(a^Tι) = C_active and the rotation-in-live-space argument are fine. The equality itself rests on Thm 4.74. |
| Proof of Thm 4.16 (§5.4.3, p.352) | Assembly: the same square, tilings and exceptional set support Props 5.12–5.21, so one family of anchor flags serves all tiles. | Thms 3.26, 3.50, 3.82, 3.85, 4.14; [34 §13.1] | not checked | Bookkeeping assembly; its correctness is the consistency of all parameter choices across Chs 3–5. Only k_A = λ^{-.005} = o(λ^{-.02}) was checked. |

## 5B. Chapter 5 counts

The table has 39 rows. Prop. 5.14 is counted by its six parts, so there are **44 statements**: 22 numbered items (definitions, lemma, propositions, theorem, example), 7 numbered equations, and 15 unnumbered proof blocks that carry real mathematical content.

- **checked: 21.** 11 of these are definitions (5.2, 5.6, 5.7, 5.8, 5.10, 5.11, 5.13, 5.15, 5.17, 5.19, 5.22). The other 10 are Ex. 5.1, the bridge relations, (5.1), the twist decomposition, (5.3), rounding/sampling, (5.6), and Prop. 5.14(1), (3), (5).
- **checked with gap: 20.**
- **not checked: 3.** These are the degree bounds of §5.1.2, Prop. 5.14(6), and the proof of Thm 4.16.

## 5C. Chapter 5: suspected errors and unstated assumptions

No arithmetic, index, sign or normalization error was found in the explicit computations listed above.

1. **p.314 (concentration).** The bound 2exp(−2N^{-1/2}/O(A^4/N)) ≤ exp(−N^{1/3}) needs A^4 ≲ N^{1/6}. This is not stated here. It is presumably true because A is bounded at the accuracy scale while N = λ^{-0.015} is infinite. Minor.
2. **p.334 (chord formula).** The identity used assumes a short Weierstrass model y² = x³+ax+b. In a general Weierstrass model the slope relation has a₁, a₂ terms. The fixed exceptional set contains 2 (p.352), and §5.4.1 uses "ratio modifications at two and three", so a short model over the relevant rings is plausible, but it is not restated. Minor.
3. **p.338 (statement of Prop. 5.20).** In the extracted text the bound reads "2ralgh Tr C". The proof (p.340) shows it means 2^{r_alg}·h·Tr C. This is a typesetting matter, not an error.
4. **Scale-ordering assumptions used silently.** Examples: "at most s² gaps since the score range is moderate at P" (p.330) needs P-moderate ≪ s; "every crossing prime exceeds N₁ = s^{20} by a power gap" (p.331); "a^{-2} ≍ Q(1.07)/Q(1.10) negligible through m" (p.352). They are consistent with the stated scale hierarchy, but they were not checked against Ch.3.

---

# Chapter 6: Comparing translated flags at a prime (pp. 353–416)

(Checked by a second reader with the same brief and conventions; results merged below.)

Method of the second reader: it read all of the Chapter 6 text. It also rendered pp. 354, 356, 357 and 402 as images to read formulas the extraction garbled: the Sato–Tate measure, (6.2) and Figure 4. It read the scales as Q(t) = exp(ℓ^t), λ = e^{-ℓ²}, g = Q(1.14). I re-checked the one suspected gap (Thm 6.8, K′) against the text myself.

Status key: C = checked, CG = checked with gap, NC = not checked. For definitions, C only means well formed and consistent with later use.

## 6A. Table

| No. | What it says | Depends on | Status | Notes |
|---|---|---|---|---|
| Def 6.1 (p353) | A cut is "deep" if it is stable at scale Ω′ = Q₀(1.134). | Def 4.4 | NC | Notation from Ch.4. |
| Thm 6.2 (p354) | Sato–Tate: θ_p is equidistributed for (2/π)sin²θ dθ if E has no CM, and for dθ/(2π) + ½δ_{π/2} if E has CM. | ext. [1, Cor 8.9], [50 §2.4], [38] | C | The statement is correct, including the CM case: inert primes give a_p=0, so θ=π/2 carries mass ½, and split primes are uniform. 0<θ_p<π holds because 4p is never a square. |
| (6.1) (p354) | Σ_{X₀≤p<2X₀, 0<θ_p<ε} (log p)/p ≥ c(ε) > 0. | 6.2, PNT | C | A positive proportion of the ~X₀/log X₀ primes, each weighing ≥ (log X₀)/(2X₀). |
| Def 6.3 (p354) | Ordinary and thin main slots; the motion Z = P_zY; limiting squared distance = average of Σd_i² + ½Σe_i². | Def 4.5, (4.3), Prop 6.16 | NC | Forward reference to 6.16. |
| Ex 6.4 (p355) | If a_p=0 then π² = −p, so the velocity changes sign after two steps and has period 4. | Frobenius polynomial | C | x²−a_px+p = x²+p; π⁴ = p². |
| unnumbered (p355) | The recurrence U(log s_{j+1}) + U(log s_{j−1}) = (a_p/√p)U(log s_j), i.e. (2.1). | π²−a_pπ+p = 0 | C | Matches the intro's U_{i+2} − 2cosθ U_{i+1} + U_i = 0. Not counted. |
| Def 6.5 (p355) | Registers (N main + 1 storage) and sectors. | — | C | |
| Def 6.6 (p356) | Tangent limit along a dyadic ε↓0 ultrafilter. | — | C | |
| Def 6.7 (p356) | Grading the common rectangle on matched bands I₂ = p^{-2}I₁. | — | C | Consistent with pp. 415–416. |
| Thm 6.8 (pp.356–358) | Local motion: finite sector operations realize the clipped Gaussian velocities, with degree loss ≤ 8C₀NδH, controlled increase of distance to the comparators, and the label law (6.3). At a prime-power crossing both velocities come from one law (2.2); layers are independent at ordinary crossings and shared on matched bands. | 6.10–6.17, 6.21, 6.33, 6.39–6.55, Thm 4.16, Lemma 3.87, (2.1)–(2.2) | NC | Sub-steps verified: covariance 0 vs 1/12 for independent vs shared layers; round duration 2C(2+1/K)+2C ≤ 8C; N rounds give 8C₀NδH. **Gap (p356, confirmed by me):** "choose K′∈[N²,2N²) with wK′ dyadic since [wN²,2wN²) contains exactly one power of two". Here w is a *standard real*, and K′ = 2^a/w is an integer only for special w (e.g. dyadic w). This is an unstated hypothesis on w. It is minor and fixable: restrict to dyadic w, or round K′ and absorb the error. |
| (6.2) (p356) | Marker shift k = 2⌊B_sηε/(nN)⌋(nα/(2η) + i + (1−n)/2). | — | C | k/B_s = (ε/N)(α+ηu_i) + O(n/B_s). The half-integer offset is read from the rendered page. |
| (6.3) (p357) | A_j(s) = (−clip_{C₀}V − ηu·clip_{C₀/η}V + 2C₀j(ξ−½)/K′)/(N√S). | path formulas, pp.358, 403 | C | |
| Def 6.9 (p359) | Shift / packed shift. | — | C | |
| Prop 6.10 (pp.359–372) | Transfer from remote frequencies: (1) the score-difference law L depends only on log relative eigenvalues; it has mean 0 and second moment Σd²+½Σe², and is N(0,2) for row logs ±1; (2) small and large prime packets on which the lens law is the L-mixture at angles 0, θ. | Thm 3.85, 4.14, 4.16, (4.3), (4.4), 6.12, 6.15, [34] | NC | Verified: the CAT(0) identity; the mean computation (argmin at z=3 when τ=e³, d²=3); packet weights ≥ ℓ^{2.19}; exclusion arithmetic; the lens-length ratio (same form as Lemma 5.3); 10ℓ² ≤ j log p ≤ ℓ^{2.3}. The mean computation relies on the lower bound in (4.4), which is outside this range. |
| Def 6.11 (p360) | Coarsened marker M_b(k) and its cost r_alg(k/B)²/(η_v b²). | §§4.1.1, 4.4.1 | NC | Cost imported. |
| Lemma 6.12 (pp.360–364) | Products of markers with equal signed shift sums nearly agree in d₁; joint laws average over spectator tables. | Lemma 4.20, Thm 4.16(4) | NC | The averaging identity was followed. The bound itself is imported. |
| Def 6.13 (p361) | Hinge E(X−Y−a)₊. | — | C | Same layer-cake identity as checked in Prop 5.20. |
| Ex 6.14 (p366) | With exponents 0,1,2 only: x₂ = x₀ and x₁ = −2x₀cosα, so the last shift cannot be made small. A fourth, distant exponent J is needed. | — | C | The four-shift solution (p369) is also verified: x_J = x₀ sinα/sin((J−1)α); integrality; π+π̂ = [a_p]. |
| Lemma 6.15 (pp.366–368) | If Σk_jπ^j = 0 in End(E), then ∏G_j(k_j) moves W₀ negligibly. | Thm 4.16(4), §3.3.1, biextension | NC | Verified: the Hasse step q > M² (the same argument as Prop 5.21), and the truncation count. The leakage framework is imported. |
| Prop 6.16 (p373) | Actual isomorphisms P_z with the L-mixture law at shear z/√s; on thin slots a change of time can be traded for a marker. | 6.21, 6.24–6.32, (6.8), (6.9) | NC | The time-variation and pole bounds agree with Def 6.11. |
| Prop 6.17 (p373; proof pp.406–407) | Reduced slot cuts are images of one section cut on a tall rectangle, with exact radial splitting. Used in Ch.5 (p.299). | Thm 4.16, [34 §16] | NC | Valuation inequality checked; log 2 − .54 > 0 checked. |
| Def 6.18 (p374) | Interpolation operator E(H) between translated node lists. | — | C | Unimodular; E(H)E(H′) = E(H+H′). |
| Ex 6.19 (p374) | E(H) = [[1+H, −H],[H, 1−H]] maps nodes (H, H+1) to (0,1). | — | C | Rows sum to 1, det = 1. |
| Def 6.20 / (6.4) (p374) | P(H) = G(ai)^{-1}E(H)G(ai)G(aH). | 6.18 | C | |
| Lemma 6.21 (pp.375–378) | Interpolated translation has the L-mixture law and approximates G(k)V_L(Y) on packet lenses. | 6.10, 6.12, (6.5), [34 §7.5] | NC | Verified: Cauchy-kernel bound; contraction ρ_i ≤ ¾ρ_{i+1}; (¾)^{ℓ²/log 2}·2A → 0. |
| Def 6.22, 6.23 (p375–376) | Chunks; replica flags. | — | C | |
| (6.5) (p375) | The packet mean reverses the specialization loss of height. | separation rebate [34] | CG | Normalization checked. The rebate is imported. |
| Def 6.24, 6.25/(6.6), 6.26 (p379) | Absolute phase and alignment; degree bound −o(T) with T ≫ ℓ^{2.14}; reachable flags. | — | C | ℓ^{-.04}·ℓ^{2.18} = ℓ^{2.14}. |
| Def 6.27 (p381) | Graph test. | — | C | |
| (6.7) (p381) | Pairing differences pass to lenses. | [34 §7.3.6] | NC | |
| Def 6.28 (p382) | Coefficient mask. | Def 3.35 | C | |
| (6.8) (p382) | −deg(P)/µ ≪ (R log 2W + t log(2/L))/s₀. | Thm 3.38 | NC | |
| Def 6.29–6.32 (pp.383–387) | Plain code; residue operator; truncated leakage; staircase of scores. | — | C | (T₁−1)^p ≡ T₁^p−1 (mod p) iterated; S₁^{-1}−S₂^{-1} identity. |
| (6.9), (6.10) (p387) | Capped comparison error; pairing change formula. | Thm 4.16, 6.12 | NC | |
| Lemma 6.33 (pp.389–392) | Specialization on low bands preserves all relative score laws at a fixed prime. | [34 §7.5.5–6], Thm 4.16(1) | NC | Key step. Verified: line parametrization; O(\|x\|^{3/4}) growth; convex + sublinear + bounded ⇒ constant. The height-gap hinge inequality is imported. |
| Def 6.34–6.37 (pp.390–393) | Penalized height; limiting flag space; relative trace/pairing; flat. | [36 Lem 7.8] | C | |
| Lemma 6.38 (p393) | Coordinate-line criterion for a flat. | CAT(0) inequalities | C | |
| Prop 6.39 (pp.393–395) | A maximal flat ≅ L² of a probability measure (lattice operations pointwise, trace = expectation). | Kakutani, Krein–Milman, Riesz, etc. | CG | Gap: the "Lipschitz bounds for sorting" (p394) are asserted, not proved. |
| Def 6.40–6.43, Cor 6.44 (pp.394–395) | Principal ideal; state; chart; joint velocity law; uniqueness of the intrinsic law. | 6.39, Cramér–Wold | C | |
| Def 6.45–6.48/(6.11), Ex 6.49, Lemma 6.50 (pp.396–398) | Sorting slack; compatibility; uniform layer; splice; one-breakpoint example; projecting a layer. | modular law | C | |
| Def 6.51, 6.52/(6.12) (pp.399–400) | Working label; update by a probe, with squared-distance increase ≤ 2a(D_P(F)−D_P(G)) + a²‖1_P−p₀‖². | [34] concavity | 6.51 C; 6.52/(6.12) CG | The expansion is checked. Concavity along segments is imported. |
| Def 6.53, Ex 6.54, Lemma 6.55 (pp.401–402) | Full selection; Figure 4 example (m′=4, d=¼, K=1 ⇒ p₀ = 3/8, EW₁ = 5/16); accuracy of a sorted update. | (6.12) | C | Numbers match the rendered Figure 4. p₀−EW₁ = 1/16 ≤ 1/(2m′). |
| unnumbered (pp.402–404) | Clipping by sorting: ½∫_{−C}^{C}sign(v−x)dx = clip_C v, and the rest of the computation. | — | C | Not counted. |
| Def 6.56 (p405) | Bar and digit rectangle on a shell arc. | [34 §16] | NC | |
| Ex 6.57 (p409) | Projection can enlarge intersections (F = ⟨(1,0)⟩, G = ⟨(1,1)⟩). | — | C | |
| Def 6.58–6.60 (pp.412–413) | Long bar; product cut; layer between two exponents. | — | C | Ideal inclusions are checked by binomial expansion. The length sandwich after 6.59 relies on [34 §16.3–4] and was not checked. |
| (6.13) (p412) | Node length ∫ t·d(ρ) d log ρ with d(ρ) = t′L_p/s_max. | Lemma 3.87 | NC | The downstream weight (log p)·p^{-k/2} is checked (p415). |

## 6B. Chapter 6 counts

There are **73 statements**: 60 numbered items 6.1–6.60 and 13 displayed equations (6.1)–(6.13). Two unnumbered blocks were also checked but are not counted.

- **Checked: 52.** 38 of these are definitional. The rest are 6 examples, 5 results (6.2, 6.38, 6.44, 6.50, 6.55) and equations (6.1)–(6.3).
- **Checked with gap: 4** (6.39, 6.52, (6.5), (6.12)).
- **Not checked: 17** (6.1, 6.3, 6.8, 6.10, 6.11, 6.12, 6.15, 6.16, 6.17, 6.21, 6.33, 6.56, (6.7), (6.8), (6.9), (6.10), (6.13)).

**Every result carrying the arithmetic content of the chapter (6.8, 6.10, 6.15, 6.16, 6.17, 6.21, 6.33) is not checked.** The fully checked results are the cited Sato–Tate statement and the soft functional-analytic lemmas.

## 6C. Chapter 6: suspected errors and gaps

1. **p356 (and p358), Thm 6.8.** The choice of K′ with wK′ dyadic needs 2^a/w ∈ ℤ for a "standard" real w. That is false for general w. It is an unstated hypothesis; low severity and fixable.
2. **p394, Prop 6.39.** The Lipschitz bounds for sorting are asserted without proof. A gap, probably routine.
3. Where a referee should look (not errors): Lemma 6.33's height-gap inequality (p391, from [34 §7.5.5–6]); the Gaussian marginals from Thm 4.16(3); the node length (6.13) from Lemma 3.87.
4. No arithmetic, sign, index or normalization error was found. The garbled "+1−n/2" in (6.2) reads (1−n)/2 on the rendered page, which is correct.

---

# Main output of the range and its role in the overall proof

**Chapter 5 output: Theorems 4.14 and 4.16** (proved here; stated in Ch.4). The chapter builds **one family of flags on a single space of sections** whose evaluations at every band of frequencies give the right flags. On remote bands the flags solve the penalized-height minimization (R). On main bands they have the prescribed pair laws (G). Across the rational points used as translations, they keep the distances and Gaussian laws of the "two-row motion", plus the variational lower bound of Thm 5.18. The tools are:
- Lemma 5.3, a prime-number-theorem sum. It sets the height coefficient.
- Rank-profile stabilization ((5.1)–(5.4)). It makes the cuts compatible as the width varies.
- The lift cost D and its midpoint inequality (Prop 5.14(3)). It shows that projecting to the returns does not shorten distances, once one finds a stage where D is nearly constant (Prop 5.21).
- The pencil-of-two-sections height bound (Prop 5.20): mean height ≤ h Tr C per direction.

**Chapter 6 output: Theorem 6.8 with Props 6.16–6.17.** These give a prime-independent continuous motion of the flags, realized by finite operations with bounded degree loss. They also give the **joint law at a fixed test prime p**: on the common quotient of frequencies s and p^k s, the two velocities are √s_j·W(π^j) for one random linear functional W. This forces the Frobenius recurrence and E[U_iU_{i+k}] = 2cos(kθ_p) = p^{-k/2}A(p^k). The common quotient also carries the weight (log p)·p^{-k/2}.

**Role in the proof of Theorem 1.2 (r_alg ≤ r_an), Part I.** In the sketch (pp. 7–8) the key chain is 2m ≤ W ≤ m + Q, so Q ≥ m, and then lim E Q = T_L = r_an.
- Chapter 5 supplies the *same flags* for both estimates. The row estimate gives 2m: translations of height ‖te_i‖² = t² per direction, via the h Tr C bound and the variational lower bound. The column estimate gives m + Q via restrictions of one section flag. The sketch says this simultaneity is the crux ("choosing the flags separately ... would leave us no reason to expect the column bound").
- Chapter 6 supplies the evaluation of each prime-power term of Q. Half a power of p comes from the size of the common quotient, and half from the Frobenius correlation. With the −½ in Q and the 2/L weights, this gives exactly −(2/L²)(L − j log p)A(p^j)(log p)/p^j, the term of T_L.

So chapters 5–6 are where the point counts #E(F_{p^j}) actually enter the inequality. They are load-bearing for Theorem 1.2.

---

# Plain-language account (for a reader with a first course in algebraic geometry)

**The basic objects.** Take a line bundle L on the elliptic curve E. Its global sections H⁰(E,L) form a finite-dimensional space. Conditions such as "vanish to order k at a point Q" cut out subspaces, and these nest: H⁰ ⊃ H⁰(L(−Q)) ⊃ H⁰(L(−2Q)) ⊃ … Such a nested chain, with a real number (a "score") attached to each step, is a **flag**. Over ℤ rather than a field, each subspace is a lattice with a volume, so it has an arithmetic **height** (−degree). In the plane-cubic example of the intro, the forms vanishing at Q=(x:y:z) have height ½log(x²+y²+z²). Adding up the heights of the pieces of a flag gives the height of the flag. Two flags on the same space have a **distance**: compare the scores step by step, giving a random variable, the "score difference", and take its root mean square.

**Why many frequencies.** The paper replaces the single curve by a continuum of "frequencies" s > 0, an arithmetic stand-in for the graphs of the powers of Frobenius on C × C in the function-field picture (intro, Example 1.5). Each short band of frequencies has its own space of "values", and there is an evaluation map from one common space of sections to each band. For a prime p, a band I and the band pI agree modulo p on a common quotient (a "bridge"). This is the analogue of two graphs of Frobenius meeting at the F_{p^j}-points. Each transverse crossing imposes one linear condition (Figure 1 in the intro), so the size of the common quotient is a point count.

**What Chapter 5 does.** The aim is to choose flags on every band so that two different estimates hold *for the same flags*:
- The flags should have the smallest possible height plus a penalty for straying from given reference flags. This is a "minimize energy" problem, solved band by band.
- They should come from one flag on the common space of sections, so that restrictions are compatible.

Doing these separately is easy, but the proof needs both at once. The chapter's trick is to impose the high-frequency conditions as lattice modifications ("masks") on low-frequency slots. It then counts how much each modification costs by summing over primes. That sum is a prime-number-theorem calculation (Lemma 5.3): Σ log q over primes in a window ≈ the window's length. It is checked here and it is correct. Varying the width of the section space and watching how the dimension grows (the "rank profile" x(t), equations (5.1)–(5.4)) shows that the images on all test bands stabilize to the same proportions. Random sampling of the masks, with a concentration inequality, then produces one choice that works everywhere (pp. 313–314). These steps are also checked.

Next comes the question of whether passing from a band to its common quotient loses distance. The chapter introduces a "cost of lifting" D: the cheapest way to lift a point back, measured as height plus squared distance (Def. 5.13). This is a Moreau envelope in a non-positively curved (CAT(0)) space of flags. Its key property (Prop. 5.14(3)) is a midpoint inequality: if D barely changes along a family, projection preserves distances. I re-derived that inequality and it is right. The remaining work (Prop. 5.21) is to find a stage of the construction where D is nearly constant. It uses a potential that can only rise slightly from parent to child in a tree of choices, and picks a nearly minimal point. The matrix midpoint calculations and the exponents there check out. Finally, the rational points enter as translations, and a "pencil of two sections" bounds the extra height they cost: about one unit per independent point after normalization (Prop. 5.20). That is where the 2m of the sketch comes from.

**What Chapter 6 does.** It asks what translations at frequencies s and p^k·s look like on their common quotient modulo p. Over F_p the curve has Frobenius π, with π² − a_pπ + p = 0. Chapter 6 shows that the two "velocities" (rates of change of the scores) are √s·W(π^j) for a single random linear function W on ℂ. They therefore obey the same recurrence as the Frobenius eigenvalues, and their correlation is 2cos(kθ_p) = p^{-k/2}·(1 + p^k − #E(F_{p^k})). This is half of the term of the explicit formula for L′/L(E,s). The other half, (log p)·p^{-k/2}, is the size of the common quotient. To get a motion independent of the prime, the authors use auxiliary primes with tiny Frobenius angle (Sato–Tate, stated correctly here), plus Lagrange interpolation. To turn limits of flags into honest random variables, they use a Kakutani-type theorem: a "flat" of flags is an L² space of a probability measure.

**Bottom line for the reader.** The explicit formulas, recurrences, examples and constants in these 118 pages are consistent; no arithmetic, sign or normalization slip was found. Three minor unstated assumptions were found (p.314, p.334, p.356) and one unproved routine claim (p.394). The analytic core, Theorem 6.8 and its lemmas and the transfer/legality calculus behind Theorems 4.14 and 4.16, could not be verified without rebuilding Chapters 3–4 and the companion papers [34] and [36]. These two chapters are a plausible, carefully bookkept argument, not a verified one.

---

## Combined counts (Chapters 5 + 6)

| | Ch.5 | Ch.6 | Total |
|---|---|---|---|
| Statements | 44 | 73 | **117** |
| Checked | 21 (11 definitions) | 52 (38 definitional) | **73** |
| Checked with gap | 20 | 4 | **24** |
| Not checked | 3 | 17 | **20** |

Note on comparability: Ch.5 counts substantive unnumbered proof blocks as rows; Ch.6 counts only numbered items and equations. In both chapters most "checked" entries are definitions or explicit computations. None of the main theorems is fully checked.

## Suspected errors and unstated assumptions (by page)

- **p.314**: the McDiarmid tail bound ≤ exp(−N^{1/3}) needs A⁴ ≲ N^{1/6}; this is not stated. Minor.
- **p.334**: the chord formula assumes a short Weierstrass model; this is not restated. Minor.
- **p.356/358**: Thm 6.8's K′ with wK′ dyadic needs 2^a/w ∈ ℤ for standard real w. This is an unstated hypothesis and fixable. Minor.
- **p.394**: Prop 6.39's "Lipschitz bounds for sorting" are asserted without proof. A routine gap.
- **p.338**: "2ralgh Tr C" in the extracted text means 2^{r_alg}·h·Tr C. Typesetting only.
- No definite arithmetic, index, sign or normalization error was found in either chapter.

What was run: reading of the pages listed and hand checks of the computations noted. Chapter 6 was read by a second agent with the same brief, and its one flagged gap was re-checked against the text. Nothing was sent, published or changed outside this file.
