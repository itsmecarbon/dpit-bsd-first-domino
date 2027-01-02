# How the tensor step reaches Langlands reciprocity: a readable map

Ajay Andrews, Carbon AI Labs (independent researcher, India) · ORCID [0009-0005-6387-8894](https://orcid.org/0009-0005-6387-8894) · 2 January 2027 · version 1 · DOI [10.5281/zenodo.25884937](https://doi.org/10.5281/zenodo.25884937) · [PDF](LanglandsTensorMap_v1.pdf) · [alphaXiv](https://www.alphaxiv.org/abs/2701.tensor-step-langlands-reciprocity)

## In plain words

On 29 December 2026 an anonymous account published [constantterm/gln](https://github.com/constantterm/gln), about 18 million lines of Lean code claiming Langlands reciprocity for GL<sub>n</sub>. Computers can check that the steps follow. They don't tell a reader what the proof rests on, or why.

This page maps one part of it. **The proofs of both directions of reciprocity rest on one kind of argument, which the repository proves three times.** The argument is about four points on a square:

> Joining the opposite corners of a square is expensive. It can't be put together cheaply from pieces that only use the sides.

Each of the three versions does a different job:

| | What is proved | What it is used for |
|---|---|---|
| **A** | There is a way to measure distance in which the two diagonals together cost more than either pair of opposite sides | Counting prime numbers |
| **B** | The "crossing" pattern can't be built from a few thin squares | Building the Langlands group |
| **C** | The same as B, in arithmetic modulo a prime p | The Riemann hypothesis for varieties over finite fields |

All three are proved by contradiction with a diagonal argument: if the opposite were true, more could be compressed than is possible.

## For mathematicians

Commit [`9924a35`](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). Every step below is listed with file and line in [chains.md](chains.md).

**The three statements**

- **A.** [`PlaneNet.hasNonTreeFunctional`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/AbcAndZeta/NonTreeFunctional/Main.lean#L29): over any normed domain O there is a functional F on tensors with four legs such that
  max(d(0,1) + d(2,3), d(0,3) + d(1,2)) < d(0,2) + d(1,3).
  In a tree metric, the two largest of the three sums are always equal. Here one is strictly largest, so these distances don't come from a tree.
- **B.** [`GaussianFoundations.Seed.claim`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Foundations/PlanarCrossing/Main.lean#L17): let X(x) = 1 if x₀ = x₂ and x₁ = x₃, and 0 otherwise, on an alphabet of size 2<sup>k</sup>. It is false that, for every δ > 0 and C, and all large k, X lies in the span of arrays within 2<sup>−Ck</sup> (in the sense of `nearSpan`) of a family of at most 2<sup>δk</sup> thin squares. A thin square may have wide sides, but its diagonals carry at most 2<sup>δk</sup>.
- **C.** [`RamanujanBound.HardFields.not_crossingBuilt`](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/GaussianModel/Ramanujan/HardFields/WireCrossingDiagonalArgument/Main.lean#L79): for every prime p, the same failure for exact spans over 𝔽<sub>p</sub>.

In A the four points are the legs of a tensor, and in B and C they are the corners of the array. In each case the pairs 0–2 and 1–3 are the diagonals.

**How each one travels up**

- **A → counting primes.** The functional can be chosen to obey a Liouville-type inequality (`Tensor.exists_obeysLiouville`). That gives a rank on matrices over a number field with a product-formula bound over the primes, and then an adelic model (`AdelicModel.nonempty`). The model is used to get the density of primes with a given Frobenius (`hasDensity_law`), and from there the Sato–Tate statements inside the reciprocity theorems.
- **B → the Langlands group.** The failure of cheap crossing gives the first "charged bit models" (`FirstChargedBitModelsExist`), which the repository's base objects are built on. One route leads to Frobenius elements for covers (`LanglandsGroupTheory.exists_frobenius`), another to the existence of the Langlands group (`GeneralLinearForms.Langlands.langlandsGroup`).
- **C → Weil's Riemann hypothesis.** For each p it gives a "hard" coefficient field of characteristic p (`RamanujanBound.exists_isHard`). The repository's cohomology over such fields proves the Riemann hypothesis for varieties over finite fields (`GaussianCohomology.Weil.riemannHypothesis`), which is then used to show that the representations attached to varieties are algebraic (`varietiesAreAlgebraic`).

**Where they meet.** `Results.galois_to_automorphic` and `Results.automorphic_to_galois` each bundle several statements. We checked the theorems that prove those parts, and every one of them depends on A, B and C. Some of these theorems prove several parts at once, so this is not a claim about each smallest clause.

Shortest routes, in steps:

| | A | B | C |
|---|---|---|---|
| Galois → automorphic | 19 | 10 | 15 |
| Automorphic → Galois | 17 | 9 | 13 |

## How this was checked

- **The trace.** One pass over A. Sutherland's [export](https://math.mit.edu/~drew/gln/) of the solution (12,186,304,173 bytes, SHA-256 verified, 1,714,615,667 lines), marking every declaration whose statement or proof contains a marked one.
- **Sealed rules.** The question, decision rule and predictions were fixed by hash before each full run (see `data/`). These hashes have no outside timestamp.
- **A correction we made.** Our first trace (31 December) searched only for a fourth version, in the `AbcConjecture` folder, and answered no. That is right for that version: reciprocity doesn't use it. It was too narrow as a statement about the repository. We also found that our first two scripts could lose marks at inductive types. The repaired script was tested against a slow independent method on 1,500,000 lines (0 wrong marks in 16,690 declarations), and the full run was repeated. No recorded answer changed.
- **The routes.** A separate program found the shortest routes. The number of declarations that depend on A, B and C (4,024, 56,363 and 1,979) agrees exactly with the trace. Of the 60 distinct steps, 58 name the next theorem in their proof text; the other 2 use it through Lean's automatic instances.

**AI disclosure.** The scripts, the runs, the reading of the Lean code and the drafting were done by AI (Claude, Anthropic) under the author's direction. The question, the decision to keep looking after the first "no", and the decision to publish are the author's. No human referee has checked this page.

## What this does and doesn't say

- **"Uses" is not "needs".** These proofs depend on A, B and C. Another proof might not.
- **It doesn't certify the proof.** It shows what rests on what, not that the definitions mean what their names suggest.
- **Same kind, not the same theorem.** A, B and C resemble the step in OpenAI's paper of 24 November 2026, which we [checked separately](../4_flat-existence-check). We haven't shown that they come from it.
- **It doesn't say who wrote the repository or what prompted it.**

## Questions this map makes answerable

1. When did each of A, B and C first appear, and in which model's or person's work? Those who hold the development records could look for exactly these three statements.
2. Can one of them be derived from another, so that a single theorem carries all of reciprocity?
3. Can any of the three routes avoid the step, for example by using the classical proofs of Chebotarev's theorem (A) or Deligne's theorem (C)?

## Credits and related work

All theorems belong to the authors of constantterm/gln. The export is by Andrew Sutherland.

- T. Eto, [*The Integers We Thought We Knew*](https://arxiv.org/abs/2612.39031) (23 Dec 2026), had already described arithmetic tensor geometry as the shared tool in OpenAI's proofs of extended RH, abc, RH for elliptic curves, BSD rank equality and Beal, and compared it with Alpöge's. It predates the gln release.
- [gln-atlas](https://github.com/KokunoYumeto/gln-atlas) maps the whole repository by topic, and describes how B starts its proof of the Riemann hypothesis.
- [A 30-theorem map of the Riemann hypothesis part](https://github.com/copull-ai/proofs/tree/3d77d6ae9ec990ba7bae237e851003c703267c3d/certificates/gln-rh-spine), posted in [gln issue #192](https://github.com/constantterm/gln/issues/192), also contains B.
- We haven't found these three statements treated together as the step beneath reciprocity, but our search was not exhaustive. If you know of an earlier account, please tell us and we will credit it.

## Contact

- **Questions and corrections:** [open an issue](https://github.com/itsmecarbon/dpit-bsd-first-domino/issues). Answers stay public and dated.
- **Private messages:** ajayandrews@carbonailabs.in

Corrections are credited by name.
