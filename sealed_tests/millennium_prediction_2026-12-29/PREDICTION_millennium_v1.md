# Sealed prediction: one thread through the seven Millennium problems (Ajay Andrews, 29 Dec 2026)

Idea and direction: Ajay Andrews ("something common runs through all of it: cutting planes, finding a
dimension"). Drafted with Claude. Sealed before the targeted check of OpenAI's RH-for-E paper [36].

## The common thread (hypothesis)
Each Millennium problem has a **border**: a dimension, exponent or line where the decisive quantity is exactly
marginal. Below the border the problem is known; above it the answer can flip. At the border the controlling
quantity appears as **one log unit** (the log-resolution principle, Zenodo 25735125). Successful proofs read the
hidden structure **from inside, by averaging one measurement over many cuts or scales** (Crofton-type averaging,
Ricci flow, renormalization, the explicit formula): DPIT's method.

## The seven, read this way (facts from the literature; the reading is the hypothesis)
| Problem | Border | Known side | Log unit at the border | Averaging method |
|---|---|---|---|---|
| Poincaré (solved) | dimension 3 (and smooth 4) | n ≥ 5 Smale 1961; n = 4 topological Freedman 1982; n = 3 Perelman 2003; smooth 4 claimed false by OpenAI (4 Dec 2026) | (none needed; Perelman's monotone W-entropy and reduced volume read geometry across scales) | Ricci flow over scales, entropy |
| Riemann hypothesis | the line Re s = 1/2 | zero-free region near Re s = 1 | RH ⇔ π(x) = Li(x) + O(√x log x) (von Koch 1901): exponent 1/2 plus one log | explicit formula, sums over primes |
| BSD | rank = order of vanishing | rank ≤ 1 (Gross-Zagier, Kolyvagin) | r·log log x; one more log x saved reads r (Ajay, Zenodo 25731856) | prime sums with a triangle weight in log scale |
| Yang-Mills mass gap | spacetime dimension 4 | 3-D abelian Higgs mass gap (Goldstein-Guevara, Lean, Dec 2026) | 4-D coupling is marginal: it runs by logarithms (asymptotic freedom) | block averages over scales (Bałaban) |
| Navier-Stokes | critical scaling (2-D critical, 3-D supercritical) | 2-D global regularity (Ladyzhenskaya); hyperdissipative NS with only a log of supercriticality (Tao 2009) | Tao's theorem holds exactly up to a log | energy across scales |
| P vs NP | polynomial vs exponential exponent | ETH refuted by a (log n)^(1/2) factor (OpenAI, Oct 2026); resolution 2^Θ(n^(1−1/d) log n) (Ajay) | log n inside the exponent | counting over boundary sites |
| Hodge | dimension 4 (codimension-2 classes) | divisors (Lefschetz (1,1)); dimension ≤ 3 | **none found**: the log-unit part does not apply here | (open) |

## Predictions (dated, checkable)
P1. **[36], targeted.** The step of OpenAI's RH-for-E paper that rules out zeros off the critical line (Part III,
    pp. 932-983) is decided at one log unit: a zero at real part 1 + δ produces a term of order e^(δL) (L = log of
    the cutoff), which must beat bounds that are exact to o(1) after normalization by L. If Part III instead
    closes by a power saving with no log-scale normalization, P1 fails.
P2. **Order of falling.** Problems whose border carries a log unit that is already controlled on one side fall
    before those where it is not: after BSD and RH-type results, the next movement is in Navier-Stokes (toward
    blow-up, the supercritical side, as OpenAI's Sept 2026 "universal computation" result points) before
    4-D Yang-Mills; P vs NP and 4-D Yang-Mills come last.
P3. **Hodge is the exception.** Hodge carries no log unit; if it falls, it falls by an algebraic construction
    (classes on abelian fourfolds), not by scale-averaging. If Hodge falls by a scale-averaging argument with a log
    unit, the reading of the thread is wrong for Hodge.
Failure condition for the thread as a whole: if P1 fails and the next two Millennium-level results do not show a
border with a log unit or a scale-averaging proof, the common-thread hypothesis is not supported.
