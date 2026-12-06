# Loop 8 results — onsite blocks that mix frames

**Short answer: no.** 0 of 1,021,952 screens pass A. The solver proved
every gate list complete, so within the pre-registered template this is
exhaustive. The template is: a J-equivariant gate on every block c·J at every
node (J an order-8 subgroup of 2O other than K, so a block's 8 channels
belong to different frames), then each channel moves one cell along its own
frame to channel c·t, then relabelling by o. Only (t, o) pairs with coarse
index 1 are in scope.

> Evidence: `research/evidence/p10-onsite-blocks/` (screen; results digest
> `e6c08bfc…`) and `research/evidence/p10-species/` (post hoc diagnostic).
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

### What the four surviving charges are (post hoc, `p10-species`)

For a seeded 60 of the P = 4 keys (20 per Q8 block), the exact rational
basis of the conserved 8-class charges is four 0/1 indicators that
**partition** the 384 (channel, sublattice parity) pairs into four sets of
96. Each set is unchanged when all three parities flip together (k → k ⊕ 7).
So in these laws a carrier stays in one of four "parity species". Each
species is a channel-dependent pairing of the 8 parity classes; the 8
twisted-parity species of the octets (D15) appear merged in pairs. This holds
for all 60 sampled keys; it is descriptive and was not checked on the other
25,668 P = 4 keys. The 192 P = 36 keys have a basis that is not a partition
(sampled: all 64 Q8_2 keys); those charges are not described further.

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
  the bound reaches 1 and the failure is P (four parity species), which the
  pre-registration did not predict.

## Controls (all passed before any evidence was written)

- K control: the general rows and drift reproduce 40 loop-7 rows exactly.
- Positive controls: all 8 plain relabellings and all 24 admissible
  Fredkin-type gates are found in every block.
- Amendment 1 premise: the s-only rows equal the attempt-1 (t, o) rows on 200
  seeded screens, for uniform and 8-class rows.
- Fast versus slow: every 100th (gate, s) key (1,278 keys) recomputed with
  the loop-5/6 routines: 0 mismatches. Every S = 0 key's U recomputed with
  `candidates.nullspace_exact`: 25,920 keys, 0 mismatches.
- Independent lattice oracle (`p9_controls.onsite_step`, each channel moving
  along its own frame) on 40 seeded screens per block: 200/200 match in
  sampled U, lone-carrier drift, and sampled P where P was computed.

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
coupling now coexist, and what survives is a sublattice-parity structure
with four species, each unchanged by flipping all three parities. A family
that can pass must contain a move that changes this pairing, for example a
step that flips two parities at once or a crossing other than a single-axis
shift. That is a hypothesis for a future pre-registration, not a result.

## Disclosures

- Attempt 1 (10:37–13:40 UTC) was stopped for speed and is not used.
  Amendment 1 records what was seen from its partial outputs (C8 complete
  with no S = 0; the first 10,655 Q8_2 screens, all S = 0 at U = 1 with P = 4
  or 36). The amendment changed implementation and controls only.
- The fast-versus-slow control now runs per (gate, s) key, not per screen,
  and exact P at S = 0 is certified instead of recomputed with
  `nullspace_exact` (Amendment 1, items 2–3).
- The keep/swap breakdown, the two-failures reading and the species
  description are post hoc. Pass/fail and the refined-bound comparison are
  pre-registered.
- The species diagnostic is a seeded sample (124 keys), not the full set.
