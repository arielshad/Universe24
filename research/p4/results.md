# P4 results — coupled-law design screen (loop 1)

> Evidence: `research/evidence/p4-screen/` (Stage A, all 384 candidates),
> `p4-finalists/` (Stages B and C). Protocol: `preregistration.md`.
> **Awaiting research-manager review.** Candidates are proposals; the
> installed law is unchanged.

## Answer to RQ4

**No candidate in the (h, o) family is fully coupled.** Under the
pre-registered criterion (no spurious scalar charge *and* no parity
invariants), 0 of 384 pass. The positive control reproduced the current law
exactly (U = 2, M = 0, P = 8), and the template with (h, o) = current gives
the installed tensor's dynamics fingerprint.

Three structural results:

1. **The two-sector split can be removed.** 32 candidates (h and o both
   outside 2T, carrier turn s = h o⁻¹ still the 3-cycle) conserve only Q in
   the uniform family, exactly at k = 1 and by sampled bound for k = 2..6.
2. **A checkerboard split always remains in this family.** The minimum
   parity-invariant dimension over all 384 candidates is 4. For the 32 best
   candidates it is exactly 4, as four 0/1 slot classes of 96: on even
   lattices they are **4 non-interacting subsystems of 12 channels per node**,
   versus 8 × 6 for the current law. At even k the sampled bound is 8.
3. **Momentum only comes with spurious charges.** 48 candidates conserve a
   translation-invariant vector (M = 1). Every one also has 2 or 8 spurious
   scalar charges, and either straight-line carriers (velocity-set A4 = +2/5)
   or carriers that do not drift at all. This is the HPP lattice-gas pattern:
   momentum conservation with spurious invariants (TM90, FRI87).

| U (uniform charges) | M | Spurious S | Parity P | Count |
| --- | --- | --- | --- | --- |
| 1 | 0 | 0 | 4 | 32 (drifting) |
| 1 | 0 | 0 | 8 | 32 (no drift) |
| 2 | 0 | 1 | 8 | 64 (includes the current law) |
| 3–6 | 0 | 2–5 | 8–48 | 208 |
| 6 or 12 | 1 | 2 or 8 | 12–96 | 48 |

Source: `p4-screen/candidates.csv`.

## Predictions scored

- "At least one coupled candidate exists": wrong under the pre-registered
  criterion (parity invariants); right for the two-sector split alone.
- "None has M ≥ 1": wrong (48 do, all with spurious charges).

## Stages B and C — post hoc extension (deviation 1)

No candidate passed Stage A, so the pre-registered Stages B and C had nothing
to run on. As a labelled deviation they were run on the 32 best partial
candidates (U = 1, every channel drifting).

- **Stage B (contract):** 32/32 pass. Each tensor is 672 monomials, exactly
  2O-equivariant, degree ≤ 3 with strict one-edge support. Its Engine step
  equals the candidate oracle for 30 updates on 20 random states (L = 5, 6),
  rewinds exactly, conserves Q, and keeps a, b in {1, 2}.
- **Stage C, charges (8 candidates):** uniform bound 1 for every k = 1..6;
  sublattice bound 4 at odd k, 8 at even k.
- **Stage C, response (8 candidates, P3b protocol at p = 1/2, L = 32):**

| Candidate (h, o) | δ\|A4\| vs own free transport (95% CI) | A4 law | R_g law/free |
| --- | --- | --- | --- |
| (10, 13) | −0.0167 (−0.0183, −0.0151) | −0.172 | 0.677 |
| (10, 2) | −0.0163 (−0.0179, −0.0146) | −0.173 | 0.677 |
| (10, 25) | −0.0157 (−0.0165, −0.0150) | −0.173 | 0.678 |
| (10, 24), (10, 46) | −0.0154 | −0.173 | 0.678 |
| (10, 45), (10, 47), (10, 28) | −0.0149 to −0.0152 | −0.174 | 0.676–0.678 |
| *current law (P3b, same protocol)* | *−0.0087 (−0.0096, −0.0079)* | *−0.180* | *0.666* |

The coupled candidates isotropise the response about twice as much as the
current law over 12 updates, but stay strongly anisotropic.

## Best proposal from loop 1

Any of the 32 (h ∉ 2T, o ∉ 2T, s = 3-cycle) candidates, for example
(h, o) = (10, 13). Relative to the current law it keeps every contract
property, removes the two-sector split, halves the number of parity
subsystems and doubles the measured isotropisation. It does not conserve
momentum and still has 4 checkerboard subsystems on even lattices. Loop 2
(P5) asks whether a different edge gate removes those too.

## Loop 4 follow-up

On the P3c protocol (L = 64, t = 7..28, the same 16 seeds), candidate
(10, 13) behaves like the current law: its response grows more anisotropic
(+0.168) and converges to the body-diagonal value. It stays marginally less
anisotropic than the current law at every t, by 0.009 at t = 7 shrinking to
0.0015 at t = 28 (`research/evidence/p6-candidate-long/`, ledger D9). Coupling
the sectors does not change the long-time propagation geometry, which the
3-cycle turn s fixes.
