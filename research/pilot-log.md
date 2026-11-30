# Pilot log (critique S2.10)

Every run executed before the pre-registration commit `0310e63`
(2026-11-30), and what was seen. Nothing listed here measured a P1–P3
outcome statistic.

| Run | Purpose | What was seen |
| --- | --- | --- |
| `python -m unittest discover` (156 tests) | Baseline health | All pass, 74 s |
| Engine timing at L = 5, 7, 9 (one random field each) | Feasibility | Step times only |
| `common.run_pair` on dense seed 9200 | Helper smoke test against `tests/test_model_contract.py` | Integrated difference +392, the sign already asserted by that test |
| `p0_reproduce.py` (twice; first run used the installed package by accident) | P0 reproduction | The 20 documented claims and the P0 digest |
| Engine timing at L = 15, 31, 63 (one random field each, 1 update) | P3 budget, quoted in `p3/observables.md` | Prepare and step times only; no anisotropy computed |

After `0310e63`: `p1_sweep.py --dev` (development seeds, pipeline check;
the printed band counts were seen before the confirmatory run, which used
disjoint seeds), `p3_scale.py --sizes 7 9` (smoke test; output overwritten
by the confirmatory run). Both are disclosed in their evidence or here.
