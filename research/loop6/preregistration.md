# Loop 6 pre-registration — species-crossing gates

> Owner approval: "run loop 6" (2026-12-01, session chat). Committed before
> any loop-6 computation. Candidate laws only; nothing installed.

## Why

Loops 1, 2 and 5 found no law without decoupled twisted-parity species. In
every searched family, carriers only moved between slots with the same
twisted parity (g and −g at an endpoint). Loop 6 builds gates that move
carriers between slots of *different* orientation at the same endpoint.

## Gate family

On a face edge, the 8 channels at one endpoint split into two onsite
quartets {u, u a², −u, −u a²}, where a² is the 180° turn about the face axis
(the order-4 element of the frame stabiliser K). One update is:

1. **Onsite scattering:** on every onsite quartet, apply a shift-commuting
   quartet gate (P5 construction along the a² cycle): spec (a1, a2adj,
   a2opp, a3), with every σ-power allowed for a lone carrier (4·4·2·4 = 128
   specs, including the identity).
2. **Crossing:** shift every slot by t ∈ H \ K (8 choices), so every carrier
   crosses the edge.
3. **Onsite relabelling** by o (48 choices).

Each gate is bijective, count-preserving and covariant by construction; its
slot polynomial is the quartet gate's (degree ≤ 3), and every monomial reads
one face edge. 128 × 8 × 48 = 49,152 candidates.

## Measurements (exact, as in P4/P5)

U, M, S = U − 1 − 3M from exact local identities (onsite quartets are
independent, so conservation reduces to quartet-local rows); P = parity
charges, GF(p) upper bound, then exact for every candidate with U = 1 and
drift; drift from s = a^{2·a1} t o⁻¹; and the gate-independent species
certificate for this block structure.

**Pass A** ⇔ S = 0, exact P = U (no parity charges beyond Q), all channels
drift.

## Stage B

Build the candidate tensor, then check 2O covariance, degree ≤ 3 and strict
support; Engine equals oracle for 30 updates on 20 random states (L = 5, 6);
exact inverse; conservation; a, b in {1, 2}. Then Stage C as in P4, at most 8
candidates.

## Decision rules

- RQ7 "a fully coupled law exists" iff some candidate passes A and B, and
  its sampled k ≤ 6 bounds show no extra charge.
- "Fully coupled and momentum-conserving" iff such a candidate has M ≥ 1.

## Prediction (orchestrator)

At least one candidate passes A (onsite scattering across orientations should
break the twisted parity). None has M ≥ 1 together with S = 0.

## Positive controls

Erratum (before any computation): an earlier draft said the identity onsite
gate with t = h reproduces P4's law. It does not: that is plain transport.
The controls are instead:

- For 12 randomly chosen candidates, the exact U and the P upper bound from
  the local identities equal the sampled-dynamics bounds from 1,000 random
  states on L = 6 (independent route through the oracle).
- Every gate's oracle step is checked bijective and count-preserving on random
  states.
