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

## Amendment 1 (2026-12-06, before any complete run)

**Why.** Attempt 1 (started 10:37 UTC, stopped 13:40 UTC) screened about
0.9 screens per second on the Q8 blocks, which would have taken about 12 days.
The cost was the exact rational P (`candidates.nullspace_exact`, about 8 s
per S = 0 screen on a busy machine), computed again for every (t, o).

**Changes (implementation and controls only; the family, scope, screen rule
and Pass A are unchanged).**

1. *Solve once per (gate, s).* The uniform and 8-class conservation rows use
   channel c·t·o⁻¹ = c·s and a parity flip on the axis of c, so they depend
   on s = t·o⁻¹ only. U, M, S, P bound and exact P are computed once per
   (gate, s) key (32 keys per gate instead of 256 screens); drift and the
   refined bound are still computed for every (t, o). The run checks, on 200
   seeded screens, that the s-only rows equal the attempt-1 rows exactly.
2. *Exact P with a certificate.* Where the GF(p) bound exceeds U, exact P is
   the size of a rational nullspace basis (sparse QQ elimination) whose
   integer-scaled vectors are checked by exact integer multiplication and are
   independent; it is accepted only when it meets the GF(p) bound (rational
   nullity ≤ GF(p) nullity). Otherwise `candidates.nullspace_exact` decides.
3. *Controls.* Every 100th key is recomputed with the loop-5/6 routines (as
   before, per key instead of per screen). Every S = 0 key has U recomputed
   with `candidates.nullspace_exact`; its exact P is covered by item 2
   instead of a second `nullspace_exact`. The oracle (40 seeded screens per
   subgroup, real t and o on the lattice) and the K control are unchanged.
4. *Checkpoint.* Key results are appended to ignored
   `runs/p10-onsite-blocks/keys.jsonl`, tagged with the script SHA256 and git
   head; a run restarted after a container restart reuses them only if both
   match. The number reused is reported.
5. *Outputs.* The per-key S = 0 table (about 22k rows) goes to `runs/` with
   its SHA256 in `summary.json`; aggregates of S = 0 keys and screens are
   committed.

**Disclosure.** Attempt 1 wrote partial outputs that I looked at while
monitoring it: the two C8 blocks complete (96,256 screens; no S = 0 screen;
U from 1 to 12) and the first 10,655 Q8_2 screens (2,275 with S = 0, all U =
1 with exact P = 4 or 36, none passing). Attempt 1's partial evidence and
table are not used and are deleted from the evidence directory; the new run
recomputes everything. A check of the new code against 183 attempt-1 rows
(150 random, 33 with S = 0) found 0 differences.

### Erratum to Amendment 1 (critique L8.1, written after the complete run)

The disclosure above misstates what attempt 1 had produced. Recounted from
attempt 1's leftover table (107,335 rows): only **C8_2** was complete
(96,256 screens; C8_3 runs last and had no rows); C8_2's U ranged from
**2** to 12 (not 1); the first 10,655 Q8_2 screens contained **2,224**
S = 0 screens (the 2,275 quoted came from the unbuffered S = 0 file, which
ran ahead of the buffered table when read); attempt 1 was stopped at about
**13:30 UTC**, before this amendment was committed (13:33), not at 13:40.
Every attempt-1 row is identical, in every field, to the same row of the
complete run (checked by the critic). The changes in the amendment do not
depend on these numbers.
