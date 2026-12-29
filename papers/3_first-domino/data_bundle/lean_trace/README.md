# Lean trace of the first domino (First Domino v2, §6)

`trace_first_domino.py` reads two public Lean releases as text. It does not build or run Lean.

- **[AAC]**: the Alpöge–Anonymous–Claude proofs of 12 Dec 2026, from github.com/AndrewVSutherland/alpoge-anon-claude, `original/Arithmetic_part{1..14}of14.tar.gz`. On 30 Dec 2026, all 14 archives matched `original/tarballs.sha256`. The script reads `Arithmetic/project-zeros/src`.
- **[GLN]**: github.com/constantterm/gln at revision `9924a353b78b2920c20fdf585ae0e302d6206451` (29 Dec 2026).

Run, with Python 3 and nothing beyond the standard library:

    python -I trace_first_domino.py <...>/Arithmetic/project-zeros/src <gln checkout>

`trace_output_2026-12-30.txt` is the output of that run.

What the script checks:

1. Which modules the [AAC] extended-RH proof file (`Statements.ExtendedRiemannHypothesisProvedB`) imports, directly or not, and how many import steps lie between it and each file in Table 4.
2. For every [AAC] project, gln's `StrassenDegeneration.lean` against that project's `M29854.lean`. Identifiers are masked, and spacing and line breaks are ignored. The script reports the token ratio and whether the theorem statements are identical.
3. That gln contains `NonTree`, `noRingIdentity` and `NonTree.plane` under readable names.

Checked by hand and reported in §6, not by the script: the chain `w423685` ⇒ `w481863` ⇒ `w284285` ⇒ `w549186`, the named use in M44547, the definition of `Flat` in M82827, and that the project contains no `sorry` and no `axiom`.

What is not checked here: whether the final ERH theorem uses each declaration, which needs a Lean dependency query on a build; and whether the [AAC] definitions mean what [Geom]'s do.
