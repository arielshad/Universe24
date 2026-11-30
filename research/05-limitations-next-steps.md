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

## Loop log (design → run → critique → record)

| Loop | Question | Outcome | Ledger |
| --- | --- | --- | --- |
| 1 (P4) | Can a different edge root / onsite element couple the law? | Two-sector split removable (32 candidates); 4 parity subsystems remain; momentum only with spurious charges | D1–D5 |
| 2 (P5) | Can a different edge gate remove the parity subsystems? | No: 0/24,576, exact. Twisted-parity mechanism; conjecture C-P5 | D6–D8 |
| 3 | Close the S2 backlog | P1b drops "hinders at p = 1/4"; P3c shows isotropy effect is transient; bounds L-independent; 14/14 positive controls; RQ0 audit 159 statements, 0 mismatches; P0 now 26 claims; CI verifies evidence | C24, C25, C15 |
| 4 | Is the coupled candidates' isotropy advantage also transient? | Yes: same convergence to body-diagonal; only a marginal, shrinking advantage over the current law | D9 |

## S2 — status

| Item | Status |
| --- | --- |
| P1 on even L | done (P1b) |
| Confirm or drop "hinders at p = 1/4" | done: dropped (C24) |
| Long-time isotropy | done: transient (C25) |
| Upper bounds at other L (S2.1) | done: L-independent |
| Positive controls (S2.17) | done: 14/14 |
| RQ0 completeness (S2.16) | done: `p0/rq0-audit.md`, R21–R26 added |
| CI manifest verification | done on the branch; **needs maintainer review** of `.github/workflows/ci.yml` |
| Second platform (macOS arm64) | **blocked: needs a Mac** |
| Alternative spreading metrics | open (low priority after C13/C24) |
| P1 wrap and recurrence separation (S2.7) | partly addressed by even-L P1b; open |
| Docs alignment (13/16 table) | **human decision** |

## S3 — parked tangents

- **Lean formalisation** of gate reversibility, Q conservation and the 2T
  coset decoupling (T2.5). **Blocked:** installing the Lean toolchain from its
  downloaded installer was refused by the session's permission policy; needs
  the owner's permission or a pre-installed toolchain.
- **Conjecture C-P5 (theory, PhD).** Prove or refute that every law under
  AGENTS.md rules 1–4 that permutes one-edge words keeps ≥ 4 twisted-parity
  charges on even lattices (`p5/results.md`).
- **Beyond the quartet template.** Any fully coupled law needs a new
  architecture (for example a non-permutation cubic law on a larger positive
  domain, or relaxing the one-stage rule). That changes AGENTS.md and is a
  research-manager decision.
- **Nonlinear charges.** Quadratic and two-node conserved quantities, with a
  stated search budget, as the next place to look for a momentum account.
- **A coupled-sector law.** An edge root or onsite turn outside 2T would
  couple all 48 channels. That is a new law (new ID, full `CONTRIBUTING.md`
  contract) and a research-manager decision.
- **Isotropy beyond rank 4** and the rank-4 moment tensor of the effective
  velocity set, following FRI87, with the caveat that 2O acts without
  reflections.
- **Board view** for the P3 scale series.
