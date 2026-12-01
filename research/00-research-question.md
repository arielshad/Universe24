# Research question

> Programme document (T0.1). Every claim in `03-results.md` traces back to a
> question numbered here. Drafted by the orchestrator agent on 2026-11-30;
> **awaiting research-manager sign-off** (gate G0). The falsifiability
> conditions below were committed before any P1–P3 evidence was generated.

## Programme hypothesis

**H0.** Physical regularities can emerge from one exact, reversible, local
integer rule with finite counted state: no real numbers, randomness, hidden
memory or runtime controller in the dynamics.

H0 cannot be proved by any finite programme. It is tested piece by piece:
each phase asks whether **the one fixed law** (`universe24/capacity-scatter48`,
tensor SHA256 `4dc70b58…b711`) reproduces one property under a declared
preparation and a pre-registered measurement. A negative answer is a result,
recorded in the ledger with the same weight as a positive one, and tied to
the law hash so it is never silently carried over to a replacement law.

## P0 — Retrofit (keep)

**RQ0.** Which quantitative statements currently made in `README.md` and
`docs/` reproduce exactly, from a clean checkout, under the current law?

- F0.1 — Any stated number that a script cannot reproduce exactly is removed
  from the ledger or corrected in the docs.
- F0.2 — Two independent runs of each evidence script must give the same
  `results_digest` (bit-for-bit; the Engine is exact integer arithmetic).

## P1 — Load distribution

**RQ1.** Relative to free transport with the same hops and turns, does the
capacity gate lower time-integrated concentration on a pre-registered,
held-out family of random localized preparations, and how does that depend on
initial density?

- F1.1 — For each density band, the claim "the gate favours dispersal" is
  rejected if the Wilson 95% lower bound of the improvement fraction is ≤ 0.5.
- F1.2 — The claim "the gate hinders dispersal" is rejected for a band if the
  Wilson 95% upper bound is ≥ 0.5.
- F1.3 — Bands where neither is rejected are reported as inconclusive.

Full protocol: `research/p1/preregistration.md`.

## P2 — Conserved momentum account

**RQ2.** Does the law admit a conserved charge that is linear in occupation,
translation invariant, and independent of the scalar Q — in particular a
vector-valued (momentum-like) one? If not, does one exist over the six-update
carrier cycle or with sublattice-dependent weights?

- F2.1 — If the exact null space of single-update conservation constraints is
  spanned by Q alone, the answer for single-update linear charges is **no**.
- F2.2 — The same rule applies separately for k-update maps, k = 1..6, and for
  charges with weights depending on (x mod 2, y mod 2, z mod 2).

Full protocol: `research/p2/formulation.md`.

## P3 — Large-scale propagation and isotropy

**RQ3.** Does a spreading cloud under this law become more isotropic than
under free transport, and does its cubic anisotropy shrink as the lattice and
cloud grow?

- F3.1 — Rank-2 isotropy is automatic for cube-symmetric ensembles, so the
  test statistic is the rank-4 anisotropy A4 (defined in
  `research/p3/observables.md`; 0 for an isotropic cloud).
- F3.2 — "The law isotropises relative to free transport" is rejected if
  |A4_law| ≥ |A4_free| at the final pre-registered time for any lattice size.
- F3.3 — "Anisotropy shrinks with scale" is rejected if |A4_law| at the final
  time does not decrease monotonically across L = 15, 31, 63.

Full protocol: `research/p3/observables.md`.

## Scope

In scope: measurements of the single built-in law; exact algebra on its
tensor; prepared initial data sealed before evolution.

Not in scope: changing the law (any proposal goes through `CONTRIBUTING.md`
and receives a new law ID); Lorentz invariance proofs; metric or Einstein
dynamics; quantum interpretation; species identification. These stay
"unestablished" in `docs/PHYSICS.md` unless a later phase targets them.

## Disclosure

Agents drafted this document, the code and the analyses. See
`ai-disclosure.md`. Pattern: **agent proposes → human verifies → only
source-backed output merges.**
