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
