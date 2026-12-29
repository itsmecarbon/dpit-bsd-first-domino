# Pre-registration: does DPIT run through the 2026 "domino" chain?

Author: Ajay Andrews (idea and direction). Sealed 29 Dec 2026, before any classification.

## Question (Ajay's)
OpenAI's 2026 results fell like dominoes. The late chain runs from the ETH disproof (25 Oct), through
Euclidean tensor geometry (24 Nov) and arithmetic tensor geometry (11 Dec) and Beal (14 Dec), to BSD
(19 and 25 Dec). Does DPIT's core principle run through this chain more than through OpenAI's other results?

## DPIT signature (the criterion, fixed now)
A result carries the DPIT signature if its main statement does both of the following:
(a) it involves an integer that counts independent directions or degrees of freedom of the object, such
    as a rank, a dimension, an order of vanishing, a number of scales or a number of variables; and
(b) it identifies or bounds that integer through the exponent of a growth or decay rate of something
    measured or counted, such as an asymptotic count, an order of vanishing, a complexity or running-time
    exponent, or a logarithmic exponent.
Both (a) and (b) are needed. A result that only mentions dimension as a fixed setting ("in dimension
eight") does not count. Neither does a growth exponent with no counting integer behind it.

## Sample (fixed now, file blind_items.json)
- Strict chain: families 379, 382, 385, 386, 387 (the tensor geometry line to BSD).
- Late phase: families 378 to 387 (10 families: ETH disproof to strong BSD).
- Controls: 30 families drawn at random from 1 to 377, seed 20261229.
The 40 summaries are shuffled and coded X01 to X40. The method words "tensor geometry", "tensor prices",
"synthetic arithmetic cohomology" and "asymptotic spectrum" are replaced by "[method]". The key is in
key_SEALED.json, which nobody opens before scoring is finished.

## Scoring
One independent agent, told nothing about chains, dates or the hypothesis, scores every item 1
(signature present) or 0, with a one-line reason, using only the criterion above.

## Predictions
- H1 (primary): the strict chain has a higher signature rate than the controls. One-sided Fisher exact
  test, p < 0.05.
- H2 (secondary): the late phase has a higher rate than the controls, same test.

## What counts as failure
If p >= 0.05 for H1, DPIT's signature does not single out the chain in this test. That will be reported
as it stands. With 5 strict-chain items the test only has power for a large effect. A null result means
"not shown", not "absent".
