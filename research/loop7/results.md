# Loop 7 results — exhaustive solver searches

> Evidence: `research/evidence/p9-octet-cpsat/` (octets) and
> `research/evidence/p9-onsite-face-cpsat/` (onsite face). Full per-screen
> tables are regenerated into ignored `runs/`; their SHA256 is in each
> `summary.json`. Protocol: `preregistration.md` with Amendment 1 (made
> before any complete run). Candidate laws only. **Awaiting owner sign-off.**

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

## Predictions scored

- "No candidate passes A in either family": right for octets.

## Disclosures

- An earlier attempt (12:10 UTC) implemented the Pass A rule incompletely
  and was stopped before it finished; nothing from it is used (Amendment 1).
- The P bound uses p = 2,097,143 (the loop-5/6 bound used 2³¹ − 1). Every S
  = 0 screen has an exact P; the control found no difference in P bounds
  over 2,452 recomputed screens.
