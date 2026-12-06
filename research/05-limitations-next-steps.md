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
| 6 | Can onsite scattering across orientations couple the law? | No, by construction: min U equals [2O : ⟨a², t·o⁻¹⟩] ≥ 2 for every (t, o); 0/49,152 | D14 |
| 5 | Can gates on larger face-edge blocks (8 or 16 slots) break the species? | Not in the two families searched (0 of ~3,100 candidates). Interacting degree-3 gates exist (Fredkin-type) but never cross twisted-parity classes | D11–D13 |
| 7 | Exhaustive solver searches: any degree-≤ 3 octet gate, or onsite face gate? | No: 0 of 174,624, with solver-proved complete gate lists. Octets reach U = 1 only with non-drifting carriers and P = 8; onsite-face gates obey the loop-6 index bound (U ≥ 2) | D15, D16 |
| 8 | Exhaustive: any mixed-frame onsite block gate (order-8 J other than K)? | No: 0 of 1,021,952. C8: U ≥ 2 (keep/swap). Q8: U = 1 with drift at 137,728 screens, but P = 4 parity species (or 36) survive | D17 |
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

- **Lean formalisation** (T2.5): **checked** with Lean 4.15.0 (owner approved
  the install, 2026-12-06). 114 kernel-checked theorems, none depending on any
  axiom: the edge gate is a bijection that conserves occupation and holds
  three-occupied words; the 2O table is a group; 2T is an index-2 subgroup
  preserved by the edge root and onsite element; for every x, ⟨a², x⟩ is a
  proper subgroup (the group fact behind D14 and D16). Evidence
  `lean-build`. Open: formalise the update rule, so that C16 and "U ≥ index"
  become Lean theorems rather than paper arguments.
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

## After loop 7 — open next steps

1. **The obstacle is the twisted-parity species (D10).** An index argument
   explains the onsite failures (D14, D16): if a family's occupation moves
   only within cosets of a proper subgroup, each coset keeps its count. Use
   it as a necessary pre-screen, with a mandatory a-priori index section in
   every pre-registration (L6.5, L7.8). It is not sufficient: D15 reaches
   index 1 (U = 1) and still fails on drift and P = 8.
2. **Unsearched under rule 4:** the 16-slot face-edge block H exhaustively
   (only sampled: D12, D13); two-stage updates combining an edge gate with a
   nontrivial face gate; onsite blocks that mix channels of different frames
   (subgroups of 2O other than K); edge blocks J that are not subgroups of H.
   Each needs a new pre-registration (loop 8).
3. **Prove "keep or swap"** for K-equivariant, count-preserving, bijective
   gates with forward **and inverse** degree ≤ 3 (inverse degree is needed:
   192 forward-degree-≤ 3 gates break it, all with inverse degree 5), and
   Conjecture C-P5 (PhD).
4. **Solver:** `ortools` is installed and in the environment setup script
   (unpinned; the version used is recorded in `p9-controls`); faster exact
   backends (python-flint) were refused by the session's permission policy.

## After loop 8 — open next steps

1. **Two a-priori obstructions, both resting on keep/swap.** The coset index
   (D14, D16, C8 in D17) forces U ≥ 2; the parity-species labelling (D17,
   critique L8.2) forces P ≥ 4 wherever the GF(2) system g(half(c·s)) =
   g(src(c)) + e(c) mod ⟨111⟩ is solvable. Every new pre-registration needs
   both as mandatory a-priori sections, computed for every (J, N, s) and
   every subgroup W of Z₂³, not only ⟨111⟩. A family can pass only where both
   fail. The number of parities a single step flips is not the issue.
2. **Still unsearched under rule 4:** the 16-slot face-edge block H
   exhaustively; two-stage edge-plus-face updates; crossings other than a
   pure shift; onsite blocks of other orders; edge blocks J outside H; and
   index ≥ 2 pairs of the loop-8 blocks (no fully coupled law possible
   there, but U = 4, M = 1 candidates are unscreened).
3. **Describe the 32 remaining charges at the P = 36 keys** (192 keys). The
   P = 4 keys are fully explained (D17).
4. **Prove "keep or swap"** for J-equivariant gates with forward and inverse
   degree ≤ 3, for K, C8 and Q8 (exact over every loop-7 and loop-8 gate).
   Priority raised: both a-priori obstructions depend on it.
5. **Template fixes for the next screen (L8.4–L8.6):** stratify the oracle
   sample (S = 0 drifting, non-drifting, high P) and rebuild the gate inside
   the oracle from the hex list; raise RuntimeError, not SystemExit, in
   workers and delete evidence on any failure after it is created; record the
   ortools version in the evidence.
