# P3 results — large-scale propagation and isotropy (T3.2–T3.3)

> Evidence: `research/evidence/p3-scale/` (`series.csv`, `summary.json`;
> wall times in `runtime.json`, excluded from the digest). Protocol:
> `observables.md`. **Awaiting research-manager review and gate G3.**

## Answer to RQ3

**No, on both counts.** At density 1/2 the spreading cloud's rank-4
anisotropy under the law is statistically indistinguishable from free
transport. Under both it settles near A4 ≈ −0.166, a body-diagonal (cubic)
anisotropy that does not shrink as the lattice grows from L = 15 to 63.

| L | Ball R | Final T | A4 at t = 0 | \|A4\| law at T (± s.e.) | \|A4\| free at T (± s.e.) | R_g law | R_g free |
| --- | --- | --- | --- | --- | --- | --- | --- |
| 15 | 1 | 5 | +0.400 | 0.14189 ± 0.00133 | 0.14188 ± 0.00118 | 3.1285 | 3.1283 |
| 31 | 3 | 11 | −0.057 | 0.16626 ± 0.00021 | 0.16620 ± 0.00031 | 6.8348 | 6.8345 |
| 63 | 7 | 23 | −0.004 | 0.16568 ± 0.00012 | 0.16558 ± 0.00016 | 14.3625 | 14.3615 |

Eight seeds per L. The isotropic value is 0; mass on the body diagonals gives
−4/15 ≈ −0.267.

## Decision rules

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
