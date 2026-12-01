# Loop 6 results — species-crossing gates

> Evidence: `research/evidence/p8-crossing/` (controls, certificates, an
> exact aggregate of all 49,152 candidates and every drifting candidate with
> U ≤ 2). The full per-candidate table is regenerated into ignored
> `runs/p8-crossing/screen.csv`; its SHA256 is in `summary.json`.
> Protocol: `preregistration.md` (with an erratum made before any run).
> Candidate laws only. **Awaiting owner sign-off.**

## Answer to RQ7

**No, and it could not have been yes.** 0 of 49,152 candidates pass. No
candidate conserves Q alone: for every (t, o) the minimum number of conserved
uniform charges over the 128 gates equals the group index
[2O : ⟨a², t·o⁻¹⟩] ∈ {2, 3, 6, 12} (`p8-index`, critique L6.5). The parity
counts in the table are GF(p) upper bounds (minimum 8); they were not
computed exactly (L6.6).

| Measure | Result |
| --- | --- |
| Positive controls (exact counts vs sampled dynamics, 12 random candidates) | 12/12 match |
| Gate-independent species certificates (t, o) | 160 of 384 |
| Pass A | 0 |
| Minimum U (uniform charges) | 2 |
| Minimum P (parity charges, GF(p) upper bound; not exact) | 8 |
| Candidates with M ≥ 1 (a conserved vector) | 18,432, all with S ≥ 2 |

## Why it fails: a conserved coset structure (critique L6.5)

In one update a carrier's channel moves only by an element of ⟨a²⟩ (onsite
gate), then by t (crossing), then by o⁻¹ (relabelling), and the gate only
exchanges contents inside onsite quartets c⟨a²⟩. So with S = ⟨a², t·o⁻¹⟩,
every left coset c·S keeps its total occupation, and U ≥ [2O : S] for every
gate. The index is at least 2 for every (t, o), and the minimum U over the
128 gates equals it in all 384 cases (`p8-index`). Pass A was therefore
impossible by construction; the screen confirms it rather than discovering
it. (An earlier draft explained only the case where t and o have the same 2T
parity, and stated "U = 2" for all of them, which is false: 12,544 of those
24,576 candidates have U > 2; L6.4.)

## Predictions scored

- "At least one candidate passes A": wrong.
- "None has M ≥ 1 together with S = 0": right.

## What this leaves (corrected, critique L6.1)

An earlier draft said the only remaining coupling move was the onsite 90°
turn a. That was a wrong diagnosis. The two 2T sectors were already coupled
in loop 1 (32 candidates with U = 1, edge roots outside 2T). What no searched
family removes is the **twisted-parity species** (D10). Families not yet
searched under AGENTS.md rule 4 include onsite blocks that mix channels of
different frames at one node (any element of 2O, not only K) and edge blocks
J that are not subgroups of the face-edge group H.

## Disclosures

- The git history shows an earlier run of this screen before the 2T grouping
  was added to the aggregate; it was never committed and gave the same counts.
- The pre-registered control "every gate's oracle step is bijective and
  count-preserving on random states" was run only for the 12 control
  candidates, not for every gate.
