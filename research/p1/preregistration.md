# P1 pre-registration — load distribution (T1.1)

> Committed before any confirmatory P1 run. Changes after the first
> confirmatory run must be listed under "Deviations" with a reason.
> **Awaiting research-manager signature.**

## Why a new protocol

The existing comparisons (13/16 sparse at update 8; 5/16 dense over updates
1..30) use two different metrics, two windows, two lattices and 16 cases each.
With n = 16 the Wilson 95% interval on a fraction is roughly ±0.22, so neither
result can separate "favours" from "hinders" at a stated confidence. The
zero-trust critique patterns apply: small samples, no power analysis, no
held-out set, and window choice open to post hoc selection.

## Design

| Factor | Levels |
| --- | --- |
| Lattice size L | 7, 9 |
| Patch | axis-aligned cube of side s centred at (L//2,)*3: s = 2 (coords L//2-1..L//2) or s = 3 (coords L//2-1..L//2+1) |
| Bernoulli density p per channel inside the patch | 1/8, 1/4, 1/2, 3/4 |
| Window | updates 1..30, fixed for every cell |

16 cells (2 × 2 × 4). Each channel at each patch node is occupied
independently with probability p; all other slots are empty.

## Outcome

Primary, per case: integrated concentration difference

D = Σ_{t=1..30} [ S2_law(t) − S2_free(t) ],  S2(t) = Σ_x Q(x,t)².

At fixed total occupation and fixed N, S2 is proportional to the normalized
concentration in `universe24/load.py`. **Improvement** ⇔ D < 0. Ties (D = 0)
are reported and count as non-improvement.

Secondary (reported, not used for F-conditions): snapshot difference at
update 8; integrated count of blocked (three-occupied) quartets, the gate's
activity.

## Sample size

With n = 100 held-out cases per cell, a Wilson 95% interval has half-width
≤ 0.10 at any fraction. Density bands pool the two L and two s levels:
**400 cases per density band**, half-width ≤ 0.05.

## Seeds and held-out split

- Development seeds (pipeline checks only, never analysed):
  `2_000_000 + 1000*cell + i`, i = 0..9.
- Confirmatory held-out seeds: `1_000_000 + 1000*cell + i`, i = 0..99.
- cell = index in the order L ∈ (7, 9) × s ∈ (2, 3) × p ∈ (1/8, 1/4, 1/2, 3/4),
  with p varying fastest.
- Each case draws `default_rng(seed).random((48, s**3)) < p`.

## Decision rules (from `00-research-question.md`)

Per density band, with k improvements out of n = 400:

- Wilson lower bound > 0.5 → "gate favours dispersal in this band" (F1.1 not triggered).
- Wilson upper bound < 0.5 → "gate hinders dispersal in this band" (F1.2 not triggered).
- Otherwise → inconclusive.

Prediction recorded in advance (orchestrator): favours at p = 1/8 and 1/4;
hinders at p = 1/2 and 3/4. This is a guess based on the two existing
samples and is scored either way.

## Integrity checks on every case

Total occupation conserved at every update under both evolutions; the law's
run rewinds exactly to its sealed seed after 30 updates. Any failure aborts
the run.

## Deviations

None so far.
