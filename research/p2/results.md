# P2 results — conserved linear charges and exact decoupling (T2.4)

> Evidence: `research/evidence/p2-charges/` (sampled upper bounds),
> `p2-exact/` (exact lower bounds and vector test), `p2-structure/`
> (interpretation, checked on the Engine). **Awaiting PhD 3 review and gate G2.**

## Answer to RQ2

**No.** The law has no conserved linear, translation-invariant charge with a
vector (momentum-like) component, for any number of updates k = 1..6. The
charges it does conserve reveal a structural fact not recorded anywhere in the
repository: **the 48-channel law is a disjoint union of non-interacting
subsystems.**

## Exact counts

Upper bound: sampled rank over GF(2³¹−1), 2,000 random states per family.
Lower bound: exact rational invariant-subspace construction. The two agree
everywhere, so each count is exact.

| Family | k = 1 | k = 2 | k = 3 | k = 4 | k = 5 | k = 6 | Vector component |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Uniform weights c_g (48 unknowns) | 2 | 2 | 6 | 2 | 2 | 6 | none (multiplicity 0) |
| Sublattice weights c_{g,σ}, σ = x,y,z mod 2 (384 unknowns, L = 6) | 8 | 8 | 24 | 8 | 8 | 24 | not tested |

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
   every update and returns after three. Under 2O they span two copies of
   the trivial plus 2-dimensional E representation, with no vector part.
3. **Eight parity subsystems (even L).** With slot labels (channel, x mod 2,
   y mod 2, z mod 2), the 384 slots split into 8 invariant classes of 48 (4
   per coset). Each class holds 6 channels at every node. On even L the law is
   **8 non-interacting subsystems**: the capacity gate only ever couples slots
   of the same class. On odd L the parity labels clash only at the periodic
   seam. Class counts are conserved for every tested bulk evolution at L = 9,
   and changed in 20/20 random states at L = 7 once occupation crossed the
   seam.

## Consequences

- No candidate momentum exists within linear charges of this law. A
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
