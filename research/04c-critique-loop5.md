# Critique of loop 5 (larger face-edge gates)

> Critic agent, zero-trust review. Scope: `research/loop5/preregistration.md`,
> `research/loop5/results.md`, `research/experiments/p7_certificates.py`,
> `p7_octets.py`, `p7_h16_sample.py` (with what they use from `candidates.py`),
> `research/evidence/p7-certificates`, `p7-octets`, `p7-h16-sample`, ledger rows
> D11 and D12 in `research/03-results.md`, and the loop-5 sections of
> `research/05-limitations-next-steps.md` (HEAD `a9d32e8`).
> I judged only the committed files. Severity: **S1** = must be fixed before
> the claim stands; **S2** = should be fixed, or the claim narrowed;
> **S3** = minor. I changed no committed file. My checks ran from scratch
> scripts outside the repository; the constructions are written out below so
> they can be reproduced. Nothing here signs a gate.

## What I checked (all from the repo root)

| Check | Result |
| --- | --- |
| `harness.py` on `p7-certificates`, `p7-octets`, `p7-h16-sample` | all pass |
| `env.json` of the three runs | `git_dirty: false`. `git_head` is `c980431`, `8da0a5c` and `f2132ee`. The `code_sha256` of `p7_*.py`, `candidates.py` and `harness.py` equals the current files |
| Pre-registration before evidence | holds. Pre-registration `550c14a` at 21:34:27, first evidence (`p7-certificates`) at 21:34:48 / committed 21:35:49. See L5.2 for when the Stage 1 family was chosen |
| H = ⟨K, h₀⟩ | order 16, one involution (the central element), element orders 1, 2, 4×10, 8×4: generalised quaternion Q16 |
| Subgroups of H | orders 1, 2, 4×5, 8×3, 16. Straddling (not inside K): 4 × C4 (the quartets ⟨h⟩ for the 8 edge roots), 2 × Q8, H. This is complete, and every subgroup of Q16 has two generators, so `generate([a, b])` finds them all |
| Block geometry | for 3 roots g, every g·j with j ∈ K has frame n_g, and every g·j with j ∉ K has frame −n_g. Re-rooting a block at g·j′ with j′ ∉ K gives the same slot positions, so "g·j at x if j ∈ K, else at x + n_g" is well defined |
| Stage 0 positive control, **pair by pair** | `certificate(⟨h⟩, o)` equals `p5-species` `species_exist` for all 384 (h, o): 0 mismatches. The script itself only checks the total, 224 |
| Monotonicity of certificates (J ⊂ J′ ⇒ cert(J′) ⊆ cert(J)) | holds for all 21 nested pairs. H is certified for o ∈ {0, 1, 3, 7, 14, 23, 33, 43} |
| `degree_slot0` vs a brute-force Möbius transform | equal on 40 random permutations of 2⁴ and 2⁸ words. A planted degree-8 slot function is reported as 8 |
| `rows_for`, `drift_ok` on quartet blocks vs `candidates.uniform_rows`/`sublattice_rows`/`drift` with spec (a1, a2, a2, a3) | 16/16 random (h, o, gate): identical U, P_upper and drift |
| Octet family re-check | 3,000 random weight-indexed gates plus all 98 "uniform except one weight" gates: 0 non-uniform gates admissible. Agrees with `p7-octets` (4 admissible per Q8, all uniform) |
| `p7-octets/screen.csv` U values | U = 48 / ord(s) for 224/224 rows, as expected for a channel permutation c → c·s |
| H-family re-check (vectorised and cross-checked against `admissible`) | 1,736 "uniform except one weight" 16-slot gates: 0 admissible |
| **Fredkin-type gates (pre-registered, not run)** | 24 distinct interacting octet gates (both Q8) and 8 tested 16-slot gates, all J-equivariant, count-preserving, bijective, **degree 3 forward and inverse**. See L5.1 |
| Fredkin octet gates screened (U, P upper bound, drift) for every open (J, o): 672 candidates | 0 pass A. U ∈ {6, 8, 12, 24}; P_upper ∈ {32, 48, 96}; minimum P_upper 32, below the family minimum of 48 |

## Strengths

- **The algebra is right.** H is Q16, the seven straddling subgroups are
  correctly identified and named, and the block geometry matches the
  face edge (8 channels at x with frame n, 8 at x + n with frame −n).
- **Stage 0 is correct and exact.** All constraints are differences over
  GF(2) (`φ(a) + φ(b) = const`), so the BFS-with-free-constants solve over the
  8 choices of v decides consistency exactly. The condition (every slot of a
  J-block shares λ, and the relabelling shifts λ by v) is sufficient for 8
  conserved species under **any count-preserving** J-gate on even lattices.
  The quartet control reproduces `p5-species` pair by pair, not just in total.
- **Stage 1 machinery is correct.** The right-multiplier map S ↦ S·t_|S|
  commutes with left multiplication by J, preserves counts and is a
  bijection, because each weight class is permuted. Checking slot 0 is enough,
  because equivariance makes every output slot a relabelling of slot 0. The
  Möbius degree and the inverse table are correct. `rows_for` and `drift_ok`
  reproduce the audited quartet functions exactly.
- **The family result itself holds.** In the weight-indexed family, only the
  4 uniform gates per Q8 have degree ≤ 3, and those are linear channel
  permutations, so there is no interaction. Reading them as plain transport
  is correct.
- **Honest scoping in places.** D12 names the family and labels H "sampled".
  `results.md` says the 224 screened candidates were expected to fail. The
  candidates stay in `research/` and are not installed.
- **Provenance is clean.** The pre-registration came first, every run was
  made from a clean committed tree, and the manifests verify.

## Answers to the six questions

1. **H and geometry:** correct (table above).
2. **Certificate:** correct and sufficient. Two caveats are missing from the
   text: count preservation and even L (L5.7). The quartet control
   reproduces `p5-species` exactly, pair by pair.
3. **Right-multiplier family:** construction, equivariance, bijectivity,
   degree and the inverse table are all correct. "Only the 4 uniform gates" is
   right and correctly read as no interaction. However, the family is **not**
   "the exact generalisation" of P5 (L5.4). And it is not representative of
   degree-≤3 octet gates: a Fredkin family has many interacting members
   (L5.1). The 300-gate H sample has essentially no power (L5.3).
4. **`rows_for` / `drift_ok`:** correct. The U/P numbers are exactly what a
   channel permutation gives (U = 48/ord(s); P = 192 when s = 1 and the
   sublattice class alternates).
5. **Within what was proved?** No. The headline, the "Why" paragraph and the
   "what remains" section generalise from one family to all larger-block
   gates, and the generalisation is false (L5.1). The pre-registered Fredkin
   search was **not** done, and its replacement is not disclosed as a
   deviation (L5.2).
6. **Provenance:** clean. One point: the Stage 1 family was committed after
   the Stage 0 evidence (L5.2).

## Threats

### L5.1 (S1) — Interacting degree-3 octet and 16-slot gates exist; the "degree obstruction" narrative is false

**Claims affected:** `results.md` l.9–12 ("The obstruction moves from the
physics to the degree rule … every interacting gate tried needs polynomials of
degree > 3"), l.49–59 ("With 8 or 16 slots, the same dependence needs
higher-degree terms, so the degree rule excludes it"), l.61–69 (the
"contract itself has to change" dichotomy as the consequence);
`05-limitations-next-steps.md` l.22 ("General search needs an ILP/SAT
solver"), l.77 ("what remains is a decision, not a computation"), l.83–85
(item 2's premise); commit subject `a9d32e8`. D12 as worded, restricted to the
family, is **not** affected.

**Evidence.** Let −1 be the central element and m ∈ J an element of order
4. Define the gate on the slots {g·u : u ∈ J}:

1. For every pair {u, −u}, look at the partner pair {u·m, −u·m}. If the
   partner pair is *balanced* (both slots occupied or both empty), exchange
   the contents of u and −u. Otherwise leave them.
2. Right-multiply by a fixed crossing t ∈ J \ K.

The partner of the partner pair is {−u, u}. Step 1 never changes whether a
pair is balanced, so step 1 is an involution: a layer of Fredkin gates whose
controls are unchanged by the layer. It is J-equivariant by construction and
count-preserving. Its slot polynomial, x_u + c·(x_{−u} − x_u) with
c = 1 − x_p − x_q + 2x_p x_q, has degree 3, and so does its inverse. A
variant uses "unbalanced" as the control. Checked exhaustively on all 2⁸
words (bijection, counts, W(vS) = vW(S) for all v ∈ J, degrees 3/3) for 48
choices of (m, t, control) per Q8, which give 24 distinct gates. Checked on
all 2¹⁶ words for 8 gates on H (equivariance on 4,000 random words × 16
group elements). None equals a uniform right multiplication. These are
exactly the "Fredkin-type controlled exchanges" that the pre-registration
named as the starting family.

**What it does and does not show.** It refutes "the degree rule excludes
interaction on 8 or 16 slots" and "only a solver can make progress". A
solver-free search took seconds. It does **not** show that a fully coupled
law exists. In my scratch screen of the 24 octet gates against all 28 open
(Q8, o), 0 of 672 pass Stage A (U ≥ 6). But the minimum P_upper is 32, below
the right-multiplier minimum of 48, so interaction does remove charges.

**Acceptance:** `results.md`, `05`, D12 and the RQ6 answer no longer state
or imply that larger-block interaction needs degree > 3. The "decision, not
a computation" framing is withdrawn. The Fredkin family (at least the
construction above, with all m, t, control variants on Q8 and H, and
compositions of commuting Fredkin layers) is screened under the
pre-registered measurements, with committed evidence.

### L5.2 (S1) — The pre-registered Stage 1 search was replaced without disclosure

**Claims affected:** RQ6 answer; D12; `results.md` l.32–36.
**Location:** `preregistration.md` l.29–31 ("starting from gates built from
Fredkin-type controlled exchanges inside a block"); `p7_octets.py` docstring
l.5–8; `results.md` (the word "Fredkin" appears nowhere).

The protocol fixed the starting family as Fredkin-type controlled exchanges.
The run used a different family (weight-indexed right multipliers). That
family first appears in `p7_octets.py` (`926a35c`, 21:36:08), after the
Stage 0 evidence was committed (21:35:49). `results.md` presents it as "the
family" with no deviation note, and the pre-registered family was never run.
L5.1 shows the difference matters: the pre-registered family contains
interacting admissible gates, and the substitute contains none.

**Acceptance:** `results.md` has a "Deviations from the pre-registration"
section that names the substitution, says when it was made and why, and is
labelled post hoc. The pre-registered family is then run (see L5.1), or its
absence is stated as the main limitation of RQ6.

### L5.3 (S2) — The 300-gate H sample cannot support "no 16-slot gate"

**Claims affected:** D12 ("no interacting … 16-slot gate meets degree ≤ 3"),
`results.md` l.41, `05` l.22.
**Location:** `p7_h16_sample.py` l.21, l.35.

The family has 8 × 16¹⁴ ≈ 5.8 × 10¹⁷ members. In the octet case, the
admissible members are 4 in 10⁶, and all of them are uniform. A uniform
random sample of 300 therefore has essentially zero probability of hitting
any admissible non-uniform member, even if many existed, so 0/300 is not
evidence. The uniform-gate control is not a sampled hit and does not
measure power. (My 1,736 structured "one weight deviant" H gates are also
all inadmissible, which is mild support but not a proof.)

**Acceptance:** D12 is narrowed to octets, with H reported as "not
determined (300 random samples; no power)". Alternatively, an exhaustive or
structured argument for H is committed, for example a proof that a
non-uniform t_k forces degree > 3, checked by machine.

### L5.4 (S2) — "Exact generalisation of the P5 quartet gates" is false

**Location:** `results.md` l.34–36; `p7_octets.py` l.7–8 and l.142 ("P5: all
64") against the control's "32/32"; `05` l.22 ("natural family").

The P5 family (`candidates.gate_family`, 64 gates, all admissible) gives the
adjacent and opposite weight-2 orbits independent σ-powers. On the quartet,
the weight-indexed family is the 32-gate subfamily (a1, a2, a2 mod 2, a3).
The faithful generalisation chooses a right multiplier per **left J-orbit
of subsets**, which for Q8 means 35 non-trivial orbits (Burnside: (256 + 16
+ 6·4)/8 = 37, including ∅ and J). Such a map is not automatically a
bijection, so it needs checking. The positive control therefore reproduces
half of P5, not P5. The searched family is much smaller than the text
suggests.

**Acceptance:** the text calls the family "weight-indexed right multipliers
(the 32-gate subfamily of P5 on quartets)". Optionally, the orbit-indexed
family is screened with a bijection check.

### L5.5 (S2) — The pre-registered prediction was falsified and not reported

**Location:** `preregistration.md` l.41–44 ("Certificates exist for most
(J, o)"); `results.md` l.20–30.

Certificates exist for 12/48 (Q8_0), 28/48 (Q8_1) and 8/48 (H). That is a
minority for two of three blocks, and 48/144 = 33 % overall. `results.md`
does not compare the outcome with the prediction.

**Acceptance:** `results.md` states that the first half of the prediction
failed for Q8_0 and H, held for Q8_1, and failed overall. It treats the
second half ("hard to find within the budget") as untested, because of
L5.2.

### L5.6 (S2) — `05` still has the pre-loop text, which contradicts the new section

**Location:** `05-limitations-next-steps.md` l.66–75 ("needs a design
decision on which symmetric sub-family to screen. This is the natural next
research question") sits under "Loop 5 (run; …)" and is followed by l.77–86,
which says the remaining steps are decisions.

**Acceptance:** one coherent loop-5 section. It states which families were
screened (weight-indexed right multipliers, exhaustive on Q8), which were
not (the pre-registered Fredkin family, orbit-indexed multipliers, H beyond
the sample), and that solver-free constructive searches remain open
computations.

### L5.7 (S3) — The certificate claim omits its hypotheses

**Location:** `results.md` l.28–30 ("**every** gate on those blocks, of any
degree, keeps 8 non-interacting species"); D11.

The statement holds for count-preserving block gates on even L, which is
what `p5-species` says ("on even lattices"). Absence of this affine
certificate also does not show that the species *can* be broken. D11's
"could in principle" is acceptable, but the converse is never tested. No
dynamical oracle check of an octet certificate was run, although P5 ran one.

**Acceptance:** "count-preserving" and "even L" are added. Optionally, an
oracle check is run for one certified (Q8, o) with an interacting
(Fredkin) gate, and for one uncertified pair.

### L5.8 (S3) — The 224-candidate screen is uninformative and inflates D12

**Location:** D12 "0 of 224 octet candidates pass"; `results.md` l.43–47.

The 4 admissible gates per Q8 are channel permutations. Their U is fixed in
advance as 48/ord(s) (verified 224/224), so they fail by construction. As
evidence, the screen contributes nothing beyond "permutations do not
interact".

**Acceptance:** this part of D12 is labelled a sanity check, not a result.

### L5.9 (S3) — Controls are weaker than they look

`p7_certificates.py` l.96–102 checks only the total of 224, not the
per-pair agreement. That agreement holds (my check), but the script should
assert it. The Stage 1 positive control (quartets 32/32) cannot detect a
degree routine that under-reports, because a 4-slot count-preserving gate
rarely reaches degree 4. No negative control (a planted degree-≥4 gate) is
committed.

**Acceptance:** a per-pair assert in `p7_certificates.py`, and a planted
high-degree gate in `p7_octets.py` that must be rejected.

### L5.10 (S3) — Smaller protocol deviations

The pre-registration says "exact P"; the script uses the GF(p) upper bound
(`P_upper`). This is harmless here, because no candidate is near
P_upper = U, but it is undisclosed. The budget "at most 10,000 gates per
(J, o)" sits uneasily with 1,048,576 gates per Q8 passing the degree
filter. Clarify that the budget counts screened gates. The first
`p7_octets` run evidently failed in its summary step (fix `8da0a5c`, rerun
at 21:58:43); this is not logged.

**Acceptance:** one sentence each in a deviations section.

### L5.11 (S3) — Contract rules other than 1–4

The pre-registration asserts rules 1–4 for degree-≤3 J-gates. It does not
discuss rule 4's "old-a dependencies are acyclic", nor rule 9 ("edge
quartets couple neighbours"). An octet or 16-slot gate would change the
sector that rule 9 describes, so adopting one needs a rule-9 change as well
as a new law ID.

**Acceptance:** `results.md` or `05` notes that adopting a larger-block gate
also touches rule 9, and that Stage B (acyclicity) was never reached.

## Gap-closure table

| ID | Sev. | Claims | Required action | Acceptance criterion |
| --- | --- | --- | --- | --- |
| L5.1 | S1 | RQ6 answer, `results.md` l.9–12, 49–69; `05` l.22, 77–86 | Withdraw the degree-obstruction narrative; screen Fredkin-type octet and H gates | No text implies that interaction on 8/16 slots needs degree > 3; committed evidence for the Fredkin family (degree, bijection, equivariance, U/M/S/P/drift) |
| L5.2 | S1 | RQ6, D12, `results.md` l.32–36 | Disclose the family substitution as a post hoc deviation; run the pre-registered family | "Deviations" section in `results.md`; pre-registered family run or its absence named as the main limitation |
| L5.3 | S2 | D12 (H), `results.md` l.41, `05` l.22 | Narrow D12 to octets, or prove/exhaust the H case | D12 makes no claim on H beyond "300 samples, no power", or cites an exhaustive/structural artefact |
| L5.4 | S2 | `results.md` l.34–36, `p7_octets.py` l.7–8, 142 | Correct "exact generalisation"; optionally screen orbit-indexed multipliers | Text says "32-gate subfamily of P5 on quartets" |
| L5.5 | S2 | Prediction | Report the prediction against the outcome | `results.md` states the prediction failed for Q8_0 and H |
| L5.6 | S2 | `05` l.66–86 | Merge into one section listing screened/unscreened families | No contradictory "design decision needed" versus "only decisions remain" |
| L5.7 | S3 | D11, `results.md` l.28–30 | Add "count-preserving, even L"; optional oracle check | Hypotheses stated |
| L5.8 | S3 | D12 | Label the 224-candidate screen a sanity check | D12 evidence column reworded |
| L5.9 | S3 | Stage 0/1 controls | Per-pair assert; planted high-degree negative control | Both in the scripts and the evidence summaries |
| L5.10 | S3 | Protocol | Note P upper bound, budget meaning, rerun | Listed in deviations |
| L5.11 | S3 | Adoption path | Note rule 9 and Stage B acyclicity | Stated in `results.md` or `05` |

---

## Closure log (orchestrator response)

| Threat | Action | Evidence | Status |
| --- | --- | --- | --- |
| L5.1 | Confirmed. The "degree obstruction" text is retracted in `loop5/results.md` and `05`. The Fredkin family is screened in full: 80/80 gates admissible (degree 3), 0 of 2,912 candidates pass, min U = 6, min P = 32. Ledger D13 added | `experiments/p7_fredkin.py`, `evidence/p7-fredkin/` | closed |
| L5.2 | Deviation disclosed: the pre-registered Fredkin family was run only after the critique | `loop5/results.md` | closed |
| L5.3 | D12 restricted to octets; the 16-slot sample is stated to have no power | ledger D12 | closed |
| L5.4 | "Exact generalisation" wording replaced: the right-multiplier family is a 32-gate subfamily on quartets | `loop5/results.md` | closed |
| L5.5 | Failed prediction reported | `loop5/results.md` | closed |
| L5.6 | Stale pre-loop text in `05` replaced by the current next steps | `05-limitations-next-steps.md` | closed |
| S3 items | Recorded; the most useful next step (species-crossing gates) is listed first in `05` | — | recorded |
