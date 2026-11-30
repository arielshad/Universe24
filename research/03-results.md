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
| C4 | Total occupation is conserved and node change equals signed edge currents | `p0-reproduction` R9, R10; P1, P3b | continuity checked in P0 (24 updates); total occupation every update in 1,600 P1 cases and every P3b run; at 3 marks only in P3 (S2.14) | exhaustive on tested runs |
| C5 | Every run rewinds exactly to its sealed seed | `p0-reproduction` R11; every P1 case | 1,600 + reproduction runs | exhaustive on tested runs |
| C6 | Radius-1 burst: total 366, 30 halo slots, support 25 → 137 → 32 at updates 0, 5, 12 | `p0-reproduction` R6–R8, `default_burst_trajectory.csv` | exact match | exhaustive |
| C7 | Without the halo, the burst is exactly free transport (gate never fires) | `p0-reproduction` R12 | 24/24 updates identical | exhaustive |
| C8 | Four-run causal contrast is nonzero under the law and zero under free transport | `p0-reproduction` R15, R16 | Σ\|contrast\| = 2 vs 0 | exhaustive |
| C9 | An isolated carrier moves one edge per update; its 3-update displacement is R_g(1,1,1) | `p0-reproduction` R17, R18 | 48/48 channels | exhaustive |
| C10 | The natural momentum proxy fails at a capacity collision | `p0-reproduction` R19, R20 | (1,3,1) → (−1,3,−1), Q = 3 | exhaustive |
| C11 | Documented sparse sample: 13 lower / 3 higher concentration at update 8 | `p0-reproduction` R13, `sparse_cases.csv` | reproduced exactly; see C14 | exhaustive (as a computation) |
| C12 | Documented dense sample: 5 lower / 11 higher, integrated over updates 1..30 | `p0-reproduction` R14, `dense_cases.csv` | reproduced exactly | exhaustive (as a computation) |
| C13 | On pre-registered held-out data no density band shows a dispersal advantage over free transport | `p1-sweep`, `p1-effects` | upper Wilson bounds 0.49–0.54; p = 1/4 is "hinders" per band (176/400) but not after Holm correction (0.085); mean effects indistinguishable from 0 | statistical, pre-registered (correction post hoc) |
| C14 | The documented 13/16 sparse sample is unrepresentative of its own protocol *(post hoc)* | `p1-sweep/cases.csv`, cell L=7 s=3 p=1/4 | 45/100 at update 8; P(≥13/16) = 0.006 (Jeffreys predictive; 0.0035–0.027 across the plausible rate range) | statistical, post hoc |
| C15 | No conserved linear **translation-invariant** charge has a vector component, for T^k, k = 1..6 | `p2-charges`, `p2-exact`, `p2-representation`, `p2-other-L` | exact counts 2,2,6,2,2,6; T1 multiplicity 0 (A1+A2; A1+A2+2E). Upper bounds equal at L = 3, 4, 5, 7 (uniform) and 4, 6, 8 (sublattice) | exact algebra |
| C16 | The law is two non-interacting 24-channel copies (cosets of 2T), on any lattice | `p2-exact`, `p2-structure` | h, o, T ∈ 2T; coset trajectories independent | exact algebra + Engine |
| C17 | The extra period-3 charges are occupation per (coset, frame axis) | `p2-structure` S2 | 6-dim, returns after 3 updates | exact algebra + Engine |
| C18 | On even L the law is 8 non-interacting subsystems, 6 channels per node each; on odd L they meet only at the seam | `p2-exact`, `p2-structure` S3 | 8 classes × 48 slots; 20/20 seam changes at L = 7 | exact algebra + Engine |
| C19 | *Rescoped (S1.3).* For a p = 1/2 ball expanding into vacuum (R = L//8, t ≤ L//2 − R − 1), the cloud is no more isotropic under the law than under free transport. In this regime the gate stops firing after about 6 updates, so it is mostly a ballistic-flight measurement | `p3-scale`, `p3b-response/p3_regime_check.csv` | \|A4\| law 0.16568 ± 0.00012 vs free 0.16558 ± 0.00016 at L = 63; same within 1 s.e. at L = 15, 31 | statistical, pre-registered |
| C20 | *Rescoped (S1.3).* In the same ballistic regime the cloud keeps a body-diagonal anisotropy near −0.166 at L = 31 and 63. The pre-registered F3.3 failure rests on the degenerate L = 15 point (R = 1); T/R ≈ 3 is fixed by design, so scale independence is expected | `p3-scale` | \|A4\| law 0.142, 0.16626, 0.16568 at L = 15, 31, 63 | statistical, pre-registered |
| C21 | In the proved domain, retained integers stay within 2 magnitude bits up to L = 63 | `p3-scale` (`max_ab_bits_observed`) | 2 bits, 24 runs | exhaustive on tested runs |
| C22 | On even L the law conserves exactly one **staggered vector** charge (A1+A2+T1+T2 class space); each component flips sign under a unit translation along its axis, so it is not a momentum | `p2-representation` | P = C·N conserved 12 updates at L = 6, 8; 0 translation-invariant vector triples | exact algebra + Engine |
| C23 | In a collision-dominated background the law makes the response to a local signal measurably less cubic than free transport, and slows its spread; the response is still strongly anisotropic after 12 updates | `p3b-response` | δ\|A4\| −0.009 to −0.016 in 4/4 cells, all 95% CIs < 0, Holm p ≈ 0; R_g ratio 0.67–0.77 | statistical, pre-registered |
| C24 | On fresh pre-registered seeds on even lattices, no density band shows any dispersal effect after Holm correction; "hinders at p = 1/4" is not confirmed | `p1b-sweep` | p = 1/4: 201 better / 194 worse, Holm p = 1.0; all bands "no effect detected" | statistical, pre-registered |
| C25 | The P3b isotropising effect is transient: over t = 7..28 the response's anisotropy grows toward the free-transport body-diagonal value, and the law's advantage shrinks tenfold | `p3c-long` | A4 law −0.084 → −0.244; δ −0.012 → −0.001; \|A4\|(28) − \|A4\|(7) = +0.160 (CI +0.158, +0.163) | statistical, pre-registered |

## Loop claims (design proposals; candidate laws, not the installed law)

| ID | Claim | Evidence | Key result | Rung |
| --- | --- | --- | --- | --- |
| D1 | In the (h, o) family of the current template, no candidate is free of both spurious scalar charges and parity invariants | `p4-screen` | 0/384 pass; positive control reproduced exactly | exact algebra |
| D2 | 32 candidates couple the two 2T sectors (only Q conserved, k ≤ 6) while keeping every contract property | `p4-screen`, `p4-finalists` | U = 1; Stage B 32/32 pass | exact algebra + Engine |
| D3 | Every candidate in the family keeps at least 4 parity invariants; the best leave 4 non-interacting 12-channel subsystems on even L | `p4-screen` | min P = 4 (exact for the best) | exact algebra |
| D4 | Conserving a translation-invariant momentum in this family always brings spurious charges (HPP pattern) | `p4-screen` | 48 with M = 1, all with S ≥ 2 | exact algebra |
| D5 | At T = 12 the coupled candidates isotropise a response about twice as much as the current law *(post hoc)*; the advantage is transient (D9) | `p4-finalists` | δ\|A4\| −0.015 to −0.017 vs −0.009 | statistical, post hoc |
| D6 | In the full shift-commuting quartet template (64 gates × 384), no candidate is free of parity invariants | `p5-screen`, `p5-exact` | 0/24,576 pass; exact P ∈ {4, 36} for all 1,504 possible passers | exact algebra |
| D7 | The invariants are a conserved twisted parity λ = x mod 2 ⊕ φ(channel), modulo (1,1,1): 4 species | `p5/results.md` | explicit for the best candidates | exact algebra |
| D8 | Momentum in the template always comes with ≥ 2 spurious charges | `p5-screen` | 8,448 with M ≥ 1, min S = 2 | exact algebra |
| D9 | The best coupled candidate's isotropy advantage is transient: its response also converges to the body-diagonal free-transport value, staying only marginally less anisotropic than the current law | `p6-candidate-long` | \|A4\|(28) − \|A4\|(7) = +0.168 (CI +0.164, +0.171); paired gap to current law −0.009 (t = 7) → −0.0015 (t = 28), all CIs < 0 | statistical, pre-registered |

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
- **RQ1 (load distribution).** No dispersal advantage at any density; no band
  significant after family-wise correction (C13, C14, `p1/analysis.md`).
- **RQ2 (momentum).** No translation-invariant linear momentum-like charge.
  One staggered vector charge exists on even L. The law decouples into 2
  (any L) or 8 (even L) non-interacting subsystems (C15–C18, C22,
  `p2/results.md`).
- **RQ3 (isotropy).** No. P3 only tested ballistic flight (C19, C20,
  rescoped). In a collision-dominated background the law makes a response
  slightly less cubic at early times (C23), but the effect is transient: by
  t = 28 the response is body-diagonal like free transport (C25).
