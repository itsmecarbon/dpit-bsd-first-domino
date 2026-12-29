# Check of Chapter 3, §3.2 to end (printed pp. 24–117)

**Verdict:** I found no arithmetic, index, sign or normalization error in the steps that can be checked inside this range. The range is not self-contained, though. Its main theorems (3.34, 3.40, 3.43, 3.50, 3.65, 3.75, 3.80, 3.82, 3.85) explicitly transfer or extend the "restriction calculus", "tape/packing", "mesh" and "family/weak curve" machinery of [34]. [34] is an unrefereed OpenAI companion preprint, *Finiteness of Tate–Shafarevich groups of abelian varieties over number fields* (Dec 2026). The range also uses [36, Thm 3.5] (OpenAI, *RH for elliptic curves over Q*). These results are correct only if those preprints are correct, and that cannot be checked from this PDF.

Source: `paper.pdf` (OpenAI, 19 Dec 2026, 896 pp.). I read the text with pymupdf. Printed page = PDF index + 1. I rendered pages 35, 36 and 114 as images to recover superscripts and overlines that the text extraction loses. The main finding there is that **Q(t) = exp(ℓ^t)**, not exp(ℓt); with that reading the scale table is consistent.

Status legend:
- **checked:** I followed every step.
- **checked with gap:** the step and page are named.
- **not checked:** the reason is given.

For definitions, "checked" means internally consistent and well-defined given what precedes them.

---

## A. Statement-by-statement record

### §3.2 Evaluating sections on a translated torsion grid (pp. 24–30)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Ex 3.3 (p24) | Taking auxiliary b of order the product of two primes coprime to jd·ord(t) makes jd(b+da) have order divisible by both primes (a = 0, t). | — | **checked** (per-primary-component argument). |
| Def 3.4 (p25) | U_a: the jets of order < j of s/H at the d² grid points g+a give N = jd² coordinates. It is an isomorphism. | theorem of the square; Riemann–Roch | **checked**. Divisor sum: j·Σ(g+a) − (zeros of H) = jd²a + jdb = jd(b+da), matching "up to sign jd(b+da)". deg L = jd² ✓. |
| Def 3.5 (p25) | Transfer C(t) = U_t U_0⁻¹; a Toeplitz version in the formal translation parameter. | 3.4 | **checked** (regular at u = 0 since H ≠ 0 on the translated grid). |
| Def 3.6 (p25) | Trivialization P(p,dz) = P(dp,z) = 1 for p ∈ E[d]; this defines χ_p. | [32] cube | **checked**. |
| Thm 3.7 (pp25–30) | (i) S, S⁻¹ have denominators dividing d^{2j}B^{j+k} and archimedean norms ≤ e^{O(h)}; multivariable version. (ii) Bound for a section at any point from unit jets. (iii) At ∞, S = S₀ + (rank ≤ εn) + (norm ≤ e^{−τ}) with block-diagonal S₀, blocks of diameter O(ε⁻¹√((τ+h)/N)). (iv) Fourier eigenvalues R_b(p,dt) = σ(p+b+dt)σ(b)/(σ(p+b)σ(b+dt)). | [32], [34 §2.2] canonical metric, [5] Tate Nullstellensatz, [34 §25.3] reproducing kernel | **checked with gap.** Checked in full: (iv), its consequences (1) to (3) (pole counts 2 and deg A+1), the finite-place residue estimate in (ii) (p28: ρ^{−(j−1)}ρ^j r⁻¹(ρ\|d\|)^{−j} → \|d\|^{−2j}), the archimedean residue bounds in (ii), the multivariable denominator d^{2m}B^{\|α\|+2m}, the ≤ 2^{k+m} count, r = C₁√((τ+h)/N) ≥ matching distance (uses h ≥ j log 2), the 4·ε/8 rank bookkeeping, and the triangular inverse series (≤ 2^i compositions). **Gaps:** (i) the deduction "divide by target frame + Cauchy" (p28) is sketched, and B is only "sufficiently divisible". (iii) the Gaussian bound for the jet coefficients of the reproducing kernel (p29) is taken from [34 §25.3] without proof. Also unstated: j must not be divisible by the full 5- or 7-power of ord(b). This holds trivially, since those powers exceed D∗⁴ (p35). |
| §3.2.6 conventions (p30) | Common dyadic block size at all embeddings; the formal transfer stays lower triangular. | 3.7 | **checked** (a dyadic side ≥ 1/d is a multiple of 1/d because d is dyadic). |

### §3.3 A common field for the division points (pp. 30–50)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 3.8 (p31) | Rigidified Θ, P(x,z) = Θ(x+z)−Θ(x)−Θ(z); canonical metric as the limit of pulling back by [2] and taking 4th roots. Rigidified identities are isometries. | [32] | **checked** (Tate limit argument; Nullstellensatz comparison of generating systems). |
| Def 3.9 (p32) | h(t) = −Σ n_v log‖e_t‖_v; depth −log‖σ(t)‖_v = ⅓ log max(1,\|X\|,\|Y\|) + O(1). | 3.8, [46 IV.1] | **checked** (with \|X\| = \|u\|⁻², \|Y\| = \|u\|⁻³ the depth is exactly −log\|u\|). |
| Def 3.10 (p32) | Ordinary = Dt ∈ Γ. Allowed = ordinary + E[L]. The allowed group = ⟨D-division points of P_i⟩ + E[DL]. | — | **checked** (Γ is torsion-free, so D kills ordinary torsion; gcd(D,L) = 1). |
| Lemma 3.11 (pp32–34) | There is a Galois K ⊃ K₀ containing all allowed points, of degree ≤ L^{O(1)}, with log root discriminant and log singular values of an integral basis ≤ poly(log L), unramified outside a fixed set ⊇ {2,3,5,7}. Normalized frames: log norm −h(s) at ∞ and 0 at finite places. | [40] different bound, [41] Seysen | **checked**. Different exponent ≤ e−1+e·v_p(e) ✓. The bound a_g ≤ g⁻¹ log\|disc\| via the inverse different and AM–GM ✓. Block Minkowski telescoping to O(log² g) ✓. Recursive size reduction gives log norm O(log² g) ✓. Frame norms: Σ_{v\|∞} n_v = 1 gives the constant −h ✓. |
| Def 3.12 (p34) | Nonstandard ("internal") framework; moderate, negligible, subpower. | [34 Def 5.21] | **checked** (the residue ring is an ordered field). |
| Scale table (p35) | W ≪ L ≪ J ≪ m₀ ≪ … ≪ f ≪ K∗ ≪ F ≪ d ≪ n ≪ M∗, with Q(t) = exp(ℓ^t). | — | **checked** after reading the superscripts from the rendered page. All power gaps hold, as do log J / L → 0, JL = o(J²) and log F₀ ∼ (log d)^{.09}. |
| §3.3.1.4 (p35) | One field K for D∗ = M∗^{100}, L′∗ > D∗⁴. Every p ≤ exp(L^{.0008}) outside the fixed set is a test prime. | 3.11, Hasse | **checked** (2p+1 < D∗⁴ since L^{.0008} = o(log D∗)). |
| Def 3.13 (p36) | Levels: M = M∗/n^{10000j}, d∗ = M∗/n^{500j}; clocks; κ, B = √(d_h/(R d_v)) = n^{5+o(1)}; dyadic c, c_h with η, η_h within a factor 4 of the targets. | scale table | **checked** (log M ∼ J² for j ≤ J; log c, log c_h ∼ ½ log M; B = n^{5+o(1)} because W³ and log R are o(L)). |
| (3.5) (p36) | Labels y_i with Gram = h∗(I + o(n^{−a})), h∗ = nR/(d_hκ²). | [46 VIII.9] | **checked** (log(M√h∗) ∼ J²/2 ✓). |
| Ex 3.14 (p36) | Rank-one rounding error 1+O((M√h∗)⁻¹). | (3.5) | **checked**. |
| (3.6) + bullets (pp36–37) | Lane count N₀, log\|Ω\| = d^{.000003+o(1)}, anchor and remote slot parameters. | [34 §13.1] | **checked** (needs ℓ^{1.17} = o(log d) ✓; marker bits < m² ✓; m^{100} ≤ Q(1.16) ✓). The remote interval [Q(2.4)⁻¹, λ⁸] has to be a frequency interval (log length ≈ ℓ^{2.4}). Read as a log-frequency interval its length λ⁸ would be shorter than one slot (λ^{.1}). The surrounding text supports the frequency reading. |
| Def 3.15, 3.16 (p37) | Test primes and units; one- and two-sided log bounds H with a polylog(L) error at ∞ and at exceptional primes. Torsion of order \| DL has depth O(log L) at exceptional places. | 3.9 | **checked**. |
| Def 3.17 (p38) | Labels y with My = cz read P(p,z) as a scalar; changing the label multiplies by the Weil pairing, which is perfect. | [32] | **checked**. |
| Def 3.18 (p38) | Translation factor g(p,z) = σ(p−b+z)/σ(p−b), read with a label. | 3.17 | **checked**. |
| Lemma 3.19 + (3.7) (pp38–40) | The factor has bound h(z) and is a test unit. The pencil a_T (T = 0, 2b) has bound h(z)/2, with a_{2b}/a₀ ∼ X(p−b+w) − X(2b). Bézout coefficients have bound −H with a 2H loss only above 2 (or 3). Basic tests A, A′; Y(p−b) is given by (3.7). | 3.9, 3.16, [46 VII.3.1] | **checked**. Height of the pencil line 2h(w) = h(z)/2 ✓. σ(x+y)σ(x−y)/σ(x)² gives the divisor of X(x)−X(2b) ✓. σ(2t)/σ(t)⁴ ∝ Y(t) ✓. Addition formula (Y₁−Y₂)² = A²(X(p+b)+X(p−b)+X(2b)) ✓. Rearrangement to (3.7) ✓. Rounding with k = ⌈2H/log 2⌉: −2H+H = −H at ∞, 2H at the place above 2 ✓. |
| Def 3.20 (p40) | Evaluation on complete [m]-fibers; line H(t)+P(p,mt), d = m²/2; the "code". | 3.17 | **checked**. |
| Lemma 3.21 (pp40–41) | Evaluation at any d slots is an isomorphism. Halves come from ψ∘[m/2]. Code letters are diagonal entries, test units of bound h(z)/2. Second half of the core: degree-2 rational functions in p. | [46 III] | **checked**. Zero-sum −b−mp is not ordinary ✓. H(t+r) = H(t)+H(r) since (m²/2)r = 0 ✓. deg φ = 2(m/2)² = d ✓, ker φ ⊇ E[2] so it sums to 0 ✓. ψ̂φ = φ̂ψ = [m] ✓. Line of s_α = H(t)+P(p,ψ̂u) ✓. φ̂(numerator) = dt + b + mp = ordinary + b ✓. Degree 2 on the second half of the core ✓. |
| Def 3.22 (p42) | Collision depth δ_{ij,v} = −log‖σ(t_j−t_i)‖_v, truncated at exceptional places. | 3.9 | **checked**. |
| Lemma 3.23 + (3.8) (pp42–44) | Ultrametric δ; Σ n_v δ = h(z_j−z_i)/m² + polylog; disjoint supports across a fiber; row transport R_j ≈ T R_i up to e^{−δ}; T is a translation factor times a scalar; core variant via kp. | 3.9, 3.18, 3.21 | **checked with gap**: the "second disk estimate" at finite places (p43, affinoid Nullstellensatz → Gauss norm) is sketched and I accept it as standard rigid geometry. The rest is checked, including m²h(t) = h(mt) and h((m/k)t_j) = h(z_j)/k². |
| Lemma 3.24 (pp44–45) | If two products of translation factors, pencil members or code letters have equal point- and label-sums in each variable, their ratio is a quotient of polynomials in the coordinates of p_j − b, with controlled degrees (2k²+2 for a pencil at kp; 4 for a code letter at z = 0) and coefficients. | 3.18–3.21 | **checked with gap**: the degree count (Σu_j² + 2) and the shift choice by CRT mod 5 and 7 are checked. The code-letter line 2Θ(p)+P(p, ψ̂α+τ) is checked. Part (2), "polynomial in log L, #variables, #factors, max\|u_j\|" (p45), is asserted after the sign-averaging and Cauchy/Gauss step without explicit tracking of exponents. |
| Def 3.25 (p46) | Feasibility through S; local answers through N. | [34 Def 7.5] | **checked**. |
| Thm 3.26 + (3.9) (pp46–50) | Simultaneous selection: in an extension, one internal array picks (1+ε)-near-minimal candidates in ≤ N tasks of arbitrary size. | 3.27, Helly, Löwenheim–Skolem, Łoś | **checked with gap**: parameters (3.9) satisfy the hypotheses (.00057 < .9·.0007, e_{.9} subpower) ✓, and the Helly / halving-of-R bookkeeping is ✓. The gap (p49–50) is the passage from "feasibility persists at each standard stage of a countable enumeration" to a predicate on the whole substructure. This is standard compactness but only sketched. |
| Lemma 3.27 + (3.10) (pp46–49) | Cost comparison: if feasible through R with log R ≥ CT log(rnM/ε), some array of choices with all (1+ε)-comparisons adjoined is feasible through r. | Brouwer, separation | **checked**. Mixing weight ε/(8M) keeps the ε/2 margin ✓. Brouwer gives AP = BP ✓. Iteration u_j ≥ (1+ε/3)u_{j+1} with δ = ε/(100M) ✓. T log(1+ε/3) > log M ✓. Variance (1+3/(bp²))^n−1 ≤ (δ/n)² with b = ⌈6n³/(p²δ²)⌉ ✓. Support reduction by a martingale move ✓. |

### §3.4 Restriction maps and the prime two (pp. 50–62)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 3.28, 3.29, 3.31 (pp50–52) | Legal families, bundles/bars, critical width. | [34 §7.3, 7.5, 7.10, 16.1] | **not checked**: these import [34]'s axioms. |
| Def 3.30 (p51) | Slot data: µ = tλ, ν = t∫s⁻¹ d log s; deg S[w] = wν + Δ, −µν ≤ Δ ≤ Ctν log(2/λ). | [34 Def 16.1] | **checked** (consistent with (3.12): ν = t(1/a−1/b)). |
| Def 3.32 (p52) | Stations (p−Θ_{p^{−j}log p})^{nt} in A_inf⊗O_K; horizontal truncation. | [34 §16.1, 16.3] | **checked with gap** (at most one shift per ρ since .58 < log 2 ✓; the A_inf module conventions are from [34]). |
| Def 3.33 (p52) | Node = common quotient of two restrictions; a long enough bar leaves it unchanged. | — | **checked** (binomial: Θ^{(a+b)g} ∈ ideal sum). |
| Thm 3.34 (p53) | All conclusions of [34, Thm 16.10] hold for an internal Galois K; deg T ≤ deg S₁+deg S₂ − Σ n_v len C_v. | [34 Thm 16.10, §16.2] | **not checked** (main content external). Checked locally: basis-change cost ≤ n⁻¹(2 log D + log⁺…) ✓ and node length tt′ log p · p^{−k}∫ d log s/s ✓, which matches §3.1.1. |
| Def 3.35 (p54) | Plain and permuted probes; ramp condition; dyadic index bound. | 3.4.2 setup | **checked** (definitional). |
| Def 3.36 (p54) | Normalized Newton matrix. | — | **checked**. |
| Ex 3.37 (p54) | Rows 0, 2: binomial (1 0; 1 2) has rank 1 mod 2; Newton (1 0; 1 1). | 3.36 | **checked**. |
| Thm 3.38 (pp54–56) | Probes are subbundles of length (µ/N₀)Σ(1−h(j)/nt). They reduce via the Newton matrix. deg ≥ −C′(αµ/a)(L′ log 2B′ + t log(2/λ)). | 3.34, [34 §16.2], rank rule | **checked with gap**: binomial cost ≤ CL′ log(2B′) ✓, triangular unit pivots ✓, kernel degree arithmetic using ν ≤ µ/a ✓, odd-prime separation depth O(t/a) ✓. Specialization and "kernels reduce to kernels" (p55) rest on [34]'s local diagrams. |
| Def 3.39 (p56) | Natural pair of cuts. | [34 §16.1] | **not checked** (imported). |
| Thm 3.40 (pp56–62) | One-sided hypotheses and the dyadic index bound hold on every interval between natural cuts, uniformly in the interval proportion. | [34 Thm 16.13, §16.3–16.4, 7.3.4, 7.5.6] | **checked with gap**: checked are the prefix-defect argument (2M ≤ M ⇒ M = 0, p57), "each ramified prime contributes ≥ (log p)/2", the binomial expansion of (χ/u)^{ui+v} and the ramp inequality h(l)−b∗ ≤ h(j)+d (p60), the loss bound C(1+R_K)(t/a)αµ b∗/(nt), and the normalization with b∗ ≤ f∗nt/(1+R_K) and min_{i≤j}{h(i)+j−i} (p62). The module calculus on intervals (pp58–62) and the "pointwise modification inequality" of [34 §7.5.6] are not re-derived. |
| Def 3.41 (p58) | g(X) = index gained from J to B∗; loss = g(P₁)−g(P₀). | — | **checked**. |

### §3.5 Uniformity over the field of division points (pp. 62–70)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 3.42 (p63) | Scales High/Strict/Middle/Fine = e₅₀, e₁₇, e₁₃, e₉; presentation bounds. | [34 §10, 15.3] | **checked** (definitional). |
| Prop 3.43 (pp63–68) | The construction of [34 §§14–15] works for internal K with all its embeddings, with the same bounds. | [34 Thm 9.27, 8.19, §§14–15], [36 Thm 3.5, 3.24, §3.9.2.8], 3.26 | **not checked** (an assertion that external proofs transfer). Checked locally: hypotheses of [34 Thm 9.27] (Tiny ≤ d^{.0001}; e₉₉ ≤ n ≤ e₁₀₁ ✓), the pressure sandwich 0 ≤ P∗−Q_v(1) ≤ 2εBE ✓, the F₄ example ✓, the projection-length formula ✓, the entropy inequality ⇒ g(ker f) ⊆ Y ✓, killing width 2t(R_p+log p) ≤ 6tR_p ✓, and Σ n_v R_p tν/2 = R_K tν/2 ✓. |
| Def 3.44 (p68) | Passing cuts on the tape. | [34 §17.4] | **not checked** (imported). |
| Lemma 3.45 (pp68–69) | Synchronization holds for an internal field: branch matrices preserve passing cuts and the rank formula holds. | [34 Thm 17.17], 3.43 | **checked with gap**: checked are the address polynomial, the cost increase log D + q log(q+1), Lagrange denominators dividing q!, triangular lower bound q·leak(P(x)) ≤ Σ_l leak(P(l)), L_j ≤ (1+1/q)L_{j+1}, and L₀ ≤ e\|L_q\| + eqδ. The base step (vertical invariance) is [34 Thm 17.17]. |
| Def 3.46 (p70) | Mesh slots, menu of weights (p+u)/2, normalized increments u_ij. | [34 §18.1, Prop 18.3] | **checked** (µ ≥ B₀⁻², ν ≥ µ/B₀). The mean bound itself is cited from [34]. |

### §3.6 Matrix operations on flags (pp. 70–86)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 3.47 (p71) | Packing; pack length = mean; (vx+wy)/(v+w) rule. | [34 Thm 17.5] | **checked** (rule) / independence of tree cited. |
| Def 3.48, 3.49 (pp71–72) | PP relations and Unroll; tape matrix condition \|A_ij\| ≤ R^{a′−a}e^C, R = 2^b; natural cuts. | [34 §7.3.4, 17.1, 17.3] | **checked** (definitional; Unroll is external). |
| Thm 3.50 (pp72–86) | (1) Rational and K-registers with matrix actions, 20 colors. (2) Register vs tape length differ by ≤ Σt_q/a. (3) Prox has a unique minimizer, contracts D and D₁, commutes with packing, satisfies mutuality, stability and absorption. (4) Legal executions, including the return operation. | [34 §17.1, 17.3–17.4, 7.3.6, Lemma 7.18, proof of Thm 17.15] | **checked with gap**. Checked: radix identity A−A′ = (R−z)B with B_h = Σ_{i≤h}R^iΔ_i/R^{h+1} integral and ≤ max\|Δ\|/(R−1) (p77). Powers of two act invertibly since i/J is negligible. Directed-gap telescoping gives the trim bound and V ⊆ U (p78). D₁ formula; D₁ ≤ D, D² ≤ R·D₁; submodularity mixed differences −2(x′−x)(y′−y) and −2\|[x,x′]∩[y,y′]\| (p80). Graph-flag pairing \|AU∩V\| − ½(\|U\|+\|V\|) = −½d(AU,V) (p80). Prox gap ≥ D²/2 and the 2η-step inequalities (pp81–82). Telescoped regret D²/(2ηT) + Cη/2 with η = T^{−1/2}. Contraction via the four-point inequality (p83). Mean preservation via translation. L₁ contraction via lattice order. Absorption: survival ≤ E τ/(T−1) and uniqueness via d ≤ Mτ < M(1+τ) (p84). Primitive element by Schwartz–Zippel. λ_{B⁻¹} = λ_B. **Gaps:** the CAT(0) inequalities, the four-point estimate and the apartment structure are cited from [34 §7.3.6]. The matrix-leakage estimate (p85) is cited from [34, proof of Thm 17.15]. Unroll legality at Wide depth is cited. |
| Def 3.51–3.56 (pp72–74) | Registers, colors, nonduplicating calculations, states/distances, words/costs, graph flag. | 3.50 | **checked** (consistency). |
| Ex 3.57 (p74) | Swapping two positions with a σ-shift costs ½D₁(X,σX). | 3.55 | **checked**. |
| Def 3.58–3.61 (pp74–76) | Word loss; Prox; stability; return operation. | 3.50 | **checked** for 3.58 and 3.59 (properties proved in §3.6.2.5–6). **Checked with gap** for 3.60 and 3.61 (stability rests on the leakage claim, i.e. on [34 Thm 17.15]). |
| Def 3.62 + claim (p85) | Leakage λ_A(U) = \|AU\|−\|U∩AU\|; λ_A(U^{(r)}) ≤ C Σ_γ λ_γ(U). | [34, proof of Thm 17.15] | **checked with gap** (the reduction to scalar generators via signed binary expansion is ✓; the core estimate is external). |

### §3.7 Uniform degree bounds on a common interval (pp. 86–112)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 3.63 (p87) | Ray certificate (Gaussian score law, √log 2 scale, symmetry tests). | [34 Def 13.3] | **not checked** (imported definition). |
| Def 3.64 (pp87–88) | Matching condition: leaf cuts on sections agree with register cuts; trimmed executions. | 3.50, 3.63 | **checked** (definitional; consistent with (3.13)). |
| Thm 3.65 (pp88–90) | Common interval: one weighted product with Base/Full curves, one-sided hypotheses, an upper degree bound on all mesh slots, dyadic index bound, matching. | [34 Thm 18.5, Prop 18.3, §18.4, Lemma 18.8], 3.40, 3.43, 3.45, 3.50 | **not checked** (minimax construction external). Checked locally: the domination (q+u)/2 ≥ p/4 using denominator ≥ 2m, the Carathéodory m+1 support plus discarding < 1/(2(m+1)) at cost ×2, difference of proportions 1/V∗, b = ⌈n/log 2⌉ is Tiny and exceeds Deep-moderate numbers, radix width b log 2/n = 1+O(1/n), and n x + c_K ≤ n t_q ⇒ entries ≤ 2^{bt_q}. |
| Def 3.66–3.68 (p91) | Coarsening/strictification; projection deficit d_v ≥ 0; separation with rebate; pole of a map. | [34 §7.3.5, 7.5] | **checked** (d_v ≥ 0 ✓; the separation axiom is an assumption). |
| Def 3.69–3.71 (pp91–93) | Five reward rules; tokenizations; score condition Q. | — | **checked** (definitional). Output-length formula \|U∩D\|−\|U∩K\|+\|V\| ✓. |
| Ex 3.72 (p93) | Clipping objective and HN cut as rewards, using −t\|U\| = (1+max(−t,0))\|U\| + (1+max(t,0))(−\|U\|). | 3.71 | **checked**. |
| Def 3.73 (p94) | Basic rewards from affine queries; existence of max via selection. | 3.26 | **checked** (q∗ ≥ q′ − (1+M₀−q′)/S ✓; sum, average, scale and saturation rules ✓). |
| Def 3.74 (p95) | Roots, constant relations, levels of tokens (4 conditions). | — | **checked** (definitional). |
| Thm 3.75 (pp96–102) | Optimization along increasing paths gives a weak curve at F satisfying Q, with new degree = envelope b(X)−b(0); premiums; pole non-increase. | [34 §7.3, 7.5, 7.5.3, 7.5.6], 3.69–3.74 | **checked with gap**. Checked: delay telescoping ℓ(W_T)/T, b(X) finite, separation inequality via grading of both X and Y, \|d_v(X)−d_v(Y)\| ≤ 2u∆, ∆(X,Y) = 0 at F from G∆ ≤ M − b(X), the premium-vanishing criteria, and p_new ≤ p_old via the shear. Gap: the abelian-category construction of presented objects (pp98–99) relies on [34 §7.3.4] exactness/witness lifting and is accepted, not re-derived. |
| Def 3.76–3.79 (pp97–100) | Path tokens, token relations, presented objects/arrows, degree envelope. | 3.75 | **checked**. |
| Thm 3.80 (pp102–106) | Final restriction theorem: two-sided hypotheses at F (band cap .54), dyadic index bound, matching and condition Q hold in one system for arbitrary bands. | 3.65, 3.75, [34 §16] | **checked with gap**. Checked: enclosing-band rounding (≤ 2/B₀ in log length, ≤ 1/B₀ in thickness, .54 → .56), bar bound (h−nt)ℓp^{−j} ≥ lnρ, node-length moderacy, twist rounding to within (log 2)/(2n), ν = t(1−e^{−λ})/a, and the derivative 2xe^{−x²}log(2/x²) − 2(1−e^{−x²})/x is bounded as x → 0. Gap: identification of local towers and lattices of the given and enclosing slots (p105) rests on [34 §16]. |
| Def 3.81 (p104) | Station and digit quotients; rectangles; node. | [34 §16.1, 16.3] | **checked**. |
| Thm 3.82 (pp107–112) | All conclusions of 3.80 hold for the arithmetic data (P₀, s₀, F₀, N₀). | 3.26, 3.43, 3.65, 3.75, 3.80, [34 Thm 10.14, §10.2–10.3, 15.3, 7.5], [36 Thm 3.5] | **not checked** (assembly of external constructions). Checked locally: scale chain F ≪ e_{.2} ≪ e_{.55} ≪ e_{.6} ≪ e_{.8} ≪ e_{.9}, token bound (j+1)d^{.0004} ∈ (Mid, Full), observation-length formula \|x\|+Q(A(0,y))−Q(A(x,y)), modification payment formula, log n < P₀, F₀ Tiny. |
| Def 3.83 (p109) | Wire tokens. | [34 §10.2] | **checked** (definitional). |

### §3.8 Congruences between values of sections (pp. 112–117)

| # | What it says | Depends on | Status |
|---|---|---|---|
| Def 3.84 + (3.11) (p112) | Branch-matrix cost b_n(T) = n⁻¹ log max(1, max row sum). | — | **checked**. |
| Thm 3.85 + (3.12) (p113) | **Main output** (see §B). | 3.82, 3.80, [34 §16.1] | **not checked independently** (it is 3.82 specialized). (3.12) is consistent with Def 3.30 ✓. |
| (3.13) (p113) | 0 ≤ ℓ_reg − ℓ_sec/a ≤ (1/a)Σt_q. | 3.50(2), matching | **checked with gap** (follows from 3.50(2), whose tape axioms are external). |
| (3.14) (p114) | d_v(U) = \|J_v\| len(πU) − len(π Ū[J_v]) ≥ 0; separation with rebate. | 3.67, [34 §7.5.5] | **checked**. |
| Ex 3.86 (p114) | Σ n_v(len(X̄∩Ȳ) − len(overline{X∩Y})) ≤ deg(X∩Y)+deg(X+Y)−deg X−deg Y. | (3.14) | **checked** (the overline confirmed on the rendered page). |
| Lemma 3.87 + (3.15) (pp115–116) | The common quotient lives on s_j = p^k s_i with length ∫t_it_j (log p/s_j) d log s_i. For a digit restriction: d′ log p · ν_i. | 3.81, [34 §16.1, 16.3, 15.1.5] | **checked** (given [34]'s length rule for A_inf/(p,Θ_g)). g_i > g_j, min = g_j ✓. n²t_it_j copies ✓. g_j dr/r² = log p · d log s_i/s_j ✓. Bar h ≥ (t_i+t_j) log p/inf I_i ✓. Frobenius relation of branch labels (p116) is cited from [34 §16.1.5]. |
| Ex 3.88 (p116) | p = 11, I = (1, 3/2), k = 2: length log 11/363; bar 5 > 2 log 11. | 3.87 | **checked** ((log 11/121)(1−2/3) = log 11/363; 2 log 11 = 4.80 < 5). |
| Deficit bound (pp116–117, unnumbered) | At critical width, deg S_{I_i} + deg S_{I_j} ≥ Σ_p Σ_{v\|p} n_v len C_v. | (3.14), 3.85, [34 §7.5.3] | **checked** (given separation with rebate): d_v(Γ_f) ≥ len C_v via q_i ev_i = q_j ev_j. |
| §3.8.4 weight (p117) | √(s_is_j)·log p/s_j = log p/p^{k/2} = w_{p,k}; Ex 3.88 gives log 11/11. | 3.87 | **checked**. |
| Def 3.89 (p117) | Weighted flags; pair law Pr(x≥s, y≥t) = len(X[s]∩Y[t])/len U. Masses are nonnegative and telescope to 1. | — | **checked**. |
| Ex 3.90 (p117) | Three lines in a plane: pair laws are not jointly realizable; one intersection probability is ≥ 1/6 off. | — | **checked** (S ≤ 1 + C(S,2) for S ∈ {0..3}). |

---

## B. Main output of the range and its role

**Main output:** Theorem 3.85 (*Simultaneous restriction*) together with Lemma 3.87, the deficit inequality on pp. 116–117, the register/section comparison (3.13), and the pair law of Definition 3.89.

In one system there are:
- arithmetic "sections" V[w] of every width w: length w, degree 0, semistable;
- "slots" S_I[w] for every frequency band I and thickness t, with deg = wν + Δ and −µν ≤ Δ ≤ Ctν log(2/l);
- evaluation maps, and joint evaluation on disjoint bands, which is an isomorphism at the critical width;
- the probe bounds;
- a reward and selection calculus that lets later chapters choose degree-optimal subobjects jointly in families.

All of this holds over a single number field K that contains the division points at every level. At a prime p, two bands related by s′ = p^k s share a common quotient whose length density is t_it_j log p/s′ (Lemma 3.87). This forces deg S_{I_i} + deg S_{I_j} ≥ Σ n_v len C_v.

**Role in the proof of BSD (rank ≤ analytic rank, Theorem 1.2):** the §3.1.2 table lists Theorem 3.85 as the first ingredient of Proposition 3.1. It supplies the column estimate (3.2). There, the prime-power weight w_{p,k} = log p/p^{k/2} of the explicit-formula sum T_L arises as the length of these common quotients (§3.8.4). Chapters 4–7 then compute the correlation factor 2cos(kθ_p) on the same quotients, using the pair law. Without this range, Q in (3.2) has no definition and no prime-power weight.

---

## C. Plain-language account (for a reader with a first course in algebraic geometry)

**The goal.** Chapter 3 builds the "measuring apparatus" for the first half of the BSD rank equality. The strategy (§1.3) compares two estimates of how much the *height* of a subspace of sections changes when you translate vanishing conditions on an elliptic curve E by rational points. One estimate sees the Mordell–Weil rank. The other sees a sum over primes that, by the explicit formula, converges to the order of vanishing of L(E,s) at 1. This range (§3.2–3.8) builds the spaces and maps on which both estimates are made.

**Step 1: transfer on a torsion grid (§3.2).** Take the line bundle Θ = O_E([0]) pulled back by z ↦ b + dz. Its sections are determined by their values (and first few derivatives) at the d² points of the d-torsion grid E[d]. The *transfer matrix* takes these values to the values on the translated grid E[d] + t. Since the translation commutes with the grid, the matrix is diagonalized by the characters of E[d] (a discrete Fourier transform). Its eigenvalues are explicit ratios of theta (sigma) functions. Theorem 3.7 bounds the denominators of the matrix at finite primes and its size at the archimedean places. It also shows the matrix is "almost block-diagonal" at ∞, because the reproducing kernel of these sections decays like a Gaussian on the complex torus.

**Step 2: one number field for everything (§3.3).** To compare translations at many resolutions at once, all the division points (and auxiliary torsion of orders powers of 5 and 7) are put into one Galois field K. Lemma 3.11 shows that K's degree, root discriminant and a good integral basis are only polynomially large in the torsion level. This uses the standard bound on the different and lattice reduction. Each torsion point gets a "frame" whose archimedean size is exactly its canonical height. A small arithmetic dictionary of theta quotients follows:
- translation factors and Bézout pairs (Lemma 3.19);
- evaluation on whole fibers of multiplication by m (Lemma 3.21);
- how close two rows of the evaluation matrix are at a place where two points nearly collide (Lemma 3.23, depth measured by −log‖σ‖).

The sum of these collision depths over all places is the canonical height of the difference, which is how the height enters. A combinatorial selection theorem (3.26/3.27) then lets one make near-optimal choices for an unbounded number of tasks at once. It works by an averaging, fixed-point argument.

**Step 3: restriction calculus over the big field (§3.4–3.5).** Here the paper extends the machinery of its companion preprint [34]. A "slot" is a frequency band (a, b) with thickness t. Think of it as the space of values of a section on that band. It has a degree (an Arakelov-style volume), and the paper proves upper and lower bounds for it. The prime 2 is the hard case because K is wildly ramified there. Theorem 3.40 handles it by showing that permuting lanes by Galois elements costs at most a controlled amount of "index". Proposition 3.43 and Lemma 3.45 check that every estimate of [34] still holds when the field is enormous, by averaging over Galois branches *before* reducing infinitesimals.

**Step 4: flags and optimization (§3.6–3.7).** A *flag* is a nested chain of subspaces with real scores, essentially a filtration by order of vanishing. Two flags on the same space define a joint probability law of scores (Definition 3.89), which gives distances between flags. Theorem 3.50 shows a basic fact: minimizing "a convex loss + ½ squared distance to given flags" has a unique solution that depends contractively on the data. This is the proximal step of convex optimization, transplanted to the CAT(0) space of flags. §3.7 picks one common interval on which the degree bounds hold uniformly (a minimax argument). Theorem 3.75 shows how to optimize degrees over subobjects even when there are too many to list, by encoding subobjects as increasing paths.

**Step 5: where the primes come in (§3.8).** For two disjoint frequency bands whose frequencies are related by s′ = p^k s, the values of a section on the two bands agree modulo p. They have a *common quotient*. This is the arithmetic version of two curves meeting transversally (Example 1.4): each intersection point costs one linear condition. Lemma 3.87 computes the size of this common quotient as t_it_j (log p)/s′ per unit of log-frequency. After normalization this is log p/p^{k/2}, exactly the weight of p^k in the explicit formula for L′/L. The second half of that weight, the correlation p^{−k/2}A(p^k), is computed in Chapters 4–7 from the pair law of two flags on this quotient.

**Bottom line for the reader.** Every hands-on computation I could check here is consistent: theta and sigma identities, Weierstrass addition, height normalizations, the lattice and discriminant bounds, the 5- and 7-adic auxiliary torsion, the node lengths, the worked example at p = 11, and the convex-optimization inequalities. The heavy lifting in this range is not done in it. It is delegated to [34]'s §§7, 10, 13–18 framework of "legal families", "weak curves", "tapes" and "Unroll" in a nonstandard-analysis setting. So a verdict on Chapter 3 cannot be separated from a verdict on [34], an unrefereed companion preprint claiming finiteness of Ш for all abelian varieties over number fields.

---

## D. Counts and suspected problems

**Entries recorded:** 94. These are the 88 numbered items from Example 3.3 to Example 3.90, plus six unnumbered or standalone blocks: the scale table on p35, (3.5), (3.6), (3.13), (3.14), and the deficit bound on pp116–117. Some unnumbered sub-blocks have their own rows but are counted within their parent: §3.2.6 under Theorem 3.7, §3.3.1.4 under the scale table, §3.8.4 under the deficit bound.

| Status | Count | Entries |
|---|---|---|
| checked | 68 | all remaining entries |
| checked with gap | 15 | 3.7, 3.23, 3.24, 3.26, 3.32, 3.38, 3.40, 3.45, 3.50, 3.60, 3.61, 3.62, 3.75, 3.80, (3.13) |
| not checked | 11 | 3.28, 3.29, 3.31, 3.34, 3.39, 3.43, 3.44, 3.63, 3.65, 3.82, 3.85. Reason in every case: the definition or result is imported from [34], or the content is "[34]'s theorem transfers"; the external proof is not in this PDF. |

The count of "checked" includes definitions checked for consistency (a large share of the 68), not only theorems. Several items marked "checked" are definitions whose stated properties rest on cited [34] results: 3.47 (independence of the packing tree, [34 Thm 17.5]), 3.49 (Unroll), and 3.46 (the mesh mean bound, [34 Prop 18.3]). Inside the "not checked" theorems, many local computations were verified; they are listed in the tables.

**Suspected errors (mathematical):** none found. No arithmetic, index, sign or normalization error was found in any step I followed.

**Minor issues and hazards (not errors):**
1. **pp. 21–36, notation collisions** that a reader can easily misread:
   - L: interval length in Prop 3.1 vs L = log n in §3.3.
   - λ: integer ≥ 1 in Prop 3.1 vs infinitesimal λ₀ in §3.3.
   - R: R = L^{1/200} in Ch. 2 (p21) vs R = Q(1.2) (p35) vs R = 2^b (Def 3.49) vs R_K.
   - B: shear scale vs B_QI vs B₀ vs B_E.
   - D: torsion level vs field degree [K:Q] (p35) vs D_i radii (§3.1.1).
   - T, S, H: each redefined locally (e.g. S in §3.7.3.2 "may differ from S in Theorem 3.26", p94; T = e₁₇ in §3.7.1 vs T = ⌈e_{.55}⌉ in 3.82; H = e_{.6} vs the tilt length H vs the line H(t)).

   The paper flags some of these (η, λ₀, L) but not all.
2. **p35**: with plain-text extraction, Q(t) = exp(ℓt) would make the scale ordering false (J would exceed m₀ and the claim "J subpower at m₀" on p37 would fail). The PDF reads exp(ℓ^t), which is consistent. This is an extraction hazard for anyone machine-translating the paper (e.g. into Lean), not an error in the paper.
3. **p37**: the remote interval [Q(2.4)⁻¹, λ⁸] only makes sense as a frequency interval (log length ≈ ℓ^{2.4}). Read as a log-frequency interval it would be shorter than one slot of log length λ^{.1}. The paper does not say which is meant.
4. **pp24–25**: the hypothesis "jd(b+da) has order divisible by two distinct primes" in §3.3 additionally needs j not divisible by the full 5- or 7-power of ord(b). This is never stated, but holds trivially there since those powers exceed D∗⁴.
5. **pp25, 28**: Theorem 3.7(ii) at ∞ is stated as exp(O(j log(2d ord b))). The proof actually gives the sharper exp(O(j + D)). Harmless.

**Structural caveat (the most important finding).** The theorems that carry the weight of this range (3.34, 3.40, 3.43, 3.50, 3.65, 3.75, 3.80, 3.82, 3.85) assert that results of [34] (and, via 3.43 and 3.82, [36 Thm 3.5]) hold in this setting. [34], [35] and [36] are OpenAI preprints from the same month that claim, respectively:
- finiteness of Ш for abelian varieties over number fields;
- ERH for Dedekind zeta functions;
- RH for elliptic curves over Q.

Chapter 3 is therefore correct at most conditionally on those works.
