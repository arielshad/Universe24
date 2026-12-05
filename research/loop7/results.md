# Loop 7 results — exhaustive solver searches

**Short answer: no.** 0 of 174,624 candidates pass. For both families the
solver proved the list of admissible gates complete, so within the
pre-registered families this is exhaustive, not a sample.

> Evidence: `research/evidence/p9-octet-cpsat/` (octets) and
> `research/evidence/p9-onsite-face-cpsat/` (onsite face). Full per-screen
> tables are regenerated into ignored `runs/`; their SHA256 is in each
> `summary.json`. Protocol: `preregistration.md` with Amendment 1 (made
> before any complete run). Index analysis: `research/evidence/p9-onsite-index/`.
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

So in this family the law can be made to conserve only the total count, but
only by gates whose single carriers do not travel, and even then the eight
twisted-parity species survive exactly (P = 8). This is an exact
observation over the complete enumeration, not a proof for other families.

## Answer to RQ8 (onsite face)

**No, and it could not have been yes.** The CP-SAT enumeration of every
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
exchanges the two quartets (188). So in one update a carrier at channel c
moves to c·h·m·s with h ∈ ⟨a²⟩, m = e (keep) or m = a (swap), and
s = t·o⁻¹. With S = ⟨a², m·s⟩ every left coset c·S keeps its occupation,
so U ≥ [2O : ⟨a², m·s⟩]. Checked on all 144,384 screens (0 violations); the
minimum U over the gates equals the minimum bound for all 384 (t, o)
(bound 2 for 256 pairs, 6 for 128). And [2O : ⟨a², x⟩] ≥ 2 for every x in
2O (values 2, 3, 6, 12): a² and any one other element never generate 2O.
This is the loop-6 index theorem (D14) again; the extra freedom of the full
face block (the 90° turn a, outside 2T) is used by half the gates but
cannot help, because a gate moves all of a quartet's carriers together.

The fact "keep or swap" is exact over the complete enumeration; a proof
from the gate axioms alone is open.

## Predictions scored

- "No candidate passes A in either family": right for both.

## What this leaves

Families searched to exhaustion now cover every degree-≤ 3 gate on a
straddling octet and on one node's face block. Still unsearched under
AGENTS.md rule 4: onsite blocks mixing channels of different frames (any
subgroup of 2O, not only K), and edge blocks J that are not subgroups of the
face-edge group H. The index argument suggests a test before any search:
for a family whose carriers move by a fixed set of elements, compute the
index of the subgroup those moves generate; a family with index ≥ 2 for
every choice cannot pass.

## Disclosures

- The keep/swap structure and the index explanation were found after the
  runs (post hoc); the pass/fail result is pre-registered.
- The octet observation that the U = 1 screens never drift is post hoc and
  descriptive; the counts per t come from the full table in `runs/`
  (hash in `summary.json`); the S = 0 rows themselves are committed in
  `low_U_candidates.csv`.
- An earlier attempt (12:10 UTC) implemented the Pass A rule incompletely
  and was stopped before it finished; nothing from it is used (Amendment 1).
- The P bound uses p = 2,097,143 (the loop-5/6 bound used 2³¹ − 1). Every S
  = 0 screen has an exact P; the control found no difference in P bounds
  over 2,452 recomputed screens.
