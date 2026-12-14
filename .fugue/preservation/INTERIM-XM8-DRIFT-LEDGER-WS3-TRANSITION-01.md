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

## Destination

Consolidated post-WS-3 re-freeze (disposition §9): one preservation package including aggregate-strategy
modifications, C-7a correction, D-REQ-1 fixture changes, C1–C2 companion corrections, C3 membership
addition, the three authorised fingerprint values, WS-3 modifications to protected surfaces, and any
additional independently authorised changes — every population retaining its original attribution —
returned for a separate Authority re-freeze act. No automatic re-freeze authority.
