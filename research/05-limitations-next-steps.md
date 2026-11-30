# Limitations and next steps

> Scope discipline: tangents found during P0–P3 are parked here, not pursued
> inside a phase. Status as of 2026-11-30.

## Gate status

| Gate | Evidence complete | Human sign-off |
| --- | --- | --- |
| G0 Retrofit | yes: 20/20 documented claims reproduced, ledger, methodology, literature, critique | awaiting research manager |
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
4. **Docs alignment.** README and `docs/` still present the 13/16 sample as
   the headline sparse result; the ledger marks it unrepresentative. A
   human should decide the wording change.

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
