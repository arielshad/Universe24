# Critique of loop 6 (species-crossing gates) and the two prepared artefacts

> Critic agent, zero-trust review. Scope: `research/loop6/preregistration.md`
> (with its erratum), `research/loop6/results.md`,
> `research/experiments/p8_crossing.py` (and what it uses from `candidates.py`
> and `p7_certificates.py`), `research/evidence/p8-crossing/`, ledger row D14
> in `research/03-results.md`, the loop-6 edits to
> `research/05-limitations-next-steps.md`. Also the artefacts that were
> prepared but not run: `research/experiments/p9_octet_cpsat.py`,
> `research/experiments/lean_export.py` and `research/lean/`.
> I judged the committed files only (HEAD `e3b3328`). Severity: **S1** = must
> be fixed before the claim stands, or before the artefact may produce
> evidence; **S2** = should be fixed, or the claim narrowed; **S3** = minor.
> I changed no committed file. My checks ran from scratch scripts outside the
> repository. Each construction is described below so it can be reproduced.
> Nothing here signs a gate.

## What I checked (all from the repo root)

| Check | Result |
| --- | --- |
| `manifest.json` hashes vs the committed files | all 7 match |
| `env.json` | `git_dirty: false`, `git_head` `653061e`. The `code_sha256` of `p8_crossing.py`, `candidates.py`, `p7_certificates.py` and `harness.py` equals the current files |
| Full table `runs/p8-crossing/screen.csv` (local copy) | SHA256 `3a25fe20…1d871`, equal to `summary.json` |
| Ordering | pre-registration `a8e54f0` 19:46:12, erratum `f7c3637` 19:46:25, script `2c82928` 19:47:44, evidence run 20:12:56 at `653061e`, results `e3b3328` 20:31:18. See L6.12 |
| Group facts | A = 1 (order 8, in K, **not** in 2T); A2 = a² = 3 (in 2T); K ∩ 2T = ⟨a²⟩ = {0, 3, 14, 33}; CROSS = H \ K = the 8 edge roots {6, 10, 12, 17, 21, 26, 31, 36}; **10, 12, 26, 31 lie outside 2T**; Q8_0 = {0,3,6,14,17,21,33,36} is the normal Q8 of 2O (lift of the Klein four-group) and contains a²; Q8_1 and H16 are not inside 2T |
| Gate family | 128 distinct specs, 128 distinct tables, forward and inverse degree ≤ 3 (`C.gate_degree`) |
| Independent oracle | my own per-site, per-channel implementation of "quartet gate along ⟨a²⟩, then value at (c, x) → (c·t·o⁻¹, x + n_c)", sharing only `gate_table`: equals `p8_crossing.step` on 10/10 random (spec, t, o, L ∈ {3, 4}) |
| `rows` vs oracle | for 6 candidates (both parity cases), every exact nullspace vector of `rows(…, 1)` is conserved by `step` on random L = 4 states |
| Exact P | `nullspace_exact(rows(…, 8), 384)` takes about 1 s: (0001, 6, 4) → 8, (0001, 6, 5) → 8, (0010, 6, 4) → 40, each equal to its `P_upper` |
| **Gate-independent U bound** | for all 384 (t, o), the minimum of U over the 128 specs (from the full table) equals the index [2O : ⟨a², t·o⁻¹⟩] exactly: index 2 (128 pairs), 3 (128), 6 (96), 12 (32). See L6.5 |
| Same-parity (t, o) | 24,576 candidates; only 12,032 have U = 2. See L6.4 |
| CP-SAT encoding (no solver installed) | I re-implemented `build_model`'s constraints literally (Möbius sign, left translation via `translate_tables`, count, injectivity, `y[0] = 0`) and brute-forced all 2¹⁶ slot functions on the quartet block J = ⟨a²⟩: exactly 128 solutions, **equal to the 128 loop-6 gates**. All 128 onsite-face control functions and all Fredkin control functions satisfy the mirrored model, and `table_from_f(f) == fredkin_table` holds |
| `verify_gate` equivariance | checks only `J[:4]`. For the octets that is ⟨a²⟩. A planted gate (move only the K-half of Q8_1 by a²) is reported `equivariant: True` but is not Q8-equivariant. See L6.8 |
| Lean exporter | regenerated into a scratch directory: byte-identical to `research/lean/`. No Lean toolchain present, so nothing was checked by Lean |

## Strengths

- **The dynamics are implemented correctly and consistently.** `step`,
  `rows`, `drift` and `certificate` encode the same update: onsite quartet
  gate along ⟨a²⟩, then (c, x) → (c·t, x + n_c), then c → c·o⁻¹. The
  independent oracle agrees with `step`. `drift` uses s = a²^(a1)·t·o⁻¹, and
  the displacement R_c·R_s^k·e_x is correct because a² fixes the face axis.
- **The conservation rows are necessary and sufficient** for translation-
  invariant linear charges (and, on even L, for parity-class charges). They are
  sufficient because onsite quartets partition the channels at each site and
  the channel map is a bijection, so the total change is the sum of the
  per-(quartet, site) row values. They are necessary because a state with a
  single occupied quartet word at one site realises each row on its own. The
  zero word gives a zero row. For classes = 8 every quartet member shares the
  frame axis (asserted), so the single parity flip `moved` is right.
- **The certificate logic is sound.** φ constant on quartets, a shift edge
  adding e_axis + v1 (also via t⁻¹), and a relabel edge adding v2 give a
  species label that every count-preserving onsite quartet gate keeps, up to a
  global translation. The GF(2) propagation over the 64 choices of (v1, v2)
  decides it exactly.
- **The controls are real.** The sampled-dynamics bounds go through the
  oracle, not the rows, and 12/12 match.
- **The headline negative is exact and true.** U comes from exact rational
  nullspaces. min U = 2, pass A = 0 and "no candidate conserves Q alone" all
  stand. In fact they hold for a stronger reason than the one stated (L6.5).
- **Evidence handling is good.** The 49,152-row table is in ignored `runs/`
  with its SHA256 in `summary.json`, so it can be checked after a rerun. The
  committed aggregate supports every number in `results.md`. The tree was
  clean, and the erratum precedes the evidence.
- **The CP-SAT model is a correct encoding.** The degree constraint uses the
  correct Möbius sign, the count constraint uses left translation (which makes
  the gate J-equivariant), the reified pairwise injectivity is correct, and the
  auxiliary variables are functionally determined, so solutions are not
  double-counted. On the 4-slot block the encoding gives exactly the expected
  128 gates. The two positive controls are satisfiable and test that the model
  is not over-constrained.
- **The Lean exporter is deterministic**, and `Gate.lean` states exactly what
  its README row says.

## Threats

### L6.1 (S1) — "The remaining route is an onsite exchange by a" rests on a misdiagnosis

**Claims affected:** `results.md` l.47–57; `05` l.69–74 (next step 1); the
framing of D14.

`results.md` says every family "stays decoupled", that coupling the 2T sectors
"needs a scattering step that moves a carrier by an element outside 2T", and
that the next search is "therefore" over K-onsite gates. `05` turns this into
"the remaining route is an onsite exchange by a". This is wrong in three ways:

1. **2T coupling was already achieved.** P4 found 32 U = 1 candidates
   (`p4/results.md` l.55, 80; e.g. h = 10). Their edge roots 10, 12, 26 and 31
   lie outside 2T. Those are lifts of the 180° turns about the face diagonals
   y ± z, inside H \ K. Q8_1 and H16 from loop 5 also contain these elements.
   So one-edge, degree-≤3 moves outside 2T existed before loop 6. What
   defeated P4, P5 and loop 5 was the twisted-parity species (P), not the 2T
   split (U). Loop 6 is a step back on U (min U = 2 vs 1 in P4).
2. **Moves outside 2T are not limited to a.** Rule 4 limits the *nodes* a
   monomial reads (target plus one face edge), not which channels it reads.
   An onsite gate reads one node, so it may mix channels of different frames.
   The blocks c·J for J ⊄ H include lifts of 90° turns about y or z, and the
   180° edge-axis turns that move the x axis. All 24 elements of 2O \ 2T are
   then reachable at one node. Edge blocks with J ⊄ H also qualify. Adopting
   such a gate would touch rule 9 ("eight per face"), but rules 1–4 do not
   exclude it.
3. **The sentence "Within one face at one node the only such moves are odd
   powers of a" is true only as scoped** (K ∩ 2T = ⟨a²⟩). It does not support
   "therefore" or "the remaining route".

**Acceptance:** `results.md` and `05` state that P4 already coupled the 2T
sectors with edge roots outside 2T, and that the open obstruction is the
twisted-parity species. They list the K-onsite family as **one** candidate
route, next to cross-frame onsite blocks and edge blocks J ⊄ H. No text says
"the only" or "the remaining" route without a proof over a stated class.

### L6.2 (S1) — `p9 --family onsite-face` deletes the octet evidence directory

**Artefact:** `p9_octet_cpsat.py` l.171–177.

`main()` builds `Evidence('p9-octet-cpsat', …)` **before** it branches to
`main_onsite`. `Evidence.__init__` (`harness.py` l.104–112) unlinks every file
in that directory, then writes the octet `command.txt`, `seed.json` and
`env.json`. Running the onsite family therefore wipes any octet evidence and
leaves an unfinalised `p9-octet-cpsat/` with no manifest and the wrong command.
Nothing warns about it.

**Acceptance:** the dispatch to `main_onsite` happens before any `Evidence(…)`
is built (or each family builds only its own). A dry run with a stub solver
leaves `p9-octet-cpsat/` untouched when `--family onsite-face` is used.

### L6.3 (S1) — The CP-SAT families have no pre-registration

**Artefact:** `p9_octet_cpsat.py` (both families). AGENTS.md rule 11.

Neither the exhaustive octet search nor the onsite-face family has a committed
protocol. The pass criteria live only in code, and they differ from the loop-6
pass A. The octet family uses `U == 1 and P == 1 and d`. The onsite family
reports `candidates_with_U1_and_P1` with **no drift test**, no exact P and no
Stage B. The solution cap, the budget if the cap is hit, the controls and the
decision rules are not fixed in advance. Running the script now would produce
data before protocol.

**Acceptance:** a pre-registration under `research/loop7/` (or similar),
committed before any solver run. It fixes the families, the cap and what
happens when it is reached, the pass criteria (S = 0, exact P = U, drift, then
Stage B), the a-priori index bounds (L6.5) and the positive and negative
controls. It also records the owner's approval in `approvals.md`.

### L6.4 (S2) — "U = 2 when t, o are both in or both outside 2T" is false as stated

**Claims affected:** D14 evidence column; `results.md` l.31–32.

The aggregate shows 24,576 same-parity candidates, of which only 12,032 have
U = 2. The other 12,544 have U ∈ {6, 8, 10, 12, 16, 24, 36, 48}. The argument
gives U ≥ 2 for every same-parity candidate, not U = 2.

**Acceptance:** D14 and `results.md` read "U ≥ 2 (U = 2 for 12,032)" and
"U ≥ 3 otherwise".

### L6.5 (S2) — The explanation is incomplete; the real result is a gate-independent theorem that was knowable before the run

**Claims affected:** `results.md` l.25–38; D14; the scored prediction
(`preregistration.md` l.57).

The argument "a² ∈ 2T" is correct for what it says. In the same-parity case
the coset count χ is conserved. In the swap case the cosets swap each update,
so the two-step dynamics stays decoupled and "never couple the 2T sectors"
holds. It does **not** explain U ≥ 3 in the swap case, which `results.md`
leaves to "the screen finds". A stronger argument covers both:

- Any count-preserving gate on the quartets c·⟨a²⟩ preserves each quartet's
  count. The crossing and the relabelling move every channel by s₀ = t·o⁻¹. So
  the indicator of every left coset of G = ⟨a², s₀⟩ is conserved, and
  **U ≥ [2O : G] for every gate, not just the 128 specs.**
- a² lies in the normal Q8 of 2O (the lift of the Klein four-group), and
  2O / Q8 ≅ S₃. The image of G in S₃ is generated by the image of s₀ alone, so
  it is cyclic, and G ≠ 2O. The index is 2 when s₀ maps to a 3-cycle (s₀ ∈ 2T),
  3 when it maps to a transposition (the swap case), and 6 or 12 otherwise.
- I checked that the minimum of U over the 128 specs **equals** this index for
  all 384 (t, o). The bound is tight.

So pass A was impossible before any candidate was screened. The pre-registered
prediction "at least one candidate passes A" could have been refuted by a
three-line group argument, which is a gap in the design review. The 49,152-row
screen adds the exact distributions, M and P, but not the verdict.

For the next family the same bound is cheap and informative. For K-onsite
gates (count preserved on each c·K block), [2O : ⟨K, t·o⁻¹⟩] is 3 or 6 when
o ∈ H and 1 when o ∉ H. So only the 256 (t, o) with o ∉ H can reach U = 1.

**Acceptance:** `results.md` states the index bound as a gate-independent
proposition (with its proof, or a script that checks it for all 384 (t, o))
and says the outcome was predictable a priori. Future pre-registrations include
an "a-priori index bound" section and restrict the screen to the (t, o) where
the bound allows U = 1.

### L6.6 (S2) — "Every candidate keeps at least 8 parity charges" is a lower-bound claim made from an upper bound

**Claims affected:** `results.md` l.13–14; D14 "P ≥ 8".

`P_upper = 384 − rank_GF(p)` satisfies P_upper ≥ P_exact, because a rank mod p
can only drop. So "min P_upper = 8" does not show P ≥ 8. The table row
(l.22) is labelled correctly, but the prose and D14 are not. Uniform charges
embed in parity charges, so P ≥ U ≥ 2 is all that is proved. Exact P costs
about 1 s per candidate. My 3 spot checks agree with P_upper.

**Acceptance:** either exact P for every candidate with P_upper = 8 (11,776
candidates, under an hour on 4 cores), or the prose and D14 say "GF(p) bound:
P_upper ≥ 8 for all candidates; exact P computed for N of them".

### L6.7 (S2) — The Lean statements are weaker than the README and `05` claim

**Artefact:** `research/lean/README.md` l.10; `Decoupling.lean` header;
`05` l.46–49 ("formalisation of … the 2T coset decoupling (T2.5)").

`Decoupling.lean` proves four things about a 48×48 table: a closure property,
a count of 24, two membership facts, and that right multiplication by two
fixed elements preserves membership. It does **not** prove:

- that `mulTable` is a group (no associativity, identity or inverses), so
  "2T is a subgroup" holds only relative to an unverified table;
- "the unique index-2 subgroup" (that is a comment only);
- anything about the update rule, the lattice or the coupling tensor, so the
  step "coset preservation ⇒ two non-interacting 24-channel systems (C16)"
  stays in prose. C16 also says "on any lattice", which is not formalised.

`Gate.lean` l.24's docstring "every other word moves" is false: words 0000 and
1111 are fixed, and the theorem proves only the "held" half. The feasibility
of `decide` is unverified. Plain `decide` evaluates the instance in the
elaborator, and the nested ∀ over `Fin 48 × Fin 48` with `List.getD` over a
48-row literal may hit recursion or time limits. The fallback `native_decide`
adds the compiler to the trusted base. A kernel-only decision (`decide +kernel`
or the equivalent in the pinned toolchain) is the better fallback. Nothing has
been checked by Lean.

**Acceptance:** the README row reads "coset-membership lemmas for the edge root
and onsite element (relative to the exported table)", and the claim about C16
is removed or marked "informal step". Either a `mulTable` associativity,
identity and inverse lemma is added, or the dependence on the exporter is
stated. The docstring is corrected. `05` does not list C16 as formalised until
`lake build` passes.

### L6.8 (S2) — The CP-SAT controls can be skipped silently, and the post-hoc verification is partial

**Artefact:** `p9_octet_cpsat.py` l.185, 211, 235–252; `p7_fredkin.verify_gate`
l.75.

- Both positive controls run only when `complete` is true. If the
  100,000-solution default cap is reached, `control = None` and the run
  carries on and finalises evidence with no control. No estimate of the
  solution count exists.
- `verify_gate` checks equivariance only for `J[:4]`. For the octets that is
  ⟨a²⟩, which does not generate Q8: the planted ⟨a²⟩-only gate passes. CP-SAT
  solutions are equivariant by construction, so no wrong result follows, but
  the docstring's "checked in Python for … equivariance" overstates the check.
  The same function was used for D13.
- The screen loop is serial: up to (number of solutions) × 384 exact nullspaces
  for the onsite family, with no time estimate.
- There is no negative control, such as a planted degree-4 or non-bijective
  gate that the model must reject.

**Acceptance:** a capped (incomplete) enumeration makes the script exit
non-zero, or forces `enumeration_complete: false` into every claim. The
controls are reported as "not run" rather than passed. `verify_gate` checks
all generators of J (or all of J). A planted negative control is added. A
timing estimate is recorded before the run.

### L6.9 (S3) — The CP-SAT status line is stale

**Claims affected:** `results.md` l.56–57; `05` l.72–74.

`results.md` and `05` say the script "needs only its block group changed to K".
The `--family onsite-face` branch already exists (commit `70ca3c0`, 17 minutes
before the results commit).

**Acceptance:** both describe the existing branch and its blockers: L6.2, L6.3
and the solver install.

### L6.10 (S3) — Wording in "Why it fails"

**Claims affected:** `results.md` l.25, 36–38.

- The heading "the crossing turn lies in 2T" is wrong: the crossing element t
  lies outside 2T for half the candidates. The turn that lies in 2T is a².
- "Mixing orientations within a face cannot couple the two sectors" should say
  "along a²", since mixing by a can.
- "The crossing of twisted-parity classes … happens only inside a 2T sector"
  is not backed by any computation. No loop-6 measurement tests species
  crossing.

**Acceptance:** the heading and sentence are reworded, and the last sentence is
supported or removed.

### L6.11 (S3) — A pre-registered control was not run, and this is not disclosed

**Claims affected:** `preregistration.md` l.69–70 vs `p8_crossing.py`
l.205–207.

The protocol says "every gate's oracle step is checked bijective and
count-preserving". The script checks 12 gates, on one state each, for count
only. Bijectivity holds by construction, but the deviation should be stated.

**Acceptance:** a "Deviations" line in `results.md`, or an added check (for
example `step` composed with an inverse step on random states for all 128
specs).

### L6.12 (S3) — Provenance and scoping details

**Claims affected:** `results.md` l.10–12; `preregistration.md` l.3; `05` loop
log.

- **Possible earlier run.** The commit between the script and the evidence
  (`2c82928` → `653061e`) moved the full table out of the evidence directory
  and added the `t_in_2T` / `o_in_2T` aggregation and the `a2_in_2T` flag.
  That strongly suggests an earlier run whose output was seen before the 2T
  grouping was chosen. That is legitimate for an explanation, but it is
  post hoc and undisclosed.
- **Approval not recorded.** The owner approval "run loop 6" is quoted only in
  the pre-registration, not in `approvals.md`. That file says later loops need
  their own sign-off.
- **RQ7 is undefined outside loop 6.** RQ7 is not defined in
  `00-research-question.md`. The bare "**No.**" should read "No, within the
  loop-6 family", as the pre-registered "iff" implies.
- **Loop log order.** The loop log in `05` lists loop 6 before loops 5 and 4.

**Acceptance:** `results.md` gets a "Deviations / provenance" note covering
the first run and the post hoc grouping. `approvals.md` records the loop-6
approval. The RQ7 answer is scoped to the family. The loop log is ordered.

### L6.13 (S3) — The P ≥ 8 floor is unexplained where there is no certificate

5,888 candidates have P_upper = 8 and **no** species certificate (the
certificate exists for 160 of 384 (t, o)). Nothing in `results.md` explains
which parity charges these are. A parity analogue of the L6.5 coset bound is
the natural candidate.

**Acceptance:** an explanation, or an explicit "unexplained" note.

**Note, no threat raised:** pass A counts only time-independent linear
charges, so a time-staggered coset charge (−1)ⁿχ would not be detected. In
loop 6, and in both CP-SAT families, this cannot produce a false pass. A gate
that preserves the χ count on every block preserves the count on each
(block ∩ coset) piece, so U ≥ [2O : ⟨J ∩ 2T, s₀⟩] ≥ 2, because J ∩ 2T ⊆ the
normal Q8. A future family outside H should re-check this.

## Gap-closure table

| ID | Sev. | Claims / artefact | Required action | Acceptance criterion |
| --- | --- | --- | --- | --- |
| L6.1 | S1 | `results.md` l.47–57; `05` l.69–74; D14 framing | Correct the diagnosis: P4 already coupled 2T via edge roots 10/12/26/31; the open obstruction is twisted parity; list all coupling routes allowed by rule 4 | No "only" or "remaining route" claim without a proof over a stated class; P4's U = 1 cited; cross-frame onsite and J ⊄ H blocks named |
| L6.2 | S1 | `p9_octet_cpsat.py` l.171–177 | Dispatch before building `Evidence` | `--family onsite-face` leaves `p9-octet-cpsat/` untouched (stub-solver dry run) |
| L6.3 | S1 | `p9_octet_cpsat.py` (both families); rule 11 | Pre-register before any solver run | Committed protocol with pass criteria (incl. drift, exact P, Stage B), cap policy, controls, index bounds; approval in `approvals.md` |
| L6.4 | S2 | D14; `results.md` l.31–32 | Fix "U = 2 when …" | Reads "U ≥ 2 (= 2 for 12,032); U ≥ 3 otherwise" |
| L6.5 | S2 | `results.md` l.25–38; D14; prediction | State the gate-independent bound U ≥ [2O : ⟨a², t·o⁻¹⟩] (tight for all 384 (t, o)); admit that it was predictable a priori | Proposition plus proof or check script in the evidence; "a-priori bound" section in future pre-registrations |
| L6.6 | S2 | `results.md` l.13–14; D14 | Exact P or reworded claim | Exact P for the 11,776 candidates with P_upper = 8, or "GF(p) bound" wording everywhere |
| L6.7 | S2 | `research/lean/README.md` l.10; `Decoupling.lean`; `Gate.lean` l.24; `05` l.46–49 | Narrow the claims; fix the docstring; prefer kernel decide | README says "coset-membership lemmas relative to the exported table"; no C16 claim until dynamics are formalised; docstring fixed |
| L6.8 | S2 | `p9_octet_cpsat.py` l.185, 211, 235–252; `verify_gate` l.75 | Fail or mark when the cap is hit; full equivariance check; negative control; timing | Capped run cannot report a passed control; planted ⟨a²⟩-only gate rejected; planted degree-4 gate rejected |
| L6.9 | S3 | `results.md` l.56–57; `05` l.72–74 | Update the status | Describes the existing onsite branch and its blockers |
| L6.10 | S3 | `results.md` l.25, 36–38 | Reword | Heading and "along a²" fixed; unsupported sentence removed or backed |
| L6.11 | S3 | `preregistration.md` l.69–70 | Disclose or run | Deviation line, or bijectivity check for all 128 specs |
| L6.12 | S3 | `results.md` l.10–12; `approvals.md`; `05` loop log | Provenance note; record approval; scope RQ7; order the log | Present in the files |
| L6.13 | S3 | `results.md` (P floor) | Explain the P = 8 floor without a certificate | Explanation or an explicit "unexplained" note |

---

## Closure log (orchestrator response)

| Threat | Action | Evidence | Status |
| --- | --- | --- | --- |
| L6.1 | Diagnosis corrected: the open obstacle is the twisted-parity species; loop 1 already coupled the 2T sectors. "Only remaining move is a" withdrawn; unsearched families listed | `loop6/results.md`, `05` | closed |
| L6.2 | `p9_octet_cpsat.py` branches to the onsite family before creating any evidence directory | commit "Critique L6: ..." | closed |
| L6.3 | Both solver searches pre-registered before any run | `loop7/preregistration.md` | closed |
| L6.4 | D14 no longer claims "U = 2" for whole parity classes | ledger D14 | closed |
| L6.5 | Index explanation adopted and verified: min U = [2O : ⟨a², t·o⁻¹⟩] for all 384 (t, o); loop 6 could not pass by construction | `experiments/p8_index.py`, `evidence/p8-index/` | closed |
| L6.6 | Parity counts labelled GF(p) upper bounds, not exact minima | `loop6/results.md`, D14 | closed |
| Solver cap | Capped or unfinished enumeration now fails with no evidence written | `p9_octet_cpsat.py` | closed |
| Equivariance check | Now tests every element of the block group; a planted non-equivariant gate is detected. `p7-fredkin` rerun reproduces its digest exactly | `p7_fredkin.py`, `evidence/p7-fredkin/` | closed |
| Lean scope | README states the theorems are about the exported tables, not the group axioms or the update rule; false docstring fixed | `research/lean/` | closed |
| Disclosures | Earlier uncommitted run and partial bijectivity control disclosed; owner approval recorded | `loop6/results.md`, `approvals.md` | closed |
| Remaining S2/S3 | Recorded | `05` | recorded |
