# Critique of loop 7 (exhaustive CP-SAT searches: octets, onsite face)

> Critic agent, zero-trust review. Scope: `research/loop7/preregistration.md`
> (with Amendment 1), `research/loop7/results.md`,
> `research/experiments/p9_octet_cpsat.py` and `p9_onsite_index.py` (and what
> they use from `p7_octets.py`, `p7_fredkin.py`, `p7_certificates.py`,
> `p8_crossing.py`, `p8_index.py`, `candidates.py`, `harness.py`),
> `research/evidence/p9-octet-cpsat/`, `p9-onsite-face-cpsat/`,
> `p9-onsite-index/`, the ignored full tables `runs/p9-*/screen.csv`, ledger
> rows D15 and D16, and the loop-7 parts of `05-limitations-next-steps.md` and
> `HANDOFF.md`. I judged HEAD `e3a48cf`. Severity: **S1** = invalidates a claim
> or the evidence; **S2** = should be fixed or disclosed; **S3** = minor.
> I changed no committed file. My checks ran from scratch scripts outside the
> repository; each construction is described so it can be reproduced. Nothing
> here signs a gate.

## What I checked (all from the repo root)

| Check | Result |
| --- | --- |
| `harness.py` on the three evidence directories | all pass: files match manifests, digests recompute (`2af1f583…`, `1624b359…`, `ba7884ef…`) |
| SHA256 of `runs/p9-octet-cpsat/screen.csv`, `runs/p9-onsite-face-cpsat/screen.csv` | `d1a5f11f…7f58`, `8e385aa5…6b88`: equal to each `summary.json` |
| `env.json` | `git_dirty: false` for all three; heads `64e4887` (octets), `b6b4b49` (onsite), `f3f0689` (index). `code_sha256` of `p9_octet_cpsat.py` (`83db6644…`), `p9_onsite_index.py`, `candidates.py`, `p8_crossing.py` equals the current files. No ortools version is recorded (L7.3) |
| Ordering | pre-registration `7692db6` (12-01 20:45); attempt 1 started 12-04 12:10 and was stopped; screen rewrite `82db91c` 14:17; Amendment 1 `64e4887` 14:51; octet run 15:11–18:15; onsite run 18:28–01:21; index script and write-up after. The amendment precedes every complete run. `build_model` is byte-identical between the pre-registration commit and the runs |
| Recount from the full tables | octets: 30,240 rows (Q8_0 19,440 = 540 × 36; Q8_1 10,800 = 540 × 20); pass A 0; U = 1 only in Q8_1 (2,176); every S = 0 row has (U, M, P_upper, P_exact, drift) = (1, 0, 8, 8, False); the 16 o are all in 2T; per o the 540 gates split 270/270 by drift, the split is by t, non-drifting U ∈ {1 (136), 3 (68), 6 (66)}, drifting U ∈ {3, 4, 12}; the 8 distinct non-drifting s all have trace 1 and lie outside 2T. Onsite: 144,384 rows, 376 gates × 384 (t, o), pass A 0, min U 2, S = 0 nowhere. Every number in `results.md`, D15 and D16 is supported |
| Fast-vs-slow control files | octets 2,452 = 303 sampled + 2,176 S = 0 − 27 overlap, all match, exact P 8 = 8 on every S = 0 row; onsite 1,444, all match |
| Re-enumeration with the project's `enumerate_block` (ortools 9.15.6755, one worker) | Q8_0 800, Q8_1 800, K 736, all OPTIMAL. For all 1,600 + 736 solutions, admissible / degree / inverse degree / plain flags equal `solutions.csv` row by row, so the order is the same as in the committed run |
| **Independent CP-SAT encoding** (mine; different from `build_model` in every constraint: explicit output bits per word and slot, equivariance as equalities `W(k·w)_{k·s} = W(w)_s` for every k in J, degree via integer ANF coefficients c_T (\|T\| ≤ 3) with f(w) = Σ_{T⊆w} c_T, injectivity as `AddAllDifferent` on integer image codes per weight class) | K onsite: 736 solutions, OPTIMAL, **the same set** as the project's enumeration. Octets: same sets too (note below the table) |
| Group facts, from `candidates.TAB` | [2O : ⟨a², x⟩] over all 48 x: 2 (16 x), 3 (16), 6 (12), 12 (4); never 1. a has order 8, a ∉ 2T, a² ∈ 2T. For contrast, the 12 order-4 elements **outside** 2T do generate 2O with a suitable x, so the bound depends on a² ∈ 2T (its image in O is a double transposition, and a double transposition plus any element of S₄ generates at most A₄ or D₄) |
| Coset argument (L7.7) | checked algebraically: with S = ⟨a², m·s⟩, cS·s⁻¹ = cS·m is a union of ⟨a²⟩-quartets and a keep (m = e) or swap (m ∈ a⟨a²⟩) gate maps the count on cS·m to the count on cS. The bound U ≥ [2O : S] is correct. Choosing any m in a⟨a²⟩ gives the same S |
| Keep/swap, recomputed with my own quartet test | 376 interacting admissible gates: keep 188, swap 188, neither 0 (as claimed). Over all 736 solutions: 192 are "neither", all with inverse degree 5 (L7.6) |
| **Onsite rows vs loop 6** | mapped each of the 128 loop-6 specs to its solution index (124 are interacting). For all 124 × 384 = **47,616** rows, (U, M, P_upper, drift, s) in `runs/p9-onsite-face-cpsat/screen.csv` equal `runs/p8-crossing/screen.csv` exactly. So `onsite_rows` reproduces the loop-6 rows that the loop-6 critic had validated against an oracle |
| **Independent lattice oracle** (mine: blocks built from `TAB`/`FRAMES` as a partition of (channel, node), gate table applied per block, crossing (c, x) → (c·t, x + n_c), relabel c → c·o⁻¹; 900 random states per screen on L = 4; U and P = nullity of the observed per-channel and per-(channel, parity class) changes over QQ; M = covariant triples inside the observed conserved space; drift = unwrapped displacement of one lone carrier over 24 updates on L = 6) | onsite: 16 screens (random, U = 2, U = 24) all equal the table in U, M, P_upper and drift. Octets: 12 screens, including **5 of the S = 0 near misses**: each gives U = 1, M = 0, P = 8 and net displacement (0, 0, 0); 7 random rows match too. (A first onsite try with 300 states gave P = 84 because 300 rows cannot reach rank 376; with 900 states everything matched) |
| `rank_mod_p_fast` | the float64 bound holds: p = 2,097,143 is the largest prime below 2²¹ and (p − 1)² · 2048 < 2⁵³; inner dimensions are ≤ 384. The chunked RREF update is correct (new chunk rows are zero on old pivot columns; `E − E[:, new_piv]·R` keeps old pivot columns because R is zero there). Against exact QQ rank: 40 random rank-deficient matrices (up to 1,500 × 200) at chunk sizes 1, 7, 64, 512, and six real 12,288 × 384 octet parity matrices (Fredkin gates): 0 differences |
| `nullity_qq` | sparse `DomainMatrix` rank over QQ, exact; used above as the reference |
| Pass A rule vs pre-registration | `judge()` computes exact U, M when U ≥ 4, S = U − 1 − 3M, a GF(p) bound on P, exact P when S = 0 and the bound exceeds U, and `bound == U ⇒ P = U` is valid because U ≤ P_exact ≤ P_upper (uniform charges lift to parity charges). Drift from s as in loops 5–6. This is the pre-registered rule, as amended. In practice the verdict rests on U, M and drift only: no onsite screen has S = 0, and every octet S = 0 screen fails drift and has exact P = 8 |
| Disclosures | attempt 1 and the prime change are disclosed accurately. Note only: the session scratchpad still holds a copy of attempt 1's partial Q8_0 `solutions.csv` (282 lines, 14:14 UTC) and the enumeration-probe arrays; nothing in the evidence uses them |
| Environment claim in `05` | the environment's setup script is `pip install -q ortools` (unpinned, see L7.3) |

**Octet re-enumeration with my independent encoding** (same constraints as the
K row, plus "some slot outside K is occupied in W({e})"): Q8_0 800 and Q8_1
800 solutions, both OPTIMAL (about 12 min each), and **both sets equal the
project's enumeration**. So all three "complete" lists are confirmed by a second
encoding.

## Strengths

- **The headline negative stands.** 0 of 174,624 is exact. I found no screen
  where the table is wrong, and the decisive quantities (U, M, drift) were
  reproduced by an oracle that shares nothing with the conservation rows
  except the group table.
- **The CP-SAT encoding is correct and complete for the stated family.**
  Möbius sign and the 163 degree equalities are right; left translation gives
  exactly the J-equivariant gates, and J-equivariance is necessary for a
  2O-covariant law (the block's stabiliser is cJc⁻¹); pairwise injectivity
  within weight classes is complete because count preservation separates the
  classes; `y[0] = 0` is implied by the count constraint at w = 0; the
  auxiliary variables are functionally determined, so solutions are not
  double-counted. The lone-carrier-crossing constraint can only remove gates
  that cannot pass A anyway (L7.5). An independent encoding gives the same
  736 onsite gates and the same 800 + 800 octet gates.
- **The integrity rules were implemented, not just stated.** Capped or
  failed enumerations exit before any evidence is written; both positive
  controls run before evidence; a failed fast/slow control deletes the
  directory; the screen applies the full pre-registered rule.
- **Linear algebra is exact.** I could not break `rank_mod_p_fast`, and the
  control compares two different primes with 0 differences on 3,896 screens.
- **Labelling is mostly careful.** Keep/swap and the index explanation are
  marked post hoc; "keep or swap" is stated as exhaustive, not proved; the
  near-miss structure is marked descriptive.
- **The index mathematics is right.** The coset argument is valid, the bound
  is tight for all 384 (t, o), and [2O : ⟨a², x⟩] ≥ 2 for all 48 x.

## Threats

### L7.1 (S2) — "an index argument explains every exhaustive failure so far" is false for D15

**Claims affected:** `05-limitations-next-steps.md` l.71–75 (next step 1).

The sentence cites D14 and D16 but says "every exhaustive failure". D15 is an
exhaustive failure that the index argument does **not** explain: 2,176 octet
screens reach U = 1, so every coset bound there is 1. They fail on drift and
on the twisted-parity count (exact P = 8). The proposed pre-search test
("compute that index; a family with index ≥ 2 for every choice cannot pass")
is correct as a *necessary* filter, but D15 is the counterexample to reading
it as sufficient. Loop-8 planning built on this sentence would discard the
only lesson D15 adds: in the octets, U = 1 is reachable and the obstruction
is drift plus P.

**Fix:** "explains the onsite failures (D14, D16)"; add that D15 shows index 1
is not enough: the octet U = 1 screens fail on drift and P = 8. Keep the index
test as a necessary pre-screen only.

### L7.2 (S2) — The committed controls never test the conservation rows or the drift of the new onsite family

**Artefact:** `p9_octet_cpsat.py` l.70–96 (`onsite_rows`), l.264–288
(`judge`), l.328–377 (`run_screen` control); `preregistration.md` "Added control".

- The fast-vs-slow control recomputes only the linear algebra. Both paths
  call the same `rows_for` / `onsite_rows` and the same `drift_of`, so a wrong
  row construction or drift would pass it.
- Both positive controls test enumeration membership only (Fredkin gates and
  loop-6 gates are among the solutions). Neither checks that a known gate gets
  its known U, M, P and drift.
- `onsite_rows` is new loop-7 code. The only end-to-end check cited
  (Amendment 1: "12/12 p8-crossing rows reproduced") ran from a session
  scratch script and is not in the evidence (see L7.9).

I found no error. My checks: all 47,616 loop-6 rows inside the onsite table
equal `runs/p8-crossing/screen.csv` exactly, and an independent lattice oracle
matches 28 screens (16 onsite, 12 octet, including 5 near misses). So the
claims hold, but the committed evidence does not show it.

**Fix:** add to the evidence (a) the loop-6 cross-check (124 interacting
loop-6 gates × 384 (t, o), compare with p8-crossing) as a committed CSV
summary, and (b) an oracle control like p8-crossing's: sampled-dynamics U and
P (≥ 400 states, or the bound is trivially loose) and a simulated lone-carrier
displacement for a fixed-seed sample, including every S = 0 screen.

### L7.3 (S2) — The "solver-proved complete" gate lists cannot be inspected, and the index evidence trusts the solver order

**Artefact:** `research/evidence/p9-*/` (no gate tables), `env.json` (no
ortools version), `p9_onsite_index.py` l.45–47; `05` l.83–84; environment
setup script.

- The 800 + 800 + 736 gates are not committed. `solutions.csv` lists only
  derived flags. Anyone who wants to check "complete" or reuse a gate must
  rerun CP-SAT (8–15 min per block) and trust that it returns the same list.
- The ortools version is not in `env.json`, and the environment installs
  `ortools` unpinned. "Single worker (deterministic)" holds per version, not
  across versions.
- `p9_onsite_index.py` re-enumerates and checks only `len(sols)`. It then
  assigns keep/swap by solution index to rows of the committed table. If a
  later ortools returned the same 736 gates in a different order, kinds would
  be attached to the wrong rows without any error. (Today the order is the
  same: my re-enumeration matched `solutions.csv` row by row.)
- `HANDOFF.md`'s reproduction log has no loop-7 rows, and the two screening
  runs were not repeated.

**Fix:** commit each solution's slot function as a 64-hex-digit string
(about 50 KB per block) or its SHA256 per row; record `ortools.__version__`
in `env.json` and pin it in the setup script; have `p9_onsite_index.py`
compare its re-enumeration with the committed list (or read the committed
list instead of re-enumerating); add loop-7 rows to the reproduction log, or
say they were not rerun.

### L7.4 (S3) — Two sentences claim more than the data

**Claims affected:** `results.md` l.47 and l.54; D15 ("conserve only Q").

- "the law can be made to conserve only the total count" (l.47) and D15's
  "screens that conserve only Q (U = 1)": the same screens conserve 8
  independent parity-class charges (exact P = 8). The next clause says so, but
  the sentence is self-contradictory as written. Say "conserve no
  translation-invariant linear charge except Q".
- "**No, and it could not have been yes.**" (l.54) is in the answer to the
  pre-registered question but rests on the post-hoc keep/swap analysis. It is
  a computer-checked statement about the 376 enumerated gates (keep/swap
  checked on all of them, plus the algebraic coset bound), not an a-priori
  impossibility. Put "(post hoc, by exhaustive check of the 376 gates)" next
  to it, or move it into the "Why" subsection.

### L7.5 (S2) — The scope of "searched to exhaustion" is broader in prose than in the code, and H16 is missing from the unsearched list

**Claims affected:** `results.md` l.87–90 ("every degree-≤ 3 gate on a
straddling octet and on one node's face block"); `05` l.76–79 (next step 2);
D15.

The searched families are: (i) one J-equivariant octet gate, then relabel by
an *open* o (o with a Stage-0 certificate skipped), with the lone carrier
forced across the edge; (ii) one K-equivariant face gate, then a pure crossing
shift t, then relabel by o. Not covered: two-stage updates that combine an
octet or quartet edge gate with a nontrivial face gate, crossings other than a
pure shift, and the 16-slot face-edge block H itself. H16 was only sampled
(D12: 300 weight-indexed gates; D13: 56 Fredkin gates). Yet `results.md` and
`05` list as unsearched only "onsite blocks mixing frames" and "J ⊄ H". A
reader would conclude that every subgroup of H is done.

The lone-carrier-crossing constraint is harmless, but this is not stated: if a
lone carrier stays in K, it stays at its node forever (each channel is on the
root side of its own block), so it cannot drift and the screen fails A.

**Fix:** state the two update templates in the scope sentence and in D15/D16.
Add H16 (exhaustive degree-≤ 3, 2¹⁶ words) and two-stage edge-plus-face
templates to the unsearched list. Add one line on why requiring a crossing
lone carrier loses no passing gate.

### L7.6 (S3) — "Keep or swap" is false without the inverse-degree condition

**Claims affected:** `results.md` l.78–79; `05` l.80–81 (next step 3:
"prove keep or swap … from the gate axioms").

Among all 736 forward-degree-≤ 3 K-gates, 192 are neither keep nor swap; every
one has inverse degree 5 (the admissible 384 are 192 keep and 192 swap,
including 8 linear). So any proof must use inverse degree ≤ 3. That is a real
requirement: `candidates.candidate_tensor` puts the inverse map into the
tensor. A proof attempt from bijectivity, count preservation, equivariance and
forward degree alone will fail.

**Fix:** state the axioms in next step 3 as "K-equivariant, count-preserving,
bijective, forward **and inverse** degree ≤ 3", and record the 192
counterexamples (or their count) in `p9-onsite-index`.

### L7.7 (S3) — The index argument is phrased as carrier motion; interacting gates do not move carriers one by one

**Claims affected:** `results.md` l.66–76; `p9_onsite_index.py` docstring
l.10–14.

"A carrier at channel c moves to c·h·m·s" and "a gate moves all of a
quartet's carriers together" describe a permutation. An interacting gate
moves occupation *counts* between quartets, not labelled carriers. The bound
is still right, by this argument: the crossing and relabelling permute
channels by c ↦ c·s, so the count on cS after the update equals the count on
cS·s⁻¹ after the gate. Because m·s ∈ S, cS·s⁻¹ = cS·m, which is a union of
⟨a²⟩-quartets (a² commutes with m ∈ K). A keep gate preserves each quartet's
count. A swap gate carries the count of x·a⟨a²⟩ to x⟨a²⟩, so the count on
cS·m after the gate equals the count on cS·m² = cS before it (m² ∈ ⟨a²⟩ ⊂ S).

**Fix:** replace the carrier wording with the count argument (three lines).

### L7.8 (S3) — The pre-registration skipped the a-priori index section that L6.5 asked for, and the prediction is scored only on its outcome

**Claims affected:** `preregistration.md` (no index section); `results.md`
l.81–83; `04d` closure log (L6.5 "closed").

L6.5's acceptance said that future pre-registrations include an "a-priori
index bound" section and restrict screens to (t, o) where U = 1 is possible.
The loop-7 pre-registration has no such section. The coarse bound
[2O : ⟨K, t·o⁻¹⟩] would not have excluded the onsite family (it is 1 for
o ∉ H), so the verdict is unaffected, but the process step was dropped. The
prediction also named a mechanism ("the twisted-parity species survive"). In
the onsite family the failure is a uniform coset charge (U ≥ 2), not a parity
species. That part was not borne out as stated.

**Fix:** score the mechanism separately ("outcome right; mechanism right for
octets, different for onsite face"). Make the index section mandatory in the
loop-8 template.

### L7.9 (S3) — The pre-run checks in Amendment 1 are not archived

**Claims affected:** `preregistration.md` Amendment 1 ("12/12 … 12/12 …
24/24 … 60/60").

These checks ran from session scratch scripts that are not in the repository.
The rank test used `C.rank_mod_p` (another prime) as the reference for larger
matrices, and n ≤ 60 columns, so it did not test the 384-column case at exact
rank. My exact-rank checks (see the table) agree, so nothing is wrong. But the
claims cannot be reproduced from the repository.

**Fix:** commit the check scripts (or fold them into the L7.2 controls) and
use exact QQ rank as the reference.

### L7.10 (S3) — `p9-onsite-face-cpsat/low_U_candidates.csv` is close to the committed-size limit and adds little

The file is 978,626 bytes, against `MAX_COMMITTED_BYTES` = 1,000,000. It holds
30,208 rows, all with (U, S) = (2, 1), which the aggregate already counts. A
small change to the run would make finalisation fail.

**Fix:** write U ≤ 2 rows to `runs/` and commit a count per (gate kind, t, o)
instead, or keep only S = 0 rows (none here).

## Gap-closure table

| ID | Sev. | Claims / artefact | Required action | Acceptance criterion |
| --- | --- | --- | --- | --- |
| L7.1 | S2 | `05` l.71–75 | Scope the index claim to D14/D16; state that D15 shows index 1 is not sufficient | No "every exhaustive failure" claim; D15's drift/P failure named |
| L7.2 | S2 | `p9_octet_cpsat.py` controls; evidence | Add oracle and loop-6 cross-check controls | Committed CSV: 47,616/47,616 loop-6 rows reproduced; sampled-dynamics U, P and simulated drift match for a fixed-seed sample and every S = 0 screen |
| L7.3 | S2 | evidence dirs; `env.json`; `p9_onsite_index.py`; setup script | Commit gate lists or hashes; record and pin ortools; check list identity in the index script | Gate functions (or per-row SHA256) in evidence; `ortools` version in `env.json`; index script fails on any reordering |
| L7.4 | S3 | `results.md` l.47, l.54; D15 | Reword | "no linear charge except Q"; "could not have been yes" marked post hoc / exhaustive-check |
| L7.5 | S2 | `results.md` l.87–90; `05` next step 2; D15/D16 | State both update templates; list H16 and two-stage templates as unsearched; justify the crossing constraint | Scope sentence names the templates; H16 listed; one-line argument present |
| L7.6 | S3 | `results.md` l.78–79; `05` next step 3 | Add inverse degree to the axioms; record the 192 counterexamples | Next step 3 lists inverse degree ≤ 3; count in `p9-onsite-index` |
| L7.7 | S3 | `results.md` l.66–76; `p9_onsite_index.py` docstring | Replace carrier wording with the count proof | Three-line count argument in both places |
| L7.8 | S3 | `preregistration.md`; `results.md` l.81–83 | Score mechanism separately; mandate index section | Present in results and loop-8 template |
| L7.9 | S3 | Amendment 1 | Archive pre-run checks with exact references | Scripts committed or superseded by L7.2 controls |
| L7.10 | S3 | `low_U_candidates.csv` (onsite) | Shrink | File well below 1 MB |

## Verdict

**No S1.** The loop-7 negatives (0 of 30,240 octet screens, 0 of 144,384
onsite-face screens) are exact and reproducible as far as I could test. I
independently confirmed the pass/fail-relevant quantities (U, M, drift, and
P for the near misses), the completeness of all three gate lists with a
different encoding, the octet near-miss structure, and the index argument,
including [2O : ⟨a², x⟩] ≥ 2 for all 48 x. The S2 items are about
reach and auditability, not correctness: the planning text overstates what
the index argument explains (L7.1) and what has been searched (L7.5), and
the committed evidence neither validates the new conservation rows (L7.2)
nor lets a reader inspect the "complete" gate lists (L7.3). Fix L7.1 and
L7.5 before loop-8 planning relies on `05`. The loop can go to the owner for
sign-off with the S2 fixes or with explicit disclosure of them.

## Closure log (orchestrator, 2026-12-05)

| Item | Severity | Action | Status |
| --- | --- | --- | --- |
| L7.1 | S2 | `05` next step 1 now says the index argument explains the onsite failures (D14, D16), is a necessary pre-screen only, and that D15 reaches index 1 and fails on drift and P = 8. Same sentence in `loop7/results.md` | closed |
| L7.2 | S2 | New committed controls `p9-controls` (`p9_controls.py`): independent lattice oracle on 80 seeded screens (40 per family; sampled U and P, lone-carrier displacement over one period) 80/80 match; loop-6 cross-check of all 47,616 onsite rows whose gate is one of the 128 loop-6 gates: 0 mismatches | closed |
| L7.3 | S2 | `p9-controls` re-enumerates all three blocks, commits every solution as a 64-hex-digit line (`gates_*.txt`), checks each verification row against the committed `solutions.csv` in order (3/3 blocks match), and records ortools 9.15.6755. The setup script stays unpinned; the version used is recorded | closed (pinning: owner decision) |
| L7.4 | S3 | "conserve only Q" → "no uniform linear charge except Q" (results, D15); "could not have been yes" labelled post hoc | closed |
| L7.5 | S2 | Both update templates stated in the summary, D15 and D16; why the lone-carrier-crossing constraint loses no passing gate; H16 (exhaustive) and two-stage edge-plus-face updates added to the unsearched lists in `results.md` and `05` | closed |
| L7.6 | S3 | Next step 3 states the axioms with inverse degree ≤ 3; `p9-onsite-index` now records all 736 solutions by kind and inverse degree (192 "neither", all inverse degree 5) | closed |
| L7.7 | S3 | Count argument replaces the carrier wording in `results.md` and the `p9_onsite_index.py` docstring; evidence regenerated from a clean tree (digest `65ab10f1…`, changed only by the new summary field) | closed |
| L7.8 | S3 | Mechanism scored separately in `results.md`; `05` makes an a-priori index section mandatory for loop 8 | closed |
| L7.9 | S3 | Disclosed in `results.md`; superseded by `p9-controls` and the exact-rank checks in this critique | closed (disclosed) |
| L7.10 | S3 | Accepted for this run (the file is under the limit and verified); future screens write U ≤ 2 rows to `runs/` | open (process note) |

No S1 was raised. All S2 items are closed.
