# Limitations and next steps

> Scope discipline: tangents found during P0–P3 are parked here, not pursued
> inside a phase. Status as of 2026-11-30.

## Gate status

| Gate | Evidence complete | Human sign-off |
| --- | --- | --- |
| G0 Retrofit | yes: 26/26 P0 claims reproduced, RQ0 audit (159 statements, 0 mismatches), ledger, methodology, literature, critique with all S1 closed | **approved by owner 2026-11-30** (`approvals.md`) |
| G1 Load distribution | yes | **approved by owner 2026-11-30** (`approvals.md`) |
| G2 Momentum account | yes | **approved by owner 2026-11-30** (`approvals.md`) |
| G3 Propagation | yes | **approved by owner 2026-11-30** (`approvals.md`) |

## Loop log (design → run → critique → record)

| Loop | Question | Outcome | Ledger |
| --- | --- | --- | --- |
| 1 (P4) | Can a different edge root / onsite element couple the law? | No: the best candidates conserve no coset count but are still 8 non-interacting species; momentum only with spurious charges | D1–D5, D10 |
| 2 (P5) | Can a different edge gate remove the parity subsystems? | No: 0/24,576, exact. Twisted-parity certificate for the best candidates; conjecture C-P5; next family to test: face-edge gates on up to 16 slots | D6–D8, D10 |
| 3 | Close the S2 backlog | P1b: no effect on even L; P3c: response grows more anisotropic, law's advantage shrinks tenfold; bounds L-independent; 17/17 controls incl. planted effects; RQ0 audit 159 statements, 0 mismatches; P0 now 26 claims; CI verifies evidence | C24, C25, C15 |
| 5 | Can gates on larger face-edge blocks (8 or 16 slots) break the species? | Certificates leave room for some turns, but no interacting gate in the natural family meets degree ≤ 3. General search needs an ILP/SAT solver (install refused by session policy) | D11, D12 |
| 4 | Is the coupled candidates' isotropy advantage also transient? | Yes: same convergence to body-diagonal; only a marginal, shrinking advantage over the current law | D9 |

## S2 — status

| Item | Status |
| --- | --- |
| P1 on even L | done (P1b) |
| Confirm or drop "hinders at p = 1/4" | not confirmed on even L (C24); odd-L rerun optional |
| Long-time isotropy | done: transient (C25) |
| Upper bounds at other L (S2.1) | done: L-independent |
| Positive controls (S2.17) | done: 14/14 |
| RQ0 completeness (S2.16) | done: `p0/rq0-audit.md`, R21–R26 added |
| CI manifest verification | done and **approved** |
| Second platform (macOS arm64) | **blocked: needs a Mac** |
| Alternative spreading metrics | open (low priority after C13/C24) |
| P1 wrap and recurrence separation (S2.7) | partly addressed by even-L P1b; open |
| Docs alignment (13/16 table) | **human decision** |
| Research-manager waiver for candidate laws in `research/experiments/candidates.py` | **approved**; AGENTS.md rule 11 amended |
| Planted-effect controls (L3.4) | done: 17/17 |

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

## Loop 5 (run; see `loop5/results.md`)

**Face-edge gates on up to 16 slots.** The only remaining family that stays
inside AGENTS.md rules 1–4 and could break the twisted parity: a gate acting
on all 8 channels of a face at each endpoint of an edge, which can move a
carrier into a channel with a different φ. The search space is far larger
than P5 (count-preserving permutations of 2¹⁶ words with degree ≤ 3), so it
needs a design decision on which symmetric sub-family to screen. This is the
natural next research question, and it belongs to the research manager and a
PhD, together with conjecture C-P5.

## After loop 5 — what remains is a decision, not a computation

1. **Exact search over all degree-≤3 octet gates** with an integer-programming
   or SAT solver. Blocked: installing a solver (and Lean) was refused by the
   session's permission policy. Owner action: allow `pip install` of a solver
   (for example PuLP/CBC or python-sat) or pre-install it in the environment.
2. **Change the contract.** If no admissible gate exists, a fully coupled law
   needs AGENTS.md to allow degree > 3 for face-edge gates or two stages per
   update. That redefines "the one law" and is the owner's decision.
3. **Conjecture C-P5** for a PhD: prove that rules 1–4 force decoupled species.
