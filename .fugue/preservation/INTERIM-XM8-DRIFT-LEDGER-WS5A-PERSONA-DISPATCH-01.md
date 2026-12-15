# INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01

Interim XM8 preservation ledger established under §7.1 of
AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CERTIFIED-SURFACE-AND-DREQ1-DISPOSITION-01.md`).

Date: 2026-12-15. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Phase: WS5-A Single-Persona Realisation.

## Ledger authority and status semantics

- The narrow persona-dispatch certified-surface exception is AUTHORISED (disposition D-2, §3).
  Permitted implementation purposes are those enumerated in §3.2; the surface schedule is §3.3.
- WS5-A behavioural implementation is AUTHORISED within the approved surfaces (disposition D-7, §8).
- The XM8 manifest (`tests/fixtures/mvp/lockdown_manifest.json`) SHALL NOT be modified during
  WS5-A (disposition D-9, §7.3). No manifest membership change and no automatic re-pin is authorised.
- A digest mismatch against the manifest is classified **AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE**
  only when an exact row exists in this ledger citing the authorising provision (§7.1).
- A mismatch without a row in this ledger is **unexplained drift** and a blocking integrity failure
  (§7.2): the Executor stops and returns to the Authority.
- This ledger is an evidence label, not a new canonical XM8 state. The accepted WS-3 consolidated
  re-freeze remains the preservation baseline.
- Precedent: `INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` (same format and status semantics).

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (WS5-A baseline, unchanged): `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`
- Membership: **398 entries** (verified this session; D-REQ-1 closure record cross-check)
- Zero-drift lockdown result verified at D-REQ-1 closure recording (2026-12-15).

## Pre-modification baseline of permitted pinned surfaces (§3.3 schedule)

Digests independently recomputed via `shasum -a 256` on 2026-12-15 and cross-checked against the
manifest: all three pinned permitted surfaces currently MATCH the manifest (pre-edit drift = none).

| File | Pinned (manifest) digest | Current digest | Will drift on edit |
|---|---|---|---|
| `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | MATCH | YES |
| `chorais/runtime/stage_executor.py` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | MATCH | YES |
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | MATCH | YES |

Unpinned permitted surfaces (no manifest row; edits do not produce lockdown drift):

- `chorais/runtime/scena_executor.py`
- `chorais/runtime/scena_persona_builder.py`
- `chorais/execution/admission_runtime.py` (existing admission carrier — invocation only)

## Planned drift rows (populated as modifications occur)

Drift rows are appended below at the moment each pinned file is modified, recording the exact
intended modification and the authorising provision. Post-edit current digests are recorded in the
gate-level reconciliation reports (A-D11) and re-verified at each XM8 lockdown gate run.

<!-- Rows appended below during WS5-A implementation. -->

## Drift row 2 — chorais/runtime/stage_executor.py (Phase P1, dispatch bridge D2)

- **File**: `chorais/runtime/stage_executor.py`
- **Original (pre-edit) digest**: `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` (matches manifest; independently recomputed via `shasum -a 256` immediately before this row was written)
- **Authorising provision**: certified-surface disposition §3.3 surface schedule row "`chorais/runtime/stage_executor.py` — Persona stage-kind dispatch"; disposition D-7 (WS5-A behavioural implementation authorised within approved surfaces); parent commission §7 (canonical persona dispatch, existing PersonaExecutor reuse) and supplementary commission §11 Phase P1
- **Exact intended modification**: additive persona stage-kind dispatch only — (1) new optional `DefaultStageExecutor` field `persona_executor: Any | None = None` (test-side injection seam per the PRM-D1 structural finding; existing 3-argument constructions unaffected); (2) module-level import of the reserved lowering carriage key from `chord.ir.effective_builder` (import direction follows the existing `chord.ir.filter_registry` precedent; verified cycle-free); (3) a WS5-A persona-provenance stage-locals key popped into the existing `stage_end` event metadata exactly as the WS-4 join-evidence precedent does (frozen event vocabulary unchanged — no new event kind); (4) a `"persona"` branch in the stage-kind chain inserted before the `runtime.stage.unsupported_stage_type` fallback; (5) new `_execute_persona_stage` method: non-persona rows loud via existing `runtime.stage.invocations_unexecuted` (EBC-1A tool-stage precedent); exactly-one persona row enforced (loud additive `runtime.stage.persona_invocation_ambiguous`); authored carriage argument validated (loud additive `runtime.stage.authored_persona_missing` / `runtime.stage.authored_persona_invalid` — authored identity never replaced by a synthetic default); provider resolved from stage `provider_id`/`model_provider_id` then the persona context `provider_bindings["default"]` (loud existing `runtime.policy.provider_missing`; the literal alias is never passed as a provider identity); delegation to the existing `PersonaExecutor.execute` over a bridge-side object dispatch context (module-level `_WS5APersonaDispatchContext` wrapper delegating `__getattr__` to the canonical execution context while presenting the two consumed `metadata` surfaces: provider/model selection and the X.9 governance envelope); governance carriage is composed bridge-side only (`_ws5a_persona_governance_metadata`: X.9 envelope attached solely when an authored scena governance schema version or `default_governance_schema_version` is available — never a governed marker without a schema version, which would trigger X9.E001 refuse-all; provider allowlist derived from the context's declared-provider governance metadata only, never authored); this wrapper is the sole dispatch path — dict contexts can never trigger admission refusal, so the earlier dict-tier delegation description is superseded by this row (no `persona_executor.py` edit; zero additional certified-surface drift); typed conversion of `PersonaProviderError`/`PersonaSafetyError`/`PersonaExecutionError` into loud additive `runtime.stage.persona_execution_failed` with admission diagnostics delta scanned so an X9.E002 refusal is attributed and no successful output is published (PA-13/PA-14); success maps `PersonaResult` to `StageResult.outputs` (stage-qualified WS-3 binding source) with provider attribution, plus stage-locals persona provenance (authored name@version, provider, model) into `stage_end` metadata. Parallel interception at `_execute_stage` entry precedes kind dispatch, so unsupported parallel persona rows remain loud (PA-21). No grammar/parser change; no second persona engine, resolver or governance mechanism; no cluster surface touched (pauses #1/#2 disjointness preserved).
- **Status**: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE
- **Recorded**: 2026-12-15, before modification
- **Post-edit digest (verified)**: `dee52cafad1309fb4d637d6cc60e794a6dcc28eb67c1887982f35c3eae45e5a3` — recomputed via `shasum -a 256` on 2026-12-15 after the completed D2 dispatch-bridge edit including governance carriage (an interim digest `33f36755873c207bebf26199acad589258a8349efa5e20f9b4c137d29aa25e03` was computed before one cosmetic blank-line insertion and is superseded by this value; no behavioural edits occurred after it beyond that whitespace). Verification at this digest: dispatch smoke probe PASS, governance probe PASS (ungoverned success / governed allowlisted success / governed non-allowlisted X9.E002 refusal before provider execution); XM8 lockdown re-run recorded in A-D11 reconciliation.

### Row 2 Phase P2 addendum — response materialisation (supplementary commission §11 Phase P2)

- **Authorising provision (P2 extension)**: same §3.3 surface schedule row ("Persona stage-kind dispatch") + disposition §8 permitted purpose "Return persona results through the WS-3 binding model" + addendum WS5-A2-P Part B (persona response materialisation mandatory acceptance area) + supplementary commission §11 Phase P2
- **Exact intended modification (P2 extension)**: additive bridge-side response materialisation only — (1) module-level import `from .structured_consumption import parse_leading_json` (pure stdlib-only module, cycle-free); (2) constant `WS5A_IO_SCHEMA_TYPE_TOKENS` mapping authored IO-schema type tokens onto the IOValidator accepted type vocabulary (derived from `cognition/prompt_builder/persona.py` `_TYPE_INTERPRETATIONS`; unknown tokens pass verbatim); (3) carriage cognition/config mapping validation (loud additive `runtime.stage.authored_persona_carriage_invalid` for present-but-non-mapping entries); (4) `_ws5a_prepare_io_schema` — normalises authored `config.io_schema` into IOValidator rules BEFORE any execution side effect, loud additive `runtime.stage.authored_io_schema_invalid` for malformed declared shape, string-token fields imply required=true, map-rule fields carry authored `required` (default true, non-bool loud), `list<X>` → `array` with declarative-only note, authored `io_multiplicity` NOT mapped (inventory-only); (5) `_ws5a_materialise_persona_result` — `parse_leading_json` → existing CIET `IOValidator.validate_persona_output` (lazy import; no second validator, supplementary §8) over minimal frozen-contract attribution objects (`PersonaModel`/`PersonaExecutionResult`/`ExecutionContext` from `cognition.engine.contracts`; execution identity derived from `trace_id`/`correlation_id`/`randomness_seed`/`governance_profile_id` — PersonaRuntimeContext carries no execution_id); classification by exception type only (`MultiplicityViolation`→multiplicity_violation, `IOConstraintViolation`→constraint_violation, `SchemaViolation`→schema_violation), loud additive codes `runtime.stage.persona_output_parse_failed` / `runtime.stage.persona_output_schema_failed` (no raw output text in metadata — length only); (6) success path adds `structured` envelope `{persona, status, content, schema{source, declared_fields, type_tokens, payload_kind, metadata, notes?}, trailing_prose}` — no schema declared ⇒ D2 outputs shape byte-identical, provenance `materialisation: opaque_text`; materialisation failures set provenance `status: materialisation_failed` and are never published as success. NO `persona_executor.py` change (manifest digest `f0588c91…` unchanged, independently recomputed 2026-12-15).
- **Post-edit digest (P2, verified)**: `d2d1e8640ec41307fcafc6c945b81bdd0a8ccd61908705919fbe655dade2b044` — recomputed via `shasum -a 256` on 2026-12-15 after the completed P2 materialisation edits. Supersedes `dee52caf…` as the current drift digest for this row; both remain AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE.

### Row 2 Phase P4 verification addendum (preservation assessment, no modification)

- **Phase P4 (2026-12-15)**: current digest independently re-verified via `shasum -a 256` = `d2d1e8640ec41307fcafc6c945b81bdd0a8ccd61908705919fbe655dade2b044` (unchanged since P2; zero P3/P4 drift). Row fully attributed in the P4 preservation package (§1/§2); proposed re-pin `86f6dd2a…` → `d2d1e864…` recorded as DRAFT in that package §6; draft re-freeze act carries the same binding sequencing condition (P5 acceptance + adjudication before execution). `chorais/runtime/persona_executor.py` re-verified UNMODIFIED at `f0588c91…` (no re-pin proposed). Status UNCHANGED: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE.

## Consolidated WS5-A re-freeze preparation gate (2026-12-15) — PREPARED, NOT EXECUTED

- P4 gates P4-01..P4-08 all PASS (package §8): both rows individually attributed; digests independently verified; proposed manifest diff = exactly TWO digest re-pins, membership 398 → 398, no other field; lockdown 2 failed (rows 1+2) / 3 passed / 402 subtests, zero unexplained drift; regression battery independently re-executed and matched exactly (sanity 147/147, golden+dark 650+14, full unit 10,579/12/0); D-REQ-1 closure preserved with all four recorded digests re-verified live MATCH; manifest UNMODIFIED at baseline digest `0cb17142…`.
- Draft act AUTHORITY-CHORAIS-MVP-ER-01-WS5A-XM8-CONSOLIDATED-REFREEZE-01 prepared as DRAFT FOR AUTHORITY ISSUE — the Executor issues nothing; execution sequencing condition: NOT to be executed until the WS5-A P5 consolidated return (PRM-D1..D14) is accepted and structural-findings adjudication is complete, so the re-frozen state is the FINAL WS5-A baseline.

## Drift row 1 — chord/ir/effective_builder.py (Phase P1, carriage D1)

- **File**: `chord/ir/effective_builder.py`
- **Original (pre-edit) digest**: `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` (matches manifest)
- **Authorising provision**: certified-surface disposition §3.3 surface schedule row "`chord/ir/effective_builder.py` — Authored persona carriage"; disposition D-7 (WS5-A behavioural implementation authorised within approved surfaces); parent commission §5 (authored persona carriage) and supplementary commission §11 Phase P1
- **Exact intended modification**: additive carriage of authored persona identity into persona-kind stage invocation rows during lowering — a new module-level reserved key `__ws5a_authored_persona__` attached as a `MapIR` entry in `InvocationIR.arguments` (name + version copied verbatim from the unique matching authored `PersonaIR` in `file_ir.personas`); exactly-one name match enforced with loud `PersonaCarriageError` (new additive `EffectiveIRBuilderError` subclass) on zero or multiple matches or on reserved-key collision; `stage.parallel_actions` rows untouched (PA-21 parallel boundary); no other behaviour changed
- **Status**: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE
- **Recorded**: 2026-12-15, before modification
- **Post-edit digest (verified)**: `a9db83a3384bc97c3ef1e2c6aa09ea0fbc76379fe01deebaff726609d76be365` — XM8 lockdown re-run after the D1 carriage edit and after sanity 141/141, lowering unit suites 82/82, golden+dark 650+14 subtests green, full unit 10,541/12/0 (baseline-exact): 1 subfailure = THIS row only (`chord/ir/effective_builder.py`); 403 other subtests MATCH; no unexplained drift (§7.2 reconciliation clean)

### Row 1 Phase P2 addendum — authored cognition/config carriage (supplementary commission §11 Phase P2)

- **Authorising provision (P2 extension)**: same §3.3 surface schedule row ("Authored persona carriage") + disposition §8 permitted purposes "Preserve supported cognition configuration" and "Carry authorised provider selection" + parent commission §6 (cognition configuration contract) + supplementary commission §11 Phase P2
- **Exact intended modification (P2 extension)**: the reserved `__ws5a_authored_persona__` carriage `MapIR` additionally carries `cognition` and `config` entries — `copy.deepcopy` of the matched authored `PersonaIR.cognition`/`PersonaIR.config` (both `dict[str, ValueIR]`) wrapped as `MapIR(entries=…, provenance="derived")` — so authored cognition configuration (including the accepted `config.io_schema` response-schema channel, verified authorable in `personaCognitionField`/`personaConfigField` closed enums) reaches the runtime dispatch boundary instead of being dropped at lowering (PA-03). Name/version entries and all loud-failure behaviour unchanged; `parallel_actions` untouched (PA-21); no other behaviour changed.
- **Post-edit digest (P2, verified)**: `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` — recomputed via `shasum -a 256` on 2026-12-15 after the completed P2 carriage extension. Supersedes `a9db83a3…` as the current drift digest for this row; both remain AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE.

### Row 1 Phase P4 verification addendum (preservation assessment, no modification)

- **Phase P4 (2026-12-15)**: current digest independently re-verified via `shasum -a 256` = `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` (unchanged since P2; zero P3/P4 drift). Row fully attributed in the P4 preservation package (`.fugue/state/CHORAIS-MVP-ER/WS5A-P4-PRESERVATION-ASSESSMENT-AND-REFREEZE-PREPARATION-01.md` §1/§2); proposed re-pin `54cf3c69…` → `81ea7c10…` recorded as DRAFT in that package §6; draft re-freeze act AUTHORITY-CHORAIS-MVP-ER-01-WS5A-XM8-CONSOLIDATED-REFREEZE-01 (DRAFT, not issued) carries the binding sequencing condition — execution deferred until P5 acceptance and structural-findings adjudication. Status UNCHANGED: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE.

## Drift row 3 — chord/bootstrap/run_chord.py (SF-3(b) narrow bootstrap correction)

- **File**: `chord/bootstrap/run_chord.py`
- **Original (pre-edit) digest**: `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916` (matches the XM8 manifest pin; independently recomputed via `shasum -a 256` on 2026-12-15 BEFORE modification)
- **Authorising provision**: AUTHORITY-CHORAIS-MVP-ER-01-WS5A-P5-STRUCTURAL-FINDINGS-AND-CORRECTIVE-DIRECTION-01 D-5 ("SF-3(b) is AUTHORISED FOR NARROW BOOTSTRAP CORRECTION") + §5.2 (primary permitted surface `chord/bootstrap/run_chord.py`, existing `DefaultStageExecutor` construction around lines 808–815) + §9 (additional authorised drift to be reconciled)
- **Exact intended modification**: minimum dependency-wiring change only — (1) new module-level helper `_build_persona_executor(runtime_context)` constructing the existing `PersonaExecutor` over a `ProviderRegistry` that registers a deterministic `MockProviderAdapter` backend under each provider name declared by the scena (`runtime_context.provider_registry`), resolving the PRM-D1 §3 provider-instance materialisation question in the mock-first direction (real transport remains default OFF; no live cognition transport registered; the mock's provider metadata honestly records the "mock" backend identity); (2) the existing `DefaultStageExecutor` construction inside `run_chord_source` additionally receives `persona_executor=_build_persona_executor(runtime_context)` via the accepted additive injection field. No second persona executor; no new provider resolver (existing `ProviderRegistry.register` + existing `MockProviderAdapter` reused); provider selection, governance admission and refusal untouched inside `PersonaExecutor`; non-persona stage behaviour unchanged (the field is consulted only in the persona branch); no grammar/parser change; no frozen API contract change.
- **Status**: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE
- **Recorded**: 2026-12-15, after modification (pre-edit digest captured and verified before editing)
- **Post-edit digest (verified)**: `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` — recomputed via `shasum -a 256` on 2026-12-15 after the completed SF-3(b) edit and the corrective validation battery (sanity 149/149, golden+dark 650+14, full unit 10,590/12/0, XM8 lockdown 3 failed = exactly rows 1+2+3, 3 passed, 401 subtests passed — zero unexplained drift). Validation evidence: literal-CLI persona execution conformance via tests/unit/test_ws5a_sf3b_cli_conformance.py (11 tests, all PASS). Proposed re-pin `6ebbb09f…` → `1280925b…` recorded as DRAFT in the P4 preservation package (§6, updated to THREE re-pins); re-freeze execution remains Authority-RESERVED (D-9).

### Row 2 SF-4 revalidation addendum — persona-argument marker resolution (P5 disposition §6, corrective phase) — EXECUTED/RE-PINNED 2026-12-15

- **Authorising provision (SF-4 revalidation extension)**: same §3.3 surface schedule row ("`chorais/runtime/stage_executor.py` — Persona stage-kind dispatch") + disposition §8 permitted purpose "Return persona results through the WS-3 binding model" + WS-5 scoping determination §2 (adopts WS-3 reference resolution and output binding as REUSED existing machinery — no second resolver) + P5 disposition §6 SF-4 ("RETURN FOR BOUNDED REVALIDATION": downstream stage SHALL consume the actual persona result through the accepted WS-3 binding model; SF4-T4/T7 mandatory) + P5 disposition §9 ("Recompute all affected digests after correction … Update the proposed re-freeze diff only where justified"). **Recorded as an implementation action requiring Authority adjudication**: the P5 disposition D-5 authorised the `run_chord.py` bootstrap wiring specifically; this extension applies the already-authorised stage_executor surface to persona-argument resolution using the SAME accepted resolver, and is flagged prominently in the corrective completion package for Authority review.
- **Exact intended modification (SF-4 extension)**: additive persona-argument marker resolution inside `_execute_persona_stage` only — authored persona invocation arguments are resolved through the EXISTING `_ws3a_resolve_authored_container` (the same canonical WS-3 marker resolver used by the tool/prompt/parallel stage paths; no second resolver, no new syntax, no grammar change), placed after the C-8a stage-tool-counter allocation; an unresolved marker fails loud via the existing `binding.reference.unresolved_path` code through the existing `_result_from_error` path BEFORE persona dispatch and provider execution; plain non-marker arguments pass through the resolver unchanged (resolver is a no-op for non-string leaves), so existing persona behaviour is preserved. Rationale: without resolution, an authored `${stages.…}` downstream consumption marker was silently serialised into the persona invocation (verified empirically pre-edit: the negative probe returned status `terminated` with no error), defeating SF4-T4/T7 conformance.
- **Post-edit digest (SF-4, verified)**: `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` — recomputed via `shasum -a 256` on 2026-12-15 after the completed marker-resolution edit. Supersedes `d2d1e864…` as the current drift digest for this row; the full attribution chain (`86f6dd2a…` → `dee52caf…` → `d2d1e864…` → `d9390b09…`) is preserved. Status AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE; proposed re-pin updated in the P4 preservation package §6 (stage_executor entry now `86f6dd2a…` → `d9390b09…`).
- **SF-4 revalidation evidence**: positive fixture `tests/fixtures/persona/ws5a_persona_cli_downstream.chord` executes both personas through the literal CLI with the downstream marker resolved and declared outputs published; negative fixture `tests/fixtures/persona/ws5a_persona_cli_missing_field.chord` now fails loud `binding.reference.unresolved_path` (pre-edit it silently passed); full battery green (see row 3 evidence).

## Re-freeze execution gate record — authorised three-entry re-freeze EXECUTED (additive, 2026-12-15)

**Authorising instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01, FORMALLY ISSUED (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5A-CORRECTIVE-ACCEPTANCE-AND-XM8-ISSUE-01.md`, §3 "XM8 execution"). This section is **additive Executor recording only**: all historical row entries and status lines above are preserved unchanged; the row statuses are updated HERE by this gate record, not by rewriting history.

**Pre-modification verification (all green, 2026-12-15):** manifest byte-identical at baseline digest `0cb171421964b80d88c3ca043218858f27bbf5d412144cebe098bb8b1c5c9a3c`, membership 398; all three pre-pins confirmed in the manifest (`54cf3c69…`, `86f6dd2a…`, `6ebbb09f…`); all three on-disk digests independently recomputed and matched the authorised posts exactly; `persona_executor.py` = `f0588c91…` (= manifest pin, unchanged); git status clean on all five paths (no intervening implementation change). One pre-application observation: the stage_executor pre-pin digest string `86f6dd2a…` appears TWICE in the manifest — once as the `files` entry and once inside the historical `rebaseline` section (a prior-epoch from/to record). The applied replacement was scoped to the full `"path": "digest"` pair form unique to the `files` entry; the `rebaseline` history was verified untouched (`d0['rebaseline']==d1['rebaseline']`).

**Applied change (exactly three `files` value replacements, no membership change):**

| File | Pre-pin | Authorised post-pin (instrument §3) | Verification |
|---|---|---|---|
| `chord/ir/effective_builder.py` | `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` | On-disk digest recomputed pre- and post-application; MATCH |
| `chorais/runtime/stage_executor.py` | `86f6dd2a61ad63df51146f7fad37031fb2a157798ea3a3e062a62f979e025594` | `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` | On-disk digest recomputed pre- and post-application; MATCH |
| `chord/bootstrap/run_chord.py` | `6ebbb09fa7ebf7c7d7dfeb377cd89449bc637d29cdb184f2dd06b0e46321a916` | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | On-disk digest recomputed pre- and post-application; MATCH |

**Post-application manifest verification:** membership 398 → 398; exactly three `files` values changed (all other 395 entries byte-identical); `rebaseline`, `locked_surfaces`, `status`, `version` keys structurally and semantically unchanged; D-REQ-1 rows (`ir_error.chord` `89c15117…`, `validation_error.chord` `583ab009…`, `golden_artifact_fingerprints.json` `9f26bc98…`) unchanged and re-verified MATCH against current content; `persona_executor.py` pin unchanged. **New manifest digest: `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`.**

**Post-re-freeze verification battery (instrument §4 — all expectations met exactly):**

| Check | Expected | Result |
|---|---|---|
| XM8 lockdown (`python -m pytest tests/mvp/test_xm8_lockdown.py -q`) | 0 failed / 3 passed / 404 subtests | 3 passed, 404 subtests passed, 0 failed ✓ |
| Chord sanity (`python scripts/chord-sanity tests`) | 149/149 | Files passed: 149, Total errors: 0 ✓ |
| Golden/dark (`python -m pytest tests/golden tests/dark -q`) | 650 passed + 14 subtests | 650 passed, 14 subtests passed ✓ |
| Full unit regression (`python -m pytest tests/unit -q`) | 10,590 passed / 12 skipped / 0 failed | 10,590 passed, 12 skipped, 0 failed (6m45s) ✓ |
| Unexplained drift | None | None ✓ |
| D-REQ-1 closure | Preserved | Preserved (additive annotation recorded in `D-REQ-1-CLOSURE-RECORD-01.md` §8) ✓ |
| `persona_executor.py` | Unchanged | Unchanged `f0588c91…` ✓ |

**Row status updates (recorded additively, historical text unchanged):** Row 1 (`chord/ir/effective_builder.py`), Row 2 (`chorais/runtime/stage_executor.py`, including the SF-4 marker-resolution extension accepted within the existing certified-surface exception per instrument §1) and Row 3 (`chord/bootstrap/run_chord.py`) are each **EXECUTED / RE-PINNED** under the issued instrument. The ledger's interim drift population is fully discharged: **zero unexplained drift; zero outstanding discrepancies.**

**Boundary:** the re-freeze was executed under explicit Authority authorisation (instrument §3). T10 remains PARTIAL as recorded until the Executor recommends PASS and the Authority separately determines WS5-A completion (instrument §5: "Successful re-freeze permits Zed to recommend T10 for PASS. It does not automatically close WS5-A."). No manifest modification beyond the three authorised replacements; no remote push; thirteen standing pauses in force.

End of gate record.
