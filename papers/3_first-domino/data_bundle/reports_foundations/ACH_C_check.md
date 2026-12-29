# ACH Part I, Section C ("Complex interpolation and transport energy", pp. 54–97): sceptical check

**Verdict: Section C contributes nothing to the proof of Theorem A.1, so the premise of the brief is wrong. Section C is a separate analytic input, the bound (C7) of Theorem C.29, which the paper uses alongside Theorem A.1 in Section H. Within Section C I found no mathematical error. The arithmetic, signs and normalisations I tested all agree. But much of it is too compressed to count as fully verified: of 29 numbered items, 8 are checked and 21 are checked with gaps.**

Source: `scratchpad/openai_math/ach.pdf`, OpenAI, "Adelic comparison for tensors and Hodge filtrations", 9 Dec 2026, 218 pp.
Page offset: PDF index i (0-based) = printed page i+1. Section C runs from printed p. 54 to p. 97, and Part II starts on p. 98.
Test script: `<scratch>\achC_scripts\tests.py`. It ran with all tests passing (the output is summarised in §3).

---

## 1. Where Section C sits relative to Theorem A.1: it is not part of the proof of A.1

**Estimated outcome:** the brief's premise ("section C completes the proof of Theorem A.1") is false.

**Evidence:**
- The proof of Theorem A.1 ends in Section A. On p. 25 the paper writes "This proves the direct sum rules of Theorem A.1" and then gives the heading "A9 … Conclusion of the proof of Theorem A.1". Section A10 (p. 26) derives the bridge inequality, Proposition A.12, from A.1.
- No result from Section A is used anywhere in Section C. The only mention is on p. 54, which says that the letter W here "is separate from the mean width in Section A". The pages 54–97 cite nothing from the OpenAI preprints [31]–[35]. Every citation is to classical literature (list below), to Section B (B1–B5) and, once, forward to Theorem E.15.
- The paper itself describes the roles this way. Intro p. 2: "Under the bounds of Theorem C.29, the transport energy per sheet bounds the scaled increase in total log volume". p. 5: "Section C controls the scaled increase in total log volume for one particular matrix". p. 98: "we need a whole family of such points with small transport energy J, so that (C7) controls the scaled increase in total log volume under transport along a curve".
- Downstream uses of Section C:
  - Theorem C.29 / (C7) is used in H1 (p. 183, "At the geometric state Theorem C.29 bounds the leak…") and H4 (p. 194, "Apply (C7) to the operator…").
  - The CAT(0) / W-disk / energy machinery (C4–C9) is the register-space structure of Sections D–G (p. 99: "a complete CAT(0) space with the disk interpolation and intrinsic energies of Sections C4–C9").
  - The heat flow (C10) and the orbit density (C11) are used in F14, G2, G5, G8 and G9.
  - Theorem A.1 enters separately, in H9 (p. 207: "The trace comparison of Section A6 gave the product inequality of Theorem A.1. We apply its refinement in Proposition A.12…").

**Correct picture:** Theorem H.1, the comparison of Hodge filtrations at two embeddings, has two independent pillars:
- **Arithmetic pillar:** Theorem A.1 and Proposition A.12, used in H9–H10.
- **Analytic pillar:** Section C, used through (C7) in H1 and H4, and through the energy machinery in D–G.

Section C supplies the analytic pillar. It does not supply any step of A.1. If the RH claim leans on A.1 as its most load-bearing external input, then Section C is a second load-bearing input of the same paper, not a part of A.1.

**Circularity check:** Section C10 (p. 87) assumes that J is convex. For integral monodromy it cites the forward result Theorem E.15. I read E.15 (pp. 130–132): it uses C6–C9 (disk structure, primitives, lower semicontinuity) and only the cusp cutoff of C10, not the heat flow. I found no circular dependency.

---

## 2. Item-by-item table

"Gap" means that I followed the logic in outline but did not verify every inequality. Usually that is because the step uses Section B rules (B1–B5: volume, order, two-chain and tail-integral identities), which another agent is checking. Sometimes it is because the text compresses a long standard argument into a few sentences.

**External inputs to Section C** (all classical; no OpenAI preprints):
- [9] Bridson–Haefliger
- [39] Sturm, "author's version" numbering
- Eells–Fuglede, via Sturm
- [22] Gunning–Narasimhan
- [16] Forstnerič
- [15] Forster, Thm 30.3
- [24] Kiselman, minimum principle
- [25] Korevaar–Schoen
- [1] Ahlfors, quasiconformal maps
- [23] Kirchheim, metric differentiation
- [26] Lang–Schroeder, Kirszbraun
- [2] Alexander–Kapovitch–Petrunin, numbering "arXiv:1012.5636v3 (2025)"
- [28] Mayer, gradient flows, "author's version" numbering

**Internal inputs:** Sections B1, B2, B3, B4, B5 and B6. Indirectly through Section B, the OpenAI preprints [32] and [34] (Euclidean geometry in the asymptotic spectrum; Arithmetic tensor geometry) are also inputs.

| Item (page) | Plain statement | Depends on | Status |
|---|---|---|---|
| C1 metric conventions (54–55) | Standard CAT(0) facts: tangent-cone pairing, first variation of ½d², barycentres, variance and Jensen inequalities | [9], [39], Eells–Fuglede, B5 | checked (standard facts) |
| C2 amplification, order, maximum principle (55–56) | Arrays can be repeated without changing the point; the interleaving distance satisfies E\|X\| ≤ d ≤ √(2R·E\|X\|); total output volume is subharmonic in holomorphic parameters; ultrafilter convention for maximum principles | B1, B2, B4, B5 | checked with gap. The inequalities d ≤ √(2R E\|X\|) and E\|X\| ≤ d are verified, given d² = E X² and \|X\| ≤ 2R. Plurisubharmonicity is from B1, which is not my range. |
| Def. C.1 + negative/positive formulas (56–57) | Transport energy J = scaled log-volume lost when the Laurent coefficients are forced onto the graph of a meromorphic section; equivalently the volume gained at the positive modes; J ≥ 0 | C3 graph bound, B2 determinant decomposition | checked with gap. The construction is clear. The determinant-one change of coordinates and the cutoff independence (aM > 2R) depend on the B2 rules. |
| C3 acyclic bundle and graph decay (56) | L of degree g−1 with H⁰ = H¹ = 0; \|G_{m,ℓ}\| ≤ C e^{−a(m+ℓ)}; the dual graph is the exact residue annihilator even after truncation | Riemann–Roch, Serre duality, ∂̄ theory | checked. I also checked the truncation exactness: the pairing j ↔ −1−j stays inside [−N, N), and each graph has half the dimension. |
| Annulus computation (57) | On 1 ≤ \|z\| ≤ e^a, J = π d(A,C)²/a = Dirichlet energy of the geodesic | B3 tail-integral identity | checked. Numerically the Riemann sum reproduces πd²/a to O(aλ) for Gaussian, two-point and uniform laws (T1). The Dirichlet energy ½(d/a)²·2πa = πd²/a is correct. |
| Lemma C.2 jet estimates (58–59) | Taylor jets of the constrained sections, with p = ⌈δ/λ⌉ coefficients, are bounded by the boundary data and have log volume → the harmonic function h | C3, B2, B4 duality v(U*) = −v(U), Gunning–Narasimhan, Forster | checked with gap. The Cauchy bound O(Mδ + δ\|log δ\|) is verified. I did not verify every step of the dual-jet construction TU* ≤ U^dual[O(δ)] (the e^{−a′N+O(p)} tail). |
| Prop. C.3 interpolation on surface with holes (59–60) | Jets converge to a continuous map u with boundary values A_i and v(u) = h, Lipschitz in data for d∞ | C.2, C2 maximum principle | checked with gap. The collar barrier and the translation argument are sound in outline. |
| Prop. C.4 comparison (60) | For two interpolants, tail integrals and the distance d(u,u′) are subharmonic | Kiselman [24], C.3 | checked. The CVaR identity ∫₀^α q = inf_r(αr + F(r)) and the majorisation step ‖q₀‖² ≤ ⟨q₀, q̄⟩ are verified, analytically and numerically (T2). |
| Thm C.5 disk interpolation (61) | Continuous boundary data on a disk have a unique "W disk" extension with subharmonic distances | C.3, C.4, harmonic measure | checked with gap. The O(1/\|log ε\|) harmonic-measure step is fine. |
| W maps, geodesics, centres, flats (61–62) | Harmonic-fraction geodesics are W maps; the centre of a W map is harmonic; on a Euclidean flat a W disk is the ordinary harmonic extension; parallel sets split | B5, [9] II.2.13–14, II.8 | checked with gap (centre harmonicity uses the B5 formula). The flat argument is checked. |
| Prop. C.6 convexity (62–63) | J is convex along geodesics of the data, subharmonic along W disks, and locally convex in log radii | C.2, C2, positive formula | checked with gap |
| Thm C.7 first variation (63) | dJ/dt = −Σ∫⟨N_i, Ȧ_i⟩dθ; ∂J/∂log R_i = ½∫\|N_i\|²dθ | C.8, C.9, C5b | checked with gap. Both formulas agree with the annulus example (speed d/a; radius derivative πd²/a²), and the sign is right. The equality argument (a.e. differentiability of d(A(t),P)² on a countable dense set) is correct. The gap is Prop. C.9. |
| Lemma C.8 collar estimates (64) | d(u, A) ≤ cDs; angular Lipschitz; u at depth s lies within cDst of the geodesic towards depth t | comparison, harmonic majorant | checked. The majorant cD(tx + y² + x(t−x)) is harmonic and dominates on the strip edges. At (s,0) it gives cD(2ts − s²) ≤ 2cDst, a factor 2 absorbed into c (cosmetic) (T14). |
| Prop. C.9 localisation (C1) (64–68) | The energy increment is bounded by a sum over angle and frequency of localized meet/join volume differences, error o(s) | B2 block/gap rules, Lemma C.2, C.3, C.8, discrete Fourier recovery | checked with gap. This is the most technical step of Section C. Verified: the aliasing formula (no negative aliases if b > 2M; positive aliases absorbed for s < a/2); the angular decay (\|1+e^{−s+iα}\|/(1+e^{−s}))^q ≤ exp(−c q α²) with c ≈ 0.124 uniformly for s ≤ 0.2 (T3); and the normalisation 2πλ/d_B · d_B · dx/λ · dθ/2π = dx dθ. Not verified line by line: the error bookkeeping O(h∆ + ηh + s(ε+∆)) and the near-sample joint jet comparison. |
| C5b evaluation (68–69) | Converts (C1) into the two variation formulas | modularity of v, tail integrals | checked. Verified: ∫F_PU(sx)dx = d²/2s + M(v(U)−v(P)) + sM²/2; the shift identity 2Kh(v(U)−v(A′)) + K²h²; the Euclidean limit −⟨N,Ȧ⟩ + (r/2)\|Ȧ\|²; and ∫(K+ex)(1_{ξ>x} − 1_{x<0})dx = Kξ + eξ²/2. |
| C6 completion (69–70) | J extends continuously to all data; conformal invariance; degree multiplicativity on covers; equals the Dirichlet minimum on flats | C.7, C.8 | checked with gap |
| Lemma C.10 insertion of a hole (70–71) | Inserting a hole increases J by ≤ πD²/log(R/r) | C.7 radius formula | checked. The integral of πD²/log²(R/ρ) d log ρ is verified, numerically to the expected logarithmic tail (T4). |
| Prop. C.11 symmetric comparison, holes (71) | J(f_t)+J(g_t)−J(f)−J(g) ≤ ½(J_R(d_t)−J_R(d_0)) | C.7, CAT(0) first variation | checked. The general argument is sound. In the Euclidean vector case with per-hole t_i the inequality reduces to Σc_ij(\|δ_i\|\|δ_j\| − δ_i·δ_j) being monotone under scaling; 3000 random tests gave 0 violations (T5). |
| Passage to other targets (1)–(3) (71–72) | W structure and energies persist under convex subspaces, directed unions and metric ultralimits | C.4–C.11 | checked with gap (the ultralimit case is sketched) |
| C7 triangle surfaces, quasiconformal charts (72–74) | Conformal charts across metric jumps are quasisymmetric, W^{1,2}, null-set preserving | Ahlfors [1], Riemann–Roch | checked with gap. This is standard quasiconformal theory, and L(r)² ≤ 2πK sin r A′(r) is correct (Cauchy–Schwarz). |
| Metric differential (74–75) | Kirchheim two-point differentiation; for CAT(0) targets the seminorm is Euclidean | [23], [25] | checked with gap (standard) |
| Lemma C.12 sampling by holes (75–76) | J(f) = lim J_{h, exp(−h^{−1/2})}(f) exists for Hölder f; equals the iterated limits for Lipschitz f; lower semicontinuous | C.10, exit estimate | checked with gap. Verified: the exit bound (1 − b/(1+\|log c\|))^{R/C₀h} = O(exp(−bR/(C₀√h))) (the paper drops C₀, cosmetic), and the Hölder sum O(H^{2γ−2}c₁^{2αγ}) → 0. |
| Fixed disks, varying targets, covers (76–77) | J dominates the energy of disk data; upper semicontinuity under ultralimits; J(f∘π) = e·J(f) | C.10, C.12 | checked with gap |
| Thm C.13 reflection (77, 79–80) | J_{g1}(f) + J_{g2}(f⁻) = E_{g1}(f) + E_{g2}(f⁻), so J − E is metric-independent and odd | C.14, C.15, C7 charts, metric differentiation | checked with gap. The architecture is sound. As a sanity check it matches the classical Kähler identity E = (anti-holomorphic energy) + ∫f*ω, where β plays the role of −∫f*ω. Verified: the counts O(1/(Ah²)) switches × C_c L²h² = C_c L²/A, and the upper bound O(L²c^{2α′}) per tile. Interchanging the ultralimit and A → ∞ is not fully verified. |
| Lemma C.14 gluing estimate (77–78) | Changing a bounded number of edge pairings changes the total sampled J by ≤ C_c L²h² | C.10, C.7, exit estimates | checked with gap. The series Σ(1+j)⁴p^{2(j−1)} converges, and the O(m) switches give O(L²/m). |
| Lemma C.15 comparison with a flat (78–79) | If the hole data converge into a Euclidean flat, J → the Euclidean Dirichlet minimum | C4 flat argument, C.8 strip estimate | checked with gap |
| \|β_cl\| ≤ area (80–81) | The signed term is bounded by area | C.13 | checked. The regularised density ½Σμ_i/(μ_i+ε)·√∏(μ_i+ε) → √(μ₁μ₂) and stays bounded (T11). |
| Prop. C.16 local primitive (81–82) | There is an additive, odd primitive β with \|β\| ≤ area, so J = E + β ≥ 0 locally, independent of choice for fixed-boundary changes | C.13, C.14, Farkas/box duality, Tychonoff | checked with gap. The feasibility argument is correct: a box-constrained system is feasible iff \|y·b\| ≤ Σ\|(Mᵀy)_T\|a_T, and cancellation by re-pairing plus β_cl(double) = 0 gives exactly that. Triangulation independence and the strip construction were followed only in outline. |
| Strong approximation (82–83) | Lipschitz maps into ultralimits have approximations with converging Dirichlet energies | Lang–Schroeder [26], AKP [2] | checked with gap. The chain Σp_i d(b,y_i)² ≤ ½Σp_ip_j d(y_i,y_j)² ≤ … ≤ Σp_i\|a−a_i\|² is verified. |
| Prop. C.17 stability of primitive (83) | Primitives pass to ultralimits; lower semicontinuity of E + β | strong approximation, C.16 | checked with gap |
| Convexity / submean (84) | J is convex along pointwise geodesics; W-disk families satisfy the submean inequality | C.12, C6, C.17 | checked with gap |
| Prop. C.18 (C2), (C3) (84–85) | Symmetric comparison on closed surfaces; (C3) with t = sin²θ bounds the change by ∫d²\|∇θ\|² | C.11, C.13 | checked. (C3) follows from Cauchy–Schwarz on \|cos2θ∇d − 2d sin2θ∇θ\|²; 20000 random tests gave 0 violations (T12). |
| Prop. C.19 local minimality (85) | If f is W on U, then J(g) − J(f) ≥ E(d(f,g)) | C.18, C.12 | checked. The midpoint convexity of J(f_s) − s²E(d) is verified algebraically. |
| Filling holes and approximation (85–86) | A filled hole solution has J = the energy of its boundary data; Hölder maps of finite energy are energy limits of Lipschitz maps | C.10, C.12 | checked with gap |
| Prop. C.20 gauge difference rule (86–87) | J(g₁)+J(f₀) = J(g₀)+J(f₁) under pointwise W-isometries G(z) | C.12, C.7 | checked with gap. The proof follows from its two hypotheses. Whether later sections verify those hypotheses is outside my range. |
| C10 setting (87) | Heat flow on flat tori and finite-area hyperbolic surfaces, assuming J convex | E.15 (forward), C9 | checked with gap. The assumption is supplied later by E.15, and I found no circularity (§1). |
| Lemma C.21 lsc of local J (88) | Lower semicontinuity under L² convergence without a common Lipschitz bound | C.18 | checked. The function s ↦ s − 2(s−δ)₊ is 1-Lipschitz, so the right side of (C2) is ≤ 0. |
| Prop. C.22 variational heat flow (C4) (88–89) | Implicit Euler converges; evolution variational inequality (C4) | Mayer [28] | checked with gap (the L² relaxation and its approximations are not re-derived). Verified: the discrete EVI (2000 random tests, 0 violations, T6); the weights σ/(τ+σ), τ/(τ+σ) and the zero-mean martingale increments; and the bound 2J(F₀)(\|iτ−jσ\| + √(max(τ,σ)(iτ+jσ))). |
| Lemma C.23 heat inequality (C5) (89–90) | (∂_t − ∆)d(F_t,G_t)² ≤ 0 | C.18, C.19, Reshetnyak quadruple inequality | checked with gap (approximation of relaxed energies is not re-derived). The integration-by-parts identity was verified numerically to 8 digits (T13), and the cross term 2r d d₀ comes from the quadruple inequality. |
| Prop. C.24 uniform regularity (C6) (90–91) | Lipschitz and ½-Hölder-in-time bounds independent of the target and the quotient | C.23, Brownian tails | checked with gap. On both planes ∆cosh(ar) ≤ 2a²cosh(ar) for a ≥ 1, numerically (T9). The transvection displacement ≤ e^r d is correct. |
| Thm C.25 disk approximation of heat (91–92) | n repeated centre-of-W-disk steps of radius ρ approximate the heat flow at t = nρ²/4, error √(ρ + \|t − nρ²/4\|) | C.23, C.24 | checked with gap. The mean exit time ρ²/4 for generator ∆ is correct, and ‖Z‖₂ ≤ C_T ρ. In the Euclidean scalar test J₀(kρ)^n ≈ e^{−k²nρ²/4} (T7). |
| Cor. C.26 homogeneous fields (92) | d(F_t, F₀) ≤ √(2tE); the field is within C_R√E of its W interpolation on R-disks | C.22, C.23, C.25 | checked. The algebra D ≤ 2√(2tE) + √p·D ⇒ D ≤ 2√(2tE)/(1−√p) is verified. |
| Prop. C.27 orbit density (93–94) | On a Lie group orbit the energy density is ½(p(U)² + p(V)²) + b(U,V) with b alternating | Kirchheim, C.17, C4 flats | checked with gap |
| Lemma C.28 leak under composition (94) | Leak is subadditive under composition and sums; low-rank and small-norm maps have zero normalised leak | B2 contraction/submodularity | checked with gap (B2 is not my range) |
| Thm C.29 meromorphic transport (C7) (95–96) | lim (2πλ/d)·L(T; A, D) ≤ J: the transport energy per sheet bounds the volume leak of a principal-part-to-Taylor map, also with centres moving by o(1) | C.28, C3 positive formula, Runge-type approximation via ∂̄ | checked with gap. I verified the key identity T^{⊕e} = QGP + R with rank R = O(d): P and Q are exact on the truncated ranges because the multipliers are holomorphic, and the difference has poles only in a fixed divisor. The ∂̄ construction of s₁..s_e (point source π u(a)δ_a) is correct. For the moving centres, the column sums (1−\|δ\|)^{−L} and (1+\|η\|)^{2M} are verified (T10), and vanishing scaled log norm needs δ, η → 0, which the hypothesis gives. The gap is the reliance on the C.28 / B2 leak rules. |

**Counts (29 numbered items, C.1–C.29: Def C.1, Lemmas C.2, C.8, C.10, C.12, C.14, C.15, C.21, C.23, C.28; Propositions C.3, C.4, C.6, C.9, C.11, C.16–C.20, C.22, C.24, C.27; Theorems C.5, C.7, C.13, C.25, C.29; Corollary C.26; and (C1)–(C7) inside them):**

- **Checked: 8.** C.4, C.8, C.10, C.11, C.18, C.19, C.21, C.26.
- **Checked with gap: 21.** Def C.1, C.2, C.3, C.5, C.6, C.7, C.9, C.12, C.13, C.14, C.15, C.16, C.17, C.20, C.22, C.23, C.24, C.25, C.27, C.28, C.29.
  - I list C.22 and C.23 under "gap" only because they rely on L² relaxation and approximation of relaxed energies, which I did not re-derive. Their displayed computations are fully checked.
- **Not checked: 0** numbered items. Nothing was skipped, but the depth of reading varies as the table states.

Of the unnumbered blocks, these are fully checked: C1 conventions, C3 graph and duality, the annulus calculation, C5b, |β_cl| ≤ area. The rest are checked with gap.

**Suspected errors:** none of substance.
- Cosmetic constant slips only. p. 64, Lemma C.8: the majorant gives 2cDst, not cDst. p. 75, Lemma C.12: the exit bound drops C₀. Both are absorbed into unnamed constants.
- p. 72, Lemma C.12 statement: "J(f) exists in [0, ∞]" together with "for Lipschitz maps it also equals both iterated limits". Read literally, the iterated limits are claimed for every Lipschitz map, but the proof gives them only through the O(L²c₁^{2α}) error, which is fine.
- I found no sign or normalisation inconsistency. In particular, the 2π, λ and ½ factors are consistent among Def. C.1, the annulus formula, Theorem C.7, Lemma C.10 and (C7).

**Points a referee should press:**
1. **Prop. C.9 (pp. 64–68)** carries the whole identification of J with metric data. It is proved in about 4 pages with three localisation parameters and limits taken in a stated order. The near-sample joint jet comparison (p. 67) needs a full write-out.
2. **Theorem C.13 + Lemma C.14 (pp. 77–80):** the reflection formula depends on gluing estimates that are uniform as A → ∞ and on ultralimit interchanges. This is new mathematics with no literature precedent that I know of.
3. **Everything is stated in an ultralimit along the B-ultrafilter.** (C7) is an ultralimit inequality. How Section H turns it into finite-k statements is outside Section C.
4. **Theorem C.29's hypotheses** must be verified where (C7) is applied (H1, H4): λ log⁺‖T‖ bounded, auxiliary poles in a fixed divisor, λL and λM in a compact subset of (0, ∞).
5. **Hypotheses (1)–(2) of Prop. C.20** and the convexity assumption of C10 must be verified where they are used (E.15 and later sections).

---

## 3. Numerical tests run (`achC_scripts/tests.py`)

- **T1 annulus Riemann sum vs πd²/a:** agreement within 0.1% (λ = 10⁻³).
- **T2:** the CVaR identity matches to 4 decimal places, and the majorisation inequality had 0 violations.
- **T3:** the angular decay constant is c ≈ 0.124 > 0, uniformly for s ≤ 0.2.
- **T4:** the Lemma C.10 integral agrees with the formula up to the computed log-tail.
- **T5:** symmetric comparison (Euclidean, per-hole t_i), 0 violations in 3000 tests.
- **T6:** discrete EVI, 0 violations in 2000 tests.
- **T7:** repeated circle means vs heat flow at nρ²/4 agree to O(ρ²).
- **T9:** hyperbolic ∆cosh(ar)/(a²cosh(ar)) ≤ 2.
- **T10:** the binomial column sums are exact.
- **T11:** the regularised area density converges correctly.
- **T12:** (C3) pointwise, 0 violations.
- **T13:** the integration by parts in C.23 agrees to 8 digits.
- **T14:** the Lemma C.8 majorant is correct.

These tests can only confirm consistency of formulas and normalisations. They cannot verify the existence and limit statements, which are the real content of C.5, C.9, C.13 and C.29.

---

## 4. Plain-language account

**What Section C is about.** Section B built a "distance" between two ways of presenting a vector space by tensors, measured through log-volumes at an archimedean place. Section C asks how such presentations can vary over a Riemann surface, and how much "energy" that variation costs.

The model is classical. For maps from a surface into a curved space there is a theory of harmonic maps and Dirichlet energy, due to Korevaar–Schoen, with heat flow and gradient flows due to Mayer. For maps into a Kähler manifold, the energy splits into a holomorphic and an anti-holomorphic part, and the difference is the integral of the Kähler form, a topological "area" term.

Section C builds an analogue of this theory for the space of presentations, which is a CAT(0) metric space with no smooth structure. The role of "holomorphic disk" is played by a **W disk**: you prescribe presentations on the boundary of a disk and fill it in by evaluating meromorphic sections. The role of the anti-holomorphic energy is played by the **transport energy J**. J is defined very concretely: prescribe a presentation on each boundary circle of a surface with holes, force the Laurent coefficients of meromorphic sections to respect these presentations, and measure how much log-volume is lost (Definition C.1).

**The main steps.**
1. **One annulus.** The volume loss equals exactly π d²/a, the Dirichlet energy of the geodesic joining the two boundary values. This fixes the normalisation, and my numerics reproduce it.
2. **Fill-ins (C3–C4).** The filled-in maps exist, are unique, and the distance between any two of them is subharmonic. That is the "maximum principle" making W disks behave like holomorphic disks.
3. **First variation (C5, the hardest part).** Moving a boundary value changes J by the pairing of its velocity with the inward normal derivative. Growing a hole changes J by half the squared normal speed. This shows that J depends only on the metric and the W disks, not on how they were built from Laurent coefficients.
4. **Closed surfaces (C7–C8).** Puncture the surface with very many tiny holes. The reflection formula says J(f) + J(reversed f) = 2 × Dirichlet energy. So J = Dirichlet energy + a signed, orientation-odd "area" term β, exactly as in the Kähler case. Section C then shows that β can be localised to pieces of the surface.
5. **Heat flow (C10).** It is defined two ways, by L² minimisation and by repeatedly replacing a value with the centre of a small W disk, and the two agree. For symmetric ("homogeneous") fields this yields a simple bound: a field with small energy per unit area is close to its own W interpolation.
6. **Lie group orbits (C11).** On an orbit, the energy density is computable by finite-dimensional linear algebra.
7. **Meromorphic transport (C12, Theorem C.29), the payoff used later.** Take the principal part of a section at one disk and read off its Taylor coefficients at another disk. The extra log-volume this linear map needs ("leak") is bounded by 1/(2πλ) times the transport energy per sheet, uniformly on a finite branched cover. The proof uses a neat trick: multiply by e meromorphic functions to fit e independent copies into one graph, then divide the degree back out.

**How it fits into the larger claim.** Theorem A.1, the adelic product inequality for tensors, is proved entirely in Section A. Section C is independent of it. The two meet only in Section H:
- C.29 bounds the analytic change of log-volume when Hodge data are transported along a curve.
- A.1 / A.12 bound how differently the same tensor can measure at different places.
- Together they let the paper compare Hodge filtrations at two complex embeddings.

So a failure in Section C would not touch A.1, but it would break the Hodge-comparison theorem H.1, and through it whatever the RH preprint takes from this paper.

**How much confidence to place in it.** All the formulas I could test numerically agree: normalisations, signs, constants and inequalities. The overall design is coherent and has the right classical shadows: Korevaar–Schoen, Mayer, the Kähler energy identity, Crandall–Liggett-type convergence of implicit Euler. But the section packs what would normally be a long monograph (a new harmonic-map/heat-flow theory for an oriented energy on a non-smooth CAT(0) space, plus the analytic link to Laurent coefficients) into 44 dense pages.

Several steps say "by comparison" or "as above" where a referee would need pages. The worst are Prop. C.9, Lemma C.14 / Theorem C.13 and the ultralimit passages. I would describe it as plausible and internally consistent but not verified to publication standard. A real check would take expert referees weeks, with attention to the points listed at the end of §2.

---

## What this means

Section C is not part of the proof of Theorem A.1. It is a second, independent analytic pillar of the same paper. I found no error in it, but 21 of 29 items could only be followed with gaps, mostly where they rely on Section B or compress long standard-style arguments.

**What was and wasn't done:**
- **Read:** pp. 1–7 (intro, statement of A.1), pp. 53–99 (all of Section C plus the boundaries), and pp. 130–132 (E.15, for circularity).
- **Run:** 14 numerical consistency tests (script path above).
- **Changed:** only this report file was written. No other files were modified, nothing was sent or published, and no one was contacted.

**Next topic?** One option is to cross-check the B2 leak and volume rules that C.28 and C.29 rely on (the other agent's range). Another is to check how H1/H4 verify the hypotheses of Theorem C.29.
