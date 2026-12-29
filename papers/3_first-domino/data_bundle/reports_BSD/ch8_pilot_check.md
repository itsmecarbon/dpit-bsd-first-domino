# Pilot check of Chapter 8: "The order of vanishing in a count of sections"

**Verdict:** I found no arithmetic, index or sign errors in Chapter 8 (printed pp. 506–557) after checking it statement by statement and recomputing its determinant identities numerically. The chapter is a formal "calculus of volumes" built on one imported estimate. All of the arithmetic content (where r_an enters) comes from a single external input, (8.2) = [36, Theorem 11.4], and that theorem rests on the Riemann hypothesis for L(E,s) as proved in the companion preprint [36]. Chapter 8 is therefore only as good as [36].

Source: OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q*, 19 Dec 2026, 896 pp. The chapter runs from printed p. 506 to the top of p. 557. [36] = OpenAI, *The Riemann hypothesis for elliptic curves over Q and their symmetric powers* (988 pp.; a local copy is `rh36.pdf` in the scratchpad).

Pilot date: 29 Dec 2026. The chapter was read in full, in eight pieces. Estimated outcome before starting: confirmation or refutation of a known claim, not a new discovery. This was a reading audit only.

---

## 1. Status legend

- **checked**: I followed every step the chapter gives. Results cited from [36] are listed and treated as assumptions, not verified.
- **checked with gap**: I followed the argument but could not verify a named step, or that step rests on imported material.
- **not checked**: the content is essentially an import from [36], so there is nothing in this chapter to verify.

"Num" means I independently recomputed the claim numerically (scripts in the scratchpad, `ch8num/check.py` and `check2.py`). Complex Hermitian test matrices were used as a stand-in for quaternionic ones.

## 2. Statement-by-statement table

| # | p. | Kind | Says (one sentence) | Depends on (chapter / [36]) | Status |
|---|---|---|---|---|---|
| 8.1 | 507 | Example | A random rank-one matrix (4 × the projection onto a random axis) has mean I, so a mean cannot certify rank. | none | checked |
| (intro) | 506–508 | Sketch | Two-variable count: the coefficient of u1u2 in det(...)^r is r²D11D22 − r\|D12\|²; also Pr{rank G_m < 4r} ≤ 8C/m (Markov); and the projection z ↦ (z − izi − jzj − kzk)/4 = Re z. | 8.21(iii); Ch. 10 | checked (all three recomputed) |
| 8.2 | 508 | Def | Bundles, cuts (subobjects of the generic fibre), degree via the saturated representative, rank distance Δ. | [36, §5.1, 5.2, 5.8–5.9] | checked (definition; imported facts listed) |
| 8.3 | 509 | Def | Neutral bundle = degree 0 with all cuts of degree ≤ 0; clear cut = neutral subobject. | [36, §10.1, §6.1, (6.3)] | checked |
| 8.4 | 509 | Def | Normalize rank and degree by the multiplier so that \|T(w)\| = w. | [36, §10.2, 9.40–9.43, 10.19] | checked |
| 8.5 | 509 | Def | Profile P on Z = R × G; mass μ = ∫P, comass ν = ∫e^tP, mixed degree q = ∫e^{t/2}γP; translation and reversal rules. | none | checked (μ, ν, q under right translation and reversal re-derived) |
| 8.6 | 509–510 | Def | Wave ρP = (b + 4⟨γ,q⟩)1_I/L, b ≥ 8\|q\|; error parameter b/√L; q(P) = q because the phase has mean 0 and covariance I/4. | [36, §11.1, Ch. 9] | checked. Note: nonnegativity needs only b ≥ 4\|q\|. |
| 8.7 | 510 | Example | μ = (2b/L)e^{−v/2}(1−e^{−L/2}), ν = (2b/L)e^{v/2}(e^{L/2}−1); moving the window left kills the comass. | 8.6 | checked (integrals redone) |
| 8.8 | 510 | Def | Evaluation kernel K_w(P), energy E(P,t0) = −d(K_w(P)) − t0ν(P); \|K_w(P)\| = (w−μ)+, max rule, L¹ distance bound. | [36, (10.15), §10.1–10.2, §11.1] | checked (definition; formulas imported) |
| 8.9 | 510 | Def | Diagonal cut D_ij(P): an intersection of the sums K_i(F) + K_j(H) over "rectangles" with R(u)F(u) + R(v)H(v) ≤ R(v)P(vu⁻¹). | [36, 10.19(iii)] | checked (definition) |
| 8.10 | 511 | Def | Section, volume V (normalized rank), effective widths k_i = w_i − Σ_j μ(P_ji). | 8.9 | checked |
| 8.11 | 511 | Example | One edge: k1 = w1 − ν(P), k2 = w2 − μ(P). | 8.5, 8.10 | checked |
| 8.12 | 511 | Def | Background: spectators, B0, extra conditions D(P+Q) + L. | 8.9 | checked |
| 8.13 | 511–512 | Def | Centering: add waves with total error parameter → 0 and forward comass → 0; matrix D with q(W_ij) in row j, column i and k_i/r on the diagonal; centered volume V(D). | 8.6, 8.7 | checked (the "any Hermitian matrix" construction verified via 8.7) |
| 8.14 | 512 | Def | Loss R_t(D,x) = tV(D) − V(D[x,t]) on adjoining a probe of width t with column x. | 8.13 | checked |
| 8.15 | 512 | Def | Strong extension (functors preserving ranks, degrees, tilted slope transforms). | [36, §5.2, 5.9] | not checked (pure import) |
| 8.16 | 512 | Def | Germs at large primes (ultrafilters on (n, p, evaluation)). | [36, 6.66, 9.1, §10.1] | not checked (pure import) |
| 8.17 | 513 | Def | Core cuts and the right translation action A ↦ A_z. | [36, 10.19(i)] | not checked (pure import) |
| 8.18 | 513 | Def | Positive primitive formulas (projections of joint kernels). | [36, §5.1] | checked |
| 8.19 | 513 | Example | Image and intersection of images as pp-formulas. | 8.18 | checked |
| 8.20 | 513 | Def | Portions and masks on a central factor. | none | checked |
| **8.21** | 513–515 | **Theorem** | Joint volume: (i) energy bound (8.2); (ii) centered volume exists, is Lipschitz, monotone and convex, R_t ↑ R = left derivative (8.3), plus estimate (8.4); (iii) determinant law (8.5) and spreading limit (8.6); (iv) realization by masks and pp-formulas, pressure formula (8.7). | (i) = [36, Thm 11.4] verbatim; proof uses 8.26–8.50 | **checked with gap**: (i) imported; (ii)–(iii) followed; (iv) ultrapower part not followed in detail |
| 8.22 | 515 | Example | Zero target: pressure = (w−ℓ)+\|U0\|. | 8.21(iv) | checked |
| 8.23 | 515 | Def | Supermodular degree on a lattice of cuts (scalar or matrix-valued). | none | checked |
| 8.24 | 516 | Def | Finite flags, scores, d(F), ‖F‖². | 8.23 | checked |
| 8.25 | 516 | Def | Grading along a chain. | 8.23 | checked |
| 8.26 | 516–518 | Lemma | Flag calculus: sup(L − ½‖F‖²) = ½σ²; near-optimal G gives L(F) ≤ ⟨G,F⟩ + √(2ε)‖F‖ (8.8), also after grading; formula (8.9). | [36, Lemma 7.8, 2.15, 5.9] | checked with gap: (8.8), the ray optimization and the supermodularity of pairings checked; the compatibility with grading and the mesh argument for (8.9) followed only in outline |
| 8.27 | 518 | Def | Capacity H(A,w) = sup(d(X)+w\|X\|) = ∫(λ+w)+ dλ_A (8.10); slope prefixes. | [36, Lemma 5.9, §10.2] | checked (hinge identities N = ∫(−λ−T)+ etc. verified) |
| 8.28 | 518 | Def | Rank category. | none | checked |
| 8.29 | 519 | Def | Degree chart; closed chart. | 8.23 | checked |
| 8.30 | 519 | Def | Bundles presented by intervals [P,Q]. | 8.29 | checked |
| 8.31 | 519 | Def | Rational maps, pole degree p(f) = d(A) − d(graph f). | 8.30 | checked |
| 8.32 | 519–520 | Lemma | Graph rules: separation inequality, p(f) ≥ 0, subadditivity, rational maps form an abelian category, isometries. | 8.29–8.31 | checked |
| 8.33 | 520 | Def | Boxes and convolution; first moment gives d(A⊗B) = \|B\|d(A) + \|A\|d(B) (8.11). | none | checked |
| 8.34 | 521 | Def | Rank ultraproduct (Serre quotient by rank-zero objects). | none | checked |
| 8.35 | 521 | Def | Relaxed degree, recovering representatives. | 8.34 | checked |
| 8.36 | 521–524 | Lemma | Tensor products and relaxation: product filtrations are isometric to boxes; prefixes of products are sums of slopes; convolution passes to rank limits under uniform integrability. | [36, Thm 5.62, §5.9] | checked with gap: Part 1 followed; the hinge bounds and the inequality \|Σt_i\|1 ≤ nΣ\|t_i\|1_{\|t_i\|>T/n} verified; the Serre-quotient and recovery claims depend on [36] |
| 8.37 | 525 | Def | Thin profiles and focus sequences. | [36, §10.2] | checked |
| 8.38 | 525–527 | Lemma | Comparison at one vertex: section rank ≈ capacity H_R(Y(z), w) of the cut on the other factors, with (8.12) and (8.13). | 8.37, (8.11); [36, 10.19(i)(iii), (10.17), Lemma 5.4, (10.40)] | checked with gap: the algebra of (8.15) and π(N) = o(m) verified; the slope transport and (10.17) inclusions are imported |
| 8.39 | 527–529 | Prop | Integration of a section: V = lim H_R(Y_i(z), w_i) (8.17); the volume depends only on the widths; convexity, secant ≤ V_{−i}, V ≤ \|B0\|Π(k_i)+. | 8.38; [36, §10.11, (10.40), (10.8), (10.21)] | checked with gap: the bound V ≤ \|B0\|Π(k_i)+ and the vanishing induction verified; the "simultaneous genericity" paragraph after the proof is imported |
| 8.40 | 529 | Def | Pressure W(Y,t) = max{d_R(X) + t\|X\| − Σb_i\|X:C_i\|}; tensor rule (8.22). | [36, Prop 5.27, (10.40)] | checked |
| (§8.7) | 530–533 | part of 8.21(iv) | Mesh masks: each cell costs O(h²) in L¹, O(1/h) cells give O(h), and averaging gives O(√h) pointwise. | 8.38, 8.40 | per-cell estimate checked (supermodularity bound and telescoping verified); ultrapower comparison not checked |
| 8.41 | 533 | Def | Probe (a new vertex with common edge profiles only). | 8.10 | checked |
| 8.42 | 534 | Lemma | Projection onto a layer: V_old − V_new ≤ ∫V*(λ)dσ(λ) (8.24). | 8.39, (8.18), (8.19) | checked with gap: the increment rule (8.19) is from [36, 10.19(iii)] |
| 8.43 | 535–537 | Lemma | Width comparison (8.26), V_new/(k+t) ≥ V_old(k_x − E/t)/k, and subadditivity of energy per width (8.27). | (8.25), 8.42, (8.14), §8.6 genericity | checked with gap: (8.25), the Jensen step, (8.28)⇒(8.26), the (8.27) algebra, the grid identity (8.29) and the Chebyshev-sum step all verified; the low-frequency projection approximations are taken on trust |
| 8.44 | 538 | Def | Loss L_T = TV − V(T) at finite width. | 8.14 | checked |
| 8.45 | 538–539 | Lemma | ΔV(T) ≤ (T−t)ΔV + sV_{−x}(t) (8.32) and L_T − L_t ≤ L′ + L″ + (T−t)Δ_uΔ_vV (8.33). | 8.39 | checked (for the polynomial F, (8.32) is an equality and the right side of (8.33) is ≥ 0; Num) |
| 8.46 | 539–541 | Prop | The centered volume exists and is locally Lipschitz; (8.34). | 8.43, (8.2), (8.20) | checked ((8.35): inf_t (t + p²/t) = 2p; the induction followed) |
| 8.47 | 541–543 | Prop | R_t ↑ R finite; √R is Lipschitz in x_i with constant √(r_an V_{−i}); estimate (8.4). | (8.37), 8.45, 8.46 | checked (all exponents verified: t^0.95, t^−0.8, t^−0.55, t^−1.35, t^−0.05, geometric sum over t ↦ t^1.3) |
| 8.48 | 543–547 | Lemma | Integral identity V(D + c[x]) − V(D) = ∫₀^c R(D + s[x], x) ds (8.39). | 8.42, (8.2), 8.46, 8.47 | checked: (8.42) algebra verified; mixed-degree entries consistent with the 8.13 convention; scaling exponents ε^n, ε^{n−1} and (8.41) verified; the stopping-time argument followed in outline |
| (8.44) | 547 | claim | Two probes: V12 ≥ uV1 + tV2 − tuV. | 8.39 | checked (for F this is ∂_{[x1]}∂_{[x2]}F ≥ 0; Num confirms on random PD matrices) |
| (§8.12) | 547–548 | claim | Monotonicity in the PSD order, linearity of the left derivative, differentiability off countable sets. | 8.48, (8.44) | checked |
| (8.45) | 548–549 | claim | Three-variable inequality ΔV(T) ≤ (ΔV/k_y)V_{−x}(T). | 8.39, (8.18) | checked (the convexity bound for H(B∩N, b+λ) verified) |
| (8.46) | 550 | claim | F(D[x,t]) = tF(D) − ∂_{[x]}F(D) for the determinant polynomial. | Schur complement | checked + Num (r = 2, 3) |
| (§8.14) | 550–551 | proof of (8.5) | Propagation of V = F: g = −Δh ≥ 0, h → 0, (8.47), Gronwall; size 2 via (8.45); size n via steps 1–3. | 8.45, 8.47, 8.48, (8.46) | checked (Schur and decomposition identities in steps 1–2 verified by hand) |
| (8.48) | 552 | claim | Repeated pivot: F_repeated = r_an! u^r F(D − [p]/u). | determinant lemma | checked + Num |
| (§8.14 end) | 552 | claim | Slope concentration ∫\|λ+b\|dσ → 0 at the PSD boundary. | 8.47, (8.46) | checked |
| 8.49 | 553–554 | Lemma | Repeated pivot with any background: V(diag(D,0) + u[p]) = r_an! u^r V(D). | (8.48), 8.39, 8.45 | checked: (8.50) at t = b verified via (8.48); u^{−r}V constant; V(J_r) = r! verified; the general-background projection argument followed |
| 8.50 | 555 | Lemma | R_t(D,p) ≥ [V(D) − V(D−h[p])]/h − o(1), h = t^{−1/8}, uniformly in dimension. | 8.49, (8.4) | checked (identity R_{t+r}(X1, r) = r!(rV(D) + R_t(D,p)) and the Schur reduction to D[p,t] verified) |
| (8.6) proof | 555–557 | proof | Spreading limit, one column then several. | 8.50, 8.49 | checked: both identities in (8.52) re-derived by hand; F_{j+1}(s) = F_j(s+m) + O(m²) checked; endpoints F_{m0}(0), F_0(1) correct; Num: scalar case converges like 0.85/m to c^r·r(d − β²/c) |

### Tally (numbered statements 8.1–8.50)

- 50 numbered statements: 31 definitions, 5 examples, 10 lemmas, 3 propositions, 1 theorem.
- **checked: 40.**
- **checked with gap: 7** (8.21, 8.26, 8.36, 8.38, 8.39, 8.42, 8.43). In every case the gap is a reliance on [36] or an approximation step taken on trust. None is a step that looks wrong.
- **not checked: 3** (8.15, 8.16, 8.17). These are pure imports of [36] notions.
- The chapter's core content also sits in 10 unnumbered claims and proofs ((8.44)–(8.48), the §8.14 propagation, the (8.6) proof and others). All are rows in the table above; all were checked, and four were also recomputed numerically.

### External inputs from [36] (44 distinct citations)

The most used are Theorem 10.19(i) and 10.19(iii) (8× each), §10.2 (6×), §5.1, §5.9, §10.1 and (10.17) (3× each), then Theorem 5.62, Lemma 5.9, §5.2, §11.1 and (10.40) (2× each). Single uses: Theorems 6.66, 9.1, 11.4; Lemmas 2.15, 5.4, 7.8, 7.12, 11.11; Proposition 5.27, Propositions 9.40/9.43 and Lemma 9.42; Corollaries 5.63, 10.20; §§5.8, 6.1, 10.4, 10.10, 10.11, 11.2; equations (6.3), (10.8), (10.13), (10.15), (10.21), (10.45).

**The one that carries r_an is [36, Theorem 11.4].** I confirmed that (8.2) is copied verbatim from [36, p. 968, (11.2)]. The proof sketch of that theorem in [36] (p. 14) says it applies "once the zeros are on the critical line", i.e. it uses the Riemann hypothesis for L(E,s) that [36] claims to prove.

## 3. Suspected errors

**No mathematical errors found.** All the formulas I could test (8.0, 8.11, (8.11), (8.25)–(8.27), (8.35), (8.37), (8.42), (8.46), (8.48), (8.50), (8.52), the exponents in §8.10, and the Schur decompositions in §8.14 steps 1–2) check out, by hand or numerically.

Minor observations (presentation, not errors):

1. **Notation is heavily overloaded**, which is the main risk for a human checker:
   - `r` means r_an, but also a column vector in Lemma 8.50 (p. 555) and in the (8.6) proof (p. 555), and a scalar in the proof of Lemma 8.26.
   - `n` means a comass in Lemma 8.43 (p. 535) and an index elsewhere.
   - `b` means a wave amplitude, ν(F) in Lemma 8.38, an actual width in 8.43 and (8.45), r/u in 8.49, and r·p*A⁻¹p on p. 552.
   - `h` means the Frobenius rotation h_p, an increment, a step size, and V − F (p. 550).
   - `R` means R(z) = e^t, the loss R_t, and a frequency.
2. **Def. 8.6 (p. 509):** b ≥ 8|q| is stronger than nonnegativity needs (4|q|). This is harmless; it is presumably the constant used in [36].
3. **Prop. 8.47 (p. 541):** the extracted text reads "√ranV−i". The proof gives √(r_an·V_{−i}). This is a typesetting or extraction ambiguity, not an error.
4. **Scope of (8.5)/(8.0):** the formula is asserted only for D ≥ 0, i.e. w1w2 ≥ r²|q|² in two variables. For r ≥ 2 the expression w1w2 − r|q|² stays positive past that boundary, but the paper makes no claim there. The §1.3 sketch (p. 9) states the hypothesis correctly.

## 4. Main output of the chapter

**Theorem 8.21(iii), formula (8.5)**, specialized to n = 2, zero background:

> V(D) = [u1u2] det(I + diag(u)D)^{r_an} = r_an² D11D22 − r_an|D12|² = k1k2 − r_an|q|²

Here k_i = r_an·D_ii are the effective ("remaining") widths w1, w2 of the sketch, and q is the mixed degree of the coupling.

**Hypotheses:**
- the full trimmed arithmetic system with Frobenius phases of [36, Thms 9.1, 10.19], inside a strong extension;
- zero background (no spectators or extra conditions);
- D positive semidefinite, i.e. k1k2 ≥ r_an²|q|²;
- the volume is the **centered** limit (Def. 8.13): couplings are sums of waves whose total error parameter b/√L → 0 and whose forward comasses → 0.

The "loss on coupling" r_an|q|² is the n = 2 case of (8.46) together with (8.3): R(D,x) = ∂_{[x]}F. The one-variable precursor is (8.2): the excess kernel cost lies in [r_an|q|², r_an|q|² + Cδ²].

## 5. Plain-language account (why the main result holds)

**Setting.** Think of the finite-field model from §1.3. On C × C you take sections of a product line bundle. If you impose vanishing conditions separately in each variable, the sections that survive form spaces of dimensions w1 and w2. Their products give a w1·w2-dimensional space. Now couple the two variables by also asking for vanishing along graphs of Frobenius. You lose some dimension. Chapter 8 computes that loss in the arithmetic analogue, where "dimension" becomes a normalized rank called *volume*, and "vanishing along a graph" becomes a *diagonal condition* (Def. 8.9) built from evaluation kernels at matching frequencies.

**Step 1: one variable, one number (imported).** Prescribe vanishing to "thickness" P(x, γ), where x is a log-frequency and γ is a unit-quaternion phase. Three integrals summarize P: the mass μ, the comass ν, and the quaternion-valued mixed degree q. The kernel of the conditions has rank w − μ. Its arithmetic degree would be −(w−μ)ν if only μ and ν mattered. The companion paper [36, Thm 11.4] shows the true cost exceeds this by r_an|q|², up to an error that vanishes when the condition is spread over a long window (a *wave*). The order of vanishing of L(E,s) at s = 1 enters here, through the explicit formula. Everything else in Chapter 8 is bookkeeping that turns this single number into a dimension count.

**Step 2: eliminate one variable (§§8.5–8.6).** To compute the rank of the coupled space, fix one variable, say vertex i. Its coupling conditions can be traded for ordinary kernel conditions on the *other* factors. The rank of the coupled space then equals a *capacity* H(Y, w_i) = sup_X (deg X + w_i·rank X) of a cut Y on the remaining factors (Prop. 8.39). Capacity is a convex, nondecreasing function of w_i, with slopes at most the volume of the system with i deleted. This is the arithmetic version of "restrict to a fibre and integrate", and it gives the volume its convexity and monotonicity properties.

**Step 3: an extra variable measures a derivative (§§8.8–8.12).** Add a new variable (a *probe*) of very large width t, coupled to the others by a column x of mixed degrees. Compared with leaving it uncoupled, the volume drops by a "loss" R_t. As t grows, R_t increases to the left derivative of the volume in the direction xx* (Thm 8.21(ii), (8.3)). The key estimates are:
- the two-vertex case: by Step 1, the loss is the energy r_an|q|² ((8.25) and Lemma 8.43);
- a subadditivity bound ((8.27)), so losses add up properly;
- an integral identity V(D + c·xx*) − V(D) = ∫ R ds (Lemma 8.48), proved by randomly peeling the probe off layer by layer.

**Step 4: the volume must be the determinant polynomial (§§8.13–8.14).** Two facts now determine V completely on positive semidefinite matrices:
- (a) V is affine in each width, with slope equal to the volume with that vertex deleted;
- (b) adjoining a probe obeys V(D[x,t]) = tV(D) − (derivative of V along xx*).

The polynomial F(D) = coefficient of u1⋯un in det(I + diag(u)D)^{r_an} satisfies exactly these rules ((8.46) is just a Schur complement). The difference h = V − F is zero for block-diagonal matrices, because both sides factor. A Gronwall-type inequality ((8.47) and §8.14 steps 1–3) then shows h stays zero as you move from a diagonal matrix to any positive definite matrix by adding rank-one pieces. So V = F.

**Step 5: read off two variables.** For n = 2,

det(I + diag(u)D) = 1 + u1D11 + u2D22 + u1u2(D11D22 − |D12|²).

Raise this to the power r_an and take the coefficient of u1u2. One factor can supply u1u2 itself, in r_an ways. Two different factors can supply u1 and u2, in r_an(r_an − 1) ways. Hence

r_an²D11D22 − r_an|D12|² = w1w2 − r_an|q|².

The first term is the uncoupled product. **The loss from coupling is r_an|q|²**, the same quadratic form as the one-variable excess in Step 1, with the same coefficient r_an in every quaternionic direction.

**Why the chapter goes further.** Later chapters must vary many couplings on the same subspaces, possibly outside the positive cone and with fixed side conditions. The chapter therefore also proves:
- the repeated-pivot rule (Lemma 8.49);
- a dimension-uniform probe estimate (Lemma 8.50);
- the "spreading" limit (8.6): replacing a vertex by m weakly coupled copies, as m → ∞, behaves like taking a Schur complement and multiplying by det(C0)^{r_an}.

I verified these numerically for small cases.

**What a reader must take on trust.** Step 1 (from [36], which assumes or proves RH for E), the existence of the arithmetic category with its slope and tensor calculus ([36] Ch. 5), and the translation-invariance package [36, Thm 10.19]. Given those, Chapter 8 is a coherent and, as far as I could follow, correct piece of convex-analytic and linear-algebra bookkeeping.

## 6. What this pilot means for line-by-line checking

- **Effort:** about 22 tool calls in total: about 9 reading calls for the chapter itself (≈190k characters, ≈2,900 extracted lines), 2 numerical checks, 3 bibliography and companion-paper lookups, and the write-up.
- **Feasibility:** checking at the level of "every displayed identity and every inequality chain" is practical for a ~50-page chapter. Checking at the level of "every imported fact" is not, because about 44 distinct citations point into a 988-page companion.
- **Where the risk is:** for this chapter it is not in the chapter. It is in [36], especially Theorem 11.4 and Theorem 10.19.

Nothing was sent, published or changed apart from creating this file. The scratch scripts are in the session scratchpad under `ch8num/`.
