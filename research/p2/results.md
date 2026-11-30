# P2 results — conserved linear charges and exact decoupling (T2.4)

> Evidence: `research/evidence/p2-charges/` (sampled upper bounds),
> `p2-exact/` (exact lower bounds and vector test), `p2-structure/`
> (interpretation, checked on the Engine). **Awaiting PhD 3 review and gate G2.**

## Answer to RQ2

**No translation-invariant momentum; one staggered vector charge.** The law
has no conserved linear, translation-invariant charge with a vector
(momentum-like) component for k = 1..6 (exact; for k ≥ 2 the count is proved
on L = 5, see Scope). With sublattice-dependent weights on even L, exactly one
conserved **vector** charge exists (found by the critic, S1.1, and confirmed
here). It is *staggered*: each component flips sign under a unit translation
along its own axis, so it is not a momentum. The charges reveal a structural
fact not recorded anywhere in the repository: **the 48-channel law is a
disjoint union of non-interacting subsystems.**

## Exact counts

Upper bound: sampled rank over GF(2³¹−1), 2,000 random states per family.
Lower bound: exact rational invariant-subspace construction. The two agree
everywhere, so each count is exact.

| Family | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 | k = 6 | Vector component |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Uniform weights c_g (48 unknowns) | 2 | 2 | 6 | 2 | 2 | 6 | none (multiplicity 0) |
| Sublattice weights c_{g,σ}, σ = x,y,z mod 2 (384 unknowns, L = 6) | 8 | 8 | 24 | 8 | 8 | 24 | 1 staggered triple (k = 1, 2, 4, 5); 3 (k = 3, 6); none translation-invariant |

The single-update constraint matrix built from the derivation in
`formulation.md` and the one built independently by brute force through
the Engine have identical row spaces (`p2-charges/summary.json` →
`single_update_bruteforce.row_spaces_identical_to_derived`). The natural
proxy c_g = R_g(1,1,1) violates the constraints, consistent with the known
collision counterexample.

## What the charges are

1. **Two decoupled sectors (any L).** The extra single-update charge is the
   occupation of the 24 channels in the binary tetrahedral group 2T, the
   unique index-2 subgroup of 2O. The edge root h, the onsite turn o and the
   turn T all lie in 2T. Quartets {g h^j} and the relabelling g → g·o
   therefore never leave a coset of 2T. Engine check: flipping every slot of
   one coset leaves the other coset's 30-update trajectory bit-for-bit
   unchanged at L = 7.
2. **Period-3 axis counts.** The four further charges at k = 3, 6 are the
   occupation counts per (coset, frame axis). The edge stage preserves a
   channel's axis and the turn cycles x → y → z, so each count is permuted
   every update and returns after three. Exact decomposition under 2O
   (`p2-representation/decompositions.csv`): the k = 1 space is A1 + A2 (the
   coset difference N_2T − N_odd is flipped by every element outside 2T); the
   k = 3 space is A1 + A2 + 2E. No vector (T1) part. (An earlier draft said
   "two copies of the trivial plus E", which was wrong; critique S2.2.)
3. **Eight parity subsystems (even L).** With slot labels (channel, x mod 2,
   y mod 2, z mod 2), the 384 slots split into 8 invariant classes of 48 (4
   per coset). Each class holds 6 channels at every node. On even L the law is
   **8 non-interacting subsystems**: the capacity gate only ever couples slots
   of the same class. On odd L the coordinate parities are inconsistent across
   the periodic boundary, so the classes exchange occupation only when
   occupation crosses it. Where it lies depends on the coordinate origin, so
   any evolution that never wraps (the P3 ball runs) is also 8 decoupled
   subsystems. Class counts are conserved for every tested bulk evolution at
   L = 9, and changed in 20/20 random states at L = 7 once occupation wrapped.
   The class decomposition is A1 + A2 + T1 + T2.
4. **The staggered vector charge (even L).** With class counts N_0..N_7
   (`p2-structure/slot_classes.csv` labelling), the triple
   P = C·N, C = [[1,1,−1,−1,1,−1,1,−1], [1,−1,−1,1,−1,−1,1,1],
   [1,−1,1,−1,1,−1,−1,1]] transforms by R_k under all 48 elements. It is
   conserved by the Engine for 12 updates at L = 6 and L = 8. P_x changes sign
   under x → x+1 while P_y and P_z do not (likewise for y and z), checked on
   the same states. It is a conserved "staggered polarisation", not a momentum: no
   T1 component survives translation invariance (exact).

## Scope

- k = 1: the local identities are independent of L, so the counts hold on
  every lattice (uniform family) and every even lattice (sublattice family).
- Lower-bound charges in W are conserved on every L (uniform) or every even
  L (sublattice).
- k ≥ 2: T^k is not quartet-local, so the sampled upper bound is proved on
  the sampled lattice only (L = 5 uniform, L = 6 sublattice). Repeating the upper bound at
  L = 3, 4, 7, 8 is open (critique S2.1).
- The vector test solves the exact equivariance equations; its result agrees
  with the independent character decomposition in every space (T1
  multiplicity 0, 0, 1, 3).

## Consequences

- No translation-invariant momentum exists within linear charges of this law. A
  stress-energy account would need nonlinear charges (S3.2) or a different
  law with its own law ID.
- "48 interacting channels per node" overstates the coupling. Locally, at
  most 6 channels per node can interact with each other. Statements about
  capacity feedback, halos or saturation apply within one class.
- The decoupling is a lattice artefact of the same kind as the spurious
  invariants of HPP-type lattice gases (FRI87, TM90 in
  `01-literature-matrix.md`). It should be considered before any
  hydrodynamic or isotropy claim (P3 uses odd L only).
- A future law that wants all 48 channels to interact needs an edge root or
  onsite turn outside 2T, which would also change the 2O covariance
  bookkeeping. That is a design question for the research manager, not a
  change made here.
