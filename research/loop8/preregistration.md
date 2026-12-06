# Loop 8 pre-registration — onsite blocks that mix frames

> Committed before any loop-8 gate has been enumerated or screened. Owner
> instruction 2026-12-06 ("do all install what needed, don't stop, keep
> going"). Candidate laws only (AGENTS.md rule 11).

## Question (RQ9)

Does any onsite block gate on an order-8 subgroup J of 2O other than K —
blocks whose 8 channels at one node belong to *different* frames — followed
by a crossing shift t and relabelling o, give a fully coupled law: Pass A
with U = 1 (only Q conserved among uniform linear charges), exact P = U, and
a drifting lone carrier?

Falsified (answer "no") if 0 candidates pass; answered "yes" if at least one
passes A and then Stage B (tensor, 2O covariance, degree ≤ 3, strict
support, Engine = oracle, exact inverse, conservation, positive domain) and
Stage C (sampled k ≤ 6 bounds).

## A-priori index section (critique L6.5, L7.8)

Computed from the group table alone, before any gate is known. A gate on the
blocks c·J moves occupation only inside blocks, and the crossing and
relabelling permute channels by c ↦ c·t·o⁻¹, so every left coset of
S = ⟨J, t·o⁻¹⟩ keeps its count: U ≥ [2O : S].

| J (order 8) | Frames in a block | [2O : ⟨J, t·o⁻¹⟩] over the 384 (t, o) |
| --- | --- | --- |
| K (cyclic) | one | done in loop 7 (D16) |
| C8, conjugate 1 | mixed | 1: 256, 3: 64, 6: 64 |
| C8, conjugate 2 | mixed | 1: 256, 3: 64, 6: 64 |
| Q8 inside 2T | mixed | 2: 128, 3: 192, 6: 64 → **excluded** (U ≥ 2 always) |
| Q8, three others | mixed | 1: 256, 3: 64, 6: 64 each |

**Scope rule.** This loop looks for fully coupled laws (U = 1). Only the
(t, o) pairs with coarse index 1 are screened (256 per subgroup, 5
subgroups). Pairs with index ≥ 2 cannot reach U = 1 and are out of scope;
this also leaves unscreened any U = 4, M = 1 candidate there, which is
recorded as a limitation, not a result.

**Refined bound (from D16).** After enumeration, each gate is tested for
"keep or swap" with respect to every index-2 subgroup N of J. Where it
holds, the loop-7 count argument gives U ≥ [2O : ⟨N, m·t·o⁻¹⟩]. These
bounds are reported and compared with the exact U; they do not replace the
screen.

## Family

For each of the 5 subgroups J: every J-equivariant (left translation),
count-preserving, injective map on the 256 words of one block with slot
rule of degree ≤ 3, enumerated with CP-SAT (single worker, deterministic);
then verified in Python (bijective, count-preserving, equivariant under
every element of J, degree and inverse degree ≤ 3). Interacting = degree > 1.
Update template: gate on every block c·J at every node; each channel c then
moves one cell along its own frame to channel c·t (t ∈ the 8 crossing
elements); relabel by o.

## Integrity rules

- An enumeration that hits the cap (100,000) or does not finish is
  incomplete: no evidence for that subgroup.
- Positive controls, checked before any evidence is written: the 8 plain
  relabellings (W(w)_s = w_{s·j}, degree 1) and every admissible Fredkin-type
  gate on J (`p7_fredkin.fredkin_table`) must be among the solutions.
- Screen rule: exact U (sparse rational rank); M when U ≥ 4; S = U − 1 − 3M;
  P only where it decides (S = 0): GF(p) bound, then exact P if the bound
  exceeds U; drift of a lone carrier, with the displacement of each step
  taken along the frame of the channel the carrier occupies (mixed frames).
  Pass A ⇔ S = 0, exact P = U, drift.
- Controls inside the run: every 100th and every S = 0 screen recomputed
  with the loop-5/6 linear algebra; an independent lattice oracle (as
  `p9_controls.onsite_step`, which already moves each channel along its own
  frame) on 40 seeded screens per subgroup must match U, and must match the
  lone-carrier drift. Any mismatch stops the run and deletes its evidence.
- Full per-screen tables go to ignored `runs/` with their SHA256 in
  `summary.json`; committed files stay under 1 MB.

## Prediction

No candidate passes A. Reason: in every exhaustive family so far, gates
either keep a coset structure (onsite face, D16) or keep the twisted-parity
species (octets, D15). Mixed-frame blocks change which channels share a
gate but not, we expect, that the gate keeps or swaps the halves of J.
Mechanism to score separately: "every interacting gate keeps or swaps the
cosets of some index-2 subgroup N of J, and min U equals the refined bound".

## Not in this loop

H16 exhaustive (2¹⁶ words; needs a different encoding), two-stage
edge-plus-face updates, and onsite blocks of other orders. Each needs its own
pre-registration.
