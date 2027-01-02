# Addendum 2 to the gln dependency-trace pre-registration

Date: 2 January 2027. Approved by Ajay Andrews ("yes please", to a sealed trace with the added names).
Run by Claude Opus 5.6. Written and sealed BEFORE any pass searches the export for the new names.

## Why
The 31 Dec trace searched for the names of one copy of the non-tree / flat-existence step
(AbcConjecture). gln proves the same kind of statement elsewhere under other names
(undermatch_check_2027-01-02/RESULT.md). The 31 Dec NO is limited to the first copy.

## What was already seen (this is not a blind test)
The import graph: copy 2 can be reached from 1,182 Reciprocity modules. The gln-atlas, which puts the
folder of copy 2 in the closure of 24 of 29 results. No use data for the new names has been seen.

## Input
Same export as before: Results-solution.ndjson.zst, 12,186,304,173 bytes, SHA-256
257599ce1ff67123c6f83d8e811325f8a4a8e78fc0b979e37ea6f631adcb9594. Void if the hash differs.

## Source groups
G0 to G4: unchanged, matched on the last name component. New groups, matched on the exact FULL name:
- G5, copy 2: `PlaneNet.hasNonTreeFunctional` (a functional on tensors over a normed domain breaking the
  four-point tree inequality; proved by contradiction with a diagonal argument)
- G6, copy 3: `GaussianFoundations.Seed.claim` (the crossing array is not built from few thin squares;
  diagonal argument; the non-tree functional is derived from it in CostComplexityMeasures)
- G7, copy 3 in characteristic p: `RamanujanBound.HardFields.not_crossingBuilt`
These are theorems, so a mark means the proof is used, not only a definition.
How the list was made: text search of all 129,497 .lean files for the four-point inequality and the
crossing indicator. A version written in a form that search misses would still be missed.

## Targets
Primary: `Results.galois_to_automorphic`, `Results.automorphic_to_galois`.
Also reported: all 29 headline theorems and all 3,891 names in names-Results.txt.

## Decision rule
Per primary target and per group G5, G6, G7: USED if the target carries the group, NOT USED if not.
Overall:
- YES: at least one primary target carries G5, G6 or G7.
- NO: neither carries any of them, all three new names are found in the export or are absent from it
  altogether (absent means no exported theorem uses them), and every check below passes.
- UNRESOLVED: the hash differs, the pass doesn't finish, or a check fails.
YES means: the proof in gln uses a theorem of this kind (existence of a non-tree functional, or the
crossing bound it comes from). It does NOT mean it uses [Geom] Theorem 1.2 itself, or the flat itself.

## Checks
1 to 4 of addendum 1, unchanged.
5. Reproduction: G0 to G4 must come out exactly as on 31 Dec for every one of the 3,891 names and both
   primary targets, with the same counts of lines, expressions and names.

## Script
taint_pass_v2.py, built from the sealed taint_pass.py by make_v2_from_v1.py: new groups, and the loop over
app/lam/forallE lines compiled with numba. Before sealing it was compared with version 1 on the first
7,000,000 lines of the export with unrelated common names as sources: all expression masks, declaration
masks, name tables and counters identical (equivalence_output_7M_lines.txt).

## Prediction
Overall YES, about 85%. G5 in at least one primary target: about 80%. G6: about 60%. G7: about 45%.
