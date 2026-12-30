# Data for "The Tensor Step Inside the Langlands Release, Checked Without Lean" (note v1, 30 Dec 2026)

Ajay Andrews, Carbon AI Labs. ORCID 0009-0005-6387-8894.

| File | What it is |
|---|---|
| `PREREGISTRATION.md` | The pre-registration, written before the check: question, pages, file hash, decision rule, no prediction, publish-either-way commitment |
| `MANIFEST_sha256.txt` | SHA-256 of the pre-registration and of the checked PDF of [Geom] |
| `MANIFEST_sha256.txt.ots` | OpenTimestamps proof of the manifest |
| `reports/blockA_check.md` | Thm 9.2 and Prop 9.3 (pp. 33-46): 35 steps |
| `reports/blockB_check.md` | Pruning step (10.1), Prop 10.4, Lemma 10.5 (pp. 50-53): 33 steps |
| `reports/blockC_check.md` | Thm 10.1: structure, closing argument, induction (10.2) (pp. 47, 53-54): 23 steps |
| `scripts/` | The numerical tests (Python) and one saved output |
| `RESULT.md` | One-page result |

## Verify the seal
1. `sha256sum PREREGISTRATION.md` must match the first line of `MANIFEST_sha256.txt`.
2. Download [Geom] from github.com/openai/math (preprints/Euclidean-geometry-in-the-asymptotic-spectrum-of-tensors-November-24-2026/paper.pdf); its SHA-256 must match the second line.
3. `ots verify MANIFEST_sha256.txt.ots` (or opentimestamps.org) shows the time the manifest existed.

The checks were made by AI agents (Claude, Anthropic) under the author's direction. No human referee has checked them.
