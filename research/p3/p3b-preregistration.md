# P3b pre-registration — isotropy in a collision-dominated regime (S1.3)

> Written in response to critique S1.3 and committed before any P3b run.
> **Awaiting research-manager signature.**

## Why P3 did not test RQ3

The P3 ball expands into vacuum. Its density falls roughly as t⁻³, so the
gate stops firing after about six updates. The rest of the window is
collisionless flight, identical to free transport. Holding T/R ≈ 3 for every
L also makes A4 scale-invariant by construction. P3 therefore measured
ballistic flight, not isotropisation. C19 and C20 are rescoped to that regime.

## Design

Keep the gate active for the whole window by embedding a signal in a uniform
background gas, and measure the **response** to it.

- **Background:** every slot of the lattice is occupied independently with
  probability p_bg.
- **Signal:** inside a Euclidean ball of radius R = 3 around the centre, every
  *empty* background slot is also filled (run B). Run A is the background alone.
- **Response field:** d(x,t) = Q_B(x,t) − Q_A(x,t). Σ_x d is conserved and equal
  to the number of added slots.
- **Statistic:** A4(t) = Σ d (d_x⁴+d_y⁴+d_z⁴) / Σ d r⁴ − 3/5, with the response
  weights d (signed) and minimal-image displacement r from the centre. Also
  R_g(t)² = Σ d r² / Σ d.
- **Comparison:** the same A/B pair evolved under free transport.
- **Gate activity:** blocked (three-occupied) quartets per update in run B,
  recorded at every update, for this design and for the original P3 design
  at L = 31 (regime check).

| Factor | Levels |
| --- | --- |
| Background density p_bg | 1/4, 1/2 |
| Lattice L | 31 (odd), 32 (even) |
| Window | T = 12 updates, fixed for every L (R + T < L/2, no wrap of the signal) |
| Seeds | `6_000_000 + 1000*cell + i`, i = 0..15 (16 per cell); cell = index over p_bg × L, L fastest |

## Decision rules

Per (p_bg, L) cell, with paired differences δ = |A4_law(T)| − |A4_free(T)|
over 16 seeds:

- **"The law isotropises the response relative to free transport"** is
  supported in a cell if the 95% t-interval of mean δ lies entirely below 0.
- It is rejected in a cell if that interval lies entirely at or above 0.
- Otherwise the cell is inconclusive.
- Family-wise: four cells, Holm-adjusted at α = 0.05 (paired t-test p-values).

A secondary descriptive measure, not a decision rule: the ratio
R_g,law(T) / R_g,free(T). Diffusive spreading would make it fall well below 1.

## Integrity

Total occupation conserved at **every** update for all four runs per seed
(closing S2 on per-update conservation in P3).
