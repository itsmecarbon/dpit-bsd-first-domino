<div class="titleblock" markdown="1">

<p class="kicker">DPIT (Dimensional Perception–Inference Theory) · Preprint v1 · 29 December 2026 · Version 1</p>

# DPIT and the First Domino: One Tensor Theorem Beneath OpenAI's Claims on Two Millennium Prize Problems

<p class="subtitle">A sealed DPIT prediction of where the Riemann hypothesis proof decides, which held, and a statement-by-statement map of the chain from the 24 November 2026 tensor paper to Birch–Swinnerton-Dyer</p>

<p class="author">Ajay Andrews · Independent researcher, India · ORCID 0009-0005-6387-8894 · ajayandrews@carbonailabs.in</p>

</div>

<div class="abstract" markdown="1">

**Abstract.** Between 24 November and 25 December 2026, OpenAI released a run of claimed proofs that fell one after another like dominoes: a Euclidean geometry of tensors (24 Nov), the extended Riemann hypothesis (11 Dec), the Riemann hypothesis for elliptic curves and the rank part of the Birch and Swinnerton-Dyer conjecture (19 Dec), and strong BSD (25 Dec). Lean formalisations of the main statements pass independent machine checks. Machine checks do not tell a reader why an argument works or where it could fail. We follow the citations back to the first domino and report two things.
(1) **A sealed prediction, confirmed.** Before reading the 145-page RH proof, we sealed and timestamped a prediction from the author's log-resolution principle: the proof excludes an off-line zero by a comparison measured in logarithmic units, and the zero's offset enters as a growth exponent. Five checks that did not know the prediction located the decision on p. 81. There, a zero's power gain m<sup>ξ</sup> meets a size bound tight to o(log m), and the contradiction is between o(1) and a quantity of size √(log m)·log q. Both parts of the prediction held.
(2) **A readable map of the chain.** We give statement-by-statement check reports for about 1,200 statements: the RH paper in full (221), the BSD rank paper in full (774), and the parts of the three foundation preprints that the chain uses. One harmless error was found. No error that breaks an argument was found. The map shows that **every link rests on one new object**, a Euclidean spectral functional on tensors. It is never constructed. Its existence is proved by contradiction in the 24 November paper, and we name the four steps of that proof that we could not check. They are where human experts should look first.

</div>

<div class="claims" markdown="1">

**How the checks were made (AI disclosure).** The statement-by-statement checks were carried out by AI agents (Claude, Anthropic) working under the author's direction, twenty agents in all, each on a fixed page range. No human referee has checked them. "Checked" means an agent followed every written step and recorded it; "checked with gap" names the step it could not follow; numerical tests confirm consistency, not the limit and existence claims. All reports, scripts and sealed files are published with this paper so that people can audit them. The log-resolution principle, the DPIT framework, the domino hypothesis and the decision to seal predictions before reading are the author's. All theorems and proofs discussed are OpenAI's. Nothing here proves RH or BSD, and no claim to any part of those proofs or to any prize is made.

</div>

## 1. The dominoes

The author's working hypothesis, recorded on 29 December 2026 before this study, was that the 2026 results share one cause running through fields that seldom meet. Dates alone cannot show that. Citations can, because a proof that cites a result depends on it. Following the citations of the claimed proofs gives a single chain:

| Date (2026) | Domino | What it takes from the one before |
|---|---|---|
| 24 Nov | [Geom] Euclidean geometry in the asymptotic spectrum of tensors | the first domino: claims a Euclidean spectral functional H on placed tensors |
| 11 Dec | [ATG] Arithmetic tensor geometry; [ACH] Adelic comparison for tensors | the tensor product formula, [ACH] Thm A.1, built on H |
| 11 Dec | [ERH] The extended Riemann hypothesis for Dedekind zeta functions (145 pp.) | Thm 4.2 = [ACH] Thm A.1; mean-width geometry from [Geom] |
| 19 Dec | [RHE] RH for elliptic curves over ℚ and their symmetric powers (988 pp.); [Sha] finiteness of Ш | uses [ERH, Thm 1.1] |
| 19 Dec | [BSD] On the Birch and Swinnerton-Dyer conjecture over ℚ (896 pp.) | Σ<sub>p≤x</sub> log p = x + O(x<sup>2/3</sup>) via [RHE]; packing and Ш via [Sha] |
| 25 Dec | strong BSD for abelian varieties | builds on the above |

OpenAI's public statement is that the manuscripts are raw research output [O0]. The Lean statements for ERH, the classical RH and GRH for Dirichlet characters are in the repository [L384], and independent machine checks are reported to pass [N1, N2]. Mathematicians have said publicly that the text is hard to recognise as human mathematics [N1]. A Lean check confirms that a formal statement is proved. It does not give a reader an argument, and it does not show that the manuscript matches the formal proof. For earlier landmark proofs, readable expositions were treated as contributions in their own right.

## 2. The log-resolution principle

The author's principle was published on 29 December 2026 [A2]. A count that grows like N<sup>d</sup> has entropy d·log N, so a dimension is a ratio of two entropies and the logarithm is the unit it is read in (DPIT §T1). **A log factor in a sharp bound marks a marginal dimension, and an integer (a dimension, a rank, an order) can be read only when the error is below one log unit.** Each instance is known inside its own field: logarithmic corrections at the upper critical dimension [KJJ], rank from local data with an (log log x)<sup>2</sup> loss [KM, C, KiM], and "shaving logs" in fine-grained complexity [ABHS]. The 2026 results add the half log unit of the ETH refutation, 2<sup>n/(log n)<sup>1/2</sup></sup>, and the Guth–Katz gap n/log n against n/√log n [GK].

## 3. The sealed test inside the RH proof

**Protocol.** On 29 December 2026, after reading only the abstract, the opening of §1 and the table of contents of [ERH], we wrote prediction P1′ and its second part P1′b, fixed them by SHA-256 and timestamped them with OpenTimestamps on four calendars (manifest SHA-256 2e0d5d89…f040). Five agents then checked the paper in parallel. None was told the prediction. The seal was verified before scoring.

- **P1′:** the exclusion of an off-line zero is decided by a comparison that is exact to o(1) after normalising by a logarithm of the scale, not by a fixed power saving.
- **P1′b:** the zero's offset is read as a growth exponent under taking powers or copies.

**What the checks found.** If ζ<sub>K</sub> has a zero with real part β > ½, the Gaussian-smoothed explicit formula and a random choice of lifts give a set on which a prime sum exceeds (log q)/d by m<sup>−1+ξ</sup>, where m ≍ X<sup>1/2−δ</sup> (Lemma 3.3, p. 20). Under RH the excess is capped at X<sup>−1/2</sup>m<sup>ξ</sup>, so this cannot happen. The zero is used once, in §12.2.2 (p. 81). There the gain m(log q/d + m<sup>−1+ξ</sup>) meets a size bound m·log q/d + o(log m), leaving a margin m<sup>ξ</sup>/2. This drives a log-rank excess e(T) to o(1) (Thm 5.5). A construction using no primes gives e(T) ≥ (Δ log q/100)·A − o(A), with A = ⌊√log m⌋ and Δ = ½(3/√10 − 2/√5) ≈ 0.0271 (Thm 5.6). Since A → ∞, the two bounds contradict each other.

**Score.** P1′: **supported**. The decisive size bound is exact to o(log m) in units of log q, and logarithms carry the contradiction rather than error terms. P1′b: **supported**. The offset becomes the exponent ξ in m<sup>ξ</sup>, gained once per power.

**Limits, in full.** (i) The criterion was written and scored by the side that proposed the principle; the checkers were blind to it, the scorer was not. (ii) Any explicit-formula proof contains x<sup>δ</sup> = e<sup>δ log x</sup>; the specific content of P1′ is that the *deciding* comparison is log-normalised and tight to o(log), and that a fixed power saving does not decide it. (iii) That the deciding growth is *half* a log unit, (log m)<sup>1/2</sup>, was noticed after reading; it is reported, not counted as predicted. (iv) One test does not establish the principle in general. (v) An earlier sealed prediction from the same study failed, and we report it: we predicted that the 24 November paper would meet a sealed "dimension read from a growth exponent" criterion, and it scored 0.

## 4. The map

**Table 1. The RH paper [ERH], 145 pp.**

| Range | Statements | Checked | With gap | Not checked |
|---|---|---|---|---|
| §1, §2 outline, Part I (pp. 1–37) | 70 | 58 | 5 | 7 |
| Part II, tensor functionals (pp. 37–62) | 38 | 35 | 3 | 0 |
| Part III, where the zero is used (pp. 62–86) | 42 | 39 | 3 | 0 |
| Parts IV–V, digits and reflection (pp. 86–123) | 50 | 41 | 8 | 1 |
| Part VI and App. A (pp. 124–145) | 21 | 18 | 3 | 0 |
| **Total** | **221** | **191** | **22** | **8** |

One error: on p. 22 the Deuring–Serre identity lacks a complex conjugate (it gives F<sub>C⁻¹</sub>; confirmed on ℤ/3). It is harmless because the class is chosen existentially. The explicit formula (3.8) agreed with the first 200 zeros of ζ to 2·10<sup>−16</sup>. Dwork's bound v ≥ j(p−1)/p² held exactly for p = 2, 3, 5, 7 to degree 120. Appendix A is downstream of Theorem 1.1, so there is no circularity. The argument only takes effect for ln m of order 10<sup>7</sup>–10<sup>8</sup>, so it cannot be tested numerically as a whole.

**Table 2. The BSD rank paper [BSD], 896 pp.** (Chapters 3–16; Chapter 2 and §3.1 were hand-checked in [A1])

| | Statements | Checked | With gap | Not checked |
|---|---|---|---|---|
| Chapters 3–16 | 774 | 539 | 179 | 56 |

No arithmetic, index, sign or normalisation error was found. Every theorem that carries the arithmetic is "with gap" or "not checked" because it rests on [Sha], [RHE] or [ERH]. Corollary 16.1 and the step lim T<sub>L</sub> = r<sub>an</sub> (p. 5) need RH-strength input that the paper does not state as such. Corollary 16.5 imports finiteness of Ш[ℓ<sup>∞</sup>] from [Sha]; the remark on p. 11 that the proofs do not use finiteness of Ш covers Theorems 1.2 and 1.3 only.

**Table 3. The foundations.**

| Paper (range) | Items | Checked | With gap | Not checked |
|---|---|---|---|---|
| [ACH] §A–B, pp. 1–53 (proof of Thm A.1) | 53 | 25 | 26 | 2 |
| [ACH] §C, pp. 54–97 (used by its Hodge part, not by ERH) | 29 | 8 | 21 | 0 |
| [ATG], parts cited by ERH | 53 | 40 | 2 | 11 |
| [Geom] Parts I–II, pp. 1–53 | ≈60 | ≈44 | 7 | 5 |
| [Geom] Part III, pp. 54–84 | 25 | 12 | 12 | 1 |

No mathematical error was found in any foundation paper; two dropped constants in [ACH] §C and a factor of at most 2 in [ATG] p. 78 are absorbed into unnamed constants. [ACH] Theorem A.1 held on 3,000 integer matrices across λ ∈ [0.01, 20], where H is log rank. The [ATG] cut-rank formula passed 8,736 random tests over ℚ, GF(2), GF(3) and GF(5). The eight citations of [ATG] in [ERH] are definitions, explanations or comparisons; where [ERH] needs a fact it proves its own version or cites [Geom].

## 5. The first domino

[ACH] Theorem A.1 needs a functional H whose values on placed tensors are Euclidean: wire lengths for two points and mean widths W(S) for every finite planar set S. Known quantum functionals do this for three points and fail for four. On a unit square they give "distances" of the form θ<sub>x</sub> + θ<sub>y</sub>, and the two diagonals then contradict each other. [ACH] notes, citing [CVZ], that no such spectral points are known. [CVZ] themselves describe the construction of non-trivial universal spectral points as open for more than thirty years before their quantum functionals, and those quantum functionals give the three-point values but not the four-point ones. Their existence is claimed in [Geom] and, by an adaptation of the same method, in [ATG] Theorem 5.8.

[Geom] never writes H down. It proves two conditional statements, both checked here. If a flat ℝ<sup>D</sup> sits in a spectral space, every finite set in it gets price exactly W(S), including four or more points (Thm 5.3). And flats in every dimension give H as a compactness limit (Thm 6.1). The flats themselves (Thm 1.2) are obtained only by contradiction: assume a largest flat dimension k over a finite field. Then follow cube exclusion, a uniform Grassmannian gap (Lemma 11.3), port graphs with a uniform Poincaré inequality (Prop 11.2), Strassen duality with the constant 31/16 < 2 (Lemma 12.2), compression with ratio ρ < 1 (Thm 13.1), an exact descent (Prop 14.1), an amortised simulation (Thm 15.1) and a diagonal contradiction (§16), with existence completed on p. 84. Even the plane flat that [ERH] uses comes only from this argument; the line is the only flat built directly (p. 30).

**The four places to look first.** The steps of the existence proof that our checks could not follow are [Geom] Theorem 9.2, Proposition 9.3 and Lemma 10.5 (not checked), and Theorem 10.1 (checked with a gap), together with four constructions of Part III written at sketch level. So the whole chain reads:

<div class="eq">BSD → [RHE] → [ERH] → [ACH] Thm A.1 → existence of H → [Geom] Thm 1.2 → Thms 9.2, 10.1, Prop 9.3, Lemma 10.5</div>

If those steps hold, every domino stands. If one fails, everything downstream falls with it, and this map says exactly which results do.

**A concrete check.** Over a field of characteristic 2 the parity-code tensor Σ<sub>a,b</sub> e<sub>a</sub>⊗e<sub>b</sub>⊗e<sub>a+b</sub> is equivalent to the W tensor: we found 4 of the 216 elements of GL<sub>2</sub>(𝔽<sub>2</sub>)<sup>3</sup> that map one to the other. [ATG] Theorem A.1 then forces every characteristic-2 flat system to give W the value W(S)·1 bit = 1.5 bits on a unit equilateral triangle. We recomputed W(S) = 1.501 by Monte Carlo against the exact half-perimeter 1.5. Strassen's support functional with weights (½, ½, ½), which also gives the unit tensor 1.5 bits there, gives W the value 1.5·h(⅓) = 1.377 bits. So that three-point spectral point cannot extend to a flat system. This is not a contradiction, but it is a sharp, checkable consequence of [Geom]'s constructions.

## 6. One idea across the chain

Each link measures a width in logarithmic units: the [Geom] price W(S)·log<sub>2</sub> q, the [ATG] cost (half the perimeter × log<sub>2</sub> of the number of values), the [ACH] global value log rank, the RH decision at (log m)<sup>1/2</sup> units of log q, and BSD through r·log log x. **This is a pattern we observe, not a theorem.** It would be falsified by a link of the chain decided by a fixed power saving with no logarithmic normalisation.

## 7. What this paper claims

Claimed, to the author's knowledge: the sealed prediction and its score (§3) with the limits stated; the statement-level map and the dependency chain (§§4–5); the identification of the four unverified steps in [Geom] as the place everything rests; the characteristic-2 consequence as a check (§5); the log-unit reading (§6). Not claimed: any proof of RH or BSD; that any OpenAI result is correct or incorrect; that DPIT guided OpenAI's work; that the dates show a cause. [Sha] and [RHE] were not checked statement by statement, so the BSD side of the map ends at them. No expert has reviewed this paper.

**Data availability.** All 20 check reports, test scripts, the sealed prediction, its manifest and OpenTimestamps proofs, and the score are published with this paper.

<hr>

<div class="refs" markdown="1">

**References**

1. [A1] A. Andrews, Reading the Rank (DPIT note on BSD), Zenodo, doi:10.5281/zenodo.25731856 (2026).
2. [A2] A. Andrews, One Log Unit: log factors as marks of a marginal dimension, Zenodo, doi:10.5281/zenodo.25735125 (2026).
3. [ABHS] A. Abboud, K. Bringmann, D. Hermelin, D. Shabtay, Tighter connections between Formula-SAT and shaving logs, ICALP 2018.
4. [ACH] OpenAI, Adelic comparison for tensors and Hodge filtrations, OpenAI Math Release preprint, 11 Dec 2026 (PDF dated 9 Dec).
5. [ATG] OpenAI, Arithmetic tensor geometry, OpenAI Math Release preprint, 11 Dec 2026 (PDF dated 9 Dec).
6. [BSD] OpenAI, On the Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ, OpenAI Math Release preprint, 19 Dec 2026.
7. [BSD65] B. J. Birch, H. P. F. Swinnerton-Dyer, Notes on elliptic curves II, J. reine angew. Math. 218 (1965).
8. [C] K. Conrad, Partial Euler products on the critical line, Canad. J. Math. 57 (2005).
9. [CVZ] M. Christandl, P. Vrana, J. Zuiddam, Universal points in the asymptotic spectrum of tensors, J. Amer. Math. Soc. 36 (2023), 31–79.
10. [ERH] OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, OpenAI Math Release preprint, 11 Dec 2026.
11. [Geom] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, OpenAI Math Release preprint, 24 Nov 2026.
12. [GK] L. Guth, N. H. Katz, On the Erdős distinct distances problem in the plane, Ann. of Math. 181 (2015).
13. [KiM] S. Kim, M. R. Murty, arXiv:2105.10805.
14. [KJJ] R. Kenna, D. A. Johnston, W. Janke, Scaling relations for logarithmic corrections, Phys. Rev. Lett. 96 (2006) 115701.
15. [KM] W. Kuo, M. R. Murty, On a conjecture of Birch and Swinnerton-Dyer, Canad. J. Math. 57 (2005), 328–337.
16. [L384] OpenAI, Lean formalisation scope for the ERH paper, github.com/openai/math, lean/docs/384.md.
17. [N1] The Decoder, report on OpenAI's ERH proof and expert reactions, Dec 2026.
18. [N2] MACCUS, "OpenAI's Riemann proof passes independent checks", Dec 2026.
19. [O0] OpenAI, github.com/openai/math, README and CONTENTS.md (Apache 2.0).
20. [RHE] OpenAI, The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers, OpenAI Math Release preprint, 19 Dec 2026.
21. [Sha] OpenAI, Finiteness of Tate–Shafarevich groups of abelian varieties over number fields, OpenAI Math Release preprint, 19 Dec 2026.
22. [Str] V. Strassen, Degeneration and complexity of bilinear maps: some asymptotic spectra, J. reine angew. Math. 413 (1991).

</div>
