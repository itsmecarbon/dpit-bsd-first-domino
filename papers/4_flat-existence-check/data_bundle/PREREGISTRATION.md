# Pre-registration: focused check of the flat-existence proof in [Geom]

Author: Ajay Andrews (Carbon AI Labs). Sealed 30 December 2026, before the check below is run.

## Source
[Geom] OpenAI, "Euclidean geometry in the asymptotic spectrum of tensors", OpenAI Math Release preprint, 24 Nov 2026.
File: github.com/openai/math, preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf
(repository head 0364b3e06d1c on 30 Dec 2026). SHA-256 of the file checked:
7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5 (861,799 bytes).

## Question
Do the following steps of the proof that spectral flats exist ([Geom] Thm 1.2) hold as written?

| Block | Items | Pages |
|---|---|---|
| A | Thm 9.2 (routing under a maximal flat) and Prop 9.3 (adaptive probing) | 33, 35–38 |
| B | Prop 10.4 (packing wide records) and Lemma 10.5 (shorter calls) | 50–53 |
| C | Thm 10.1 (approximation at logarithmic width): its closing argument and the induction (10.2) | 47, 53–54 |

These are the steps that earlier checks (First Domino, §5; Geom_I_II_check.md) marked "not checked" or "checked with gap", and that the whole chain BSD → RH for E → ERH → [ACH] Thm A.1 → existence of H → [Geom] Thm 1.2 rests on.

## Decision rule (fixed now)
For each item, exactly one verdict:
- **Error**: a step is false, shown by a counterexample, a computation, or a derivation of a contradiction from the paper's own definitions.
- **Gap**: a step is not justified by what is written, but no counterexample is known; it may be fixable.
- **Holds**: every step was followed.
- **Not checked**: the reason is stated.

An Error or Gap is reported only after a second, independent adversarial pass fails to repair it from the paper and its cited sources. No result is called a refutation of [Geom] until a human mathematician has confirmed it.

## Prediction
None. The author makes no prediction about where, or whether, the proof fails.

## Method and disclosure
The check is made by AI agents (Claude, Anthropic) under the author's direction: one checker per block and one adversarial verifier for every Error or Gap, with small numerical tests on a laptop CPU. No human referee has checked it.

## Commitment
The result will be published whatever it is (Holds, Gap or Error), together with this file and its timestamp proof. The [Geom] authors will be told of any Error or Gap before any public claim is made.
