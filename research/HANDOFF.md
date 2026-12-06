# Handoff — Universe24 research programme

**Date:** 2026-11-30 · **Branch:** `ccr-be3db4fa-sirm3v` · **Law:**
`universe24/capacity-scatter48`, tensor SHA256 `4dc70b58…b711`

All four phases ran end to end in one session, driven by the orchestrator
agent. **Gates G0–G3 and loops 1–4 were approved by the project owner on
2026-11-30** (`approvals.md`). PhD reviews named in each document remain
welcome; later loops need their own sign-off.

## Completed

| Phase | Result | Evidence |
| --- | --- | --- |
| P0 Retrofit | 26/26 P0 claims reproduce exactly; RQ0 audit of 159 statements, 0 mismatches; literature matrix (21 verified sources); methodology; ledger C1–C25, D1–D10; superseded claims X1–X6 | `evidence/p0-reproduction/` |
| P1 Load distribution | No dispersal advantage over free transport at any density (1,600 held-out cases); no band significant after Holm correction. The documented 13/16 sample is unrepresentative of its own protocol (post hoc) | `evidence/p1-sweep/`, `p1-effects/`, `p1/analysis.md` |
| P2 Momentum | No translation-invariant linear vector charge (exact). One staggered vector charge on even L. The law is 2 non-interacting 24-channel sectors (cosets of 2T) on any L, and 8 subsystems on even L | `evidence/p2-*`, `p2/results.md` |
| P3 Isotropy | P3 (ball into vacuum) measured only ballistic flight. P3b (collision-dominated): the law makes the response measurably less cubic than free transport in 4/4 cells, by a small amount over 12 updates | `evidence/p3-scale/`, `p3b-response/`, `p3/results.md` |
| Loops 1–4 | Coupled-law design screens (P4: 384 laws; P5: 24,576 laws) find no law without decoupled species; the best are still 8 non-interacting 6-channel species. P1b, P3c, other-L bounds, controls, RQ0 audit, CI check. The isotropy advantage of both the current law and the best candidate is transient | `p4/`, `p5/`, `loop3/`, `loop4/`, ledger D1–D10, C24, C25 |
| Loop 5 | Larger face-edge gates (8 and 16 slots): certificates leave room for some onsite turns; interacting degree-3 gates exist (Fredkin-type) but none of ~3,100 candidates breaks the species. Next: species-crossing gates | `loop5/`, ledger D11–D13 |
| Loop 6 | Species-crossing onsite quartet gates: 0 of 49,152; min U equals the group index [2O : ⟨a², t·o⁻¹⟩] ≥ 2, so passing was impossible by construction | `loop6/`, ledger D14 |
| Loop 7 | Exhaustive CP-SAT searches (complete gate lists): octets 0 of 30,240, onsite face 0 of 144,384. Onsite-face failure is the loop-6 index bound again (every gate keeps or swaps the two a²-quartets) | `loop7/`, ledger D15–D16 |
| Loop 8 | Mixed-frame onsite blocks (all order-8 subgroups but K and the Q8 in 2T), exhaustive: 0 of 1,021,952. C8 fails on U ≥ 2 (keep/swap); Q8 reaches U = 1 with drift and fails only on P: four parity species, forced by keep/swap at every U = 1 key (post hoc). Critique `04f`: 0 S1 | `loop8/`, ledger D17 |
| Critiques | Three independent critic passes (P0–P3; loops 1–3). All 8 S1 threats closed; S2 closed or recorded | `04-critique.md`, `04b-critique-loops.md` (closure logs at the end) |

## Reproduction log (critique S1.4)

Each directory was regenerated from a clean committed tree with code hashes in
`env.json`. "Same digest" means bit-for-bit identical results.

| Evidence | First digest | Rerun from clean tree |
| --- | --- | --- |
| `p0-reproduction` | `f5956928…` | same digest; code hashes recorded |
| `p1-dev` | `40250f39…` | same digest; no code hashes (pre-S1.4); not rerun (development seeds); reproduced by the critic |
| `p1-sweep` | `7c991f01…` | same digest; code hashes recorded |
| `p1-effects` | `78a28a57…` | same digest; code hashes recorded; first run had an uncommitted script; rerun from clean tree |
| `p2-charges` | `f8babece…` | same digest; code hashes recorded |
| `p2-exact` | `6b672718…` | same digest; code hashes recorded |
| `p2-structure` | `cada753b…` | same digest; code hashes recorded |
| `p2-representation` | `817ac7af…` | same digest; code hashes recorded; first run had an uncommitted script; rerun from clean tree |
| `p3-scale` | `c1767275…` | same digest; code hashes recorded |
| `p3b-response` | `ab58382a…` | same digest; code hashes recorded; first run was from the clean tree |

## Waiting on people

| Item | Who | Entry point |
| --- | --- | --- |
| Sign G0–G3, or send back | Research manager | `03-results.md`, `05-limitations-next-steps.md` |
| Review the P2 derivation and the decoupling result | PhD 3 | `p2/formulation.md`, `p2/results.md` |
| Review the P1 analysis and the 13/16 finding before changing README wording | PhD 2 | `p1/analysis.md` |
| Re-check literature entries extracted from abstracts only (HT91, KAR18) | Student A | `01-literature-matrix.md` |
| Waive or amend AGENTS.md rule 11 for candidate-law screens in `research/` | Research manager | `05-limitations-next-steps.md` |
| Conjecture C-P5 and the species-crossing gate design | PhD | `loop5/results.md`, `05-limitations-next-steps.md` |
| Sign loops 5–8 (candidate-law screens), or send back | Owner | `loop5/`, `loop6/`, `loop7/results.md`, `loop8/results.md` |
| Approve the CI step that verifies evidence | Maintainer | `.github/workflows/ci.yml` |
| Allow installing a Lean toolchain (blocked by the session's permission policy) | Owner | `05-limitations-next-steps.md` S3 |

## Remaining work

| Item | Type | Blocker | Est. time | Entry point |
| --- | --- | --- | --- | --- |
| P1 on even L (6, 8, 10) | S2 | none | 15 min compute | `experiments/p1_sweep.py` (`LS`) after a new pre-registration |
| Long-time isotropy (P3c) | S2 | none | hours of compute | `experiments/p3b_response.py` with longer T, new pre-registration |
| Confirm or drop "hinders at p = 1/4" | S2 | none | 15 min | fresh seeds, declared family-wise α |
| Second platform (macOS arm64) digest check | S2 | needs a Mac | 30 min | commands below |
| CI job verifying committed manifests | S2 | maintainer approval for CI change | 1 h | `.github/workflows/ci.yml` |
| Lean formalisation (T2.5) | S3 | Lean toolchain install (refused by permission policy) | `lake build` minutes once installed | `research/lean/README.md` |
| Loop 9: a family where both the coset index and the parity-species labelling fail (D17), e.g. H16 or two-stage updates | research | pre-registration with both a-priori sections | days | `05-limitations-next-steps.md` |
| Nonlinear charge search | S3 | design of budget | days | `p2/formulation.md` |
| P3 plots and board (T3.3) | S3 | none | 1 h | `evidence/p3-scale/series.csv` |
| Paper draft from the ledger (T4.1) | P4 | gate sign-off | weeks | `03-results.md` |

## Reproduction commands

From a clean clone, at the repository root:

```bash
python -m pip install -e .            # numpy, sympy
python research/experiments/p0_reproduce.py      # ~10 s
python research/experiments/p1_sweep.py          # ~3 min on 4 cores
python research/experiments/p2_charges.py        # ~2 min
python research/experiments/p2_exact.py          # ~5 min
python research/experiments/p2_structure.py      # ~3 min
python research/experiments/p3_scale.py          # ~15 min (L = 63 dominates)
python research/experiments/p1_effects.py        # seconds (post hoc, reads p1-sweep)
python research/experiments/p2_representation.py # ~3 min
python research/experiments/p3b_response.py      # ~30-60 min
python research/experiments/harness.py           # verify every manifest
```

Each run must reproduce the `results_digest` in its committed
`manifest.json`. Only `env.json` and `runtime.json` may differ.

## Environment

Python 3.11+ (evidence produced with the version in each `env.json`),
numpy, sympy, Linux x86-64, 4 vCPU, 16 GB. The experiments import the
checked-out source, not an installed copy.
