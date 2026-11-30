# P3 results — large-scale propagation and isotropy (T3.2–T3.3)

> Evidence: `research/evidence/p3-scale/` (`series.csv`, `summary.json`;
> wall times in `runtime.json`, excluded from the digest). Protocol:
> `observables.md`. **Awaiting research-manager review and gate G3.**

## Answer to RQ3 (revised after critique S1.3)

- **P3 (ball into vacuum) measured ballistic flight, not isotropisation.**
  The gate stops firing after about six updates (mean blocked quartets at
  L = 31: 272, 180, 180, 82, 16, 18, then 0 from update 6 on;
  `p3b-response/p3_regime_check.csv`). Law and free transport then coincide.
  T/R ≈ 3 is fixed by design, so scale independence of A4 was expected, and
  the F3.3 failure rests on the degenerate L = 15 point (R = 1). The P3
  numbers below stand only for that regime.
- **P3b (signal in a uniform background, gate active throughout) finds a
  small but clear isotropising effect.** See the P3b section.

| L | Ball R | Final T | A4 at t = 0 | \|A4\| law at T (± s.e.) | \|A4\| free at T (± s.e.) | R_g law | R_g free |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 15 | 1 | 5 | +0.400 | 0.14189 ± 0.00133 | 0.14188 ± 0.00118 | 3.1285 | 3.1283 |
| 31 | 3 | 11 | −0.057 | 0.16626 ± 0.00021 | 0.16620 ± 0.00031 | 6.8348 | 6.8345 |
| 63 | 7 | 23 | −0.004 | 0.16568 ± 0.00012 | 0.16558 ± 0.00016 | 14.3625 | 14.3615 |

Eight seeds per L. The isotropic value is 0; mass on the body diagonals gives
−4/15 ≈ −0.267.

## P3 decision rules (ballistic regime only)

- **F3.2 triggered.** Mean |A4_law(T)| ≥ mean |A4_free(T)| at every L. The
  differences (1×10⁻⁵ to 1×10⁻⁴) are smaller than one standard error, so the
  honest reading is "no measurable difference", not "the law is worse".
- **F3.3 triggered.** |A4_law(T)| goes 0.142 → 0.166 → 0.166; it does not
  decrease with L.

## Reading

- Free transport sends each carrier along a zigzag whose 3-update
  displacement is a body diagonal R_g(1,1,1) (C9). The cloud inherits that
  cubic signature. At this density the capacity gate does not scatter enough
  to wash it out: radii of gyration under the law and free transport agree to
  four significant figures.
- Together with P2 this is expected: the gate only couples 6 channels per
  node within a class (C18), and carriers between collisions move exactly as
  in free transport.
- Larger anisotropy at L = 15 reflects the short window (T = 5) and the
  small, nearly axial initial ball (A4(0) = +0.4).

## Cost (machine dependent)

L = 63: 18 s to prepare, 2.8 s per update on a 4-vCPU container. Retained
integers never exceeded 2 magnitude bits (`max_ab_bits_observed`), as the
proved positive domain predicts.

## Threats

- One density (1/2) and one preparation shape (a ball). Lower densities
  scatter even less; a denser or longer run might differ (S2).
- Eight seeds per L; the decision rule compares means, not a formal test.
- Odd L only. On even L the 8 parity subsystems never mix (C18).

## P3b — collision-dominated regime

Protocol: `p3b-preregistration.md` (committed before the run). Evidence:
`research/evidence/p3b-response/` (`cells.csv`, `series.csv`, gate activity
at every update). 16 seeds per cell, window T = 12, response to a filled
ball of radius 3 in a uniform background.

| Background p | L | Mean δ = \|A4\|law − \|A4\|free (95% CI) | A4 law / free at T | R_g law / free | Decision (Holm p) |
| --- | --- | --- | --- | --- | --- |
| 1/4 | 31 | −0.0164 (−0.0170, −0.0159) | −0.173 / −0.189 | 0.770 | law isotropises (≈0) |
| 1/4 | 32 | −0.0162 (−0.0168, −0.0155) | −0.173 / −0.189 | 0.771 | law isotropises (≈0) |
| 1/2 | 31 | −0.0098 (−0.0107, −0.0089) | −0.179 / −0.189 | 0.666 | law isotropises (≈0) |
| 1/2 | 32 | −0.0087 (−0.0096, −0.0079) | −0.180 / −0.189 | 0.666 | law isotropises (≈0) |

Reading:

- The gate fires throughout (about 17,000–19,000 blocked quartets per update
  at p = 1/4 and 89,000–98,000 at p = 1/2), unlike P3.
- In every cell the response is measurably **less** cubic than under free
  transport, and it spreads to only 67–77% of the free-transport radius:
  scattering slows and partly randomises the signal.
- The effect is small. After 12 updates the response is still strongly
  anisotropic (A4 ≈ −0.17 to −0.18; isotropic is 0, pure body-diagonal
  −0.267). Whether A4 → 0 at long times is not tested; that needs longer
  windows on larger lattices (next steps).
- Odd and even L agree closely, so the even-L decoupling into 8 subsystems
  does not change this result at T = 12.
- The 1/4 background isotropises more than 1/2 per unit time, although the
  1/2 background slows the response more. Not interpreted further.

## P3c — long-time behaviour (loop 3)

Protocol: `research/loop3/preregistration.md`. Evidence:
`research/evidence/p3c-long/`. L = 64, background p = 1/2, 16 seeds; the
sector-map oracle matched the Engine for all 28 updates of the first seed.

| t | A4 law | A4 free | δ\|A4\| (95% CI) | R_g law/free |
| --- | --- | --- | --- | --- |
| 7 | −0.084 | −0.096 | −0.0121 (−0.0141, −0.0102) | 0.748 |
| 14 | −0.189 | −0.196 | −0.0066 (−0.0075, −0.0057) | 0.647 |
| 21 | −0.233 | −0.236 | −0.0023 (−0.0029, −0.0018) | 0.615 |
| 28 | −0.244 | −0.245 | −0.0011 (−0.0015, −0.0008) | 0.601 |

**The isotropising effect is transient.** Primary test: |A4_law(28)| −
|A4_law(7)| = +0.160 (95% CI +0.158 to +0.163), so the anisotropy *grows*
and "keeps falling" is rejected. The response converges toward the
body-diagonal value −4/15 of free transport. Under P3b's own rule (F3.2) the
law is still significantly more isotropic than free transport at every t,
including t = 28 (δ CI −0.0015 to −0.0008), but the advantage shrinks
tenfold. Meanwhile the response radius keeps falling relative to free
transport (0.75 → 0.60). *Hypothesis, not measured:* the gate slows the
bulk, while an outer front that travels like free carriers dominates the
rank-4 moment. Note (critique L3.2): the primary test is driven mostly by
free-flight geometry (free transport shows the same growth), so its
rejection says little about the law; the paired δ trend is the informative
statistic.
Predictions: "keeps falling" wrong; "A4_law(28) below −0.1" right.

Revised reading of RQ3: under this law the response does not become isotropic
over time. It approaches the free-transport body-diagonal shape, staying only
marginally less anisotropic (C25).
