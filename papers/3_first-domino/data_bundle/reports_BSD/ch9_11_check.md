# Check of Chapters 9 and 11: OpenAI, "On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q" (19 Dec 2026)

**Verdict:** I found no definite error in the algebra I could recompute. Every matrix identity, Schur complement, determinant ratio and normalization constant I re-derived matches the text. The two chapters cannot be verified on their own, though. Almost every analytic step rests on Chapter 8 and on Part I ([36]), and those were outside this check. Read the "checked" marks below as "locally verified, given the cited inputs".

Source: `paper.pdf`, printed pp. 557–615 (Ch. 9) and 731–755 (Ch. 11). I also read p. 756 for the end of the proof of Thm 11.16 and pp. 1–11 for orientation. PDF index = printed page − 1.
Method: I read the full text of both chapters and redid by hand every finite-dimensional computation that can be checked without Chapter 8 or [36].

---

## 1. Statement-by-statement record

Status key: **C** = checked (I followed every step); **G** = checked with gap (exact step named); **N** = not checked (reason given).
For definitions, "C" means internally consistent and consistent with how they are used later.
"Ch8" = Chapter 8 of the same paper; "I.x" / "[36]" = Part I (external input).

### Chapter 9: Recovering degrees by varying the vanishing conditions

| # | Page | What it says (one sentence) | Depends on | Status |
|---|---|---|---|---|
| Def 9.1, (9.1) | 558 | Defines the correction C(q)(x,y)=q(x)q(y)−r⁻¹\|x*Qy\|² and the fixed matrices A=[[1,½],[½,1]], Π=(3I+A⁻¹)⁻¹. | Ch8 two-variable volume (8.0) | **C**: r²D₁₁D₂₂−r\|D₁₂\|² = q(x)q(y)−\|x*Qy\|²/r with D = Gram/r ✓. A⁻¹=[[4/3,−2/3],[−2/3,4/3]], Π=(1/55)[[13,2],[2,13]] ✓. |
| Def 9.2 | 558 | Local data: an independent real parameter θ at each position, local objects/maps, PP (positive primitive) formulas, and intervals [K,T] on a left×right pair. | – | **C** (closure of PP formulas under meet/join/image/preimage is elementary). |
| Def 9.3 | 558–559 | Letters (signed, matched direct sums of pair intervals), words (external products), weights = expected rank / M, and the forms µ, µ̄. | 9.2 | **C** |
| Ex 9.4 | 559 | Two matchings of four positions inside one component. | 9.3 | **C** |
| Def 9.5 | 559 | Visible and outer clear cuts; pressure sup{d(U)+t\|U\|−Σℓⱼ\|U:Aⱼ\|}. | – | **C** (the penalty example (t−ℓ)\|U\| ✓). |
| **Thm 9.6** (Variation theorem), (9.2)–(9.6) | 559–562 | There are local data in a rank ultralimit N for which: vertical (visible) and horizontal rank categories exist with a Hermitian degree chart; the pair form q→r·Π; biquadratic forms eₙ with e = C(q)+o(1) on one pair and q(x)q(y) on distinct pairs; local-formula cuts satisfy dᵢ(U) ≥ ∂ᵢ\|U\| − µ̄(i)\|U\|; and the variational inequality (9.5) holds with e = d₀(E eₘₚ − C(µ̄)); plus the prefix comparison (9.6). | All of §§9.2–9.23; Ch8 (Thm 8.21, Prop 8.47, Lemmas 8.32, 8.36, (8.6), (8.7), (8.10), (8.11), (8.22), (8.48)); I.7.12, I.6.50, I.10.19, (I.5.3) | **G**: the assembly in §§9.18–9.23 is verified (see the rows below). Gaps: (a) everything that rests on Ch8 volume/loss theory and on Part I; (b) the quaternionic determinant convention (see §3, item 1); (c) the ultrafilter/category bookkeeping (§9.11, choices 1–3) was followed but not re-proved. |
| Def 9.7 | 562–563 | Spreading a matrix index into n copies with unit column u=n^{−1/2}·1; the volume is zero off the positive definite cone and locally Lipschitz. | (8.6) | **G**: "in all other cases the volume is zero" (p. 563) relies on monotonicity of volume in the nonnegative order from Ch8. |
| Def 9.8, (9.7) | 563–564 | Section object: anchors, auxiliary spread indices and individual groups, with couplings realized by waves of length w on (w,2w) and amplitude 8×\|entry\|. Its rank is the volume of (9.7). | Ch8 mass formula, Thm 8.21 | **N**: neutrality and the rank formula are entirely Ch8 wave analysis. |
| Def 9.9, (9.8) | 564 | Exit from a group, with lengths lᵢ(r,n)=1+r_an(r−1)/(n·pₛ), pₛ=1+s(r−1). | – | **C**: lᵢ = (p_{s+1/n}/pₛ)^{r_an}+O(n⁻²) ✓. Product → r^{r_an} ✓. lᵢ∈(0,1] for r≤1 ✓. ∂_r[(r−1)/pₛ]=1/pₛ²>0 ✓. |
| Ex 9.10 | 564 | For r_an=1 the product telescopes exactly to r. | 9.9 | **C** |
| Def 9.11 | 564 | Full exits are monomorphisms. | (8.7) | **G**: zero kernel "by (8.7) with zero target" is Ch8. |
| **Lemma 9.12** (Critical lengths), (9.9) | 565–566 | Adjoining a spread index multiplies rank by r^{r_an} and X ↦ X+Xvv*X/r. The exit at the critical pivot is an isomorphism, and normalized kernel ranks → 0 uniformly. | Ch8 §8.7 deletion, Thm 8.21(ii) | **G**: Sherman–Morrison and the pivot ✓. I re-derived block (9.9) entry by entry from the spreading convention (diagonal, the √s·b couplings, (c−1)/√n) ✓. Zero Schur complement −(r−1)/pₛ+(r−1)−s(r−1)²/pₛ=0 ✓. For individuals, lᵢ(r,N) ≤ 1+r_an(c−1)/N = r_an × residual diagonal ✓. Gap: "volume 0 ⇒ kernel rank → 0" and the composition kernel inequality are Ch8. |
| Def 9.13 | 567 | Hidden indices; displayed covariance = displayed block of the inverse. | – | **C** |
| **Lemma 9.14** (Covariance rule) | 567–569 | The normalized rank of a PP cut depends only on the compression of X to the span of the explicit queries, and is locally Lipschitz for X ≥ I. | 9.12 | **G**: realization algebra ✓ (L*L=I+Z₀*Z₀; any X≥I via BB*=I−X⁻¹; third list with hidden block [[I,sU],[sU*,I]], Schur (1−s²)I; the matrix acts by 1+s on (B,B*)*; the result I−2BB*/(1+s) → I−BB*) ✓. Gap: the loss bound needs the exit maps on equation targets to be monomorphisms; this is asserted (p. 567), not re-derived. |
| Def 9.15, (9.10), (9.11) | 569 | Stage with permanent columns P; margin X>(I−PP*)⁻¹; X₋=(X⁻¹+PP*)⁻¹. | 9.14 | **C**: Woodbury ✓. The rank ratio det(I+P*XP)^{r_an} ✓ (using (I−P*X₋P)⁻¹=I+P*XP). The margin ⇔ X₋>I ✓. |
| Def 9.16 | 569 | Templates; normalization; rank nonincreasing in X. | 9.12, 9.14 | **G**: the "external arrow given by a fraction" representation (p. 569) is not checked. |
| Def 9.17, (9.12) | 570 | Link of a query: (Xq)_old=Bx, M_q=r_an·q*Xq. | – | **C** |
| Def 9.18 | 570 | Imposing a query: restrict to the kernels of the query waves and shift slopes by I_q+M_q. | Thm 8.21 | **N**: core/finite-degree property is Ch8. |
| **Lemma 9.19** (Vanishing absolute moment) | 570–571 | Imposing the query costs negligible rank, and ∫\|λ+I_q+M_q\|dσ→0 when the extra columns are orthogonal to Xq. | Prop 8.47, (8.7), (8.10), §8.9 | **G**: new-vertex diagonal (M_q+t)/r_an − q*Xq = t/r_an ✓. Sherman–Morrison change −sD⁻¹[q]D⁻¹/(1+s·q*D⁻¹q) ✓. det ratio (1+s·q*Xq)^{r_an} with derivative M_q·L ✓. Gap: the loss/secant inequalities are Ch8. |
| (9.13) | 572 | Pressure = normalized rank with an extra query of width M_q+t and penalty portions. | Thm 8.21(iv) | **G** (Ch8) |
| **Prop 9.20** (Independence of the query) | 572–573 | Pressure depends only on (old stage, Bx, t, ℓ), is locally Lipschitz, and has degree-2 homogeneity. | 9.14, 9.19, (8.22), I.10.19(i) | **G**: the two-query comparison logic was followed, and the compensation (t+c)\|U\|−c\|U:0\|=t\|U\| ✓. Scaling by translation (2 log r, 1) is consistent with q=∫e^{x/2}γP and ν=∫eˣP (intro). Gap: Thm I.10.19(i). |
| (9.14) | 573 | Variation X(Z)=X(0)+BZB*. | – | **C** |
| Def 9.21, (9.15), (9.16) | 573–574 | Degree hₓ(U) = −lim_{t,s→∞}[tρ(U)−Wₓ(t;(t+s,U))]. | 9.19 | **C**: expanding gives −h(Y)+t\|U:Y\|+s\|Y:U\| ✓. Monotonicity and nonnegativity ✓. |
| **Lemma 9.22** (Penalties and endpoints), (9.17) | 574–575 | Uniqueness of optimizers at differentiability points; the small-penalty formula; endpoint penalties recover the restricted supremum; uniformity by Dini. | supermodularity, Lemma 8.36 | **G**: \|A:U\|=\|A\|−\|U\|+\|U:A\| ✓. Supermodular losses ϕ(U∩A)−ϕ(A)+ϕ(U+B)−ϕ(B) ✓. Distance identities ✓. Gap: the relaxation/convolution clause relies on Lemma 8.36. |
| (9.18) | 577 | limsup of the rank difference quotient ≤ Σ h_{xᵢ}(V). | proved in 9.28 | see 9.28 |
| Def 9.23 | 576 | Split vs. unrestricted selections, and the Gram-matrix completion of cross entries. | – | **C**: the triangular Gram construction H−RGR* ✓. |
| Def 9.24 | 576 | Completed lattice of templates; hₓ is upper semicontinuous and supermodular. | 9.20 | **C**: the submodularity of Fₓ argument was followed. |
| (9.19) | 577 | Enlarged covariance with dN fresh individual queries. | – | **C**: individual Schur complement I/r_an ✓. Link √τ·Bxᵢ ✓. M_q=r_an·D−1 ✓. Parameters scale to (1/τ, A₀/δ) ✓. (1+A₀/N)^{dN} ≤ e^{dA₀} ✓. |
| Def 9.25 | 578 | Accumulated loss L(V). | – | **C** |
| **Lemma 9.26** (Accumulated loss), (9.20)–(9.23) | 578–579 | L(V)/δ → −Σ h_{xᵢ}(U). | 9.20, 9.24 | **C**: (9.21) scaling ✓. (9.22) submodularity with F(C)=0 ✓. Join rank m+Lv−(v−b), kernel (L−1)v+b ✓. (9.23) with the u-Lipschitz bound ✓. Increment bounds gᵢ−ζ and gᵢ+(L−1)ζ ✓. The infinite case ✓. |
| **Ex 9.27**, (9.24) | 580 | Installation of auxiliary indices in "written units". | – | **C**: recomputed via Σ+ΣE(cI−E*ΣE)⁻¹E*Σ with E*ΣE=cI−S. This gives exactly (9.24), including the −cI+c²S⁻¹ corner ✓. Written↔actual conversion (factor 2/√c, floor cI/4) ✓. |
| (9.25)–(9.27) | 580 | Covariance before and after installing the d cancelling indices; the old–individual cross block vanishes. | 9.27 | **C**: all nine blocks of (9.27) recomputed ✓. At r=1−ε the principal block equals (9.19) ✓. The residual (9.26) ✓. Individual residual after installation εI ✓. |
| (9.28)–(9.30) | 581–582 | T±(V), P(V), f(V); the nesting T⁺⊆P; and E\|T⁺\|/D⁺ = ρ(V;(δ/r)YY*)+o. | 9.12, 9.14 | **G**: B⁺/B⁻=(r/c)^{r_an·d}, D±, pivot p=rε/(r+ε), D⁻\|W_R\|/D⁺=((r+ε)/r)^{r_an·d}=1+O(ε) ✓. Exit lengths dominate the critical ones ((p−1)/pₛ ≤ p−1) ✓. Gap in (9.30): "the exit of the individuals is the identity ⊗ an exit on an independent section" is asserted via Lemma 9.14 realization. |
| **Prop 9.28** (Derivative and equality for kernels), (9.31) | 582–584 | (9.18) holds; all hₓ are finite; equality holds for K=V∩ker L, so x↦hₓ(K) is Hermitian. | 9.26, (9.29), (9.30) | **G**: the O(δ³) error from δ/(1−ε) ✓. T=C*P₀(I+P₀*XP₀)⁻¹P₀*C, ‖T‖=O(δ) ✓. H−H(H+εI)⁻¹H=εH(H+εI)⁻¹⪯εI ✓. Pivot bounds M₀+O(δ) vs. exit length 1+2r_an·M₀/N ✓. Positive cone → Hermitian form ✓. Gap: as for (9.30). |
| (9.32), (9.33) | 584–585 | Installation X′=X+XRS⁻¹R*X, B′=(I+XRS⁻¹R*)B; derivative of an image ∂⁺ρ(U)=−bₓρ(U)−e·h′ₓ(K). | 9.28 | **C**: d(S⁻¹), dX′=B′ZB′* ✓. ∂log det S = −r_an·x*B*RS⁻¹R*Bx ✓ (in the Moore/real-trace convention; see §3, item 1). |
| Def 9.29 | 584 | Projected template U=L(C). | – | **C** |
| **Prop 9.30** (Quadratic recovery), (9.34)–(9.38) | 585–588 | A cut whose degrees are finite on a basis has a Hermitian quadratic degree, approximated by projected templates with converging derivative forms. | 9.26, 9.28, (9.33) | **G**: F=(B;(c/√δ)I;0) reproduces X₁(zI) with z=δ/r ✓. (9.35) both lines ✓. Segment length δ(1−1/M₀)+O(δ²) ✓. (9.38) ✓. The restoring factorization [[I,0],[R₀,I]]·diag(G−z*BB*, H−R₀GR₀*)·[[I,R₀*],[0,I]] ✓. The trace-to-every-direction argument ✓. Gap: the distance control (9.36) rests on several rank-contraction claims that were only sketched. |
| **Lemma 9.31** (Representatives of projected templates), (9.39)–(9.42) | 589–590 | Rational core representatives whose shifted degrees have liminf ≥ ∂⁺ρ(U). | 9.19, (I.5.3), I.10.19(i) | **G**: M′_q−M_q=bₓ from (9.32) ✓. The I_q terms cancel in (9.42) by rank additivity ✓. Gap: (I.5.3) and the inner-limit comparison are external. |
| (9.43), (9.44) | 591, 593 | Quadrature weights; shift I_q+r_an·b\|xᵢ\|². | – | **C**: block matrix for the v/h anchors has a zero cross block, as later used ✓. |
| Def 9.32, Ex 9.33 | 592 | Vertical objects and arrows; the identity graph as the preimage of K under subtraction. | – | **C** |
| Def 9.34 | 593–594 | Vertical regularity; matrix degree; closed chart. | 9.30, Lemma 8.32 | **G** (Lemma 8.32 for the isometry claim) |
| **Prop 9.35** (Vertical stability) | 594–595 | Pressure multiplies by the spectator rank on a product. | (8.11), Lemma 8.36, 9.30 | **G**: the derivative inequalities g₁′ ≤ r₁g′, g₂′ ≥ r₂g′ and the two-sided integration were followed. \|V:A\|=\|D:A\|+\|(V/D):((A+D)/D)\| ✓. Gap: (8.11) and Lemma 8.36. |
| (9.45)–(9.48) | 597–599 | dist(P, visible) ≤ Δ(P,C₀)+Δ(Q,C₀), via the auxiliary cut Z_l. | 9.22 | **G**: (9.46) small-penalty difference → \|Q∩C₀\| ✓. Δ_l → Δ(Q,C₀) ✓. Gap: the interchange of limits in (9.48) uses uniformity of Lemma 9.22, which is asserted. |
| **Lemma 9.36** (Returning to the original parameter) | 600 | Translation by Z*>0 is realized by installing and then exiting temporary columns, landing in the original visible lattice. | 9.12, (9.32) | **C**: R=U·diag(√(zᵢ/(1+czᵢ))), S=I−cR*R=diag(1/(1+czᵢ)), RS⁻¹R*=Z* ✓. B′=B, since R* kills the old rows ✓. |
| (9.49) | 600–601 | Two anchors per position: E₀*XE₀=10I, E₀*XP=I, S=I+P*XP=3I+diag θ+Z. | – | **C**: X=[[10,2],[2,4(S−I)]] ✓. The margin matrix [[9,2],[2,4(S−I)−4/3]] is positive for \|θ\|≤¼ (det ≈ 47) ✓. P*B=1 ✓. |
| Def 9.37, (9.50) | 601 | Active/passive vertices; D₀=(4I−A)⁻¹, D_pair=[[4I,I],[I,D₀]]. | – | **C**: Schur complement 4I−D₀⁻¹=A ✓. 4I−A has eigenvalues 5/2, 7/2 ✓. The 14I compensation (E₀*XE₀=10) ✓. |
| Def 9.38, (9.51), (9.52) | 602–603 | Interval [K,T] of a matching; m_k=ρ(T)−ρ(K); ∂⁺ₓm_k=−hₓ(K); m_k is C¹. | 9.28 | **G**: the C¹ argument (trace continuous, values lower semicontinuous ⇒ continuous) ✓. Box multiplicativity accepted. |
| (9.53), (9.54) | 603–604 | Capacity bound H ≤ σ·η^{2k·r_an}·det(S)^{r_an}·V*; slopes lie in [0, r_an\|x\|²]. | (9.11), (8.7) | **C**: change matrix [I;x*]S⁻¹[I,x] (from E₀*XP=I, P*Xq=x) ✓. Vanishing for t ≤ −r_an\|x\|² since S⪰I ✓. E₀*B=0 ✓. |
| (9.55)–(9.58) | 605–606 | The zero-pivot width t=−r_an·x*(S+A⁻¹)⁻¹x; the matrix D* without P; ranks (r_an!)⁴det(D_sub)^{r_an}; m₁=σ{c₀·det(S+A⁻¹)^{r_an}+o(1)}. | (8.48) | **C**: identity S⁻¹−S⁻¹(A+S⁻¹)⁻¹S⁻¹=(S+A⁻¹)⁻¹ ✓. Covariance without P: P-pairing I−S⁻¹ and cross S⁻¹ ✓ ⇒ D* entries ✓. Eliminating S⁻¹ gives D_pair ✓. Pivot ≤1 ✓. det D₀·det(A+S⁻¹) and det S·det(A+S⁻¹)=det A·det(S+A⁻¹) ✓. |
| (9.59)–(9.61) | 606–607 | m₁(Z)/m₁(0) → det(I+ΠZ)^{r_an}; the mean form q → r_an·Π; variance o(1)\|x\|⁴; ∂_y∂ₓm₁/m₁ = C(q)+o(1). | (9.58) | **C**: log-derivative r_an·x*(Π⁻¹+Z)⁻¹x ✓. Second derivative −r_an\|x*Πy\|² ✓. Hence C(q) with Q=r_an·Π ✓. E\|λ−c\|=2E(λ−c)₊−(q−c) ✓. Var ≤ r_an·E\|λ−c\| since 0≤λ,c≤r_an ✓. r_an·Π=(r_an/55)[[13,2],[2,13]] ✓. |
| (9.62), (9.63) | 608 | m*(Z)=d₀Σ_α w_α·m_mp(D_αZD_α*)/m_mp(0); ∂ₓm*(0)=d₀µ̄(x); hₓ(T)=0, hₓ(K)=−∂ₓm*. | 9.38 | **C** (incl. (\|xᵢ\|²+\|xⱼ\|²)² ≤ 2(\|xᵢ\|⁴+\|xⱼ\|⁴)) |
| Def 9.39, (9.64) | 610 | Averaged second variation H_λ(f)=∫∂_y∂ₓf·ψ_λ. | – | **C** |
| **Prop 9.40** (Averaged variation), (9.65)–(9.75) | 610–614 | (9.5) holds with e replaced by H_λ(m*)−m*(0)C(µ̄). | 9.30, 9.36, (9.18), Rademacher | **G**: vector field (9.70) recomputed: 𝒯_y=T_y+D_y with D_y=(r⁻¹y(y*Gx), r⁻¹\|y*Gx\|²) ✓. (9.71) link stays Bₓx and M₁ grows by u·r_an\|y*v′\|² ✓. (9.72) by modularity ✓. (9.75) Φ_Z=(t−g)m*+∂ₓm* ✓; initial pressure 0 needs t−g−L<−r_an\|x\|², true as g≥0 ✓. The final sum gives H_λ−m*(0)[g(x)g(y)−r⁻¹\|y*Gx\|²]=H_λ−m*(0)C(g) ✓. Gap: measurable-selection-free averaging and the R-after-λ order were followed only in outline. |
| §9.23, (9.76) | 614–615 | H_λ(m_k)/m_k(0) is bounded; limits e_k exist along one subsequence; Theorem 9.6 is completed. | 9.40, 9.38 | **C**: the boundedness argument (F≤0 everywhere, F(eᵢ,eⱼ)=0, trace-zero nonpositive ⇒ 0, twice) ✓. The admissibility L>2r_an\|x\|² for concentration at (x,L/2) ✓. |

Chapter 9: **40 numbered statements**: **C = 22**, **G = 16**, **N = 2**.
- C: 9.1, 9.2, 9.3, 9.4, 9.5, 9.9, 9.10, 9.13, 9.15, 9.17, 9.21, 9.23, 9.24, 9.25, 9.26, 9.27, 9.29, 9.32, 9.33, 9.36, 9.37, 9.39
- G: 9.6, 9.7, 9.11, 9.12, 9.14, 9.16, 9.19, 9.20, 9.22, 9.28, 9.30, 9.31, 9.34, 9.35, 9.38, 9.40
- N: 9.8, 9.18

The unnumbered equation blocks are recorded in the table above.

### Chapter 11: Translation of vanishing conditions on the elliptic curve

| # | Page | What it says | Depends on | Status |
|---|---|---|---|---|
| Def 11.1 | 731 | Profiles on Z=R×G; mass µ, comass ν; right translation P_y(z)=P(zy⁻¹). | – | **C**: µ(P_y)=µ(P), ν(P_y)=R(y)ν(P) (needs R multiplicative and dκ right-invariant; Haar on a compact G is bi-invariant) ✓. |
| Def 11.2 | 732 | Test profile and generic quotient S(w;P) with rank measure ρP·dκ. | [36] Thm 10.19(iii) | **C** (definition; identification with [36] regular profiles is cited) |
| Def 11.3 | 732 | Grade = kernel S(w;Q)→S(w;P), with rank measure ρ(Q−P)dκ. | – | **C** |
| (11.1), Def 11.4, 11.5, 11.6 | 732 | Sums ⊕Cᵢ⊗Sᵢ(w+bᵢ); stable cuts; compatibility with reduction; rational/visible/clear cuts. | – | **C** |
| Def 11.7 | 732–733 | Germs, core families, core cuts, codes; translation acts isometrically. | [36] §10.1, Thm 10.19(i), Cor 10.20 | **N**: wholly [36]. |
| Ex 11.8 | 733 | Translating a box vanishing condition multiplies the degree by eᵘ and keeps codimension ρ·min(w, h\|I\|). | [36] Thm 10.19(i) | **G** (citation) |
| Def 11.9 | 733 | Thin profiles. | – | **C** |
| Def 11.10 | 733 | Sections Γ_w(A) of a code; rank ρH(A,w); \|Γ∩K_w(P)\|=ρH(A,w−µ(P)). | [36] Thm 10.19(ii), (10.12) | **N**: existence and the rank formula are [36]. |
| Def 11.11 | 734 | Elliptic family on the division tower; base. | – | **C** |
| Def 11.12 (+ affine-degree claim) | 734 | Pencil modules; rank is constant and degree affine in the width matrix. | [36] Thm 8.7, Prop 8.13 | **G**: the "constant rank, affine degree" argument was followed (bounded above ⇒ nonnegative increment ⇒ constant). Uses [36] Thm 8.7. |
| Def 11.13, 11.14 | 734–735 | Recovery (uniform integrability plus degree convergence); code intervals and relations; asymptotic clarity. | [36] §5.9 | **C** |
| Def 11.15 | 735 | Translation data for one mark: intervals I_t, a common shift c, translates semistable of slope tR(z), reference families at widths 0 and 4. | – | **C**: consistent with the use of widths 0 and 4 in (11.23). |
| **Thm 11.16** (Extension on restrictions), (11.2) | 735–736 (proof to 756) | The data of Def 11.15 yield replacement restriction families whose slots are values of an elliptic family on a "vertical mark". On each positive-rank grade, squared norm = ∫R dσ/∫dσ and pairing with reference y = ∫p_y dσ/∫dσ. The family is a common neutral rank-one twist of the old slots, compatible with reduction, and transfer does not lower degrees of stable cuts. | §§11.2–11.9; [36] Thm 5.62, Lemma 6.55, Lemma 5.24, Thm 8.7, Prop 10.14, Thm 10.19, Lemma 10.21, Cor 10.20, eqs (5.3), (5.5), (5.7), (5.8), (5.22), (6.1), (6.3), (6.4), (9.2), (9.33), (10.12), (10.16), §§5.3, 6.5, 9.8, 9.9 | **G**: all finite computations verified (rows below). The proof is a chain of [36] inputs, none of which I could verify. |
| Ex 11.17 | 736 | On a band h·1_{(u,v)×G} the degree grows by ρh(eᵛ−eᵘ) per unit elliptic width; squared norm (eᵛ−eᵘ)/(v−u). | 11.16, [36] (9.33) | **C** |
| Def 11.18 | 736 | Alignment: four marks 1,i,j,ij with the standard left-linear Hermitian Gram form. | – | **C** (matches Thm 12.1's form Σu_α·v̄_α and coordinates sⱼ=Re(s·ēⱼ)) |
| Def 11.19 | 738 | Mesh of a labeled chain; nested refinements exist. | [36] Thm 10.19(iii) | **C**: max/min of lower semicontinuous functions are lower semicontinuous; the insertion scheme gives increments of thickness ≤ grid spacing ✓. |
| Def 11.20, (11.3) | 738–739 | Frequency moment M(L)=∫R dσ_L; the gain under the radix pᵗ is t·M(L). | [36] (6.1), §6.1, Lemmas 5.24, 6.55 | **G**: (t−h·log p/n)₊R₋ ≤ g ≤ (t+h·log p/n)R₊ ⇒ tR₋≤g≤tR₊ ✓. Sharpness invariances are [36]. |
| Def 11.21 | 739 | Grade of a cut along a filtration; grading can only increase degree. | [36] Lemma 5.4 | **C** |
| **Lemma 11.22** (Degree along refining filtrations), (11.4), (11.5) | 740–741 | If the grades of X approach Y(z_D)⊗D, then d(X) ≤ h·d(S)+∫d_C(Y(z))dω. | [36] §5.3 (tilted tensor compatibility), (5.22) | **G**: (11.5) ✓. Tilt adds n(\|B∩Y\|−\|B:Y\|)=n(h−Δ(B,Y)) ✓. Summation by parts with partial sums ≤0 ✓. The final inequality after cancelling nh\|D\| ✓. Gaps: (5.22) and tilted tensor compatibility. |
| Def 11.23, (11.6)–(11.9) | 741–743 | Cut Ŷ induced by a code on a slot; rank \|Y\|\|S\|; grade approximation (11.7); degree d(Ŷ)=\|Y\|d(S)+d(Y)M(S). | [36] (10.12), (10.16), (5.3), (5.7) | **G**: (11.6) limit ρµ\|Y\| ✓. Upper bound via Lemma 11.22 with d(Y_z)=R(z)d(Y) ✓. (11.9) dominated convergence (majorant O(1+\|λ\|) at and below the mass) ✓. The lower-bound chain d₀+limsup g_W ≤ … ≤ d₀ ✓. |
| (11.10)–(11.12) | 743–745 | On a rational stable cut L: \|X\|=\|Y\|\|L\| and d(X)=\|Y\|d(L)+d(Y)M(L), via a crossing to a thin band at a large prime. | Lemma I.6.55, [36] (5.8), (10.12) | **G**: coefficient in (11.11): R₊t/(δD)=(R₊/R₋)(1+1/(δp))/(1−δ) ≤ e^δ(…) ✓. Lower depth on the high band: (t−δhP)·pR₋=hPR₋≥D ✓. Two-sided bound \|A\|−(c−1)(\|S\|−\|A\|) ✓. Gaps: (5.8) excess bound; Lemma I.6.55. |
| Def 11.24, (11.13)–(11.17) | 745–748 | New restriction sequences T*=Γ_W(A)/Γ_W(B), S*=Â/B̂ with W=b+w; rank/degree (11.15); identification J₀⊗S(w); two-prime rule; one-period evaluation. | [36] (5.7), §6.5, Thm 5.62 | **G**: (11.15) ✓. N(A,W) ≤ N(B,W)+N(A/B,W) ✓. (−λ−b−w)₊ ≤ \|λ+b\| for w≥0 ✓. (11.17) ⇒ \|T*\|→ρw ✓. Two-prime codimension ρ\|A\|(w−W+b)=0 ✓. One-period bound w\|A\|−H(A,W)+H(A,b)=N(A,b)−N(A,W) ≤ N(A,b) ✓. |
| (11.18), (11.19), §11.7 | 748–750 | No loss of degree in the limit: the negative tail by the progression of widths, the positive tail e_B=0 by kernel-cost comparison. | [36] (5.5), (10.12), Prop 10.14, Thm 10.19(iii), Thm 5.62, Lemma 6.55 | **G**: codimension ρ(N(A,W−m)−N(A,W)) ✓. Telescoping ✓. (−Q₀)₊ ≤ D·Σ1{Qⱼ<0} ✓. Gap: "e_B independent of w" and the forget-phases comparison rely on [36] Prop 10.14 / Thm 10.19(iii). |
| Transfer of stable cuts | 751 | The transfer does not decrease degree. | (11.10), (11.3), (11.13) | **C**: supermodularity d(X+B̂)−d(B̂) ≥ d(X)−d(B̂∩C⊗L) and the expression → d(L) ✓. |
| §11.8, (11.20)–(11.22) | 751–754 | Recovery of graphs under composition and strictness; the common shift via J of [36] Lemma 10.21; elliptic families on slots and grades. | [36] Lemma 10.21, Thm 8.7, Thm 10.19(i) | **G**: composition-recovery degree count ✓. b=c−t ✓. b+w ≥ c+M−n once n ≥ t−w ✓. (11.21)=d(S(w+t)) ✓. Gap: Lemma 10.21. |
| (11.23)–(11.25) and p. 756 | 754–756 | The pairing a on a slot equals p̄ = mean of p_y, via the kernel line −2(x+y)² cut out by two pencils (widths 0 and 4). | Lemma 11.22, (11.8) | **C**: 4x²+4y²=2(x+y)²+2(x−y)² ✓. Koszul kernel −2(x+y)² ✓. (11.24): the twist cancels using d(S(w+c))−d(S(w))=cM and ∫R dσ=M ✓. Limits give −4r·r_y·a ≤ −4r·r_y·p̄ ✓. Swapping the pencils reverses it ✓. |

Chapter 11: **24 numbered statements** (Defs 11.1–11.15 and 11.18–11.24, Ex 11.8, Ex 11.17, Thm 11.16, Lemma 11.22): **C = 15**, **G = 7**, **N = 2**.
- C: 11.1, 11.2, 11.3, 11.4, 11.5, 11.6, 11.9, 11.11, 11.13, 11.14, 11.15, 11.17, 11.18, 11.19, 11.21
- G: 11.8, 11.12, 11.16, 11.20, 11.22, 11.23, 11.24
- N: 11.7, 11.10

---

## 2. External inputs used in this range

- **Chapter 8 (same paper, outside this range):** Thm 8.21(ii)–(iv), Prop 8.47, Lemma 8.32, Lemma 8.36, (8.1), (8.6), (8.7), (8.10), (8.11), (8.22), (8.48), §§8.1–8.3, 8.6–8.7, 8.9. These carry the whole volume/rank/loss machinery.
- **Part I [36]:** Lemma I.7.12, Thm I.6.50, Thm I.8.7, Thm I.9.1, Thm I.10.19(i)–(iii), Cor 10.20, Lemma 10.21, Prop 10.14, Thm 5.62, Lemma 5.4, Lemma 5.24, Lemma 6.55, Prop 8.13, Prop 9.40, Lemma 9.35, Lemma 9.42, Prop 9.43, Thm 6.66; equations (I.5.3), (5.3), (5.5), (5.7), (5.8), (5.22), (6.1), (6.3), (6.4), (9.2), (9.33), (10.12), (10.16); §§5.2, 5.3, 5.9, 6.1, 6.5, 8.1, 9.8, 9.9, 10.1, 10.2.
- **[34] (referenced in the intro only):** simultaneous interpolation and packing. These are not used directly in Chapters 9 and 11.
- **Standard results:** Sherman–Morrison/Woodbury, Schur complements, Rademacher, Dini, dominated and monotone convergence, ultrafilters (countable incompleteness).

## 3. Suspected errors and places needing attention

There are no definite errors. Every computation I could carry out came out right, including ones where a quick reading suggests otherwise. For example, (9.24) looks like it should have corner cI−S+c²S⁻¹, but it is correctly −cI+c²S⁻¹.

Points that need confirmation outside this range:

1. **Quaternionic determinant convention (pp. 565, 569, 585, 604–607).** Chapter 9 uses det(·)^{r_an} as a rank ratio for quaternionic Hermitian matrices (S, I+ΠZ, D_sub) and ∂log det = (real) trace in (9.33) and (9.61).
   - This is consistent only if "det" is the Moore/real-trace normalized determinant (equivalently the square root of the 2n×2n complex determinant).
   - With the complex determinant, every exponent r_an would effectively double, and the limit q→r_an·Π would become 2r_an·Π.
   - The convention is not stated in Chapter 9. It must be fixed in Chapter 8: (8.6) and (8.48) are written with det but do not say which. *Action: check Chapter 8's definition of volume for quaternionic matrices.* If it is the complex determinant, the constant in Theorem 9.6 (q→r_an·Π) and the "two units per direction" normalization would need re-examination.
2. **Restriction of scalars remark (p. 562).** The identity \|x*Qy\|² = \|pr_C(x*Qy)\|² + \|pr_C((xj)*Qy)\|² is correct. It is tied to the same convention question as item 1.
3. **Lemma 9.14 loss bound (p. 567).** "The maps on the objects in which the equations take values are also monomorphisms." This is needed for "codimension ≤ sum of codimensions" and is asserted without a separate argument.
4. **(9.30) (p. 582).** The decoupling "exit of the individuals is the identity on the old output tensored with an exit on an independent section" uses Lemma 9.14 to realize two blocks separately. This is plausible but compressed.
5. **§11.7 (p. 749).** "This loss is independent of w" is justified in one sentence (quantile shift bound). It follows from the bounded-shift quantile estimate, but the uniformity in the ultrafilter is only sketched.
6. **Not an error, a stated limitation (Thm 11.16):** the proof is an assembly of [36] results. In particular the kernel theorem [36, Thm 10.19] carries the identification of test profiles, sections and translation. None of these were checked.

## 4. Main output of the range and its role

- **Chapter 9: Theorem 9.6 (Variation theorem).** It builds one rank-ultralimit category in which a word of matched pairs of sampled positions carries two compatible degree systems: vertical (visible) and horizontal. It also gives a variational inequality (9.5) whose second-order term is
  e = d₀(E eₘₚ − C(µ̄)), with eₙ = q(x)q(y) across distinct pairs and C(q)=q(x)q(y)−r_an⁻¹\|x*Qy\|² within a pair, where q → r_an·Π.
  **Role:** this is Part II's tool for measuring *inner products* of translation directions from loss of rank under coupled vanishing conditions. The −r_an⁻¹\|x*Qy\|² term is where the analytic rank r_an enters the geometry. Chapter 10 feeds these forms into random Gram matrices (rank ≤ 4r_an, second-moment Lemma 10.80) to produce 4r_an independent directions (Theorem 10.14). The prefix comparison (9.6) lets Chapter 10 recognize that the optimizing subobjects are visible.
- **Chapter 11: Theorem 11.16 (Extension on restrictions).** Given a mark on E with a prescribed translation law, it builds new restriction families whose slots are values of an elliptic family. On every grade, the squared norm of the "vertical mark" is the average frequency and its pairings with four reference marks are the average quaternion coordinates of √R·γ.
  **Role:** with Theorem 12.1 (alignment) this turns the abstract directions of Chapter 10 into translations of vanishing conditions on the actual curve, compatible with Frobenius phases. Chapters 13–15 then use these to translate, find returns at a prime, and recognize rational points.

---

## 5. Plain-language account (for a reader with a first course in algebraic geometry)

**The picture from geometry.** On a smooth projective surface S, take two curves C₁ and C₂ that meet transversally. Look at sections of a high power of an ample line bundle. Requiring a section to have prescribed restrictions to both curves costs exactly C₁·C₂ linear conditions: one per intersection point, where the two restrictions must agree. So an intersection number can be read off from a *dimension count*.

The paper's arithmetic analogue replaces "sections" by lattices with metrics (arithmetic bundles). It replaces "dimension" by a normalized *rank* in a limiting category, and "how much the dimension drops" by *degree* (arithmetic height). The rank is computed by a "volume" formula from Chapter 8, essentially det(matrix)^{r_an}, where r_an is the analytic rank of E.

**What Chapter 9 does.** Chapter 8 can compute the rank of a space of simultaneous sections. Chapter 9 wants something finer: the *degree of one fixed subspace* in every direction at once, as a single quadratic form. Maximizing separately in each direction could pick a different subspace each time, which would be useless. The strategy is like computing a gradient by perturbing parameters.

1. **Add auxiliary coordinates you can remove for free (§§9.2–9.3).** Extra "spread" indices are adjoined and later removed by quotient maps ("exits") whose lengths are tuned (formula (9.8)) so that removal loses essentially no rank. In linear-algebra terms, a Schur complement pivot is driven exactly to zero (Lemma 9.12). This lets the authors change a *covariance matrix* X while keeping the equations that define a subspace fixed. Lemma 9.14 shows the rank of any such subspace depends only on X, and only through its compression to the relevant directions.
2. **Degree = derivative of rank (§§9.4–9.10).** Moving X in direction BZB* changes ranks, and the one-sided derivative of the rank bounds the degree ((9.18)). The degree is defined via a "pressure", a Legendre-type supremum of degree + t·rank − penalties. For kernels of the auxiliary exits the bound is an equality (Prop 9.28), so the degree is a *Hermitian quadratic form* in the probe direction. Every cut of finite degree is then approximated by such kernels and images (Prop 9.30). This is the arithmetic version of "intersection numbers form a quadratic form".
3. **Two realizations that must agree (§§9.11–9.14).** The same degree is realized with the query placed on two disjoint sets of auxiliary anchors ("v" and "h"). Their optimizers agree up to distance from the "visible" subspaces ((9.6)). This lets Chapter 10 recognize the optimizing subspaces as honest objects.
4. **The explicit pair interval (§§9.16–9.18).** For one left/right pair of sampled positions the authors build an interval whose rank behaves like det(S+A⁻¹)^{r_an} with S=3I+diag(θ)+Z. All the matrix algebra checks out exactly.
   - Differentiating log det once gives the mean slope q(x)=r_an·x*Πx, with Π=(3I+A⁻¹)⁻¹=(1/55)[[13,2],[2,13]].
   - Differentiating twice gives the correction C(q)(x,y)=q(x)q(y)−\|x*Qy\|²/r_an.
   - The slopes concentrate on [0, r_an\|x\|²] with vanishing variance.
5. **Averaging and the variational inequality (§§9.19–9.23).** Probes on many matched pairs are combined. Distributional second derivatives are averaged near zero. A rank-increment construction along a path of penalty targets then proves (9.5): along any such path, there are random subspaces whose expected degree gain is at least the "second variation" e, which contains r_an through the correction term. This is the input Chapter 10 turns into a random Gram matrix of rank 4r_an.

**What Chapter 11 does.** Part I gives "restriction" objects S(w;P). They are arithmetic analogues of restricting sections to thin pieces of C×C near graphs of Frobenius, indexed by a frequency e^x and a quaternionic phase γ (for a prime p the phase records a_p/(2√p)). Chapter 11 asks: can we attach to these restrictions an *elliptic family*, that is, a functor from line bundles on E to arithmetic bundles? Raising the degree of the line bundle by t should raise the slope by t times the squared length of a "mark", and the pairings of that mark with four reference marks should be the four real coordinates of √(frequency)·phase.

The proof (Theorem 11.16) runs as follows.
1. A code Y (a translatable subspace) induces a cut Ŷ on every slot by evaluating its sections at large width and pulling back. Its degree is exactly \|Y\|·deg(slot) + deg(Y)·(frequency moment) ((11.8)). The upper bound comes from fine filtrations (Lemma 11.22); the lower bound from evaluating sections.
2. The same formula holds on any stable subobject ((11.10)). The proof crosses to a thin band at a huge prime, where the intersection can be computed directly.
3. Quotients of code intervals A/B give new restriction families that agree with the old ones up to a neutral rank-one twist J₀ ((11.16)). Chapter 11 shows no degree is lost in the limit (§11.7) and builds the line-bundle functor through pencils (Koszul sequences) (§11.8).
4. Finally the pairing with each reference mark is read off from the degree of the line −2(x+y)². That line is the kernel of a composite of two pencils, along x+y and along x−y, and comparing it with x−y fixes the sign ((11.23)–(11.25), p. 756).

**Bottom line.** Chapter 9 makes "intersection numbers as quadratic forms in the order of vanishing" rigorous in the arithmetic limit category, with r_an appearing in the cross term. Chapter 11 makes "translate a vanishing condition along the elliptic curve" rigorous on restrictions, with Frobenius phases giving the coordinates. Both chapters are internally consistent wherever I could compute. Their validity, however, rests on Chapter 8 and on the companion paper [36], which this check did not cover.

---

**Count:** 64 numbered statements (Ch. 9: 40, Ch. 11: 24). Checked 37, checked with gap 23, not checked 4 (9.8, 9.18, 11.7, 11.10).
**Suspected errors:** none definite. One normalization to confirm against Chapter 8: the quaternionic determinant convention behind det(·)^{r_an} and ∂log det = Re tr (pp. 565, 569, 585, 604–607). Compressed steps are listed in §3 (pp. 567, 582, 749).
