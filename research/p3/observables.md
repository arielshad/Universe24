# P3 observables — large-scale propagation and isotropy (T3.1)

> Committed before running `research/experiments/p3_scale.py`.
> **Awaiting research-manager signature.**

## Why rank-4

The law is covariant under the 48-element binary octahedral group. For any
ensemble whose distribution is cube-symmetric, every rank-2 tensor (such as
the second-moment tensor ⟨x_i x_j⟩) is automatically proportional to the
identity. Rank-2 isotropy is therefore not evidence of anything. The first
place cubic anisotropy can appear is rank 4, the same obstruction that
separates square-lattice and hexagonal lattice gases.

## Statistic

For node loads q(x) and minimal-image displacement d = x − x₀ from the
preparation centre, with r² = d·d,

A4 = Σ_x q(x)(d_x⁴ + d_y⁴ + d_z⁴) / Σ_x q(x) r⁴ − 3/5.

A4 = 0 for an isotropic cloud; +2/5 for mass on the axes; −4/15 for mass on
the body diagonals. Because the initial ball is not exactly isotropic, the
reported quantity is the change relative to the initial cloud,
ΔA4(t) = A4(t) − A4(0), together with A4 itself.

Also reported: radius of gyration R_g(t) = sqrt(Σ q r² / Σ q); the fraction of
occupation inside the original ball; wall time per update; maximum integer
magnitude bits (must stay at 2 bits in the proved domain).

## Preparation

- L ∈ {15, 31, 63}. Ball radius R = L // 8 around (L//2,)*3, Euclidean
  |d| ≤ R. Every channel at every ball node is occupied independently with
  p = 1/2 (density band where the gate is most active).
- Seeds: `3_000_000 + 1000*L + i`, i = 0..7 (8 seeds per L).
- Final time T = L//2 − R − 1, so no slot can travel past the half-box and the
  minimal image is unambiguous. Measured at t = 0, T//2 and T.
- Ensemble statistic: mean over seeds and the 48 cube symmetries is not
  needed; A4 is a cubic invariant already. Report mean ± standard error over seeds.

## Comparison

Each seed is evolved under the law and under free transport from the same
occupation. Free transport sends every carrier on its zigzag body-diagonal
path, so its A4 should drift toward −4/15.

## Decision rules (from `00-research-question.md`)

- F3.2: reject "the law isotropises relative to free transport" if
  mean |A4_law(T)| ≥ mean |A4_free(T)| for any L.
- F3.3: reject "anisotropy shrinks with scale" if mean |A4_law(T)| does not
  decrease strictly from L = 15 to 31 to 63.

## Budget

L = 63 costs about 35 s to prepare and 2.3 s per update on the reference
container (4 vCPU). Total budget: 60 minutes wall time. If exceeded, the
largest L is dropped and that is recorded as a deviation.
