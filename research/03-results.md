# Results — claims ledger

> Every claim has an ID, the law it was established under, a machine-checkable
> artefact, and a verification rung (unit test → exhaustive check on a finite
> domain → exact algebra → Lean). Nothing appears here without an artefact.
> Law for every current claim: `universe24/capacity-scatter48`, tensor SHA256
> `4dc70b5842f91ea8a08e99e6b1c5a045ba642105417f4c77d41ccd56a205b711`.
> Status: **awaiting research-manager sign-off (G0–G3).**

Reproduce any evidence directory with its `command.txt`, then check it with
`python research/experiments/harness.py research/evidence/<run>`. The
`results_digest` must match bit for bit.

## Summary

| ID | Claim | Evidence | Key result | Rung |
| --- | --- | --- | --- | --- |
| C1 | The law is a fixed 672-monomial cubic tensor | `p0-reproduction` R1, R2 | 672 monomials, degree ≤ 3 | exhaustive |
| C2 | The edge gate is a conservative, invertible permutation of all 16 quartet words | `p0-reproduction` R3–R5 | 16/16 words | exhaustive |
| C3 | The law is exactly 2O-covariant and matches an independent scalar oracle | `tests/test_model_contract.py`, `tests/test_2o_contract.py` | all 48 group elements | unit test (CI) |
| C4 | Total occupation is conserved and node change equals signed edge currents | `p0-reproduction` R9, R10; every P1/P3 run | 366/366 over 24 updates; 1,600 P1 cases; 24 P3 runs | exhaustive on tested runs |
| C5 | Every run rewinds exactly to its sealed seed | `p0-reproduction` R11; every P1 case | 1,600 + reproduction runs | exhaustive on tested runs |
| C6 | Radius-1 burst: total 366, 30 halo slots, support 25 → 137 → 32 at updates 0, 5, 12 | `p0-reproduction` R6–R8, `default_burst_trajectory.csv` | exact match | exhaustive |
| C7 | Without the halo, the burst is exactly free transport (gate never fires) | `p0-reproduction` R12 | 24/24 updates identical | exhaustive |
| C8 | Four-run causal contrast is nonzero under the law and zero under free transport | `p0-reproduction` R15, R16 | Σ\|contrast\| = 2 vs 0 | exhaustive |
| C9 | An isolated carrier moves one edge per update; its 3-update displacement is R_g(1,1,1) | `p0-reproduction` R17, R18 | 48/48 channels | exhaustive |
| C10 | The natural momentum proxy fails at a capacity collision | `p0-reproduction` R19, R20 | (1,3,1) → (−1,3,−1), Q = 3 | exhaustive |
| C11 | Documented sparse sample: 13 lower / 3 higher concentration at update 8 | `p0-reproduction` R13, `sparse_cases.csv` | reproduced exactly; see C14 | exhaustive (as a computation) |
| C12 | Documented dense sample: 5 lower / 11 higher, integrated over updates 1..30 | `p0-reproduction` R14, `dense_cases.csv` | reproduced exactly | exhaustive (as a computation) |
| C13 | On pre-registered held-out data the gate shows no dispersal advantage at any density, and hinders it at p = 1/4 | `p1-sweep` | 176/400 at p = 1/4 (Wilson 0.392–0.489); other bands inconclusive | statistical, pre-registered |
| C14 | The documented 13/16 sparse sample is unrepresentative of its own protocol *(post hoc)* | `p1-sweep/cases.csv`, cell L=7 s=3 p=1/4 | 45/100 at update 8; P(≥13/16) = 0.0035 | statistical, post hoc |
| C15 | No conserved linear translation-invariant charge has a vector component, for T^k, k = 1..6 | `p2-charges`, `p2-exact` | exact counts 2,2,6,2,2,6; vector multiplicity 0 | exact algebra |
| C16 | The law is two non-interacting 24-channel copies (cosets of 2T), on any lattice | `p2-exact`, `p2-structure` | h, o, T ∈ 2T; coset trajectories independent | exact algebra + Engine |
| C17 | The extra period-3 charges are occupation per (coset, frame axis) | `p2-structure` S2 | 6-dim, returns after 3 updates | exact algebra + Engine |
| C18 | On even L the law is 8 non-interacting subsystems, 6 channels per node each; on odd L they meet only at the seam | `p2-exact`, `p2-structure` S3 | 8 classes × 48 slots; 20/20 seam changes at L = 7 | exact algebra + Engine |
| C19 | A spreading cloud (p = 1/2) is no more isotropic under the law than under free transport | `p3-scale` | \|A4\| law 0.16568 ± 0.00012 vs free 0.16558 ± 0.00016 at L = 63; same within 1 s.e. at L = 15, 31 | statistical, pre-registered |
| C20 | The cloud's cubic (body-diagonal) anisotropy does not shrink with lattice size | `p3-scale` | \|A4\| law 0.142, 0.166, 0.166 at L = 15, 31, 63 | statistical, pre-registered |
| C21 | In the proved domain, retained integers stay within 2 magnitude bits up to L = 63 | `p3-scale` (`max_ab_bits_observed`) | 2 bits, 24 runs | exhaustive on tested runs |

## Superseded claims (earlier laws; not valid for the current tensor)

These come from laws that the current tensor replaced. They are listed so no
one cites them as current. None were re-verified.

| ID | Law (revision) | Claim as stated then | Status |
| --- | --- | --- | --- |
| X1 | Six-face signal/clock coupling, 2,400 monomials ([2659ad8](https://github.com/Closer24/Universe24/tree/2659ad887f874eb67e15c57e5ebf8dead8c12f95)) | A signal changes a local clock phase, which changes later transmission; traffic-dependent causal delay on all six faces | superseded by capacity-scatter48; README states it does not transfer |
| X2 | Same (2659ad8) | Each face uses 8 of 48 channels: 3 data bits + 5 marker bits; six independent face circuits | superseded |
| X3 | Installed 48-channel light component ([2d0ca44](https://github.com/Closer24/Universe24/tree/2d0ca44f9dbda7da2e97da439c9a11a92134fa14)) | Exact 2O covariance and unit-speed transverse plane streams | superseded; the current law has no E/B API |
| X4 | Six-channel massless scalar + dust sector (2d0ca44) | Exact sourced homogeneous FLRW flow with independent Einstein-component checks | superseded; separate tensor, never the one law |
| X5 | Eight-channel anisotropic scalar + dust sector (2d0ca44) | Exact Bianchi I source with shear charges; momentum constraint fails for a spatial negative | superseded; separate tensor |
| X6 | Massive scalar + dust spinor sector (2d0ca44) | Exact decoded constraint and first-order convergence on a stated family, with exponential integer cost | superseded; separate tensor |

## Answers to the research questions

- **RQ0 (retrofit).** 20/20 quantitative claims in README and `docs/` reproduce
  exactly; `results_digest` reproduces across two runs (C1–C12).
- **RQ1 (load distribution).** No: see C13, C14 and `p1/analysis.md`.
- **RQ2 (momentum).** No linear momentum-like charge exists; the law
  decouples into 2 (any L) or 8 (even L) non-interacting subsystems (C15–C18,
  `p2/results.md`).
- **RQ3 (isotropy).** No: the law is not measurably more isotropic than free
  transport, and its cubic anisotropy does not shrink with scale (C19, C20,
  `p3/results.md`).
