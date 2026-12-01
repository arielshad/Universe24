# P4 pre-registration — coupled-law design screen (loop 1)

> Committed before any P4 computation. **Awaiting research-manager signature.**
> Candidate laws live only in `research/`; nothing in `universe24/` changes.
> A candidate that passes is a *proposal* for the research manager under
> `CONTRIBUTING.md` (exact tensor, seed domain, inverse/conservation argument,
> new law ID). It is never pooled with claims about the current law.

## Why

P2 showed that the current law is 2 non-interacting 24-channel sectors on any
lattice and 8 subsystems on even lattices (C16, C18). The cause is structural:
the edge root h and onsite turn o both lie in the index-2 subgroup 2T. A law
whose channels never interact cannot model one universe, so this is the most
important open question in the backlog.

## Design space

The current law is one point in a family built by the same template
(`model.py:105` `coupling_tensor`): quartets (g, g h, g h², g h³) on the edge
x — x + n_g, the same three-occupation hold, then the onsite relabelling
z'_g = (E z)_{g·o}. The template stays valid for any:

- **h** with h² = −1 (central) and R_h e_x = −e_x, so the quartet reverses
  direction across the edge. There are 8 such elements (labels 6, 10, 12, 17,
  21, 26, 31, 36); 4 lie outside 2T.
- **o**: any of the 48 elements.

384 candidates. The current law is (h, o) = (6, `ONSITE`) and serves as the
positive control: the screen must reproduce C15–C18 for it.

## RQ4

Is there a candidate in this family that keeps every contract property
(reversibility, Q conservation, 2O covariance, locality, degree ≤ 3, positive
Boolean domain) and has **no spurious decoupling**? If so, does any also
conserve a translation-invariant momentum, and is it more isotropic?

## Stage A — exact algebra screen (all 384)

Per candidate, from local quartet identities (no Engine needed, L-independent):

- **U** = dimension of conserved linear translation-invariant charges (k = 1), exact.
- **M** = number of conserved translation-invariant vector triples (T1
  multiplicity inside U), exact, via the 3-dimensional space of vector
  triples on the 48 channels.
- **S** = U − 1 − 3M = spurious scalar charges.
- **P** = dimension of conserved sublattice-weighted charges (k = 1, even L),
  upper bound by rank over GF(2³¹−1), exact for finalists.
- **Drift**: carrier velocity over its cycle, v = mean_t R_g R_s^t e_x with
  s = h o⁻¹. Zero drift for every channel means nothing propagates.

**Pass A** ⇔ S = 0, P = U (no staggered or parity invariants), and nonzero drift.

## Stage B — contract checks (finalists)

Build the candidate tensor with the template, then: `require_equivariant`;
degree ≤ 3 and strict support (Tensor constructor); Engine step equals the
candidate's sector-map oracle on 20 random Boolean states at L = 5 and 6;
exact inverse; total occupation conserved; a, b stay in {1, 2} over 30 updates.

## Stage C — behaviour (finalists passing B; at most 8, chosen by smallest |A4| of the free velocity set, ties by label)

- Sampled k = 1..6 charge upper bound (uniform, L = 5; sublattice, L = 6),
  2,000 states, to catch multi-step spurious charges.
- P3b response protocol (background p = 1/2, L = 32, R = 3, T = 12, 16 seeds),
  reporting δ|A4| versus the candidate's own free transport and the absolute
  A4 versus the current law's.

## Decision rules

- RQ4 "yes, a coupled law exists in this family" iff at least one candidate
  passes A and B, and its sampled k ≤ 6 bound shows no extra charge.
- "Momentum-conserving coupled law exists" iff such a candidate has M ≥ 1.
- Isotropy is reported descriptively. No candidate is "accepted"; the best is
  written up as a proposal.

## Prediction (orchestrator, scored afterwards)

At least one coupled candidate exists (h outside 2T). None has M ≥ 1.

## Integrity

The positive control must reproduce U = 2, M = 0, P = 8 for the current law.
If it does not, the screen is invalid and stops.
