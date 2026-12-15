# INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01

Interim XM8 preservation ledger established under §6 of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 (recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md`).

Date: 2026-12-14. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

## Ledger authority and status semantics

- The consolidated XM8 re-freeze is **DEFERRED UNTIL WS-3 COMPLETION** (disposition §5.1). The six-entry
  preservation act (AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01) **REMAINS SUSPENDED**.
- Deferral is **not a waiver** (disposition §5.3): lockdown tests remain active, the manifest remains unmodified,
  and every digest mismatch below is classified **AUTHORISED, PENDING CONSOLIDATED RE-FREEZE** only because an
  existing Authority instrument explicitly permits the underlying modification (§6.1).
- A mismatch without a row in this ledger is **unexplained drift** and a blocking integrity failure (§6.2):
  the Executor stops and returns to the Authority.
- This ledger is an evidence label, not a new canonical XM8 state.

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (pre-edit, unchanged): `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`
- Membership: **397 entries** (unchanged; verified this session)
- The manifest SHALL NOT be modified during WS-3. The new file
  `tests/golden/errors/scena_validation_error.chord` is **NOT a manifest member** and will require
  membership **397 → 398** at the consolidated post-WS-3 re-freeze.

## Interim drift population (9 rows)

Every row: Status = **AUTHORISED, PENDING CONSOLIDATED RE-FREEZE**.
Current digests independently recomputed via `shasum -a 256` on 2026-12-14 and cross-checked against the
XM8 lockdown run of this session (direction verified: `actual != manifest`).

### Row 1 — `chorais/runtime/runtime_loop.py`

| Field | Value |
|---|---|
| File | `chorais/runtime/runtime_loop.py` |
| Frozen baseline | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` |
| Current digest | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) + C-7a corrective commission; C-7a D9 digest supersedes the earlier aggregate-strategy digest (C-7a closure disposition §7) |
| Change | Empty-scope aggregate refusal (`runtime.join.aggregate_without_participants`) and NAMED-aggregate REJECTED-LOUD correction |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D1–D16; C-7a D1–D11 (15/15 C7A tests, 123 targeted, 10,262 unit); six-entry act §2 population A1 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 2 — `chord/ir/builder.py`

| Field | Value |
|---|---|
| File | `chord/ir/builder.py` |
| Frozen baseline | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` |
| Current digest | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) |
| Change | Aggregate-strategy IR carriage (`StageIR.parallel_strategy`) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D3–D6, D9, D14/D15; six-entry act §2 population A2 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 3 — `chord/parser/ast.py`

| Field | Value |
|---|---|
| File | `chord/parser/ast.py` |
| Frozen baseline | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` |
| Current digest | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) |
| Change | 13-line additive AST diff (aggregate qualifier strategy carriage) via canonical rebuild |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D5 (parser regeneration and AST preservation report); six-entry act §2 population A3 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 4 — `chord/parser/generated/ChordParser.py`

| Field | Value |
|---|---|
| File | `chord/parser/generated/ChordParser.py` |
| Frozen baseline | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` |
| Current digest | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) |
| Change | Generated parser from canonical `scripts/rebuild_chord_parser.sh` (`scenaAggregateQualifier` extension only) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D3–D5; six-entry act §2 population A4 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 5 — `tests/fixtures/mvp/golden_artifact_fingerprints.json`

| Field | Value |
|---|---|
| File | `tests/fixtures/mvp/golden_artifact_fingerprints.json` |
| Frozen baseline | `b87107dc707aa2b0e8fe41984bbeed68de10c391692cf153294c47d87484a417` |
| Current digest | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` |
| Origin | Earlier authorised fingerprint-producing changes (ECOS-F-8; WS-4 fingerprint re-pin) plus the three-value re-pin authorised by this disposition §4 (D5: RE-PIN JUSTIFIED) |
| Change | Exactly three stale fingerprint values corrected (admission_conformance_report, admission_replay_log, runtime_result); surgical 3-line edit, JSON schema preserved, original fingerprint evidence and attribution preserved |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Blocker-evidence commission D4/D5; recomputed values from `_project_artifacts()` matched D4 observation records exactly; this session's targeted golden-fingerprint tests pass |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 6 — `tests/golden/errors/ir_error.chord`

| Field | Value |
|---|---|
| File | `tests/golden/errors/ir_error.chord` |
| Frozen baseline | `15f1e03b6f347a0bfbbd259a7bbca3bca9a9e467ce6a4aab96cde117e6b3605e` |
| Current digest | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` |
| Origin | Fixture-corpus corrective commission (D-REQ-1 population B1) |
| Change | Authorised golden-fixture re-authoring |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Fixture-limitations commission records; six-entry act §2 population B1 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 7 — `tests/golden/errors/ir_error.json`

| Field | Value |
|---|---|
| File | `tests/golden/errors/ir_error.json` |
| Frozen baseline | `62ba34b33ebeaf5e667ea26abf95b23331fef491c6cc0bfb559bc65b2b4c4314` |
| Current digest | `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42` |
| Origin | This disposition §3 C1 (Option C additive split) |
| Change | IR-error companion re-baseline: regenerated from the live exception (`ChordIRError`, "Duplicate scena stage name: transition"), `json.dumps(indent=2, sort_keys=True)` + trailing newline |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Blocker-evidence commission D1–D3 (Option C); this session's targeted golden tests pass |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 8 — `tests/golden/errors/validation_error.chord`

| Field | Value |
|---|---|
| File | `tests/golden/errors/validation_error.chord` |
| Frozen baseline | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` |
| Current digest | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` |
| Origin | Fixture-corpus corrective commission (D-REQ-1 population B2) |
| Change | Authorised golden-fixture re-authoring |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Fixture-limitations commission records; six-entry act §2 population B2 |
| Destination | Consolidated post-WS-3 re-freeze |

Note: the frozen baseline (`ac96e0bf…`) is byte-identical to the new C3 fixture
`tests/golden/errors/scena_validation_error.chord`, confirming the manifest still pins the
original reserved-name fixture bytes under the `validation_error.chord` path while the
re-authored file drifts.

### Row 9 — `tests/golden/errors/validation_error.json`

| Field | Value |
|---|---|
| File | `tests/golden/errors/validation_error.json` |
| Frozen baseline | `7b38ca108c0e1632957f62d32d509f47a077e8aa0ff8b565a339ef0f3f342735` |
| Current digest | `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386` |
| Origin | This disposition §3 C2 (Option C additive split) |
| Change | Validation-error companion re-baseline: regenerated from the live exception (`ChordIRError`, missing-assembly reference), `json.dumps(indent=2, sort_keys=True)` + trailing newline |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Blocker-evidence commission D1–D3 (Option C); this session's targeted golden tests pass |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 10 — `chorais/runtime/stage_executor.py`

| Field | Value |
|---|---|
| File | `chorais/runtime/stage_executor.py` |
| Frozen baseline | `ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174` |
| Current digest | `cb76021829f8708dcc2d510331e36307232116360bdf4cd4a5e7d4cc1c2aa180` (recomputed 2026-12-14, WS3-A implementation gate 1) |
| Origin | WS3-A implementation commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-BINDING-REALISATION-01 (formally issued, `20526feb`); interim ledger row appended BEFORE modification per issue disposition §4 |
| Change | Canonical WS3-A reference resolution: loud unresolved-reference diagnostics (`binding.reference.*` policy codes via `__binding_error__`), five-root qualified resolution (`inputs.`/`stages.`/`error.`; `joins.`/`memory.` vocabulary-only), B-G-1 reserved-key protection, MVP-GOV1-01 binding-root governance admission, binding provenance events |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-A commission §4.2–4.5, §6–8; WS3-A issue disposition §2–4; D1 opening record (accepted); design ratification AD-1/AD-2/AD-12 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 11 — `chorais/runtime/runtime_classes.py`

| Field | Value |
|---|---|
| File | `chorais/runtime/runtime_classes.py` |
| Frozen baseline | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` |
| Current digest | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` (recomputed 2026-12-14, WS3-A implementation gate 1) |
| Origin | WS3-A implementation commission (same origin as Row 10); ledger row appended BEFORE modification |
| Change | Additive trace-event kinds `binding_resolved` and `binding_refused` appended to BOTH the `RuntimeTraceEventKind` Literal tuple and `RUNTIME_TRACE_EVENT_KINDS` (binding provenance, D6) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-A commission §4.5; design ratification AD-1/AD-12; WS3-A issue disposition §4 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 12 — `chord/bootstrap/run_chord.py`

| Field | Value |
|---|---|
| File | `chord/bootstrap/run_chord.py` |
| Frozen baseline | `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` |
| Current digest | `a13d3e7e95f3079e7491388418b84277da3055ea4fc58330aa9a96ef29b22e4f` (recomputed 2026-12-14, WS3-A implementation gate 1) |
| Origin | WS3-A implementation commission (same origin as Row 10); ledger row appended BEFORE modification |
| Change | Hosted-input carriage (AD-16): inject `query` into scena_metadata via `dataclasses.replace` when supplied and not authored (no silent override); additive propagation of author `binding_root_permissions` governance key into `governance_metadata` |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-A commission §4.1/§AD-16; design ratification AD-16; `test_query_propagation_x10.py` acceptance preserved (kwarg accepted-without-raise; carriage additive) |
| Destination | Consolidated post-WS-3 re-freeze |

## Changed but unpinned surfaces (no lockdown impact, recorded for traceability)

WS3-A planned unpinned modifications (rows to be populated with resulting digests at gate time):

| File | Pre-edit digest | Origin | Planned change |
|---|---|---|---|
| `chorais/runtime/hydration.py` | `58afd86ba32b70dc3c920b677519d55694c49c0df33adfd51e4dc008c3154898` | WS3-A commission §4.3 | Serialisation rendering mirrored from `chorais/scena/ast.py::_render_interpolation_part` (canonical `${path[:format]}` marker form); NO resolution at hydration time. EDITED 2026-12-14; resulting digest `b0a5397f1e7df3e0ea439bd155e455325f48201bc5ddeb51fd97097310b6f661`; mirror equality with ast.py renderer verified by direct comparison |
| `chord/bootstrap/assembly_lowering.py` | `b5861378cf04c017ab7b588c5763aaee12a4938180edf06f9dbaf68fe9d903ed` | WS3-A commission §4.1 | Binding-producer population within v1 lowering limits; literal-prompt refusal intact |
| `tests/unit/test_ws3a_binding_realisation.py` | (new) | WS3-A commission §6, §8 | C8A-01..10 + GOV1-01..10 acceptance tests |
| `tests/unit/test_ws3a_system_probe_sp_a.py` | (new) | WS3-A commission §7 | SP-A1..A4 end-to-end System Probe evidence |
| `tests/golden/...` + new `.chord` fixtures | (new/additive) | WS3-A commission §9; extended by WS3-A acceptance disposition §4 (RC-WS3A-5) | Authoring examples; sanity count grows by recorded amount. EDITED/ADDED 2026-12-14: 8 fixtures added under `tests/fixtures/runtime/ws3a/` (fa01_inputs_reference, fa02_stage_output_reference, fa03_probe_authored_input, fa04_chained_execution, fa05_typed_reference, fa06_literal_preservation, fa07_governance_metadata, fa08_error_reference — each `.chord`); all additive/unpinned; chord-sanity 106 → **114/114** |
| `tests/unit/test_ws3a_fixture_corpus_fa.py` | (new) | WS3-A acceptance disposition §4.4 | FA-AC-01..08 + fixture-linked runtime resolution tests (FA-01..FA-08); 14 tests, all passing; additive/unpinned |
| `chorais/runtime/runtime_trace_schema.json` | `1d396f177ff532a782f9da3dd963deb170dacac67e78ecfab02f41ce96319244` | WS3-A commission §4.5 (companion of authorised Row 11) | Additive: `binding_resolved` + `binding_refused` inserted before `policy_violation` in `event_kind` enum, matching `RUNTIME_TRACE_EVENT_KINDS` order. EDITED 2026-12-14; resulting digest `c5ffab48c246b89d5e68b45ca4c0d2146d7093b786f0b2c5ff77bde0d5c6a701`; corrected `runtime.determinism.schema_drift` (42 vs 40) in 3 full-suite tests |
| `docs/spec/runtime/runtime_trace_schema.json` | `1d396f177ff532a782f9da3dd963deb170dacac67e78ecfab02f41ce96319244` | Mirror of the above (validator-preferred location) | Identical additive edit kept byte-identical to the package schema; `determinism_contract.py` prefers this path when present. EDITED 2026-12-14; resulting digest `c5ffab48c246b89d5e68b45ca4c0d2146d7093b786f0b2c5ff77bde0d5c6a701` |

| File | Current digest | Origin | Change |
|---|---|---|---|
| `tests/golden/errors/scena_validation_error.chord` | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` | This disposition §3 C3 | New fixture, byte-identical to the historically verified reserved-name fixture (`git show 187dcde0:tests/golden/errors/validation_error.chord`); unmarked → sanity-positive. NOT in manifest — membership 397→398 required at consolidation |
| `tests/mvp/test_xm7_full_system_validation.py` | `01f0c909528486869117cdbf7d886b999dc15ec7d4048fd877e35bd94decee91` | This disposition §3 C4 | Dark-pipeline cases repointed: `("scena_validation_error.chord", ChordScenaValidationError)` + `("validation_error.chord", ChordIRError)` |
| `tests/test_golden_errors.py` | `5c07dc27aa26f4647639a6df9000ea71a9c5d260d67b2768a1de30487c98611d` | Golden-test alignment (D3-analysis correction) | `test_validation_error_matches_golden` `assertRaises` corrected `ChordScenaValidationError` → `ChordIRError`. **D3's C5 claim that the companion JSON drove this assertion was WRONG** — the assertion is code-level; the edit was necessary and is disclosed in the transition-readiness report |
| `chord/test_runner/cli.py` | `e7578527a8de6b0491871cb9faa99090ed68a13582b88302ab3d3232f9beadbf` | WS3-D D5 (commission §9; addendum WS3-D-OUTPUT-01) | D5 scena-outputs injection made tolerant of pipeline-presented scena-shaped stubs lacking `.metadata` (`getattr(canonical_scena, "metadata", None)` read; AL3WP3 stubs `build_scena` → dict). No behavioural change on canonical scena objects. EDITED 2026-12-15; unpinned — verified no lockdown impact |

## Validation posture at ledger establishment (2026-12-14)

- XM8 lockdown (`pytest tests/mvp/test_xm8_lockdown.py -q`): **9 failed, 3 passed, 394 subtests passed** —
  all 9 failing subtests reconcile one-to-one with Rows 1–9 above (exact path-and-digest reconciliation,
  not count-based). Zero unexplained failures.
- Chord sanity: `scripts/chord-sanity-all` all green; canonical invocation **106/106** (105 prior + new
  unmarked C3 fixture), repeat-stable across both invocations.
- Full unit regression (`pytest tests/unit -q`): **10,262 passed, 12 skipped, 0 failed** (accepted baseline).
- Targeted: golden + dark-pipeline + fingerprint tests **8 passed**; C-7a / aggregate-strategy / WS-4
  conformance family **123 passed**.

## §6.3 gate record — WS3-A implementation gate 1 (2026-12-14)

Executed per the §6.3 checklist after the first WS3-A implementation tranche
(stage_executor WS3-A resolution block, runtime_classes trace kinds, run_chord
hosted-input carriage + governance propagation, hydration serialisation mirror,
additive C8A/GOV1 and SP-A test files):

1. XM8 lockdown: `pytest tests/mvp/test_xm8_lockdown.py -q` → **12 failed, 3 passed,
   391 subtests passed**.
2. Digests recomputed via `shasum -a 256` and recorded in Rows 10–12 above
   (and hydration unpinned entry).
3. Exact path-and-digest reconciliation: all 12 failing subtests map one-to-one
   to Rows 1–12 (runtime_loop, ir/builder, parser/ast, generated parser,
   golden_artifact_fingerprints, ir_error.chord/.json, validation_error.chord/.json,
   stage_executor, runtime_classes, run_chord). `hydration.py` and
   `assembly_lowering.py` are unpinned and correctly produce NO lockdown failure.
4. Zero unexplained failures. Zero manifest changes.
5. Current drift population: 12 authorised pinned surfaces (Rows 1–12) + unpinned
   WS3-A surfaces recorded above.
6. Manifest digest verified unchanged: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.

## §6.3 gate record — WS3-A implementation gate 2 (final, 2026-12-14)

Executed per the §6.3 checklist after the complete WS3-A implementation
(all code edits plus the additive trace-schema companion of Row 11):

1. XM8 lockdown: `pytest tests/mvp/test_xm8_lockdown.py -q` → **12 failed, 3 passed,
   391 subtests passed** — identical population to gate 1.
2. Exact path-and-digest reconciliation: all 12 failing subtests map one-to-one to
   Rows 1–12. Neither `runtime_trace_schema.json` copy is pinned — both correctly
   produce NO lockdown failure, confirming the schema edit is drift-free.
3. Full unit regression: `pytest tests/unit -q` → **10,293 passed, 12 skipped,
   301 subtests passed, 0 failed**. The 3 gate-1 failures
   (`test_runtime_data_model_x5400.test_trace_schema_enum_matches_runtime_contract`,
   `test_trace_compactor_x547c.test_compacted_trace_passes_governance_and_determinism`,
   `test_determinism_contract_x549a.test_valid_contract_passes`)
   are resolved by the additive schema enum entries.
4. Zero unexplained failures. Zero manifest changes.
5. Current drift population: 12 authorised pinned surfaces (Rows 1–12) + unpinned
   WS3-A surfaces (hydration.py, both schema mirrors) + new test files.
6. Manifest digest verified unchanged: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.

## §6.3 gate record — WS3-A fixture-completion gate 3 (2026-12-14)

Executed per the §6.3 checklist after the RC-WS3A-5 fixture-completion corrective
activity (8 additive `.chord` fixtures under `tests/fixtures/runtime/ws3a/` plus the
additive `tests/unit/test_ws3a_fixture_corpus_fa.py` conformance file). No pinned
surface touched; no production runtime change:

1. XM8 lockdown: `pytest tests/mvp/test_xm8_lockdown.py -q` → **12 failed, 3 passed,
   391 subtests passed** — identical population to gates 1 and 2.
2. Exact path-and-digest reconciliation: all 12 failing subtests map one-to-one to
   Rows 1–12. The 8 new fixtures and the fixture-corpus test file are unpinned and
   correctly produce NO lockdown failure.
3. Chord sanity: `scripts/chord-sanity-all` → **114/114** (106 + 8 new fixtures).
   §4.5 equivalence verified: `scripts/chord-sanity tests` also returns **114/114**.
   (Note: the canonical underlying invocation is `scripts/chord-sanity tests` with a
   hyphen; the disposition's literal `scripts/chord_sanity tests` path does not exist
   in the repository. Both invocations delegate to `chord.tools.chord_sanity` and
   produce identical results, confirming the whole fixture corpus — including the 8
   new ws3a fixtures — is discovered by the canonical sweep; FA-AC-04/FA-AC-09.)
4. Fixture-corpus conformance: `pytest tests/unit/test_ws3a_fixture_corpus_fa.py -q`
   → **14 passed, 8 subtests passed, 0 failed** (FA-AC-01..08 + FA-01..FA-08
   fixture-linked runtime resolution).
5. Zero unexplained failures. Zero manifest changes.
6. Current drift population: 12 authorised pinned surfaces (Rows 1–12) + unpinned
   WS3-A surfaces (hydration.py, both schema mirrors, assembly_lowering.py) + new
   test files + 8 new ws3a fixtures.
7. Manifest digest verified unchanged:
   `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.

## §6.3 gate checklist (to be executed at each WS-3 implementation gate)

1. Run the XM8 lockdown suite (`pytest tests/mvp/test_xm8_lockdown.py -q`).
2. Recompute affected digests (`shasum -a 256` per row).
3. Compare every failure against this ledger (exact path + digest, never subtest counts).
4. Confirm no unexplained failures; any mismatch without a ledger row stops the work and returns to the Authority.
5. Record the current drift population in the WS-3 session evidence.
6. Preserve the original manifest unchanged (digest must remain `c29c6aeb…`).

## WS3-B authorisation rows (recorded BEFORE modification, 2026-12-14)

Per the issued commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-B-JOIN-RESULT-BINDING-REALISATION-01
(formally issued by AUTHORITY-CHORAIS-MVP-ER-01-WS3-A-FINAL-ACCEPTANCE-AND-WS3-B-ISSUE-01,
D-9; WS3-B0 opening record determination PASS WITH CONDITIONS, conditions C-1..C-3):
ledger rows are recorded before any pinned-surface modification.

### Row 10 extension — `chorais/runtime/stage_executor.py` (WS3-B)

| Field | Value |
|---|---|
| File | `chorais/runtime/stage_executor.py` |
| Pre-edit digest (WS3-B baseline, accepted WS3-A end-state) | `cb76021829f8708dcc2d510331e36307232116360bdf4cd4a5e7d4cc1c2aa180` |
| Origin | WS3-B implementation commission (above); ledger row appended BEFORE modification per commission §12 |
| Planned change | `joins.` root activation (C-8b): join-result record construction in `_execute_parallel_block_stage` derived from coordinator evidence (`merge_order`, `decision.winner`) carried via `JoinResult`; reserved join-results carriage key `__ws3b_join_results__` added to `WS3A_RESERVED_KEYS` (B-G-1); author-facing participant identities from block output keys; `stages.` authored-identity → plan-id mapping (RC-WS3A-1, condition C-1) with explicit ambiguity/unmapped diagnostics; additive binding-resolved provenance metadata (condition C-3) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-B commission §2 (B-1..B-5), §5, §11; WS3-B0 opening record C-1..C-3; design ratification AD-1/AD-5/AD-6/AD-12 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 13 — `chorais/runtime/context_builder.py` (WS3-B, SP-B enabling correction)

| Field | Value |
|---|---|
| File | `chorais/runtime/context_builder.py` |
| Pre-edit digest | `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` |
| Origin | WS3-B implementation commission (above); SP-B acceptance discovery; ledger row appended BEFORE modification per commission §12 |
| Defect | Latent Chorais defect first exercised by SP-B (first mixed parallel+sequential tool composition): the §7 tool-registry scan reads only `stage.config["invocations"]`, so parallel-block tool rows (carried in `parallel_invocations`, same row shape) never register in `tool_registry`. Because `run_chord` derives `capability_profile.tools` and governance `tool_allowlist` from `tool_registry`, any composition containing both a `> parallel` tool block and any sequential tool stage produces a non-empty allowlist that omits the parallel targets — spurious `runtime.tool.schema_error: Unknown tool` (tool_invoker gate) and `runtime.policy.tool_disallowed` (tool_governance gate) refusals. WS-4's parallel-only compositions passed only vacuously (empty profile ⇒ both gates skipped). |
| Planned change | Strictly additive: extend the §7 registry scan to also consider `parallel_invocations` rows of `kind == "tool"` (same `target`/`arguments` shape as `invocations`). No coordinator, resolver, governance-engine or strategy change; no new registration mechanism — the existing single registry is completed. |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-B commission §7 (SP-B1..B5 mandatory System Probe evidence); commission §13 exclusions checked (none implicated: no grammar/parser change, no second resolver, no join-strategy/coordinator change, no System Probe modification, no new governance engine); B0-7 surface table did not enumerate this file (defect unknown at opening time); full disclosure in WS3-B D2/D10 deliverables |
| Resulting digest | `9136411de5a6457a038be62e0b42462dc6e941d6043b7a07fd80e899e595f435` (functional edit) → `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` (additive comment-only correction, WS3-B D2 preparation 2026-12-14: in-code ledger cross-reference corrected `row 11` → `row 13`; no behavioural change; lockdown re-run and unit baseline re-verified at the WS3-B fixture gate) |
| Destination | Consolidated post-WS-3 re-freeze |

### Unpinned WS3-B surfaces (planned, additive)

| File | Pre-edit digest | Origin | Planned change |
|---|---|---|---|
| `tests/unit/test_ws3b_join_result_binding.py` | (new) | WS3-B commission §6, §8, §11 | C8B-01..12 + NB-01..10 + governance/replay/stage-mapping conformance |
| `tests/unit/test_ws3b_system_probe_sp_b.py` | (new) | WS3-B commission §7 | SP-B1..B5 end-to-end System Probe evidence (three `delayed_echo` participants A=0.6s/B=0.2s/C=0.4s) |
| `tests/fixtures/runtime/ws3b/*.chord` | (new/additive) | WS3-B commission §10 | Positive join-binding fixtures; sanity count grows by the recorded amount |

## §6.3 gate record — WS3-B implementation gate (2026-12-14)

1. XM8 lockdown: `pytest tests/mvp/test_xm8_lockdown.py -q` → **13 failed, 3 passed, 390
   subtests passed**. Every failure reconciled by exact path against this ledger:
   Rows 1–12 (unchanged populations) + Row 13 (`context_builder.py`, this gate).
   Zero unexplained drift. Zero manifest changes — manifest digest verified unchanged:
   `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.
2. Resulting digests recorded:
   - `chorais/runtime/stage_executor.py` (Row 10 extension):
     pre-edit `cb76021829f8708dcc2d510331e36307232116360bdf4cd4a5e7d4cc1c2aa180`
     → **`ba0e8b97d7ea7fa755cf6d668337b5057531295b53fd00fc3c7370956bc5b1ce`**
   - `chorais/runtime/context_builder.py` (Row 13):
     pre-edit `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9`
     → **`9136411de5a6457a038be62e0b42462dc6e941d6043b7a07fd80e899e595f435`**
3. Current drift population: **13 authorised pinned surfaces** (Rows 1–13, with Row 10
   extended by WS3-B and Row 13 new) + unpinned WS3-A/WS3-B surfaces + WS3-B test files
   and fixtures.
4. Canonical unit baseline: `pytest tests/unit -q` → **10,341 passed, 12 skipped,
   0 failed** (accepted WS3-A baseline 10,307 + 29 WS3-B component + 5 SP-B).
5. WS3-B SP-B System Probe discovery recorded under Row 13: latent tool-registry
   incompleteness for mixed parallel+sequential compositions (first exercised by SP-B;
   WS-4 parallel-only compositions were unaffected because the empty capability
   profile made both the invoker and tool-governance allowlist gates vacuous).
6. WS3-B fixture-corpus gate (2026-12-14): four additive positive fixtures under
   `tests/fixtures/runtime/ws3b/` (fb01..fb04, commission §10) plus the FB-AC-01..10
   conformance suite (`tests/unit/test_ws3b_fixture_corpus_fb.py`). All fixtures are
   UNPINNED additive surfaces (no manifest member). Chord sanity (canonical
   `scripts/chord-sanity-all`, cross-checked via `scripts/chord-sanity tests`) grew
   **114 → 118 passed, 0 failed**. Re-run lockdown after fixture addition:
   `pytest tests/mvp/test_xm8_lockdown.py -q` → **13 failed, 3 passed, 390 subtests**
   — identical reconciliation (Rows 1–13), manifest digest verified unchanged
   `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`. Canonical unit
   baseline after fixture addition: `pytest tests/unit -q` → **10,351 passed, 12
   skipped, 0 failed** (accepted WS3-B population 10,341 + 10 FB-AC conformance).
   During D2 preparation a comment-only correction was applied to Row 13's surface
   (in-code ledger cross-reference `row 11` → `row 13`; no behavioural change); Row 13
   resulting digest is now `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068`
   and lockdown plus the unit baseline were re-run after the correction with identical
   results (13 reconciled, manifest unchanged, 10,351 passed).

## WS3-C authorisation rows (recorded BEFORE modification, 2026-12-14)

Per the issued commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01
(WS3-C0 opening record determination PASS, `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-OPENING-AND-SCOPE-RECORD-01.md`):
ledger rows are recorded before any pinned-surface modification.

### Row 10 extension — `chorais/runtime/stage_executor.py` (WS3-C)

| Field | Value |
|---|---|
| File | `chorais/runtime/stage_executor.py` |
| Pre-edit digest (WS3-C baseline, accepted WS3-B end-state) | `ba0e8b97d7ea7fa755cf6d668337b5057531295b53fd00fc3c7370956bc5b1ce` |
| Origin | WS3-C implementation commission (above); ledger row appended BEFORE modification per commission §3, §14 |
| Planned change | Runtime interpolator consumption (INT-01..16): parse-before-resolve marker parsing (path + ordered filter chain mirroring `chord/ir/builder.py::_parse_interpolation_content`), resolution via the unchanged WS3-A contract, ordered FilterRegistry builtin application (13 builtins, left-to-right), colon-format legacy consumption as a filter chain, canonical `binding.interpolation.*` error mapping, typed-absence handling, additive `authored_marker` + `transformation` provenance metadata on `binding_resolved` events (filters present only — no-filter events byte-identical). No second resolver; WS3-A resolution/governance/refusal ordering untouched. Deliberately supersedes the WS3-A `binding.reference.filter_deferred` guard (test supersession recorded in D3) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-C commission §2, §5, §8–9, §13–14; WS3-C0 opening record §3 (contract decisions), §4 (surface classification); design constraints AD-1/AD-2 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 14 — `chorais/scena/ast.py` (WS3-C)

| Field | Value |
|---|---|
| File | `chorais/scena/ast.py` |
| Frozen baseline (= pre-edit digest, currently manifest-clean) | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` |
| Origin | WS3-C implementation commission (above); ledger row appended BEFORE modification per commission §3, §14 |
| Planned change | `_render_interpolation_part` extended to render authored `filters` in canonical pipe form (`${path | name(args) | ...}`; `:format` suffix kept when present; byte-mirrored with `chorais/runtime/hydration.py`). AST/parse-tree/schema-preserving render-only change — no grammar, parser, Chord AST or EffectiveIR schema change |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | WS3-C commission §2, §5; WS3-C0 opening record §3 (renderer decisions), §4; AD-2 mirror contract |
| Destination | Consolidated post-WS-3 re-freeze |

### Unpinned WS3-C surfaces (planned, additive)

| File | Pre-edit digest | Origin | Planned change |
|---|---|---|---|
| `chorais/runtime/hydration.py` | `b0a5397f1e7df3e0ea439bd155e455325f48201bc5ddeb51fd97097310b6f661` | WS3-C commission §2 | `_render_interpolation_part` filter rendering, byte-mirrored with `chorais/scena/ast.py` (AD-2) |
| `tests/unit/test_ws3c_interpolator_realisation.py` | (new) | WS3-C commission §8, §9 | INT-01..16 + SP-C1..C5 + superseded WS3-A guard replacement |
| `tests/unit/test_ws3c_fixture_corpus_fc.py` | (new) | WS3-C commission §11 | FC-AC fixture-conformance suite |
| `tests/fixtures/runtime/ws3c/*.chord` | (new/additive) | WS3-C commission §11 | Positive/negative interpolation fixtures; sanity count grows by the recorded amount |
| `docs/{examples,walkthrough,tutorials}-matrix.md` | (additive) | WS3-C commission §12, DOC-MATRIX-01 | WS3-C designator rows; existing identifiers preserved |

## §6.3 gate record — WS3-C implementation gate (2026-12-14)

XM8 lockdown executed at the WS3-C implementation gate (`pytest tests/mvp/test_xm8_lockdown.py -q`):

- **Result:** 14 failed / 3 passed / 389 subtests passed.
- **Reconciliation:** all 14 discrepancies reconcile individually to ledger rows by exact path —
  Row 1 `chorais/runtime/runtime_loop.py`, Row 2 `chord/ir/builder.py`, Row 3 `chord/parser/ast.py`,
  Row 4 `chord/parser/generated/ChordParser.py`, Row 5 `tests/fixtures/mvp/golden_artifact_fingerprints.json`,
  Rows 6–9 `tests/golden/errors/*`, Row 10(+extensions) `chorais/runtime/stage_executor.py`,
  Row 11 `chorais/runtime/runtime_classes.py`, Row 12 `chord/bootstrap/run_chord.py`,
  Row 13 `chorais/runtime/context_builder.py`, Row 14 `chorais/scena/ast.py`.
- **Unexplained drift:** ZERO.
- **Manifest digest:** unchanged at `c29c6aeb…` (no manifest modification performed).
- **Resulting digests recorded:**

| File | Pre-edit digest | Resulting digest | Ledger row |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `ba0e8b97d7ea7fa755cf6d668337b5057531295b53fd00fc3c7370956bc5b1ce` (WS3-C baseline) | `06956485387c9391f1c60391266858476fcfb5d82d09f620d5ed61bfbb379313` | Row 10 extension (WS3-C) |
| `chorais/scena/ast.py` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` (frozen baseline, manifest-clean) | `b449366fd5d68d62d8673a15d20723997631309f9bc140216943a0044cf71b97` | Row 14 (WS3-C) |
| `chorais/runtime/hydration.py` (unpinned) | `b0a5397f1e7df3e0ea439bd155e455325f48201bc5ddeb51fd97097310b6f661` | `fed8cc534e9445aa8232ba0408fd02071e418281c6d7e58eb939c3de1c6c434e` | Unpinned WS3-C surface |

- **Sanity/regression posture at gate:** `chord-sanity-all` 124/124; equivalence invocation
  `.venv/bin/python scripts/chord-sanity tests` 124/124; WS3-A/B compatibility suite 56 passed;
  full unit regression 10,398 passed / 12 skipped / 0 failed.
- **Re-freeze:** NOT executed — consolidated post-WS-3 re-freeze remains deferred (disposition §9).

## WS3-D authorisation rows (recorded BEFORE modification, 2026-12-14)

Per the issued commission AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01
(WS3-D0 opening gate PASSED WITH CONDITIONS, `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-MEMORY-PERSISTENCE-AND-OUTPUT-REALISATION-01/WS3-D-OPENING-ARCHITECTURE-AND-SCOPE-RECORD-01.md`)
and the ratified determination AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01
(+ ADDENDUM WS3-D-OUTPUT-01, Option B declarative composition-level output, recorded at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01.md`):
ledger rows are recorded before any pinned-surface modification. All pre-edit digests below were
re-verified live immediately before this section was written; zero drift against the accepted
WS3-C end-state except where explicitly noted (Row 4-parser accepted resulting digest carried
forward as this workstream's baseline).

### Pinned surfaces (WS3-D)

| Row | File | Pre-edit digest (WS3-D baseline) | Planned change | Status | Evidence |
|---|---|---|---|---|---|
| Row 10 ext (WS3-D) | `chorais/runtime/stage_executor.py` | `06956485387c9391f1c60391266858476fcfb5d82d09f620d5ed61bfbb379313` (accepted WS3-C end-state) | D2+D4: `memory.` root operationalised through the unchanged WS3-A resolver (`WS3A_VOCABULARY_ONLY_ROOTS` emptied, constant retained); additive `return_value` param on `_memory_operation`; `memory.<scope>.<key>[.field...]` reference form; `runtime.memory.not_found` → typed Missing sentinel; `default`/`exists` runtime filters registered on the WS3-C FilterRegistry instance (not the IR builtins); absence-chain semantics with governance refusal never becoming a default; additive absence metadata on resolved events | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Commission §6 (D2), §8 (D4), §18 (D-1..D-8), acceptance MEM/ABS matrices; determination ratification of D1–D4 |
| New row (WS3-D) | `chord/bootstrap/run_chord.py` | `a13d3e7e95f3079e7491388418b84277da3055ea4fc58330aa9a96ef29b22e4f` | D3: opt-in SQLite persistence (`memory_backend`/`memory_db_path` kwargs on `run_chord_source`/`run_chord_file`, env `CHORAIS_MEMORY_BACKEND`/`CHORAIS_MEMORY_DB_PATH`, fail-closed on incomplete config, default InMemory unchanged). D5: staged-scena declared-`outputs` lowering — scena-level output bindings injected into the synthesised terminal stage so `output_bindings` ride the existing contract (no second resolver) | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Commission §7 (D3), determination §2 (Option B), §5 (parser-change controls); opt-in pattern per Ollama fail-closed precedent |
| New row (WS3-D) | `chord/parser/ast.py` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` | D5 Option B: `outputs` attribute on `ScenaDecl` + ordered body entry + `visitScenaOutputsField` visitor (mirrors `assemblyOutputsField` template; duplicate `visitAssemblyOutputsField` definition left untouched). Minimal additive AST change under the §5 regeneration controls | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Determination §2 (authorised AST representation), §5 controls |
| New row (WS3-D) | `chord/ir/types.py` | `e6180c0795c114514aac71e015e77dd352bc76c0352dba35f7bb1479094bb107` | D5 Option B: additive `outputs` field on `ScenaIR` (mirroring `AssemblyIR.outputs`); EffectiveIR carriage where required for lowering. IR structure extension only — no schema break | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Determination §2 (carry declarations through existing IR structures) |
| New row (WS3-D) | `chord/ir/builder.py` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` | D5 Option B: `outputs` section dispatch in `build_scena_ir` (map-fields pattern per assembly), `_determine_scena_block_presence` enumeration updated, output-map lowering to `ValueIR` | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Determination §2, §3 (resolution via accepted WS3-A binding model) |
| New row (WS3-D) | `chord/parser/generated/ChordLexer.py` | `cfc9c0c6e87ccb0bd0c96796bea383549a78135e886da808b16346e1a600eb25` (manifest-clean) | Regenerated by `scripts/rebuild_chord_parser.sh` under §5 controls. Expected digest-identical (no new lexer tokens: `OUTPUT`/`OUTPUTS` already exist). Any change reconciled against regeneration evidence | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Determination §2, §5 mandatory regeneration sequence |
| New row (WS3-D) | `chord/parser/generated/ChordParser.py` | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` (accepted resulting digest from the WS3-C gate Row 4 reconciliation; the manifest pin remains the frozen value pending consolidated re-freeze) | Regenerated by `scripts/rebuild_chord_parser.sh` for the `scenaOutputsField` production | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE | Determination §2, §5; interim ledger gate record §6.3 Row 4 attribution |

### Unpinned WS3-D surfaces (planned, additive; ledger-tracked)

| File | Pre-edit digest | Planned change |
|---|---|---|
| `chorais/cli/main.py` | `c060900c885d4f5c6a7a1fef52efb6d6dca76787dbbea9e4c2955f40d1e3f31b` (unpinned, ledger-tracked) | ADDENDUM WS3-D-OUTPUT-01: dedicated always-visible expanded OUTPUTS block for `chorais run` (+ `chord run` route verification), consuming the canonical resolved output (no re-resolution), name/order preservation, success/missing/failed/refused distinction, structured `outputs` field preserving types, refusal-safe presentation |
| `chord/lowering/scena_merge.py` | `fbc001538efdfb3e329296e25a77e67d9845e0688a0d253bd7afbb1b853bee72` (unpinned, ledger-tracked) | D5: `ScenaMerger` outputs merge (template: existing metadata merge) |
| `spec/chord.ebnf` | `fd30150ab5439374516c724cd5764e80ee6ca96b6c4274e8ada20b1ca00c5147` (unpinned) | D5: `scenaOutputsField` production aligned to amended G4 (reconcile hard gate enforced) |
| `scripts/generate_chord_g4_from_spec.py` | `24390274e872a6d83053a3ec27264c2afdef2e28032b640fffa124b569f0542d` (unpinned) | D5: inline `grammar_text` `scenaSection` alternation amended atomically with the EBNF |
| `chord/grammar/Chord.g4` | `fc0ec6b8eaf1242b06b2349072d7212c4a8fd720e4b1d4ced9a608102fa66956` (unpinned) | D5: regenerated `scenaOutputsField` production |
| `chord/parser/generated/ast_model_v2.json` / `.py` | `4d4f99a73235646fbe0f48165c53fffba6def8f7dff7b2c0af3b9ce2f1fb5451` / `463dcee895c4949027a47b0944da554a73172191074a5929c5262dcb43ac55fb` (unpinned) | D5: regenerated schema for the new scena outputs production |
| `chorais/runtime/sqlite_scope_backend.py` | (new) | D3: scope-aware protocol-conformant wrapper composing `SQLiteMemoryBackend` (InMemory default untouched) |
| `tests/*` (additive) | (new/additive) | MEM/ABS/OUT/OUT-B/OB matrices, SP-D/SP-OB conformance, D3 protocol + cross-execution persistence tests, fixtures |
| `docs/{examples,walkthrough,tutorials}-matrix.md` | (additive) | WS3-D designator rows; existing identifiers preserved |
| `.chord` fixtures | (additive) | Memory, absence, output, join-output, refusal fixtures; sanity count grows by the recorded amount |

## §6.4 gate record placeholder — WS3-D implementation gates (2026-12-14)

Gate records to be appended as WS3-D gates execute (lockdown + regression at each gate,
reconciled by exact path and digest; unexplained drift = STOP).

### Gate record WS3-D-G1 — D2+D4 executor realisation + ABS/MEM unit suite (2026-12-14)

- `chorais/runtime/stage_executor.py` — Row 10 ext modification COMPLETE.
  - Pre-edit digest (WS3-D baseline): `06956485387c9391f1c60391266858476fcfb5d82d09f620d5ed61bfbb379313`
  - Resulting digest: `3de5e8c6eabfd47e1b2f134aed2c8eb220495d3ce60a2a8581f45a80869adced`
  - Scope: exactly the Row 10 ext authorised change set (D2 `memory.` root via the unchanged
    WS3-A resolver; D4 `default`/`exists` runtime filters + absence-chain interception;
    additive `return_value` param on `_memory_operation`; WS3-D (g) scalar-wrap postflight
    protection; absence provenance metadata). No grammar/parser/AST change.
- `tests/unit/test_ws3d_memory_absence_realisation.py` — NEW (additive): ABS-01..12,
  MEM-01/02/04/05/06/07/13 executor-level subset, (g) scalar round-trip evidence (value mode
  + records mode), sentinel negative paths, structural reference tests. 25 passed, 2 subtests.
- `tests/unit/test_ws3a_binding_realisation.py` — AUTHORISED UPDATE: the WS3-B-era pin
  `test_vocabulary_only_roots_deferred_to_ws3d` asserted `memory.` remained vocabulary-only
  (message mentioning "WS3-D"); D2 realises the root, so the test was renamed to
  `test_vocabulary_roots_operational_status` and now pins the realised short-reference
  contract (`binding.reference.unresolved_path` naming the required
  `memory.<scope>.<key>[.<field>...]` explicit form). Message-content change is the intended
  authorised semantic change of commission §6.2; no assertion weakening (the new form is
  asserted positively).
- Regression evidence: WS3-C/WS3-A/WS3-B/WS3-D + memory suites 130 passed, 2 subtests;
  full memory-suite set 160 passed, 27 subtests; `scripts/chord-sanity tests` clean;
  `scripts/chord-sanity-all` 124/124.
- XM8 lockdown at gate (`pytest tests/mvp/test_xm8_lockdown.py -q`): 14 failed / 3 passed /
  389 subtests — failing-path set IDENTICAL to the accepted WS3-C §6.3 reconciliation set;
  git working tree confirms the only modified pinned path is `stage_executor.py` (resulting
  digest `3de5e8c6…` recorded above); every other discrepancy byte-identical to its accepted
  WS3-C attribution. Manifest digest unchanged; no manifest modification performed.
- Unexplained drift: NONE. Consolidated re-freeze remains deferred.

### Gate record WS3-D-G2 — D3 persistence + run-level retrieval evidence (2026-12-14)

- `chord/bootstrap/run_chord.py` — New row modification COMPLETE (D3 scope of the authorised
  change set only; the D5 staged-scena output-lowering scope remains OPEN and unmodified).
  - Pre-edit digest (WS3-D baseline): `a13d3e7e95f3079e7491388418b84277da3055ea4fc58330aa9a96ef29b22e4f`
  - Resulting digest: `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916`
  - Scope: D3 opt-in SQLite persistence wiring only — (a) module docstring signature updates;
    (b) additive import of `chorais.runtime.sqlite_scope_backend.SQLiteScopeBackend`;
    (c) additive `memory_backend`/`memory_db_path` kwargs on `run_chord_source`/`run_chord_file`,
    forwarded unchanged; (d) fail-closed backend resolution replacing the unconditional
    InMemory default — explicit kwargs > env (`CHORAIS_MEMORY_BACKEND`/`CHORAIS_MEMORY_DB_PATH`)
    > default InMemory; `sqlite` without db path fails loud; db path without sqlite backend fails
    loud (no implicit backend inference); unknown backend name fails loud. Local variable renamed
    `resolved_memory_backend` to avoid shadowing the `memory_backend` kwarg selector. Default
    (no-kwarg, no-env) path verified byte-identical (golden 178 passed).
- `chorais/runtime/sqlite_scope_backend.py` — NEW (additive, unpinned, ledger-tracked):
  `dfe069e9526b01050a4b7443311d2cf45f7bb4eff2ecdb1692116325b1bae62a`. Scope-aware
  protocol-conformant wrapper composing the existing `SQLiteMemoryBackend` (new file; the
  existing backend and the InMemory default are untouched). Full InMemoryBackend behavioural
  parity verified including scopes, scalar/mapping roundtrip types, envelope row values,
  `key_contains` search ordering, scope isolation (MEM-14), no-mutation retrieval (MEM-13);
  stored-null round-trips as Null (row `{"value": null}`) and absent rows resolve to Missing
  (`KeyError` → `not_found`) — the earlier documented stored-null divergence was verified WRONG
  and the module docstring records the corrected position.
- `tests/unit/test_sqlite_scope_backend_d3.py` — NEW (additive): `fb67090e335fe12be577985719d8b320bed910a3b0849306fffc972cd58454cc`.
  23 passed. Coverage: backend protocol conformance; cross-execution persistence (MEM-03/MEM-12
  reopen, three-generation continuity, db-file durability); fail-closed backend selection
  (all four loud rules + default path); run-level retrieval subprocess tests using the existing
  System Probe wheel — a Chord-authored `memory.session.<key>` reference with `upper`
  transformation resolves in a second execution and reaches the `greet` subprocess
  (governance `allowed`, resolved metadata `root="memory"`), and a missing-memory reference
  fails explicitly (`binding.interpolation.absent_value`, empty subprocess starts, no synthetic
  success).
- Residual recorded (D3 evidence plan, per WS3-D §7.1): Chord-authored memory-WRITE for
  tool-stage scenas is rejected-loud today; the retrieval side is fully Chord-authored while the
  write side is seeded via the authorised `DefaultMemoryAdapter` transport. This residual closes
  naturally at D5 when staged-scena output synthesis injects `memory_write` bindings for scena
  outputs matching memory-block slots (mirroring `_lower_outputs`), as recorded in the Row-12
  planned-change note.
- Regression evidence at gate: D3 suite 23 passed; G1 absence/memory suite 25 passed, 2 subtests;
  golden 178 passed (default-path byte-identity); x5410c suite green; `scripts/chord-sanity-all`
  124/124 (0 errors).
- XM8 lockdown at gate (`pytest tests/mvp/test_xm8_lockdown.py -q`): 14 failed / 3 passed /
  389 subtests — failing-path set IDENTICAL to the accepted WS3-C §6.3 reconciliation set
  (14 paths: context_builder, runtime_classes, runtime_loop, stage_executor, scena/ast,
  bootstrap/run_chord, ir/builder, parser/ast, generated/ChordParser, golden_artifact_fingerprints,
  4 golden-error files). `run_chord.py` drift is already a member of the accepted set (Row 12,
  WS3-C era) and this gate's change is covered by that membership; no new pinned path drifts.
  Manifest digest unchanged; no manifest modification performed.
- Unexplained drift: NONE. Consolidated re-freeze remains deferred.

## Destination

Consolidated post-WS-3 re-freeze (disposition §9): one preservation package including aggregate-strategy
modifications, C-7a correction, D-REQ-1 fixture changes, C1–C2 companion corrections, C3 membership
addition, the three authorised fingerprint values, WS-3 modifications to protected surfaces, and any
additional independently authorised changes — every population retaining its original attribution —
returned for a separate Authority re-freeze act. No automatic re-freeze authority.

### Gate record WS3-D-G3 — D5 declarative composition output (pre-implementation baseline, 2026-12-14)

Pre-implementation pinned-path drift attribution (discovered by lockdown run immediately before
this gate's modifications; lockdown 16 failed / 2 passed / 387 subtests, manifest unchanged):

- `chord/ir/types.py` — manifest-pinned `e6180c0795c11451…` → current `1bf012689caee1b6…`.
  Attribution: authorised D5 Option B parser-carriage scope (Output determination §2: "Carry
  declarations through existing IR structures wherever possible") — additive `ScenaIR.outputs`
  field (WS3-D D5 comment recorded in source). No behavioural code paths touched; dataclass
  field addition only.
- `chord/parser/generated/ChordVisitor.py` — manifest-pinned `87f3a29ef08d1cd7…` → current
  `d75fff33c7a6294f…`. Attribution: same authorised D5 Option B carriage — +5 generated visitor
  methods for the ratified Scena-level `output`/`outputs` grammar production (spec/chord.ebnf +
  inline grammar_text amended first; canonical rebuild script executed; ChordLexer digest
  unchanged `cfc9c0c6…`).
- Both paths are NEW drift members beyond the accepted WS3-C 14-path set and are individually
  attributed here; neither is unexplained. They join the interim ledger subject to the deferred
  consolidated re-freeze like all other WS3 rows.

Pre-edit digests of pinned files to be modified in the D5 implementation phase (recorded BEFORE
any edit; full SHA-256):

- `chord/bootstrap/chord_to_scena.py` — `1e7863b68d3142766ea564ef0dfef31ea923ed3054599de43f5db646b528c502`
  Planned scope: strictly additive wiring only — import of
  `chord.bootstrap.scena_output_lowering.lower_scena_outputs` (new unpinned module) and a single
  call after `lower_assembly_stages`. No-outputs sources return unchanged (golden byte-identity
  preserved).
- `chord/cli.py` — `f55215eca71061011a301e91303ac1bfccb92d0178ac3fb4e0c95e5b05152725`
  Planned scope: bounded CLI presentation (addendum WS3-D-OUTPUT-01 §12) — `chord run --output`
  help text update (reserved → consumed: text renders the OUTPUTS block; json/yaml structured).
  Presentation consumption itself lives in unpinned `chord/test_runner/*`.
- `chorais/runtime/stage_executor.py` — `3de5e8c6eabfd47e1b2f134aed2c8eb220495d3ce60a2a8581f45a80869adced`
  Planned scope: additive `authored_value` binding source in `_resolve_binding` delegating to the
  unchanged `_ws3a_resolve_authored_value` WS3-A/WS3-C contract; refusal/absence surfaces as
  `__binding_error__` (never a successful default). Resulting digest recorded at gate close.
- `chorais/scena/ast.py` — `b449366fd5d68d62d8673a15d20723997631309f9bc140216943a0044cf71b97`
  (= ledger Row 14 WS3-C resulting digest; file untouched since the WS3-C gate)
  Planned scope: WS3-D D5 memory-pairing root-cause fix — the EBC-1A staged-scena `memory{}`
  block merge (ast.py §EBC-1A Area 1b) normalises the authored slot-keyed block into the
  canonical SCOPE-KEYED `memory_scopes` shape ratified by assembly lowering
  (`assembly_lowering.py::_memory_scopes_metadata`). Without this, the runtime governance
  scope allowlist (`run_chord.py` memory_scope_permissions = registry keys) contains slot
  names instead of scope names and every authored memory write is refused
  (`runtime.policy.memory_scope_disallowed`). Precedence preserved (metadata{}-embedded fills
  the rest; authored block wins per scope key); unknown authored slot keys carried losslessly;
  no grammar/AST/IR schema change; render/merge-only. Resulting digest recorded at gate close.

### Gate record WS3-D-G3 — D5 declarative composition output (close-out, 2026-12-15)

Executed per the §6.3 checklist after the complete D5 implementation phase
(staged-scena output lowering, runtime `authored_value` binding source, EBC-1A
memory-scopes normalisation, CLI OUTPUTS presentation, fd01–fd14 fixture corpus,
FD conformance suite, parser-pin baseline move). All digests recomputed live via
`shasum -a 256` at close-out:

1. Resulting digests of pinned files modified in the D5 implementation phase
   (pre-edit values from the G3 pre-implementation record above):

   | File | Pre-edit digest | Resulting digest | Ledger row |
   |---|---|---|---|
   | `chord/bootstrap/chord_to_scena.py` | `1e7863b68d3142766ea564ef0dfef31ea923ed3054599de43f5db646b528c502` | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` | New row (WS3-D D5) — additive `lower_scena_outputs` wiring only |
   | `chord/cli.py` | `f55215eca71061011a301e91303ac1bfccb92d0178ac3fb4e0c95e5b05152725` | `7398fc7c5ca461732a8d2042a1d1460c4469e6bd18cc258913867c9e6cb03e62` | New row (WS3-D D5) — bounded CLI presentation (`--output` help reserved → consumed) |
   | `chorais/runtime/stage_executor.py` | `3de5e8c6eabfd47e1b2f134aed2c8eb220495d3ce60a2a8581f45a80869adced` (G1 resulting) | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | Row 10 ext (WS3-D D5 `authored_value` source) |
   | `chorais/scena/ast.py` | `b449366fd5d68d62d8673a15d20723997631309f9bc140216943a0044cf71b97` (Row 14 WS3-C resulting) | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` | Row 14 ext (WS3-D D5 EBC-1A memory-scopes normalisation) |

2. The two NEW drift members attributed in the G3 pre-implementation record are
   UNCHANGED at close-out (no further modification during the implementation phase):
   `chord/ir/types.py` = `1bf012689caee1b6d512c99f016376f7469e3fbc376faed38e6d5569163c81a9`,
   `chord/parser/generated/ChordVisitor.py` = `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc`.

3. Parser regeneration close-out (§5 controls): `chord/parser/generated/ChordParser.py`
   current digest `dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419`
   (Row 4 baseline superseded for the WS3-D era; manifest pin remains the frozen
   `6345a102…` value pending consolidated re-freeze). `chord/parser/generated/ChordLexer.py`
   digest unchanged `cfc9c0c6…` as planned (no new lexer tokens). Companion unpinned
   regenerations: `spec/chord.ebnf` `dfbcfd7358b8f08cb6a79ff49e27e6bca380dde3893c458e9706bfa833bd006f`,
   `chord/grammar/Chord.g4` `bdd3f55794ba7a32f5930f6e351f4d0b01485b21bd8d7dc2e61f791d2454789f`,
   `ast_model_v2.json` `efcd4ed4a62e3888ee93caada719cce4e47014f1647f5054540d2e091abd9d2a`,
   `ast_model_v2.py` `5494e67acda2f1e3f2b24c73ade671a4f2bb6fb1e38a90a456e4264a70f75335`.
   The three test-suite parser pins (fa/fb/fc `*_ac_08`) and the new FD-AC-09 pin were
   updated to the `dbaaa60f…` baseline with WS3-D-OUTPUT-ARCHITECTURE-DETERMINATION-01 §5
   attribution comments; FD-AC-09 now owns the live pin.

4. XM8 lockdown at gate (`pytest tests/mvp/test_xm8_lockdown.py -q`): **18 failed / 3
   passed / 385 subtests**. Exact path-and-digest reconciliation of all 18 discrepancies:
   the accepted WS3-C 14-path set (runtime_loop, ir/builder, parser/ast, generated/ChordParser,
   golden_artifact_fingerprints, 4 golden-error files, stage_executor, runtime_classes,
   run_chord, context_builder, scena/ast) PLUS the 4 D5-attributed paths (ir/types.py,
   generated/ChordVisitor.py, bootstrap/chord_to_scena.py, chord/cli.py). Every failure
   reconciles one-to-one to a ledger-attributed surface; **zero unexplained drift**.

5. Manifest digest verified unchanged: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`.
   No manifest modification performed.

6. Unpinned D5 surfaces (no lockdown impact, recorded for traceability):
   - `chord/bootstrap/scena_output_lowering.py` — NEW:
     `bbb434d09b712416b2e52cda5da299fcf489b224b0629958eb344c12bd171ada`.
   - `chord/test_runner/cli.py` — EDITED: D5 scena-outputs injection made tolerant of
     scena-shaped stubs lacking `.metadata` (`getattr(..., None)` read; AL3WP3 pipeline
     stubs `build_scena` → dict). Unpinned surface; recorded here and in the
     "Changed but unpinned surfaces" section. Digest:
     `e7578527a8de6b0491871cb9faa99090ed68a13582b88302ab3d3232f9beadbf`.
   - `chorais/cli/main.py` — EDITED (ADDENDUM WS3-D-OUTPUT-01): digest
     `d85f8f43f28cef67e4e7687ca75c4716d861a4dc9153c561acdbe1d5937fc434`
     (pre-edit `c060900c885d4f5c…`).
   - `chord/lowering/scena_merge.py` — EDITED: digest
     `ace1943bcae53ec33a466362670fdf2d77e9a0429a97dd6e19573c89edebd112`
     (pre-edit `fbc001538efdfb3e…`).
   - Additive test/fixture corpus: `tests/unit/test_ws3d_scena_output_realisation.py`,
     `tests/unit/test_ws3d_fixture_corpus_fd.py` (6 passed / 21 subtests),
     `tests/fixtures/runtime/ws3d/fd01..fd14.chord` (all unpinned).

7. Regression/sanity posture at gate: full unit regression `pytest tests/unit -q` →
   **10,499 passed, 12 skipped, 0 failed**; `scripts/chord-sanity-all` → **138/138**
   (124 + 14 new fd fixtures).

8. Unexplained drift: **NONE**. Consolidated post-WS-3 re-freeze remains deferred.
   Current drift population: **18 authorised pinned surfaces** (Rows 1–14 + the 4
   D5-attributed members) + unpinned WS3-A/B/C/D surfaces recorded above.

## WS3-D-H4 authorisation rows (recorded BEFORE modification, 2026-12-15)

Per the ratified disposition AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
(§4 bounded CLI implementation authority, Q1–Q7) and ADDENDUM WS3-D-H4 (gates H4-0..H4-10,
permitted-surface schedule fixed in `WS3-D-H4-OPENING-SCOPE-RECORD-01.md` §6/§8), ledger rows are
recorded before any modification. All pre-edit digests below were re-verified live via
`shasum -a 256` immediately before this section was written; zero drift against the accepted
WS3-D output-realisation end-state at record time.

### Surfaces (WS3-D-H4, CLI alignment Q1–Q7)

| File | Status | Pre-edit digest (verified 2026-12-15) | Planned change |
|---|---|---|---|
| `chord/cli.py` | XM8-POPPED (extends Row 13/Group D5 attribution) | `7398fc7c5ca461732a8d2042a1d1460c4469e6bd18cc258913867c9e6cb03e62` | Q5 help-text corrections only (H3-D6 rows 1, 2, 3, 5): CHORAIS_OUTPUT_FORMAT epilog claim scoped to truth; explain/inspect `--output` help claims corrected; `test --output` help gains ratified-canonical pointer. No behaviour change |
| `chorais/cli/main.py` | Unpinned, ledger-tracked | `d85f8f43f28cef67e4e7687ca75c4716d861a4dc9153c561acdbe1d5937fc434` | Q1/Q2: per-command `--output text|json|yaml` on the `run` subcommand (dest `run_output`, argparse choices); Q1 precedence helper applied to BOTH replay and new-run paths; Q3 T2 text presentation (OUTPUTS block + concise envelope summary) mirroring `chord/test_runner/reporter.py` style; Q4 new-run yaml fail-explicit (no silent JSON substitution); run subparser + global `--output-format` help updated for documented precedence. No frozen RuntimeResult change, no second resolver |
| `chorais/cli/runtime_cli.py` | Unpinned, ledger-tracked | `c5bc075d98db8c1551d60e7a4b62ff685332c404eb69e97257f273ef96c8f71e` | Q4 (H3-D5): `format_output` fail-explicit — yaml `ImportError` raises explicit error (no silent JSON); unknown format raises `ValueError` (no silent fallthrough). TEXT mode unchanged (documented envelope-command contract for debug/trace/governance) |
| `chorais/observability/_core.py` | Unpinned, ledger-tracked | `c7fc524419f3e247c3fadcd80f970e559ad1faefb1c37749b6b84152447d345e` | Q4 (H3-D5): `render_result` unknown format raises `ValueError` instead of silent json substitution. Argparse-restricted callers unaffected in valid paths |
| `chord/test_runner/reporter.py` | Unpinned, ledger-tracked | `71f7ca9a03ec0dd6276c1b4f1d70e9dfe5cbaf6e49da02185b6ff756383b95ec` | Q4 (H3-D5): `report_run_result` yaml `ImportError` raises explicit error instead of `pass`-to-JSON fallthrough (dead-code hardening; `pyyaml>=6.0` declared dep) |

Excluded at this stage (explicitly out of the H4 permitted-surface schedule, §6/§8 of the
opening record): sutarti `_format_output` (Q6 deferral with explicit ownership),
`chorais/cli/text_formatters.py`, `chorais/cli/cli_output_wrapper.py`,
`chord/cli_helpers/output_system.py`, `chorais/cli/argparse_utils.py` global help
(observed residual OUT-OF-CATALOGUE claim — recorded in H4-D6, not edited without Authority
return). Additive test/fixture/docs surfaces (`tests/unit/*`, `.chord` fixtures,
`docs/*-matrix.md`, `.fugue/work/...` deliverables) are unpinned and ledger-tracked on
completion.

Pre-modification gate posture: Gate H4-0 PASS recorded; XM8 lockdown 18 failed / 3 passed /
385 subtests with zero unexplained drift (consistent with the accepted 18-surface population);
interim ledger open.

## WS3-D-H4 close-out gate record — CLI alignment implementation (2026-12-15)

Executed after the complete H4 behavioural phase (gates H4-1..H4-9). All digests
recomputed live via `shasum -a 256` at close-out, after the final test-suite
corrections (CP parity fixture map syntax, `memory_kv` table name, CP-09 argv
construction) — no code file was modified after these digests were taken.

1. Resulting digests of the five ledger-authorised surfaces (pre-edit values in
   the H4 authorisation rows above):

   | File | Pre-edit digest | Resulting digest | Status |
   |---|---|---|---|
   | `chord/cli.py` | `7398fc7c5ca461732a8d2042a1d1460c4469e6bd18cc258913867c9e6cb03e62` | `383526505816a49b9761782763117faf7f8432a0da95c9e8148dd3ecec63af39` | Q5 help-text corrections only; no behaviour change |
   | `chorais/cli/main.py` | `d85f8f43f28cef67e4e7687ca75c4716d861a4dc9153c561acdbe1d5937fc434` | `ff8b16859e7214586d399442b9bf7e6c6a29f5b93275c5e6e537e92d7927a8ff` | Q1/Q2/Q3/Q4 implemented as scheduled |
   | `chorais/cli/runtime_cli.py` | `c5bc075d98db8c1551d60e7a4b62ff685332c404eb69e97257f273ef96c8f71e` | `55d79fe0fa3d2c9632135307abbdd143cd97f2c386cc93c6e8f706f0225dc0c6` | Q4 fail-explicit (text mode unchanged) |
   | `chorais/observability/_core.py` | `c7fc524419f3e247c3fadcd80f970e559ad1faefb1c37749b6b84152447d345e` | `7a293a86622b5383ad61b475fac0e45f38c82ad1b0a65aaf55a3af34c9ee424e` | Q4 fail-explicit |
   | `chord/test_runner/reporter.py` | `71f7ca9a03ec0dd6276c1b4f1d70e9dfe5cbaf6e49da02185b6ff756383b95ec` | `f09d722c27fb8e7cd5339fce3c932887dc64bf04f061207c32bb7d9d9ff56f50` | Q4 fail-explicit dead-code hardening |

2. Additional ledger-tracked unpinned surface (attributed under Q2):

   | File | Pre-edit digest | Resulting digest | Change |
   |---|---|---|---|
   | `chorais/runtime/cli_lsp_schema_snapshot.json` | `308ce428842babc7308896584eb10cd8ebd1125fd2c158db54931fc2b0031480` | `adcfb8dc78e59c433a1b05ed6fda85587099111d7ff1019d2dd61ae80e4dcc03` | `run` options list gains the Q2-authorised per-command `--output` flag. NOT XM8-pinned; not in `api_freeze_manifest.json` frozen scope; additive CLI-contract test fixture consistent with prior authorised CLI additions (`--envelope-in`, `--replay-golden-validate`, `--trace-output`) |

3. Additive unpinned test surfaces (new modules, recorded for traceability):
   - `tests/unit/test_cli_output_parity_h3.py` — rewritten per ratified contract;
     CP-01..CP-12 families plus retained CLI-PARITY families. Digest:
     `c26f0ad6aee72a62562cdfc16e299ca4ec0bce8718ae515f8dbab9a08c7a3cb8`.
   - `tests/unit/test_ws3d_h4_probe_output_evidence.py` — NEW; SP-H4-01..05 plus
     supplementary memory-output/no-extra-write evidence through the real System
     Probe wheel. Digest:
     `13e7ad65289d1a497eda996ed1e49d30d4fa61f10a8b9fa78dc0020c24049cf8`.

4. XM8 lockdown at gate (`pytest tests/mvp/test_xm8_lockdown.py -q`): **18 failed /
   3 passed / 385 subtests passed**. Exact path-and-digest reconciliation: the 18
   unique failing paths reconcile one-to-one to the accepted WS3-C 14-path set plus
   the 4 D5-attributed members (`chord/ir/types.py`,
   `chord/parser/generated/ChordVisitor.py`, `chord/bootstrap/chord_to_scena.py`,
   `chord/cli.py`). **Zero unexplained drift.** Manifest digest verified unchanged;
   no manifest modification performed.

5. Regression/sanity posture at gate: full unit regression `pytest tests/unit -q` →
   **10,541 passed, 12 skipped, 0 failed** (baseline at WS3-D hardening acceptance:
   10,525 passed / 12 skipped / 0 failed at record date; delta = rewritten CP parity
   families + new SP-H4 evidence module); `scripts/chord-sanity-all` → **141/141**.
   One transient regression failure (`test_runtime_api_freeze_x141 ::
   test_cli_schema_snapshot_frozen`) was the unpinned CLI-schema test fixture
   observing the Q2-authorised `--output` flag; resolved by the Row 2 snapshot
   update above, then re-verified in the full clean run.

6. Unexplained drift: **NONE**. Consolidated post-WS-3 re-freeze remains deferred.
   Current drift population: **18 authorised pinned surfaces** (Rows 1–14 + the 4
   D5-attributed members) + unpinned WS3-A/B/C/D/H4 surfaces recorded above.

## Consolidated re-freeze preparation reconciliation note (2026-12-15)

Recorded under AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01
(additive ledger maintenance only; manifest untouched).

1. Live recomputation (`shasum -a 256`, 2026-12-15) of all 18 drift paths, the manifest and the
   unpinned H4 surfaces confirms **zero drift since the WS3-D-H4 close-out gate record**: every
   recomputed value equals the most recent ledger-recorded resulting digest, the manifest digest
   remains `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` with 397 members,
   and `tests/golden/errors/scena_validation_error.chord` remains at `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127`.

2. **Ledger-gap correction (intermediate digest attribution).** The WS3-D-G3 close-out §1 table
   recorded resulting digests for four of the six pinned files modified in the WS3-D implementation
   phase but omitted `chord/parser/ast.py` and `chord/ir/builder.py`, both of which carry WS3-D
   authorisation rows ("New row (WS3-D)") with pre-edit baselines `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8`
   and `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e`. The missing resulting
   digests are recorded here:

   | File | Pre-edit (WS3-D baseline) | Resulting digest (WS3-D D5) | Attribution |
   |---|---|---|---|
   | `chord/parser/ast.py` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` | `33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b` | WS3-D D5 Option B: `outputs` attribute on `ScenaDecl` + ordered body entry + `visitScenaOutputsField` visitor (authorisation row "New row (WS3-D)"); implemented in commit `12e9ceee` ("WS3-D D5: declarative Scena-level composition output (Option B)") |
   | `chord/ir/builder.py` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` | WS3-D D5 Option B: `outputs` section dispatch in `build_scena_ir` + `_determine_scena_block_presence` enumeration + output-map lowering to `ValueIR` (authorisation row "New row (WS3-D)"); implemented in commit `12e9ceee` |

   Both resulting digests were verified live against the committed HEAD working tree at
   recomputation. The gap was one of recording, not of authority or drift: the lockdown failing-path
   population at every subsequent gate (16 → 18) already contained both paths, and the path-level
   reconciliation claims at WS3-D-G3 close-out and H4 close-out remain correct. With this note,
   every one of the 18 drift paths has a complete frozen-baseline → current-digest chain recorded
   in this ledger. Status of both paths remains **AUTHORISED, PENDING CONSOLIDATED RE-FREEZE**.

---

## CONSOLIDATED WS-3 RE-FREEZE GATE RECORD (2026-12-15) — EXECUTED, LOCKDOWN GREEN

Recorded under AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01 (execution per act §§4–7;
execution record: `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-01/WS3-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md`).

The consolidated re-freeze EXECUTED within the authorised scope: **18 digest re-pins + one membership
addition** (`tests/golden/errors/scena_validation_error.chord`). No runtime, grammar, parser, fixture or
test implementation change; no remote push; all thirteen standing pauses respected.

- **Manifest digest:** `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` → **`0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`**
- **Membership:** 397 → **398**
- **Pre-edit manifest copy:** `manifest-pre-edit-copy-01.json` (same work dir); machine diff summary: `refreeze-diff-summary-01.json` (mirrors XM8-D5 exactly)
- **Lockdown:** pre-freeze 18 failed / 3 passed / 385 subtests (all 18 failing paths == XM8-D5 paths, zero unexplained) → **post-freeze 0 failed / 3 passed / 404 subtests — FULLY GREEN** (404 = 403 pre-freeze + 1 new member; the ~400 preparation estimate was predictive)
- **Battery:** unit regression 10,541/12/0 (exact D3 baseline, command `.venv/bin/python3 -m pytest tests/unit -q`); sanity 141/141 (`scripts/chord-sanity-all`); WS3 conformance 238/46 (13-module glob, one invocation); CP parity 18; SP-H4 6; journey 18 (14 DIRECT / 2 COMPOSED); dark-named module population 755/0 green; golden-named module population 740/1 with the single failure being the ledgered RC-WS3C-3 accepted-as-drift test (unchanged). XM8-D3's exact golden/dark invocation was not reconstructable from authoritative records (recording gap, noted in the execution record §8.3); supplementary populations executed as best-effort equivalents with no regression signal.
- **XM8-AC-01..12: 12/12 PASS.** No §9 stop condition triggered.

### Per-path re-pin table (drift classifications → RE-PINNED / FROZEN)

| # | Path | Old (frozen baseline) | New (final frozen value) | Attribution (chains in XM8-D2) |
|---|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` | Aggregate-strategy; C-7a |
| 2 | `chord/ir/builder.py` | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` | Aggregate (A2); WS3-D D5 |
| 3 | `chord/parser/ast.py` | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` | `33b2fe43a95f4a262eedbd02e3eb70ee15310566539da2252b822e95993e224b` | Aggregate (A3); WS3-D D5 |
| 4 | `chord/parser/generated/ChordParser.py` | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` | `dbaaa60f3ec61bcce4f8f73f903dd7206a78b15d084cbf8300e8adfb82513419` | Aggregate (A4); WS3-D G3 regen |
| 5 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `b87107dc707aa2b0e8fe41984bbeed68de10c391692cf153294c47d87484a417` | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` | WS3-TRANSITION §4; ECOS-F-8/WS-4 lineage |
| 6 | `tests/golden/errors/ir_error.chord` | `15f1e03b6f347a0bfbbd259a7bbca3bca9a9e467ce6a4aab96cde117e6b3605e` | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` | Fixture-corpus B1; six-entry act B1 |
| 7 | `tests/golden/errors/ir_error.json` | `62ba34b33ebeaf5e667ea26abf95b23331fef491c6cc0bfb559bc65b2b4c4314` | `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42` | WS3-TRANSITION §3 C1 |
| 8 | `tests/golden/errors/validation_error.chord` | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` | Fixture-corpus B2; six-entry act B2 |
| 9 | `tests/golden/errors/validation_error.json` | `7b38ca108c0e1632957f62d32d509f47a077e8aa0ff8b565a339ef0f3f342735` | `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386` | WS3-TRANSITION §3 C2 |
| 10 | `chorais/runtime/stage_executor.py` | `ad3d9aeef5a9f83db484e280c57218d86ebd7c368ffad58351ffee6020b84174` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | WS3-A; WS3-C; WS3-D D2/D4/D5 |
| 11 | `chorais/runtime/runtime_classes.py` | `9891005acdb9c1215ee901cdefec62806e0fb52997c4e88227a1ca292c1643bc` | `050f1b1c64d2ca554fff16e9272fa0f45b94a5be18c47e89a6d8398d559042f6` | WS3-A §4.5 |
| 12 | `chord/bootstrap/run_chord.py` | `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178` | `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916` | WS3-A AD-16; WS3-D D3 |
| 13 | `chorais/runtime/context_builder.py` | `90fc99742f0dae84780223784bfda66389a97ee3e953095be7503bb4b4b845c9` | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` | WS3-C |
| 14 | `chorais/scena/ast.py` | `e18a93a4a960f8bea1173df023d761632ade9df659db23c57aa60729ffa0b331` | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` | WS3-C; WS3-D D5 |
| 15 | `chord/bootstrap/chord_to_scena.py` | `1e7863b68d3142766ea564ef0dfef31ea923ed3054599de43f5db646b528c502` | `fc3ec6161f01315416185788814946f84bb7c95598e781dc6568578f3176e9e1` | WS3-D output determination G3 |
| 16 | `chord/cli.py` | `f55215eca71061011a301e91303ac1bfccb92d0178ac3fb4e0c95e5b05152725` | `383526505816a49b9761782763117faf7f8432a0da95c9e8148dd3ecec63af39` | WS3-D-OUTPUT-01 §12; H4 Q5 |
| 17 | `chord/ir/types.py` | `e6180c0795c114514aac71e015e77dd352bc76c0352dba35f7bb1479094bb107` | `1bf012689caee1b6d512c99f016376f7469e3fbc376faed38e6d5569163c81a9` | WS3-D output determination §2 |
| 18 | `chord/parser/generated/ChordVisitor.py` | `87f3a29ef08d1cd7788b2d7bf28d930be02e97fd8102d7dfb60cf2f9042ecfe7` | `d75fff33c7a6294f0f9a8e63da1e38f3fcbe63bcf3da5f3e127d721d9174d7dc` | WS3-D output determination §2/§5 |
| + | `tests/golden/errors/scena_validation_error.chord` (ADDED) | — (not previously a member) | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` | WS3-TRANSITION §3 C3 (XM8-D4) |

### Notes

1. **Supersession:** this consolidated re-freeze supersedes and completes the deferred six-entry
   re-freeze population of AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01
   (A1–A4 runtime/parser files, B1–B2 golden-error fixtures); all six paths are re-pinned at their
   final post-WS-3 digests above, and the act's recorded stop at §4.3 is resolved by this execution.
2. **ChordLexer digest-identity:** `chord/parser/generated/ChordLexer.py` was verified digest-identical
   to its frozen value throughout the WS-3 era and was NOT re-pinned; its manifest entry is unchanged.
3. **New member digest-collision observation (benign):** the added `scena_validation_error.chord`
   digest equals the OLD frozen value of `validation_error.chord` (deliberate byte-identical creation,
   WS3-TRANSITION §3 C3). After re-pinning, no two manifest entries share a digest value; the act's
   membership rules (path not already a member; no duplicate membership) are satisfied.
4. **Status change:** all 18 paths move from AUTHORISED, PENDING CONSOLIDATED RE-FREEZE to
   **RE-PINNED / FROZEN**; the ledger's drift population is now zero. XM8 lockdown is fully green at
   the final manifest digest. Historical entries above are preserved unchanged.
