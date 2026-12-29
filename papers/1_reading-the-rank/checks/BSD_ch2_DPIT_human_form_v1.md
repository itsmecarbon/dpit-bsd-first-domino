# Chapter 2 of OpenAI's BSD rank proof, in DPIT form (v1)

Ajay Andrews, Carbon AI Labs. Working draft, 29 December 2026. Private. No expert has reviewed it.

**What this is:** a human-checkable reading of Chapter 2, "The analytic rank as a limit of prime sums" (pages 13-21), of OpenAI, *On the Birch and Swinnerton-Dyer Conjecture for elliptic curves over Q* (github.com/openai/math, 19 December 2026). All mathematics below is OpenAI's unless marked **[DPIT]**; the DPIT parts are a reading, not new theorems. Each step was checked by reading against the PDF; formulas that the text extraction garbled were checked on the rendered pages.

---

## 1. The chapter in one paragraph (DPIT form)

Chapter 2 proves rank E(Q) <= ord_{s=1} L(E,s) (Theorem 1.2) from two readings of one quantity, a **score Q** attached to each **layout**: two long intervals of log-frequency, cut into short cells.

- **Sight (the points):** every layout scores at least r_alg - o(1) (Theorem 2.8, proved in Chapters 3-7 from heights of rational points).
- **Entropy/spectral sense (the primes):** averaged over random layouts, the score tends to r_an (Sections 2.3-2.5, from point counts at primes).
- **Minimum <= average:** r_alg <= liminf inf Q <= liminf E Q = r_an.

**[DPIT]** This is image vs video (working paper section 25): every single frame shows at least r_alg; the video, the average over frames, shows exactly r_an. Because the lower bound holds for *every* frame, the averaged sense suffices, and no exceptional set arises (contrast Sheth, IMRN 2025).

## 2. Dictionary [DPIT]

| OpenAI's object | Role | DPIT reading |
|---|---|---|
| Layout: intervals I, I', cells, cuts, origin | one way of looking | one frame / one placement of the senses |
| Score Q (2.4)-(2.5) | the quantity both senses read | the shared measurement of the agreement rule |
| Theorem 2.8: inf over layouts of Q >= r_alg - o(1) | geometric sense, every frame | sight: each independent point is one direction, contributing one unit |
| E_layout Q -> r_an | averaged prime sum (Bober's triangular weight) | entropy sense; the video |
| Velocities U_p, recurrence (2.1) with roots e^{+-i theta_p} | Frobenius at p as a rotation by theta_p | each prime is a sense with its own fixed rotation |
| Auxiliary supersingular prime P, copy I' = I - 2 log P with U_P(x - d) = -U_P(x) | a mirror copy whose velocities are reversed | mirror world (phases 18-19): a reflected sense used for comparison |
| Random origin (Lemma 2.13) | cancels primes of trace zero | decoy cancellation: a sense with no rotation is averaged out |
| Random cuts (2.7)-(2.8) | same odd function at both ends of a lag | the two senses calibrated to the same scale |
| Overlap (L - y)_+ in Example 2.15 | the triangular weight | the frame-averaging kernel |

## 3. The steps, with check status

**Legend:** **C** = checked here by reading; complete in itself. **D** = depends on a result outside Chapter 2 (named).

| Step | Content | Status |
|---|---|---|
| Def. 2.1 | Joint law of two filtrations: Pr(X >= u, Y >= v) = dim(F^u ∩ G^v)/dim V; masses are nonnegative and telescope to 1 | **C** |
| Ex. 2.2 | Three lines in a plane: pair laws need not come from one joint law | **C** |
| Def. 2.3, (2.2) | Velocity laws: N(0,2) marginals; U(x - l) + U(x + l) = 2cos(theta) U(x); iterate by the cosine addition law | **C** |
| Ex. 2.4 | Gaussian model A cos(n theta) + D sin(n theta) satisfies the law; covariance at lag j is 2cos(j theta) | **C** |
| Def. 2.5 | Uses arbitrarily large supersingular primes (a_P = 0) | **D**: Elkies 1987 (classical, published) |
| Def. 2.6-2.7 | Profiles f, g, clipping radii; score Q = -X/2; averaging the common u kills mixed terms, coefficient 1/3 | **C** |
| Lemma 2.10 | If a_p ≠ 0 (p >= 5), theta_p/pi is irrational (else a_p^2/p would be an integer, forcing p dividing a_p, impossible since abs(a_p) <= 2 sqrt(p) < p), so the directions (cos n theta, sin n theta) are dense; the characteristic function of (A_0, D_0) is then e^{-abs(xi)^2} everywhere, so the pair is Gaussian | **C** |
| Ex. 2.11, Lemma 2.13 | At trace zero the cycle A, D, -A, -D; shifting the origin by one step flips the sign of odd-lag products; the average equals the Gaussian correlation (0 for odd j, by oddness) | **C** |
| (2.7)-(2.8) | Averaging over independent uniform cuts: E g = beta J, E f[v]_kc = 2J psi_k(v) | **C** |
| Ex. 2.15 | Overlap of J with its translate: ((1 + P^-2)(L - y)_+ + P^-1(L - abs(d - y))_+)/L^2 | **C** |
| Prop. 2.16 | -2 E Q = beta^2 S(J) + 4 T_psi1(J) + (4 eta^2/3) T_psi(1/eta)(J) + O((B^2 + 1)/L); error from pairs sharing a cut bounded by Chebyshev's elementary bound sum over p^j <= X of log p << X | **C** |
| S(J) = O(1/L) | the scalar sum cancels its correction | **D**: [36] (11.7), Lemma 11.13 (11.8). Its proof cites OpenAI's ERH paper (Dec 11, 2026), [AAC] and [Sernau] for zeta |
| (2.9) | T_psi(J) = -(r_an/2)(1 + 1/P)^2 + O(1/L + e^{-R^2/8}) | **D**: [36] Theorem 12.3 and Corollary 12.5. These rest on (11.9), which assumes "every zero of the completed elliptic L-function lies on Re s = 1": the Riemann hypothesis for E, proved in [36] (Theorem 1.1) |
| Proof of Thm 1.2 | E Q = r_an(1 + 1/P)^2(1 + eta^2/3) + o(1) -> r_an as eta -> 0, log P > 20L; combined with Theorem 2.8 | **C** (arithmetic checked), given Theorem 2.8 and (2.9) |
| Theorem 2.8 | inf Q >= r_alg - o(1) | **D**: Chapters 3-7 (pages 21-505) |

**No errors found** in the steps marked C. Two places where the text extraction garbled formulas (Prop. 2.16 and the final mean) were checked on the rendered pages and are consistent: -2EQ = -2 r_an(1 + 1/P)^2(1 + eta^2/3) gives E Q = r_an(1 + 1/P)^2(1 + eta^2/3).

## 4. What a human must still verify for Theorem 1.2

1. **Chapters 3-7** (about 485 pages): the lower bound, Theorem 2.8.
2. **[36], The Riemann hypothesis for elliptic curves over Q and their symmetric powers** (988 pages; OpenAI, 19 Dec 2026): Theorem 1.1 (RH for E), Lemma 11.13, Theorem 12.3, Corollary 12.5.
3. **OpenAI's ERH paper** (11 Dec 2026), as cited inside [36] Lemma 11.13 for the scalar estimate.
4. **[34], the finiteness paper**, for the constructions in Chapters 3-5.

The averaged sense is classical once RH for E is granted: with the triangular weight, Bober (2013) recovers r_an as a limit under RH, following Mestre (1982). OpenAI's [36], Corollary 1.4, says: "Theorem 1.1 supplies the hypothesis."

## 5. Consequence for the DPIT project [DPIT]

- The entropy sense reads r_an only through RH for E. In DPIT terms, the video is trustworthy only if no tiny mode grows; that is what RH guarantees. This is the same structure as the open flicker question (claims register, section I): RH controls the video, and Deep RH would be needed for every single frame.
- A human-verifiable proof of Theorem 1.2 therefore stands or falls with a human-verifiable proof of RH for E. In page count, [36] is the larger task.

## 6. Chapter 1

Chapter 1 (pages 1-12) is the introduction. It states the results, reviews history and sketches the proof. It contains no proof step that needs testing. Its worked examples (1.4, 1.5) are classical intersection calculations. In the human form, Chapter 1 is replaced by this document's Section 1 and an overview of all chapters in the same DPIT language.
