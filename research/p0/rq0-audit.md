# RQ0 completeness audit — quantitative statements in README.md and docs/

- **Date:** 2026-11-30. Tree at commit `3ddef05`, Python 3.13.18.
- **Produced by an audit agent. Needs human review before any ledger change.**
- **Question:** does `p0_reproduce.py` (R1–R20) together with the tests and the other evidence cover every quantitative or checkable factual statement in README.md and docs/ about the current law (`universe24/capacity-scatter48`)?
- **Method.** I read README.md and all six docs line by line. I extracted every number, count, exact identity, conservation, reversibility or support statement about the current law or its runs. I skipped definitions, disclaimers, prescriptive text and statements about earlier laws or the literature (including the GR line-element algebra in PHYSICS.md and LOAD_DISTRIBUTION.md). Also excluded are the recently added lines that cite the ledger: README:117-125, MODEL:153-157, LOAD_DISTRIBUTION:72-76 and PHYSICS:17-18. I mapped each statement to (a) a p0 claim `R#`, (b) a unit test, (c) other evidence, or (d) none. For every (d) item, and for (b) items that a test covers only in part (`+chk`), I ran a check from the repo root (script in the appendix; total about 1 min). I also ran the 9 test modules cited below: 74 tests passed in 19 s.
- **Test key** (all in `universe24/tests/`): MC=`test_model_contract`, LC=`test_load_contract`, NP=`test_node_ports`, OC=`test_observer_contract`, BC=`test_board_contract`, CA=`test_coupling_algebra`, 2O=`test_2o_contract`, X48=`test_exact_48_channels`, SB=`test_system_bundle`, SD=`test_system_decoder`, CORE=`test_core`. `K#` = check ID in the appendix.
- **Coverage tags:** `R#` = (a) p0 claim; `T` = (b) unit test; `E` = (c) other evidence; `none` = (d) not covered before this audit.

| # | Doc:line | Statement (short) | Coverage | Checked value | Match |
|---|---|---|---|---|---|
| 1 | README:4 | 6 face ports, 48 channels, 8 per face | T NP::test_six_internal_faces_partition_all_retained_state | — | — |
| 2 | README:5-6 | adjacent nodes share one edge identity, no link memory | T NP::test_both_endpoints_share_one_edge_even_across_periodic_seam | — | — |
| 3 | README:9 | conserves total occupation | R9 | — | — |
| 4 | README:9-10 | rewinds exactly | R11 | — | — |
| 5 | README:31-32 | radius-1 seed fills all 48 slots at 7 central nodes | none | K1: core_nodes=7; 7 nodes with Q=48 | yes |
| 6 | README:32-33 | 30-slot halo; total 366 | R7, R6 | — | — |
| 7 | README:33 | halo activates the capacity gate | T MC::test_default_burst_halo_activates_capacity_feedback (r=0, L=5 only) +chk | K4 (r=1, L=7): 30 blocked quartets at u0; 98 blocked quartet-updates over u0..24; differs from free transport from u1 | yes |
| 8 | README:34 | default radius 0 total 54 | T MC::test_default_burst_halo_activates_capacity_feedback (L=5) +chk | K2 (default L=7): total 54 = 48 core + 6 halo | yes |
| 9 | README:35 | `--root 0..47` | T MC::test_input_contract_rejects_inexact_incomplete_preparations | — | — |
| 10 | README:35-36 | pulse = 1 occupied slot; vacuum = 0 | none | K3: 1, 0 | yes |
| 11 | README:37-38 | `prepare_occupation` accepts arbitrary complete Boolean fields | T MC::test_arbitrary_spatial_occupation_is_positive_conservative_and_reversible | — | — |
| 12 | README:38 | every preparation uses the same tensor | none | K3b: 1 distinct fingerprint over burst r0/r1, no-halo, pulse, vacuum | yes |
| 13 | README:48-49 | symmetric burst never fires gate; exactly free transport | R12 | (K12: all quartets even, see #77) | yes |
| 14 | README:58-60 | Rule3 update per channel | T MC::test_fixed_cubic_tensor_scalar_oracle_and_all_48_covariances; CORE | — | — |
| 15 | README:63 | `u` degree ≤ 3 | R2 | — | — |
| 16 | README:63-65 | one old snapshot; each monomial = target + ≤1 face edge | none (SB::test_reject_strict_physical_edge_violation is generic, not this tensor) | K5: 0/672 monomials violate | yes |
| 17 | README:65-66 | 48 channels → 144 integers/node | T LC::test_big_integer_size_changes_without_changing_symbolic_schedule; X48 | — | — |
| 18 | README:68 | b = 1 + occupation, Boolean | T MC::test_arbitrary_spatial_occupation_is_positive_conservative_and_reversible | — | — |
| 19 | README:69-71 | quartet 2+2; hold at 3, else cyclic exchange | R3–R5 | — | — |
| 20 | README:72 | 672-monomial tensor | R1 | — | — |
| 21 | README:72-73 | exact joint 2O channel/cube covariance | T MC::test_fixed_cubic_tensor_scalar_oracle_and_all_48_covariances; 2O | — | — |
| 22 | README:73-74 | future **and past** values: a,b ∈ {1,2}, carries 1..5 | T MC::test_arbitrary_spatial_… (forward only) +chk | K7: inverse evolution beyond seed (4 random L=3 ×12; burst L=7 ×24) stays in domain | yes |
| 23 | README:79 | 0 ≤ Q(x) ≤ 48 | T LC::test_node_accounts_flux_and_readouts_do_not_mutate_state | — | — |
| 24 | README:82 | node ΔQ = signed edge currents | R10 | — | — |
| 25 | README:83-84 | four-run causal control | R15, R16 | — | — |
| 26 | README:87 | 672 monomial evaluations /node/update | R1; LC::test_big_integer_size_… | — | — |
| 27 | README:87-88 | 1,440 factor reads and multiplications | none | K6: factor_reads=1440, integer_multiplications=1440 | yes |
| 28 | README:88 | 48 Rule3 divmods /node/update | none | K6: rule3_divmod_calls=48 | yes |
| 29 | README:88-89 | integers do not grow with traffic | T MC::test_arbitrary_spatial_… (a,b ∈ {1,2}); also E p3-scale (C21) | — | — |
| 30 | README:91-92 | finite reversible sector recurs | none | K20: follows from bijection on a finite set; no return seen within 61,656 / 65,560 (L=3) or 40,746 (L=4) updates | n/a (not numerically shown) |
| 31 | README:96 | 24-update size-7 r1 run conserves 366 | R6, R9 | — | — |
| 32 | README:96-97 | support 25, 137, 32 at u0, 5, 12 | R8 | — | — |
| 33 | README:97-98 | concentration falls then rises | E p0-reproduction/default_burst_trajectory.csv (no claim row) | K18: ΣQ² 16182 → 1160 (min at u5) → 6158 | yes |
| 34 | README:105 | sparse 13 lower / 3 higher (u8) | R13 | — | — |
| 35 | README:106 | dense 5 / 11 (u1..30) | R14 | — | — |
| 36 | README:112-114 | momentum proxy fails at blocked collision | R19 | — | — |
| 37 | README:114 | isolated carrier: one edge per update | R17 | — | — |
| 38 | README:114-115 | three-axis turning path | R18; MC::test_free_carrier_has_explicit_microscopic_turning_path | — | — |
| 39 | README:134-139 | board: 48 calibrated channels + clicks; no full_trace/Engine; checks tensor and forward-sector relation | T BC::test_frames_match_recorded_states_without_trace_or_engine_access, ::test_foreign_tensor_rejected_even_without_clicks_or_updates, ::test_invalid_raw_calibration_and_reverse_history_branch_are_rejected | — | — |
| 40 | README:142 | current tensor emits only C0 | none (SD::test_c0_and_arbitrary_precision_quotients uses a 1-channel toy tensor) | K17: r1 L=7, 24 updates: 17,073 clicks, all C0 | yes |
| 41 | README:155-158 | test inventory (oracle, inverse, bigints, 48 symmetries, 16 words, …) | T (all named tests exist; 74/74 pass) | — | — |
| 42 | README:161 | `verify --require-physics` fails | T MC::test_canonical_bundle_replay_and_physics_gate | — | — |
| 43 | MODEL:3-5 | 48 live Boolean channels; 6 faces × 8 | T NP::test_six_internal_faces_partition_all_retained_state | — | — |
| 44 | MODEL:13-14, 21 | h has order 4, reverses n_g, h² central; label h=6 | none | K8: h=6, order 4, h²=central, R_h e_x=(−1,0,0) | yes |
| 45 | MODEL:21-22 | quartets partition all channel/site positions | T MC::test_all_local_gate_words_and_complete_cubic_identity (L=3,4) | — | — |
| 46 | MODEL:22-23 | any member generates the same quartet | none | K9: 0/1296 mismatches (L=3) | yes |
| 47 | MODEL:28-31 | hold at 3; otherwise rotate; empty/full unchanged | R3–R5 | — | — |
| 48 | MODEL:32-33 | conservative permutation of 16 words; inverse rotates back | R3, R4, R5 | — | — |
| 49 | MODEL:37-38 | E_0 = w3 + w1w2(w0−w3); E⁻¹_0 = w1 + w2w3(w0−w1) (+ cyclic shifts) | none | K10: equal to `edge_gate` on 16 words, all 4 components, both directions | yes |
| 50 | MODEL:43-44 | each monomial reads one edge + target | none | K5 (as #16) | yes |
| 51 | MODEL:46-53 | J = q_L−q_R, or 0 if q_L+q_R=3, is the net transfer | none (LC::test_all_sixteen_edge_words_… checks moved amounts, not signed J) | K11: J = actual left→right transfer on 16 words | yes |
| 52 | MODEL:58 | J = a+c−b−d−ac(b+d)+bd(a+c) | none | K11: identity holds on 16 words | yes |
| 53 | MODEL:61 | endpoint reversal flips the sign of J | none | K11: holds | yes |
| 54 | MODEL:62-63 | 2\|1 blocked; 2\|0 crosses | T MC::test_all_local_gate_words_… | K11: (1,1,1,0) held; (1,0,1,0)→(0,1,0,1) | yes |
| 55 | MODEL:72-73 | T: e_x→e_y→e_z→e_x; q = T⁻¹h; labels T=4, q=5 | none | K8b: T=4, q=5, q=T⁻¹h, T maps as stated | yes |
| 56 | MODEL:79-80 | onsite turn conserves node total | R10 | — | — |
| 57 | MODEL:81-82 | F, F⁻¹ cubic with target-plus-one-face support | R2; K5 | — | — |
| 58 | MODEL:82-84 | `2O-left-regular-cube/1` covariance | T MC::test_fixed_cubic_…_all_48_covariances; 2O | — | — |
| 59 | MODEL:89 | u = 6 + 3F(b−1) + 3F⁻¹(b−1) | T MC::test_all_local_gate_words_and_complete_cubic_identity (exhaustive, target 0) | — | — |
| 60 | MODEL:92 | 672 monomials, degree ≤ 3 | R1, R2 | — | — |
| 61 | MODEL:96 | prepare b=1+z, a=1+F⁻¹(z), r ∈ 1..5 | T MC::test_arbitrary_spatial_…; MC::test_input_contract_… | — | — |
| 62 | MODEL:107 | b_next = 1+F(z); r unchanged | T MC::test_arbitrary_spatial_… | — | — |
| 63 | MODEL:107-108 | a,b ∈ {1,2}, carries > 0, forward **and inverse** | T (forward) +chk | K7 | yes |
| 64 | MODEL:109 | 48 channels, 144 integers | T X48::test_all_144_registers_preserve_scalar_dynamics_carries_and_inverse | — | — |
| 65 | MODEL:113-114 | `sector_map` independent oracle | T MC::test_arbitrary_spatial_… | — | — |
| 66 | MODEL:126 | edge gate conserves quartet occupation | R4 | — | — |
| 67 | MODEL:127-128 | Q_total conserved; ΔQ(x) = signed edge currents | R9, R10 | — | — |
| 68 | MODEL:128-129 | capacity 48 per node | T LC::test_node_accounts_flux_and_readouts_do_not_mutate_state | — | — |
| 69 | MODEL:133-134 | interaction contrast initially 0 in both histories | T MC::test_downstream_congestion_changes_node_load_not_only_channel_phase | — | — |
| 70 | MODEL:135-137 | nonzero node-load contrast after 1 update | R15 | — | — |
| 71 | MODEL:137-138 | unconditional control: zero contrast | R16 | — | — |
| 72 | MODEL:146 | sparse 13/3 | R13 | — | — |
| 73 | MODEL:147 | dense 5/11 | R14 | — | — |
| 74 | MODEL:150 | dense seeds 9200..9215 | R14 | — | — |
| 75 | MODEL:161-169 | sparse/dense protocol (rng 73613, 4 burn-in draws, [2:5]³, ΣQ² at u8; u1..30) | R13, R14 | — | — |
| 76 | MODEL:171-173 | full single-node burst: gate never fires; identical to unconditional transport | T MC::test_symmetric_burst_is_a_free_control_not_adaptive_redistribution (L=5, 15 updates); R12 (r1) | — | — |
| 77 | MODEL:172 | central-pair symmetry → only even quartet occupation | none | K12: all quartets even at every update (r0 L=5 ×15, r0 L=7 ×24, r1 no-halo L=7 ×24) | yes |
| 78 | MODEL:178-180 | default: size 7, r0, center, root 0; 48 + 6 = 54 | T MC::test_default_burst_… (54 at L=5) +chk | K2: L=7, r=0, root 0, center (3,3,3), core 1, halo 6, total 54; CLI defaults in runtime.py:51-55 agree | yes |
| 79 | MODEL:180 | r1: 7 full nodes, 30 halo, Q=366 | R6, R7 (+K1 for "7 full") | — | — |
| 80 | MODEL:181-182 | pulse 1 slot; vacuum 0 | none | K3 | yes |
| 81 | MODEL:183 | all preparations use the same tensor | none | K3b | yes |
| 82 | MODEL:188-190 | isolated: hop along n_g, turn to gT, three axes in sequence | R17; MC::test_free_carrier_has_explicit_microscopic_turning_path | — | — |
| 83 | MODEL:193 | Δx = R_g(1,1,1) after 3 updates | R18 | — | — |
| 84 | MODEL:196 | one graph edge per update | R17 | — | — |
| 85 | MODEL:196-197 | Euclidean speed over 3 updates = 1/√3 | none (derived from R18) | K13: \|R_g(1,1,1)\|/3 = 0.577350269190 for all 48 | yes |
| 86 | MODEL:198-199 | lift returns after six turns | T MC::test_free_carrier_… (label==root after 6) | (K8b: order(T)=6) | yes |
| 87 | MODEL:203-204 | P (1,3,1) → (−1,3,−1); Q stays 3 | R19, R20 | — | — |
| 88 | MODEL:214 | all coefficients divisible by 3 | T MC::test_fixed_cubic_… (coeff % 3 == 0) | — | — |
| 89 | MODEL:214-215 | constant carries; only C0 clicks | T MC::test_arbitrary_spatial_… (r constant) +chk | K17: all C0 | yes |
| 90 | PHYSICS:11 | 48 rows, 8 per face, no extra link state | T NP::test_six_internal_faces_… | — | — |
| 91 | PHYSICS:12 | exact gate; nonzero four-run contrast | R3–R5, R15 | — | — |
| 92 | PHYSICS:13 | onsite turning after edge stage | T MC::test_arbitrary_spatial_… (independent_step oracle) | — | — |
| 93 | PHYSICS:14 | positive reversible evolution for arbitrary complete Boolean occupation | T MC::test_arbitrary_spatial_… (6 random L=3 cases) + MC::test_all_local_gate_words_… (local exhaustive) +chk | K7 | yes |
| 94 | PHYSICS:15 | scalar Q and exact edge-current continuity | R9, R10 | — | — |
| 95 | PHYSICS:19 | one edge per update; repeating three-axis path | R17, R18 | — | — |
| 96 | PHYSICS:20 | momentum proxy fails at capacity collision | R19 | — | — |
| 97 | PHYSICS:40-43 | onsite turn preserves node Q; total conserved; current depends on neighbour | R9, R10, R15 | — | — |
| 98 | PHYSICS:46-48 | 13 of 16 sparse at u8; 5 of 16 dense u1..30 | R13, R14 | — | — |
| 99 | PHYSICS:49-50 | symmetric full burst never activates gate | R12 | — | — |
| 100 | PHYSICS:54 | fixed work schedule identical at every node | T LC::test_work_metric_ignores_species_names_and_channel_permutations (schedule is per tensor) | — | — |
| 101 | PHYSICS:55 | a,b ∈ {1,2}; carries 1..5 | T MC::test_arbitrary_spatial_… (+K7) | — | — |
| 102 | PHYSICS:61-64 | one face per update, turn to gT, Δ=R_g(1,1,1), hop speed 1, Euclidean 1/√3 | R17, R18 (+K13) | — | — |
| 103 | PHYSICS:75 | P constant for an isolated carrier | none | K14: constant over 6 updates, all 48 channels | yes |
| 104 | PHYSICS:76-78 | channel-0 quartet (1,1,1,0): P (1,3,1)→(−1,3,−1); Q_total 3 | R19, R20 | — | — |
| 105 | PHYSICS:78 | that collision state rewinds exactly | T LC::test_all_sixteen_edge_words_have_exact_capacity_and_current_accounting (quartet 0 at L=3) +chk | K15: inverse_step(step(s)) == s for the R19 state (L=5) | yes |
| 106 | PHYSICS:139-142 | finite sector recurs; no indefinite monotonic growth | none | K20 (as #30) | n/a |
| 107 | PHYSICS:146-148 | only C0 clicks; C1/C2 not emitted | none | K17 | yes |
| 108 | LOAD:26-27 | a,b ∈ {1,2}; carries 1..5 | T MC::test_arbitrary_spatial_… (+K7) | — | — |
| 109 | LOAD:31-33 | recoding a+K, b+K, u′=u(b′−K)+6K keeps Rule3 trajectories (shifted by K) | none | K16: b′=b+K, r′=r over 6 updates, K ∈ {7, 10⁶, 2¹⁰⁰} | yes |
| 110 | LOAD:41-47 | 2+2 quartet; cross unless 3; onsite turn; same rule everywhere | R3–R5 | — | — |
| 111 | LOAD:50-51 | Q(x) = Σ(b−1); total Q conserved | R9 | — | — |
| 112 | LOAD:51-52 | edge current q_L−q_R, or 0 when occupation is 3 | none | K11 | yes |
| 113 | LOAD:57-62 | four matched runs: initial contrast 0, nonzero at contact, free = 0 | R15, R16; MC::test_downstream_congestion_… | — | — |
| 114 | LOAD:65-68 | sparse 13/3 at u8; dense 5/11 over u1..30 | R13, R14 | — | — |
| 115 | LOAD:79-81 | full burst never fires gate; every quartet occupancy stays even | T MC::test_symmetric_burst_… +chk | K12 | yes |
| 116 | LOAD:125-131 | participation Q²/S2; N·S2/Q²; =count, 1, N; empty flagged 0; permutation/translation invariant | T LC::test_concentration_distinguishes_spreading_from_translation_or_loss, ::test_ratios_remain_exact_for_unbounded_integers_and_empty_load | — | — |
| 117 | LOAD:203-205 | held = blocked (3) + saturated (4), reported separately | T LC::test_all_sixteen_edge_words_… | — | — |
| 118 | OBS:164-165 | 6 FacePorts × 8 labels, +x,−x,+y,−y,+z,−z | T NP::test_six_internal_faces_…, ::test_channel_partition_is_covariant_under_every_cube_action | — | — |
| 119 | OBS:165-166 | a port and its opposing port share one EdgeRef | T NP::test_both_endpoints_share_one_edge_… | — | — |
| 120 | OBS:172-173 | 48 rows b=1+z; capacity 48/node | T LC::test_node_accounts_… | — | — |
| 121 | OBS:173-177 | hold at 3 / rotate; onsite turn; one fixed cubic polynomial | R1–R5 | — | — |
| 122 | OBS:180-187 | held = blocked + saturated, reported separately; moving = open quartets | T LC::test_all_sixteen_edge_words_… | — | — |
| 123 | OBS:188 | signed edge currents give exact node continuity | R10; LC::test_continuity_audit_exposes_an_unjustified_changed_occupation | — | — |
| 124 | OBS:202-205 | reconstruction: next = quotient−old; quiet needs equality; reject impossible | T OC::test_click_file_recovers_calibrated_channel_and_quiet_intervals, ::test_calibration_bounds_exact_inputs_and_positive_history_enforced, ::test_missing_nonquiet_channel_record_is_not_invented_as_silence | — | — |
| 125 | OBS:209-210 | bigints as decimal strings; digit limit unchanged | T OC::test_unbounded_integer_observations_do_not_change_global_digit_limits | — | — |
| 126 | OBS:216-218 | detects malformed, duplicate, mixed-provenance, out-of-order | T OC::test_malformed_json_fields_and_sign_are_rejected, ::test_mixed_run_and_duplicate_records_are_rejected, ::test_reordered_events_are_rejected | — | — |
| 127 | OBS:219-220 | cross-run comparison drops only run/event identity | T OC::test_cross_run_projection_excludes_only_provenance | — | — |
| 128 | OBS:222-223 | (r_next−r) mod 6 = 2(u mod 3); C0/C1/C2 ↔ 0/2/4 | none | K21: 10⁵ random (u,r) satisfy identity; K16b: u mod 3 = {0} on prepared runs | yes |
| 129 | OBS:224-226 | coefficients ×3 → constant carries → only C0 | T MC::test_fixed_cubic_… +chk | K17 | yes |
| 130 | OBS:226-227 | fixed triple emits nothing; nonquiet triple has positive quotient | T SD::test_nonzero_quotient_unchanged_triple_is_not_click (generic) +chk | K17: all 17,073 quotients > 0 | yes |
| 131 | OBS:237-239 | board checks tensor, a,b ∈ {1,2}, carries 1..5, a=1+F⁻¹(b−1) | T BC::test_invalid_raw_calibration_and_reverse_history_branch_are_rejected, ::test_foreign_tensor_rejected_even_without_clicks_or_updates | — | — |
| 132 | OBS:240-243 | board: no trace, no Engine; provenance and checksum checked | T BC::test_frames_match_…, ::test_report_identity_and_click_corruption_are_rejected | — | — |
| 133 | OBS:247-249 | HTML has precomputed frames only; no browser evolution | T BC::test_standalone_html_contains_only_recorded_frames_and_no_external_fetch | — | — |
| 134 | ONE:9 | Rule3 for every channel | T MC::test_fixed_cubic_… (scalar oracle); CORE | — | — |
| 135 | ONE:10-12 | 48 channels × (a,b,r) = 144 integers | T X48::test_all_144_registers_…, ::test_saved_run_retains_and_replays_all_144_registers_per_node | — | — |
| 136 | ONE:13-15 | integer coeffs, degree ≤3, target + ≤1 face edge, no diagonals | R2 (+K5) | — | — |
| 137 | ONE:16 | schema-3 bundles obey `2O-left-regular-cube/1` | T 2O::test_no_role_or_omitted_declaration_can_bypass_symmetry, ::test_rehashed_asymmetric_research_cannot_bypass_load | — | — |
| 138 | ONE:16-18 | no old-a reads | T MC::test_all_local_gate_words_… (target-0 terms only) +chk | K5: factor banks = {b} for all 672 | yes |
| 139 | ONE:19-20 | hashes bind; corruption rejected; certificate recomputed | T SB::test_reject_tamper_missing_file_and_manifest_changes; 2O::test_candidate_certificate_survives_saved_run_and_replay | — | — |
| 140 | ONE:22 | raw arithmetic: arbitrary signed integers | T MC::test_arbitrary_bigint_state_rewinds_exactly | — | — |
| 141 | ONE:25-26 | fixed op count does not bound bit growth | T LC::test_big_integer_size_… | — | — |
| 142 | ONE:30-31 | edge ref identifies the same adjacency from either endpoint | T NP::test_both_endpoints_share_one_edge_… | — | — |
| 143 | ONE:36 | 672-term cubic tensor | R1, R2 | — | — |
| 144 | ONE:39-41 | 0 ≤ Q ≤ 48; total conserved; ΔQ = signed currents | R9, R10 | — | — |
| 145 | ONE:57-58 | constant carries → only C0 | none | K17 | yes |
| 146 | ONE:65 | `verify --require-physics` fails | T MC::test_canonical_bundle_replay_and_physics_gate | — | — |
| 147 | CA:78-81 | 48 labels = 2O; 24 rotations × 2 lifts; kernel {±1} | T CA::test_double_cover_of_proper_cube_rotations | — | — |
| 148 | CA:86-96 | q_v table; P_d not one fixed multiplier (q_v depends on g) | none (table is the implementation itself) | K19: 5 distinct g⁻¹P_d(g) per direction (= 5 distinct q_v in table) | yes |
| 149 | CA:111 | P_−d = P_d⁻¹, reciprocal weights | T CA::test_ports_and_body_signs_are_covariant_and_reciprocal | — | — |
| 150 | CA:112 | P_(R_k d)(kg) = k P_d(g); weight covariance | T CA::test_ports_and_body_signs_… | — | — |
| 151 | CA:112 | each port: order 8, fixes 16 labels | T CA::test_generated_group_is_not_2o_regular_action, ::test_ports_and_body_signs_… | — | — |
| 152 | CA:113 | generated subgroup of S_48 has order 196608 | T CA::test_generated_group_is_not_2o_regular_action | — | — |
| 153 | CA:114-115 | (+,−,+): 16 negative weights/direction; signed group 196608 on 96 labels | T CA::test_ports_and_body_signs_…, ::test_generated_group_… | — | — |
| 154 | CA:130 | A_k A_h = A_kh | T 2O::test_left_action_composition_for_every_group_pair | — | — |
| 155 | CA:131-133 | −1 swaps g/−g without negation; both sign choices satisfy contract | T 2O::test_action_matches_independent_scatter_and_preserves_center_lifts, ::test_full_rule3_and_inverse_commute_for_both_signs_and_nonlinear_law | — | — |
| 156 | CA:141-143 | identities tested on complete states, all remainders, bigints, sizes, nonlinear law | T 2O::test_full_rule3_and_inverse_commute_… | — | — |
| 157 | CA:165-172 | all models checked; null/other action fails; schema 3 needs 48; `model_contract` passed | T 2O::test_null_or_unknown_contract_fails, ::test_forged_research_is_rejected_before_any_output, ::test_candidate_certificate_…; X48::test_every_incomplete_allocation_and_49_are_rejected | — | — |
| 158 | CA:177-179 | (r_next−r) mod 6 = 2(u mod 3); u mod 3 = 0,1,2 ↔ C0,C1,C2 | none | K21 | yes |
| 159 | CA:180-181 | click needs nonzero quotient and changed triple | T SD::test_zero_quotient_changed_triple_is_not_click, ::test_nonzero_quotient_unchanged_triple_is_not_click | — | — |

## Summary

159 statements. Coverage by first-listed source: **(a) R#: 53**, **(b) unit test: 76** (12 of them only partly, now completed by a check, marked `+chk`), **(c) other evidence: 1**, **(d) none: 29**. All 29 (d) items and all 12 `+chk` items were checked. **Mismatches: 0.** 27 (d) items match. 2 cannot be checked numerically (#30, #106: recurrence of the finite reversible sector). It is a logical consequence of bijectivity on a finite set, but no return was seen within about 6×10⁴ updates at L=3 or 4.

Notes for the reviewer:
- The ledger's "20/20 quantitative claims" (RQ0) is correct for the 20 claims it lists, but it is not a complete list. The 29 (d) statements were not covered before this audit. The p0 claim set could take the highest-value ones: #12/#81 (one tensor for all preparations), #16/#50 (edge support), #27/#28 (1,440 / 48 schedule), #40/#107/#145 (C0-only clicks), #22/#63 (inverse positivity beyond the seed), #33 (concentration falls then rises), #49/#52 (gate and current formulas), #103 (P constant for an isolated carrier).
- p0 R2 cites "AGENTS.md rule 4". The same degree-≤3 claim appears in README:63, MODEL:92 and ONE_SYSTEM:13-14.
- COUPLING_ALGEBRA rows 147–153 describe the reference routing `algebra/coupling.py`, not the capacity-scatter48 tensor. Rows 154–159 (symmetry contract and click arithmetic) do apply to the current law.

## Appendix: checks (K1–K21)

Run from the repo root as `python <script>`, about 60 s. K20 was extended separately: random L=3 seeds 3 and 5, and L=4 seed 7, for 35 s each. K21 is a 10⁵-sample random test of `divmod(2u+r,6)`: `(r_next−r) % 6 == 2*(u % 3)`, which holds.

```
K1  (7, 7, 30, 366)            K2  (7, 0, 0, [3,3,3], 1, 6, 54)     K3  (1, 0)   K3b 1
K4  (30, 98, 1)                K5  (0, ['b'], True, True)           K6  (672, 1440, 1440, 48)
K7  True                       K8  (6, 4, True, (-1,0,0))           K8b (4, 5, True, 6, [ey, ez, ex])
K9  0                          K10 (True, True)                     K11 (True, True, True, True, (0,1,0,1))
K12 all True                   K13 {0.57735026919}                  K14 True     K15 True
K16 True, u mod 3 = {0}        K17 ({'C0': 17073}, True, 17073)     K18 (16182, 1160, 6158, argmin 5)
K19 [5]*6                      K20 none within 61,656 / 65,560 (L=3), 40,746 (L=4)
```

<details><summary>Check script</summary>

```python
import sys, time, itertools, math, csv
sys.path.insert(0, '.')
sys.path.insert(0, 'research/experiments')
import numpy as np
from universe24.model import (coupling_tensor, make_model_bundle, prepare_occupation, edge_gate,
                              edge_quartets, EDGE_ROOT, TURN, ONSITE, FRAMES, TAB, G, EDGE_POWERS)
from universe24.load import integer_work_profile, face_load_profile
from universe24.core import Engine
from universe24.algebra.group_2o import rotate
from universe24.algebra.coupling import Coupling
from universe24.system.decoder import make_transition, decode_transition
from collections import Counter
import common as c

def rec(k, v): print(k, '=>', v, flush=True)
T = coupling_tensor(); E = Engine(T)
DIRS = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]

b1 = make_model_bundle(L=7, pattern='burst', radius=1)                       # K1
q1 = c.node_load(c.occupation(b1.seed)); p = b1.model['preparation']
rec('K1', (p['core_nodes'], int((q1 == 48).sum()), p['halo_occupation'], int(q1.sum())))
b0 = make_model_bundle(); p0 = b0.model['preparation']                        # K2
rec('K2', (b0.seed.L, p0['radius'], p0['root'], p0['center'], p0['core_nodes'], p0['halo_occupation'], p0['total_occupation']))
pulse = make_model_bundle(pattern='pulse'); vac = make_model_bundle(pattern='vacuum'); nh = make_model_bundle(radius=1, halo=False)
rec('K3', (int(c.occupation(pulse.seed).sum()), int(c.occupation(vac.seed).sum())))
rec('K3b', len({bb.tensor.fingerprint for bb in (b1, b0, pulse, vac, nh)}))
st = b1.seed; ctrl = c.occupation(st); first = None; blocked = [face_load_profile(st.b, 7)['blocked_quartets']]  # K4
for t in range(1, 25):
    st = E.step(st); ctrl = c.free_step(ctrl, 7); blocked.append(face_load_profile(st.b, 7)['blocked_quartets'])
    if first is None and not np.array_equal(c.occupation(st), ctrl): first = t
rec('K4', (blocked[0], sum(blocked), first))
bad = 0; fields = set()                                                       # K5
for term in T.monomials:
    offs = {f.offset for f in term.factors} - {(0,0,0)}
    bad += len(offs) > 1 or any(o not in DIRS for o in offs); fields |= {f.field for f in term.factors}
rec('K5', (bad, sorted(fields), all(float(t.coeff).is_integer() for t in T.monomials), all(t.coeff % 3 == 0 for t in T.monomials)))
s = integer_work_profile(b0.seed, T)['canonical_scalar_schedule_per_node']   # K6
rec('K6', (s['monomial_evaluations'], s['factor_reads'], s['integer_multiplications'], s['rule3_divmod_calls']))
rng = np.random.default_rng(1); ok = True                                     # K7
for case in range(4):
    init = prepare_occupation(L=3, occupation=rng.integers(0, 2, (48, 27)), carry=rng.integers(1, 6, (48, 27))); st = init
    for _ in range(12):
        st = E.inverse_step(st); ok &= all(int(v) in (1, 2) for b in (st.a, st.b) for v in b.flat) and np.array_equal(st.r, init.r)
st = b1.seed
for _ in range(24):
    st = E.inverse_step(st); ok &= all(int(v) in (1, 2) for b in (st.a, st.b) for v in b.flat) and all(1 <= int(v) <= 5 for v in st.r.flat)
rec('K7', bool(ok))
def ordr(g):                                                                  # K8
    ident = next(i for i in range(48) if all(TAB[i][h] == h for h in range(48))); n, x = 1, g
    while x != ident: x = TAB[x][g]; n += 1
    return n
rec('K8', (EDGE_ROOT, ordr(EDGE_ROOT), G.power(EDGE_ROOT, 2) == G.central, FRAMES[EDGE_ROOT]))
rec('K8b', (TURN, ONSITE, ONSITE == TAB[G.inverses[TURN]][EDGE_ROOT], ordr(TURN), [rotate(G.rotations[TURN], v) for v in ((1,0,0),(0,1,0),(0,0,1))]))
L = 3; qs = edge_quartets(L); member = {m: i for i, qq in enumerate(qs) for m in qq}; bad = 0   # K9
for (g, at) in member:
    xyz = np.unravel_index(at, (L,)*3); nb = int(np.ravel_multi_index(tuple((xyz[i] + FRAMES[g][i]) % L for i in range(3)), (L,)*3))
    bad += {(TAB[g][p], at if j % 2 == 0 else nb) for j, p in enumerate(EDGE_POWERS)} != set(qs[member[(g, at)]])
rec('K9', bad)
words = list(itertools.product((0, 1), repeat=4)); f_ok = i_ok = True        # K10
for w in words:
    e, ei = edge_gate(w), edge_gate(w, inverse=True)
    for i in range(4):
        w0, w1, w2, w3 = (w[(i + k) % 4] for k in range(4))
        f_ok &= e[i] == w3 + w1*w2*(w0 - w3); i_ok &= ei[i] == w1 + w2*w3*(w0 - w1)
rec('K10', (bool(f_ok), bool(i_ok)))
a1 = a2 = a3 = True                                                           # K11
for w in words:
    a, b, cc, d = w; qL, qR = a + cc, b + d; J = 0 if qL + qR == 3 else qL - qR; e = edge_gate(w)
    a1 &= J == a + cc - b - d - a*cc*(b + d) + b*d*(a + cc); a2 &= J == qL - (e[0] + e[2]); a3 &= (0 if qL + qR == 3 else qR - qL) == -J
rec('K11', (bool(a1), bool(a2), bool(a3), edge_gate((1,1,1,0)) == (1,1,1,0), tuple(edge_gate((1,0,1,0)))))
def even(st, L):                                                              # K12
    z = c.occupation(st); return all(sum(int(z[g, x]) for g, x in qq) % 2 == 0 for qq in edge_quartets(L))
res = []
for L, n, seed in ((5, 15, make_model_bundle(L=5, halo=False).seed), (7, 24, make_model_bundle(L=7, halo=False).seed), (7, 24, nh.seed)):
    st = seed; ev = even(st, L)
    for _ in range(n): st = E.step(st); ev &= even(st, L)
    res.append(bool(ev))
rec('K12', res)
vec = c.carrier_vectors(); rec('K13', {round(float(np.linalg.norm(v)) / 3, 12) for v in vec})
pc = True                                                                     # K14
for g in range(48):
    bits = np.zeros((48, 343), dtype=np.int64); bits[g, 171] = 1; st = c.prepare(bits, 7); P0 = c.momentum_proxy(bits)
    for _ in range(6): st = E.step(st); pc &= c.momentum_proxy(c.occupation(st)) == P0
rec('K14', bool(pc))
Lm = 5; site = np.ravel_multi_index((2,2,2), (Lm,)*3); n = FRAMES[0]           # K15
nb = np.ravel_multi_index(tuple((2 + n[k]) % Lm for k in range(3)), (Lm,)*3); bits = np.zeros((48, Lm**3), dtype=np.int64)
for j, (pp, w) in enumerate(zip(EDGE_POWERS, (1,1,1,0))): bits[TAB[0][pp], site if j % 2 == 0 else nb] = w
s0 = c.prepare(bits, Lm); rec('K15', bool(E.inverse_step(E.step(s0)).same_as(s0)))
def u_from(bf, af):                                                           # K16: recover u from Rule3
    ell = np.asarray(af.b, dtype=object) + np.asarray(bf.a, dtype=object)
    return (6*ell + np.asarray(af.r, dtype=object) - np.asarray(bf.r, dtype=object)) // 2
ok = True; um = set(); init = prepare_occupation(L=3, occupation=np.random.default_rng(2).integers(0, 2, (48, 27)))
for K in (7, 10**6, 1 << 100):
    st = init; A = np.asarray(init.a, dtype=object) + K; B = np.asarray(init.b, dtype=object) + K; R = np.asarray(init.r, dtype=object)
    for _ in range(6):
        nx = E.step(st); u = u_from(st, nx); um |= {int(v) % 3 for v in u.flat}
        tmp = 2*(u + 6*K) + R; A, B, R = B, tmp // 6 - A, tmp % 6
        ok &= all(int(x) == int(y) + K for x, y in zip(B.flat, np.asarray(nx.b, dtype=object).flat))
        ok &= all(int(x) == int(y) for x, y in zip(R.flat, np.asarray(nx.r, dtype=object).flat)); st = nx
rec('K16', (bool(ok), sorted(um)))
kinds = Counter(); qpos = True; st = b1.seed                                  # K17
for t in range(24):
    nx = E.step(st)
    for e in decode_transition(make_transition(T, st, nx, run_id='audit', step=t + 1), T, run_id='audit'):
        kinds[e['kind']] += 1; qpos &= e['quotient'] > 0
    st = nx
rec('K17', (dict(kinds), bool(qpos)))
rows = list(csv.DictReader(open('research/evidence/p0-reproduction/default_burst_trajectory.csv')))   # K18
s2 = {int(r['update']): int(r['sum_q_squared']) for r in rows}; rec('K18', (s2[0], s2[5], s2[12], min(s2, key=s2.get)))
cp = Coupling(); rec('K19', [len({TAB[G.inverses[g]][cp.ports[d][g]] for g in range(48)}) for d in range(6)])
init = prepare_occupation(L=3, occupation=np.random.default_rng(3).integers(0, 2, (48, 27))); st = init; per = None   # K20
for t in range(1, 3001):
    st = E.step(st)
    if st.same_as(init): per = t; break
rec('K20', (per, t))
```
</details>
