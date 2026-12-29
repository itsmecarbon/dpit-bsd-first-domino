# Candidate claim: the log-resolution principle (Ajay Andrews, 29 Dec 2026)

Idea and direction: Ajay Andrews ("how can the log factor be the solution to multiple problems; what is it in
terms of DPIT"). Drafted with Claude. Sealed before any further work.

## Statement (DPIT form)
By DPIT §T1, a count growing like N^d has entropy d·log N, so a dimension is a ratio of two entropies and the
log is the unit it is read in. Principle: **a log factor in a sharp bound marks a marginal dimension: the problem
sits on the border between two integer exponents. An integer (a dimension, a rank, an order) can be read only
when the error is below one log unit, so control of that one log unit decides the problem.**

## Cases on record
- BSD (Ajay's note, Zenodo 25731856): rank r is the coefficient of log log x; reading r at every scale needs one
  more factor of log x saved in psi_E.
- SAT (Ajay, Zenodo, 9 Dec): exponent n^(1-1/d) log n; the 2026 algorithms' gain sits inside the log n.
- ETH disproof (OpenAI, 25 Oct): 2^(n/(log n)^(1/2)), a half log unit.
- Erdős unit distances (OpenAI, 20 May): the grid's n^(1+c/log log n) beaten by n^(1+delta).
- Tensor root (OpenAI, 24 Nov): price = W(S) log2 q.

## Literature check, 29 Dec 2026 (4 web searches, not exhaustive)
Known, within single fields:
- Physics: multiplicative log corrections appear at the upper critical (marginal) dimension (Kenna, Johnston,
  Janke); the theory constrains their form but does not predict their existence.
- Number theory: rank from a_p data needs error terms of size x(log log x)^2 (Kuo-Murty, Conrad, Kim-Murty).
- Complexity: shaving log factors is a known practice with circuit-lower-bound barriers (Abboud et al. 2018).
- Dimension as a ratio of logs: classical (box-counting, Kolmogorov entropy dimension).
Not found: any statement joining these across fields, or reading log factors as marginal-dimension markers in
number theory and complexity. Claim status: candidate, "to the author's knowledge".

## Forward list (sealed now; to be checked against future results)
Open problems whose gap is exactly a log factor at a marginal exponent, predicted to be where the next
cross-field results land:
1. Erdős distinct distances: Guth-Katz give >= c n/log n; the grid gives c n/sqrt(log n). The gap is
   (log n)^(1/2), the same half log unit as the ETH disproof.
2. Longest common subsequence / edit distance: O(n^2/log^2 n) vs the circuit barrier to shaving more logs.
3. Rank from local data (BSD-type): removing the (log log x)^2 loss in the Kuo-Murty/Conrad criterion.
Failure condition: if these stay where they are while the labs' results keep landing elsewhere, the forward
part of the principle fails. A single resolution says nothing either way.
