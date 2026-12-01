# Critique of loops 1–3 (P4, P5, loop 3)

> Critic agent, zero-trust review. Scope: the artefacts added after
> `research/04-critique.md` was closed (commit `dd80a06`) up to loop 3
> (commit `f227088`), plus ledger rows C24, C25, D1–D8. Loop 4 (`loop4/`,
> `p6-candidate-long`, D9) appeared on the branch during the review. It is
> **not reviewed**, except where it changes a reviewed row (D5).
> I judged only the committed files. Severity: **S1** = must be fixed before
> the claim stands; **S2** = should be fixed, or the claim narrowed;
> **S3** = minor.
> Nothing here signs a gate.

## What I checked (all from the repo root, no committed file changed)

| Check | Result |
| --- | --- |
| `harness.py` on the 9 new evidence directories and on all directories | all pass (rc 0 once `p6-candidate-long` was committed) |
| `p0_reproduce.py` rerun in a scratch copy of HEAD | 26/26, digest `a88a1fff…` identical |
| Pre-registration before evidence (`git log --stat` plus `env.json` `timestamp_utc`/`git_head`/`git_dirty`) | holds for P4, P5 and loop 3; every run came from a clean committed tree (table below) |
| `R_{ab} = R_a R_b` for all 48² pairs (needed by `drift()`) | true |
| `candidate_tensor(CURRENT)` vs installed tensor | same `dynamics_fingerprint`. The full `fingerprint` differs only because the gear names differ (`cand_g` vs `load_g`) |
| `candidate_sector_map(CURRENT)` vs `model.sector_map`, L = 4, 5 | identical |
| `uniform_rows`/`sublattice_rows`: exact U, P vs sampled dynamical bounds (L = 4, 200/700 states) on 12 random P5 candidates across gates | 12/12 equal |
| `drift()` vs simulated lone carriers, 5 candidates × 48 channels, both σ and σ³ | 0 mismatches |
| `candidate_tensor` for 3 non-base gates (720–1,344 monomials): Engine vs oracle and rewind, L = 4 | pass |
| Exact rational P for **all 224** P4 candidates with U < 4 | all equal to the GF(p) bound; minimum 4 |
| Twisted-parity structure (D7): exact null space for (10, 13), and for 40 random P = 4 candidates from `p5-exact` | 40/40: 4 disjoint 0/1 classes of 96, of the form `x mod 2 ⊕ φ(g)` mod (1,1,1) |
| T² sublattice bound and a direct independence test for (10, 13), L = 6; T² bound for 8 random P5 best candidates | **8 period-2 classes**; see L1.1 |
| `holm`, `t_quantile_975(15)`, sign test | correct (2.13145) |

| Loop | Pre-registration commit | First evidence run (`git_head`, time) |
| --- | --- | --- |
| P4 | `101427b` 08:17:46 | `p4-screen` at `db8b20e`, 08:19:16; Stages B/C (post hoc) at `10f7cc6`, 08:25:03 |
| P5 | `bfa535f` 08:25:30 | `p5-screen` at `9200424`, 08:26:36; `p5-exact` at `3d526cd`, 08:39:48 |
| Loop 3 | `1864c32` 08:27:27 | `p0-controls` 08:28:40, `p2-other-L` 08:39:13, `p1b-sweep` 08:43:32, `p3c-long` 08:47:27 |

## Strengths

- **The template is a faithful generalisation, and in one sense a complete
  one.** The 8 edge roots are exactly the order-4 lifts of the 180° rotations
  that reverse e_x. All 48 right-multiplications are every 2O-equivariant
  onsite permutation. The σ-commuting gates are not just a convenience: once
  translation invariance is added, the element g h g⁻¹ maps a quartet onto
  itself shifted by one slot, so 2O covariance forces σ-commutation. Excluding
  a1 ∈ {0, 2} loses nothing, because those lone carriers never leave their
  node and so fail the drift criterion anyway.
- **The constraint rows are correct.** I re-derived them. For a charge c,
  conservation means Σ_g c[g o⁻¹] E_g = Σ_g c[g] w_g for every quartet word.
  The rows encode exactly this, with the right neighbour parity class. The
  dynamical cross-check agreed in 12/12 cases.
- **"0 pass" is exact.** U and M come from rational null spaces, and drift
  uses integer arithmetic. No candidate has M ≥ 1 together with S = 0
  (`M_ge_1_with_S0 = 0`), so S = 0 forces U = 1. For the 1,504 U = 1
  drifting candidates the rational P is in {4, 36}, never 1. The argument in
  `p5_exact.py:5-9` is sound.
- **The positive controls work.** The P4 screen reproduces U = 2, M = 0,
  P = 8 for the current law. The P5 base gate reproduces P4 for all 384
  (h, o).
- **Provenance is clean.** Every run came from a clean commit after its
  pre-registration. The P4 Stage B/C extension is labelled "deviation 1" in
  `p4/results.md` and in the `p4_finalists.py` docstring. Wrong predictions
  are scored openly (P4 ×2, P5, P3c).
- **The package was not touched.** Nothing under `universe24/`, `docs/`, the
  README or AGENTS.md changed after `dd80a06`. There is no CLI or runtime
  switch. The candidates live only in `research/experiments/candidates.py`.
- **Loop 3 is pre-registered properly.** It states the primary tests, the
  family-wise correction and the decision rules before any data. P1b uses
  fresh seeds. P2-L closes S2.1 cleanly (30/30 bounds equal).

## Answers to the seven questions

1. **Is each design appropriate?** P4 and P5 Stage A: yes, for linear
   charges at k = 1 with weights of period ≤ 2. But the pass rule ignores
   period-2 (k = 2) species, which turn out to decide the subsystem count
   (L1.1). P1b: a reasonable design, but it is not a replication, because it
   moved from odd L (7, 9) to even L (6, 8) (L3.3). P3c: the primary
   statistic does not contrast the law with free transport (L3.2).
2. **Are criteria clearly defined?** Mostly. Pass A (S = 0, P = U, drift)
   is the right k = 1 definition: P includes the U uniform charges, so P = U
   means no extra parity charge. P4's wording "nonzero drift" differs from
   the code's "every channel drifts". This does not matter (L1.5).
3. **Validity threats?** P4 and P5 have three:
   - The 4-versus-8 misreading of the parity structure (L1.1).
   - Upper bounds used as lower bounds for "every candidate ≥ 4" (L1.3,
     L2.2).
   - A non-proof offered as the mechanism (L2.3).

   P3c measures r⁴-weighted anisotropy, which is dominated by the front. D5
   rests on 8 candidates, all with h = 10, compared with a current-law value
   from a different run.
4. **Missing controls?**
   - Planted-effect (power) controls for the P1 and P3 pipelines.
   - A control for `candidates.rank_mod_p`. The screens use this function,
     but the controls test `p2_charges.rank_mod_p`.
   - A k = 2 check in P5.
   - A paired same-seed comparison with the current law for D5 (loop 4 now
     does this for one candidate).
5. **Reproducible?** Yes. The manifests verify, P0 reproduced bit for bit,
   and every spot check I ran matches. The cross-version CI digest (Python
   3.11/3.12 against evidence made on 3.13) is untested (X.4).
6. **What would a reviewer criticise?**
   - "Halves the parity subsystems" is wrong: there are 8 alternating
     species, not 4 (L1.1).
   - "RQ3: No" contradicts the pre-registered F3.2 on the P3c data (L3.1).
   - D7 has no artefact (L2.1).
   - D2 claims k ≤ 6 for 32 candidates, but only 8 were sampled (L1.2).
   - Conjecture C-P5 is extrapolated from a template that uses 4 of the 16
     face-edge slots that AGENTS.md allows (L2.3).
7. **What would strengthen it?**
   - A gate-independent certificate (sketched under L1.1). It turns
     "P ≥ 4 / 8 species" from an exhaustive screen into a proof for all
     1,504 possible passers.
   - A bulk-sensitive isotropy statistic.
   - Odd-L fresh seeds for P1b.
   - A screen of face-edge octet gates (degree ≤ 3) as the first test of
     C-P5.

## Threats

### Loop 1 (P4)

**L1.1 — S1. The best candidates are 8 non-interacting subsystems (6 channels per node), not 4 × 12. "Halves the number of parity subsystems" is false.**
Affects: D3 (second half), D7, `p4/results.md:21-25` (result 2),
`p4/results.md:74-81` ("halves the number of parity subsystems"),
`p5/results.md:23, 27-35` ("4 species", "mod (1,1,1)").

*Problem.* The evidence already contains the warning sign.
`p4-finalists/stage_c_bounds.csv` shows sublattice bounds of 4 at odd k and
**8 at even k** for all 8 candidates, and `p4/results.md:25` reports this
without interpreting it. For (10, 13) at L = 6 I took the 8 period-2 classes
(exact 0/1 classes of 48 slots each), then compared two random states that
agree only on class k. After one update they agree exactly on class 7 − k,
whatever the other slots hold, for all 8 classes. So the content of a class
is a closed dynamical system with a label that flips by (1,1,1) every
update. The four static classes "mod (1,1,1)" are each the union of two
independent alternating subsystems.

On even L the coupled candidates are therefore exactly as decoupled as the
current law (8 × 6 channels per node; C18). The difference is that their
labels alternate in time while the current law's are static. The T² bound
is also 8 for 8/8 randomly drawn P5 best candidates across gates. P5
computed no k ≥ 2 bounds at all.

*Gate-independent certificate (my check, not committed).* For each (h, o),
solve over Z₂³ for φ with:

- φ(g h) = φ(g) ⊕ e_axis(g)
- φ(−g) = φ(g)
- φ(g o⁻¹) = φ(g) ⊕ (1,1,1)

If a solution exists, every quartet is homogeneous in the label
λ_t = (x mod 2) ⊕ φ(g) ⊕ t(1,1,1). Then *any* count-preserving permutation
gate conserves each of the 8 species separately. A solution exists for 176
of the 384 (h, o), and these include the (h, o) of **all 1,504** possible
passers. This proves "≥ 8 period-2 species" for every possible passer and
every gate.

*Acceptance.*
- Commit a script and an evidence directory that compute (a) the T²
  sublattice dimension, exactly or as a certified bound, for the candidates
  named in D3/D7, and (b) the certificate above for every claimed candidate.
- Reword D3, D7, P4 result 2, the "Best proposal" paragraph and the P5
  mechanism along these lines: on even L there are 8 non-interacting
  subsystems with period-2 labels. The gain over the current law is the
  coupling of the 2T cosets, which matters on odd L, plus a time-alternating
  rather than static split.
- Remove "halves the number of parity subsystems".

**L1.2 — S1. D2 claims "only Q conserved, k ≤ 6" for 32 candidates, but k ≥ 2 was checked for 8 of them, all with h = 10.**
Affects: D2, `p4/results.md:18-20`.

*Problem.* `p4_finalists.py:112` runs Stage C on `sorted(b_pass)[:8]`.
Those are (10, ·) only: the tie-break by label picks the lowest h. The other
24 candidates (h = 12, 26, 31) have k = 1 only. D2 also rests on Stage B,
which is post hoc, but D2 is not marked post hoc (D5 is).

*Acceptance.* Either run the k = 1..6 sampled bounds for all 32, or reword
D2 to: "U = 1 exact for 32; k ≤ 6 by sampled bound for 8 (h = 10)". Add
"*(Stage B post hoc)*" to D2.

**L1.3 — S2. D1/D3 "every candidate ≥ 4 parity invariants / 0 pass" cite only `p4-screen`, whose P is a GF(p) upper bound. That bound points the wrong way for a "≥" claim.**
Affects: D1, D3, `p4/results.md:21-23`.

*Problem.*
- `candidates.py:179-198` computes a rank over GF(p). The GF(p) rank is at
  most the rational rank, so `P_upper` is at least the true P. A minimum
  over upper bounds is not a lower bound.
- "Exactly 4 for the 32 best" was written in `p4/results.md` (commit
  `3ddef05`, 08:32) before any exact computation existed. `p5-exact` ran at
  08:39 and is not cited by D1 or D3.
- I computed exact rational P for all 224 P4 candidates with U < 4. All
  equal the bound and the minimum is 4, so the claims are true. They are
  just not evidenced as stated.

*Acceptance.* Commit the exact P for all 384 (or the L1.1 certificate). Cite
`p5-exact` and the new evidence in D1 and D3.

**L1.4 — S2. D5 (2× isotropisation) is only partly fixed by loop 4.**
Affects: D5, `p4/results.md:55-73, 78-79`.

*Problem.* The current ledger row is scoped "at T = 12 … transient (D9)",
which is good. Four problems remain:
- All 8 measured candidates have h = 10 (L1.2).
- The current-law reference is hard-coded from P3b
  (`p4_finalists.py:137`), with different seeds, so the comparison is
  unpaired and has no interval for the ratio. The intervals do not overlap,
  so the difference at T = 12 is probably real; "about twice" is 1.7–1.9×.
- "Isotropise" overstates a transient Δ|A4| of about 0.007.
- `p4/results.md:78-79` ("doubles the measured isotropisation") is
  unscoped.

*Acceptance.* Scope the "Best proposal" text to "at T = 12, p = 1/2,
L = 32, h = 10 candidates". Cite D9 (paired, one candidate) as the
comparison of record.

**L1.5 — S3.** `p4/preregistration.md` "nonzero drift" versus the code's
`all_channels_drift`. This is immaterial: exact P rules out passes under
either reading. Align the wording.

**L1.6 — S3.** Stage B checks the contract by test: 20 states, 30 updates,
L = 5 and 6. It is not a proof of positive domain or inverse for all states.
That is fine for a proposal, but `CONTRIBUTING.md` asks for an argument. I
confirmed that the tensor template also works for 3 non-base gates (Engine
equals the oracle, exact rewind).

**L1.7 — S3.** S = U − 1 − 3M counts every non-Q, non-vector charge,
whatever its irrep, not only "scalar" charges. Rename it to "spurious
charges" or report the irrep decomposition.

### Loop 2 (P5)

**L2.1 — S1. D7 (twisted parity) has no artefact.**
Affects: D7.

*Problem.* D7's evidence column is `p5/results.md`, which is prose. No
script computes φ, and no evidence directory contains it. Rule 11 and the
ledger header ("nothing appears here without an artefact") are violated. My
recomputation supports the static mod-(1,1,1) form for (10, 13) and for 40
of 40 sampled P = 4 candidates. The form is still incomplete (L1.1).

*Acceptance.* Commit the certificate script and evidence. List φ per
candidate, or φ per (h, o) with a gate-independence argument. Restate D7
with the period-2 label.

**L2.2 — S2. D6 says "no candidate is free of parity invariants", which is more than was proved.**
Affects: D6, `p5/results.md:14-18`.

*Problem.* What is exact: 0/24,576 pass, and P ∈ {4, 36} for the 1,504
possible passers. For the other 23,072 candidates P is a GF(p) upper bound,
so P = U is not excluded exactly. There are 96 (h, o) pairs for which no
twisted-parity φ exists in my construction (all with U ≥ 3), so the
mechanism does not cover them either.

*Acceptance.* Reword D6 to: "no candidate passes Stage A (exact); every
possible passer keeps ≥ 4 (k = 1) / 8 (period-2) parity species". Otherwise
certify P > U for all candidates.

**L2.3 — S2. The "why the template cannot break it" argument is not rigorous, and conjecture C-P5 rests on a narrow template.**
Affects: `p5/results.md:37-42`, C-P5, `05-limitations-next-steps.md` (S3
entry).

*Problem.*
- g and −g having the same direction gives only one of the three conditions
  under L1.1 (φ(−g) = φ(g)). The other two depend on (h, o), and the static
  form fails for 96 of the 384 pairs. So the argument "proves" too much.
- The correct statement is that once the quartets are λ-homogeneous, *any*
  count-preserving gate is irrelevant.
- The sentence "a gate can only move a carrier between those slots or
  across the edge" is a property of the quartet template, not of AGENTS.md.
  Rule 4 allows a monomial to read a whole face edge (8 channels at each
  endpoint, rule 9), and such a gate could move a carrier into a channel
  with a different φ class.

*Acceptance.* Replace the paragraph with the certificate statement. Name
face-edge octet and 16-slot gates (degree ≤ 3, 2O-covariant) as the first
untested family for C-P5.

**L2.4 — S3.** "Fully coupled" here means no linear charge at k = 1 with
weights of period ≤ 2. Quadratic charges and other wavevectors are
untested. Say so next to D6.

**L2.5 — S3 (observation).** All 1,504 possible passers have the same
velocity set, with A4 = −4/15 (`p5-screen/candidates.csv`). Even a
fully coupled member of this template would inherit the body-diagonal
carrier geometry. This supports the D9 reading and should be stated.

### Loop 3

**L3.1 — S1. The ledger's "RQ3: No" contradicts the pre-registered F3.2 on the P3c data and rests on a front-dominated statistic.**
Affects: `03-results.md:82-85` (RQ3), C25.

*Problem.* F3.2 (`00-research-question.md`) rejects "the law isotropises
relative to free transport" only if |A4_law| ≥ |A4_free| at the final time.
In P3c, δ < 0 at every mark, including t = 28: −0.0011, CI (−0.0015,
−0.0008) (`p3c-long/summary.json`). So F3.2 is *not* rejected. The effect
is small and shrinking.

`p3/results.md:111` asserts that "the outer front … dominates the rank-4
moment", but nothing measures it. The response is a signed difference field
with r⁴ weighting, so it cannot show whether the bulk isotropises.

*Acceptance.*
- Rewrite RQ3 to report the F3.2 outcome. Suggested wording: "relative to
  free transport, marginally yes at every t ≤ 28 (δ CI < 0), shrinking
  tenfold; absolute anisotropy grows toward the body-diagonal value; F3.3
  only tested in the ballistic regime".
- Add "δ still significantly negative at t = 28" to C25.
- Either measure a bulk-sensitive statistic (A4 inside R_g, or a radial
  shell decomposition) or scope "transient" to the r⁴-weighted A4.

**L3.2 — S2. The P3c primary test cannot speak to the law.**
Affects: C25 (and, by inheritance, D9).

*Problem.* The primary, |A4_law(28)| − |A4_law(7)|
(`loop3/preregistration.md:30`, `p3c_long.py:134`), is driven by free-flight
kinematics. A4_free moves the same way, from −0.096 to −0.245. Its
rejection says nothing about the law. "Transient" is supported only by the
secondary δ(t).

*Acceptance.* Say this in `p3/results.md`. In future pre-registrations, use
the paired δ(t) trend, or δ(t)/|A4_free(t)|, as the primary.

**L3.3 — S2. P1b is not a replication of the condition that produced "hinders".**
Affects: C24, `05-limitations-next-steps.md` ("dropped", "P1 on even L:
done").

*Problem.* P1 used L = 7 and 9 (`p1/preregistration.md:20`). P1b uses
L = 6 and 8, where the law is 8 static subsystems with no seam (C18). That
is a structurally different system. The drop is still justified, because
P1's own Holm-adjusted p was 0.085. P1b also has good precision: the
worse-fraction CI at p = 1/4 is about 0.44–0.54, which excludes P1's 0.56.
But "dropped" is a statement about even L.

*Acceptance.* Have C24 and 05 say "not replicated on even L; the odd-L
nominal effect was never significant after Holm". Report the CI. Optionally
run odd-L fresh seeds.

**L3.4 — S2. The positive controls do not meet the acceptance criterion of S2.17 that they claim to close.**
Affects: S2.17 closure (`05-limitations-next-steps.md`, "14/14").

*Problem.* `04-critique.md:526` asks for controls that "show the statistics
detect a planted effect". `p0_controls.py` checks only closed-form
identities: concentration, A4 of point sets, sign test and Wilson at
50/100 and 80/100. Missing:
- A planted dispersal or isotropisation effect pushed through
  `run_case` / the P3b pipeline.
- Coverage of `holm` and `t_quantile_975`. Both are correct by my check.
- Coverage of `candidates.rank_mod_p`, which the P4/P5 screens use. The
  rank control (`p0_controls.py:75`) tests `p2_charges.rank_mod_p`.
- Coverage of `uniform_rows`, `sublattice_rows` and `drift` beyond the
  single current-law point.

*Acceptance.* Add at least one planted-effect control per statistical
pipeline, plus a control for `candidates.rank_mod_p`, or mark S2.17
"partly closed".

**L3.5 — S3.** The P3c Engine check covers only the background state A of
seed 0 (`p3c_long.py:106-117`, not the ball state B), and the run does not
stop if the check fails (`:123, :143`). It is immaterial here: the flag is
true, and oracle equality is established elsewhere. Make it check B and
abort on failure.

**L3.6 — S3.** The `p2-other-L` seed rule (`+ 10L + classes`) differs from
the pre-registered "`+ 10L + k` style". Immaterial; note it as a deviation.

### Cross-cutting

**X.1 — S2. The docs and the ledger contradict each other.**

| Where | Stale or contradicting statement |
| --- | --- |
| `03-results.md:74` (RQ0) | "20/20" versus 26/26 in `p0-reproduction` and 159 audited statements |
| `05-limitations-next-steps.md:10` (G0 row) | "20/20" |
| `HANDOFF.md:14` | "20/20" |
| `HANDOFF.md:17` | omits C25 |
| `HANDOFF.md:53-54` | lists P3c and P1b as open |
| `05-limitations-next-steps.md:55-56` | "an edge root or onsite turn outside 2T would couple all 48 channels" contradicts D3 (and L1.1) |

R21–R26 also map to no ledger claim ID.

*Acceptance.* Update these rows. Map R21–R26 to C-IDs.

**X.2 — S2. Tension with AGENTS.md rule 11.**

*Problem.* Rule 11 says experiment scripts "only prepare inputs and
measure the one law". `candidates.py` builds Engine tensors for alternative
laws and evolves 24,576 of them. The work honours the package-level rules:
nothing in `universe24/`, no CLI or menu, proposals only. But the literal
rule is breached, and the preregistrations do not record a waiver.

*Acceptance.* The research manager records an explicit waiver or amends
rule 11. Agents cannot sign this.

**X.3 — S3.** `harness.py verify` raises a traceback, instead of reporting
a failure, for an evidence directory without a manifest. I saw this while
`p6-candidate-long` was uncommitted. `verify` also checks only internal
consistency, so editing a file together with its manifest passes. CI
re-derives only P0.

**X.4 — S3.** CI compares the P0 digest on Python 3.11 and 3.12. The
committed evidence was made on 3.13, and the digest reproduced on 3.13
only. Cross-version stability is untested until CI runs. The workflow
change also still needs maintainer review, as already flagged.

**X.5 — S3.** The D rows carry no candidate-law identifier. They should
give the template (h, o, gate) and, where one exists, the tensor SHA256 from
`p4-finalists/stage_b.csv`. The ledger header's tensor SHA256 applies only
to the installed law.

**X.6 — S3.** RQ0 audit: 23 of its 29 previously uncovered statements are
still covered only by the check script in the audit's appendix, not by
P0/CI. R25 counts monomials with more than one nonzero offset, but does not
check that the single offset is a unit face vector of the target's own
face.

## Gap-closure table

| ID | Sev. | Claims | Required action | Acceptance criterion |
| --- | --- | --- | --- | --- |
| L1.1 | S1 | D3, D7, P4 result 2, "Best proposal", P5 mechanism | Compute the T² structure and the period-2 certificate; reword | Committed evidence shows 8 alternating species (or refutes it); no text claims 4 × 12 or "halves" |
| L1.2 | S1 | D2 | Sampled k ≤ 6 bounds for all 32, or narrow D2; mark post hoc | D2 states exactly what `p4-finalists` covers |
| L2.1 | S1 | D7 | Certificate script and evidence directory | D7 cites a manifest-verified artefact |
| L3.1 | S1 | RQ3, C25 | Report F3.2 on P3c; scope "transient"; optional bulk statistic | RQ3 text agrees with F3.2 and with δ(28) CI < 0 |
| L1.3 | S2 | D1, D3 | Exact P for all 384 (done by me in a scratch run: all equal) committed; cite `p5-exact` | D1/D3 evidence includes exact lower bounds |
| L1.4 | S2 | D5 | Scope "Best proposal" text; cite D9 as paired comparison | No unscoped "doubles" |
| L2.2 | S2 | D6 | Reword to "no candidate passes A; every possible passer ≥ 4 / 8" | Wording matches `p5-exact` |
| L2.3 | S2 | C-P5, P5 mechanism | Replace the argument with the certificate; name face-edge octet gates as the next test | No argument stronger than its proof |
| L3.2 | S2 | C25, D9 | Note that the primary is driven by kinematics; future primary = paired δ trend | Stated in `p3/results.md` |
| L3.3 | S2 | C24, 05 | Scope to even L; report the CI; optional odd-L rerun | No "dropped" without "on even L" |
| L3.4 | S2 | S2.17 closure | Planted-effect controls; control for `candidates.rank_mod_p` | Each statistical pipeline detects a planted effect |
| X.1 | S2 | RQ0, HANDOFF, 05 | Update the stale rows; map R21–R26 | No contradiction between ledger, 05 and HANDOFF |
| X.2 | S2 | P4, P5 | Waiver or rule amendment by the research manager | Recorded human decision |
| L1.5–L1.7, L2.4, L2.5, L3.5, L3.6, X.3–X.6 | S3 | various | As listed above | As listed above |

---

## Closure log (orchestrator response)

The critique above is the critic agent's text, unchanged.

| Threat | Action | Evidence | Status |
| --- | --- | --- | --- |
| L1.1 | Confirmed. The best candidates are 8 non-interacting species (6 channels per node) swapping pairwise each update, not 4 × 12. GF(2) certificate for all 384 (h, o): 224 have species, all 32 pairs behind the possible passers with v = (1,1,1); oracle check with 3 gates. The current law is not of this form. D3, D7, P4 result 2, "best proposal" and the P5 mechanism reworded; D10 added | `experiments/p5_species.py`, `evidence/p5-species/` | closed |
| L1.2 | D2 narrowed to "exact k = 1 for all 32; sampled k ≤ 6 for 8 with h = 10; Stage B post hoc", and states that the sectors still do not interact | ledger D2 | closed |
| L2.1 | D7 now cites the certificate evidence | `p5-species` | closed |
| L3.1 | RQ3 and C25 now report P3b's F3.2 on the P3c data (law still more isotropic than free transport at every t, advantage shrinking tenfold). The outer-front explanation is labelled an unmeasured hypothesis | ledger RQ3, C25; `p3/results.md` | closed |
| L1.3 | Exact P for all 384 P4 candidates committed; all equal the upper bound (min 4) | `evidence/p4-exact/` | closed |
| L1.4 | D5 scoped (post hoc, unpaired, h = 10 only) and tied to D9 | ledger D5 | closed |
| L2.2 | D6 reworded to what `p5-exact` proves | ledger D6 | closed |
| L2.3 | The "why the template cannot break it" argument is withdrawn; the screen carries the claim. Face-edge gates on up to 16 slots named as the next family (loop 5, proposed) | `p5/results.md`, `05-limitations-next-steps.md` | closed |
| L3.2 | Kinematic dominance of the P3c primary noted; paired δ trend named as the informative statistic | `p3/results.md` | closed |
| L3.3 | C24 scoped to even L; odd-L rerun listed as optional | ledger C24, 05 | closed |
| L3.4 | Planted-effect controls added (Holm sign-test pipeline detects a planted 60% band and keeps planted nulls; `candidates.rank_mod_p` recovers a planted dimension; screen builder reproduces U = 2). 17/17 pass | `evidence/p0-controls/` | closed |
| X.1 | Stale "20/20" rows and loop outcomes updated in the ledger, 05 and HANDOFF | — | closed |
| X.2 | Recorded as a research-manager decision (waiver or amendment of AGENTS.md rule 11) | 05, HANDOFF | needs human |
| S3 items | Recorded in `05-limitations-next-steps.md` | — | recorded |
