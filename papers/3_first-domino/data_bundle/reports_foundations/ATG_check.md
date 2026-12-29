# Check of OpenAI, "Arithmetic tensor geometry" [ATG] (104 pp., dated 9 Dec 2026): the parts cited by the RH preprint (erh384.pdf)

**Verdict: no errors found in what I checked.** Every result the RH preprint cites from [ATG] is either correct as far as I could follow it, or is cited only for comparison or background. None of these citations carries weight in the RH proof: where the RH preprint needs a result, it proves its own version. The serious external dependency is [32] = OpenAI, *Euclidean geometry in the asymptotic spectrum of tensors* (= [Geom] in the RH preprint). [ATG] imports from [32] the existence of Euclidean spectral systems, joint convexity, CAT(0) and the copy bound. I did not check [32] here.

Source: `scratchpad/openai_math/atg.pdf`. PDF page index i equals printed page i+1, so there is no offset. The text was extracted with pymupdf, and pp. 77 and 93 were rendered as images to read superscripts. Test scripts: `<scratch>\atgtests\testA.py`, `testB.py`, `testB2.py`.

Version note: the RH preprint's bibliography cites "OAI:Arithmetic-tensor-geometry-**December-11**-2026", but the PDF I checked is dated **December 9, 2026**. All the section and theorem numbers the RH preprint cites exist in this version and match in content, so the gap looks harmless. It is still a version mismatch.

---

## 1. Cited results: statement, use in the RH preprint, status

| Citation in RH preprint | Exact content in ATG | How RH uses it (RH page) | Status |
|---|---|---|---|
| [ATG, §§1.1 and 3.1] | A tensor restriction applies a separate linear map at each point (factors at a point are grouped). X ≤ Y if a product of local maps sends Y to X (pp. 2, 7). | Definition of "tensor restriction" (p. 10). | **Checked**: these are definitions and they match the RH usage. |
| [ATG, Theorem A.1] | For a subgroup code C ≤ ∏A_j and any ordinary spectral system H on a Euclidean flat over any field F: H(T_C;x) = (√(2π)/2)·E_g ∫ log₂ r_T({j: g·x_j>t}) dt, with r_{T_C}(S)=|π_S C||π_{S^c}C|/|C| (p. 92). | An *explanation* of why the baseline cancels ("one can see why from…", p. 37). RH then does its own calculation for shares. | **Checked, relative to imports from [32]** (see §2). Numerical tests pass. |
| [ATG, §A.1, (A.3)] | Copying a q-valued readable label from P to V raises H by at most [δ(P∪V)−δ(P)] log q (p. 93). This restates Cor. 4.1 (4.1) = [32, Prop. 5.2]. | Context for Lemma 6.1 (Reveal), p. 38. RH gives **its own interpolation proof** (pp. 38–39), using [Geom, Lemmas 2.1, 2.3]. | **Not checked inside ATG**: it is imported from [32]. Not load-bearing for RH. |
| [ATG, App. B, Theorem B.1] | Scored exterior powers: lim M_n/n = E max_B Σ_{i∈B}(t_i+x_i·Z), with Z rotation-invariant and logistic in every direction, and 0 ≤ nF−M_n ≤ s∆_x ln(n+1) (p. 97). | "For comparison" (p. 45). | **Checked, relative to [32] imports.** Numerical tests pass. |
| [ATG, §B.2] (shear) | Proof of Lemma B.3 (B.3): the shear (a,b)↦(a+b,b) on V⊕V (p. 99). | "Compare the shear…" (p. 49). | **Checked.** Comparison only. |
| [ATG, §§B.3–B.5] | Common segment (Lemma B.4), logistic law (Lemma B.5), lifting to bases (Prop. B.6). | "As in the exterior algebra calculation…": RH copies the method, not the result (p. 51). | **Checked.** Template only. |
| [ATG, §B.4] | The Hahn–Banach/Riesz supporting-measure argument, with a Bryant–Tupper remark (pp. 100–101). | "For a related argument … see" (p. 52). | **Checked.** Comparison only. |
| [ATG, §16.1] | Bini interpolation: if V(z) has a value bound for z≠0, the lowest coefficient V₀ obeys the same bound, because V₀^{⊗k} is recovered from kD+1 evaluations, with per-copy excess ∆log(kD+1)/k → 0 (p. 76). | Reference for "tensor powers before interpolation" (p. 83). | **Checked.** Standard technique, correctly stated. |

**Bottom line for the RH proof:** no RH step depends on an unproved or wrong ATG statement within this range. The RH preprint itself relies on [Geom] (Lemmas 2.1, 2.3, Prop. 5.2) for the same ingredients that ATG imports.

### Extra item requested: [ATG] Theorem 5.8 (cited by [ACH] for the existence of the Euclidean spectral functional H)

- **Statement (p. 16):** "For every positive integer d there is a modular spectral d-flat." A modular spectral point is an ordinary spectral point over Q that is also monotone for the two-error comparison ⪯_M (Def. 5.1, p. 12). So a modular flat is in particular an ordinary Euclidean spectral flat over Q. The proof of Theorem 1.1 (p. 74) extends it to C by Prop. 3.1, compactness and Thm 4.2.
- **Proved in ATG or imported?** It is **proved in ATG**, in Part III (§§9–15, pp. 34–74), by induction on dimension:
  - The base case is Prop. 5.7 (a modular spectral line).
  - The step goes by contradiction. If the (k+1)-flat is missing, Prop. 5.7 gives a uniform cube-exclusion gap. Sections 9–15 turn that gap into a compressed network computing the identity on rails, which violates Corollary 8.5 (Part II, from Thm 8.1) in dimension k (p. 74).
- **But the proof is an adaptation of [Geom].** ATG says so itself: "We use the coordinate frame, trivalent networks and compression, routing and diagonal argument of [32, Sections 8–16]" (p. 34), and "The induction adapts the construction and parts of the exposition of [32, Sections 2–16]" (p. 4). It also imports from [32]:
  - Lemma 5.6 (cube filling = [32, §4.4]);
  - Theorem 3.4 (CAT(0)), used in Prop. 5.7;
  - Prop. 3.3 (ultralimits, completion);
  - Lemma 3.2 (joint convexity).
  Lemma 5.3 uses Strassen's theorem in the Wigderson–Zuiddam form [44].
- **For ordinary (non-modular) systems over an arbitrary field**, ATG cites [32, Theorems 1.1 and 5.3] directly (App. A, p. 92; App. B).
- **Status: not checked.** The proof is about 40 pages outside my range, and its building blocks come from [32] and from Part II (Thm 8.1, Cor. 8.5), which I also did not check. An [ACH] citation of ATG Thm 5.8 therefore rests on ATG Parts II–III plus [Geom]. It is *not* a self-contained proof inside ATG.

---

## 2. Item-by-item register

Status key: **C** = checked (I followed every step); **CG** = checked with a gap (the gap is named); **NC** = not checked (reason given). "Ext" = external input.

### Introduction and Part I (pp. 1–11)

| # | Item (page) | Plain sentence | Dependencies | Status |
|---|---|---|---|---|
| 1 | §1.1 definitions D_I(d), w(Y), ∆ = half-perimeter (p. 2) | One shared index costs (half the perimeter of its points' hull) × log₂(size). | none | **C** |
| 2 | Theorem 1.1 (pp. 2–3) | Planar spectral functionals exist, and the two-error estimate (1.1) holds. | Thm 8.1 (Part II), Thm 5.8 (Part III), [32] | **NC**: proof is in Parts II–III. Not cited by RH. |
| 3 | Corollary 1.2 (p. 3) | Approximating Y^{⊗n} with both errors costs at least n·w(Y) − o(n). | Thm 1.1, (3.2) | **C** (given Thm 1.1) |
| 4 | Triangle example, 3n/2 bits (pp. 1, 3) | Sharing n bits among the three vertices of a unit triangle costs 3n/2 − o(n). | Cor. 1.2 | **C** |
| 5 | Little Coppersmith–Winograd tensor U (p. 3) | All cut ranks equal d, yet P(U) ≤ log(d−1) + 1.5 log 3 < w(Y) = 1.5 log d for large d. | (3.2), [14], [12] | **C**: cut ranks verified numerically for d=3,4,5. The bound beats w(Y) only for d ≥ 25 (computed). The paper claims only that the gap tends to infinity, which is correct. |
| 6 | Flattening rank of a product of shared indices = r (p. 6) | Rank across a cut = product of the sizes of the crossing indices. | [45] (comparison only) | **C** |
| 7 | Theorem 2.1 (p. 6) | Rank lower bound for Z when Y = Z + G + E. | elementary | **C**: every step followed. 1,992 randomized instances, 0 violations. |
| 8 | Gaussian cut integral (p. 7) | The normalized Gaussian average of log cut ranks gives Σ∆ log d. The width of a planar set is half its perimeter. | [9], [45] (attribution only) | **C**: Monte Carlo agrees with the half-perimeter to about 0.2%. |
| 9 | Points 0, 1, 2 example (p. 7) | The cut integral is not subadditive enough for a trace: 2 log(d+1) > log d + 2. | none | **C** (numerical) |
| 10 | §3.1 restriction, spectral point (pp. 7–8) | Spectral points are monotone semiring homomorphisms, with 1 ≤ φ ≤ rank. | Strassen [40] | **C** (definitions and the bounds) |
| 11 | Proposition 3.1 (p. 8) | Spectral points form a compact space; strict domination gives X^n ≤ C·Y^n; field extension preserves values. | [32, Lemmas 2.2–2.3], [39], [40] | **CG**: compactness checked. The other two claims are Ext, not checked. |
| 12 | §3.2: δ, H(D_S(q)) = δ log q, triangle inequality, diam ≤ δ ≤ tree length (p. 8) | Basic distance properties of spectral functionals. | none | **C** |
| 13 | (3.1) (p. 8) | Moving an index costs distance × log(dimension). | none | **C** |
| 14 | (3.2) (p. 9) | H(Σ T_j) ≤ max H(T_j) + δ(S) log l. | additivity on direct sums ([32, §2.2]) | **C** (given the cited additivity) |
| 15 | Lemma 3.2 (p. 9) | Joint convexity along geodesics. | [32, §2.3] | **NC** (Ext) |
| 16 | Proposition 3.3 (p. 9) | Geodesic extension; ultralimits preserve spectral structure. | [32, Prop. 3.3, Cor. 3.4] | **NC** (Ext) |
| 17 | Theorem 3.4 (p. 9) | Complete geodesic spectral spaces are CAT(0). | [32, Thm 4.3, 4.1], [13], [22] | **NC** (Ext) |
| 18 | Corollary 4.1, (4.1) (p. 9) | Copy bound (δ(A∪B) − δ(A)) log q. | [32, Prop. 5.2], [29], [30], [26] | **NC** (Ext) |
| 19 | Corollary 4.1, (4.2) (pp. 9–10) | Entropy lower bound from readable blocks. | (4.1) | **C** (given (4.1)) |
| 20 | Translations and dilations (p. 10) | H is translation-invariant on a flat; H(tx)/t is monotone in t and has a homogeneous limit. | Lemma 3.2 | **C** (given Lemma 3.2) |
| 21 | Theorem 4.2 (pp. 10–11) | On convex regions of flats, δ = mean width W. | Prop. 3.3, [32, Thm 5.3], (4.1), (3.1) | **CG**: the reverse-inequality argument was followed in full. The first-variation limit lim δ(y+hE)/h = W(E) rests on [32, Thm 5.3] via ultralimits (Ext, p. 11). |
| 22 | Lemma 4.3 (p. 11) | 2δ(abc) ≤ d(ab) + d(bc) + d(ca), via Behrend extraction. | [32, §5.1], [6] | **C** (given the standard n^{2−o(1)} extraction) |

### Section 16.1 (pp. 75–78)

| # | Item | Plain sentence | Dependencies | Status |
|---|---|---|---|---|
| 23 | (16.1) | P of a product of shared labels = Σ ∆(R_j) log d_j. | Thm 1.1 systems | **C** |
| 24 | (16.2) | Sum rule P(ΣV_j) ≤ ∆ log Σ 2^{P(V_j)/∆} ≤ max + ∆ log m. | additivity of φ_S | **C** |
| 25 | Moving an index (p. 76) | Moving costs l·log d. | (3.1) | **C** |
| 26 | Laurent coefficient / Bini interpolation (p. 76) | The lowest coefficient inherits the value bound in the limit k→∞. | [39], [43], [30], [8], [11] (attribution) | **C** |
| 27 | Definition 16.1 and the network paragraph (pp. 76–77) | Polynomial certificate: a family whose P bound holds at every complex assignment. Wire networks are certificates. | none | **C** |
| 28 | Lemma 16.2 (pp. 77–78) | Modular obstruction: no decomposition of X^{⊗t} into low-value certified terms plus both errors. | (1.1) = Thm 1.1 | **C** (given Thm 1.1). Checks: s = ⌈2^{J^C}⌉ (read from the rendered page); exponents in [−ds, ds]; at most 2ds+1 interpolation points; P(Z₀) ≤ t(w − g/2) + 3(log m + log(4ds+2)) ≤ tw − 47tg/100 + poly + O(log t), where the 47 comes from 1/2 − 3/100; lower bound tw − O(1) since α, β = J^{−ω(1)}. Minor: the tail bound "2^{−b} max‖·‖" omits a geometric-series factor ≤ 2 (harmless). |

### Appendix A (pp. 92–96)

| # | Item | Plain sentence | Dependencies | Status |
|---|---|---|---|---|
| 29 | Theorem A.1 (p. 92) | For abelian code tensors, every flat system equals the Gaussian cut integral. | Prop. A.5, (A.7), [32, Thms 1.1, 5.3] (existence) | **C** (given Ext). Numerical: Monte Carlo of (A.1) vs (A.4) on a 16-word code: 0.997 vs 1.009. |
| 30 | (A.7) rank formula (p. 96) | Cut rank = |π_S C||π_{S^c}C|/|C|, over every field. | none | **C**: 8,736 random tests (codes in products of Z/2, Z/3, Z/4, Z/6; ranks over Q, GF(2), GF(3), GF(5)), 0 failures. |
| 31 | (A.2) (p. 93) | H(T;x+y) ≤ H(T;x) + limsup H(T;my)/m. | Lemma 3.2, (3.1) | **C** (given Lemma 3.2) |
| 32 | (A.3) (p. 93) | Copy bound. | Cor. 4.1 / [32, Prop. 5.2] | **NC** (Ext) |
| 33 | Lemma A.2 (pp. 93–94) | Extruding a code along a segment v adds exactly ‖v‖ log|C|. | (A.2), (A.3), Prop. 3.1 (field extension), §16.1 interpolation, Thm 4.2 | **C** (given Ext). Every step followed: the chain and difference map is a bijection on C^n; simultaneous triangularization of the commuting P_a; degeneration by diag(t^{m−1},…,1); characters extend from C to ∏A_j over the algebraic closure; copying ℓ costs ≤ δ(K) log m, so O(1). Notation clash: the "b" in the overhead δ(S) log(bk+1)/k is not the denominator b of §16. |
| 34 | Corollary A.3 (p. 94) | Zonotope extrusion adds δ(Z) log|C|. | Lemma A.2, (A.3), Thm 4.2 | **C** |
| 35 | Lemma A.4 (p. 94) | Successive digits readable from single symbols parametrize C. | none | **C**. The worked example (2,2)/(4,1) checks out. |
| 36 | Submodularity of f = log|π_S C| (p. 94) | Greedy increments shrink. | none | **C**: 0 violations in random tests. |
| 37 | Proposition A.5 (pp. 94–96) | H_C(x) = √(2π) E Σ_j a_j(g)⟨g, x_j⟩. | Cor. A.3, Lemma A.4, (A.3), (A.5) | **C**. Gathering and distributing both followed. The limits (A.5) and h_{Q_{v,j}} = u_j on Γ_v were checked, as was the dominated convergence. |
| 38 | (A.4) ⇒ (A.6) ⇒ (A.1) (p. 96) | Lovász extension identity plus symmetry under g → −g. | [2] (standard) | **C**: pointwise identity verified numerically, max error 1.8e−15 over 200 random cases. |
| 39 | Entanglement-entropy remark (p. 96) | Equal Schmidt coefficients; literature pointers. | [21], [36], [38] | **NC**: a side remark, not used. |

### Appendix B (pp. 97–103)

| # | Item | Plain sentence | Dependencies | Status |
|---|---|---|---|---|
| 40 | Theorem B.1 (p. 97) | Scored exterior powers: a limit formula with a logistic random vector, plus the finite-n error bound. | Lemma B.2, Prop. B.6, [32, Lemma 5.1, Thm 5.3] | **C** (given Ext) |
| 41 | Two-copy example, F = ln 2 (p. 97) | ∫₀^∞ (1+e^u)^{−1} du = ln 2; M_1 = 0. | none | **C** (numerical; nF − M_n stays within the bound for n up to 100) |
| 42 | Rank-two example (p. 98) | Every pair is a basis except {1,3}. | none | **C** |
| 43 | Shear minors formula (p. 98) | det[(I)_U | A_S] = (−1)^{ΣU − C(|U|+1, 2)} det A_{U^c, S}. | Laplace expansion | **C**: 1,000 exhaustive cases for n = 1–3, 0 failures. |
| 44 | Lemma B.2 (p. 98) | M_n is superadditive, the limit exists, and (B.2) holds. | (3.1), ordinary-sum bound | **C**. The block sign (−1)^{Σ_{i>j} k_i l_j} was verified numerically (27 cases, 0 failures). |
| 45 | Reduction to homogeneous systems (p. 99) | Dilation limits sandwich the system. | Lemma 3.2, [32, Lemma 5.1] | **C** (given Ext) |
| 46 | §B.2 properties of Φ (p. 99) | Convex, homogeneous, translation adds rh, monotone, basis-invariant, additive on independent summands. | Lemma 3.2 | **C** |
| 47 | Lemma B.3, span rule and (B.3) (p. 99) | Adding a column in the local span changes nothing; Φ is submodular. | local transpose substitution | **C** |
| 48 | §B.3 subadditivity and continuity (pp. 99–100) | Minkowski subadditivity; Hausdorff continuity. | convexity | **C** |
| 49 | Lemma B.4 (p. 100) | Adding a common segment, zonotope or ball adds rΦ₁(S). | (B.3) | **C** |
| 50 | Lemma B.5 (pp. 100–101) | Φ₁(K) = E h_K(Z,1), with Z logistic. Includes Φ₁(segment) = ln(1+e^{−z}). | Hahn–Banach, Riesz, Lemma B.4 | **C**: E(v·Z − z)₊ = ln(1+e^{−z}) and the tail were checked by Monte Carlo. |
| 51 | Realization Z = (2Σξ_j/j²)^{1/2} G (p. 101) | Normal scale mixture with logistic projections. | Euler product, [4] | **C**: ∏(1+u²/j²)^{−1} = πu/sinh(πu) to 6 digits; tails match. |
| 52 | Proposition B.6 (pp. 102–103) | Lifting to a max-weight basis via a common zonotope and the greedy rule. | (B.3), Lemma B.5, [16] | **C**. ℓ_S convexity checked: 0 violations in 6,000 random line tests. Greedy integral identity: 0 violations in 500 tests. |
| 53 | Completion of Thm B.1 (p. 103) | Both homogeneous limits give the same expectation. | above | **C**. Two-point test of (B.1)/(B.2) with the list e1, e2 \| e1, e1+e2 for n ≤ 5: M_n/n < F and nF − M_n ≤ 4 ln(n+1) for three score vectors (M_n computed from exact ranks). |

### References (pp. 103–104)

The references were read and not checked against the outside world. The internal and external inputs that matter:

- **OpenAI preprints [29]–[35].** [32] (*Euclidean geometry in the asymptotic spectrum*) is essential: it supplies Lemma 3.2, Prop. 3.3, Thm 3.4, (4.1)/(A.3), Lemma 5.6 and the existence of flat systems. [31] is cited only for attribution in App. B. [30] and [33] are cited in §16.1 and §1.1.
- **Other 2026 items I could not verify:** [13] Claude (Anthropic) 3-SAT preprint (used by Thm 3.4 via [32]); [22] Khoruzhii; [26] Lü; [38] Song–Cao; [45] Zhou; [10] Bryant–Tupper v3 (2026); [44] Wigderson–Zuiddam, Bull. AMS 2026; [11] CHNVZ, STOC 2025.

---

## 3. Counts and suspected errors

- **Items examined:** 53 (plus Theorem 5.8).
- **Checked (C):** 40, of which several hold "given" an external input, as marked.
- **Checked with gap (CG):** 2. #11 Prop. 3.1 (strict-domination and field-extension parts rest on [32]); #21 Thm 4.2 (first variation rests on [32, Thm 5.3]).
- **Not checked (NC):** 11 + Theorem 5.8. Thm 1.1; Lemma 3.2; Prop. 3.3; Thm 3.4; (4.1); (A.3); the entropy remark; and the [32]-imported pieces counted in the rows above. Theorem 5.8 is a roughly 40-page Part III proof.
- **Suspected mathematical errors:** **none.**
- **Minor or editorial issues:**
  1. Version mismatch: RH cites ATG of 11 Dec 2026; the file is dated 9 Dec 2026.
  2. p. 78: the tail bound omits a factor ≤ 2 from the geometric series (harmless).
  3. p. 93: "b" is reused for the interpolation degree, clashing with the denominator b of §16 (notation only).
  4. p. 3: the little Coppersmith–Winograd upper bound beats w(Y) only from d = 25 on. The paper's "the gap tends to infinity" is correct, but the example is asymptotic.
- **Observation, not an error:** over a field of characteristic 2, the parity-code tensor Σ e_a⊗e_b⊗e_{a+b} is the W tensor. Its slice pencil is non-diagonalizable, the hyperdeterminant is 4 ≡ 0 mod 2, and I found an explicit basis change. Theorem A.1 therefore implies that every characteristic-2 Euclidean flat system gives W the GHZ value 3/2 at a unit equilateral triangle. At three points alone, there exist spectral points (for example, extensions of Strassen's support functional with θ = (1/3, 1/3, 1/3)) that give W a value of about 1.377 there. So Theorem A.1 implies that no characteristic-2 flat system restricts to such a point. I found no contradiction, but this is a strong, checkable consequence that can be tested against the constructions in [32].

---

## 4. Plain-language account (about one page)

**What [ATG] does.** Picture each slot of a multi-index array (a "tensor") sitting at a point in a plane. If one summation index is shared by several slots, the paper charges a cost: half the perimeter of the points that share it, times the number of bits in the index. Two points one unit apart cost 1 per bit. Three corners of a unit triangle cost 1.5 per bit. The paper's main theorem (Theorem 1.1) says you cannot get around this cost by cheating with two kinds of error at once: a small error and a huge error made of multiples of 2^q. This is what a number-theoretic "field trace" argument needs, and Part IV (Section 16) applies it to approximation at different places of a number field.

**What I checked.** Only the pieces the RH preprint cites, plus everything they depend on inside [ATG]:

- **Appendix A.** For tensors built from subgroups of finite abelian groups ("codes"), every admissible cost functional gives the same answer: the Gaussian average of log cut ranks. I followed the proof completely. The cut-rank formula passed 8,736 computer tests over several fields, and the averaging identity matched to rounding error.
- **Appendix B.** For a tensor built from determinants (exterior powers) with scores, the growth rate equals the expected best basis weight under a random logistic direction. I followed the proof completely. The logistic law, the sign formulas, the convexity step and a small exact case all check out numerically.
- **Section 16.1.** The standard "Bini interpolation" trick and the arithmetic of Lemma 16.2 are correct, given Theorem 1.1.

**Where the real weight sits.** Almost all of [ATG]'s geometric machinery comes from an earlier OpenAI preprint, [32]/[Geom]. That machinery includes:
- the existence of Euclidean cost functionals;
- the convexity and curvature (CAT(0)) results;
- the copy bound.

The main theorem (Theorem 1.1) and the existence theorem for its two-error version (Theorem 5.8) are proved in [ATG] Parts II–III (about 70 pages). Those proofs adapt [Geom]'s construction and rely on [Geom]'s results. I did not check those parts. Theorem 5.8, which [ACH] cites, is therefore proved in ATG, not merely imported, but it is not independent of [Geom].

**What this means for the RH preprint.** Its ATG citations are explanatory or comparative. Where it needs a fact (for example, the copy bound in its Lemma 6.1), it proves its own version or cites [Geom] directly. Nothing in this check finds a hole in the RH proof. Nothing in it confirms the RH proof either: whether the RH proof stands depends on [Geom] and on the RH preprint's own arguments, which are checked separately.
