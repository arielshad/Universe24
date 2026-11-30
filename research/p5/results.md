# P5 results — edge-gate family screen (loop 2)

> Evidence: `research/evidence/p5-screen/` (Stage A, 24,576 candidates),
> `p5-exact/` (exact parity dimensions for every candidate that could pass).
> Protocol: `preregistration.md`. **Awaiting research-manager review.**

## Answer to RQ5

**No fully coupled law exists in the shift-commuting quartet template.**
0 of 24,576 candidates (64 gates × 8 edge roots × 48 onsite elements) pass
Stage A. The positive control (current gate) reproduced the P4 screen for all
384 (h, o) exactly. All 64 gates are admissible (forward and inverse
polynomials of degree ≤ 3).

- **Parity invariants cannot be removed.** Only candidates with U = 1 and
  drifting carriers could pass (every candidate with M ≥ 1 has S ≥ 2). For
  all 1,504 of them the exact rational parity dimension is
  4 (1,472 candidates) or 36 (32 candidates), equal to the GF(p) upper bound in every case, so the minimum is exactly 4, never 1 (`p5-exact`).
- **The best achievable structure is the P4 one.** 1,472 candidates over 46
  gates reach U = 1 with drift and P = 4: two 2T sectors coupled, four
  parity subsystems of 12 channels per node on even lattices.
- **Momentum still only comes with spurious charges.** 8,448 candidates
  conserve a translation-invariant vector (M ≥ 1); every one has S ≥ 2.

## Mechanism: twisted parity

For the best candidates the four invariant classes have an explicit form.
Every carrier carries the label

λ = (x mod 2, y mod 2, z mod 2) ⊕ φ(channel)  (mod (1,1,1)),

for a fixed map φ from the 48 channels to Z₂³. A hop along axis a flips bit a
of the position parity, and the onsite relabelling flips φ by exactly the
same bit. λ never changes, so the four values of Z₂³/⟨(1,1,1)⟩ are four
conserved species that never meet in a quartet.

Why the template cannot break it: an edge quartet's two slots at an endpoint
are always g and g·h² = −g, which have the same direction. A gate can only
move a carrier between those slots or across the edge, never into a channel
with a different φ class. Under AGENTS.md (one update stage, degree ≤ 3, each
monomial on one face edge), a word cannot include slots from two different
edges, and two nonlinear stages cannot be composed within one update.

## Conjecture for PhD review (C-P5)

*Every law satisfying AGENTS.md rules 1–4 whose Boolean sector acts as a
conservative permutation of one-edge words conserves at least four
twisted-parity charges on even lattices.* This screen proves it for the
shift-commuting quartet template (exhaustively, exact). A general proof,
or a counterexample outside the template (for example a non-permutation
cubic law on a larger positive domain), is open.

## Predictions scored

- "At least one candidate passes A": wrong.
- "None also has M ≥ 1": vacuously right among passers (there are none).
  Over all candidates it is wrong: 8,448 have M ≥ 1, all with S ≥ 2.
