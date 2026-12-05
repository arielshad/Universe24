# Loop 7 results — exhaustive solver searches

**Short answer: no.** 0 of 174,624 candidates pass. For both families the
solver proved the list of admissible gates complete, so within the two
pre-registered update templates this is exhaustive, not a sample:
(i) one J-equivariant gate on a straddling octet, then relabelling by an
open onsite element o; (ii) one K-equivariant gate on one node's face block,
then a crossing shift t, then relabelling by o.

> Evidence: `research/evidence/p9-octet-cpsat/` (octets) and
> `research/evidence/p9-onsite-face-cpsat/` (onsite face). Full per-screen
> tables are regenerated into ignored `runs/`; their SHA256 is in each
> `summary.json`. Protocol: `preregistration.md` with Amendment 1 (made
> before any complete run). Index analysis: `research/evidence/p9-onsite-index/`;
> controls (critique L7.2, L7.3): `research/evidence/p9-controls/`.
> Candidate laws only. **Awaiting owner sign-off.**

## Answer to RQ8 (octets)

**No octet gate couples the law.** Every J-equivariant, count-preserving,
injective, degree-≤ 3 octet gate that sends a lone carrier across the edge
was enumerated by CP-SAT, for both straddling Q8 blocks; the solver proved
the lists complete (status OPTIMAL). 0 of 30,240 screens pass A.

| Measure | Q8_0 | Q8_1 |
| --- | --- | --- |
| Solutions (complete enumeration) | 800 | 800 |
| Fredkin gates found (positive control) | 12/12 | 12/12 |
| Admissible (bijective, count-preserving, equivariant, degree and inverse degree ≤ 3) | 544 | 544 |
| Interacting (degree > 1) | 540 | 540 |
| Open onsite elements o (no Stage 0 certificate) | 36 | 20 |
| Screens | 19,440 | 10,800 |
| Pass A | 0 | 0 |
| Screens with U = 1 | 0 | 2,176 |

Fast-versus-slow control: 2,452 screens (every 100th and every S = 0
screen) were recomputed with the loop-5/6 routines; 0 mismatches.

## The near misses: coupling and drift exclude each other

Every S = 0 screen has U = 1, M = 0, **exact P = 8**, and **no drift**. All
2,176 lie in Q8_1, at 16 onsite elements o (all in 2T). For each of those o
the 540 interacting gates split by the element t that a lone carrier moves
to:

- one half reaches U = 1 (136 gates), U = 3 or U = 6, and the lone carrier
  does not drift: its per-step map s = t·o⁻¹ is a 90° turn (trace 1, one of
  8 elements outside 2T), so it circles a square;
- the other half drifts, but then U ∈ {3, 4, 12}.

So in this family a law can conserve no uniform linear charge except Q,
but only with gates whose single carriers do not travel, and even then the eight
twisted-parity species survive exactly (P = 8). This is an exact
observation over the complete enumeration, not a proof for other families.

## Answer to RQ8 (onsite face)

**No** (and, post hoc, by an exhaustive check of the 376 gates below, it
could not have been yes). The CP-SAT enumeration of every
K-equivariant, count-preserving, injective, degree-≤ 3 gate on the 8
channels of one face at one node is complete (736 solutions, OPTIMAL) and
contains all 128 loop-6 onsite quartet gates (positive control). Its 376
interacting admissible gates were screened with each of the 8 crossing
shifts t and 48 onsite elements o: 0 of 144,384 pass A, and no screen
reaches U = 1 (minimum U = 2; no screen has S = 0). Fast-versus-slow
control: 1,444 screens, 0 mismatches.

### Why: every gate keeps or swaps the two a²-quartets (`p9-onsite-index`)

K is cyclic of order 8 and splits into two ⟨a²⟩-quartets. Every one of the
376 interacting gates either keeps the occupation of each quartet (188) or
exchanges the two quartets (188). Let s = t·o⁻¹, m = e (keep) or m = a
(swap), and S = ⟨a², m·s⟩. The crossing and relabelling permute channels by
c ↦ c·s, so the count on a left coset c·S after the update equals the count
on c·S·s⁻¹ = c·S·m after the gate (m·s ∈ S). c·S·m is a union of
⟨a²⟩-quartets; a keep gate preserves each quartet's count, and a swap gate
carries the count on x·a⟨a²⟩ to x⟨a²⟩, so the count on c·S·m after the gate
equals the count on c·S·m² = c·S before it (m² ∈ ⟨a²⟩). So every c·S keeps
its occupation, and U ≥ [2O : ⟨a², m·s⟩] (critique L7.7). Checked on all 144,384 screens (0 violations); the
minimum U over the gates equals the minimum bound for all 384 (t, o)
(bound 2 for 256 pairs, 6 for 128). And [2O : ⟨a², x⟩] ≥ 2 for every x in
2O (values 2, 3, 6, 12): a² and any one other element never generate 2O.
This is the loop-6 index theorem (D14) again; the extra freedom of the full
face block (the 90° turn a, outside 2T) is used by half the gates but
cannot help, because a gate moves a whole quartet's count at once.

"Keep or swap" is exact over the complete enumeration; a proof is open, and
it must use inverse degree ≤ 3: of all 736 solutions, the 192 that are
neither keep nor swap all have inverse degree 5 (critique L7.6).

## Predictions scored

- "No candidate passes A in either family": outcome right for both.
- Mechanism ("the twisted-parity species survive"): right for the octets
  (P = 8 at every U = 1 screen); different for the onsite face, which fails
  earlier on a uniform coset charge (U ≥ 2) (critique L7.8).

## What this leaves

Exhaustive now: the two templates above. Requiring a lone carrier to cross
the edge (octets) loses no passing gate: a lone carrier that stays in K stays
at its node, so it cannot drift and fails A anyway. Still unsearched under
AGENTS.md rule 4 (critique L7.5):

- the 16-slot face-edge block H itself (only sampled: D12, D13);
- two-stage updates combining an edge gate with a nontrivial face gate, and
  crossings other than a pure shift;
- onsite blocks mixing channels of different frames (subgroups of 2O other
  than K), and edge blocks J that are not subgroups of H.

The index argument gives a necessary pre-screen, not a sufficient one: a
family whose occupation moves only within cosets of a proper subgroup cannot
pass (D14, D16), but D15 shows that index 1 is not enough (the octet U = 1
screens fail on drift and P = 8).

## Disclosures

- The keep/swap structure and the index explanation were found after the
  runs (post hoc); the pass/fail result is pre-registered. The
  pre-registration lacked the a-priori index section asked for in L6.5; the
  coarse bound [2O : ⟨K, t·o⁻¹⟩] would not have excluded this family.
- The pre-run checks listed in Amendment 1 ran from scratch scripts that are
  not archived (L7.9). They are superseded by `p9-controls`: the three gate
  lists re-enumerated and committed (`gates_*.txt`, matching
  `solutions.csv` row by row; ortools 9.15.6755), an independent lattice
  oracle on 80 seeded screens (80/80 match in U, P bound and lone-carrier
  drift), and the loop-6 cross-check of 47,616 onsite rows (0 mismatches);
  and by the critic's exact-rank checks (`04e-critique-loop7.md`).
- The octet observation that the U = 1 screens never drift is post hoc and
  descriptive; the counts per t come from the full table in `runs/`
  (hash in `summary.json`); the S = 0 rows themselves are committed in
  `low_U_candidates.csv`.
- An earlier attempt (12:10 UTC) implemented the Pass A rule incompletely
  and was stopped before it finished; nothing from it is used (Amendment 1).
- The P bound uses p = 2,097,143 (the loop-5/6 bound used 2³¹ − 1). Every S
  = 0 screen has an exact P; the control found no difference in P bounds
  over 2,452 recomputed screens.
