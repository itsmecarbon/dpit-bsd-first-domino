# Result: DPIT signature vs the 2026 domino chain (unsealed 29 Dec 2026)

- The seal held: all three sealed files matched the manifest before the key was opened.
- Scores were made blind by an independent agent; scores.json has its own SHA-256 in SCORES_sha256.txt.

| Group | Signature present | Pre-registered test |
|---|---|---|
| Strict chain (379, 382, 385, 386, 387) | 2 / 5 | H1: one-sided Fisher p = 0.017, **passes** |
| Late phase (378 to 387) | 2 / 10 | H2: p = 0.058, **does not pass** |
| Controls (30 random earlier families) | 0 / 30 | |

## Reading, with its limits
- The only two hits are the two BSD families (386, 387). In both, the signature is the BSD statement itself:
  rank = order of vanishing.
- The scorer gave 0 to the chain's root (379, tensor geometry). Its summary determines exponents (matrix
  multiplication 9/4, logarithmic exponent 1/2) but names no counting integer behind them. The scorer also
  gave 0 to the ETH disproof (378) and to the arithmetic links (382 to 385).
- So, at the level of the one-paragraph summaries, the DPIT signature sits at the **end** of the chain and
  is not seen running **along** it. H1 passing mostly reflects that BSD has the signature and the random
  controls do not.
- Weakness: the criterion was written by someone who had just read BSD as "rank = growth exponent". A
  criterion that fits BSD was therefore likely. The test is only as strong as this.
- The test saw summaries, not papers. Whether the tensor root defines its spectral points as growth
  exponents of a rank (which would satisfy the criterion) needs the paper itself. That is the next small
  step, and it can be scored the same blind way.

## Addendum result: the root paper itself (sealed prediction: 1; blind score: 0)
- The prediction failed. The blind scorer's reason: Theorem 1.1 determines a real number (the mean width
  W(S), a distance) as the coefficient of log2 q. It does not pin down a counting integer through an exponent.
  Rank is only a tool averaged over cuts.
- This agrees with the summary-level score. Under the sealed criterion, the DPIT signature is at the end of the
  chain (BSD) and not at its root. Recorded as it stands.
- Post-hoc observation, formed after seeing this result and therefore not tested: the root reads a hidden
  geometry (distances, widths) from inside, by averaging one measurement (log matrix rank) over many cuts or
  projections. That matches DPIT's "reading a hidden dimension from inside" in spirit, and Phase 55 (6 Dec) in
  design. The mechanism is classical integral geometry (Crofton: a length is an average over hyperplane
  crossings). Any test of it needs a new, separately sealed criterion.
