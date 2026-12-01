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
- **The best achievable structure is the P4 one.** All 1,504 possible
  passers use 32 (h, o) pairs, and every one of those pairs is 8
  non-interacting species of 6 channels per node for every gate (D10).
- **Momentum still only comes with spurious charges.** 8,448 candidates
  conserve a translation-invariant vector (M ≥ 1); every one has S ≥ 2.

## Mechanism: twisted parity (certificate in `p5-species`)

For 224 of the 384 (h, o) there is a map φ from the 48 channels to Z₂³ and a
constant v such that λ = (x mod 2) + φ(channel) is the same for all four slots
of every quartet and shifts by v under the onsite relabelling. This is an
exact GF(2) certificate, independent of the gate, since every P5 gate only
permutes slots inside a quartet. The 8 values of λ + t·v are then 8 species
that never meet. All 32 (h, o) behind the possible passers have such a
certificate with v = (1,1,1), so their species swap labels pairwise each
update; this is why P is 4 at odd k and 8 at even k. The certificate was
checked on the oracle with three different gates. The current law is *not*
of this form; its 8 classes (P2) arise differently.

Scope: this explains the best candidates. It is not a proof that the
template as a whole cannot do better; that statement rests on the exhaustive
screen (D6), not on this argument (critique L2.3).

## Conjecture for PhD review (C-P5)

*Every law satisfying AGENTS.md rules 1–4 whose Boolean sector acts as a
conservative permutation of one-edge words conserves at least four
twisted-parity charges on even lattices.* This screen proves it for the
shift-commuting quartet template (exhaustively, exact). A general proof,
or a counterexample outside the template (for example a non-permutation
cubic law on a larger positive domain), is open. The most direct untested
family is **face-edge gates on more than four slots**: one face edge carries
8 channels per endpoint, so a gate on up to 16 slots stays within the
one-edge support rule and could pair channels with different φ.

## Predictions scored

- "At least one candidate passes A": wrong.
- "None also has M ≥ 1": vacuously right among passers (there are none).
  Over all candidates it is wrong: 8,448 have M ≥ 1, all with S ≥ 2.
