# OpenAI's RH / ERH paper (11 Dec 2026, 145 pp.): combined check (29 Dec 2026)

Five independent agent checks, all parts covered. Reports in this folder.

| Range | Statements | Checked | With gap | Not checked |
|---|---|---|---|---|
| §1, §2 outline, Part I (pp. 1-37) | 70 | 58 | 5 | 7 (rest on Parts II-VI and [ACH]) |
| Part II, tensor functionals (pp. 37-62) | 38 | 35 | 3 | 0 |
| Part III, the zero is used (pp. 62-86) | 42 | 39 | 3 | 0 |
| Parts IV-V, digits and reflection (pp. 86-123) | 50 | 41 | 8 | 1 (Thm 13.2 high digits, needs Part VI) |
| Part VI and App. A (pp. 124-145) | 21 | 18 | 3 | 0 |
| **Total** | **221** | **191** | **22** | **8** |

- Errors found: one, harmless (p. 22: a missing complex conjugate in the Deuring/Serre identity; the class is chosen
  existentially, so the argument is unaffected).
- Numerical tests: all passed (explicit formula vs the first 200 zeros of ζ to 2e-16; Dwork valuations exact for
  p = 2, 3, 5, 7; all constants and exponent chains).
- Circularity: none (Appendix A is downstream of Theorem 1.1).
- Structure: e(T) ≤ o(1) if a zero has Re > 1/2 (Part III, the only place the zero is used, p. 81) against
  e(T) ≥ (Δ log q/100)·A − o(A), A = ⌊√log m⌋, Δ ≈ 0.0271 (Parts IV-VI, no primes, no zero).
- Effectivity: the steps only bite at astronomically large sizes (ln m ~ 10^7-10^8); no numerical test of the whole
  argument is possible.

## What the proof rests on (not checked here)
1. **[ACH] Theorem A.1** (OpenAI, 11 Dec), the tensor product formula (Thm 4.2 / (2.6)). Carries the whole arithmetic
   upper bound. Most load-bearing input.
2. **[Geom]** (OpenAI, 24 Nov), "Euclidean geometry in the asymptotic spectrum of tensors" = the root of the domino
   chain (family 379). Defines the functional H; the mirror/reflection step of Part V (§16) rests on it.
3. **[ATG]** (OpenAI, 11 Dec), arithmetic tensor geometry: restriction, copy bound, Gaussian cut formula.
Correction (29 Dec, from openai/math lean/docs/384.md): OpenAI DOES give Lean comparator statements for ERH, the
classical RH and GRH for Dirichlet characters, and independent machine checks are reported to pass (Sutherland).
The Part VI agent's remark that no Lean formalisation is claimed in the paper's text is about the PDF only.
Lean confirms the formal statements; it does not supply a human-readable account (the gap this work addresses).

## Verdict
Internally consistent at every step that could be checked inside the 145 pages. Whether it proves RH depends on
[ACH], [Geom] and [ATG]. Sealed prediction P1′ (log-resolution) and P1′b: supported (see
15_millennium_prediction_2026-12-29/SCORE_P1prime_ERH.md).
