Verdict: in Block A (Prop 9.3 and Thm 9.2 of [Geom], pp. 33-46) no Error and no Gap was found; every mathematical step was followed and holds, and only the algorithmic-complexity bookkeeping (word-RAM and gate counts) is marked Not checked.

Checker: Claude (Anthropic), AI agent, 30 Dec 2026, working under PREREGISTRATION.md. No human has checked this report.
Source read: Geom_paper.pdf (pp. 7-10, 29-46), rendered page by page to images (PyMuPDF, 140 dpi), because the text extraction garbles the formulas. The Thm 9.2 proof runs from p. 38 (Sec. 9.2) to p. 46 (end of Sec. 9.5), and all of it was read, including Lemma 9.4 (pp. 39-40) and Lemma 9.5 (pp. 42-44).

Verdict counts (35 steps): Holds 32, Not checked 3, Gap 0, Error 0.

## Step table

### Proposition 9.3 (adaptive probing), pp. 34-38

| Step | Statement | Depends on | Verdict | Note |
|---|---|---|---|---|
| P1 | Ball discrepancy is attained (zero scale allowed, scale bounded by a spanning tree), is 1-Lipschitz in sup norm, and the mean discrepancy is uniformly continuous in the normalized norm (p. 34) | Sec. 2.1 compactness, (2.1) | Holds | min of 1-Lipschitz maps is 1-Lipschitz; bounded overlap and Cauchy-Schwarz with O(n) commodities give the normalized-norm bound |
| P2 | Stock inequality z_i >= s grad_i f(x) >= s mu x_i at x = x_s(z) (p. 35) | KKT on box, strong convexity, grad_i f = 0 on the face x_i = 0 | Holds | strong convexity along coordinate i, measured in the normalized norm, gives grad_i f(x) >= mu x_i. Test T15 |
| P3 | Cap: z_i >= B gives x_i = a_i, so F_s is affine in z_i with slope a_i/n (p. 35) | P2 | Holds | if x_i < a_i, KKT gives z_i <= s grad_i f < B. The other coordinates' maximization does not depend on z_i. T15 |
| P4 | ‖x_s(z) - x_s'(z')‖ <= (‖z-z'‖ + C|s-s'|)/(mu min(s,s')); grad_z F_s = x_s, d_s F_s = -f(x_s) (p. 35) | P2, Danskin | Holds | I re-derived it from the two variational inequalities; C is a bound on ‖grad f‖. T15 (finite differences) |
| P5 | Failed test gives sum_dem d_e < L max_avail d_e/l_e for every normalized spectral wire metric (p. 36) | spectral compactness, rescaling | Holds | Contradiction: the rescaled limit is a scaled spectral point that realizes every demanded price with equality, so it passes the test. L > 0 because catalyst pairs cost 2M |
| P6 | Uniform L_- < L; the supply (direct sum of wires of width floor(b0 L_-/l_e)) beats the demand (product of width-b0 wires) at every spectral point once b0 is large (p. 36) | P5, F(direct sum) = sum F | Holds | max_e floor(b0L_-/l_e)d_e >= b0 L_- max(d_e/l_e) - 1 and d_e <= 1 (normalized); margin times b0 > 1 suffices |
| P7 | Lemma 2.2 gives demand^r as an ordinary sum of <= C(b0)m^r restrictions of supply products, each costing <= bL_-; the bits per term divided by b go to 0 (p. 36) | Lemma 2.2 | Holds | Restriction of a direct sum = sum of restrictions of blocks. floor(b0L_-/l_e)·lambda_e <= b0 L_- because lambda_e < l_e. (log C(b0))/(b0 r) + (log m)/b0 goes to 0 |
| P8a | Histogram selector for J = O(w) copies, with words summed inside the summand: coefficients preserved, O(log w) selector bits, word transmission < half of Jb(L-L_-) (p. 36) | P7 | Holds | The sum over histograms of the sums over words is the sum over all words. Tree length is bounded, so P7's rate controls the cost |
| P8b | Local operations need O(w polylog h) trivalent gates (p. 36) | sorting, prefix sums | Not checked | Circuit-level implementation claim; no counterexample, but not traced gate by gate |
| P9 | Mean discrepancy above tolerance gives Omega(n) disjoint failing balls; a finite menu with uniform margins (compactness); o(n) inaccurate balls (p. 36) | P1, bounded overlap | Holds | Discrepancies are bounded by max(a, 2M); greedy disjoint selection; disjoint balls never share a commodity (both endpoints must lie in the ball) |
| P10 | One simultaneous round lowers S + F_s by >= c·alpha - O(alpha^2) (pp. 36-37) | P2, P4 (descent lemma, gradient Lipschitz 1/(mu s)), P9 | Holds | Stock z_i >= s mu x_i >= alpha on the selected positive-price commodities; Delta z = O(alpha) in normalized norm |
| P11 | Purchase constants: (s/2)D_f(x',x) >= P + zeta for all x' of small discrepancy, obtained from (9.2) by contradiction (p. 37) | (9.2), continuity of D_f in x | Holds | The diagonal sequence lives on a subsequence of h; the paper's hypotheses are stated uniformly "along every subsequence", and Thm 9.2's verification of (9.2) works verbatim on subsequences (see R1) |
| P12 | Feed: F_{s/2}(z/2) = F_s(z)/2; feeding at rate z/s keeps x fixed; instantaneous increase <= F_s(z)/s - D_f(x',x); recovery <= F_s(z)/2 - P - zeta; mesh error O(mesh) (p. 37) | P4, P11, box optimality | Holds | The first inequality is an identity plus <z/s - grad f(x), x'-x> <= 0. T15 checks the homogeneity and the inequality for random x' |
| P13 | Rounds per purchase uniformly bounded even when S < 0 (stop once savings exceed the crude increase bound) (p. 37) | P3, bounded derivatives | Holds | Needs no lower bound on S |
| P14 | Schedule: P_core <= 1; injection <= 2 (mean payload price <= 3/2); time decrease <= 2 (∫ j <= 1); final routing <= F_{s0}(z) + s0 f(a); final S < 10 (p. 37) | P4, P12 | Holds | Phi = S + F starts <= 1 (F_1(0) = 0 since f >= 0 = f(0)), so final S <= 1+2+2+1 = 6 < 10 |
| P15 | Outer loop uniformly bounded; O(w) catalyst bits per pair suffice; N_c = O(nw) (p. 38) | P13, P14 | Holds | Each round uses about alpha·w bits per catalyst pair on a selected ball; bounded rounds |
| P16 | Control is an advised RAM with O(n polylog h) word steps, O(nh polylog h) selector bits, Def 9.1 item 2 (p. 38) | P8, P9 | Not checked | Algorithmic bookkeeping; plausible, not verified line by line |
| P17 | Expanding the successive exact replacements gives the payload matching times the catalyst identities; normalized cost <= 10 + 2MN_c/(nw) (p. 38) | P7, P14, P15 | Holds | |

### Theorem 9.2 (routing under a maximal flat), pp. 38-46

| Step | Statement | Depends on | Verdict | Note |
|---|---|---|---|---|
| T1 | Lemma 9.4 (subdivision of a stage), splitting: <= D/4 colours forbidden per block; m2 = 4D^8 ceil(m1/L_b) in [4m1/D, 8m1/D]; 9(d-1) rounds go from Theta(D^{9d}) to Theta(D^9); K = 18(d-1)+1 (p. 39) | counting | Holds | Tests T11, T11b. The Theta constants (4^q to 8^q) depend on d, which the lemma allows |
| T2 | Lemma 9.4 linear-time colouring: hardwired strings exist; charging gives <= D·D·D^7 = L_b scans per block (pp. 39-40) | Hoeffding, union bound | Holds | T12: an absolute C = 28 works. The word-RAM table tricks were accepted, not executed |
| T3 | Columns and links fit Def 9.1: layer charges M and ceil(sqrt2 M) >= Euclidean layer distance; positive scale only with lambda = 1; group sizes 2^{th+O_W(1)} (pp. 40-41) | Def 9.1 | Holds | |
| T4 | Sampler: a union of D0 > (ln4+1)/delta^2 random matchings meets every pair of delta·l sets (p. 41) | union bound | Holds | T10: the exact miss probability C(l-b,a)/C(l,a) <= exp(-delta^2 l) |
| T5 | P_core = (1+2k) N t^p <= 1 for large W (p. 41) | N <= 18/t, p > 1 | Holds | T5-T8 |
| T6 | Commodities: payload a_i = N, altimeters a_i = M+1; the ball radius covers payload routes and H-chains plus probe endpoints (p. 41) | | Holds | |
| T7 | Lemma 9.5, exact case: ultralimit; opposite ends lie on a segment through the centre; axes parallel across tiles and joins (CAT(0) convexity); squared midpoint gives flat squares; iterated splitting R^k x Y; cube exclusion forces Y = point (pp. 42-43) | Thm 4.3, Sec. 7 cube exclusion, [BH] II.2.14, flat triangle/quadrilateral theorem | Holds | Followed completely, given the cited results; those results lie outside Block A and were not re-proved here. Midpoint algebra: r^2 <= (1/2)(sum) - r^2 with each term <= 2r^2 forces equality |
| T8 | Lemma 9.5 tail estimate 0 <= E_r - E_M <= D^2/(2r) and limit x_i - M -> <z_c - z_b, alpha> (p. 43) | CAT(0) squared-distance convexity | Holds | Expansion re-derived; T13 in R^2 |
| T9 | Lemma 9.5 uniformity from exact to small discrepancy at fixed M (pp. 43-44) | compactness | Holds | Collapsed case impossible because catalysts cost 2M > 0 |
| T10 | Score (9.3): f(0) = 0, strongly convex (c0 term), Lipschitz gradient, bounded gradient coordinates, grad_i f = 0 at x_i = 0 (since M > 0), ∫_0^1 j = W^-2(1 + 8W ln2) <= 1 (p. 44) | | Holds | T2: holds from W = 6 |
| T11 | Control tables for f and x_s: f is coordinate-separable, so the maximization separates into one-variable problems (p. 44) | | Holds | Table sizes polynomial in h |
| T12 | Strictly positive excess forces R_s >= 1 eventually: (i) s < t^8: f <= W^-4(1+2k/T^2) < j(s); (ii) s >= t^8, R_s < 1: s f <= 2W^-4 < W^-2 = s j(s); (iii) s = 1: mean payload <= eta + N(T sqrt(R1) + sqrt(2k) eta) + o(1) < 1 (pp. 44-45) | Lemma 9.5, Cauchy-Schwarz | Holds | T3, T4, T14 (norm vs positive parts), T5-T8 (payload bound below 1) |
| T13 | Marking s(v_i/T)^2 >= 1/(4k) gives >= beta·nN marked tiles, beta = T^2/(4k) (p. 45) | v_i <= 1 since a_i = M+1 | Holds | |
| T14 | Maximal chain collection leaves <= 4kH·delta·C_W·nN + o(n) marked tiles, so Omega(n) chains (pp. 45-46) | sampler T4 | Holds | Reachability: fewer than a non-neighbours, so at least a+1 >= a reachable tiles in each next set |
| T15 | On all but o(n) chains a marking coordinate has v'_i <= v_i/2: otherwise H·tau > 1 + eta, with tau = T/(4 sqrt k) - eta (p. 46) | Lemma 9.5(2),(3), joins coincide | Holds | H·tau >= 8 sqrt k - 0.32 >= 7.68 (T8b) |
| T16 | Bregman bound for (u-M)_+^2; per-chain contribution >= W^-4/(32knN) >= 2 x probe fee once W is large, which gives (9.2) (p. 46) | T15 | Holds | T1 (200,000 random pairs), T9, T5-T8 (fee condition: W >= about 160 for p = 1.25, about 1000 for p = 1.05) |
| T17 | Activation selection and marking in O(n) word operations (p. 45) | | Not checked | Implementation claim |
| T18 | Order of constants W, delta, radius, M, c0 is non-circular; Prop 9.3 then gives Thm 9.2 (p. 46) | all above | Holds | c0 is chosen last and affects only the f <= W^-4(...) bounds, which allow it |

### Supporting results named in the brief

| Item | Use in Block A | Verdict | Note |
|---|---|---|---|
| Lemma 2.2 (strict spectral comparison) | P7 | Holds | Standard Strassen/Fritz form; the paper's final step (cY >= cX, iterate, K >= R(c)) was followed; the separation part was not re-proved |
| (2.3) ordinary-sum bound | not used in Prop 9.3 or Thm 9.2 | n/a | Used in Lemma 8.2 / Sec. 10 |
| Lemma 8.2 (substitution) | not used in Prop 9.3 or Thm 9.2 | Holds (brief) | 2^m terms; star scale <= 2k; loss 2km |

## Candidate errors and gaps

None survived. Items examined and repaired, recorded for the adversarial verifier:

- R1 (p. 37, "If such constants did not exist..."). The contradiction sequence exists only along a subsequence of h, while (9.2) is phrased for sequences with h -> infinity. Repair: the paper requires its convergence hypotheses "along every subsequence of h" (p. 34), and the proof of (9.2) in Sec. 9.5 never uses the full sequence. Severity: wording only; Thm 9.2 is unaffected.
- R2 (p. 36, supply widths floor(b0 L_-/l_e)). For zero-length links (joins, l_e = the small increase) the widths are large constants times w. Repair: Prop 9.3 lets slot capacity be any fixed constant times w (p. 34), the menu and alpha are fixed independently of h, and the number of rounds is bounded, so a fixed capacity constant chosen after the menu suffices. The order of these choices is implicit, not wrong. Severity: none.
- R3 (Lemma 9.4, p. 39). "Theta(D^9)" hides d-dependent constants between 4^{9(d-1)} and 8^{9(d-1)} (T11 shows final length D^{9.36} at D = 2^50). Allowed by "constants may depend on t, d". Severity: none.
- R4 (Sec. 9.5, p. 46). The probe-fee condition W^4 N t^p -> 0 needs very large W when p is near 1 (about 1000 for p = 1.05). Only existence is claimed. Severity: none.
- R5 (Lemma 9.5). Relies on Thm 4.3 (complete geodesic spectral spaces are CAT(0)), the Sec. 7 cube exclusion, (3.4), and the flat quadrilateral and parallel-set theorems of Bridson-Haefliger. These lie outside Block A; if one of them failed, Thm 9.2 would fail. Within Block A they are used correctly.

## Numerical tests

Scripts: scripts/blockA_tests.py and scripts/blockA_prop93.py, run with `python -I`. All passed:

- T1 Bregman inequality g(u') - g(u) - g'(u)(u'-u) >= ((u'-M)_+ - (u-M)_+)^2: 0 violations in 200,000 random pairs.
- T2 ∫_0^1 j = W^-2(1 + 8W ln2): numeric equals the closed form; <= 1 from W = 6 (W = 5 gives 1.149).
- T3 W^-4(1 + 2k t^-4) < W^-2 t^-8: holds from W = 1 or 2 for k up to 50.
- T4 2W^-4 < W^-2 for W >= 2.
- T5-T8 (log2 arithmetic): P_core <= 1, probe fee <= W^-4/(64kN), mean-payload bound < 1 and H·tau > 1 + eta all hold simultaneously for W >= 30-34 (p = 2), 158-173 (p = 1.25), 1001-1076 (p = 1.05), for k = 1, 3, 10.
- T8b H·tau >= 8 sqrt k - 0.32 > 1 + eta for k = 1..999.
- T9 Per-chain divergence >= 1/(32k) in reduced units: 0 violations in 100,000 random cases.
- T10 Exact single-matching miss probability <= exp(-delta^2 l): max ratio 0.995. Union bound holds for D0 > (ln4+1)/delta^2.
- T11 Lemma 9.4 recursion with exact big integers: (t, d, h) = (1, 2, 900), (1, 4, 3600), (1/2, 3, 5400), (1, 8, 14400). Every split lies in [4m/D, 8m/D]; final length D^{9.36} to D^{9.63}; K = 19, 55, 37, 127.
- T11b Scaled-down greedy colouring (D = 16, 32): never blocked; at most D/4 colours forbidden per block.
- T12 Hardwired strings: the union bound holds with absolute C = 28.
- T13 Tail estimate in R^2: 0 violations of 0 <= E_r - E_M <= D^2/(2r) and |E_M| <= D in 20,000 cases; |E_M - <u,alpha>|·M <= 0.497 <= D^2/2.
- T14 |u| <= (sum v_i^2)^{1/2} + sqrt(2k)·eta: 0 violations in 50,000 cases.
- T15 (blockA_prop93.py) On a non-separable test score f = c0 q + kappa·sum (x_i - M)_+^2/n + beta·q^2 (q = mean square), meeting all hypotheses of Prop 9.3, n = 12, 40 random (z, s): 0 violations of the stock inequality, the cap, the Lipschitz estimate, grad_z F = x and d_s F = -f(x) (finite differences), F_{s/2}(z/2) = F_s(z)/2, the feed inequality (2000 random x'), the routing bound <a,z> <= F_s(z) + s f(a), and the face condition.

## Confidence and limits

- Confidence is high for the analytic and combinatorial content: the potential-function accounting, the convex-analysis identities, the failed-test exact identity, the score and excess estimates, chain counting and the probe-versus-fee comparison. Each was re-derived and, where possible, tested numerically.
- Confidence is moderate for Lemma 9.5. The argument was followed step by step, but it rests on Part I results (Thm 4.3, the Sec. 7 cube exclusion) and on standard CAT(0) theorems that were not re-checked here.
- Three steps are Not checked (P8b, P16, T17): word-RAM and gate-count bookkeeping in Def 9.1 items 2-3. They affect the size bounds that Sec. 10 needs, not the existence of the exact identity or the budget (9.1).
- The paper is written at sketch density. "Holds" means I could supply every omitted detail from the paper and standard mathematics, not that the paper writes every detail out.
- This is one AI checker's pass. Under the pre-registration, no Error or Gap is reported, so no adversarial second pass is triggered for Block A. A human mathematician has not reviewed it.
