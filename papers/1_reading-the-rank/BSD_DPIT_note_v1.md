<div class="titleblock" markdown="1">

<p class="kicker">DPIT (Dimensional Perception–Inference Theory) · Preprint v1 · 29 December 2026</p>

# Reading the Rank: a Human-Checkable Account of the Reduction in OpenAI's Proof of the BSD Rank Inequality

<p class="subtitle">The rank inequality as two senses of one measurement, an energy balance behind the lower bound, an entropy reading of the original Birch–Swinnerton-Dyer asymptotic, and a map of what remains for a proof that people can check without Lean</p>

<p class="author">Ajay Andrews · Independent researcher, India · ajayandrews@carbonailabs.in</p>

</div>

<div class="abstract" markdown="1">

**Abstract.** On 19 and 25 December 2026, OpenAI released manuscripts claiming the rank part and the strong form of the Birch and Swinnerton-Dyer (BSD) conjecture for elliptic curves over ℚ, with Lean formalizations. The rank statement was independently checked in Lean by A. Sutherland. The human-readable manuscripts run to hundreds of pages each and use a new framework; Quanta Magazine reported that experts have not yet had time to unpack the proof in detail [Q]. This note gives a reading that a human can check of the part of the proof that turns the inequality rank E(ℚ) ≤ ord<sub>s=1</sub> L(E,s) into its inputs (Chapter 2 and Section 3.1 of the rank paper). All mathematics in that part is OpenAI's. Our contributions are: (i) a line-by-line check of these steps against the manuscript, with no errors found; (ii) a reading of the argument in the language of DPIT: the inequality is *image versus video* (every frame shows at least the rank, the average over frames shows the analytic rank), and the lower bound is an *energy balance* in which the energy spent on the directions of the rational points is matched by losses at the primes; (iii) an *entropy reading* of the original 1965 BSD asymptotic, in which the rank is the growth exponent of an excess point-count entropy, which to our knowledge has not been stated before; and (iv) a map of the inputs still to be verified by people: OpenAI's Proposition 3.1 (Chapters 3–7) and the Riemann hypothesis for E (a separate 988-page manuscript). We also record where the manuscript's vocabulary departs from standard mathematics, and pose an open question in DPIT terms (Question F: whether every flicker of the sharp reading carries a minimum cost), whose positive answer would give the 1965 form of BSD at every scale. No new theorem about BSD is claimed.

</div>

## 1. Why a human-checkable reading

OpenAI's public repository (github.com/openai/math, Apache 2.0) contains, for BSD, a rank paper of 896 pages [O1], a paper on the Riemann hypothesis for elliptic curves over ℚ of 988 pages [O2], and further companion papers; on 25 December a strong-BSD paper of 192 pages and seven companions were added [O3]. The rank statement and several companion statements were checked in Lean by Sutherland and others [S]. OpenAI describes its manuscripts as "raw research data, rather than polished academic papers" [O0]. Lean confirms that a formal statement is proved; it does not give a reader an argument to understand, and it does not check that the manuscript matches the formal proof. For earlier landmark proofs, such as Perelman's, the expositions that made the proof checkable by people (Kleiner–Lott; Morgan–Tian) were treated as major contributions in their own right.

DPIT asks how a being confined to fewer dimensions can infer hidden ones from its senses [A1]. Its acceptance rule is that a hidden dimension is known when independent senses agree on it, when the agreement holds where competing descriptions diverge, and when evidence that can be faked by a decoy is discounted. The rank of an elliptic curve is a hidden dimension of this kind: the rational points span a lattice of dimension r<sub>alg</sub> that no single computation reveals, while the primes give indirect readings of it. The reduction in [O1] turns out to be organised exactly along these lines, which is what makes a short human account possible.

## 2. An entropy reading of the original BSD asymptotic

Let E/ℚ be an elliptic curve, N<sub>p</sub> = #E(𝔽<sub>p</sub>) at primes of good reduction, and r its rank. Birch and Swinnerton-Dyer's original conjecture is ∏<sub>p≤x</sub> N<sub>p</sub>/p ~ C (log x)<sup>r</sup> [BSD]. Taking logarithms,

<div class="eq">Σ<sub>p≤x</sub> [ log N<sub>p</sub> − log p ] = r · log log x + log C + o(1).</div>

Here log N<sub>p</sub> is the Boltzmann entropy of the finite set E(𝔽<sub>p</sub>), and log p is that of the reference count p. **Entropy reading.** *The excess point-count entropy, summed over primes, grows with exponent r in log log x. The rank appears as the number of hidden dimensions read by an entropy sense.* This matches DPIT's thermodynamic sense, in which the exponent of entropy counts the dimensions that heat can spread into [A1, §T1]; each independent point contributes one factor of log x, just as each dimension adds one to the exponent. To our knowledge this reading has not been stated before. The closest work we found uses free-energy language for the same products without reading the rank as a dimension [R]. Mahler measure is known to be an entropy [LSW] and to be linked to L-values of elliptic curves [Bo], but that concerns the leading coefficient, not the rank.

**What the reading needs.** Goldfeld showed that the asymptotic implies r = ord<sub>s=1</sub>L(E,s) and the Riemann hypothesis for L(E,s), with C = √2 e<sup>rγ</sup> r!/L<sup>(r)</sup>(E,1) [G]. Conrad and Kuo–Murty showed that it is equivalent to ψ<sub>E</sub>(x) = o(x log x) [C, KM], while the Riemann hypothesis gives only O(x (log x)<sup>2</sup>), one factor of log x short. Sheth proved the asymptotic under the Riemann hypothesis for all x outside a set of finite logarithmic measure [Sh]. In our terms: *the entropy sense reads the rank at every scale if and only if ψ<sub>E</sub>(x) = o(x log x)*. The equivalence is due to Conrad and Kuo–Murty; only the reading is ours. The exceptional scales are the blind scales of the sharp reading.

## 3. Chapter 2 of [O1]: the inequality as image versus video

[O1, Chapter 2] attaches to each *layout* (two long intervals of log-frequency, cut into short cells, with a random origin and random cuts) a score Q built from Frobenius at the primes. Two facts are combined:

- **Every frame (Theorem 2.8).** For every layout, Q ≥ r<sub>alg</sub> − o(1). This is the geometric sense; it comes from the heights of rational points (Section 4 below).
- **The video (Proposition 2.16 and (2.9)).** Averaged over random layouts, E Q = r<sub>an</sub>(1+P<sup>−1</sup>)<sup>2</sup>(1+η<sup>2</sup>/3) + o(1) → r<sub>an</sub>. This is the spectral sense: the prime sum with the triangular weight (L − j log p)<sub>+</sub> of Mestre and Bober [Me, Bob].

Hence r<sub>alg</sub> ≤ liminf inf Q ≤ liminf E Q = r<sub>an</sub>. In DPIT terms [A1, §25], a single frame can be fooled but a video cannot, and here every frame already shows at least the rank. The lower bound holds in every frame, so the averaged reading is enough and no exceptional set arises, in contrast to §2.

**Checked by hand (no errors found):** Definition 2.1 and the telescoping that makes the joint law a probability; Example 2.2; the velocity recurrence and its iterate (2.1)–(2.2); Example 2.4; Lemma 2.10 (if a<sub>p</sub> ≠ 0 and p ≥ 5 then θ<sub>p</sub>/π is irrational, otherwise a<sub>p</sub><sup>2</sup>/p would be an integer, forcing p | a<sub>p</sub> against |a<sub>p</sub>| ≤ 2√p < p; density of directions then makes the pair Gaussian); Lemma 2.13 (at trace zero the cycle A, D, −A, −D and a random origin cancel odd lags); the averaging over cuts (2.7)–(2.8); Example 2.15; the error bound in Proposition 2.16 (elementary Chebyshev bound Σ<sub>p<sup>j</sup>≤X</sub> log p ≪ X); and the final arithmetic. Two formulas garbled by text extraction were checked on the rendered pages.

**DPIT dictionary.** The auxiliary supersingular prime P (Elkies [E]) creates a copy of the interval on which the velocities at P are reversed, U<sub>P</sub>(x − 2 log P) = −U<sub>P</sub>(x): a mirror sense. The random origin cancels the primes of trace zero: a decoy averaged out. The random cuts make both ends of each lag use the same clipping: the two senses calibrated to one scale.

**Dependencies.** The averaged step rests on [O2]: Lemma 11.13 there assumes that every zero of the completed L-function of E lies on the critical line, which [O2, Theorem 1.1] proves; the scalar estimate cites OpenAI's paper on the extended Riemann hypothesis. Under the Riemann hypothesis for E the averaged step is classical [Bob]. A human-checkable proof of the rank inequality therefore requires a human-checkable proof of the Riemann hypothesis for E.

## 4. Section 3.1 of [O1]: the lower bound as an energy balance

Theorem 2.8 is deduced from one proposition [O1, Proposition 3.1, proved in Section 7.8]. A table of *gains* G<sub>ij</sub> is formed: one row per slot i, one column per round j of translation. A gain is the drop in penalised height when a filtration is translated, which we read as energy released. The table is counted two ways:

- **Rows: energy spent.** An extra copy of the data (the "auxiliary register") is moved along the r directions given by the rational points. Each direction costs one unit of height. The total change is kept small, so the other entries must release at least as much: Σ<sub>j</sub> W<sub>j</sub> ≥ 2 r e<sup>−r/λ</sup> − o(1).
- **Columns: energy that can be released.** In each round the release is at most the cost of moving one global reference (r A<sub>λ</sub>) plus the losses at the primes, which are the score Q: N W<sub>j</sub> ≤ 2h<sub>j</sub>(r A<sub>λ</sub> + Q + o(1)), with h<sub>j</sub> = (j+2)/N.

**Checked by hand:** Σ<sub>j</sub> h<sub>j</sub> = (N+5)/2; hence Q ≥ (2N/(N+5)) r e<sup>−r/λ</sup> − r A<sub>λ</sub> − o(1), independent of the layout; letting L → ∞ (so N → ∞) and then λ → ∞ (A<sub>λ</sub> = (λ/2)(e<sup>2/λ</sup> − 1) → 1) gives Q ≥ 2r − r = r. No errors found.

**The energy reading.** Each independent rational point is a curled-up direction whose translation costs energy, one unit each. The primes absorb the losses. Spending and losses are accounted together, and conservation forces the losses Q to be at least the rank.

**Where the prime weights come from: witness counting.** [O1, Example 3.2]: on ℤ<sup>2</sup> the conditions p | x and p | x + py each cost log p, but together they still cost only log p, because they agree mod p. Selected independently with probabilities u, v they cost (u + v − uv) log p. The shared saving, over common quotients at each prime, produces the weights log p / p<sup>k/2</sup> in Q. This is DPIT's rule for counting witnesses: two senses that share a principle count as one [A1].

## 5. What remains, and where readability breaks

| Part of the proof of rank ≤ analytic rank | Status for a human reader |
|---|---|
| Chapter 2 reduction (image vs video) | Checked here, except the step that depends on [O2] |
| Section 3.1 energy balance (Theorem 2.8 from Proposition 3.1) | Checked here |
| Proposition 3.1 (Sections 3.2–7, about 485 pages) | Not checked; needs a glossary (below) |
| Riemann hypothesis for E ([O2], 988 pages) | Not checked |
| Zeros → points (Chapters 8–15) | Not addressed in this note |

From Section 3.2 on, [O1] uses a vocabulary of its own ("lanes", "registers", "answer predicate", "Final model", "P-moderate", "Tiny") and builds on [O2] and on OpenAI's finiteness paper. Section 3.1 reads like standard mathematics; Sections 3.2 onwards do not. We see a glossary that maps this framework to standard arithmetic geometry as the next step towards a proof that people can check.

## 6. An open question in DPIT terms

The entropy sense of §2 reads the rank at every scale if and only if one more factor of log x is saved in ψ<sub>E</sub>. In the explicit formula, the fluctuation of the sharp reading is a sum of waves, one for each zero of L(E,s). Its mean-square energy Σ 1/|1+iγ|<sup>2</sup> is finite, which only limits how often the reading can fail (Gallagher's method, giving Sheth's exceptional set). The Riemann-hypothesis bound sums the amplitudes 1/|γ|, which costs (log T)<sup>2</sup>. **Question F (minimum cost per flicker).** *Is there a principle by which many small, high-frequency modes cannot flicker together briefly at low cost, so that every flicker of the sharp reading carries a minimum cost?* Such a principle would remove the exceptional set and give the 1965 form of BSD at every scale. The underlying analytic problem, ψ<sub>E</sub>(x) = o(x log x), is due to Conrad and Kuo–Murty [C, KM] and is related to Kurokawa's conjecture, which has been called the Deep Riemann Hypothesis. Question F, its formulation as a minimum cost per flicker, is posed here by the author.

## Claims and credit

All theorems and proofs discussed in §§3–4 are OpenAI's [O1, O2]. Claimed here, to the author's knowledge: the entropy reading of §2; Question F of §6, as a formulation posed by the author (the underlying problem is credited to Conrad and Kuo–Murty); the DPIT readings of §§3–4 as a dictionary; the hand check of the listed steps; and the dependency map of §5. Not claimed: any proof about BSD, the exceptional set or the Deep Riemann Hypothesis, or that OpenAI's proof was guided by DPIT. The rank's appearance as a bias in a<sub>p</sub>-races (Mazur, Sarnak, Fiorilli) is a further example of a dimension detected by a sense; we credit it and do not claim it. A priority record for the working drafts of this note was timestamped with OpenTimestamps on 29 December 2026. No expert has reviewed this note.

**Use of AI tools.** An AI model (Claude, Anthropic) was used under the author's direction for the literature searches, the line-by-line checks and the drafting. The author is responsible for the content.

<div class="refs" markdown="1">

## References

1. [A1] A. Andrews, *Reading a Hidden Dimension from Inside* (DPIT), preprint, December 2026; working paper §§T1, 25 and the agreement rule.
2. [BSD] B. J. Birch, H. P. F. Swinnerton-Dyer, Notes on elliptic curves II, J. reine angew. Math. 218 (1965).
3. [Bo] D. W. Boyd, Mahler's measure and special values of L-functions, Experiment. Math. 7 (1998).
4. [Bob] J. W. Bober, Conditionally bounding analytic ranks of elliptic curves, Open Book Series 1 (2013).
5. [C] K. Conrad, Partial Euler products on the critical line, Canad. J. Math. 57 (2005).
6. [E] N. D. Elkies, The existence of infinitely many supersingular primes for every elliptic curve over ℚ, Invent. Math. 89 (1987).
7. [G] D. Goldfeld, Sur les produits partiels eulériens attachés aux courbes elliptiques, C. R. Acad. Sci. Paris Sér. I Math. 294 (1982), no. 14, 471–474.
8. [KM] W. Kuo, M. R. Murty, On a conjecture of Birch and Swinnerton-Dyer, Canad. J. Math. 57 (2005), no. 2, 328–337.
9. [LSW] D. Lind, K. Schmidt, T. Ward, Mahler measure and entropy for commuting automorphisms of compact groups, Invent. Math. 101 (1990).
10. [Me] J.-F. Mestre, Courbes elliptiques et formules explicites, Sém. Théorie des Nombres de Grenoble 10 (1981–82).
11. [O0] OpenAI, openai/math repository, README and history, accessed 29 December 2026.
12. [O1] OpenAI, On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over ℚ, preprint, 19 December 2026.
13. [O2] OpenAI, The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers, preprint, 19 December 2026.
14. [O3] OpenAI, The strong Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ, and companion papers, preprints, 25 December 2026.
15. [R] G. Rusiashvili, Local error cancellation and entropy-cascade bounds in Hasse–Weil Euler products for elliptic curves, Zenodo 25416899, December 2026.
16. [S] A. Sutherland, Verification of OpenAI's BSD challenges, math.mit.edu/~drew/openai-bsd/, updated 24 December 2026.
17. [Sh] A. Sheth, Euler product asymptotics for L-functions of elliptic curves, IMRN 2025, no. 14, rnaf214.
18. [Q] K. Kakaes, OpenAI claims another Millennium Prize Problem, Quanta Magazine, 21 December 2026.

</div>
