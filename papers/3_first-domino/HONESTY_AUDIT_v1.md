# Honesty audit of PAPER_draft_v1 (every claim, its evidence and its risk)

| # | Claim in draft | Evidence | Risk if worded wrong | Status |
|---|---|---|---|---|
| 1 | OpenAI released a 145-page ERH proof with Lean statements, and machine checks pass | openai/math lean/docs/384.md (comparator statements for ERH, RH, GRH); news coverage of the Sutherland checks | Low | OK; cite primary pages, not blogs |
| 2 | Machine checks don't give a readable account | Public statements by Sutherland and Saha in news coverage | Medium: paraphrase, do not overquote | OK |
| 3 | The prediction was sealed before reading the proof | ADDENDUM_P1prime_ERH.md + manifest + .ots (4 calendars); written after reading only the abstract, §1 opening and TOC | Low | OK; state exactly what was read |
| 4 | The checkers were blind to the prediction | Agent prompts (they contain no mention of P1′) | Low | OK |
| 5 | The prediction was supported | SCORE_P1prime_ERH.md, from the outline and Part III reports | **Medium**: the criterion was written and scored by the same side; x^δ = e^(δ log x) is generic to explicit-formula proofs | Wording limited in §3; never say "proved" or "validated the principle" |
| 6 | "Half a log unit" | Observed after reading | **High if presented as predicted** | Marked post hoc |
| 7 | The counts: 221/191/22/8 and 774/539/179/56 | 16_RH_check reports, BSD map totals | Low | Recheck against the report files before submitting |
| 8 | "Checked" | AI agents, not humans | **High if called human-verified** | AI disclosure at the top; "checked" defined |
| 9 | One harmless error, p. 22 | Outline report; confirmed on Z/3 | Low | OK |
| 10 | Chain [Geom] → [ATG]/[ACH] → ERH → [36] → BSD | Reference lists of each paper | Low | OK |
| 11 | [34] and [36] not checked | True | High if omitted | Stated in §4 |
| 12 | "Width × log across the chain" | Abstracts and definitions of [Geom], [ATG], [ACH]; RH Part III | Medium | Labelled "a pattern we observe, not a theorem" |
| 13 | The failed root prediction | 12_domino RESULT.md, root_score.json | Reviewers trust a paper more when its failures are reported | Included |
| 14 | No claim to prize money or authorship of the proofs | — | High if implied | §1 "what we do not claim" |
| 15 | The domino p = 0.017 result | 12_domino RESULT.md (late phase p = 0.058 fails) | Medium: multiple tests | **Left out of the paper**; it belongs in a separate note with both results |
| 16 | "First readable map" | One search (29 Dec): Lean checks, commentary; no statement-level human-readable map of the chain found | **Medium** | Draft avoids "first"; may say "we are not aware of" after a fuller check |
| 17 | "The whole chain rests on [Geom] Thm 1.2 (existence of flats)" | ERH p. 11 takes H from [ACH] A.1; [ACH] takes existence from [Geom]/[ATG] Thm 5.8; [ATG] Thm 5.8 adapts [Geom] §§8–16 | Medium: [ATG] Part III proves Thm 5.8 by its own induction, so say "both routes go through [Geom]'s method", not "only [Geom]" | Worded so |
| 18 | "No error found in the foundations" | Five reports | High if read as "foundations verified": the central existence steps (Thm 9.2, Prop 9.3, Lemma 10.5) were NOT checked | Draft says so explicitly |
| 19 | Foundation counts (≈60, ≈44) | The [Geom] I–II report gives approximate counts | Low | Keep "≈" |
| 20 | W-tensor consequence (3/2 vs ≈1.377) | [ATG] check, an agent's observation | Medium: not independently recomputed | **Recomputed 30 Dec** (recompute/wtensor_check.py): 4 of 216 maps take the parity tensor to W over GF(2); W(unit triangle) = 1.501 vs 1.5; 1.5·h(1/3) = 1.3774. Kept as "a consequence to check" |
| 21 | "CVZ record that no such spectral points are known" | Reported by the [ACH] A–B agent from [ACH]'s discussion of [CVZ] | **Medium**: second-hand | **Fixed 30 Dec:** reworded to "[ACH] notes, citing [CVZ]", plus CVZ's own abstract statement (open problem for 30+ years) |
| 22 | Title "Trace Back to One Tensor Theorem" | Citation chain §5: ERH → ACH A.1 → H → Geom Thm 1.2 | Low: dependence via citations, not dates | OK; §1 says dates alone show nothing |
| 23 | "twenty agents", "about 1,200 statements" | 20 report files; 221 + 774 + ≈220 | Low | OK |
| 24 | The 145-page / 896-page / 988-page sizes | PDF page counts | Low | OK |
