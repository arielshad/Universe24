# Critique — hostile-but-fair peer review (critic agent)

> T0.x critic pass, run in a fresh context. I had the artefacts only, not the
> session that produced them. Branch `ccr-be3db4fa-sirm3v`, HEAD `0c19150`.
> Checklist used verbatim: "Review this methodology section as if you are a
> critical peer reviewer. Check: 1. Is the research design appropriate? 2. Are
> the variables/criteria clearly defined? 3. Are there validity threats? 4. Are
> there missing controls? 5. Is the method reproducible? 6. What would a
> reviewer criticize? 7. What changes would strengthen the paper? Do not
> rewrite yet. First give critique."
> Nothing in this file changes any other file. Severity: **S1** = must fix
> before the claim stands, **S2** = should fix, **S3** = nice to have.

## What I checked myself

- `python research/experiments/harness.py`: all 7 manifests pass the hash check.
- I re-ran five scripts into a scratch directory by patching `harness.EVIDENCE`,
  so the committed evidence was not touched. All five `results_digest` values
  match the committed ones: `p0-reproduction` (f5956928…), `p1-dev` (40250f39…),
  `p2-charges` (f8babece…), `p2-exact` (6b672718…) and `p2-structure` (cada753b…).
  I did **not** re-run `p1-sweep` or `p3-scale`.
- Git order: `0310e63` (pre-registration, 07:20:56) → `1da8523` (erratum,
  07:21:14) → `c3d7db6` (P1/P2 evidence, 07:32:17) → `0c19150` (P3, 07:35:06).
  The `env.json` timestamps for P1–P3 runs start at 07:21:41, after the
  pre-registration commit.
- I recomputed the P1 statistics from `p1-sweep/cases.csv` and the P3 paired
  differences from `p3-scale/series.csv`.
- I computed the 2O decomposition of every conserved-charge space, using the
  action stated in `universe24/core/symmetry.py` ((A_k v)[k·g, R_k x] = v[g,x]),
  and confirmed it on the Engine. See the Appendix.
- I spot-checked P3 gate activity and class-count conservation at L = 15 and
  31 (seed `3_000_000+1000L`) with `p3_scale.displacement/moments` and
  `p1_sweep.blocked`.

## Strengths

1. **The pre-registration really is before the data.** The protocols, the
   falsifiability conditions and the seeds were committed (`0310e63`) before
   any P1–P3 evidence. The P2 erratum (`1da8523`) is logged, dated before the
   first P2 run, and goes in the right direction. The code uses
   c'_g = c_{g·o⁻¹} (`p2_charges.py:54`), and an independent brute-force
   Engine route gives an identical row space.
2. **Negative results are reported at full weight.** The predictions were
   recorded in advance and scored 0/4. The documented 13/16 headline is
   demoted in the ledger, not hidden.
3. **The exact-algebra design for P2 is sound in outline.** There is a
   modular-rank upper bound, an exact rational invariant-subspace lower bound,
   no floating point, and Q as a sanity check. The upper-bound inference
   (rank_p ≤ rank_ℚ ⇒ dim ker_ℚ ≤ n − rank_p) is valid. The lower bound
   (F_c∘T = F_{Mc} on an M-invariant W ⇒ F_c∘T^k = F_{M^k c}) is valid.
4. **The left-regular 2O action is correct.** `vector_multiplicity` uses
   perm[k·g, g] = 1 and χ_vec = tr R_k. This matches `core/symmetry.py`. My
   independent recomputation also gives T1 multiplicity 0 for every uniform
   family.
5. **The structural discovery is real and important.** h, o and TURN all lie
   in 2T, so the law splits into two decoupled cosets on any L. The 8 parity
   classes on even L also check out. I verified that the class indicators
   satisfy the exact local identity, which forces every quartet to lie inside
   one class (see S2.3).
6. **The reproducibility engineering is good.** It uses small manifested
   artefacts, a rewind check inside every P1 case, conservation asserts, and
   line-accurate references in `02-methodology.md` (I checked `model.py:100`,
   `:105`, `:118` and `:122`, and `engine.py:361` and `:383`).
7. **The rank-4 statistic is motivated correctly.** Rank 2 is automatic under
   cube symmetry (FRI87, as summarised in `01-literature-matrix.md`).

## Answers to the 7 checklist questions

1. **Design appropriate?** Partly. The P2 design is appropriate, but the
   vector test was run only on the uniform family (S1.1). The P1 design
   answers a narrow question: a sign test on a 7³/9³ torus over a window
   longer than the wrap time. It needs a multiplicity correction (S1.2,
   S2.7). The P3 design cannot answer RQ3 as posed. The cloud is almost
   collisionless after a few updates, and T/R is held near 3, so ballistic
   self-similarity predicts a constant A4 by construction (S1.3).
2. **Variables/criteria clearly defined?** Mostly yes: D, S2, Wilson rule,
   A4 and the seeds are all defined. Four gaps remain:
   - There is no multiplicity rule (S1.2).
   - The tie rule is asymmetric (S2.5).
   - There is no equivalence margin for "no difference" (S2.9).
   - F2.1 ("null space spanned by Q alone") is never met in any family. The
     RQ2 decision therefore rests on a vector-multiplicity criterion that was
     not pre-registered (S2.4).
3. **Validity threats?** Yes. See below: 4 × S1, 17 × S2, 9 × S3.
4. **Missing controls?** Several are missing:
   - No positive control shows that P1's protocol or P3's A4 can detect an
     effect when one exists.
   - No known-vector check validates `vector_multiplicity`.
   - P3 has no collision-activity diagnostic.
   - Neither phase was run on even L.
   - P1 has no pre-wrap window. (S2.17, S2.7, S2.9)
5. **Reproducible?** Largely yes for the parts I re-ran (5/7 digests are
   bit-identical). There are two gaps. The evidence is not bound to the code
   that ran: at run time the scripts were uncommitted, and `git_dirty` only
   inspects `universe24/` (S1.4). And `verify()` checks file hashes but never
   recomputes `results_digest` (S2.11).
6. **What would a reviewer criticise?**
   - "No linear momentum-like charge" is false for the sublattice family that
     RQ2 itself names (S1.1).
   - "Hinders at p = 1/4" disappears under any family-wise correction (S1.2).
   - "Anisotropy does not shrink with scale" is a property of ballistic
     flight, tested in a regime where the gate is almost silent (S1.3).
   - Statements about the "seam" depend on the choice of coordinates (S2.3).
   - The README still leads with the 13/16 table (S2.15).
7. **What would strengthen the paper?** The items in the gap-closure table.
   The highest-value ones are: run the vector test on the sublattice family;
   apply a pre-declared multiplicity correction; redesign P3 for a
   collision-dominated regime with paired, equivalence-margin statistics;
   bind script hashes into `env.json`; and re-run `p1-sweep` and `p3-scale`
   from the committed tree.

## Validity threats

### S1 — must fix before the claim stands

**S1.1 A conserved vector-valued linear charge exists in the sublattice family. RQ2's "no" is wrong for the family RQ2 names.**
Affects: RQ2 answer (`03-results.md:59–61`), `p2/results.md:58`
("No candidate momentum exists within linear charges of this law"), the
scope of C15, and C18.

- **The question set this test.** RQ2 and F2.2 (`00-research-question.md`)
  explicitly ask about sublattice-dependent weights. The ledger table marks
  the sublattice vector component "not tested" (`p2/results.md:24`).
- **What I found.** I decomposed the exact 8-dimensional k = 1 sublattice
  conserved space (the class counts N_0..N_7 of `p2-structure/slot_classes.csv`).
  I used the symmetry action from `core/symmetry.py`: channel g → k·g, parity
  σ → |R_k|σ mod 2. The result is **A1 + A2 + T1 + T2**, so T1 (the vector
  representation) has multiplicity **1**.
- **The explicit triple.** P = C·N with

  ```
  C = [[ 2,  2, -2, -2,  2, -2,  2, -2],   # x
       [ 2, -2, -2,  2, -2, -2,  2,  2],   # y
       [ 2, -2,  2, -2,  2, -2, -2,  2]]   # z
  ```

  (columns = class 0..7). This triple transforms by the 3×3 rotation matrices
  for all 48 elements. It is conserved by the Engine for 12 updates on 3
  random states each at L = 6 and at L = 8.
- **What it is physically.** It is a **staggered** vector: unit translations
  permute the classes (for example, P_x → −P_x under x → x+1). It is not a
  translation-invariant momentum. But it is exactly the kind of candidate
  RQ2's extension was meant to find.
- **Acceptance:**
  - `p2_exact.py` computes `vector_rep_multiplicity` for the sublattice family
    under the combined channel+site action, for k = 1..6, and writes the T1
    basis to evidence.
  - The RQ2 answer, `p2/results.md:58` and the ledger are reworded. C15 is
    restricted to translation-invariant weights. A new claim states the
    staggered vector charge, with its translation behaviour.
  - The analysis says whether any T1 component survives the requirement of
    covariance under translations.

**S1.2 The "hinders at p = 1/4" result in C13 does not survive multiplicity correction.**
Affects: C13, RQ1 answer, and the bold sentence at `p1/analysis.md:11–13`.

- **Number of tests.** The rule runs 4 bands × 2 one-sided directions. If
  p = 0.5 exactly in every band, the chance that at least one band is
  "decisive" is about 1 − 0.95⁴ ≈ 0.19.
- **What I recomputed from `p1-sweep/cases.csv`:**
  - With a Bonferroni-adjusted Wilson interval (z = 2.498), p = 1/4 gives
    176/400 → upper bound **0.5024**, so the band is inconclusive.
  - With an exact two-sided sign test, ties dropped (176 improved, 223
    worsened), p = 0.021. Holm over 4 bands gives 0.085.
  - The effect size is negligible: mean D = +9.7, SD 218, SE ≈ 10.9, so the
    mean is not distinguishable from 0. Median D = 17.
  - The pre-registration did not declare a multiplicity rule, so the
    unadjusted result follows the protocol but is not a supported finding.
- **Acceptance:**
  - C13 reads "no band favours dispersal (upper Wilson bounds 0.49–0.54).
    p = 1/4 is nominally below 0.5 at α = 0.05 per band, but not after
    family-wise correction."
  - Effect sizes (mean and median D with CIs) are reported per band.
  - Any confirmatory "hinders" claim is re-tested on fresh pre-registered
    seeds with a declared family-wise α.

**S1.3 P3 measures ballistic flight, not isotropisation. C19, C20 and RQ3 overgeneralise, and C20 rests on a degenerate L = 15 point.**
Affects: C19, C20, the RQ3 answer and `p3/results.md`.

- **The gate is almost silent.** My spot check counted blocked quartets per
  update:
  - At L = 31 (T = 11): 279, 194, 167, 85, 11, 15, then **0** for t = 6..10.
  - At L = 15 (T = 5): 4, then 0. For that seed, A4_law and A4_free are
    *identical* at T.
  - The 3D density of the expanding ball falls roughly as t⁻³, so collisions
    stop. P3 also records no gate-activity column, unlike P1.
- **Scale invariance is built into the design.** T = L//2 − R − 1 and
  R = L//8 keep T/R ≈ 3 for every L. For collisionless body-diagonal
  transport, A4 at fixed T/R is then scale-invariant. So F3.3 ("shrinks with
  scale") is expected to fail whatever the gate does.
- **C20 depends on L = 15.** L = 15 has R = 1: a 7-node "ball" with
  A4(0) = +2/5 and T = 5. Between L = 31 and 63, |A4_law| actually *falls*,
  from 0.16626 ± 0.00021 to 0.16568 ± 0.00012 (about 2.4 unpaired s.e.).
  "Does not shrink" holds only because of the L = 15 point.
- **Acceptance:**
  - C19, C20 and RQ3 are rescoped to "ball preparations at p = 1/2, R = L//8,
    t ≤ L//2 − R − 1, a regime in which the gate stops firing after ~6
    updates."
  - A new pre-registered P3 run is made in a collision-dominated regime
    (denser or larger initial clouds, or longer windows with wrap handled).
    It records gate activity per update and fixes T independently of L.
  - L = 15 (R = 1) is excluded or justified before the run.

**S1.4 The evidence is not bound to the code that produced it. Two confirmatory runs have not been reproduced.**
Affects: C13, C14 (p1-sweep), and C19–C21 (p3-scale). The other evidence
directories are closed by my reruns.

- **The recorded commit does not contain the scripts.** Every P1–P3
  `env.json` records `git_head` 1da8523. That commit does not contain
  `p1_sweep.py`, `p2_*.py` or `p3_scale.py`: they were added in `c3d7db6`.
- **The dirty check misses research code.** `git_dirty` only inspects
  `universe24/` (`harness.py:106`), so uncommitted research code reads as
  clean.
- **No hashes.** No hash of the executed scripts, of `common.py`, of
  `harness.py` or of the imported control is recorded.
- **What I could confirm.** I reproduced the p0, p1-dev and p2-* digests from
  the committed tree. That fixes those directories after the fact. p1-sweep
  (7c991f01…) and p3-scale (c1767275…) remain unverified against the
  committed code.
- **Acceptance:**
  - `env.json` records sha256 of every `research/experiments/*.py` file
    imported, and of `universe24/tests/test_model_contract.py`.
  - `git_dirty` covers `research/experiments` and `universe24/tests`.
  - Re-running `python research/experiments/p1_sweep.py` and
    `p3_scale.py` from a clean checkout reproduces 7c991f01… and c1767275…
    (logged as an artefact).

### S2 — should fix

**S2.1 For k ≥ 2, C15's counts are proved only at L = 5 (uniform) and L = 6 (sublattice).**
Affects: C15, C17.

- The sampled upper bound comes from L = 5 rows (`p2_charges.py:149`) and
  L = 6 rows (`:161`).
- For k ≥ 2, T^k is not quartet-local. Charges conserved on another L need
  not lie in W, and `vector_multiplicity` is computed on the lower-bound basis
  only.
- For k = 1 the derived identity is L-independent, so the k = 1 claim is
  fine.
- **Acceptance:** either C15 states "on L = 5 (and for charges conserved on
  every L)", or the upper bounds are repeated at L = 3, 4, 6, 7, 8 with
  matching counts.

**S2.2 The representation content is misstated, and nothing checks the vector test.**
Affects: C15, C17, `p2/results.md:45–46`.

- **The text is wrong.** The text says the period-3 charges span "two copies
  of the trivial plus E". Computed exactly: k = 1 = **A1 + A2**. The
  coset-difference N_2T − N_odd is flipped by every element outside 2T, so it
  is not trivial. k = 3 = **A1 + A2 + 2E**, so the four extra charges are
  2E, with no trivial component.
- **No artefact.** No evidence file computes the decomposition.
- **No positive control.** `vector_multiplicity` is never shown to return 1
  on a known vector space. For example, the span of the three proxy
  components c_g = R_g(1,1,1)_i would be such a space.
- **Acceptance:** `p2_exact.py` emits the full character decomposition
  (A1, A2, E, T1, T2, plus the spinorial irreps of 2O) for each family and k.
  It also asserts multiplicity 1 on the proxy span. The text is corrected.

**S2.3 C18: the "non-interacting" argument is undocumented, "meet only at the seam" depends on coordinates, and P3 is misframed.**
Affects: C18, the P1 and P3 threat paragraphs (`p1/analysis.md:64`,
`p2/results.md:67`, `p3/results.md:55`), and `05-limitations-next-steps.md`
S2.1.

- **The non-interaction argument is not written down.** The engine test
  shows only that class counts are conserved. The step from conservation to
  non-interaction follows from the exact local identity (rotating single-bit
  words force κ'_{j+1} = κ_j, and held 3-words force κ'_j = κ_j, so every
  quartet lies in one class). It is not written down, and no
  trajectory-independence test like the S1 coset test exists for the 8
  classes.
- **There is no seam on a torus.** A translation-invariant torus has no seam.
  The classes are coupled only through wrap-around (non-contractible) paths
  on odd L.
- **P3 is misframed.** P3 never wraps (T is chosen so it cannot). Its odd-L
  runs are therefore *also* 8 decoupled subsystems. I verified that class
  counts are conserved at L = 15 and 31 through T. "Odd L only. On even L the
  8 parity subsystems never mix" is the wrong framing.
- **The evidence is thin.** The odd-L bulk check is 2 updates
  (`p2_structure.py:139`). "20/20 changed" shows non-conservation, not where
  the coupling happens.
- **Acceptance:**
  - A written proof of the quartet-in-class lemma.
  - An Engine test that flipping all slots of classes ≠ k leaves class k's
    trajectory unchanged on even L.
  - C18 reworded: "on odd L, classes couple only via wrap-around paths".
  - The P3 threat text corrected.

**S2.4 P2 protocol deviations are not logged, and the decision rule is not the pre-registered one.**
Affects: C15–C18.

- **Sample sizes differ.** `formulation.md:63` pre-registers "200 fresh
  random configurations at L = 7". `p2_exact.py:193` uses 200 only for
  k ∈ {1, 3, 6} and 20 for k ∈ {2, 4, 5}. The sublattice family uses 100 at
  L = 6.
- **Bases are missing.** Sublattice bases are not exported, although
  "reported with its basis" was pre-registered.
- **The pre-registered rule never applies.** F2.1 ("spanned by Q alone") is
  never satisfied. The machine answer is `'see families'` (`p2-charges/summary.json`),
  and "no" comes from an added vector criterion.
- **The docstring describes an unused route.** The `p2_charges.py:7–12`
  docstring describes a proof route (rank_p = n − 1) that is never taken.
  The inference actually used (dimension ≤ n − rank_p) is not stated there.
- **Acceptance:** a "Deviations" section in `p2/formulation.md`, the
  sublattice bases in evidence, and a docstring that describes the bound
  actually used.

**S2.5 The P1 tie rule is asymmetric and produces spurious per-cell "hinders" results.**
Affects: `p1/analysis.md:31–34`, and C13 at p = 1/8.

- Ties count as non-improvement for both F1.1 and F1.2
  (`p1_sweep.py:79`, `:93–99`).
- Cells 0 and 8 (s = 2, p = 1/8) are "decisive hinders" only because of ties.
  Among non-ties they are 39 vs 35 and 38 vs 35 improved/worsened (sign-test
  p = 0.73 and 0.82). So 2 of the 3 "decisive" cells are artefacts.
- **Acceptance:** pre-register a symmetric rule (a three-way outcome, or a
  sign test excluding ties with tie counts reported), and correct the
  per-cell narrative.

**S2.6 P1 has per-cell multiplicity, a sign-only outcome, and no stated bounds.**
Affects: C13 and `p1/analysis.md`.

- The 16 per-cell decisions and the 4 secondary analyses are reported
  without correction.
- "No advantage" should be stated as an upper bound on the improvement
  fraction (0.489–0.544 at 95% per band), not as "none".
- **Acceptance:** report bounds and effect sizes; flag per-cell results as
  descriptive.

**S2.7 P1 mixes wrap-around and recurrence with dispersal.**
Affects: C13 and C14.

- The window is 30 updates on L = 7 and 9. A carrier reaches the boundary in
  about 3 updates. The free zigzag returns along each axis on a period of
  about 3L (21 at L = 7), inside the window.
- D therefore mixes torus mixing and control recurrences with dispersal. The
  methodology lists only part of this (S2.2, S2.3).
- **Acceptance:** a pre-registered repeat on even and larger L (and with a
  pre-wrap window), reporting D before and after the first wrap separately.

**S2.8 C14 uses a plug-in probability.**
Affects: C14 and `p1/analysis.md:49` ("highly unrepresentative").

- P(≥13/16) = 0.0035 treats 0.45 as known.
- The posterior predictive with a Jeffreys prior from 45/100 gives 0.0060.
  At the cell's upper Wilson bound 0.548 it gives 0.027.
- The 45/100 also uses the secondary snapshot metric, with 2 ties counted as
  non-improvement.
- **Acceptance:** report the predictive probability and the sensitivity
  range, and drop "highly".

**S2.9 The P3 statistics are unpaired, the decision has no margin, and the pre-registered outputs are not all reported.**
Affects: C19 and C20.

- **The comparison should be paired.** Law and free share each seed, so the
  natural statistic is the paired difference. From `series.csv`, the mean of
  |A4_law| − |A4_free| is +8.5e−6 ± 3.1e−4 at L = 15, +5.2e−5 ± 3.1e−4 at
  L = 31, and +1.0e−4 ± 7.9e−5 at L = 63.
- **The rule flips on noise.** F3.2 has no equivalence margin, so it can flip
  on 10⁻⁵ differences. "No measurable difference" (`p3/results.md:27`) is a
  post hoc reinterpretation.
- **Pre-registered outputs are missing.** ΔA4(t) (`observables.md:24`) is not
  reported, and the fraction inside the ball is recorded for the law only.
- **The weighting hides the core.** A4's r⁴ weighting is dominated by the
  ballistic front, the carriers that never collided. That makes it as
  insensitive as possible to isotropisation in the core.
- **Acceptance:**
  - Paired differences with a pre-declared equivalence margin (TOST).
  - ΔA4 reported.
  - A shell-resolved or core-weighted A4 added as a pre-registered secondary.

**S2.10 Pilot runs before pre-registration are not disclosed.**
Affects: all P1–P3 claims.

- `observables.md:57` quotes L = 63 timings, and `02-methodology.md` mentions
  a first P0 run on the installed copy. So runs happened before the
  pre-registration was committed.
- **Acceptance:** a pilot log listing every run before `0310e63` and what
  outputs were seen.

**S2.11 The verifier checks integrity, not reproducibility, and the two-run claim has no artefact.**
Affects: RQ0 (`03-results.md:57`), F0.2, and `ai-disclosure.md` ("Verifier role").

- `verify()` (`harness.py:148–156`) re-hashes listed files only. It never
  recomputes `results_digest` from the hashes and does not flag unlisted
  files.
- "results_digest reproduces across two runs" has no second-run artefact. I
  did reproduce p0's digest.
- **Acceptance:**
  - `verify()` recomputes the digest and rejects extra files.
  - A `reproductions.csv` (run, platform, digest, match) is committed.
  - The CI job from `05-limitations-next-steps.md` is added.

**S2.12 `env.json` does not capture enough.**
Affects: all claims.

- It has no script hashes (see S1.4), no `--workers` or CPU count, and no
  lockfile or `pip freeze`.
- It records Python 3.13.18, which is outside the CI matrix (3.11 and 3.12,
  `.github/workflows/ci.yml`). The "any platform, bit for bit" claim
  (`harness.py` docstring) is untested.
- **Acceptance:** extend `env.json`, and reproduce the digests on a second
  platform and Python version.

**S2.13 The control is imported from the test package.**
Affects: C7, C13, C14, C19 and C20.

- `common.py:22` imports `unconditional_transport` from
  `universe24/tests/test_model_contract.py:78`.
- `pyproject.toml:18` excludes `universe24.tests*` from the distribution, so
  the harness works only from a source tree.
- A refactor of a test file silently changes the control, and the change is
  recorded nowhere (the law hash does not cover it).
- **Acceptance:** record the control's source hash in `env.json`. Add a
  harness-level self-test that the control reproduces C7 (symmetric burst =
  law) before every run. Or move the control to a research module that the
  test imports.

**S2.14 C4 overclaims coverage.**
Affects: C4 and `02-methodology.md:29`.

- P3 asserts total occupation only at the 3 measurement marks
  (`p3_scale.py:63–66`), not at every update.
- "Node change equals signed edge currents" is checked only in P0 R10, never
  on P1 or P3 runs.
- **Acceptance:** assert per update in P3, or reword C4 and the methodology
  row.

**S2.15 The docs contradict the ledger.**
Affects: C11–C14 and the README.

- `README.md:11–12` ("Some tested preparations disperse better than free
  transport") and the 13/16 table (`README.md:103–106`) still lead with the
  13/16 result.
- The same holds for `docs/MODEL.md:144–146`, `docs/PHYSICS.md:45` and
  `docs/LOAD_DISTRIBUTION.md:65`. Only `README.md:119–125` qualifies it.
- `05-limitations-next-steps.md:10` lists the "critique" as complete before
  this file existed.
- **Acceptance:** add a "see C13/C14" qualifier next to every 13/16 mention
  (human decision on wording), and correct the gate table.

**S2.16 RQ0 completeness is asserted, not shown.**
Affects: RQ0 ("20/20 quantitative claims").

- No inventory of every numerical statement in README and `docs/` exists.
  The 20 were chosen by the same agent.
- **Acceptance:** commit an enumerated inventory (a grep of numerals and
  quantitative phrases). Map each entry to an R-row or exclude it with a
  reason.

**S2.17 Positive controls are missing.**
Affects: C13, C15, C19 and C20.

- No experiment shows that the P1 protocol, or P3's A4, would detect a real
  dispersal or isotropisation effect.
- No known-vector check validates the P2 multiplicity routine (S2.2).
- **Acceptance:**
  - A measurement-only positive control in the analysis layer, clearly not a
    law. For example, a random-direction reversible walk applied by the
    harness, which should drive A4 toward 0 and give improvement fractions
    well above 0.5.
  - Or a power analysis on synthetic outcomes.

### S3 — nice to have

- **S3.1 The rank routine hides a rank-n anomaly.** `rank_mod_p` stops at
  n − 1 pivots (`p2_charges.py:91–92`), so a rank-n result (Q not conserved,
  which would mean a bug) cannot be seen. Acceptance: compute the full rank
  and assert ≤ n − 1.
- **S3.2 C21 is an upper bound only.** `max_bits` is initialised at 2
  (`p3_scale.py:61`), and the r bank is not checked. The claim cannot detect
  < 2 bits and says nothing about r. Acceptance: start at 0, include r, and
  state the claim as an upper bound.
- **S3.3 Digested files contain floats.** `summary.json` and `series.csv`
  floats come from numpy reductions and `**0.5`. Across numpy builds this may
  break "bit for bit". Acceptance: digest the exact rationals (already in
  `A4_*_exact`) and keep floats out of digested files, or round them.
- **S3.4 p2_exact depends on another run's evidence.** It reads the committed
  `p2-charges/summary.json` (`p2_exact.py:166–169`, which also contains dead
  code, as does `:143`). Acceptance: pass the upper bounds explicitly, or
  hash the dependency in `seed.json`.
- **S3.5 C16's wording needs support.** "Two copies" implies the sectors are
  isomorphic, related by a rotation outside 2T. This is neither stated nor
  verified. Independence was tested on occupation only, for one state.
  Acceptance: state the isomorphism and test the a and r banks too.
- **S3.6 P3 cost figures are contaminated.** P3 ran concurrently with P1
  (`env.json` 07:22:38 vs 07:22:23). The `runtime.json` figures, and the
  "2.8 s/update" and "18 s" statements, are therefore load-contaminated.
  Acceptance: label them, or re-time in isolation.
- **S3.7 The harness changed after P0.** The digest exclusion set changed
  after the P0 evidence (`c3d7db6` adds `runtime.json`), so P0's manifest
  `digest_excludes` differs. It is harmless, but should be logged.
- **S3.8 The P2 protocol was edited in the evidence commit.**
  `p2/formulation.md` was edited again in `c3d7db6` (cosmetic line split).
  Acceptance: freeze protocols with a tag, and log any edit under
  "Deviations".
- **S3.9 Spell out the FRI87 mapping.** FRI87's rank-4 criterion concerns the
  lattice velocity-moment tensor. A4 of the spatial cloud is a proxy, and the
  mapping should be stated, including the body-diagonal effective velocity
  set R_g(1,1,1).

## Gap-closure table

| Threat | Script/doc change needed | Acceptance criterion |
| --- | --- | --- |
| S1.1 sublattice vector charge | `p2_exact.py`: vector/character decomposition for the sublattice family under (k·g, \|R_k\|σ); export T1 basis; reword RQ2, C15 and `p2/results.md:58`; new claim with translation behaviour | Evidence shows T1 multiplicity per k; ledger no longer says "no linear momentum-like charge" without the translation-invariance qualifier |
| S1.2 multiplicity in C13 | `p1_sweep.py`: family-wise-adjusted intervals plus effect sizes; reword C13 and `p1/analysis.md` | C13 states adjusted result (p = 1/4 inconclusive at FWER 0.05); mean/median D with CI reported |
| S1.3 P3 regime | New pre-registered P3 protocol: collision-dominated regime, T independent of L, gate activity logged, L=15/R=1 removed; rescope C19/C20/RQ3 now | Blocked-quartet series in evidence; C19/C20 text names the regime; F3.3 not decided by a degenerate size |
| S1.4 code binding | `harness.py`: hash imported scripts and control into `env.json`; widen `git_dirty`; rerun p1-sweep, p3-scale | Rerun digests equal 7c991f01… and c1767275…; `env.json` lists script SHA256s |
| S2.1 L-dependence of k≥2 counts | Repeat sampled bounds at several L, or scope C15 | Counts equal at L = 3..8, or C15 names L = 5 |
| S2.2 rep content | `p2_exact.py`: full character table output plus proxy positive control; fix `p2/results.md:45–46` | Decomposition A1+A2(+2E) in evidence; proxy span returns T1 = 1 |
| S2.3 C18 wording/proof | Write the quartet-in-class lemma; add 8-class trajectory-independence Engine test; reword "seam"; fix P3 threat text | Test passes on L = 6, 8; text says "wrap-around paths" |
| S2.4 P2 deviations | Add Deviations section; export sublattice bases; fix `p2_charges.py` docstring | Every departure from `formulation.md` listed with reason |
| S2.5 tie rule | Symmetric decision rule in a new pre-registration; correct per-cell narrative | Cells 0/8 no longer reported as decisive |
| S2.6 per-cell multiplicity | Mark per-cell and secondary results descriptive; report bounds | Analysis states upper bounds, not "no advantage" |
| S2.7 wrap/recurrence | Pre-registered repeat on even and larger L with pre-wrap window | D reported pre- and post-wrap; even-L result in ledger |
| S2.8 C14 probability | Predictive probability and sensitivity | C14 cites 0.006 (predictive) and 0.027 (upper bound) range |
| S2.9 P3 stats | Paired TOST with declared margin; report ΔA4 and free inside-fraction; add core-weighted A4 | Evidence has paired CI per L and margin decision |
| S2.10 pilots | Pilot log | All pre-`0310e63` runs listed |
| S2.11 verifier | `verify()` recomputes digest, rejects unlisted files; `reproductions.csv`; CI job | Tampered digest or extra file fails verification |
| S2.12 env capture | Add workers, CPU count, lockfile; second platform and Python | Digests match on a second platform and Python |
| S2.13 control import | Hash control source; pre-run C7 self-test, or move control | `env.json` has control hash; self-test in every run |
| S2.14 C4 coverage | Per-update asserts in P3, or reword | C4 text matches the checks actually run |
| S2.15 docs contradictions | Qualify every 13/16 mention; fix gate table | No unqualified 13/16 headline remains |
| S2.16 RQ0 inventory | Enumerated inventory file | Every numeral in README/docs mapped or excluded |
| S2.17 positive controls | Harness-side positive controls for P1/P3; synthetic power check | Controls show the statistics detect a planted effect |
| S3.1–S3.9 | As listed | As listed |

## Appendix — how to reproduce my checks

The decomposition uses the action from `core/symmetry.py`. Each group element
k maps slot (g, σ) to (TAB[k][g], |R_k|σ mod 2). Class labels come from
`p2-structure/slot_classes.csv` (`labels[g, σ]`). In outline:

```python
# for each k: class permutation perm_k[a] = labels[TAB[k][g], |R_k|σ mod 2] for any (g,σ) with labels[g,σ]=a
# T1 multiplicity = (1/48) Σ_k (#fixed classes of perm_k) · tr(R_k)          -> 1
# vector triple: C[j] = Σ_k R_k[j,0] · (k · e_0), with (k·w)[perm_k[a]] = w[a]  -> the C above
# check: for all k, k·C[i] equals Σ_j R_k[j,i] C[j]; and C @ class_counts is constant under Engine steps at L=6, 8
```

For the uniform families, the same projector-trace method on
`p2-exact/basis_uniform_k{1,3}.json`, with perm[k·g, g], gives k = 1: A1 + A2
and k = 3: A1 + A2 + 2E. Both give T1 = 0, which agrees with the ledger.

---

## Closure log (orchestrator response, 2026-11-30)

The critique above is the critic agent's text, unchanged. This section
records what was done about it. The research manager decides whether each
closure is sufficient.

### S1 — all closed

| Threat | What was done | Evidence | Status |
| --- | --- | --- | --- |
| S1.1 Staggered vector charge | Confirmed exactly by two independent methods: character decomposition (A1+A2+T1+T2) and a direct solve of the equivariance equations, with the proxy momentum as a positive control. The triple is conserved on the Engine at L = 6 and 8, and each component flips sign under a unit translation along its axis. No translation-invariant vector triple exists. C15 restricted to translation-invariant weights; C22 added; RQ2 answer reworded | `experiments/p2_representation.py`, `evidence/p2-representation/` | closed |
| S1.2 Multiplicity in P1 | Exact sign tests with Holm correction over 4 bands; mean and median effects with CIs per band; ties-dropped per-cell table. No band is significant after correction (p = 1/4: 0.021 → 0.085). C13 and the RQ1 answer rescoped | `experiments/p1_effects.py`, `evidence/p1-effects/` | closed |
| S1.3 P3 measured ballistic flight | Gate activity in the P3 design recorded per update (silent from update 6). C19/C20 rescoped to that regime. New pre-registered P3b (committed `262750b` before its run) in a collision-dominated background with T fixed independently of L, gate activity and conservation at every update, and paired statistics with Holm correction. Result: small isotropising effect in 4/4 cells (C23) | `p3/p3b-preregistration.md`, `experiments/p3b_response.py`, `evidence/p3b-response/` | closed |
| S1.4 Provenance | `env.json` now records SHA256 of every experiment script, the control test file and `model.py`, and git state of `universe24/` and `research/experiments/`. p1-sweep (`7c991f01…`) and p3-scale (`c1767275…`) were rerun from the clean committed tree and reproduced bit for bit. P0 and P2 directories were also rerun for provenance (see the reproduction log in `HANDOFF.md`) | `evidence/*/env.json` | closed |

### S2 — closed or recorded

| Threat | Action |
| --- | --- |
| S2.1 k ≥ 2 counts proved on one L | Scope stated in `p2/results.md` and C15; repeating at other L remains open |
| S2.2 Representation misstated | Corrected (A1+A2; A1+A2+2E), with an artefact and a positive control |
| S2.3 Seam wording, undocumented decoupling | Reworded as coordinate-dependent; the argument is in `p2/results.md` items 1 and 3 |
| S2.4 P2 deviations | Deviations section added to `p2/formulation.md` |
| S2.5, S2.6 Tie rule, per-cell multiplicity | Ties-dropped table; per-cell decisions labelled uncorrected |
| S2.8 Plug-in probability | Jeffreys predictive 0.006 and range 0.0035–0.027 reported; "highly" dropped |
| S2.9 Unpaired P3 statistics | P3b uses paired t-intervals with Holm; P3 retained as is, rescoped |
| S2.10 Pilot runs | `research/pilot-log.md` |
| S2.11 Verifier | `harness.py verify` recomputes the digest and flags unlisted files |
| S2.12 env.json | Code hashes and broader git state added |
| S2.13 Control in the test package | Kept deliberately as the single definition; hashed in `env.json`; noted in the methodology |
| S2.14 C4 coverage | C4 reworded; P3b asserts conservation at every update |
| S2.15 Docs contradict ledger | Notes added to README, `docs/MODEL.md`, `docs/LOAD_DISTRIBUTION.md`, `docs/PHYSICS.md` |
| S2.7, S2.16, S2.17 | Recorded in `05-limitations-next-steps.md` |

S3 items are parked in `05-limitations-next-steps.md`.
