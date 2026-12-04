# Loop 7 pre-registration — exhaustive solver searches (octets, onsite face)

> Committed before either search has ever run (critique L6.3). Owner
> instruction 2026-12-01 (`research/approvals.md`). Blocked until `ortools`
> can be installed; nothing below has been computed.

## Searches

Script: `research/experiments/p9_octet_cpsat.py`.

1. **Octets** (`--family octets`): every J-equivariant, count-preserving,
   injective map on the 256 words of each straddling Q8 block whose slot rule
   has degree ≤ 3 and sends a lone carrier across the edge.
2. **Onsite face** (`--family onsite-face`): the same on the 8 channels of
   one face at one node (cyclic group K, which contains the 90° turn a,
   outside 2T), composed with every crossing shift t (8) and onsite element o
   (48).

## Integrity rules

- An enumeration that hits the solution cap or does not finish is reported
  as incomplete and produces no evidence (the script exits non-zero).
- Positive controls must hold or the run fails: octets must contain all
  Fredkin-type gates (p7-fredkin); onsite face must contain all 128 loop-6
  onsite quartet gates.
- Every solution is re-verified in Python: bijective, count-preserving,
  equivariant under every element of the block group, inverse degree ≤ 3.

## Screen and decision rules (as in P4/P5)

For every interacting (non-linear) admissible gate and every (t, o) or open
o: exact U; GF(p) bound on P; for U = 1 the exact P; drift. **Pass A** ⇔
S = 0, exact P = U, all channels drift. Every Pass-A candidate then goes to
Stage B (tensor, 2O covariance, degree ≤ 3, strict support, Engine = oracle,
exact inverse, conservation, positive domain) and Stage C (sampled k ≤ 6
bounds). RQ8 "a fully coupled law exists among these gates" iff some
candidate passes A, B and C.

## Prediction

No candidate passes A in either family: the twisted-parity species survive
any gate whose moves stay inside one face (octets) or one node's face block.

## Amendment 1 (2026-12-04, before any complete run)

- **Attempt 1 stopped, no evidence.** The first octet run (`--family octets`,
  started 2026-12-04 12:10 UTC) was stopped after about 2 hours, before it
  finished. Its screen did not implement the rule above in full: it counted a
  pass only for U = 1 (missing S = 0 through U ≥ 4 with vector charges M),
  used the GF(p) bound on P where an exact P is required, and the onsite path
  had no drift check. Seen before stopping: 179 interacting admissible Q8_0
  gates screened under that incomplete rule, none passing. The partial
  directory was deleted; nothing from it is used.
- **Solution counts (enumeration-only probe, not evidence).** Q8_0: 800,
  Q8_1: 800, K onsite: 736, each OPTIMAL (complete) under the default cap.
- **Screen implementation.** `judge()` in `p9_octet_cpsat.py` applies the rule
  above: exact U, M when U ≥ 4, S, a GF(p) bound on P (p = 2,097,143,
  chunked elimination with exact float64 products), exact P whenever S = 0 and
  the bound exceeds U, drift. Exact ranks are sparse rational ranks
  (sympy DomainMatrix over QQ). The order of work changed, not the rule:
  every block is enumerated and its positive control checked before any
  evidence is written, then the screen runs on 4 processes.
- **Added control.** Every 100th screen, and every screen with S = 0, is
  recomputed with the loop-5/6 routines (`candidates.nullspace_exact`,
  `p8_crossing.vector_charges_fast`, `candidates.rank_mod_p` with
  p = 2³¹ − 1); any difference stops the run and deletes its evidence.
  Pre-run checks: 12/12 p7-fredkin rows and 12/12 p8-crossing rows
  reproduced; 24/24 fast-versus-slow screens identical; the chunked rank
  matched the reference on 60/60 random matrices.
- Python `ortools` was installed in this session; installing `python-flint`
  (a faster exact backend) was refused by the session's permission policy and
  was not pursued.
