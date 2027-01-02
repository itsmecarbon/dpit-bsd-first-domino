# DPIT on BSD and the domino chain: three preprints, sealed tests and check reports

Ajay Andrews, Carbon AI Labs (independent researcher, India). ORCID [0009-0005-6387-8894](https://orcid.org/0009-0005-6387-8894).
Three preprints (29–30 December 2026) and a companion note (30 December 2026).

Between 24 November and 25 December 2026, OpenAI released a run of claimed proofs that fell one after another like dominoes:
- a Euclidean geometry of tensors (24 Nov);
- the extended Riemann hypothesis (11 Dec);
- the Riemann hypothesis for elliptic curves and the rank part of Birch–Swinnerton-Dyer (19 Dec);
- strong BSD (25 Dec).

> **This is not a Lean verification.** OpenAI's main statements pass machine checks in Lean, but Lean confirms only that a formal statement is proved. It gives a reader no argument to follow, and it doesn't check that the manuscript matches the formal proof. This work is the other half: a **human-verifiable, mathematician-friendly** account. It is written in ordinary mathematical prose, step by step, so that a number theorist can check it with pen and paper, and see why the argument works and where it could fail.

These papers read that chain through DPIT (Dimensional Perception–Inference Theory), which reads hidden dimensions from inside, through growth exponents. **No new theorem about BSD or RH is claimed. All theorems and proofs discussed are OpenAI's.**

## The papers

| # | Paper | DOI | Folder |
|---|---|---|---|
| 1 | **Reading the Rank**: a human-checkable account of the reduction in OpenAI's proof of the BSD rank inequality | [10.5281/zenodo.25731856](https://doi.org/10.5281/zenodo.25731856) · [alphaXiv](https://www.alphaxiv.org/abs/2612.bsd-rank-proof-human-checkable) | [`papers/1_reading-the-rank`](papers/1_reading-the-rank) |
| 2 | **One Log Unit**: log factors as marks of a marginal dimension, from SAT to Birch–Swinnerton-Dyer | [10.5281/zenodo.25735125](https://doi.org/10.5281/zenodo.25735125) · [alphaXiv](https://www.alphaxiv.org/abs/2612.log-factors-marginal-dimension-sat-bsd) | [`papers/2_one-log-unit`](papers/2_one-log-unit) |
| 3 | **DPIT and the First Domino**: one tensor theorem beneath OpenAI's claims on two Millennium Prize Problems. **v3, 30 Dec 2026**: adds §7, the pre-registered check of paper 4. v2 added the first domino in two Lean releases | v3: [10.5281/zenodo.25776567](https://doi.org/10.5281/zenodo.25776567) · v2: [10.5281/zenodo.25767121](https://doi.org/10.5281/zenodo.25767121) · all versions: [10.5281/zenodo.25736959](https://doi.org/10.5281/zenodo.25736959) · v1: [10.5281/zenodo.25736960](https://doi.org/10.5281/zenodo.25736960) · [alphaXiv](https://www.alphaxiv.org/abs/2612.dpit-tensor-theorem-riemann-bsd) | [`papers/3_first-domino`](papers/3_first-domino) |
| 4 | **The Tensor Step Inside the Langlands Release, Checked Without Lean**: a pre-registered check of the flat-existence proof beneath OpenAI's extended Riemann hypothesis and Birch–Swinnerton-Dyer claims (note, 30 Dec 2026) | [10.5281/zenodo.25776475](https://doi.org/10.5281/zenodo.25776475) · all versions: [10.5281/zenodo.25776474](https://doi.org/10.5281/zenodo.25776474) · [alphaXiv](https://www.alphaxiv.org/abs/2612.tensor-step-langlands-without-lean) | [`papers/4_flat-existence-check`](papers/4_flat-existence-check) |
| 5 | **How the tensor step reaches Langlands reciprocity**: a readable map of where the step sits beneath both directions of reciprocity in constantterm/gln (2 Jan 2027) | [10.5281/zenodo.25884937](https://doi.org/10.5281/zenodo.25884937) · [alphaXiv](https://www.alphaxiv.org/abs/2701.tensor-step-langlands-reciprocity) | [`papers/5_langlands-tensor-map`](papers/5_langlands-tensor-map) |

Each folder holds the PDF, the Markdown source, the HTML and the build script.

## What each paper contributes

1. **Reading the Rank.** This paper reads Chapter 2 and §3.1 of OpenAI's rank paper as two senses of one measurement ("image versus video"), and reads the lower bound as an energy balance. Every step was checked line by line, and no errors were found in the checked steps. It also gives an **entropy reading** of the 1965 BSD asymptotic: the rank is the growth exponent of the excess point-count entropy Σ<sub>p≤x</sub> log(#E(𝔽<sub>p</sub>)/p). We have not found this stated before. Finally, it poses **Question F**: does every flicker of the sharp reading carry a minimum cost? A positive answer would remove the exceptional set, which is equivalent to ψ<sub>E</sub>(x) = o(x log x) (Conrad; Kuo–Murty).
2. **One Log Unit.** This paper proposes the **log-resolution principle**: a log factor in a sharp bound marks a marginal dimension. An integer (a dimension, a rank, an order) can be read only when the error is below one log unit. The principle is a proposal, not a theorem. It comes with three dated predictions.
3. **The First Domino.** This paper reports three results.
   - **A sealed prediction, confirmed.** Before the RH proof was read, a prediction from the log-resolution principle was sealed and OpenTimestamped. Five blind checks then located the deciding step on p. 81, and both parts of the prediction held (the deciding growth is √(log m)).
   - **A statement-by-statement map of about 1,200 statements** (RH paper 221, BSD rank paper 774, plus the foundation preprints). Every link rests on one object, a Euclidean spectral functional on tensors, whose existence is proved by contradiction. The four steps of that proof that could not be checked are named for experts.
   - **New in v3: the four steps, checked.** See paper 4.
   - **New in v2: the first domino in machine-checked form.** The extended-RH proof in the Alpöge–Anonymous–Claude Lean release (12 Dec 2026) imports a Euclidean flat on the plane, i.e. a spectral point on placed tensors with d(p,q) = dist(p,q). The release proves the flat exists by a diagonal contradiction, and the theorem is used by name three imports below the proof; there is no `sorry` and no `axiom`. The anonymous [constantterm/gln](https://github.com/constantterm/gln) release (29 Dec) carries the same file, token for token, under readable names (`NonTree`, `noRingIdentity`). See the comparison below.

4. **The Tensor Step Inside the Langlands Release, Checked Without Lean.** Before checking, the question, the exact file of OpenAI's 24 November tensor paper (SHA-256), a decision rule (Error / Gap / Holds / Not checked) and a publish-either-way commitment were sealed and OpenTimestamped; no prediction was made. Three AI agents then checked the four steps that the first checks could not follow (Thm 9.2, Prop 9.3, Lemma 10.5, the closing of Thm 10.1): 91 steps, 84 hold, 7 not checked, **no Error and no Gap**, conditional on parts of the paper listed in the note. The same existence proof is carried token for token in the gln Langlands release; whether gln's Langlands theorem uses it is not yet known. Not refereed; a confirmation, not a verification. Seal and verdicts: [`papers/4_flat-existence-check/data_bundle`](papers/4_flat-existence-check/data_bundle).

## Lean route and human-readable route, side by side (First Domino v2, Table 5)

Neither route is this project's own proof; the theorems belong to their authors. This project supplies the readable checks and the comparison.

| | Human-readable route (checks of the prose, this project) | Lean route ([Alpöge–Anonymous–Claude](https://github.com/AndrewVSutherland/alpoge-anon-claude), [gln](https://github.com/constantterm/gln)) |
|---|---|---|
| How it is checked | AI agents read every written step and record it; no human referee yet | Lean's kernel checks every step; independent checkers pass for the 12 Dec release, and gln's checks are under way |
| The Euclidean functional, or flat | Never written down; existence claimed in the 24 Nov paper | Written down as `Flat`: a spectral point on ℝ² with d = dist, plus the mean-width functional |
| Existence | By contradiction; four steps not followed in the first checks, then checked under a pre-registration (paper 4): no Error, no Gap | By contradiction (`noRingIdentity`); no `sorry`, no `axiom` |
| Three points | Unit triangle at 1.5 bits, recomputed numerically | Price ≤ half the perimeter, proved |
| Use in the extended RH | Thm 4.2 rests on it | Imported; used by name three steps below the proof |
| What a reader gets | Why each step works, where it could fail, and what falls if it does | Certainty that the formal statement holds; little explanation |
| Still open | The four prose steps | Whether the definitions mean what the prose means; whether the final theorem uses each declaration (one dependency query settles it) |

Reproduce the trace with [`papers/3_first-domino/data_bundle/lean_trace`](papers/3_first-domino/data_bundle/lean_trace). The script uses only the Python standard library, reads text, and runs no Lean.

## Sealed tests: how to verify them yourself

The predictions were sealed **before** the material they predict was read. The seal is a SHA-256 manifest plus an [OpenTimestamps](https://opentimestamps.org) proof (`.ots`) that anchors the manifest in the Bitcoin blockchain.

| Folder | What was sealed | Outcome |
|---|---|---|
| [`sealed_tests/millennium_prediction_2026-12-29`](sealed_tests/millennium_prediction_2026-12-29) | Prediction P1′ about where OpenAI's RH proof decides | **Supported** (refined to half a log unit) |
| [`sealed_tests/priority_2026-12-29`](sealed_tests/priority_2026-12-29) | Priority record for the BSD-through-DPIT reading (Chapter 2 in human form, plus the claims register, hash only) | Timestamped 29 Dec 2026. The Chapter 2 file is public and matches the seal |
| [`sealed_tests/domino_test_2026-12-29`](sealed_tests/domino_test_2026-12-29) | A pre-registered blind test of whether the DPIT signature runs through the domino chain | Strict chain 2/5 vs controls 0/30, Fisher p = 0.017 (passes). Late phase p = 0.058 (does not pass). The two hits are the two BSD families: OpenAI 386 (the rank part) and **387 (strong BSD)**. In both, the signature is the BSD statement itself. This is **not** evidence that "DPIT runs through the whole chain" |

To check a seal:

```
cd sealed_tests/domino_test_2026-12-29
sha256sum -c MANIFEST_sha256.txt          # files unchanged since sealing
pip install opentimestamps-client
ots verify MANIFEST_sha256.txt.ots        # time of sealing
```

The domino test also contains the candidate statement of the log-resolution principle, `CLAIM_log_resolution_v1.md`. It was sealed separately, with its own manifest and `.ots` proof.

## Check reports and scripts

[`papers/3_first-domino/data_bundle`](papers/3_first-domino/data_bundle) is the full data bundle of paper 3:
- `reports_BSD/`: chapter-by-chapter check reports of OpenAI's BSD rank paper.
- `reports_RH/`: part-by-part check reports of OpenAI's ERH paper.
- `reports_foundations/`: check reports of the three foundation preprints.
- `scripts/`: numerical test scripts and the W-tensor recomputation.
- `lean_trace/` (v2): the script that traces the first domino through the two Lean releases, with its output.

"Checked" means an agent followed every written step. "Checked with gap" names the step it could not follow. The numerical tests confirm consistency only; they don't confirm the limit or existence claims.

## Status of the claims

- **Claimed:** the readings, the entropy reading of the 1965 asymptotic ("to the author's knowledge"), Question F (an open question posed by the author), the log-resolution principle (a proposal), and the sealed prediction P1′ being confirmed in OpenAI's RH argument (P1′ scores *where* the proof decides, not *whether* it is correct), and (v2) the trace of the first domino through the two Lean releases. The match between the Lean definitions and the 24 Nov paper's is a structural reading.
- **Not claimed:** any proof of BSD, RH, Deep RH or the exceptional set; that OpenAI's proof "uses DPIT"; any part of OpenAI's proofs or of any prize; that the Lean releases are correct beyond their published checks; how they relate to OpenAI's work; that the author's work influenced any of these releases.
- No human referee has reviewed this work yet. Expert review is welcome.

## Corrections and earlier work

If you find an error, or an earlier statement of any of these readings, please open an issue or email ajayandrews@carbonailabs.in. Corrections are credited by name.

## Related work by the author

- DPIT, "Reading a Hidden Dimension from Inside": [10.5281/zenodo.25013942](https://doi.org/10.5281/zenodo.25013942)
- SAT, "How much can the new SAT algorithms save?": [10.5281/zenodo.25014182](https://doi.org/10.5281/zenodo.25014182). Code: [itsmecarbon/sat-growth-dimension](https://github.com/itsmecarbon/sat-growth-dimension)
- OpenAI's manuscripts: [github.com/openai/math](https://github.com/openai/math)

## AI use

An AI model (Claude, Anthropic) was used under the author's direction for literature searches, line-by-line checks and drafting. In paper 3, the statement-by-statement checks were made by twenty AI agents, each assigned a fixed page range. The v2 Lean trace was made by Claude Opus 5.5 under the author's direction; it reads the Lean text and its import graph, and no Lean was built. The author is responsible for the content. The DPIT framework, the log-resolution principle, the domino hypothesis and the decision to seal predictions before reading are the author's.

## Licence

- Papers, reports and sealed files: CC BY 4.0.
- Scripts (`*.py`): MIT. See `LICENSE`.

## How to cite

> Andrews, A. (2026). *Reading the Rank*. Zenodo. doi:10.5281/zenodo.25731856
> Andrews, A. (2026). *One Log Unit*. Zenodo. doi:10.5281/zenodo.25735125
> Andrews, A. (2026). *DPIT and the First Domino* (v2). Zenodo. doi:10.5281/zenodo.25767121 (all versions: doi:10.5281/zenodo.25736959)
