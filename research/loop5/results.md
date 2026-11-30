# Loop 5 results — gates on larger face-edge blocks

> Evidence: `research/evidence/p7-certificates/` (Stage 0),
> `p7-octets/`, `p7-h16-sample/` (Stage 1). Protocol: `preregistration.md`.
> Candidate laws only. **Awaiting owner sign-off.**

## Answer to RQ6

**No interacting larger-block gate was found that satisfies AGENTS.md
rule 4 (degree ≤ 3).** The obstruction moves from the physics to the degree
rule: bigger blocks could, in principle, break the species, but every
interacting gate tried needs polynomials of degree > 3.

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

## Stage 1 — constructive search

Family: W(w) = w · t_|w|, one right multiplier per occupation weight. This
is the exact generalisation of the P5 quartet gates; the same code finds all
32 quartet gates of this form admissible (positive control).

| Block | Gates in family | Degree ≤ 3 (forward and inverse) | Which |
| --- | --- | --- | --- |
| Q8 (each) | 1,048,576 | 4 | the 4 uniform gates t_k = t, i.e. plain transport with no interaction |
| H (seeded sample) | 300 of 8 × 16¹⁴ | 0 | uniform gates admissible as a control |

The 4 admissible octet gates were screened against every onsite element
without a certificate (224 candidates in all). As expected for gates with no
interaction, none passes: they conserve 6 to 48 uniform charges (U) and at
least 48 parity charges (P upper bound), and 0 pass Stage A
(`p7-octets/summary.json`).

## Why, and what is left

For quartets, behaviour that depends on how many slots are occupied can be
written with cubic polynomials because a quartet has only four slots. With 8
or 16 slots, the same dependence needs higher-degree terms, so the degree
rule excludes it. A general exact search over all degree-≤3 octet gates
(not just this family) is a finite integer-programming problem: 256 binary
values of the slot rule, linear degree and count constraints, then a
bijectivity check. Installing a solver was refused by the session's
permission policy, and plain enumeration is infeasible (12,870 degree-≤3
functions already at 4 variables). This is the precise next step.

## Consequence for the research programme

Within AGENTS.md as written (one stage, degree ≤ 3, one face edge per
monomial), loops 1, 2 and 5 found no law in which all channels interact.
Either a law exists outside the searched families (the solver-based search
above, or a non-permutation cubic law), or the contract itself has to change,
for example allowing degree > 3 for a face-edge gate or two stages per
update. Both are decisions for the owner and a PhD; they change what
"the one law" may be.
