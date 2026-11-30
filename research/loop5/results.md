# Loop 5 results — gates on larger face-edge blocks

> Evidence: `research/evidence/p7-certificates/` (Stage 0),
> `p7-octets/`, `p7-h16-sample/` (Stage 1). Protocol: `preregistration.md`.
> Candidate laws only. **Awaiting owner sign-off.**

## Answer to RQ6 (revised after critique `04c-critique-loop5.md`)

**No law found that breaks the species, but the search is not exhaustive.**

- *Retraction.* An earlier version of this file said that no interacting
  larger-block gate meets degree ≤ 3, so the degree rule was the obstruction.
  That was false. The critic built interacting Fredkin-type gates on octets and
  on the full 16-slot block that are degree 3 both ways, and this loop
  confirmed them (L5.1).
- *Deviation.* The pre-registered Stage 1 family was "Fredkin-type controlled
  exchanges". I first ran a different family (weight-indexed right
  multipliers) and only ran the Fredkin family after the critique (L5.2).
  Both are reported below.

## Stage 0 — certificates (gate-independent, exact)

The face edge carries 16 channels forming a group H of order 16
(generalised quaternion). Besides the four quartet subgroups of P4/P5 it has
two straddling quaternion subgroups Q8 (octets) and H itself.

| Block | Size | o with a species certificate | o without |
| --- | --- | --- | --- |
| quartets (4 subgroups) | 4 | 18, 38, 38, 18 | 30, 10, 10, 30 |
| Q8 (first) | 8 | 12 | 36 |
| Q8 (second) | 8 | 28 | 20 |
| H | 16 | 8 | 40 |

Positive control: the quartet certificates reproduce `p5-species` (224 of
384) exactly. For the (J, o) with a certificate, **every** gate on those
blocks, of any degree, keeps 8 non-interacting species. For the others the
door is open in principle.

## Stage 1 — constructive searches

**A. Weight-indexed right multipliers** W(w) = w · t_|w| (run first; *not*
the pre-registered family). On quartets this is a 32-gate subfamily of the 64
P5 gates, not a full generalisation (critique L5.4); the code finds all 32
admissible (positive control).

| Block | Gates | Degree ≤ 3 | Note |
| --- | --- | --- | --- |
| Q8 (each) | 1,048,576 | 4 | the 4 uniform gates, i.e. plain transport |
| H | 300 sampled of ~5.8 × 10¹⁷ | 0 | the sample has no power (L5.3); uniform gates admissible as a control |

**B. Fredkin-type controlled exchanges (pre-registered family).** Swap slots u
and −u when the partner pair {u·m, −u·m} is equal (or unequal), then shift by
a crossing element t. Every gate is checked exhaustively for bijectivity,
count preservation, J-equivariance and degree (`p7-fredkin/gates.csv`).

| Block | Distinct gates | Admissible (degree 3) | Candidates (× open o) | Pass A | Min U | Min P |
| --- | --- | --- | --- | --- | --- | --- |
| Q8 (first) | 12 | 12 | 432 | 0 | 6 | 32 |
| Q8 (second) | 12 | 12 | 240 | 0 | 6 | 48 |
| H | 56 | 56 | 2,240 | 0 | 6 (sampled) | 32 (sampled) |

Octet U is exact and P is a GF(p) upper bound; H uses sampled-dynamics upper
bounds (500 states per family, L = 6). No candidate has U = 1, so no exact P
check was needed.

Why this family fails: the exchange only moves carriers between u and −u,
which share a direction and a twisted parity. It adds interaction without
mixing species, and it adds conserved charges (U ≥ 6).

## Predictions scored (L5.5)

- "Certificates exist for most (J, o)": wrong (12/48, 28/48, 8/48).
- "For (J, o) without a certificate, a species-breaking degree-≤3 gate is hard
  to find within the budget": consistent with the result: none found in either
  family.

## What is and is not shown

- Shown: for the 48 larger-block (J, o) with a certificate, no gate of any kind breaks the
  species (exact). In the two searched families, no candidate passes.
- Not shown: that no admissible gate exists at all for the other (J, o). The
  next step is a gate that exchanges carriers between slots of *different*
  twisted parity at the same endpoint (for example u and u·a² inside K),
  conditioned so that it stays bijective and cubic. A general exact search
  over all degree-≤3 octet gates needs an integer-programming or SAT solver;
  installing one was refused by this session's permission policy.
