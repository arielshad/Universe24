# Loop 3 pre-registration — S2 backlog that needs no human decision

> Committed before any loop-3 computation. **Awaiting research-manager signature.**
> All measurements are of the current law (`universe24/capacity-scatter48`).

## P1b — confirm or drop "hinders at p = 1/4", on even lattices

Same design as P1 (`p1/preregistration.md`): patch side s ∈ {2, 3},
density p ∈ {1/8, 1/4, 1/2, 3/4}, window 1..30, outcome D. Changes:

- Lattices L ∈ {6, 8} (even; on even L the law is 8 decoupled subsystems, so
  there is no seam). This also covers backlog item "P1 on even L".
- Fresh seeds: `8_000_000 + 1000*cell + i`, i = 0..99.
- **Primary test per density band:** exact two-sided sign test on non-tied
  cases. **Family-wise α = 0.05, Holm over the 4 bands.** Declared before data.
- Decision: a band "hinders" (or "favours") only if its Holm-adjusted p < 0.05
  and the majority of non-ties is worse (or better). Otherwise "no effect
  detected". "Hinders at p = 1/4" is confirmed only if the p = 1/4 band is
  "hinders" here.
- Prediction: no band reaches significance.

## P3c — long-time isotropy of the response (current law)

P3b design (`p3/p3b-preregistration.md`) with a longer window:

- L = 64, background p = 1/2, ball R = 3, measured at T = 7, 14, 21, 28
  (R + T < L/2). 16 seeds: `9_000_000 + i`.
- Evolution uses the verified sector-map oracle for speed (identical to the
  Engine; checked on the first seed for all 28 updates at L = 64).
- **Primary:** paired difference |A4_law(28)| − |A4_law(7)| across seeds.
  "Anisotropy keeps falling" iff its 95% t-interval lies below 0.
- **Secondary:** δ = |A4_law| − |A4_free| at each T; R_g ratio at each T.
- Prediction: anisotropy keeps falling, but A4_law(28) is still below −0.1.

## P2-L — charge upper bounds on other lattice sizes (critique S2.1)

Repeat the sampled k = 1..6 upper bound for uniform weights at L = 3, 4, 7
and for sublattice weights at L = 4, 8, with 2,000 states each
(`7_500_000 + 10*L + k` style seeds). The counts must equal the exact lower
bounds (2, 2, 6, 2, 2, 6 and 8, 8, 24, 8, 8, 24); otherwise C15/C22 are
L-dependent and are reworded.

## Positive controls (critique S2.17)

Synthetic inputs whose answers are known in closed form:

- Concentration: a single loaded node has normalized concentration N; a
  uniform load has 1; a translated load is unchanged.
- A4: mass on the axes gives +2/5; on the body diagonals −4/15; on the face
  diagonals −1/10.
- Wilson / sign test: 50/100 is inconclusive; 80/100 favours.
- Rank method: on a random rule with a planted conserved quantity, the rank
  bound recovers its dimension.
- Vector test: the natural proxy c_g = R_g(1,1,1) is a vector (multiplicity 1
  among all 48-channel triples is the regular representation's 3).

All must pass; any failure invalidates the dependent claims.

## CI

Add a CI step that verifies every committed manifest (hashes, recomputed
digest, no unlisted files) and reruns `p0_reproduce.py`, requiring its
committed digest. This needs maintainer review of the workflow change.
