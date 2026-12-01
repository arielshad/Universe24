# Loop 5 pre-registration — gates on larger face-edge blocks

> Approved to proceed by the owner (`research/approvals.md`). Committed
> before any loop-5 computation. Candidate laws only; nothing installed.

## Setting

The 16 channels on a face edge (8 at each endpoint) form a group
H = K ∪ hK of order 16 (generalised quaternion), with K the 8 channels
sharing a frame. A block gate acts on the slots {g j : j ∈ J} of a subgroup
J ≤ H that straddles the edge; covariance requires the gate to commute with
left multiplication by J. The straddling subgroups are four of order 4 (the
quartets of P4/P5, already screened), two quaternion subgroups Q8 (octets:
4 slots per endpoint) and H itself (16 slots). AGENTS.md rules 1–4 hold for
any such gate whose slot polynomial has degree ≤ 3: every monomial reads one
face edge and its target.

## Stage 0 — gate-independent certificate (all J × all o)

For J ∈ {Q8a, Q8b, H} and each onsite element o (48), solve over GF(2) for
φ: channels → Z₂³ and v ∈ Z₂³ such that every slot of every J-block shares
λ = (x mod 2) + φ(channel) and the relabelling shifts λ by v. A solution
proves that **every** J-gate, of any degree, keeps 8 non-interacting species
for that o. Such (J, o) are closed without a gate search.

## Stage 1 — constructive search (only (J, o) without a certificate)

If some (J, o) has no certificate, search for J-equivariant, count-preserving
gates with degree ≤ 3 (forward and inverse) that break the species, starting
from gates built from Fredkin-type controlled exchanges inside a block. Screen
them with the P5 measurements (U, M, S, exact P), then Stage B contract checks.
The search budget is fixed before running: at most 10,000 gates per (J, o).

## Decision rules

- RQ6 "no larger face-edge gate can break the species for this o" is proved
  for every (J, o) with a Stage 0 certificate.
- RQ6 "a fully coupled law exists" iff some Stage 1 gate passes A (S = 0,
  P = U, drift) and Stage B.

## Prediction

Certificates exist for most (J, o); for any (J, o) without one, a degree-≤3
gate that breaks the species is hard to find within the budget.
