# Results — claims ledger

> Every claim has an ID, the law it was established under, a machine-checkable
> artefact, and a verification rung (unit test → exhaustive check on a finite
> domain → exact algebra → Lean). Nothing appears here without an artefact.
> Law for every current claim: `universe24/capacity-scatter48`, tensor SHA256
> `4dc70b5842f91ea8a08e99e6b1c5a045ba642105417f4c77d41ccd56a205b711`.
> Status: **G0–G3 and loops 1–4 approved by the project owner on 2026-11-30**
> (`approvals.md`). Later claims need their own sign-off.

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
| C24 | On fresh pre-registered seeds **on even lattices**, no density band shows a dispersal effect after Holm correction; "hinders at p = 1/4" (seen on odd lattices) is not confirmed there | `p1b-sweep` | p = 1/4: 201 better / 194 worse, Holm p = 1.0; all bands "no effect detected" | statistical, pre-registered |
| C25 | Over t = 7..28 the response becomes more anisotropic, toward the free-transport body-diagonal value. The law stays more isotropic than free transport at every t (P3b's rule), but the advantage shrinks tenfold | `p3c-long` | A4 law −0.084 → −0.244; δ −0.012 → −0.0011 (CI −0.0015, −0.0008); \|A4\|(28) − \|A4\|(7) = +0.160 | statistical, pre-registered |

## Loop claims (design proposals; candidate laws, not the installed law)

| ID | Claim | Evidence | Key result | Rung |
| --- | --- | --- | --- | --- |
| D1 | In the (h, o) family of the current template, no candidate is free of both spurious scalar charges and parity invariants | `p4-screen` | 0/384 pass; positive control reproduced exactly | exact algebra |
| D2 | 32 candidates (h, o ∉ 2T) conserve only Q among uniform linear charges (exact at k = 1 for all 32; sampled k ≤ 6 for 8 with h = 10) and pass the contract checks *(Stage B post hoc)*. This does not make the sectors interact: see D10 | `p4-screen`, `p4-finalists` | U = 1; Stage B 32/32 | exact algebra + Engine |
| D3 | Every one of the 384 candidates keeps at least 4 parity invariants at k = 1 (exact for all 384) | `p4-screen`, `p4-exact` | exact P ∈ {4, 8, 12, 16, 24, 48, 96}, equal to the upper bound everywhere | exact algebra |
| D4 | Conserving a translation-invariant momentum in this family always brings spurious charges (HPP pattern) | `p4-screen` | 48 with M = 1, all with S ≥ 2 | exact algebra |
| D5 | At T = 12 the best coupled candidates' response is less anisotropic than the current law's *(post hoc, unpaired, h = 10 only)*; the advantage is transient and marginal (D9) | `p4-finalists` | δ\|A4\| −0.015 to −0.017 vs −0.009 | statistical, post hoc |
| D6 | In the full shift-commuting quartet template (64 gates × 384), no candidate passes Stage A; every possible passer keeps exactly 4 (or 36) parity invariants at k = 1 | `p5-screen`, `p5-exact` | 0/24,576 pass; exact P ∈ {4, 36} for all 1,504 possible passers | exact algebra |
| D7 | For 224 of the 384 (h, o), every carrier has a twisted parity λ = (x mod 2) + φ(channel) that is shared by all four slots of its quartet and shifted by a constant v each update; this holds for every P5 gate. The current law is not of this form (its 8 classes come from P2) | `p5-species` | GF(2) certificate; oracle check with 3 gates | exact algebra + oracle |
| D8 | Momentum in the template always comes with ≥ 2 spurious charges | `p5-screen` | 8,448 with M ≥ 1, min S = 2 | exact algebra |
| D9 | The best coupled candidate's isotropy advantage is transient: its response also converges to the body-diagonal free-transport value, staying only marginally less anisotropic than the current law | `p6-candidate-long` | \|A4\|(28) − \|A4\|(7) = +0.168 (CI +0.164, +0.171); paired gap to current law −0.009 (t = 7) → −0.0015 (t = 28), all CIs < 0 | statistical, pre-registered |
| D10 | The best candidates (all 32 (h, o) pairs behind the 1,504 possible passers) are 8 non-interacting species of 6 channels per node on even lattices, swapping labels pairwise each update (v = (1,1,1)). They do not reduce the subsystem count below the current law's 8 | `p5-species` | 32/32 pairs have species with v = 111; P = 4 at odd k, 8 at even k | exact algebra + oracle |
| D11 | Larger face-edge blocks (octets, 16 slots) admit a species certificate for only some onsite turns, so they could in principle break the species | `p7-certificates` | certificates: Q8 12/48 and 28/48, H 8/48; quartet control 224 reproduced | exact (GF(2)) |
| D12 | In the weight-indexed right-multiplier family, no interacting octet gate meets degree ≤ 3; only plain transport does (16-slot: a 300-gate sample, no power) | `p7-octets`, `p7-h16-sample` | octets: 4 of 1,048,576 per Q8, all uniform | exhaustive (octets only) |
| D13 | Interacting degree-3 gates on larger blocks exist (Fredkin-type: 12 + 12 octet, 56 sixteen-slot), but none of the 2,912 candidates passes; they add conserved charges (U ≥ 6, P ≥ 32) because the exchange never crosses twisted-parity classes | `p7-fredkin` | 80/80 gates admissible; 0 pass | exhaustive per gate; exact U (octets), sampled bounds (H) |
| D14 | Species-crossing gates (onsite quartet gates along a², then a crossing shift and relabelling) cannot pass: for every (t, o) the minimum conserved uniform charge count over the 128 gates equals [2O : ⟨a², t·o⁻¹⟩] ≥ 2. 0 of 49,152 pass | `p8-crossing`, `p8-index` | index ∈ {2, 3, 6, 12}, equal to min U in 384/384 (t, o); P upper bound ≥ 8 (not exact) | exact algebra |
| D15 | Exhaustive octet search (loop 7; template: one octet gate, then relabelling by an open o): every degree-≤ 3, equivariant, count-preserving, injective gate on either straddling Q8 block whose lone carrier crosses (800 each, solver-proved complete) was screened; 0 of 30,240 pass. The 2,176 screens with no uniform linear charge but Q (U = 1) all keep exact P = 8 and no lone carrier drifts *(near-miss structure post hoc)* | `p9-octet-cpsat`, `p9-controls` | 1,080 interacting gates; Fredkin control 24/24; fast-vs-slow 2,452/2,452 | exhaustive (CP-SAT) + exact algebra |
| D16 | Exhaustive onsite-face search (loop 7; template: one K-block gate, then crossing shift t, then relabelling by o): 376 interacting K-block gates × 8 crossings × 48 onsite elements; 0 of 144,384 pass, min U = 2. Every gate keeps or swaps the two ⟨a²⟩-quartets of K, so U ≥ [2O : ⟨a², m·t·o⁻¹⟩] ≥ 2 (m ∈ {e, a}); the minimum U equals this bound for 384/384 (t, o) *(explanation post hoc)* | `p9-onsite-face-cpsat`, `p9-onsite-index`, `p9-controls` | loop-6 control 128/128; bound violations 0; [2O : ⟨a², x⟩] ≥ 2 for all 48 x | exhaustive (CP-SAT) + exact algebra |
| D17 | Exhaustive mixed-frame onsite search (loop 8; template: gate on every block c·J for the five order-8 subgroups J ≠ K not inside 2T, then each channel moves along its own frame to c·t, then relabelling by o; index-1 (t, o) only): 0 of 1,021,952 pass. C8 blocks: every gate keeps or swaps the C4 halves, min U = 2. Q8 blocks: min U = 1; all 207,360 S = 0 screens have exact P ∈ {4, 36} > U, 137,728 of them with a drifting lone carrier. At all 25,920 S = 0 keys, a GF(2) labelling of the block halves (from the gate's keep/swap subgroup and s) gives 4 conserved parity species of 96 (channel, parity) pairs, invariant under flipping all three parities, so P ≥ 4 > U; at the 25,728 P = 4 keys they span the conserved space *(post hoc; rests on keep/swap, exact over the enumeration but unproved)* | `p10-onsite-blocks`, `p10-species-labelling`, `p10-species` | K rows 40/40; positive controls; fast vs slow 1,278 keys 0 mismatches; S = 0 U recheck 25,920/0; oracle 200/200; exact P certified 25,920/25,920; refined-bound violations 0; species negative control rejected 25,920/25,920 | exhaustive (CP-SAT) + exact algebra |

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

- **RQ0 (retrofit).** 26/26 P0 claims (R1–R26) reproduce exactly; the RQ0 audit
  maps all 159 checkable statements in README and `docs/` (0 mismatches); `results_digest` reproduces across two runs (C1–C12).
- **RQ1 (load distribution).** No dispersal advantage at any density; no band
  significant after family-wise correction (C13, C14, `p1/analysis.md`).
- **RQ2 (momentum).** No translation-invariant linear momentum-like charge.
  One staggered vector charge exists on even L. The law decouples into 2
  (any L) or 8 (even L) non-interacting subsystems (C15–C18, C22,
  `p2/results.md`).
- **RQ3 (isotropy).** Not toward isotropy. P3 only tested ballistic flight
  (C19, C20, rescoped). In a collision-dominated background the law keeps the
  response measurably less cubic than free transport at every time tested
  (P3b's rule, C23, C25), but the response itself grows more anisotropic over
  time and the advantage shrinks tenfold by t = 28.
