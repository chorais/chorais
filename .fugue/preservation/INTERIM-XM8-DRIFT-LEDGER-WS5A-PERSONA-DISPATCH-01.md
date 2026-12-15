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

## Drift row 1 — chord/ir/effective_builder.py (Phase P1, carriage D1)

- **File**: `chord/ir/effective_builder.py`
- **Original (pre-edit) digest**: `54cf3c6999a05187a3244e9f040a9338e515ddee4c7d656f96a8d81a770d6855` (matches manifest)
- **Authorising provision**: certified-surface disposition §3.3 surface schedule row "`chord/ir/effective_builder.py` — Authored persona carriage"; disposition D-7 (WS5-A behavioural implementation authorised within approved surfaces); parent commission §5 (authored persona carriage) and supplementary commission §11 Phase P1
- **Exact intended modification**: additive carriage of authored persona identity into persona-kind stage invocation rows during lowering — a new module-level reserved key `__ws5a_authored_persona__` attached as a `MapIR` entry in `InvocationIR.arguments` (name + version copied verbatim from the unique matching authored `PersonaIR` in `file_ir.personas`); exactly-one name match enforced with loud `PersonaCarriageError` (new additive `EffectiveIRBuilderError` subclass) on zero or multiple matches or on reserved-key collision; `stage.parallel_actions` rows untouched (PA-21 parallel boundary); no other behaviour changed
- **Status**: AUTHORISED, PENDING CONSOLIDATED WS5-A RE-FREEZE
- **Recorded**: 2026-12-15, before modification
- **Post-edit digest (verified)**: `a9db83a3384bc97c3ef1e2c6aa09ea0fbc76379fe01deebaff726609d76be365` — XM8 lockdown re-run after the D1 carriage edit and after sanity 141/141, lowering unit suites 82/82, golden+dark 650+14 subtests green, full unit 10,541/12/0 (baseline-exact): 1 subfailure = THIS row only (`chord/ir/effective_builder.py`); 403 other subtests MATCH; no unexplained drift (§7.2 reconciliation clean)
