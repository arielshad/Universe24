# Handoff — Universe24 research programme

**Date:** 2026-11-30 · **Branch:** `ccr-be3db4fa-sirm3v` · **Law:**
`universe24/capacity-scatter48`, tensor SHA256 `4dc70b58…b711`

All four phases ran end to end in one session, driven by the orchestrator
agent. **No gate is signed.** Every result below waits for the research
manager (G0–G3) and the PhD reviews named in each document.

## Completed

| Phase | Result | Evidence |
| --- | --- | --- |
| P0 Retrofit | 20/20 quantitative claims in README and `docs/` reproduce exactly; digest reproduces across reruns; literature matrix (21 verified sources); methodology; ledger C1–C21; superseded claims X1–X6 | `evidence/p0-reproduction/` |
| P1 Load distribution | No dispersal advantage over free transport at any density on 1,600 held-out cases; hinders at p = 1/4 (176/400). The documented 13/16 sample is unrepresentative (post hoc) | `evidence/p1-sweep/`, `p1/analysis.md` |
| P2 Momentum | No linear charge with a vector component (exact, k = 1..6). The law is 2 non-interacting 24-channel sectors (cosets of 2T) on any L, and 8 subsystems on even L | `evidence/p2-charges/`, `p2-exact/`, `p2-structure/`, `p2/results.md` |
| P3 Isotropy | The cloud is no more isotropic than free transport, and its cubic anisotropy does not shrink with L (15 → 63) | `evidence/p3-scale/`, `p3/results.md` |
| Critique | Independent critic review and closure of its S1 threats | `04-critique.md` |

## Waiting on people

| Item | Who | Entry point |
| --- | --- | --- |
| Sign G0–G3, or send back | Research manager | `03-results.md`, `05-limitations-next-steps.md` |
| Review the P2 derivation and the decoupling result | PhD 3 | `p2/formulation.md`, `p2/results.md` |
| Review the P1 analysis and the 13/16 finding before changing README wording | PhD 2 | `p1/analysis.md` |
| Re-check literature entries extracted from abstracts only (HT91, KAR18) | Student A | `01-literature-matrix.md` |
| Decide whether a coupled-sector law (edge root or turn outside 2T) is worth proposing | Research manager | `p2/results.md` → Consequences |

## Remaining work

| Item | Type | Blocker | Est. time | Entry point |
| --- | --- | --- | --- | --- |
| P1 on even L (6, 8, 10) | S2 | none | 15 min compute | `experiments/p1_sweep.py` (`LS`) after a new pre-registration |
| Second platform (macOS arm64) digest check | S2 | needs a Mac | 30 min | commands below |
| CI job verifying committed manifests | S2 | maintainer approval for CI change | 1 h | `.github/workflows/ci.yml` |
| Lean formalisation (T2.5) | S3 | Lean toolchain | days | `p2/results.md` items 1 and 3 |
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
python research/experiments/harness.py           # verify every manifest
```

Each run must reproduce the `results_digest` in its committed
`manifest.json`. Only `env.json` and `runtime.json` may differ.

## Environment

Python 3.11+ (evidence produced with the version in each `env.json`),
numpy, sympy, Linux x86-64, 4 vCPU, 16 GB. The experiments import the
checked-out source, not an installed copy.
