# Score of sealed addendum P1′ (scored 29 Dec 2026, after the outline/Part I and Part III checks)

Seal: MANIFEST_P1prime_sha256.txt matched before scoring. Evidence: 16_RH_check/outline_partI_check.md and
partIII_check.md (independent agents, told nothing about P1′).

## The exclusion step, as the checks found it
- A zero with real part β > 1/2 gives, after Gaussian smoothing and random lifts, a prime sum exceeding
  (log q)/d by m^(−1+ξ), with m ≍ X^(1/2−δ) (Lemma 3.3, p. 20). Under RH the excess is capped at X^(−1/2) m^ξ.
- The zero is used only in §12.2.2 (p. 81): gain Γ_W ≥ m(log q/d + m^(−1+ξ)) against the size bound
  h_z ≤ m log q/d + **o(log m)**, margin m^ξ/2. This drives e(T) ≤ o(1) (Thm 5.5).
- Construction without primes (Thm 5.6): e(T) ≥ (Δ log q/100)·A, A = ⌊√(log m)⌋ → ∞. Contradiction.

## P1′ (decided at one log unit; exact to o(1) after normalising by a log): SUPPORTED, with one refinement
- The decisive size bound is exact to o(log m) in units of log q (normalisation |L°|_log = log q), and the
  contradiction is between o(1) and a quantity growing like √(log m)·log q. Logs carry the decision, not error terms.
- Refinement: the deciding growth is **half a log unit**, (log m)^(1/2), not a full one. The same half-log appears in
  OpenAI's ETH refutation (2^(n/(log n)^(1/2))) and in the Erdős distinct-distances gap of the forward list.
- The failure condition (a fixed power saving with no logarithmic normalisation decides it) did not occur: the zero's
  power gain m^ξ is consumed against a size bound that is tight to o(log m).

## P1′b (the zero's offset is read as a growth exponent): SUPPORTED
- The offset becomes the exponent ξ in m^ξ, with savings "k·m^ξ/2 per power" over copies. That is DPIT §T1: the hidden
  quantity is read as the exponent of growth under taking powers.

## Limits of this score
- It scores where and how the decision is made, not whether the proof is correct. Correctness depends on Theorem 4.2
  ([ACH] Thm A.1, unrefereed) and on Parts IV-VI (checks pending).
- The criterion was written by the person who proposed the principle; the checks were blind to it.
