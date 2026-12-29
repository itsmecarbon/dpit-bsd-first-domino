# [Geom] check, Introduction + Part I + Part II (pp. 1–53)

**Verdict: Part I (pp. 7–28) held up under a careful line-by-line read. I found no mathematical error, and every result the ERH paper cites from [Geom] is in Part I and was followed step by step (two steps with located gaps, listed below). Part II (pp. 29–53) is a long conditional construction inside a proof by contradiction. Its local lemmas check, but its central routing result (Proposition 9.3 / Theorem 9.2) was only read, not verified. Theorem 1.1 as a whole depends on Theorem 1.2, whose proof ends in Part III (outside my range). [Geom] does not construct the Euclidean functional H explicitly. It proves H exists by compactness, conditional on Thm 1.2 (see §0).**

Source: OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", 24 Nov 2026, 86 pp. (`root379.pdf`). Printed page numbers equal PDF page numbers (offset 0). Scripts for the numerical tests are in `<scratch>\geomcheck\` (`checks.py`, `prop52.py`, `wick.py`).

Status keys: **checked** = I followed every step. **checked with gap** = followed except for the step named. **not checked** = reason given. Nothing is marked checked unless I followed it.

---

## 0. Priority question: does [Geom] actually construct the Euclidean functional H?

**Short answer: no explicit construction. [Geom] gives a non-constructive existence proof whose key input, Theorem 1.2 (Euclidean flats of every dimension, in particular a plane), is proved only by contradiction across Parts II–III. I could follow the part that derives the values once a flat exists. I could not follow the existence proof in full.**

Where each piece sits:
1. **Values are forced, given a flat (Part I, Thm 5.3, pp. 25–26). Followed and checked.** If R^D sits isometrically in a spectral space, then *every* finite V ⊂ R^D, including 4 or more points and any polygon, has shared-bit price exactly W(V). The proof does not compute a functional. It shows that any system with Euclidean wire lengths on a whole flat must give mean width: triangles via the Behrend restriction and Prop 5.2, then Minkowski additivity, then density of triangle support functions (Lemma 5.4). This is a uniqueness/forcing statement. It produces no example.
2. **One system on Hilbert space, given flats in all dimensions (Thm 6.1, pp. 27–28). Followed and checked.** H is defined as a limit along a subnet (compactness of Π[0, Σb_i‖x_i‖]) of prices pulled back by near-isometries into flats R^N. That is again existence by compactness, with no formula.
3. **Existence of the flats (Thm 1.2). Not established by anything I could verify.** Part I gives a 1-flat (a line) unconditionally (p. 30: flattening rank plus geodesic insertion plus ultralimit). A 2-flat (the plane ERH needs) is not obtained by any construction. Part II assumes a largest flat dimension k ≥ 1 and builds routing gadgets (§§7–10). Part III (§§11–16, not my range) is supposed to reach a contradiction (p. 84: "Spectral flats over each finite field therefore have unbounded dimension… Completion of the proof of Theorem 1.1"). So even the planar case, k = 1, rests on the whole of Parts II–III. In Part II I checked the local lemmas but not the central Prop 9.3 / Thm 9.2 or Lemma 10.5.
4. **Relation to known functionals.** [Geom] does not claim that any known functional (quantum functionals, support functionals) has these values. Its intro (p. 2–3) explains why averaging cut ranks fails, using the square example, which I verified. Nothing in pp. 1–53 exhibits a spectral point with mean-width values on 4+ planar points. Those values follow only through steps 1–3.

**Consequence for the ERH paper.** ERH takes its H from [ACH, Theorem A.1] (ERH p. 11; ERH Thm 4.2 proof), not from [Geom] Thm 1.2. So whether a planar Euclidean functional exists is decided by ACH's construction (another agent's check), or by [Geom] Part III if ERH's "[Geom]" / "[Geom, Theorems 1.1 and 5.3]" citations on p. 10 are meant literally. [Geom] Part I only says what such a functional must look like once it exists.

## 1. Main theorem (Theorem 1.1, p. 2): go (stated exactly; proof location mapped)

**Statement.** Let k be any field and K any real Hilbert space. There is a compatible assignment H(T; x) to every tensor over k and every placement x = (x1,…,xr) of its indices in K such that:
1. A binary wire between u, v costs ‖u − v‖. More generally H(∆_S(q)) = W(S) log2 q for every nonempty finite S ⊂ K and integer q ≥ 1, where W(S) = √(2π) E max_{s∈S}⟨g, s⟩ (g standard Gaussian in the span; normalised so that a segment has W = its length).
2. For each finite S ⊂ K of positive diameter there is a Strassen spectral point F_S with H(T; x) = W(S) log2 F_S(T) for every tensor placed in S (indices grouped by site, trivial factors at unused sites). "Compatible" means enlarging S does not change H(T; x).
3. For nonzero T, H(T; x) depends on x only through the labelled distances ‖xi − xj‖, and H(T; tx) = tH(T; x) for t ≥ 0.

**Where each part is proved.**
- Existence of one system on all of K, isometry invariance and homogeneity (item 3, and the spectral-point form in item 2): **Theorem 6.1** (pp. 27–28), *assuming* spectral flats of every finite dimension exist over k.
- The shared-label formula (item 1): **Theorem 5.3** (p. 25) on each finite-dimensional flat, transferred to K at the end of §6 (p. 28).
- The hypothesis of Theorem 6.1, "flats of every finite dimension exist over every field": **Theorem 1.2**, proved by contradiction across Part II (§§7–10, pp. 29–54) and Part III (§§11–16, pp. 54–84). The text says so explicitly (p. 28: "Theorem 1.2, whose proof concludes in Section 16, supplies the hypothesis of Theorem 6.1").

So **Theorem 1.1 is unconditional only if Theorem 1.2 is correct.** Part I proves "if flats exist, then the prices are mean widths, etc." unconditionally.

**What the ERH paper actually needs.** The ERH paper gets its functional H from **[ACH, Theorem A.1]** (ERH p. 11 and Lemma/Theorem 4.2 proof: "Apply [ACH, Section A1, Theorem A.1(1)–(3)]"), not from [Geom, Theorem 1.2]. Its [Geom] citations are all to Part I (list in §3 below). So any risk in Parts II–III of [Geom] does **not** reach the ERH paper through these citations. One exception to flag: ERH p. 10 writes "H denotes the geometric tensor functional in characteristic zero [Geom]" and cites "[Geom, Theorems 1.1 and 5.3]" for the triangle example. If that is read as relying on Theorem 1.1's existence claim, it pulls in Part III. Its Section 4 suggests ACH is the intended source, and that is for the ACH checker to confirm.

---

## 2. Item-by-item table

### Introduction (pp. 1–6)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| Gaussian formula for W(S) (p. 1) | Mean width = √(2π)·E max⟨g,s⟩, translation-invariant, segment gets its length | — | **checked**, numerically too: segment of length 3 → 2.9986; translation invariance is immediate |
| Thm 1.1 (p. 2) | See §1 | Thm 1.2, 5.3, 6.1 | Statement recorded; proof status = status of 5.3, 6.1 (checked) and 1.2 (Part II not fully checked, Part III outside range) |
| Fig. 1 claim "common bit on triangle costs P/2, three wires cost P" (p. 2) | Shared label on a triangle costs half its perimeter | Thm 5.3 | **checked**: Monte Carlo W(3-4-5 triangle) = 6.005 vs P/2 = 6; same value after embedding in R^5 (6.0007) |
| "Copy anywhere on segment joining two copies costs nothing" (p. 2) | Follows from Prop 5.2 + Thm 5.3 (hull unchanged) | Prop 5.2, Thm 5.3 | **checked** (p. 27 argument) |
| Square example §1.1 (pp. 2–3) | Averaging log-ranks over two cuts is not additive | — | **checked** numerically: ranks U (2,1), V (1,2), U⊕V (3,3); geometric means √2, √2, 3 vs 2√2 for additivity |
| "Averaged-cut metric violates (4.5)" (p. 3) | Rescaled Hamming square fails the 4-point inequality | (4.5) | **checked**: diagonals² sum = 2 > sides² sum = 1 |
| "Sum of m alternatives costs ≤ max + W(S) log m" (p. 3) | Ordinary sums | (2.3) | **checked** |
| Thm 1.2 (p. 3) | Spectral flats of every finite dimension exist over every field | Parts II–III | **not checked**: proof ends in Part III (other agent); Part II status below |
| Proof-strategy summary (pp. 3–5) | Overview only | — | Read; no claims beyond the body |

### Part I, §2 The calculus of prices (pp. 7–11)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| §2.1 definitions (p. 7) | Spectral point: monotone under restriction, multiplicative on ⊗, additive on ⊕, F(0)=0, F(1)=1; price H = log2 F; spectrum compact | Strassen [37] | **checked** (compactness: closed subset of Π[0, R(T)]) |
| §2.2 H(∆_S(q)) = δ(S) log2 q (pp. 7–8) | Diagonal prices scale with log q | — | **checked** |
| (2.1) diam(S) ≤ δ(S) ≤ tree length (p. 8) | Shared-bit price is between diameter and any Steiner/spanning tree | wire contraction | **checked** |
| (2.2) transport bound (p. 8) | Moving index i changes price by at most d(xi,yi) log qi | — | **checked** |
| Definition of spectral space (p. 8) | Metric space with compatible prices; scale δ(S) | — | **checked** (definition) |
| "Normalization on subsets" (p. 8) | Restricting a spectral point on J to S ⊂ J and taking the 1/δ(S) power gives a spectral point on S | binomial block argument | **checked**: blocks U^j V^{n−j} ∆_S(C(n,j)) sandwich, the (n+1) factor vanishes after the 1/(en) power; e = 0 case via rank bound |
| (2.3) ordinary-sum bound (p. 9) | H(ΣTi) ≤ δ log Σ 2^{H(Ti)/δ} ≤ max H + δ log #terms | additivity | **checked** |
| **Lemma 2.1** (p. 9) Closure at a fixed placement | A price upper bound on a set A of tensors extends to its Zariski closure | (2.3); [11, Cor 2.4] for geometric closure | **checked**: span of U^{⊗n}, U∈A, is a closed linear subspace containing the closure's n-th powers; its dimension ≤ C(n+D−1, D−1) is polynomial in n; (2.3) + divide by n |
| §2.3 limits (p. 9) | Completion and pointed ultralimits of spectral spaces are spectral spaces | (2.1), (2.2) | **checked** (scales bounded above and below by (2.1)) |
| **Lemma 2.2** (pp. 9–10) Strict spectral comparison | If F(X) < F(Y) at every spectral point, some integer K has K·Y^m ≥ X^m for all m | Strassen [37]; Kadison–Dubois-type separation (proof self-contained) | **checked**. Steps followed: Archimedean bounds 0 ≤ t/s ≤ t; separation by a positive Q-linear functional via transfinite one-step extension; extreme point by lexicographic minimisation; multiplicativity from extremality with u = s/(1+s), v = 1/(1+s) (verified u, v ≥ 1/(r+1)); uniform margin b by compactness; clearing denominators and the "trade q times" catalytic step (verified algebraically). This is the standard Strassen/Zuiddam/Fritz result; the paper's proof is correct as written. |
| **Lemma 2.3** (pp. 10–11) Field change | For k ⊆ K, spectral points over K and over k have the same joint values on k-tensors | Lemma 2.2, Zariski's lemma | **checked**: separating polynomial → two tensors Y, X; Lemma 2.2 over K; specialise the coefficients to a finite extension L/k; a k-functional L → k with 1 ↦ 1 writes X^{mn} as a sum of ≤ [L:k]^{|J|} restrictions of (CY^m)^{⊗n}; the count does not grow with n, so the n-th root removes it |

### Part I, §3 Geodesic extension (pp. 11–16)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| **Thm 3.1** (pp. 11–13) Exact extension | A new party can be inserted at any split λa+λb = d(a,b) of a distance, or at an optimal star centre, without changing any old value | Lemma 2.2, compactness | **checked with gap**. Followed: the upper bound on contractions (rank ≤ 2^{min(u,v)} matrix; star contraction gives arbitrary tensor), sharpness C_m^{1/m} → f(M) for balanced/star monomials, and the separation argument: variants M_j, the choice (1+δ)^e > 8s gives c_jF′(M_j) > LF′(M) at every F′, then Lemma 2.2 and a contradiction from Σc_j f(M_j) < Lf(M)/2. **Gap:** I did not re-derive in full that every branch of the expanded right-hand side, after the covector is pulled back through the restriction at p, is bounded by its monomial target "without a factorization assumption on ξ" (p. 13, lines 1–6). The argument given is plausible and I found no counterexample. The infinite-space version (p. 13, ultralimit) was read and is fine. |
| (3.2) DjLi + LiDj = δij (p. 13) | Canonical anticommutation on the exterior algebra, valid over Z | — | **checked** |
| (3.3) level ratios (p. 13) | Choose level b so that R±/R = Q^{±s+o(1)} | — | **checked** analytically ((Q−b)/(b+1), b/(Q−b+1)) and numerically (s = 0.5: exponents 0.49997 / −0.49999 at Q = 10^7) |
| **Lemma 3.2** (p. 14) One index | Moving one index to an interior point C of a geodesic: F(T_C) ≤ F(T_A)^{1−u} F(T_B)^u | (3.2), (3.3) | **checked**: the two implementations (wire dims R, R+ and R−, R); their sum is T_C ⊗ E_AB(R); the bound F(T_B)^n(R+/R)^{(1−u)t} + F(T_A)^n(R−/R)^{ut}; s ∈ [−1,1] from the transport bound; both candidate maxima equal F_A^{1−u}F_B^u |
| **Prop 3.3** (pp. 14–15) Joint convexity | Moving several indices together, the price at the interior configuration is ≤ the expected price under any coupling of the endpoint choices | Lemma 3.2 | **checked**: child tables (min{N0, N1+c}, N1) and (N0, min{N1, N0−c}) re-derived from the two placements of each operator; the difference range halves per split; per-coordinate bounds preserved by entrywise min; leaf tables are within rε of additive functions; fixed depth, so the 2^{depth} terms cost o(1) after division by n |
| **Cor 3.4** (pp. 15–16) Geodesic extension | Every spectral space embeds price-preservingly in a complete uniquely geodesic one; (3.4) convexity of distance | Thm 3.1, Prop 3.3 | **checked** (uniqueness of interval points from (3.4); countably many midpoint rounds + completion) |

### Part I, §4 Crossing decompositions → CAT(0) (pp. 16–23)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| **Thm 4.1** (pp. 16–19) Shifted crossing | Two wires of log-dims nt, nu split as T+ + T− with flattening ranks 2^{n√(S±δ)+o(n)} on the two crossing cuts, over Z | free-fermion vertex-algebra identity (4.1); credited to "Claude (Anthropic) [12]" (a "Hexagon preprint" on 3-SAT) and Khoruzhii [17] (a web "Lemmata" note): both unrefereed | **checked with gap.** Checked: the energy bookkeeping; L = h + h′ − 1 ∈ Z≥0; the factorisation sizes (L+1)D(E+H±s); Vandermonde (PPᵀ)ij = C(i+j,i) (numeric, 8×8) and the Cauchy–Binet/unimodularity step; the counting log2 D(H) ~ c√H with c = 2√A/ln 2, A = π²/12 (numeric: 2.47 at H = 800, 2.56 at H = 8000, → 2.617 with the expected −(3/4)log H correction); final parameter choice gives n√(S±δ). Identity (4.1): checked by hand for m = 1 (it reduces to (z−w)^{i+j}∂^{(i)}_z∂^{(j)}_w δ(z,w) = (−1)^i C(i+j,i) δ(z,w)) and **verified exactly in a Fock-space computation for m = 1, 2, five (I,J) pairs, sign included (see §5, test 9)**. **Gap:** the general-m sign bookkeeping of the Wick expansion (p. 18, partial matchings, (−1)^{m²} and the determinant sign) was not proved line by line beyond these cases. |
| **Lemma 4.2** (pp. 19–20) Norm rigidity | A normed plane whose finite subsets are realised by spectral wire metrics must be Euclidean | Thm 4.1, subadditivity | **checked**: placement x, −x, y, −y with centres ±εz±; expansions t+u − ε(A± − √(S±δ)) re-derived (the derivative of the norm at −y is −g); a δ-window exists iff (4.2) fails; extension to the whole dual ball by joint convexity; parallelogram law ⇒ inner product |
| Sector construction (p. 21) | Two geodesics from o with linear separation span a flat Euclidean sector | (3.4), Lemma 4.2 | **checked** |
| **Lemma 4.4** (pp. 21–22) Squared midpoint inequality | d(z,x)² + d(z,y)² ≥ 2d(z,m)² + ½d(x,y)² | tangent-cone ultralimit, sector, Lemma 4.2 | **checked**: monotone ratio d(a(s),b(s))/s from (3.4); the triangle-inequality limit gives u + v ≤ 0; the arithmetic 2(A²+B²) = 2B² + ½(2A)² |
| **Thm 4.3** (p. 21) Curvature | Every complete geodesic spectral space is CAT(0) | Lemma 4.4; Bruhat–Tits CN ⇔ CAT(0) [BH II.1.9] | **checked** (modulo Thm 4.1 gap) |
| (4.4) CAT(0) inequality; (4.5) four-point inequality (p. 22) | Standard consequences | Lemma 4.4 | **checked** (derivation of (4.5) re-done) |
| §4.4 filling rectangles and cubes (pp. 22–23) | Corners at Euclidean rectangle/cube distances span an isometric flat rectangle/cube | (4.3)–(4.5) | **checked**: d(Es,Fs) ≥ b from (4.5) (2(s²a²+b²) ≤ 2s²a² + d² + b²); t ↦ d(Es,Ft)² − a²(t−s)² − b² is convex (verified from (4.4)) and vanishes at 0, s, 1, hence ≡ 0 |

### Part I, §5 Cost of sharing a label (pp. 23–27)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| **Lemma 5.1** (p. 23) Homogeneous flat prices | On a flat one may pass to translation-invariant, jointly convex, positively homogeneous prices with the same wire distances | Thm 4.3, Cor 3.4 | **checked** (a convex function bounded on a line is constant; H(T;tx)/t is monotone and bounded; scales bounded below by the diameter) |
| **Prop 5.2** (pp. 23–24) Copying a common label | Appending a copy of a common q-label at z costs ≤ (δ(I∪{z}) − δ(I)) log q; δ is submodular on intersecting sets | Lemma 2.3 (pass to algebraically closed field), Lemma 2.1 (degeneration) | **checked**, and **verified by exact computation** for (r,q) = (2,2), (2,3), (3,2), (3,3), (4,2) with a random T carrying an extra index: the interpolation restriction produces exactly the indicator of g = h + Σ_{j≥2}v_j − (r−1)v_1; the first weight equals (g−h)² ≥ 0 on the support; the second equals Σ(v_j−v_1)² ≥ 0 on the remaining support; the double degeneration limit is exactly T′ ⊗ ∆_I(q). L = 2r(q−1)+1 is correct (max total degree 2r(q−1)). Amplification with q^m labels and the submodularity telescoping were checked. Note that the two specialisations must be done in order (the second weight can be negative before the first); the paper does them in order. |
| Triangle increment ≤ ½(d(a,z)+d(z,b)−d(a,b)) (pp. 24–25) | Three wires restrict to a diagonal of size n^{2−o(1)} (Behrend set) | [4, 9, 36], Prop 5.2 | **checked**, numerically too: for n = 30, 60, 90 the retained triples have equal differences, each pair determines its triple (free support), and the count ≥ ⌊n/3⌋|B| holds (106 ≥ 50, 360 ≥ 160, 666 ≥ 300) |
| Mean-width definitions (p. 25) | Gaussian and spherical definitions agree; √(2π)E(G1)+ = 1 | — | **checked** |
| **Thm 5.3** (pp. 25–26) Mean width of a shared label | If R^D sits isometrically in a spectral space, δ(V) = W(V) for every finite V ⊂ R^D | Lemma 5.1, Prop 5.2, triangle restriction, Lemma 5.4 | **checked**: price depends only on the hull; Minkowski subadditivity via the pair-indexed diagonal at midpoints; segment additivity (stacking + submodularity + diameter lower bound); triangle: δ(T) ≤ P/2 = W(T) (W formula re-derived: √(2π)/4·Σ E|⟨G,e_i⟩| = ½Σ‖e_i‖); T + (−T) = zonotope of the three edges (subset sums 0, ±e_i); sandwich gives δ(K+T) = δ(K)+W(T); density + Lipschitz gives δ = W; un-homogenising via the t↓0 and t→∞ limits. Numerically: W(unit square) = 1.999 (P/2 = 2), adding an interior point leaves 2.000, regular tetrahedron agrees with the edge–dihedral formula (1.8235). |
| **Lemma 5.4** (p. 26) Triangle support functions are dense in C(S^{D−1}) | Signed measure annihilating them is zero | Riesz, Hahn–Banach | **checked**: difference-quotient limit 1{⟨v,u⟩≤0}(⟨w,u⟩)+; even part via b(a) = E|G+a| (b″ = 2φ, all even Taylor coefficients nonzero, odd ones zero); odd + supported on a closed hemisphere ⇒ 0 on its interior |
| Polygon W = ½·perimeter (p. 27) | Cauchy's formula | — | **checked** (classical; numeric above) |
| Copy into conv(I) is free (p. 27) | Corollary of 5.2 + 5.3 | — | **checked** |

### Part I, §6 Isometry-invariant prices (pp. 27–29)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| **Thm 6.1** (pp. 27–28) | If flats of every finite dimension exist over F, one price system on Hilbert space K is isometry-invariant, jointly convex, homogeneous, with Hilbert wire distances | Lemma 5.1, Thm 5.3, (6.1), Gaussian concentration | **checked**: Lipschitz constant N^{−1/2}Σb_i‖x_i‖; equal expectations via GQ ~ G and translation invariance; the variance bound 2Var f ≤ (π²/4)L² (Maurey–Pisier interpolation, re-derived); polar factor J; net/compactness limit; spectral points on S via Thm 5.3 |
| Seminorm + contraction bound (pp. 28–29) | Price is a seminorm modulo translation; H(T; Lx) ≤ ‖L‖H(T; x) | SVD: diagonal of singular values in [0,1] is a convex combination of sign matrices | **checked** |
| **Cor 6.2** (p. 29) Sharp crossing exponent | The common rank exponent in Thm 4.1 at δ = 0 is exactly √(t²+u²) over every field | Thm 4.1 (upper), **Thm 1.2** (lower: needs a spectral plane), Lemma 2.1 | **checked conditionally**: expansion t+u − ε(a−ρ) re-derived for both cuts. Unconditional only if a spectral plane exists over every field (Thm 1.2). |

### Part II (pp. 29–54): conditional on "largest flat dimension k" (proof by contradiction)

| Item | Plain sentence | Depends on | Status |
|---|---|---|---|
| **Lemma 7.1** (p. 30) Field transfer | Flats over every finite prime field ⇒ flats over every field | Lemma 2.3, reduction mod large primes, ultralimits | **checked with gap**: the char-p case is immediate from Lemma 2.3. Char 0: reduction of rational restrictions/identities at large primes and a diagonal subsequence. **Gap:** the existence of one subsequence of primes that works for countably many tensors is asserted, not written out (standard diagonal argument, fine). |
| Existence of a line, k ≥ 1; cube exclusion (p. 30) | A largest flat dimension k excludes, uniformly, near-realisations of the (k+1)-cube corners | Cor 3.4, §4.4, ultralimits | **checked** |
| Bit networks, **Def 8.1** Tag(h,w) (pp. 30–31) | Tensor = 1 iff addresses form a permutation and payloads match | — | definition; fine |
| (8.1) approximation with gap D; pin-exposure cost 2kp (p. 31) | Error price ≤ catalyst price − D; star scale ≤ 2k | (2.3) | **checked** |
| **Lemma 8.2** (pp. 31–32) Substitution | Substituting m approximations loses ≤ 2km gap | (2.3), transport | **checked** (≤ 2^m error terms; moving old catalyst bits costs exactly their budget) |
| **Def 9.1** (pp. 32–33) Multidirectional routing protocol | Exact identity for payload matching ⊗ catalysts as a sum of locally implementable terms with budget (9.1) | — | definition; read |
| **Thm 9.2** (p. 33) Routing under a maximal flat | Such protocols exist | Prop 9.3, Lemmas 9.4–9.5, §9.4–9.5 | **not checked** (depends on Prop 9.3 below) |
| **Prop 9.3** (pp. 35–38) Adaptive probing | If the divergence condition (9.2) holds, the protocol exists | Lemma 2.2, compactness, convex potential F_s | **not checked**: read in full. Spot-checked: the box optimality z_i ≥ s∇_if ≥ sμx_i; failed test ⇒ cheaper identity via Lemma 2.2 (sound in outline); the feed computation ⟨z/s, x′⟩ − f(x′) ≤ F_s(z)/s − D_f(x′,x). Not verified: the uniform bounds on rounds, the o(n) inaccurate-ball accounting, and the encoding costs. This is the weakest-verified part of my range. |
| **Lemma 9.4** (pp. 39–40) Subdivision of a stage | A scale-t stage splits into K = 18(d−1)+1 stages of scale t/d with linear-time control | random colour strings, greedy colouring | **checked** (D = 2^{⌊th/(9d)⌋}, confirmed from the page image because text extraction lost the superscript; ≤ D/4 forbidden colours per block; lengths shrink by a factor 4/D–8/D per round; scan charging D·D·D^7 = L_b; union bound for strings) |
| Columns, sampler, P_core (pp. 40–41) | Layout; sampler from D0 random matchings; P_core = (1+2k)Nt^p ≤ 1 | — | **checked** (union bound needs D0 > ln4/δ²; the stated (ln 4 + 1)/δ² is sufficient) |
| **Lemma 9.5** (pp. 42–44) Local flattening | Near-exact local price tests force a common Euclidean frame along a path or chain, and altimeters read displacements | cube exclusion, CAT(0) splitting [BH II.2.14], Lemma 4.4 | **checked with gap**: the √2·r square argument, nesting squares, and the tail estimate 0 ≤ E_r − E_M ≤ D²/(2r) (re-derived) were checked. **Gap:** the successive product splitting R^k × Y with all axes synchronously parallel was followed only at the level of the cited theorem. |
| Score (9.3), R_s ≥ 1 claim, marking (pp. 44–45) | Choice of f, j; high excess forces many marked tiles | — | **checked**: ∫j = W^{−2}(1+8W ln 2) (numeric); f ≤ W^{−4}(1+2k/T²) < W^{−2}t^{−8}; marked count ≥ βnN with β = T²/(4k) |
| Probe purchase §9.5 (pp. 45–46) | Ω(n) chains; each forces some altimeter to halve; divergence pays the fee | Lemma 9.5 | **checked**: H(T/(4√k) − η) > 1 + η with H = ⌈32k/T⌉, η = T/(100k); the Bregman inequality for (u−M)₊² (numeric, min slack ≈ −2e−15, i.e. 0 up to rounding); per-chain contribution W^{−4}/(32knN) vs fee t^p/n |
| **Thm 10.1** (p. 47) Approximation at logarithmic width | Under Thm 9.2's conclusion, Tag(h,h) has approximations of size O(2^h h^{1+r}) with gap 2^h 2^{−C log²(2h)} | Lemmas 10.2–10.5, Prop 10.4, Thm 9.2 | **checked with gap**: the closing argument (p. 54) is correct: with u(1+t) = r* + e0 − b0t, Prop 10.4 gives r* < r* unless r* = 0. Depends on Thm 9.2 and Lemma 10.5 (below). |
| **Lemma 10.2** (pp. 47–48) Compaction | Bounded-degree slot→target graph with injective assignment for ≤ K/2 active slots, linear time | probabilistic expansion | **checked** (union-bound exponent 8−4−1 = 3; degree-one peeling, since 8l incidences over > 4l targets) |
| **Lemma 10.3** (pp. 48–49) Amplification | Truncated tensor power gives gap ≥ sD/(2h) at size O(sS) | (2.3), AKS/Batcher sorting | **checked** (omitted-term bound (hz)^{p+1}(1+z+1/h)^s; log2(1+2/h) ≤ 2.885/h < 3/h numerically; discount (s/h)(D − c(log h + 3)) ≥ sD/(2h) since c ≤ 2k and D ≥ 4k(log h + 3)) |
| Width profile r(a), 0 ≤ r(a) − r(a′) ≤ a′ − a (p. 49) | Monotonicity in width | Lemma 8.2 | **checked** |
| **Prop 10.4** (p. 50) Packing wide records | r* ≤ 1 − 1/a + max{r(a)/a, r∞} | radix sort, Lemma 10.3 | **not checked** in detail (cost bookkeeping read; plausible) |
| Pruning (pp. 50–51), (10.1) | Terms spending too little on catalysts are discarded with gap Ω(nw) | (2.3) | **checked** (discarded price ≤ 2Nc − nw/M, 2^{O(nh polylog h)} terms cost o(nw) since w ≥ h^{1+κ}) |
| **Lemma 10.5** (pp. 51–53) Shorter calls | The pruned contraction uses calls of address length Th, width T^p w, with weighted slot count ≤ εn | (10.1), Lemma 10.2 | **not checked** in full (c* = 22T^{−p} and the 7c*T^vY^{1−b} → 0 step checked; module/batch layout only read) |
| Induction (10.2) (pp. 53–54) | Size and gap bounds by strong induction on h | Lemmas 10.3, 10.5, 8.2 | **checked with gap**: the gap comparison L(h)² − L(h′)² ≥ (2−o(1))log h and the per-slot allowance ratio (1+o(1))C_amp T^vY^{1−b} were checked; depends on Lemma 10.5 |

---

## 3. Results cited by the ERH paper (grepped from the ERH text pages `txt_000–144`)

| ERH citation (ERH page) | [Geom] item | Status here |
|---|---|---|
| [Geom, Lemmas 2.1–2.3] (p. 11): Zariski closure of price bounds | Lemmas 2.1, 2.2, 2.3 | all **checked** |
| [Geom, Lemma 2.1] and [Geom, Lemma 2.3] (p. 37) | same | **checked** |
| [Geom, Lemma 2.2] (p. 100): strict spectral comparison | Lemma 2.2 | **checked** |
| [Geom, Section 2] / "Sections 2.1–2.3" (pp. 27, 98) | §2 framework, (2.1)–(2.3), limits | **checked** |
| [Geom, Lemma 3.2 and Proposition 3.3] (p. 30) | exterior-algebra midpoint construction | **checked** |
| [Geom, Prop 3.3, Cor 3.4 and Thm 4.3] (pp. 16, 98): the plane extension behind the "reflection" step (ERH Cor 16.9) | geodesic extension + CAT(0) | 3.3, 3.4 **checked**; 4.3 **checked with gap** (inherits the Thm 4.1 general-m Wick sign gap) |
| [Geom, proof of Lemma 4.4, pp. 21–22] (p. 102): tangent-cone construction | Lemma 4.4 proof | **checked** |
| [Geom, Proposition 5.2] (p. 37) | Prop 5.2 | **checked** + exact small-case verification |
| [Geom, Section 5.1, pp. 24–25] (p. 99): three wires → diagonal | triangle restriction | **checked** + numeric |
| [Geom, Theorem 5.3] / "pp. 25–26" (pp. 10, 99) | Thm 5.3 | **checked** (conditional on a flat existing, which ERH supplies from ACH) |
| [Geom, Theorems 1.1 and 5.3] (p. 10), "[Geom]" for H (p. 10) | Thm 1.1 | 1.1 needs Thm 1.2 (Part II not fully checked, Part III elsewhere). ERH's own §4 takes H from ACH, so this citation looks expository, but it is worth flagging. |

There is no "CAT(0) extension" theorem by that name. The ERH's "extension of the plane that preserves the values of J" is Cor 3.4 + Thm 4.3. Note that ERH applies these to its own functionals J (including over residue fields F_q); [Geom] proves them for spectral spaces over any field, so the transfer is legitimate as long as ERH's J really gives spectral points on finite sets (ERH p. 27 asserts this; that is the ERH/ACH checkers' job).

---

## 4. Suspected errors, typos and unstated assumptions

No mathematical error found in pp. 1–53. Items worth recording:
1. **p. 39, Lemma 9.4**: in the text layer "D = 2⌊th/(9d)⌋" should be D = 2^{⌊th/(9d)⌋}. The rendered page is correct, so this is an extraction artifact, not a paper error.
2. **p. 16, Thm 4.1 attribution**: the key crossing identity is credited to "Claude (Anthropic) [12], *A 2^{o(n)} time algorithm for 3-SAT*, Hexagon preprint" and to a web note by Khoruzhii [17]. Both are unrefereed, and [12] carries an extraordinary claim of its own. [Geom] does give its own proof, so the citation is not load-bearing, but the general-m sign bookkeeping of (4.1) is the least-verified step behind Thm 4.3, which ERH cites.
3. **Unstated but harmless**: Prop 5.2 needs L = 2r(q−1)+1 distinct field elements. That is why it first passes to an algebraically closed field via Lemma 2.3; the paper does say this.
4. **Conditionality** (not an error, but easy to miss): Thms 5.3 and 6.1 assume flats exist; Cor 6.2's lower bound and Thm 1.1 need Thm 1.2.
5. **Lemma 9.3 / §9.2 sampler**: the constant "(ln 4 + 1)/δ²" is more than needed. That is fine.

---

## 5. Numerical and exact tests run (all passed)

1. W(segment, length 3) = 2.9986; W(3-4-5 triangle) = 6.005 vs P/2 = 6; the same in R^5: 6.0007.
2. W(unit square) = 1.9990 (P/2 = 2); with an interior point 2.0001; regular tetrahedron 1.8235 = edge–dihedral formula.
3. Square cut ranks (2,1), (1,2), (3,3); 3 ≠ 2√2.
4. Averaged-cut square: diagonals² 2 > sides² 1, so (4.5) is violated, as claimed.
5. Behrend triangle restriction at n = 30, 60, 90: free support, equal differences, count bound.
6. Prop 5.2 restriction + two degenerations: exact for 5 (r,q) cases.
7. Level ratios (3.3); log2 D(H)/√H → c = 2.617; Vandermonde identity.
8. Bregman inequality for (u−M)₊²; ∫j; log2(1+2/h)·h ≤ 2.885.
9. Identity (4.1), free-fermion crossing: tested in an explicit Fock space (8 modes, exact integer matrices) for (I,J) = ({0},{0}), ({1},{2}), ({0,1},{0,1}), ({0,1},{0,2}), ({0,2},{1,2}), with s ∈ {−1, 0, 1}, on all states of energy ≤ 2.5. Truncation is exact there: every intermediate state has energy ≤ 6.5, so it uses modes ≤ 6. **Result: all pass.** The bracket equals C_IJ·Id with C_IJ = 1, −3, 1, 2, −3, matching the paper's formula (−1)^{C(m,2)+Σi}·det[C(i+j,i)], including its sign, for m = 1 and m = 2. A first run at 9 modes and energy ≤ 3 was cut off by the session pause and gave no output.

---

## 6. Plain-language account

**What the paper is trying to do.** Strassen's "asymptotic spectrum" is a set of numerical invariants F of tensors (multi-index arrays). They cannot go up when you apply a linear map at each index location, they multiply under tensor product and they add under direct sum. Matrix rank across a cut is the simplest one. Taking log F gives a "price". The paper asks: if you put a tensor's indices at points of Euclidean space, can you choose such an invariant for every finite set of points, consistently, so that the simplest tensor, a "wire" (identity matrix) between two points, costs exactly the distance between them? Its answer, Theorem 1.1, is yes, over every field and in any Hilbert space. Moreover, the cost of one label shared by several points is forced to be the *mean width* of their convex hull (for a triangle, half its perimeter).

**Part I (the geometry).** Starting only from Strassen's rules, Part I shows:
- Wire prices form a distance (triangle inequality by joining wires).
- New points can be inserted anywhere along a segment without changing old prices (§3; an exterior-algebra trick moves one index at a time, and prices are convex along the way).
- A "crossing" decomposition of two wires (§4, built from free-fermion algebra) forces any normed plane realised this way to be Euclidean. That upgrades to: every such space is CAT(0), i.e. non-positively curved, like a tree or Euclidean space.
- On a flat piece of such a space, the price of a shared bit is exactly the mean width (§5). The proof uses a clever restriction that copies a label to a new point at an incremental cost (Prop 5.2), a classical Behrend-set trick showing that three wires around a triangle make a shared bit at half-perimeter cost, and an approximation of any convex polytope by triangles.
- If flats exist in every dimension, a Gaussian-concentration argument picks one rotation-invariant system on Hilbert space (§6).

I followed all of this. It is careful, correct mathematics as far as I could check, and the small cases I could compute agree exactly with the claims.

**Part II (the hard existence part, first half).** Part I is conditional: it needs Euclidean "flats" of every dimension inside the spectrum. Part II starts a proof by contradiction: suppose there is a largest flat dimension k. Then no near-copy of a (k+1)-cube can exist (§7). From this the authors build an elaborate *routing protocol* (§9): a way to move many records through a network using "borrowed" catalyst wires, in which local price tests either allow a cheaper local rewrite or reveal Euclidean coordinates whose displacements pay for shortcuts. §10 turns this into unexpectedly cheap approximate "tagged permutation" gadgets. Part III (not mine) is meant to use these gadgets to simulate a computation faster than is possible, which gives the contradiction. Part II reads more like a complexity-theory paper than geometry. The individual lemmas I checked are correct, but the central bookkeeping (Prop 9.3, Lemma 10.5) is long and I did not verify it completely.

**What this means for the ERH paper.** Every [Geom] result the ERH proof cites is in Part I, and I found those sound (Lemmas 2.1–2.3, 3.2, Prop 3.3, Cor 3.4, Lemma 4.4, Thm 4.3, Prop 5.2, Thm 5.3). The ERH paper takes its main functional from [ACH], not from [Geom]'s Part II/III existence proof. So **[Geom] Part I does not look like the weak link in the ERH argument.** That does not validate ERH itself: whether ERH's functionals really satisfy [Geom]'s hypotheses, and everything ERH builds on top, are separate questions.

---

**What was and wasn't done:** I read pp. 1–54 of `root379.pdf`, re-derived the key steps by hand, and ran the numerical/exact tests above (local Python only). I did not check Part III. No files other than this report were changed, nothing was sent or published.
