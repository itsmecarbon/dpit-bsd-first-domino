# BSD rank theorem through DPIT: the whole proof, in human terms (architecture map v1, 29 Dec 2026)

Idea and direction: Ajay Andrews (DPIT as the human-verifiable form). Drafted with Claude.
Source: OpenAI, "On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q", 19 Dec 2026,
896 pages; its outline and proof sketch (§1.3, pp. 3-11). All mathematics is OpenAI's.

**Status of each part.** "Checked" = checked line by line (Ajay's note, Zenodo 25731856). "Mapped" = translated
from OpenAI's own sketch and outline, not yet checked line by line. A map is not a verification.

## The one question the whole proof answers
Can a being see the independent directions of a hidden lattice (the rational points, made Euclidean by the
canonical height) before finding a single point in it, using only counts made prime by prime?
That is DPIT's founding question: read a hidden dimension from inside, through counts.

## The common instrument: counting lost freedom (Example 1.4)
When two curves on a surface cross, demanding that sections agree on both costs exactly one linear condition per
crossing. So **a count of points becomes a loss of freedom (a codimension)**. For the diagonal and the graph of
Frobenius, the loss is the point count #C(F_{p^j}). The arithmetic version imposes congruences from many primes
on one common space of sections (OpenAI's "synthetic intersection theory").
DPIT reading: a point count is a measured *deficit*. Hidden structure shows up as freedom you lose.

## The sense: T_L reads the analytic rank (checked: Chapter 2)
T_L = −(2/L²) Σ (L − j log p) A(p^j) log p / p^j = r_an + O(1/L), with L the log of the cutoff.
DPIT reading: the explicit formula is the "video" (the average over all primes, at every scale). Error O(1/L):
the rank is read to a precision of one over the log scale. This is the log-resolution principle at work
(Zenodo 25735125): the integer r_an becomes readable once the error falls below one log unit.

## Part I: points force vanishing, m ≤ r_an (Chapters 2-7, pp. 13-505)
| Ch. | Pages | What it does | DPIT reading | Status |
|---|---|---|---|---|
| 2 | 13-20 | analytic rank as a limit of prime sums | the video sense | checked |
| 3 | 21-117 | two estimates for one change of height, 2m ≤ W ≤ m + Q | the energy balance: an extra copy gains 2 units per direction, the others must lose as much | §3.1 checked (Ajay's note); §3.2-end: 68/94 checked, 15 with gaps, 11 not checked (imported from [34]); no errors (ch3_rest_check.md). Lemma 3.87 gives the weight log p/p^{k/2} |
| 4 | 118-298 | canonical height and translating flags | moving along each hidden direction costs exactly t² (Σ‖t e_i‖² = m t²); translation energy is a quadratic form (Thm 4.25) | pp. 118-209: 66/80 checked (55 definitions), 7 with gaps, 7 not checked (4.14, 4.16, 4.74, 4.75 proved elsewhere); no errors (ch4a_check.md). pp. 210-298: 37/55 checked (26 definitions), 16 with gaps, 2 not checked (Thm 4.74 as a whole; Assumption 4.98, proved in Prop 5.12); no errors; main output Thm 4.121 gives the correlation 2cos θ_q used in Ch. 5 (ch4b_check.md) |
| 5 | 299-352 | translated flags on one common space of sections | all senses must act on one shared object | Ch. 5: 21 checked, 20 with gaps, 3 not checked (ch5_6_check.md) |
| 6 | 353-416 | comparing translated flags at a prime | prime by prime "frames": where two conditions coincide mod p; E[U_iU_{i+k}] = p^{-k/2}A(p^k) brings the point counts in | Ch. 6: 52 checked (38 definitions), 4 with gaps, 17 not checked, including all arithmetic-content results 6.8-6.33; no errors |
| 7 | 417-505 | the upper bound: mean of Q → T_L → r_an | each prime pair contributes (log p/p^{j/2})·(A(p^j)/p^{j/2}); the triangle weight (L − j log p) gives exactly T_L | 24 checked, 27 with gaps, 3 not checked, 33 definitions; all normalizations (2/L, −1/2, m t²) recomputed and consistent; no errors (ch7_check.md) |
Core: each independent point is one direction, worth one unit of height energy. The energy budget forces
m ≤ Q, and Q averages to r_an. **Image vs video:** every frame shows at least the rank; the average shows r_an.

## Part II: vanishing forces points, r_an ≤ rank (Chapters 8-15, pp. 506-888)
| Ch. | Pages | What it does | DPIT reading | Status |
|---|---|---|---|---|
| 8 | 506-556 | order of vanishing in a count of sections: coupling two variables loses r·|q|² of dimension (limit w₁w₂ − r|q|²) | **the rank is read as a dimension deficit**, the DPIT signature exactly: an integer counting directions, read from how much freedom is lost | checked: 40/50 statements; 7 with gaps (all inputs from [36]), 3 definitions copied from [36] not checked; no errors found (ch8_pilot_check.md) |
| 9 | 557-615 | recovering degrees by varying vanishing conditions | vary two conditions together to get cross terms: inner products from squared lengths | Ch. 9 + 11 jointly: 37/64 checked, 23 with gaps (Ch. 8 and [36] inputs), 4 not checked; no definite errors (ch9_11_check.md) |
| 10 | 616-730 | counting independent translations: a random Gram matrix has rank 4r; second moment, a missing direction would cost 1/16 | **count the hidden dimension from many random views**; each direction appears 4 times (one per quaternion coordinate) | 47/80 checked, 31 with gaps (mostly Part I of [36] and Ch. 8-9 inputs), 2 not checked; Lemma 10.80 checked with every constant; no definite errors. β = 1/r_an imported from Ch. 9 and [36] (ch10_check.md) |
| 11 | 731-755 | translating vanishing conditions on the curve | | see Ch. 9 row |
| 12 | 756-792 | a basis compatible with Frobenius: two commuting quaternion actions split the space into 4 copies; take r orthonormal vectors in one | the hidden space is seen 4 times over; pick one copy | Ch. 12-13 jointly: 74/84 checked, 8 with gaps (inputs from [36] and Ch. 11), 2 not checked; no errors (ch12_13_check.md) |
| 13 | 793-827 | the cost of translating several variables together: slope = −min over Z of Σ w‖Z − t_i e_i‖² | translation as an energy with a minimum; translating a vertical and a horizontal condition together cancels the cost exactly (Ex. 13.22) | see Ch. 12 row |
| 14 | 828-871 | local conditions for recovering a point: translates nearly return to the origin at one prime (packing) | a recurrence: walk far, come back close | Ch. 14-16: 40 checked, 21 with gaps (mostly Ch. 14, Part I machinery), 2 not checked (tape identification; packing Thm 14.26 quoted from [34]); no errors (ch14_16_check.md) |
| 15 | 872-888 | constructing independent rational points: Frobenius test u(Z) = u(Z)^ℓ forces u(Z) ∈ F_ℓ, at many primes at once | **DPIT's agreement rule**: many primes are independent senses; when all agree, the point is real (rational in characteristic 0) | Lemmas 15.12-15.15 checked: u(z) ∈ F_q at every large q, Siegel-lemma form, divergence of Σ log q/q forces an algebraic point, degree-one places force it rational; independence checked given Thm 13.6 |
| 16 | 889-893 | applications of the rank formula | | Cor 16.1 implies RH for L(E,s); Cor 16.5 imports finiteness of Ш[ℓ^∞] from [34] |

## Frobenius as a rotation in a hidden 4-dimensional space
To each frequency the proof attaches a unit quaternion, the *phase*. Each step from s to ps multiplies it by a
unit quaternion with real part a_p/(2√p) (the Sato-Tate angle). So the primes act as rotations of a 3-sphere
inside 4-dimensional space, which no single prime shows. The rank appears as 4r: each true direction casts four
shadows. DPIT reading: the arithmetic is a 3-D being's view of a 4-D rotation, and the proof reconstructs it
from shadows.

## What this map is and is not
- It is a complete translation of the proof's **architecture** into DPIT's language, chapter by chapter.
- It is not a verification. Only Chapter 2 and §3.1 are checked line by line. Chapter 8 is being checked as a
  pilot to measure the cost per chapter.
- No new theorem is claimed. The human-checkable proof would be this map, with each "mapped" row turned into "checked".

## Dependency found by the Chapter 8 check
Chapter 8 gets r_an only through (8.2), copied word for word from the companion paper [36, Theorem 11.4, p. 968], which [36] says holds "once the zeros are on the critical line", i.e. on the Riemann hypothesis for L(E,s) proved in [36] (988 pages). Chapter 8 cites [36] in 44 places. A complete human-checkable form therefore needs [36] as well as the 896-page rank paper.

## Dependency chain to the Riemann hypothesis (verified by Claude from the PDFs, 29 Dec)
Ch. 7 (p. 419) needs Σ_{p≤x} log p = x + O(x^{2/3}), taken from [36, Lemma 3.20] "with exponent .6". [36] states that Lemma 3.20 uses the extended Riemann hypothesis for Dedekind zeta functions, [ERH, Theorem 1.1] = OpenAI family 384 (11 Dec 2026, 145 pages), which for K = Q is the Riemann hypothesis itself, with Lean proofs cited as [AAC] (Alpöge–Anonymous–Claude, readable edition by Sutherland) and [Sernau]. So the BSD rank proof rests on: [36] RH for L(E,s) (988 pp.) and [ERH] the classical RH (145 pp.). The Ch. 7 agent's flag "an open estimate" is therefore not an error in the text: it is a dependence on OpenAI's own RH claim.

## Open points to resolve (from the chapter checks)
1. **Quaternionic determinant convention (Ch. 9, pp. 565, 569, 585, 604-607).** det(·)^{r_an} with ∂log det = Re tr is consistent only for the Moore (real-trace) determinant; with the 2n×2n complex determinant, q → r_an·Π would become 2r_an·Π. Neither Ch. 9 nor (8.6)/(8.48) states the convention. To check against Ch. 10, where E tr G/m = r and rank 4r were verified.
2. **Thm 6.8 (pp. 356/358):** choosing K′ in [N², 2N²) with wK′ a power of two needs 2^a/w integral; unstated hypothesis on w, fixable.
3. **Prop 6.39 (p. 394):** Lipschitz bounds for sorting asserted without proof.
4. **p. 35, extraction trap:** Q(t) = exp(ℓ^t) in the PDF; plain text gives exp(ℓt), which breaks the ordering of scales. Matters for any machine translation.
5. **p. 37:** the remote interval [Q(2.4)^{-1}, λ^8] works only as a frequency interval; the paper does not say which reading is meant.

## Full foundation (from the Ch. 3 check)
Chapter 3's main theorems rest on three OpenAI companion preprints: [34] (finiteness of Sha for abelian varieties; the "legal/transfer" framework), [36] (RH for elliptic curves, 988 pp.) and, through [36], [35] = ERH for Dedekind zeta functions (145 pp.), which includes the classical Riemann hypothesis.
6. **Sketched steps carrying weight in Ch. 4:** the one-mask comparison on pp. 231-232 (obstacle inequality (4.7)) and the gluing of local lifts into α̃ on pp. 277-278 (Thm 4.113).
7. **Cor 16.1 (p. 889) and lim T_L = r_an (p. 5)** are of Riemann-hypothesis strength for L(E,s): they need [36] unconditionally.
8. **Cor 16.5 (p. 890)** imports finiteness of the ℓ-part of Ш from [34]; the p. 11 remark that the proofs do not use finiteness of Ш covers only Theorems 1.2 and 1.3.
9. **p. 882, Lemma 15.13:** "leading coefficient" of Φ_q should read "some coefficient" (Φ_q has no V1^{q+1} term). Wording only.

## Totals across the whole 896-page rank paper (ten agent checks, 29 Dec 2026)
| | Checked | With gap | Not checked | Total |
|---|---|---|---|---|
| All chapters 2-16 (excluding Ch. 2 and §3.1, already checked in Ajay's note) | 539 | 179 | 56 | 774 |
- Mathematical errors found: **none** (no arithmetic, index, sign or normalisation error anywhere).
- Many "checked" items are definitions; every theorem-level result that carries the arithmetic is "with gap" or "not checked", because it rests on the companion preprints.
- **Every gap points to the same foundation:** [34] (finiteness of Ш, the transfer framework), [36] (RH for elliptic curves, 988 pp.) and [35] = ERH (145 pp., which includes the classical Riemann hypothesis).
- **Verdict:** the rank paper is internally consistent at every step that could be checked inside it. Whether it is a proof depends on [34], [35] and [36].
