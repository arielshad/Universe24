# Critique of loop 8 (mixed-frame onsite blocks)

> Critic agent, zero-trust review. Scope: `research/loop8/preregistration.md`
> (with Amendment 1), `research/loop8/results.md`,
> `research/experiments/p10_onsite_blocks.py`, `p10_species.py` (and what they
> use from `p9_octet_cpsat.py`, `p9_controls.py`, `p8_crossing.py`,
> `candidates.py`, `harness.py`), `research/evidence/p10-onsite-blocks/`,
> `research/evidence/p10-species/`, the ignored `runs/p10-onsite-blocks/`
> tables, ledger row D17, and the loop-8 rows in `05-limitations-next-steps.md`
> and `HANDOFF.md`. I judged HEAD `ded5d7b`. Severity: **S1** = invalidates a
> claim or the evidence; **S2** = must be fixed or disclosed; **S3** = minor.
> I changed no committed file. My checks ran from scratch scripts outside the
> repository. Each construction is described below so it can be reproduced.
> Nothing here signs a gate.

## What I checked (all from the repo root)

| Check | Result |
| --- | --- |
| `python research/experiments/harness.py` on both evidence directories | both pass: 17 and 5 files match their manifests, and the digests recompute (`e6c08bfc…`, `9eb42f2a…`) |
| SHA256 of `runs/p10-onsite-blocks/screen.csv` and `S0_keys.csv` | `ed8f607e…`, `4a49ad6b…`: both equal `summary.json` |
| Ordering (`git log`, `env.json`) | pre-registration `7731323` (10:36:01) → script `34b6a3d` (10:37:51) → Amendment 1 with the amended script `fe9be52` (13:33:10) → complete run started 14:01:28 (`env.json`: `git_head fe9be52`, `git_dirty false`, script SHA256 `1759628b…` = the file at `fe9be52` = HEAD) → evidence `35cd9f8` (18:04) → species script `36ec459` → species evidence `dadc9dd` (run at head `36ec459`, clean) → write-up `ded5d7b`. The pre-registration and the amendment both come before the evidence they govern. `keys.jsonl` header = the same script hash and head; `resumed_from_checkpoint 0` |
| Recount of `screen.csv` (1,021,952 rows) | pass A 0; S = 0 207,360; S = 0 and drifting 137,728; min U C8_2/C8_3 2, Q8_* 1; refined-bound violations 0; min U = min bound at 1,280/1,280 (block, t, o) pairs; min refined bound is 2 at every C8 pair and 1 at every Q8 pair. Screens = 376·2·256 + 1,080·3·256; keys = 376·2·32 + 1,080·3·32 = 127,744 |
| Keep/swap breakdown (`solutions.csv`) | C8: keep 188 / swap 188. Each Q8 block: keep-one 408, swap-one 408, keep-one-swap-two 198, keep-all-three 66 (= 1,080). As in `results.md` |
| Every number in `results.md`, D17, `05` and `HANDOFF` | consistent with `summary.json`, the two aggregate CSVs and my recount (34,304 / 51,712 / 51,712 drifting; 25,728 + 192 keys; 205,824 + 1,536 screens; 136,192 + 1,536 drifting) |
| **A-priori coarse index** (my own subgroup closure from `TAB`; `CROSS`; 384 (t, o)) | 7 order-8 subgroups. K, C8_2, C8_3, Q8_2, Q8_3, Q8_4: {1: 256, 3: 64, 6: 64}; Q8 in 2T (Q8_1): {2: 128, 3: 192, 6: 64}. Matches the pre-registration table exactly |
| **Independent end-to-end recomputation** (mine, sharing only `TAB`, `INV`, `FRAMES` and the committed hex gate lists): gate rebuilt from the slot-0 truth table as out_s = f(s⁻¹·w) and checked bijective and count-preserving; a lattice stepper of my own (gate per block per node, `np.roll` along `FRAMES[c]` to channel c·t, relabel u → u·o⁻¹, using **t and o separately**, not s); conservation rows = the observed per-(channel, node) change for every block, node and word on a periodic L = 1 lattice (uniform) and L = 2 lattice (exactly the 8 parity classes); nullity mod 1,000,003 by my own RREF, kernel lifted to integers and verified by exact integer multiplication (certified lower = upper bound); drift = unwrapped displacement of a lone carrier over 24 steps | 13 seeded screens (seed 424242: 6 random, 5 S = 0, 2 P = 36): **13/13 equal the table** in U, exact P (4, 36, and P = 8, 12, 32, 48 where the table has none) and drift (non-drifting S = 0 screens included). Every nullity certified |
| Amendment-1 premise (rows depend on s = t·o⁻¹ only) | correct: the destination is ch·t·o⁻¹ = ch·s and the parity flip uses the axis of the post-gate channel ch, so t does not enter. My stepper uses t and o separately and agrees. `rows_to` is attempt 1's `rows_general` renamed with the same body (`git diff 34b6a3d fe9be52`) |
| Physical model vs oracle | `p9_controls.onsite_step` moves the post-gate channel c along `FRAMES[c]` to c·t, then relabels so that u → u·o⁻¹; `rows_s` and `drift_general` encode the same template. I also checked `FRAMES[a·b] = R_a·FRAMES[b]` and `R_{ab} = R_a R_b` for all 48² pairs. So the per-period displacement is R_c(Σ_j R_s^j)R_k e₁. It is non-zero for one start channel iff for all, and the lone carrier at e is a sufficient drift test |
| `certified_nullity` | a valid proof (details under L8.4). All 25,920 S = 0 keys are certified; no fallback |
| **Attempt 1 vs final run** | the session scratchpad still holds attempt 1's table (`attempt1_screen.csv`, 13:30 UTC; env 11:13 UTC, head `124023b`, clean, script = `34b6a3d`). All **107,335** of its rows (C8_2 96,256; Q8_2 11,079) equal the final `screen.csv` in s, U, M, S, P_upper, P_exact, drift, pass_A and refined_bound. This is stronger than the 183-row check claimed in the amendment |
| Fast-vs-slow file | 1,278 keys, 0 mismatches, of which 265 are S = 0 keys whose exact P was recomputed by `nullspace_exact` (262 × P = 4, 3 × P = 36), all equal |
| Oracle file | 200/200 match; 156 drifting, 44 not; P compared on 33 screens (all P = 4); **no P = 36 screen sampled** |
| `p10_species.py` | the summary matches the CSV (60 P = 4 keys: four 0/1 indicators of size 96 forming a partition, invariant under k → k⊕7; 64 P = 36 keys: not a partition, 8 vectors of size 48 plus 28 of size 0) |

## Strengths

- **The headline negative stands.** 0 of 1,021,952 is exact as far as I can
  test. Every summary number recounts from the full table, and an
  independent stepper reproduces U, exact P and drift on 13 screens,
  including both P values and non-drifting S = 0 screens.
- **The amendment was handled well.** It came before the complete run, left
  the family, the scope and the Pass A rule unchanged, and its key premise is
  right. Attempt 1's 107,335 rows are identical to the final run.
- **Exact P is proved, not estimated.** Each P above U carries a lower bound
  (integer kernel vectors, checked exactly and independent) that meets a
  GF(p) upper bound.
- **Mixed frames are modelled consistently** in the conservation rows, the
  drift and the oracle. The drift test from the identity channel is
  sufficient (see the table).
- **The pre-registered mechanism was scored honestly.** It was right as
  stated, and `results.md` says it explains only C8 and that the Q8 failure
  on P was not predicted.

## Threats

### L8.1 (S2): The amendment's disclosure of attempt 1 is inaccurate in four places

**Artefact:** `preregistration.md` Amendment 1, "Why" and "Disclosure";
`results.md` "Disclosures", first bullet.

Attempt 1's own table (session scratchpad, `attempt1_screen.csv`) and the job
order in `34b6a3d` show the following:

- *"the two C8 blocks complete (96,256 screens …)"*. Only **C8_2** was
  screened. Jobs run in `subgroups()` order (C8_2, Q8_2, Q8_3, Q8_4, C8_3),
  so C8_3 comes last. The table has 96,256 C8_2 rows and **0 C8_3 rows**, and
  96,256 is one block's count.
- *"U from 1 to 12"* for C8. C8_2's U values in attempt 1 were
  {2, 3, 6, 8, 10, 12}. U = 1 never occurred in C8. Read literally, the
  disclosure contradicts the final "min U = 2" for C8.
- *"the first 10,655 Q8_2 screens (2,275 with S = 0)"*. The first 10,655
  Q8_2 rows contain 2,224 S = 0 rows. The 2,275th S = 0 row is row 10,760.
  `results.md` then turns this into "the first 10,655 Q8_2 screens, all S = 0
  at U = 1", which is wrong: about 79 % had S > 0.
- *"stopped 13:40 UTC"*. The amendment was committed at 13:33:10, so it
  states a stop time that is later than its own commit. The scratchpad copies
  are from 13:30:38.

None of this changes a result: attempt 1's rows equal the final rows. But
this section is the only record of what the author saw before amending, and
it is wrong about what was seen.

**Fix:** add an erratum under Amendment 1 (do not rewrite the committed
text): only C8_2 was complete (U 2–12, no S = 0); Q8_2 had 11,079 rows at
13:30 (2,435 with S = 0, P = 4 or 36); state the stop time from the commit
order. Correct the `results.md` bullet. Record the 107,335-row identity check
(attempt 1 against the final run) as a committed control, or state it in
`results.md`.

### L8.2 (S2): The Q8 failure on P is forced a priori; the write-up treats it as an empirical finding of the screen

**Artefact:** `results.md` "Two different failures" and "What this leaves";
`05` "After loop 8" items 1 and 3; pre-registration "A-priori index section".

A Z₂² labelling explains the Q8 failure exactly. I found it post hoc, and it
is the parity analogue of the coarse index. Write e_x, e_y, e_z for the three
single-parity flips. Modulo W = ⟨111⟩ these are the three non-zero elements
of Z₂³/W. Take a gate that keeps (or swaps) the halves c·N, c·mN of each
block for an index-2 subgroup N ⊂ J. Suppose the half-blocks have labels γ
with γ(half(c·s)) = γ(src(c)) + e_axis(c) mod W for all 48 c, where
src(c) = half(c) for keep and the other half for swap. Then the four sets
{(c, k) : k + γ(half(c)) ≡ v mod W} are conserved for **every** gate with
that keep/swap kind. Each set has 96 pairs, two parity classes per channel,
and is invariant under k → k⊕7.

I solved this system by propagation over the six blocks (or twelve halves)
and checked it:

- Taking the gate's own keep/swap N from `solutions.csv` and the key's s,
  the system is solvable with W = ⟨111⟩ for **all 25,920** S = 0 keys
  (8,576 + 64 per Q8 block). So P ≥ 4 > U = 1 at every U = 1 key, by an
  argument that does not use the screen's linear algebra.
- Seeded 6 keys (seed 777): the constructed indicators are annihilated
  exactly by my own L = 2 rows (real t and o). Each has 96 pairs and exactly
  2 classes per channel.
- The gate-independent version (one label per whole block) is already
  solvable at 128 of the 256 index-1 pairs of Q8_3, Q8_4, C8_2 and C8_3. It
  is solvable at none for Q8_2 and K.

Consequences:

1. Given keep/swap, which is exhaustive here but unproved, loop 8 could not
   pass. U = 1 fails through this species index just as C8 fails through the
   coset index. The pre-registered "a-priori index section" missed a
   computable obstruction.
2. The four-species description is not just a 60-key sample. With certified
   P = 4, the conserved space at **every** P = 4 key is exactly the span of
   these four indicators. "not checked on the other 25,668" undersells it,
   while `05`/`HANDOFF` ("fails only on P = 4 parity species") state it
   without the sample qualifier and without proof. Either way the record
   does not match what is known.
3. The suggested escape in `results.md` and `05` item 1 ("a step that flips
   two parities at once") is not supported. e_x + e_y ≡ e_z mod ⟨111⟩, so such
   a step still lives in the same quotient. Whether the species survive
   depends on whether the labelling system is solvable, not on how many
   parities a step flips.

**Fix:** add a committed post hoc check, for example in `p10_species.py`:
for every S = 0 key, solve the half-block labelling system and verify the
four indicators exactly against `rows_s`. Then state the species result for
all 25,728 P = 4 keys, labelled post hoc, as an explanation that depends on
keep/swap. Close `05` item 3 for P = 4. In item 1, replace the two-parity
example with "pre-screen each (J, N, s) with the parity-species labelling
system (index-2 halves and whole blocks, all W ⊂ Z₂³)", and make that a
mandatory a-priori section in the loop-9 pre-registration. Raise the
priority of `05` item 4 (prove keep/swap), because both a-priori arguments
now rest on it.

### L8.3 (S2): Two species statements in `results.md` go beyond what `p10-species` measures

**Artefact:** `results.md` "What the four surviving charges are", sentences 4
and 5.

- *"Each species is a channel-dependent pairing of the 8 parity classes."*
  `p10_species.py` records only 0/1-ness, partition, part sizes and k⊕7
  invariance. A k⊕7-invariant set of 96 pairs could hold 0, 2, 4, 6 or 8
  classes on a given channel. "Exactly two per channel" was not measured.
  (It is true on my 6 keys and by the construction in L8.2, but the evidence
  cited does not show it.)
- *"the 8 twisted-parity species of the octets (D15) appear merged in
  pairs."* No computation compares loop-8 species with D15 species.

**Fix:** record the per-channel class counts in `species.csv`, or adopt the
L8.2 construction. Delete the D15 sentence or mark it as a conjecture.

### L8.4 (S3): The controls that test the mixed-frame physics are thinner than the control list suggests

**Artefact:** `p10_onsite_blocks.py` l.15–25, l.297–317, l.392–399;
`results.md` "Controls"; `certified_nullity`.

- **The rows_s check is a tautology.** It compares `TAB[TAB[ch][t]][oi]` with
  `TAB[ch][TAB[t][oi]]`, which is associativity, and both functions share the
  same parity code. It can catch a typo but not a modelling error. The
  "attempt-1 rows" are the same function renamed.
- **The K control cannot see mixed frames.** For k ∈ K, `FRAMES[c·k] =
  FRAMES[c]`, so the per-channel axis and the per-channel drift collapse to
  loop 7's per-block versions.
- **The only end-to-end test of mixed-frame rows and drift is the oracle.**
  It ran on 200 screens, compared P on 33 of them (all P = 4) and never on a
  P = 36 screen. It shares `TAB`, `FRAMES`, `axis`, the gate construction
  (`table_from_f`/`translate_tables`), the left-coset block convention and
  the table's own `s`, which sets the lone-carrier period. I found no error.
  My stepper rebuilds the gate independently and covers P = 36 (2 screens),
  and all 13 screens match.
- **The pre-registered "every S = 0 screen recomputed" control was narrowed**
  after attempt 1 had shown that S = 0 screens fail on P. Its replacement is
  sound:
  - The GF(p) nullity bounds the rational nullity from above, because rank
    over GF(p) is at most rank over Q.
  - The integer kernel vectors are checked by exact multiplication, with an
    int64 guard amax·vmax·n < 2⁶² that bounds every sum, or with object
    arithmetic otherwise.
  - Rank mod p = |V| implies rational independence.
  - A short sympy basis falls back to `nullspace_exact`, and too many vectors
    stops the run.

  A false certificate would need an incomplete sympy basis **and** a matching
  rank overestimate by `rank_mod_p_fast`, which the loop-7 critic validated.
  The amendment should also say that 265 S = 0 keys still had their exact P
  recomputed by `nullspace_exact`, all equal.

**Fix:** in `results.md`, describe the rows_s check as a code-consistency
check, not a validation of the s-only premise. Note that the K control
covers only single-frame blocks. For the next run, stratify the oracle
sample (S = 0 drifting and non-drifting, P = 36) and rebuild the gate inside
the oracle from the hex list.

### L8.5 (S3): Failure paths do not honour "any mismatch stops the run and deletes its evidence"

**Artefact:** `p10_onsite_blocks.py` l.197–202, l.361, l.398–399, l.423–467.

- `certified_nullity` raises `SystemExit` inside `Pool` workers.
  `multiprocessing.pool.worker` catches only `Exception`, so the worker dies,
  the task is lost, and `imap_unordered` hangs instead of stopping the run.
- The rows_s check (l.398) runs after `Evidence(...)` has written
  `command.txt`, `seed.json`, `env.json`, `k_control.csv`, `subgroups.csv`,
  `solutions.csv` and `gates_*.txt`, and it exits without `rmtree`. (The
  enumeration and positive-control checks run before `Evidence(...)` and are
  fine.)

Neither path triggered in this run.

**Fix:** raise `RuntimeError` in workers. Wrap everything after `Evidence(...)`
in try/except that deletes `ev.dir` and re-raises.

### L8.6 (S3): The ortools version is not recorded in `p10-onsite-blocks`

**Artefact:** `env.json`, `seed.json`, `summary.json`.

L7.3 was closed by recording ortools 9.15.6755 in `p9-controls`, but loop 8's
evidence records only "ortools CP-SAT … deterministic". The installed version
is 9.15.6755. The committed `gates_*.txt` lists reduce the impact, since
completeness can be re-checked against them.

**Fix:** write `ortools.__version__` into `seed.json` or `summary.json` (and
`harness.Evidence`'s env for all solver runs).

## Summary table

| Item | Severity | Affects | Fix |
| --- | --- | --- | --- |
| L8.1 | S2 | Amendment 1 disclosure; `results.md` Disclosures | Erratum: only C8_2 complete, U 2–12; correct counts and stop time; record the 107,335-row identity check |
| L8.2 | S2 | `results.md` failures/what-this-leaves; `05` items 1, 3, 4; loop-9 template | Commit the half-block Z₂² labelling check (all 25,920 S = 0 keys forced to P ≥ 4); restate species for all P = 4 keys (post hoc, conditional on keep/swap); replace the two-parity example; make the parity-species test an a-priori section |
| L8.3 | S2 | `results.md` species paragraph | Measure per-channel pairing or adopt L8.2; drop or label the D15 "merged in pairs" sentence |
| L8.4 | S3 | Controls description; oracle design | Call the rows_s check a consistency check; note K is single-frame; stratify the oracle (P = 36, S = 0); mention the 265 slow exact-P keys |
| L8.5 | S3 | Integrity rule implementation | Exceptions in workers; delete evidence on any failure after `Evidence()` |
| L8.6 | S3 | `p10-onsite-blocks` metadata | Record the ortools version |

## Verdict

**No S1.** The loop-8 negative (0 of 1,021,952 mixed-frame onsite screens
pass A) is exact and reproducible as far as I could test:

- every committed and reported number recounts from the full table;
- the coarse-index table is right;
- an independent stepper and certificate reproduce U, exact P and drift on 13
  screens, including both P values;
- the certified exact-P procedure is a valid proof;
- the pre-registration and amendment precede the run;
- attempt 1's 107,335 rows agree with the final run exactly.

The S2 items are about the record, not the verdict. The amendment's
disclosure misstates what was seen (L8.1). The Q8 "failure on P" has a short
a-priori explanation that covers all 25,920 S = 0 keys, which both upgrades
the sampled species description and corrects the proposed next step (L8.2).
Two species sentences outrun their evidence (L8.3). Fix L8.1–L8.3, or
disclose them, before owner sign-off and before the loop-9 pre-registration
relies on `05`.

## Closure log (orchestrator, 2026-12-06)

| Item | Status | Action |
| --- | --- | --- |
| L8.1 | closed | Recounted from attempt 1's table (107,335 rows: C8_2 96,256, Q8_2 11,079; C8 U 2–12; 2,224 S = 0 in the first 10,655 Q8_2 rows; 2,275 came from the unbuffered S = 0 file). Erratum appended to Amendment 1; `results.md` disclosure corrected (no "all S = 0", stop about 13:30 UTC). |
| L8.2 | closed | `p10_species_labelling.py` (committed before its run) solves the labelling system over GF(2) for every S = 0 key and checks the indicators with its own block arithmetic: 25,920/25,920 solvable and conserved; negative control (g = 0) rejected at 25,920/25,920; spot-checked against `rows_s`. Evidence `p10-species-labelling`. `results.md`, D17, `05` items 1, 3, 4 rewritten: species stated for all keys, post hoc, conditional on keep/swap; two-parity suggestion removed; both a-priori tests mandatory for loop 9; keep/swap proof priority raised. |
| L8.3 | closed | Sentences on "channel-dependent pairing" and "D15 species merged in pairs" removed; the species paragraph now states only what `p10-species-labelling` checks. |
| L8.4 | closed (disclosed) | `results.md` controls: s-only-rows check described as code consistency; K control single-frame only; oracle coverage (33 P comparisons, all P = 4) and shared construction stated; critic's 13-screen independent stepper and the 265 slow-recomputed S = 0 keys (262 P = 4, 3 P = 36, all equal) recorded. Stratified oracle with independent gate rebuild added to `05` item 5 for the next template. |
| L8.5 | deferred (disclosed) | Not triggered in this run; not worth a 4-hour rerun. Disclosed in `results.md`; RuntimeError in workers and evidence deletion after any failure added to `05` item 5. |
| L8.6 | deferred (disclosed) | ortools 9.15.6755 stated in `results.md` disclosures; recording it in evidence added to `05` item 5. |
