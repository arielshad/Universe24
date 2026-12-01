# Methodology

> T0.4. Every design decision of the law and of the research harness, with
> the constraint that drives it and the file/line or test that enforces it.
> Validity threats are ranked S1 (must fix before a claim), S2 (should fix),
> S3 (nice to have). Drafted by the orchestrator agent; **awaiting PhD 1 review.**

## 1. The law under test

| Decision | Why | Enforced at |
| --- | --- | --- |
| Rule3 update `ell,r'=divmod(2u+r,6); a'=b; b'=ell-a` on every channel | AGENTS.md rule 1: one arithmetic law everywhere | `universe24/core/engine.py:5` (docstring), `engine.py:361` (`step`), `engine.py:383` (`inverse_step`); `tests/test_fixed_divisor_contract.py`, `tests/test_core.py:163` |
| Synchronous update from one old snapshot | Rule 2: no hidden ordering | `engine.py:361`; `tests/test_system_bundle.py:104` |
| Exactly 48 channels, 144 integers per node | Rule 3: counted state budget | `core/symmetry.py:25`, `symmetry.py:49`; `tests/test_exact_48_channels.py:34`, `:39` |
| Integer coefficients, degree ≤ 3, target plus one face edge | Rule 4: locality | `core/tensor.py:170`, `tensor.py:212` (`strict_support`); `system/bundle.py:132`; `tests/test_system_bundle.py:87` |
| 672-monomial capacity-scatter tensor | One built-in law | `universe24/model.py:105` (`coupling_tensor`); `tests/test_model_contract.py` (`test_fixed_cubic_tensor_scalar_oracle_and_all_48_covariances`) |
| Exact 2O covariance for all 48 group elements | Rule 7 | `core/symmetry.py:41` (`require_equivariant`), called at `model.py:118`; `tests/test_2o_contract.py:62`, `:69`, `:132` |
| Positive Boolean sector b = 1 + z, carries 1..5 | Proved forward/inverse domain | `model.py:122` (`prepare_occupation`); `tests/test_model_contract.py` (`test_input_contract_rejects_inexact_incomplete_preparations`) |
| Immutable schema-3 bundles bound by hashes | Rule 6 | `system/bundle.py:131`; `tests/test_system_bundle.py:149`, `:172` |

## 2. Research harness decisions

| Decision | Why | Where |
| --- | --- | --- |
| Experiments import the checked-out source, never an installed copy | An installed package can lag the tree; the first P0 run picked it up by accident | `research/experiments/harness.py:35`, `common.py:15`; `env.json` field `universe24_source` |
| The authoritative Engine is used for every evolution | The Engine is fast enough (≈0.01 s/update at L = 9, 2.3 s at L = 63), so no faster oracle is needed, which removes an oracle-equivalence threat | `common.py` (`engine`, `run_pair`) |
| The free-transport control is imported from the contract tests | Exactly one definition of the control | `common.py:22` → `tests/test_model_contract.py:78` |
| Every P1 law run is rewound to its sealed seed and checked for exact equality | Reversibility is checked inside experiments, not only in unit tests (P2/P3 rely on the unit tests and P0 for rewind) | `common.py` (`run_pair`) |
| Total occupation is asserted at every update in P1 and P3b, at 3 marks in P3 | A conservation failure aborts the run | `common.py` (`run_pair`), `p3b_response.py`, `p3_scale.py` |
| Evidence = small CSV/JSON + SHA256 manifest; full traces stay in `runs/` | AGENTS.md rule 10 forbids committed run archives | `harness.py` (`MAX_COMMITTED_BYTES`, `finalize`) |
| `results_digest` excludes only machine-dependent files (`env.json`, `runtime.json`) | Exact arithmetic makes every other byte reproducible | `harness.py:37` |
| `env.json` records SHA256 of every experiment script, the control and `model.py`, and git state of `universe24/` and `research/experiments/` | Binds data to the code that produced it (critique S1.4) | `harness.py` (`code_hashes`) |
| The verifier recomputes `results_digest` and flags unlisted files | Integrity and reproducibility checks are separate (critique S2.11) | `harness.py` (`verify`) |
| Falsifiability conditions and protocols committed before data | Prevents post hoc window or sample selection (the 13/16 issue) | commit `0310e63` precedes every P1–P3 evidence commit |
| Wilson score intervals for fractions | Correct coverage near 0 and 1 and at moderate n | `p1_sweep.py` (`wilson`) |
| Exact rational / modular-prime linear algebra for charges | No floating point in any conservation claim | `p2_charges.py` (`rank_mod_p`), `p2_exact.py` (`nullspace_qq`) |
| Rank-4 anisotropy as the isotropy statistic | Rank-2 tensors are isotropic for any cube-symmetric ensemble, so rank 2 tests nothing (FRI87) | `research/p3/observables.md`, `p3_scale.py` (`moments`) |

## 3. Validity threats

### S1 — must fix before a claim

- **S1.1 Source drift.** Experiments silently ran against an installed copy.
  Closed: the harness pins the repo root and records `universe24_source`.
- **S1.2 Post hoc selection.** The 13/16 and 5/16 comparisons fix neither
  sample size nor window in advance. Closed for P1 by pre-registration and a
  held-out split; the old samples stay in the ledger as reproduced facts, not
  as evidence of a tendency.
- **S1.3 Sampled-rank overreach.** A sampled null space larger than span{Q}
  is only an upper bound. Closed: `p2_exact.py` gives an exact lower bound and
  the two agree in every family.

Critique S1.1–S1.4 (`04-critique.md`) are closed; see its closure log.

### S2 — should fix

- **S2.1 Concentration metric choice.** S2 = Σ Q² is one of many spreading
  measures; others (support, entropy, max load) could disagree.
- **S2.2 Lattice sizes.** P1 uses L = 7, 9 only; wrap-around starts within
  4 updates of the 30-update window.
- **S2.3 Odd L in all comparisons.** P2 shows that subsystems couple only at
  the seam on odd L, so P1 results on L = 7, 9 depend on seam crossings. They
  should be repeated on even L.
- **S2.4 Single platform.** All evidence comes from one Linux x86-64
  container; the digest should be reproduced on a second platform (macOS
  arm64) and both Python versions in CI.
- **S2.5 Seeds per size in P3.** 8 seeds per L give standard errors but no
  formal test; the decision rule compares means. P3b uses paired t-intervals.
- **S2.6 Control imported from the test package** (`common.py:22`). One
  definition is kept on purpose; the test file is hashed in `env.json` so a
  change to it is visible. It is not part of the installed distribution, so
  experiments must run from a checkout.

### S3 — nice to have

- **S3.1 Lean formalisation** of gate reversibility, Q conservation and the
  2T coset decoupling (T2.5).
- **S3.2 Quadratic or two-node charges** beyond the linear family.
- **S3.3 A board view** for the P3 scale series.
