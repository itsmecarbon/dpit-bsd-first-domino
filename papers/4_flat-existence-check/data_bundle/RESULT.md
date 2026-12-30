# Result: focused check of the flat-existence proof in [Geom]

Checked 30 December 2026 under PREREGISTRATION.md (sealed before the check; manifest timestamped with OpenTimestamps, MANIFEST_sha256.txt.ots). No prediction was made.

**Outcome: Holds, conditionally. No Error and no Gap was found in any of the three blocks.**

| Block | Items | Steps | Holds | Gap | Error | Not checked |
|---|---|---|---|---|---|---|
| A | Prop 9.3, Thm 9.2 (proof runs pp. 33–46, incl. Lemmas 9.4, 9.5) | 35 | 32 | 0 | 0 | 3 (word-RAM and gate-count bookkeeping in Def 9.1 items 2–3) |
| B | Pruning (10.1), Prop 10.4, Lemma 10.5 (pp. 50–53) | 33 | 33 | 0 | 0 | 0 |
| C | Thm 10.1: structure, closing, induction (10.2) (pp. 47, 53–54) | 23 | 19 | 0 | 0 | 4 (parts covered by Blocks A and B, and the size construction of Lemma 10.3) |

Reports: reports/blockA_check.md, reports/blockB_check.md, reports/blockC_check.md. Each lists its numerical tests; all passed.

## What this does and does not show
- The steps that earlier checks marked "not checked" (Thm 9.2, Prop 9.3, Lemma 10.5) or "checked with gap" (Thm 10.1) were followed and found to hold at the paper's level of detail.
- Conditional on parts outside this check: Part I's Thm 4.3 (CAT(0) curvature) and Thm 4.1 (credited in [Geom] to an unreleased "Claude (Anthropic)" preprint), the Section 7 cube exclusion used by Lemma 9.5, the word-RAM and gate-count claims, and the four sketch-level constructions of Part III (Lemma 13.3, Prop 14.1, Lemma 16.1, §16.3).
- Minor items, none affecting the result: two notational slips in the induction (log h for log h′; "A + o(1)" for A − O(1/log h′)); the probe-fee and parameter conditions need very large W when p is near 1 (existence only is claimed).
- One reading to confirm by a human on the printed page: the slot-pair cost in (9.1)/(10.1) read as t^p (three independent clues in the paper support it).

## Status
A single AI pass per block (Claude, Anthropic, under the author's direction). The pre-registration's adversarial second pass is triggered only by an Error or Gap; none was found. No human mathematician has checked this. In the outcome categories of the author's working rules this is a confirmation, not a discovery.
