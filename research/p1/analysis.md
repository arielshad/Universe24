# P1 analysis — load distribution (T1.5)

> Confirmatory analysis of `research/evidence/p1-sweep/` under
> `preregistration.md`. Held-out cases only (1,600). Development cases
> (`p1-dev/`) were used to check the pipeline and are not analysed.
> **Awaiting PhD 2 review and gate G1.**

## Answer to RQ1

**The capacity gate shows no reliable dispersal advantage over free
transport at any pre-registered density. At p = 1/4 it slightly but
significantly hinders dispersal.** All four pre-registered predictions were
wrong.

| Density p | Improved / n | Fraction | Wilson 95% | Decision | Ties | Mean blocked quartet-updates |
| --- | --- | --- | --- | --- | --- | --- |
| 1/8 | 185 / 400 | 0.463 | 0.414–0.512 | inconclusive | 56 | 8.4 |
| 1/4 | 176 / 400 | 0.440 | 0.392–0.489 | **hinders dispersal** | 1 | 56.9 |
| 1/2 | 198 / 400 | 0.495 | 0.446–0.544 | inconclusive | 1 | 311.0 |
| 3/4 | 196 / 400 | 0.490 | 0.441–0.539 | inconclusive | 1 | 526.1 |

Source: `research/evidence/p1-sweep/summary.json` (`density_bands`),
`cells.csv`, `cases.csv`.

Predictions scored (`summary.json` → `prediction_scored`): favours at 1/8
and 1/4, hinders at 1/2 and 3/4. Observed: inconclusive, hinders,
inconclusive, inconclusive. 0 of 4 correct.

## Per-cell detail

Three of the 16 cells are individually decisive, all "hinders": (L=7, s=2,
p=1/8), (L=9, s=2, p=1/8) and (L=9, s=2, p=1/4). No cell is decisively
"favours". The two s=2, p=1/8 cells contain 26 and 27 ties: in those
sparse patches the gate often never fires, so D = 0.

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
   and the same control. In that cell 45/100 cases improve at update 8. If the
   true rate were 0.45, a 16-case sample with ≥ 13 improvements has
   probability 0.0035. The documented sample is therefore highly
   unrepresentative. The repository does not show whether that is chance or
   selection, and the P0 reproduction confirms the 13/16 count itself is
   computed correctly.

## Integrity

Every case conserved total occupation at every update under both
evolutions, and every law run rewound exactly to its sealed seed
(`summary.json` → `all_integrity_checks_passed`). `results_digest`
`7c991f01…aece`.

## Threats specific to P1

- Lattices are odd (7, 9). P2 shows the law splits into independent
  subsystems that meet only at the periodic seam on odd L, so seam crossings
  are part of every result here (methodology S2.3).
- One concentration metric (Σ Q²) and one window (1..30).
- The control is free transport with the same turns; it is not an optimal
  router. "No advantage over free transport" is the claim, nothing stronger.
