# P5 pre-registration — edge-gate family screen (loop 2)

> Committed before any P5 computation. **Awaiting research-manager signature.**
> Same contract as P4: candidates live in `research/` only and are proposals.

## Why

P4 (loop 1) showed that changing h and o alone can couple the two 2T sectors
(32 candidates conserve only Q), but every candidate keeps at least 4 parity
(checkerboard) invariants. The best split is 4 non-interacting subsystems of
12 channels per node on even lattices. In that family the edge gate was
fixed: hold three-occupied words, rotate all others. The remaining freedom is
the gate.

## Gate family

The template uses one slot-0 formula for every channel, read from the
channel's own rooted view of its quartet. That is only consistent if the gate
E commutes with the cyclic slot shift σ (w_j → w_{j+1}). Count-preserving,
σ-commuting permutations of the 16 words are fixed by choosing a σ-power on
each σ-orbit:

| Orbit | Words | Allowed actions | Choices |
| --- | --- | --- | --- |
| weight 1 | 1000, 0100, 0010, 0001 | σ or σ³ (a lone carrier must cross the edge) | 2 |
| weight 2, adjacent | 1100, 0110, 0011, 1001 | σ⁰, σ¹, σ², σ³ | 4 |
| weight 2, opposite | 1010, 0101 | σ⁰ or σ¹ | 2 |
| weight 3 | 1110, 0111, 1011, 1101 | σ⁰, σ¹, σ², σ³ | 4 |
| weight 0, 4 | 0000, 1111 | fixed | 1 |

64 gates. The current gate is (σ, σ, σ, σ⁰). A gate is admissible only if
the multilinear polynomials of E₀ and of (E⁻¹)₀ both have degree ≤ 3
(AGENTS.md rule 4); this is checked exactly.

Candidates: 64 gates × 8 edge roots h × 48 onsite o = 24,576.

## Measurements (Stage A, exact, as in P4)

U, M, S = U − 1 − 3M, P (sublattice upper bound over GF(2³¹−1)), drift (lone
carrier relabels with s = h^a o⁻¹, where a = 1 for σ and 3 for σ³), and the
velocity-set A4.

**Pass A** ⇔ admissible degree, S = 0, P = U, every channel drifts.

## Stage B and C

Exactly as in P4, on candidates passing A. Stage C runs on at most 8, chosen
by smallest |velocity-set A4|, then by label.

## Decision rules

- RQ5 "a fully coupled law exists in the σ-commuting template" iff at least
  one candidate passes A and B, and its sampled k ≤ 6 bounds show no extra
  charge (uniform and sublattice).
- "Fully coupled and momentum-conserving" iff such a candidate also has M ≥ 1.

## Prediction (orchestrator, scored afterwards)

Parity invariants are removable by gates that let a carrier stay at its
endpoint (σ² on some orbit), so at least one candidate passes A. None also
has M ≥ 1.

## Positive control

The current gate must reproduce the P4 screen exactly for all 384 (h, o)
(same U, M, P per candidate).
