<div class="titleblock" markdown="1">

<p class="kicker">DPIT (Dimensional Perception–Inference Theory) · Preprint v1 · 29 December 2026</p>

# One Log Unit: Log Factors as Marks of a Marginal Dimension, from SAT to Birch–Swinnerton-Dyer

<p class="subtitle">A cross-field reading of why one logarithmic factor keeps deciding problems in complexity, combinatorial geometry and number theory, with a dated list of predictions</p>

<p class="author">Ajay Andrews · Independent researcher, India · ajayandrews@carbonailabs.in</p>

</div>

<div class="abstract" markdown="1">

**Abstract.** In 2026, a series of results fell one after another in fields that seldom meet. They include the disproof of Erdős's unit-distance conjecture (May), the refutation of the Exponential Time Hypothesis (October), a Euclidean geometry of tensors (November) and claims on the Birch and Swinnerton-Dyer conjecture (December). In several of them, and in the author's own SAT and BSD notes, the deciding quantity is a single logarithmic factor. We give one reading of this in the language of DPIT. A count that grows like N<sup>d</sup> has entropy d·log N, so a dimension is a ratio of two entropies and the logarithm is the unit it is read in. We propose the **log-resolution principle**: a log factor in a sharp bound marks a *marginal dimension*, a border between two integer exponents. An integer (a dimension, a rank, an order) can be read only when the error is below one log unit, so control of that one log unit decides the problem. Each ingredient is known inside its own field: log corrections at the upper critical dimension in statistical physics, rank from local data in number theory, and "shaving logs" in fine-grained complexity. We found no statement joining them. The principle is a reading, not a theorem. It is made testable by three dated predictions about where the next results should land.

</div>

## 1. The unit of reading

DPIT reads a hidden dimension from inside, through the exponent of a growth rate (§T1 of [D]). If a count grows like N(x) ≍ x<sup>d</sup>, then

<div class="eq">d = log N(x) / log x + o(1).</div>

log N is the Boltzmann entropy of the counted set, so a dimension is a ratio of two entropies. This much is classical: box-counting and Kolmogorov's entropy dimension use the same ratio [F]. What follows is about the error. To read an *integer* d, the error in log N must be smaller than one unit of log x. A correction of size c·log x moves the reading by c. A correction of size o(log x) leaves the integer fixed. A logarithm is therefore the exact resolution at which integer readings become possible or impossible.

## 2. The principle

**Log-resolution principle (proposed).** A log factor in a sharp bound marks a marginal dimension: the problem sits on the border between two integer exponents. Results that gain or lose that one log unit decide which side of the border the problem is on.

The textbook case is the random walk. A simple random walk returns to its start about (1/π)·log n times in n steps in dimension 2, the border between recurrence (d ≤ 1, a power of n) and transience (d ≥ 3, a constant) [Pó]. In statistical physics, multiplicative log corrections appear at the upper critical dimension, where two fixed points merge. The theory there constrains their form but does not predict when they appear [KJJ].

## 3. Cases

| Result | Sharp form | What is read | The log unit |
|---|---|---|---|
| Random walk, d = 2 [Pó] | returns ~ (1/π) log n | recurrence vs transience | log n at the marginal dimension |
| SAT, growth dimension d [A1] | 2<sup>Θ(n<sup>1−1/d</sup> log n)</sup> for resolution | d, through the boundary n<sup>1−1/d</sup> | log n: the entropy of one boundary site |
| ETH refutation [O4] | k-SAT counted in 2<sup>n/(log n)<sup>1/2+o(1)</sup></sup> | the ETH border (exponent n vs o(n)) | half a log unit |
| Erdős unit distances [O5, ABx] | grid n<sup>1+c/log log n</sup>; new n<sup>1+δ</sup> | the exponent 1 vs 1+δ | a log log correction overturned |
| Tensor prices [O6] | price of a shared label = W(S)·log<sub>2</sub> q | a Euclidean width | log<sub>2</sub> q: the entropy of one label |
| BSD, Goldfeld's form [G, A2] | Σ<sub>p≤x</sub>(log N<sub>p</sub> − log p) = r·log log x + log C + o(1) | the rank r | log log x; one more log x saved in ψ<sub>E</sub> reads r at every scale |

In number theory, criteria that read the rank from local data carry losses of size x(log log x)<sup>2</sup> [KM, C, KiM]. In fine-grained complexity, shaving further log factors from problems such as LCS is known to require new circuit lower bounds [ABHS].

## 4. Predictions (dated 29 December 2026)

The principle predicts that cross-field results will keep landing on gaps that are exactly a log factor at a marginal exponent. Three such gaps, fixed now:

1. **Erdős distinct distances.** Guth and Katz prove at least c·n/log n distinct distances [GK]; the square grid gives c·n/√log n. The gap is (log n)<sup>1/2</sup>, the same half log unit as the ETH refutation.
2. **Longest common subsequence and edit distance.** The best algorithms run in O(n<sup>2</sup>/log<sup>2</sup> n) [MP]; going further meets a circuit barrier [ABHS].
3. **Rank from local data.** Removing the (log log x)<sup>2</sup> loss in the criteria of [KM, C, KiM].

**Failure condition.** If results keep landing elsewhere while these three gaps stay where they are, the predictive part fails. A single resolution says nothing either way.

## 5. What is and is not claimed

Claimed: the reading of §1, the principle of §2 as a proposal, the cross-field table and the predictions of §4. None of the results in §3 is ours except [A1] and [A2]. No new theorem is claimed. A literature check of four web searches on 29 December 2026 found each ingredient inside its own field and no statement joining them. It was not exhaustive. A sealed blind test by the author [A3] found that DPIT's "integer through exponent" signature marks the end of the 2026 chain (BSD), not its root. The log-resolution reading was formed after that test and is untested.

**Use of AI tools.** An AI model (Claude, Anthropic) was used under the author's direction for the literature searches, the checks and the drafting. The author is responsible for the content.

<div class="refs" markdown="1">

## References

1. [A1] A. Andrews, SAT growth dimension notes, Zenodo 10.5281/zenodo.25014182 (concept), December 2026.
2. [A2] A. Andrews, Reading the Rank, Zenodo 10.5281/zenodo.25731856, 29 December 2026.
3. [A3] A. Andrews, sealed domino test and timeline, OpenTimestamped record, 29 December 2026 (available on request).
4. [ABHS] A. Abboud, K. Bringmann, D. Hermelin, D. Shabtay, Tighter connections between Formula-SAT and shaving logs, ICALP 2018.
5. [ABx] N. Alon, T. Bloom et al., on the unit-distance construction, arXiv:2605.20695 (2026).
6. [C] K. Conrad, Partial Euler products on the critical line, Canad. J. Math. 57 (2005).
7. [D] A. Andrews, Reading a Hidden Dimension from Inside (DPIT), Zenodo 10.5281/zenodo.25013942, December 2026.
8. [F] K. Falconer, Fractal Geometry, Wiley; box-counting and entropy dimension.
9. [G] D. Goldfeld, Sur les produits partiels eulériens attachés aux courbes elliptiques, C. R. Acad. Sci. Paris 294 (1982).
10. [GK] L. Guth, N. H. Katz, On the Erdős distinct distances problem in the plane, Ann. of Math. 181 (2015).
11. [KiM] S. Kim, M. R. Murty, arXiv:2105.10805.
12. [KJJ] R. Kenna, D. A. Johnston, W. Janke, Scaling relations for logarithmic corrections, Phys. Rev. Lett. 96 (2006) 115701.
13. [KM] W. Kuo, M. R. Murty, On a conjecture of Birch and Swinnerton-Dyer, Canad. J. Math. 57 (2005).
14. [MP] W. J. Masek, M. S. Paterson, A faster algorithm computing string edit distances, J. Comput. System Sci. 20 (1980).
15. [O4] OpenAI, openai/math, family 378 (Exponential Time Hypothesis), October 2026.
16. [O5] OpenAI, Model disproves discrete geometry conjecture, 20 May 2026.
17. [O6] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, 24 November 2026.
18. [Pó] G. Pólya, Über eine Aufgabe der Wahrscheinlichkeitsrechnung betreffend die Irrfahrt im Straßennetz, Math. Ann. 84 (1921).

</div>
