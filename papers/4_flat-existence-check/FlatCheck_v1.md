<div class="titleblock" markdown="1">

<p class="kicker">DPIT (Dimensional Perception–Inference Theory) · Note · 30 December 2026 · Version 1</p>

# The Tensor Step Inside the Langlands Release, Checked Without Lean: A Pre-registered Check of the Flat-Existence Proof Beneath OpenAI's Extended Riemann Hypothesis and Birch–Swinnerton-Dyer Claims

<p class="subtitle">Four steps of the 24 November 2026 tensor paper on which the whole chain rests, checked step by step in the written proof, without Lean, by AI agents, after the question, the file and the decision rule were sealed</p>

<p class="author">Ajay Andrews · Independent researcher, India · ORCID 0009-0005-6387-8894 · ajayandrews@carbonailabs.in</p>

</div>

<div class="abstract" markdown="1">

**Abstract.** OpenAI's claimed proofs of the extended Riemann hypothesis (11 Dec 2026), the Riemann hypothesis for elliptic curves and the rank part of the Birch and Swinnerton-Dyer conjecture (19 Dec 2026) all depend on one object: a Euclidean spectral functional on tensors, whose existence follows from the existence of spectral flats, Theorem 1.2 of the 24 November paper "Euclidean geometry in the asymptotic spectrum of tensors" [Geom]. That theorem is proved by contradiction. An earlier statement-by-statement check [FD] could not follow four steps of the proof: Theorem 9.2, Proposition 9.3, Lemma 10.5, and the closing argument of Theorem 10.1. We sealed and timestamped the question, the exact file (by SHA-256), a fixed decision rule and a commitment to publish any outcome before checking those steps. We made no prediction. Three independent checks then covered 91 steps across pp. 33–54. **No Error and no Gap was found**: 84 steps hold, and 7 were not checked, for stated reasons. The result is conditional on parts of [Geom] outside the check, which we list. The same existence proof is carried, token for token, in the anonymous Lean release claiming Langlands reciprocity for GL<sub>n</sub> [GLN]; whether its Langlands theorem uses it is not yet known. It is a confirmation made by AI agents, not a verification: no human has checked it. The sealed files, all 91 verdicts and every test script are published so that anyone can audit them.

</div>

<div class="claims" markdown="1">

**AI disclosure.** The checks were carried out on 30 December 2026 by three AI agents (Claude, Anthropic), one per block, working under the author's direction after the pre-registration was sealed. The author chose the steps, wrote the pre-registration and the decision rule, and decided to publish. No human referee has checked this note. All theorems and proofs discussed are OpenAI's. Nothing here proves or disproves RH or BSD.

</div>

## 1. Why these four steps

The chain mapped in [FD] runs: [BSD] uses RH for elliptic curves [RHE]; [RHE] uses the extended Riemann hypothesis [ERH, Thm 1.1]; the decisive estimate of [ERH] is [ACH] Theorem A.1; and Theorem A.1 needs a functional H whose values on placed tensors are Euclidean, which [Geom] obtains from flats in every dimension (Thm 6.1) once flats are shown to exist (Thm 1.2). H is never written down. The flats are obtained by contradiction: assume a largest flat dimension, route information under a maximal flat (Thm 9.2), and show that tensors of a certain kind then have cheap approximations at logarithmic width (Thm 10.1), which is impossible.

Earlier checks [FD, §4] followed most of [Geom] but marked Theorem 9.2, Proposition 9.3 and Lemma 10.5 "not checked" and Theorem 10.1 "checked with gap". Every claim in the chain that rests on H rests on these steps. The same file is carried, token for token, in two public Lean releases [AAC, GLN], where machine checkers accept the existence statement [FD, §6]; this note checks the written proof itself, without Lean.

## 2. The pre-registration

Before any of the checks began, the author wrote a pre-registration fixing:

- **The question.** Do Thm 9.2 with Prop 9.3 (Block A, pp. 33–38), Prop 10.4 with Lemma 10.5 (Block B, pp. 50–53), and the closing argument and induction (10.2) of Thm 10.1 (Block C, pp. 47, 53–54) hold as written?
- **The file.** [Geom] as served from github.com/openai/math at repository head 0364b3e06d1c on 30 December 2026: 861,799 bytes, SHA-256 `7800f8d812fefb03a080baf10662fa905cb932aaa3da94c8897eb8477fc385e5`.
- **The decision rule.** For each step, exactly one verdict. *Error*: a step is false, shown by a counterexample, a computation or a contradiction from the paper's own definitions. *Gap*: a step is not justified as written, but no counterexample is known. *Holds*: every step was followed. *Not checked*: the reason is stated. An Error or Gap would be reported only after a second, adversarial pass failed to repair it.
- **No prediction.** The author made none.
- **Commitment.** The outcome is published whatever it is, and the [Geom] authors are told of any Error or Gap before any public claim.

The pre-registration and the file hash were written into a manifest (`PREREGISTRATION.md` SHA-256 `4a31cffd…aeb35e`), and the manifest was timestamped with OpenTimestamps; the proof is published with this note.

## 3. Method

One agent was assigned to each block. Each rendered the PDF pages to read the formulas, broke the proofs into numbered steps, gave each step one verdict under the rule, and tested every inequality and constant it could with short Python scripts on a laptop CPU. Each was told to try to repair any candidate problem from the paper and standard mathematics before reporting it, and not to consult anyone else's opinion of the paper. Block A followed the proof of Thm 9.2 to its end on p. 46, including Lemmas 9.4 and 9.5. Block C took Prop 10.4 and Lemma 10.5 as given (Block B checks them) and checked that their hypotheses are met when they are applied.

## 4. Results

**Table 1. Verdicts.**

| Block | Items | Steps | Holds | Gap | Error | Not checked |
|---|---|---|---|---|---|---|
| A | Prop 9.3 (adaptive probing); Thm 9.2 (routing under a maximal flat), with Lemmas 9.4–9.5; pp. 33–46 | 35 | 32 | 0 | 0 | 3: the word-RAM and gate-count claims of Def 9.1, items 2–3 |
| B | Pruning step (10.1); Prop 10.4 (packing wide records); Lemma 10.5 (shorter calls); pp. 50–53 | 33 | 33 | 0 | 0 | 0 |
| C | Thm 10.1 (approximation at logarithmic width): structure, closing argument, induction (10.2); pp. 47, 53–54 | 23 | 19 | 0 | 0 | 4: the parts covered by Blocks A and B, and the size construction of Lemma 10.3 |
| | **Total** | **91** | **84** | **0** | **0** | **7** |

Since no Error or Gap was found, the adversarial second pass was not triggered.

**Block A.** The potential-function accounting of Prop 9.3, its stock inequality and cap, the Lipschitz and derivative identities, the use of Strassen duality (Lemma 2.2) to turn a failed local test into an exact cheaper identity, the replacement rounds and the stopping bounds all hold. The final budget comes out at about 6, inside the claimed 10. In Thm 9.2, the subdivision and colouring of Lemma 9.4, the local flattening of Lemma 9.5, the score (9.3), the excess estimates, the chain counting and the probe-versus-fee comparison that gives (9.2) all hold. Five candidate problems were repaired from the paper itself: a contradiction applied along a subsequence (covered by the paper's "along every subsequence" hypotheses), supply wires of large constant width (allowed by Prop 9.3), d-dependent constants in Lemma 9.4 (allowed), a probe-fee condition that needs very large W when p is near 1 (about W ≈ 1000 at p = 1.05; only existence is claimed), and the dependence of Lemma 9.5 on Part I (listed in §5).

**Block B.** The constant c* = 22T<sup>−p</sup> of Lemma 10.5 holds with a factor-2 margin: the sharp value from (10.1) is 11T<sup>−p</sup>. The term 7c*T<sup>v</sup>Y<sup>1−b</sup> equals 154·T<sup>v−pb</sup> and tends to 0 uniformly, and the order of choices (u, p, ε, W) is consistent. The weighted slot count is at most εn. The bookkeeping of Prop 10.4 holds; one unstated step (that the infimum over B > 1 equals r<sub>∞</sub>) follows from the monotonicity of r proved on p. 49.

**Block C.** The induction (10.2) closes uniformly for large h, with a threshold independent of D<sub>cost</sub>, and its base cases are covered: the narrow-width range by slicing, small h by exact networks, and control calls longer than h by the r′ estimate rather than the induction hypothesis. The gap comparison L(h)<sup>2</sup> − L(h′)<sup>2</sup> ≥ (2 − o(1)) log h holds; the argument needs C<sub>gap</sub> > 1/2, and the paper's C<sub>gap</sub> > 3 is a wide margin. Treating each batch of calls as one gate, which Lemma 8.2 allows, is essential to the gap bound. The closing condition e<sub>0</sub> < (r<sub>*</sub> + b<sub>0</sub> − 1)t is exactly sharp, and it holds. Two notational slips (log h written for log h′; "A + o(1)" for A − O(1/log h′)) do not affect the result.

**Numerical tests.** Every test passed. Among them: 200,000 random cases of the Bregman inequality on p. 46; 8,136 random instances of the derivation of (10.1), with worst chunk ratio 10.97 against the bound 22; the per-slot allowance ratio converging to T<sup>v</sup>Y<sup>1−b</sup>; (L(h)<sup>2</sup> − L(h′)<sup>2</sup>)/log h running from 2.10 to 2.001; the list-length recursion of Lemma 9.4 in exact integer arithmetic; and an explicit construction of u for r<sub>*</sub> from 1 down to 0.01 in the closing argument. Tests confirm consistency; they do not prove the limit and existence claims.

## 5. What the result rests on

The check is conditional on parts of [Geom] it did not cover: Part I's Theorem 4.3 (CAT(0) curvature) and Theorem 4.1, which [Geom] credits to an unreleased preprint by "Claude (Anthropic)"; the cube exclusion of §7, used by Lemma 9.5; the word-RAM and gate-count claims of Definition 9.1; and the four sketch-level constructions of Part III (Lemma 13.3, Proposition 14.1, Lemma 16.1, §16.3). If any of them fails, so does the chain. Of these, Theorem 4.1 is the one input of the existence proof whose source cannot yet be read at all. One reading should be confirmed by a human on the printed page: the slot-pair cost in (9.1) and (10.1) is read as t<sup>p</sup>, which the wording on p. 32, the definition of P<sub>core</sub> and the value of c* all support.

## 6. What this note claims

Claimed: the four steps of [Geom] that earlier checks could not follow were checked under a sealed pre-registration, and no Error or Gap was found in 91 steps, at the paper's level of detail, conditional on the parts listed in §5. Not claimed: that [Geom], or any result built on it, is verified or correct; that RH or BSD is proved; any part of OpenAI's proofs. This is one AI pass per block, and no human mathematician has checked it. Experts who find a step that does not hold are asked to say so; the verdict table gives the page and step for each.

**Data availability.** Published with this note: the pre-registration, its manifest and OpenTimestamps proof, the three block reports with every step verdict, the test scripts and their outputs, and a one-page result.

<hr>

<div class="refs" markdown="1">

**References**

1. [Geom] OpenAI, Euclidean geometry in the asymptotic spectrum of tensors, OpenAI Math Release preprint, 24 Nov 2026; github.com/openai/math.
2. [ACH] OpenAI, Adelic comparison for tensors and Hodge filtrations, OpenAI Math Release preprint, 11 Dec 2026.
3. [ERH] OpenAI, The extended Riemann hypothesis for Dedekind zeta functions, OpenAI Math Release preprint, 11 Dec 2026.
4. [RHE] OpenAI, The Riemann hypothesis for elliptic curves over ℚ and their symmetric powers, OpenAI Math Release preprint, 19 Dec 2026.
5. [BSD] OpenAI, On the Birch and Swinnerton-Dyer conjecture for elliptic curves over ℚ, OpenAI Math Release preprint, 19 Dec 2026.
6. [FD] A. Andrews, DPIT and the First Domino: one tensor theorem beneath OpenAI's claims on two Millennium Prize Problems, preprint v3, 30 Dec 2026, doi:10.5281/zenodo.25736959.
7. [AAC] L. Alpöge, Anonymous, Claude, Lean proofs of 41 statements in arithmetic geometry and number theory, released 12 Dec 2026; github.com/AndrewVSutherland/alpoge-anon-claude.
8. [GLN] constantterm (anonymous), gln: Langlands reciprocity for GL<sub>n</sub> over number fields and related results, github.com/constantterm/gln (29 Dec 2026).
9. [Str] V. Strassen, Degeneration and complexity of bilinear maps: some asymptotic spectra, J. reine angew. Math. 413 (1991).

</div>
