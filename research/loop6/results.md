# Loop 6 results — species-crossing gates

> Evidence: `research/evidence/p8-crossing/` (controls, certificates, an
> exact aggregate of all 49,152 candidates and every drifting candidate with
> U ≤ 2). The full per-candidate table is regenerated into ignored
> `runs/p8-crossing/screen.csv`; its SHA256 is in `summary.json`.
> Protocol: `preregistration.md` (with an erratum made before any run).
> Candidate laws only. **Awaiting owner sign-off.**

## Answer to RQ7

**No.** 0 of 49,152 candidates pass. No candidate even conserves Q alone:
the minimum number of conserved uniform linear charges is 2, and every
candidate keeps at least 8 parity charges.

| Measure | Result |
| --- | --- |
| Positive controls (exact counts vs sampled dynamics, 12 random candidates) | 12/12 match |
| Gate-independent species certificates (t, o) | 160 of 384 |
| Pass A | 0 |
| Minimum U (uniform charges) | 2 |
| Minimum P (parity charges, GF(p) bound) | 8 |
| Candidates with M ≥ 1 (a conserved vector) | 18,432, all with S ≥ 2 |

## Why it fails: the crossing turn lies in 2T

The onsite turn that mixes orientations, a² (the 180° turn about a channel's
own face axis), is an element of 2T. Onsite scattering along it therefore
never moves a carrier between the two 2T cosets:

- if the crossing element t and the relabelling o are both in 2T, or both
  outside it, the coset split survives as a conserved charge (U = 2);
- if exactly one is outside, the cosets swap every update, and the screen
  finds at least one further charge (U ≥ 3).

So mixing orientations within a face cannot couple the two sectors. The
crossing of twisted-parity classes that this loop aimed for happens only
inside a 2T sector.

## Predictions scored

- "At least one candidate passes A": wrong.
- "None has M ≥ 1 together with S = 0": right.

## What this leaves

Every family screened so far (loops 1, 2, 5, 6; about 77,000 candidate
laws) stays decoupled. Coupling the 2T sectors needs a scattering step that
moves a carrier by an element *outside* 2T. Within one face at one node the
only such moves are by odd powers of a, the 90° turn about the face axis:
u ↔ u·a links the two onsite quartets of a face and changes the 2T coset.
The octet blocks of loop 5 do not contain a (Q8 ∩ K = ⟨a²⟩); the full onsite
face block K (8 channels, cyclic group of order 8) and the 16-slot edge
block do. The next exact search is therefore over degree-≤3, count-preserving,
K-equivariant onsite face gates (8 variables), composed with a crossing
shift. `p9_octet_cpsat.py` needs only its block group changed to K; it is
ready apart from installing the solver.
