# Loop 8 results — onsite blocks that mix frames

**Short answer: no.** 0 of 1,021,952 screens pass A. The solver proved
every gate list complete, so within the pre-registered template this is
exhaustive. The template is: a J-equivariant gate on every block c·J at every
node (J an order-8 subgroup of 2O other than K, so a block's 8 channels
belong to different frames), then each channel moves one cell along its own
frame to channel c·t, then relabelling by o. Only (t, o) pairs with coarse
index 1 are in scope.

> Evidence: `research/evidence/p10-onsite-blocks/` (screen; results digest
> `e6c08bfc…`); post hoc: `research/evidence/p10-species-labelling/` (all
> S = 0 keys) and `research/evidence/p10-species/` (sampled bases).
> Independent critique: `research/04f-critique-loop8.md` (closure log at the end).
> The full per-screen table and the per-key S = 0 table are regenerated into
> ignored `runs/`; their SHA256 values are in `summary.json`. Protocol:
> `preregistration.md` with Amendment 1 (made before the complete run).
> Candidate laws only. **Awaiting owner sign-off.**

## Answer to RQ9

| Measure | C8_2 | C8_3 | Q8_2 | Q8_3 | Q8_4 |
| --- | --- | --- | --- | --- | --- |
| Solutions (complete, OPTIMAL) | 736 | 736 | 1,600 | 1,600 | 1,600 |
| Plain relabellings / Fredkin gates found (positive controls) | 8/8, 24/24 | 8/8, 24/24 | 8/8, 24/24 | 8/8, 24/24 | 8/8, 24/24 |
| Admissible / interacting | 384 / 376 | 384 / 376 | 1,088 / 1,080 | 1,088 / 1,080 | 1,088 / 1,080 |
| Screens (256 index-1 pairs each) | 96,256 | 96,256 | 276,480 | 276,480 | 276,480 |
| Pass A | 0 | 0 | 0 | 0 | 0 |
| Minimum U | 2 | 2 | 1 | 1 | 1 |
| Screens with S = 0 (all U = 1, M = 0) | 0 | 0 | 69,120 | 69,120 | 69,120 |
| … of which the lone carrier drifts | — | — | 34,304 | 51,712 | 51,712 |

The Q8 inside 2T (Q8_1) was excluded a priori (coarse index ≥ 2 for every
(t, o)); K was done in loop 7.

## Two different failures

**C8 blocks fail on a uniform charge, as in loop 7.** C8 has one index-2
subgroup (a C4). Every one of the 376 interacting gates keeps (188) or swaps
(188) its two halves, so the loop-7 count argument gives U ≥ 2 on every
index-1 pair. The minimum U is exactly 2 at all 512 pairs.

**Q8 blocks reach U = 1 and drift, and fail only on P.** Q8 has three
index-2 subgroups. Every interacting gate keeps or swaps at least one of them
(per block: 408 keep one, 408 swap one, 198 keep one and swap two, 66 keep
all three). At every index-1 pair the refined bound reaches 1 for some gate,
and the minimum U is 1 there. At all 207,360 S = 0 screens the exact P is
above U = 1:

| Exact P | (gate, s) keys | Screens | Drifting |
| --- | --- | --- | --- |
| 4 | 25,728 | 205,824 | 136,192 |
| 36 | 192 | 1,536 | 1,536 |

All 25,920 exact P values are certified (integer kernel vectors checked by
exact multiplication meet the GF(p) bound; no fallback was needed).

This is new. In the octets (D15), U = 1 occurred only with lone carriers
that do not drift. Here 137,728 screens have U = 1, M = 0, S = 0 and a
drifting lone carrier, and are separated from Pass A only by surviving
8-class charges.

### Why P ≥ 4 at every U = 1 screen: four parity species (post hoc, critique L8.2)

Write a parity class as k ∈ Z₂³ (sublattice parity of x, y, z); a step out
of channel c flips the parity of its axis, k → k + e(c). Work modulo W =
⟨111⟩ (all three flips). Suppose the gate keeps, or swaps, the two halves
r·N, r·(J − N) of every block for an index-2 subgroup N of J, and let src(c)
be the half of c (keep) or the other half (swap). If labels g(h) ∈ Z₂³/W on
the 12 halves satisfy g(half(c·s)) = g(src(c)) + e(c) for all 48 channels,
then for each v the number of carriers at (c, k) with k + g(half(c)) ≡ v is
conserved: the gate is onsite and so keeps each parity class, keep/swap
moves each half's count per class, and the condition carries the label
along the step. These four sets have 96 pairs each and are unchanged by
flipping all three parities. So P ≥ 4.

`p10-species-labelling` solves this system over GF(2) for every S = 0 key
and checks the four indicators with its own block arithmetic, independent
of the screen's rows and of any rank routine. The system is solvable and
the indicators are conserved at **all 25,920** S = 0 keys. A planted
negative control (unlabelled species, g = 0) is rejected at all 25,920. So
P ≥ 4 > U = 1 at every U = 1 screen. At the 25,728 keys with certified
P = 4, these four species are the whole conserved 8-class space. At the 192
P = 36 keys they are 4 of the 36 charges; the other 32 are not described
(`p10-species`: the P = 36 basis is not a partition).

This explanation is post hoc, and it rests on the keep/swap property. That
property is exact over the complete enumeration but unproved. Like the
coset index for C8, the obstruction could have been computed before the
screen; the pre-registration's index section did not include it.

## Refined bound (pre-registered, reported)

For each gate and each index-2 subgroup N of J that it keeps or swaps, the
loop-7 count argument gives U ≥ [2O : ⟨N, m·t·o⁻¹⟩]. Over all 1,021,952
screens the bound is never violated, and the minimum U over the gates equals
the minimum bound at all 1,280 (block, t, o) pairs. The bound is attained
by the minimum but not by every screen: many screens have U above their
bound (for example U = 8 or 12 at bound 4).

## Predictions scored

- "No candidate passes A": right.
- Mechanism ("every interacting gate keeps or swaps the cosets of some
  index-2 N of J, and min U equals the refined bound"): right as stated: every
  interacting gate qualifies, and min U equals min bound at 1,280/1,280
  pairs. As an explanation of the failure it is right for C8 only: for Q8
  the bound reaches 1 and the failure is P (four parity species, forced by
  keep/swap through a second, parity-type labelling that the
  pre-registration did not include).

## Controls (all passed before any evidence was written)

- K control: the general rows and drift reproduce 40 loop-7 rows exactly.
- Positive controls: all 8 plain relabellings and all 24 admissible
  Fredkin-type gates are found in every block.
- Code consistency: the s-only rows equal the attempt-1 (t, o) rows on 200
  seeded screens (this checks associativity and the rewrite, not the
  physical model; the model is tested by the oracle below).
- Fast versus slow: every 100th (gate, s) key (1,278 keys) recomputed with
  the loop-5/6 routines: 0 mismatches. Every S = 0 key's U recomputed with
  `candidates.nullspace_exact`: 25,920 keys, 0 mismatches. The 1,278 slow
  keys include 265 S = 0 keys whose exact P was also recomputed with
  `nullspace_exact` (262 with P = 4, 3 with P = 36): all equal.
- Independent lattice oracle (`p9_controls.onsite_step`, each channel moving
  along its own frame) on 40 seeded screens per block: 200/200 match in
  sampled U, lone-carrier drift, and sampled P where P was computed (33
  screens, all P = 4). The K control covers single-frame blocks only, so the
  oracle is the main end-to-end test of the mixed-frame model; it shares the
  group tables and gate construction with the screen. The critic's own
  stepper, with a gate rebuilt independently, matched 13 seeded screens
  including P = 36.

## What this leaves

Exhaustive now: onsite blocks on every order-8 subgroup of 2O (K in loop 7;
the five here; Q8 in 2T excluded by index) under the shift-then-relabel
template, at index-1 (t, o). Not covered:

- index ≥ 2 pairs in these blocks (U ≥ 2 there, so no fully coupled law; any
  U = 4, M = 1 candidate there is unscreened);
- the 16-slot face-edge block H, two-stage edge-plus-face updates, crossings
  other than a pure shift, onsite blocks of other orders, and edge blocks J
  outside H (each needs its own pre-registration).

The Q8 result points to the next obstacle precisely: drift and full uniform
coupling now coexist, and what survives is the four parity species above.
Whether a family can pass depends on whether the parity labelling system is
solvable, not on how many parities a single step flips (flipping two is the
same as flipping the third, modulo all three). A future pre-registration
should test this system a priori, for every (J, N, s), next to the coset
index.

## Disclosures

- Attempt 1 (10:37 to about 13:30 UTC) was stopped for speed and is not
  used. Before writing Amendment 1, I had seen its partial outputs: C8_2
  complete with no S = 0 screen, and the first 10,655 Q8_2 screens, of which
  2,224 had S = 0, all with U = 1 and P = 4 or 36. The amendment's own
  account of this had errors, corrected in its erratum (critique L8.1). The
  amendment changed implementation and controls only.
- The fast-versus-slow control now runs per (gate, s) key, not per screen,
  and exact P at S = 0 is certified instead of recomputed with
  `nullspace_exact` (Amendment 1, items 2–3).
- The keep/swap breakdown, the two-failures reading and the parity-species
  explanation are post hoc. Pass/fail and the refined-bound comparison are
  pre-registered.
- Error paths (critique L8.5): a certificate failure inside a worker would
  have hung the run rather than stopped it, and a failed s-only-rows check
  would have left partial evidence. Neither happened. Fixed in the template
  for the next screen.
- The CP-SAT version (ortools 9.15.6755, pinned in the environment setup
  script) is not written into this evidence (critique L8.6); the committed
  `gates_*.txt` lists allow the enumeration to be re-checked.
