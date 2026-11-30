# Limitations and next steps

> Scope discipline: tangents found during P0–P3 are parked here, not pursued
> inside a phase. Status as of 2026-11-30.

## Gate status

| Gate | Evidence complete | Human sign-off |
| --- | --- | --- |
| G0 Retrofit | yes: 20/20 documented claims reproduced, ledger, methodology, literature, critique with all S1 closed | awaiting research manager |
| G1 Load distribution | yes | awaiting research manager |
| G2 Momentum account | yes | awaiting research manager |
| G3 Propagation | yes | awaiting research manager |

## S2 — should do next

1. **Repeat P1 on even lattices (L = 6, 8, 10).** P2 shows the odd-L seam is
   the only place the parity subsystems meet, so P1 should be measured with
   and without it.
2. **Second platform.** Reproduce every `results_digest` on macOS arm64 and
   in CI (Python 3.11 and 3.12). A CI job that runs `harness.py` verification
   on committed manifests would make this permanent.
3. **Alternative spreading metrics** (support, max load, Shannon entropy of
   Q) on the same P1 cases, pre-registered before computing them.
4. **Docs alignment.** Notes now point from README and `docs/` to C13/C14,
   C16/C18 and C22. Whether to drop the 13/16 table entirely is a human
   decision (AGENTS.md rule 9 asks to retain unfavourable comparisons).
5. **Long-time isotropy (P3c).** P3b shows a small isotropising effect over
   12 updates. Whether A4 → 0 needs longer windows on larger lattices with
   the response method, pre-registered with an equivalence margin.
6. **Confirm or drop "hinders at p = 1/4".** Fresh pre-registered seeds with
   a declared family-wise α (critique S1.2).
7. **Upper bounds at other L** for k ≥ 2 charges (critique S2.1), and P1 wrap
   and recurrence separation (S2.7), RQ0 completeness audit (S2.16), and
   positive controls for each test (S2.17).

## S3 — parked tangents

- **Lean formalisation** of gate reversibility, Q conservation and the 2T
  coset decoupling (T2.5). These are finite statements well suited to Lean.
- **Nonlinear charges.** Quadratic and two-node conserved quantities, with a
  stated search budget, as the next place to look for a momentum account.
- **A coupled-sector law.** An edge root or onsite turn outside 2T would
  couple all 48 channels. That is a new law (new ID, full `CONTRIBUTING.md`
  contract) and a research-manager decision.
- **Isotropy beyond rank 4** and the rank-4 moment tensor of the effective
  velocity set, following FRI87, with the caveat that 2O acts without
  reflections.
- **Board view** for the P3 scale series.
