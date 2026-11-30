# P2 formulation — conserved linear charges (T2.1)

> Committed before running `research/experiments/p2_charges.py`.
> **Awaiting PhD review.**

## Setting

Occupation z_g(x) ∈ {0,1}, g = 0..47. One update T = (onsite permutation) ∘
(edge stage), as in `universe24/model.py` (`sector_map`, `edge_stage`) and
`docs/MODEL.md`:

1. **Edge stage E.** Channels are partitioned into quartets
   (g h^j, x or x+n_g), j = 0..3, with h = `EDGE_ROOT`. A quartet word with
   exactly three ones is held; any other word rotates by one position.
2. **Onsite turn.** The result is re-indexed: new channel g receives old
   channel g·o, with o = `ONSITE` (`model.py:100`, `edge_stage(x,L)[[TAB[g][ONSITE] …]]`).

## Candidate charges

A **linear, translation-invariant charge** is F_c(z) = Σ_x Σ_g c_g z_g(x)
with c ∈ ℚ^48. Q is c = (1,…,1). A vector charge is three such c whose
components transform as a vector under the 2O action; momentum-like charges
are of this kind (the natural proxy c_g = R_g(1,1,1) fails, `PHYSICS.md`).

## Exact single-update constraints

F_c(Tz) = F_c(z) for every Boolean z. Both sides are sums over quartets of
local terms, because the edge stage acts quartet by quartet and the onsite
turn only relabels channels. Since z'_g = (Ez)_{g·o}, F_c(Tz) = Σ_h c'_h (Ez)_h
with c'_h = c_{h·o⁻¹}. Conservation for all z is equivalent to: for every
quartet type (12 types: 48 channels / 4) and every word w ∈ {0,1}^4,

Σ_j c'_{g h^j} E(w)_j = Σ_j c_{g h^j} w_j.

(Sufficiency: summing the local identity over quartets gives conservation.
Necessity: choose z non-zero in a single quartet.) This gives 12 × 16 linear
equations in 48 unknowns. Its exact rational null space is computed with
sympy.

Erratum (before any P2 run): the first committed draft stated the onsite
relabelling in the inverse direction and wrote c'_g = c_{g·o}. Corrected here.

Q must lie in the null space (sanity check).

## Extensions (budgeted)

- **k-update maps, k = 1..6** (the carrier frame cycle). T^k is not
  quartet-local, so the constraint is built from samples: for random Boolean
  z on an L = 5 lattice, each sample gives one exact integer row
  Σ_g c_g [N_g(T^k z) − N_g(z)] = 0 with N_g the channel totals. Any conserved
  charge must satisfy every sampled row, so a null space spanned by Q alone is a
  **proof** that no other linear charge is conserved by T^k. A larger sampled
  null space is only a candidate and must be confirmed separately.
- **Sublattice weights.** c_{g,σ} with σ = (x mod 2, y mod 2, z mod 2): 384
  unknowns on an L = 6 lattice, sampled the same way for k = 1..6.
- Budget: 2,000 sampled configurations per (k, family), densities drawn from
  {1/8, 1/4, 1/2, 3/4}. Exact integer arithmetic only.

## Decision rule

From `00-research-question.md`: a null space equal to span{Q} answers RQ2
"no" for that family. Any extra dimension is reported with its basis and
tested for conservation on 200 fresh random configurations at L = 7.

## Independent check (T2.3)

A second implementation builds the single-update constraints by brute force
from `model.edge_gate` and the Engine's own update on minimal one-quartet
configurations at L = 3, without using the derivation above. Both null spaces
must agree exactly.

## Deviations (logged after the run; critique S2.4)

1. **Decision rule.** F2.1 ("null space spanned by Q alone") never applies:
   every family has extra charges. The answer to RQ2 was therefore given by
   an added, unregistered criterion (the vector-representation test in
   `p2_exact.py` and `p2_representation.py`). That criterion is post hoc.
2. **Confirmation route.** Extra dimensions were confirmed by an exact
   invariant-subspace lower bound (`p2_exact.py`), not by the pre-registered
   "200 fresh configurations at L = 7". Lattice spot checks used 200
   configurations for k ∈ {1, 3, 6}, 20 for k ∈ {2, 4, 5} (uniform, L = 7) and
   100 (sublattice, L = 6).
3. **Bound used.** The sampled matrix gives dim(conserved) ≤ n − rank_p. The
   pre-registered shortcut (rank_p = n − 1 ⇒ only Q) was never triggered; the
   docstring of `p2_charges.py` describes that shortcut, and the general
   bound is what the results use.
4. **Bases.** Uniform-family bases are in `p2-exact/basis_uniform_k*.json`;
   sublattice classes are in `p2-structure/slot_classes.csv`, and their
   representation content in `p2-representation/`.
