# Addendum 3: repair of a marking fault in versions 1 and 2 of the trace (2 January 2027)
Written by Claude Opus 5.6, sealed before the repaired pass is run on the full export.

## The fault
While an inductive type is being exported, its name occurs in expressions BEFORE its declaration line (61,360 such mentions).
Versions 1 and 2 gave those expressions an empty mark and never revisited them. The export shares expressions, so every later use of
the same expression stayed unmarked. Soundness check 2 did not catch it: it only looked at mentions outside the type's own group.
Effect: marks can be LOST, never invented. So a YES stands. A NO (31 Dec, and G0-G4 on 2 Jan) is not safe. The agreement of the two
runs is no protection, because both had the fault.
Found by comparing a new path tracer with a slow, independent graph walk on the first 1,500,000 lines.

## The repair
When the type's declaration arrives, all expressions since the first early mention are recomputed in order (taint_pass_v3.py).
Test on 1,500,000 lines, 8 sources: version 3 has 0 wrong marks over 16,690 declarations; version 2 misses 30,140
(slow_check_output_1500000_lines.txt).

## Question and rule
Do the two reciprocity theorems use the AbcConjecture copy (G0, G1, G2 or G3)?
YES if either carries one; NO if neither does and the checks pass; UNRESOLVED if the hash differs, the pass doesn't finish or a check fails.
G4 alone does not count (likely a namesake). Checks: as addendum 2, except that reproduction now means: every mark found by version 2
must still be there (marks may only be added), and G5, G6, G7 must stay on both targets.

## Prediction
NO, about 80% (no Reciprocity module imports that copy). Marks added somewhere in names-Results.txt: about 90%.

## Also run
path_trace_2027-01-02/path_pass.py: shortest chains from each declaration to G5, G6, G7, for the explanation. Exploratory, no verdict.
The per-result list stays unopened for the pick test.
