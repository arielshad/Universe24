# P1 analysis — load distribution (T1.5)

> Confirmatory analysis of `research/evidence/p1-sweep/` under
> `preregistration.md`. Held-out cases only (1,600). Development cases
> (`p1-dev/`) were used to check the pipeline and are not analysed.
> **Awaiting PhD 2 review and gate G1.**

## Answer to RQ1

**The capacity gate shows no reliable dispersal advantage over free
transport at any pre-registered density.** No band "favours dispersal"
(Wilson upper bounds 0.49–0.54). Under the pre-registered per-band rule,
p = 1/4 is classed "hinders", but that does not survive family-wise
correction across the four bands (exact sign test p = 0.021, Holm-adjusted
0.085; critique S1.2), and its mean effect is indistinguishable from zero.
All four pre-registered predictions were wrong.

| Density p | Improved / n | Fraction | Wilson 95% | Decision | Ties | Mean blocked quartet-updates |
| --- | --- | --- | --- | --- | --- | --- |
| 1/8 | 185 / 400 | 0.463 | 0.414–0.512 | inconclusive | 56 | 8.4 |
| 1/4 | 176 / 400 | 0.440 | 0.392–0.489 | hinders (per band, not significant after Holm) | 1 | 56.9 |
| 1/2 | 198 / 400 | 0.495 | 0.446–0.544 | inconclusive | 1 | 311.0 |
| 3/4 | 196 / 400 | 0.490 | 0.441–0.539 | inconclusive | 1 | 526.1 |

Source: `research/evidence/p1-sweep/summary.json` (`density_bands`),
`cells.csv`, `cases.csv`.

Predictions scored (`summary.json` → `prediction_scored`): favours at 1/8
and 1/4, hinders at 1/2 and 3/4. Observed: inconclusive, hinders,
inconclusive, inconclusive. 0 of 4 correct.

## Per-cell detail

Under the pre-registered rule (ties count as non-improvement), three of the 16
cells are individually "hinders": (L=7, s=2, p=1/8), (L=9, s=2, p=1/8) and
(L=9, s=2, p=1/4). No cell is decisively "favours". The two p = 1/8 cells are
artefacts of tie handling: they contain 26 and 27 ties (the gate never fires,
so D = 0), and among non-ties they split 39/35 and 38/35. With ties dropped
only (L=9, s=2, p=1/4) remains "hinders" (40/60), one cell of 16 with no
multiplicity correction (`p1-effects/cells_ties_dropped.csv`).

## Secondary analyses (not pre-registered; labelled post hoc)

1. **Ties excluded at p = 1/8.** 185 improved of 344 non-ties: 0.538,
   Wilson 0.485–0.590. Still inconclusive. The pre-registered rule (ties count
   as non-improvement) does not change any decision.
2. **Snapshot at update 8** (the window used by the original 13/16 claim):
   improved fractions 76/400 (1/8, dominated by ties), 153/400 (1/4),
   191/400 (1/2), 190/400 (3/4). None favours dispersal.
3. **Representativeness of the documented 13/16 sample.** The held-out cell
   (L=7, s=3, p=1/4) has exactly the distribution used for the documented
   sparse comparison: the same lattice, patch [2..4]³, Bernoulli 1/4, update 8
   and the same control. In that cell 45/100 cases improve at update 8 (2 ties
   counted as non-improvement). The probability of a 16-case sample with ≥ 13
   improvements is 0.0060 under the Jeffreys posterior predictive from 45/100,
   0.0035 at the point estimate 0.45, and 0.027 at the cell's upper Wilson
   bound 0.548 (critique S2.8). The documented sample is therefore
   unrepresentative of its own protocol. The repository does not show whether that is chance or
   selection, and the P0 reproduction confirms the 13/16 count itself is
   computed correctly.

4. **Effect sizes and multiplicity (critique S1.2).** From
   `research/evidence/p1-effects/` (post hoc; D > 0 means the law is *more*
   concentrated than free transport):

   | p | improved / worse / ties | mean D ± s.e. | median D (95% CI) | sign test p | Holm (4 bands) |
   | --- | --- | --- | --- | --- | --- |
   | 1/8 | 185 / 159 / 56 | −0.5 ± 2.8 | 0 (−2, 0) | 0.178 | 0.533 |
   | 1/4 | 176 / 223 / 1 | +9.7 ± 10.9 | 17 (4, 34) | 0.021 | 0.085 |
   | 1/2 | 198 / 201 / 1 | +12.6 ± 39.1 | 3 (−62, 54) | 0.920 | 1.000 |
   | 3/4 | 196 / 203 / 1 | −16.0 ± 63.0 | 17 (−108, 138) | 0.764 | 1.000 |

   No band is significant after Holm correction. The median at p = 1/4 leans
   toward "more concentrated" but is itself uncorrected and post hoc. A
   confirmatory "hinders" claim would need fresh pre-registered seeds with a
   declared family-wise α.

## Integrity

Every case conserved total occupation at every update under both
evolutions, and every law run rewound exactly to its sealed seed
(`summary.json` → `all_integrity_checks_passed`). `results_digest`
`7c991f01…aece`, reproduced bit for bit by a rerun from the clean committed
tree with code hashes recorded in `env.json` (critique S1.4).

## Threats specific to P1

- Lattices are odd (7, 9). P2 shows the law splits into independent
  subsystems that meet only at the periodic seam on odd L, so seam crossings
  are part of every result here (methodology S2.3).
- One concentration metric (Σ Q²) and one window (1..30).
- The control is free transport with the same turns; it is not an optimal
  router. "No advantage over free transport" is the claim, nothing stronger.

## Follow-up: P1b (loop 3)

Fresh pre-registered seeds on even lattices (L = 6, 8), exact sign test with
Holm correction declared in advance (`research/loop3/preregistration.md`).
No band shows an effect: 1/8 145 better / 169 worse (Holm 0.78), 1/4 201 /
194 (1.0), 1/2 200 / 200 (1.0), 3/4 199 / 201 (1.0). The nominal "hinders at
p = 1/4" from P1 is not confirmed and is dropped (ledger C24).
