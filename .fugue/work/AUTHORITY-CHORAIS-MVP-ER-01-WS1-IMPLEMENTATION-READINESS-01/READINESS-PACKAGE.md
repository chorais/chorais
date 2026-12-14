# AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01 — READINESS-PACKAGE

- Programme: Chorais MVP Execution Realisation
- Tranche: CHORAIS-MVP-ER-01
- Workstream: WS-1, Chord and Chorais Execution Alignment
- Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01
- Status: COMPLETE · AWAITING AUTHORITY REVIEW
- Date: 12 December 2026
- Implementation authority: NONE (read-only investigation + decision-preparation; no production code, plugin, test or registry machinery modified or created)
- Baseline: chorais `main@5ddbb88c` unchanged; `tests/unit` untouched
- Consumed records (by reference): consolidated ratification + tranche opening (`.fugue/history/CHORAIS-MVP-ER/programme-history/`), CS-DETERMINATION (`.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-DETERMINATION-COMMISSION-01/CS-DETERMINATION.md`), promoted audit (`…/CHORAIS-MVP-ER-01/audit/AUDIT-PACKAGE.md`), promoted preimplementation decision package (`…/preimplementation/DECISION-PACKAGE.md`)
- Method note: investigations in D2/D3/D4/D6 were executed this session by four independent read-only code investigations with line-level re-verification against the working tree (except findings explicitly marked *audit-cited*). Sub-agent findings are Executor evidence, not authority.

## Final Readiness Determination

**READY WITH CONDITIONS.**

The WS-1 implementation commission can be drafted now. Before it is issued, two narrow Authority decisions are required (A-1, A-2 in D11/D12), and the commission text must carry the conditions and stop conditions in D7/D8. No further architectural investigation is required.

---

## D1 — CS-B Authority Ratification Record

**Recorded.** `AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01` filed verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/` (2026-12-12): CS-B BOUNDED CERTIFIED-SURFACE EXTENSION RATIFIED; grant CS-P1..CS-P5; fail-closed exclusion list; binding gates; no pause lifted. Ratification §13 condition **C-2: SATISFIED**. State domain updated (C-2 → SATISFIED); registry refreshed at write point 455.

**Determination outcome updating the grant (from U-2, D3):** CS-P4 (conditional `chorais/execution/hub.py` contact) **falls away** — hub contact is not required (U2-A). This narrows, not amends, the ratified grant: CS-P4 was conditional on U-2 by its own terms. The permitted-surface schedule in D5 records CS-P4 as DETERMINED NOT REQUIRED.

## D2 — U-1 Version-Carrier Realisation Decision

**Classification: CLOSED** — the D9 mechanism is demonstrably constructible through supported Python packaging, verified by live runtime checks on the repo's `.venv` (Python 3.12.16) and CPython 3.10 stdlib source (`requires-python = ">=3.10"`, `pyproject.toml`).

**Established facts (line-cited):**
- The extension-tier version gate already exists at `chorais/execution/admission.py:555–565` (`RegistryExtensionLoader._load_entry_point`, class at `:394`; group scan `:515–541`; per-entry-point fail-closed collection `:716–724`); identical fail-closed gate in the category tier at `:902–914` (with the "A3-A REMOVED" no-fabrication note). Declared versions flow into `_entry_point_versions` (`:428`, property `:481–484`), the security-gate payload (`:575`, `:582`) and the registry-entry payload (`:662`).
- **Critical empirical fact:** stock `importlib.metadata.EntryPoint` objects carry **no** `version` attribute (verified live: `hasattr(ep, 'version') == False`). The current sourcing expression `getattr(ep, "version", "")` at `admission.py:558`/`:908` is therefore **unsatisfiable by any real distribution** — every real distribution is refused by design today, codified in the real-wired test `tests/unit/test_ecosd_plugin_substrate_real_wired.py:153–179` ("no dist-info version carrier is defined… admission now refuses them fail-closed").
- **Constructible carriers (stdlib, zero packaging invention):** (1) entry-point **name** may encode `Name@Version` (e.g. `probe@0.1.0`) — entry-point names are free-form keys; the parser and exact-match inconsistency guard already exist (`chorais/core_identity.py:149–164` `split_name_and_version`, `:114–119` `resolve_identity_version`); (2) `EntryPoint.dist` (stdlib `importlib.metadata`, present across the entire Python ≥3.10 floor, verified on 3.10 stdlib source and 3.12 live) exposes the **supplying distribution's** `.name` and `.version` — strictly more precise than `importlib.metadata.version(dist_name)` and without its `PackageNotFoundError` failure mode.
- Manifest side is already complete: `PluginManifest` has **mandatory `version`** (`chorais/execution/plugin_manifest_contract.py:72–95`, non-empty enforced `:91–95`; admissibility re-check `:109–112`); runtime-vs-manifest exact reconciliation already exists (`assert_manifest_authoritative`, `:123–150`, exact version compare `:138–141`); `admit_plugin` realises version-carrying `PluginIdentity` and stamps `PluginOrigin.plugin_version` on every registry object (`chorais/execution/plugin_admission.py:323–365`, `:282–320`). Distribution cross-validation does **not** exist anywhere in the pipeline today (zero `importlib.metadata.version()` calls in `chorais/` — grep-verified; recorded at promoted `DECISION-PACKAGE.md:339`).

**Proposed mechanism (recommended):**
1. **Declared version**: entry-point name in group `chorus.providers` encodes `probe@0.1.0` (parsed by `split_name_and_version`).
2. **Distribution cross-validation**: `ep.dist.version` must exactly string-equal the declared version (`ep.dist.name` identifies `chorais-probe`).
3. **Manifest agreement**: mandatory `PluginManifest.version` must exactly agree (existing `assert_manifest_authoritative`).
4. **Failure behaviour**: any missing/inconsistent version raises `RegistryIdentityVersionError` inside the existing per-entry-point try block → collected in `_load_errors` → the entry point never registers; no default, no aliasing, no silent fallback (fail-closed, per-entry-point, no partial state). Manifest disagreement raises `ManifestAuthorityError`; `admit_plugin` is transactional fail-before-write.

**Required implementation surfaces:** the sourcing expressions at `admission.py:558` and `:908` only — both inside the XM8-pinned extension tier already granted by CS-P3 under ONE re-freeze event. `core_identity.py`, `plugin_manifest_contract.py`, `plugin_admission.py`: no change expected. Pinned status verified: `chorais/execution/admission.py` is in the XM8 lockdown manifest (`tests/fixtures/mvp/lockdown_manifest.json`, 397 entries, enforced by `tests/mvp/test_xm8_lockdown.py:45–72`).

**Tests:** extend `tests/unit/test_ecosd_plugin_substrate_real_wired.py` additively (its `_RealInstalledDistribution` harness `:118–142` installs genuine dist-info and drives the real `importlib.metadata` path with zero mocking): (a) declared == `dist.version` == manifest → admitted; (b) declared ≠ `dist.version` → collected fail-closed `RegistryIdentityVersionError`, nothing registered; (c) manifest disagreement → refused; existing versionless-refusal tests (`:153–179`, `:193–210`) must keep passing. The module docstring's claim-boundary sentence (`:20–25`) requires an additive amendment when the carrier lands.

**D9 conflict check:** none — the mechanism satisfies every ratified D9 requirement (explicit declared version, distribution cross-validation, manifest agreement, exact-match, fail-closed, no aliasing). No amendment request. The code amendment required is exactly the modification CS-P3 already authorises.

**Authority clarification required (non-blocking, to pin in the implementation commission):** the ratified D9 text requires "an explicitly declared version on the plugin entry-point declaration" without pinning whether *declaration* means (a) the packaging entry-point declaration itself (satisfied only by the `Name@Version` name encoding) or (b) the manifest declaration (satisfied by mandatory `PluginManifest.version`). **Recommended:** adopt BOTH — name-encoded declaration as the entry-point-declaration reading, manifest version as the manifest-agreement leg, `ep.dist.version` as the distribution-metadata leg; all three exact-match. Alternatively (b)-only is also stock-constructible. The Authority should pin the reading in the implementation commission; both reconcile identically.

**Residual mock-tolerance question (record, decide at implementation):** existing mocked suites (e.g. `tests/unit/test_registry_autoload.py:76–87`) set `ep.version = "1.0.0"` on doubles. If the sourcing expression changes to the constructible carriers, decide whether `getattr(ep, "version", …)` remains as a tolerated double-source or is removed — removal is the D9-clean option (no aliasing); retention is a test-compatibility accommodation requiring an explicit recorded exception. Recommend removal with additive mock updates.

## D3 — U-2 Registry Hub Contact Decision

**Classification: U2-A — no hub modification required.** `RuntimeRegistryHub` (`chorais/execution/hub.py:182–2959`) mediates governed registry reads (`get_entry` `:380–408`), provider resolution (`get_provider` `:1738–1763`, ADR-0104 no-synthesis degrade) and pipe/chain execution. It does **not** perform tool invocation, tool governance or tool-stage provider binding. Its consumers are the hub-mediated `ExecutionEngine` path (`chorais/runtime/execution_engine.py:70–83`) and CLI hub builders (`cli/main.py:1133–1137`, `cli/governance_utils.py:23–33`, `cli/cognition_integration.py:130–143`, `cli/exec_scena.py:66–80`) — a different, LLM-prompt-shaped executor family (`ScenaExecutor` → `ProviderInvocationEngine` → `provider_runtime.py`), not entered by the bootstrap route. `chord/bootstrap/run_chord.py` contains zero references to `RuntimeRegistryHub`/`ExecutionEngine`/`ProviderRegistry`/admission machinery (only shim-lifecycle error types at `run_chord.py:49,439`); the CLI chord path calls `run_chord_source` directly (`chorais/cli/chord_runner.py:219`).

**Consequence for the ratified grant:** CS-P4 falls away (determined not required). No hub re-freeze event is ever needed for WS-1. `hub.py` is removed from the proposed implementation modification list.

**Route map (hop-by-hop, all consumed unchanged and generically):**
entry-point discovery (`admission.py:394–753`) → admission (`admit_plugin` `plugin_admission.py:323–365` → `build_registration_entries` `:282–320` → `PluginRegistrySink.apply` `:208/220`) → Chord→Scena (`chord/bootstrap/chord_to_scena.py`) → runtime context (`build_runtime_context`, provider_registry from scena metadata, tool_registry from tool-kind stages — `chorais/runtime/context_builder.py:131–132`, `:196–219`) → stage execution (`DefaultStageExecutor._invoke_tool` `stage_executor.py:1087–1105`) → tool invocation (`DefaultToolInvoker.invoke` `tool_invoker.py:111–329`, governance preflight `:167–179` — frozen, unchanged) → provider binding (`DefaultProviderAdapter.bind_target` `provider_adapter.py:194–253`; unknown non-MCP tool id falls back to `_unbound_target` `:218–227`; known ids bind data-driven via `DefaultProviderBindingV1` `provider_binding_v1.py:102–180`) → invocation (`provider_backed_tools.py:706–721` → `:89–160`) → result propagation (normalise → validate → governance postflight → replay metadata → `ToolInvocationResult`, `tool_invoker.py:251–329`).

**Registration-plane disconnection (recorded finding):** the plugin-admission substrate has **no production consumer** — `InMemoryPluginRegistrySink` is touched only by `tests/unit/test_ecoscore_plugin_substrate.py`; the ADR-0104 resolution machinery is consumed only by tests; production capability data flows only as evaluator metadata (`hub.py:812–814`). There is **no existing bridge from plugin admission → tool-stage execution**. Admitting and resolving the probe through these planes is necessary for governance record-keeping but does not by itself connect the probe to `DefaultToolInvoker`.

**Terminal-leg blockers (returned to Authority — this is the material U-2 finding):**
- **B-1: `chorais/runtime/provider_backed_tools.py` frozen literals.** `_PROVIDER_BACKED_TOOL_SPECS` (`:13–41`, 15 hardcoded tools) is checked first (`:100–112`) — probe tool ids (`system_name`, `greet`, `read_fixture`, `delayed_echo`) fail with `runtime.tool.unsupported_capability`; handler dispatch is hardcoded `getattr(self, f"_tool_{tool_id}")` (`:149`); default registry is a fixed 3-entry set (`:681–704`). The file is not on the CS-B exclusion list and not in `api_freeze_manifest.json`, but its literals are catalogued frozen (C-8, ADR-0102 review lineage). Extending them is a frozen-surface modification requiring its own authority determination. The `registry` field is injectable (`:674`) but injection alone does not clear the L100 spec check or create handlers.
- **B-2: `chord/bootstrap/run_chord.py` XM8-pinned wiring.** `run_chord.py:672–687, 716–723` hardwire `ProviderBackedWorkspaceAdapter` unconditionally with no injection point for an alternative workspace adapter; the file is XM8-pinned (`xm8-repin-m21.py` L55–57). Any wiring change requires its own XM8 re-freeze authority event (same pattern as CS-P3). Not on the CS-B exclusion list, so in principle grantable — but it is a pinned-file change outside the CS-P1..P5 enumeration, i.e. outside the ratified CS-B letter. Per commission §7.4 this is a scope conflict to return, not to self-authorise.

**Options for the Authority (the plugin-invocation bridge decision):**
- **Option 1 (recommended for narrowness):** a **new unpinned bridge module** implementing the workspace-adapter seam for plugin-provided tools, plus a **narrow XM8 re-freeze of `run_chord.py`** limited to wiring/injection at `:672–687/:716–723`. Preserves every excluded surface untouched; one additional freeze event; keeps `provider_backed_tools.py` frozen literals untouched.
- **Option 2:** authority determination permitting bounded extension of `provider_backed_tools.py` (spec-table + handler registry made data-driven) — wider frozen-literal contact; not recommended while a seam exists.
- **Option 3:** route the probe through the MCP branch (`provider_adapter.py:212–216`, where unknown ids propagate loudly) — rejected: that is not canonical plugin participation per ratified D10 and would misrepresent the probe's governance story.

**Confidence:** High on the U2-A verdict and the route map (line-cited). Medium-high on governance acceptance of scena-declared plugin providers end-to-end (`tool_governance.py` internals not read line-by-line; acceptance inferred from data-driven policy inputs at `run_chord.py:502–514` and D10's recorded fact table). Residual uncertainty: behaviour of `_unbound_target` at invocation time (loud failure vs silent success) is unverified — if silent, the Class-B 4b loud-validation change becomes mandatory rather than conditional (D6 uncertainty note); verify-before-commission.

## D4 — U-3 Entry-Point Parity Contract

**Canonical execution boundary of record:** `run_chord_source` (`chord/bootstrap/run_chord.py:612–798`) → `DefaultRuntimeLoop.run` (`:787–792`) wrapping the governed executor/router pair (`:709–732`: `GovernorRuntime` + `_GovernedBootstrapStageExecutor` + `_GovernedBootstrapTransitionRouter` + `DefaultStageExecutor` with `DefaultToolInvoker(governance_enforcer=DefaultToolGovernanceEnforcer)`).

**Inventory (all verified live):**

| Entry point | Exists | Route (file:line) | Shared boundary | Admission/governance |
|---|---|---|---|---|
| `chord run` CLI | ✅ | `pyproject.toml:23` → `chord/cli.py:104–112` → `:527–536` → `run_test_runner_pipeline(mode="run")` → `chord/test_runner/cli.py:120` → `runtime_adapter.execute_runtime` (`chord/test_runner/runtime_adapter.py:30`) → `run_chord_source` | ✅ identical | ✅ identical + idempotent pre-staging diagnostics (`test_runner/cli.py:93–116`) |
| `chorais run` (default mode) | ✅ | `pyproject.toml:26` → `chorais/cli/main.py:141–164` → `:1009/:1040` → `run_chord_file` (`run_chord.py:801–816`) → `run_chord_source` | ✅ identical | ✅ identical; result wrapped in NatosEnvelope (`main.py:1044–1066`) |
| Programmatic `run_chord_source` | ✅ | `run_chord.py:612` (sole authority, ECOS-A AO-3 ratified) | is the boundary | reference semantics |
| Programmatic `run_chord_file` | ✅ | `run_chord.py:801–816`; pure file-read wrapper | ✅ identical | ✅ |
| Sutarti HTTP `POST /api/execute` | ✅ | `sutarti/web/api.py:547–589` (FastAPI; RBAC `Permission.EXECUTE`, `sutarti/web/authorisation.py:127`) → `SutartiRuntime.execute` (`sutarti/runtime/core.py:260`) → `_execute_via_chorais` (`core.py:484`) → `core.py:502/516` → `run_chord_file` | ✅ identical | ✅ identical + transport RBAC + `chorais_runtime_hub` availability gate (gap G-2) |
| Sutarti CLI client | ✅ | `sutarti/cli/client.py:91–105` — thin HTTP transport over the above | via HTTP | via HTTP |

**Convergence verdict:** no runtime divergence. CLI, programmatic and HTTP differ only in pre-staging (chord CLI diagnostics), post-processing (envelope wrapping, evidence persistence — `core.py:527–538` persists the same `chord_run_trace` artefact as the CLI evidence path, an explicit recorded parity intent) and transport admission (HTTP RBAC).

**Preferred WS-1 minimum achievable without excluded-surface changes: YES** — all three preferred routes terminate at `run_chord_file`/`run_chord_source`; none of the route files (`chord/cli.py`, `chorais/cli/main.py`, `sutarti/runtime/core.py`) is excluded; excluded surfaces are exercised, never modified. An SP-15 conformance test needs: the probe `.chord` composition; a test invoking `run_chord_source` directly; a test invoking `run_chord_file` / `chorais run` default mode; a test posting to a locally served `/api/execute` (server constructible via `create_sutarti_api(runtime)`, `sutarti/cli/main.py:604–607`).

**Equivalence classes (distinct, per commission §6.3):**
- **Canonical execution parity** (WS-1 binding): same probe composition → equivalent `RuntimeResult` + equivalent governance outcomes (refusals, gating, trace event kinds) across the four routes.
- **Presentation parity** (recorded, not conflated): exit codes (`chord/cli.py:538–545`), NatosEnvelope types (`main.py:1044–1050`), Sutarti `{exec_id, status, output}` wrapping (`core.py:541–550`).
- **Operational parity** (recorded): HTTP RBAC, evidence persistence equivalence.

**Parity gaps recorded (G-1..G-5):**
- **G-1:** `chorais run --mode replay` / `--envelope-in` bypasses the canonical chain entirely (`main.py:1017–1038`). SP-15 must pin to **default mode**; replay parity deferred.
- **G-2:** Sutarti hub gate — `SutartiRuntime.execute` refuses chord-file execution when `chorais_runtime_hub is None` (`core.py:290–295`) although `_execute_via_chorais` never uses the hub on that path. Availability-condition divergence, not semantic; record.
- **G-3:** failure-shape divergence — HTTP maps every failure to `{"status": "failed", "error": str(e)}` (`core.py:552–559`); typed codes/exit semantics are CLI/programmatic-only. Negative-path assertions must compare **cause**, not error encoding.
- **G-4:** `chord run` production path is the test-runner pipeline; the direct `run_chord_file` fallback fires only when the import is a Mock (`chord/cli.py:529–536`) — error handling may differ between the two; verify during SP-15 authoring.
- **G-5:** stated-history drift — governance records cite `chorais/cli/debug_cli.py:250–259` calling `run_chord_source` (ECOS-A E3); current `debug_cli.py` contains no `run_chord` reference. Debug CLI = deferred, non-canonical entry point; recorded locator stale.

**SP-15 scope pinned (for the implementation commission):** `chord run` CLI · `chorais run` default mode · programmatic `run_chord_source`/`run_chord_file` · Sutarti `POST /api/execute`. Deferred: debug CLI (G-5), ensemble onboard harness, cognition CLIs, chord-sanity/chord-test-all tooling, Sutarti CLI client (HTTP duplicate), replay mode (G-1). All negative paths in the gap table are testable without excluded-surface changes.

**Registration precondition carried to U-2:** how the probe plugin becomes invocable inside the composition is a registration/bridge concern (U-2 B-1/B-2), not an entry-point parity concern.

## D5 — Certified-Surface Permitted-Surface Schedule (Authority Class A)

Consumes the ratified CS-B grant verbatim, updated by the U-2 outcome:

| Surface | Status | Content |
|---|---|---|
| CS-P1 System Probe distribution | PERMITTED | New independently installable `chorais-probe` distribution: provider adapter on `ProviderAdapter` (`chorais/providers/adapter.py:48–54`, consumed unchanged), four declared operations, shell execution implementation, plugin manifest, D11 entry-point declaration (`chorus.providers`; probe / 0.1.0), probe-side provenance, packaged fixture content |
| CS-P2 Canonical manifest loader | PERMITTED | Minimal YAML-to-PluginManifest loader, unpinned area, feeds `admit_plugin` (`plugin_admission.py:323–365`) unchanged; grants no execution authority |
| CS-P3 Version-carrier implementation | PERMITTED | Narrow modification of `chorais/execution/admission.py` ONLY — D9 version-carrier mechanism (sourcing expressions at `:558`/`:908` per D2); exact-match fail-closed; ONE authorised re-freeze event |
| CS-P4 Conditional hub contact | **DETERMINED NOT REQUIRED (falls away — U2-A)** | `chorais/execution/hub.py` NOT to be modified under WS-1 |
| CS-P5 Additive conformance tests | PERMITTED | SP-01..SP-06, SP-08..SP-12 real-wired (no mocks for refusal/failure paths); SP-07 partially WS-3-reserved; SP-13/SP-14 specification-only; SP-15 per the D4 parity contract |

The Class-A permitted-surface list is CLOSED. Anything outside it → stop condition ST-1.

## D6 — Semantic-Fidelity Permitted-Surface Schedule (Authority Class B)

Separate, explicitly enumerated schedule for the Chord-to-runtime fidelity work. **This schedule prepares authority; it does not exercise it.** Freeze mechanism verified: XM8 lockdown manifest `tests/fixtures/mvp/lockdown_manifest.json` (397 files, byte-hash enforced by `tests/mvp/test_xm8_lockdown.py:45–72`); API export freeze pinned by `tests/unit/test_runtime_api_surface_freeze_x140.py` (incl. `capability_for_tool_id` at `:76`); last XM8 re-freeze 2026-11-25 (`.fugue/future/fcqr/AUTHORITY-AD-XM8-REFREEZE-01.md`). Every pinned row requires an XM8 re-pin authority act (freeze-path discipline, condition C-3). Grounded first in the audit's §2.1–2.2 fidelity layers and §9 D7 disposition matrix, then verified against code.

### Area 1 — Chord effective-IR materialisation (L1 carriage)

`EffectiveIRBuilder.build_scena_effective_ir` already preserves all 13 L1 fields (`effective_builder.py:3233–3262`) — the discard happens at the `ScenaAST.from_effective_ir` hop; **no change needed in `effective_builder.py`**.

| # | Path | Symbol | Current | Required (EBC-1) | Freeze | Tests |
|---|---|---|---|---|---|---|
| 1a | `chorais/scena/ast.py` | `from_effective_ir` (218–371) | Reads only stages/transitions/invocations/stage-governance/registry overlays/uses/metadata; `providers`, `memory`, `safety`, `ingress`, `allow`, `deny`, `resources`, `artifact_graph`, `governance_envelope`, `stage_order`, `concurrency_determinism`, `replay_metadata` silently dropped (audit §2.1 L1) | Per-field disposition: (a) map to runtime-consumable form, (b) carry into a recorded materialisation block with DEFERRED-AUTHORISED status, or (c) loud typed diagnostic — eliminating the silent-discard set (EBC-1A; audit §10 EBC-1(1)) | **XM8-pinned — re-pin** | Extend `test_effective_ir_to_scena_ast_x5410a1.py`: every `ScenaEffectiveIR` field present in output or mapped to a recorded diagnostic; per-field carriage fixture |
| 1b | `chorais/scena/ast.py` | metadata assembly (355–360) | Authored `providers{}`/`memory{}` scena blocks die; runtime registries source only from `metadata{}` (`context_builder.py:195–198, 223–226`) | Merge `effective_ir.providers.values`/`memory.values` into the canonical metadata keys `context_builder` already reads, with a recorded precedence rule — avoids touching `context_builder.py` | `ast.py` pinned — re-pin; `context_builder.py` untouched | Authored block reaches `RuntimeContext.provider_registry`; precedence test both directions; golden digest |
| 1c | `chorais/scena/ast.py` + new conformance record | `from_effective_ir` | `safety/ingress/allow/deny/resources/artifact_graph/governance_envelope/stage_order` silently vanish (audit §2.2 A7; D7 "minimum: LOUD") | Each field carried into the materialisation record or emits a loud typed diagnostic naming the field and its DEFERRED-AUTHORISED disposition; governance fields WIRE at earliest governance touchpoint (WS-7 sequencing) | `ast.py` pinned; disposition record NEW/unpinned | Per-field loud-diagnostic tests; disposition-table cross-check (Area 8) |
| 1d | `chorais/scena/ast.py` + `chorais/scena/canonicalisation/engine.py`, `drift_guard.py` | `from_effective_ir` / `CanonicalScena` construction (`engine.py:126`, `drift_guard.py:84`) | Authored `entry_stage` discarded at L1 (audit §2.2 A3); `CanonicalScena.entry_stage` always derived heuristically; `executable_plan._resolve_entry_stage` (`:294–300`) would honour it but never sees it | D7: `entry_stage` WIRE — "cheap, obvious semantics". `ScenaAST` gains the field; canonicalisation honours an authored value over the derive heuristic (loud on unknown stage) | `ast.py` pinned — re-pin; `engine.py`/`drift_guard.py` UNPINNED | Authored entry stage selected; loud failure on unknown; golden-regeneration evidence |

### Area 2 — ScenaAST construction (corrective hygiene)

| # | Path | Symbol | Current | Required (EBC-1) | Freeze | Tests |
|---|---|---|---|---|---|---|
| 2a | `chorais/scena/ast.py` | `_to_python_value` (17–33) | No `.parts` handler → unresolved `InterpolatedStringIR`/`HeredocIR` can leak raw into stage config (audit §2.2 A6; D7 "REALISE (corrective hygiene)"; not observed triggering in shipped examples) | Serialise `.parts` deterministically **or** raise a loud typed error naming the construct (EBC-1A) — choice per D7 corrective posture | **XM8-pinned — re-pin** | Fuzz/round-trip over unresolved interpolation/heredoc IR; no raw IR object ever in `StageAST.config` |

### Area 3 — Invocation argument carriage

| # | Path | Symbol | Current | Required (EBC-1) | Freeze | Tests |
|---|---|---|---|---|---|---|
| 3a | `chorais/runtime/stage_executor.py` | `_execute_tool_stage` argument sourcing (297–314) | Arguments come only from `config["input_bindings"]` (`:306–314`), never populated on the Chord path (`assembly_lowering.py:205–210` hard-codes `{}`); authored arguments sit in `config["invocations"]` with **zero runtime consumers** (audit §2.1 L3; §2.2 A4) | **EBC-1B**: tool stage consumes each invocation's typed `arguments` from `config["invocations"]` as the authored-argument source; `input_bindings` remain the interpolation/override layer (D7: "give tool/custom stages an invocation consumer") | **XM8-pinned — re-pin** | Extend `test_stage_executor_x542a.py`: authored arguments reach `ToolInvocationRequest.arguments` byte-identical; binding-override precedence; end-to-end Chord→invocation |
| 3b | `chorais/runtime/stage_executor.py` | `_execute_custom_stage` (183–191) | Returns `StageResult(status="success")` without executing — invocation-bearing custom stages **silently succeed without performing declared behaviour** (audit §2.2 A4) | **EBC-1A/1F** + audit §10 EBC-1(4) interim rule: emit loud typed `runtime.stage.invocations_unexecuted` when `stage.config["invocations"]` is non-empty; RETAIN WITH LIMITATION only with this loudness | **XM8-pinned — re-pin** | Tool-bearing custom stage → loud failure; genuinely declarative custom stage unchanged; golden digest for shipped examples (all custom-without-invocations per audit §2.4 — expect zero breakage, verify) |

### Area 4 — Provider selection

| # | Path | Symbol | Current | Required (EBC-1) | Freeze | Tests |
|---|---|---|---|---|---|---|
| 4a | `chorais/scena/ast.py` | tool-stage config synthesis (312–321) | `provider_id` **forced to `"default"`** whenever absent (`:318–319`); authored provider identity inside tool-call args never extracted (audit §2.1 L2; §2.2 A4 — confirmed on `basic.chord`) | **EBC-1B**: extract authored provider selection into `stage_config["provider_id"]`; fall back to `"default"` only when nothing authored | **XM8-pinned — re-pin** | Authored `provider_id` extracted; absent → `default` (back-compat); arg-level vs block-level precedence per recorded rule |
| 4b | `chorais/runtime/context_builder.py` | Provider-reference validation (253–265) | Validates only `stage.config.get("provider")`; the `provider_id` key the executor actually consumes (`:300–305`) is never validated; unknown authored providers resolve via default binding (`run_chord.py:470–472`) or fall through the adapter unbound path (behaviour unverified) | **EBC-1F**: unknown authored `provider_id` → loud failure at context build (matching the existing `ChordIRError` pattern `:261–265`) rather than silent fallback | **XM8-pinned — re-pin** | Unknown `provider_id` → loud typed error; known → binding resolves; shipped examples unaffected. *Conditional: becomes MANDATORY if U-2 residual uncertainty (unbound-target silent success) confirms* |
| 4c | `chord/bootstrap/run_chord.py` | `_to_persona_runtime_context` (464–472) | `provider_bindings` maps every registered provider name→itself plus `default`→first | **No change required** once 4a extracts authored identity — extracted `provider_id` resolves through the existing name→self mapping. Recorded to prevent scope creep | Pinned; no edit ⇒ no re-pin | Existing determinism tests |

### Area 5 — Runtime input bindings

| # | Path | Symbol | Current | Required (EBC-1) | Freeze | Tests |
|---|---|---|---|---|---|---|
| 5a | `chorais/runtime/stage_executor.py` | `_execute_tool_stage` binding resolution (306–314); `_execute_prompt_stage` (213–219) | Bindings sourced exclusively from `config["input_bindings"]` (empty on the Chord path); `${ref}` interpolation exists upstream (`effective_builder.py:1630–1667` — *audit-cited*) but binding propagation to invocations does not | **EBC-1B/1C**: authored invocation arguments (3a) become the argument source; `input_bindings` remain the propagation/override vehicle so prior-stage results flow (SP-07 partial leg) | **XM8-pinned — re-pin** | Stage-output→next-stage-argument propagation (SP-07 partial); unchanged behaviour when no bindings |
| 5b | `chord/bootstrap/assembly_lowering.py` | `_lower_node` config (205–210) | `input_bindings: {}` hard-coded; providers carried only as `model_provider_id` for prompt stages | **No change required** under the Area-3 design; recorded to prevent scope creep | UNPINNED | Existing assembly-lowering tests |

### Area 6 — Tool-stage dispatch (EBC-1D closure)

| # | Path | Symbol | Current | Required (EBC-1) | Freeze | Tests |
|---|---|---|---|---|---|---|
| 6a | `chorais/runtime/stage_executor.py` | `_execute_stage` dispatch (159–181) | `> tool` anchored stages work (`:162–163`) but no shipped example exercises the anchor; persona/cluster/memory anchors → loud `runtime.stage.unsupported_stage_type` (`:175–181`) — correct EBC-1F posture, realisation deferred (WS-5/6/3; **out of WS-1 scope**) | **EBC-1D**: RETAIN + REALISE coverage — add conformance examples exercising the `> tool` anchor end-to-end; **no executor change** | No executor edit; `examples/` unpinned | New end-to-end anchor test; doc-example determinism guard (`test_xm8_lockdown.py:74–96`) stays green |
| 6b | `chord/ir/builder.py` | Parallel/qualifier extraction (1136–1146) | `parallel_mode` stages route invocations into `parallel_actions` and clear `invocations` (`:1140–1142`); materialisation reads only `stage.invocations` → all `>parallel`/`>barrier`/`>deterministic`/`>wait`/`>aggregate`/timeout semantics die silently (audit §2.1 L2; §2.2 A5; D7 "RETAIN WITH LIMITATION for WS-1 — loud diagnostics required; REALISE in WS-4") | **EBC-1A/1F**: loud typed diagnostic when a scheduling qualifier is authored — preferred locus: IR build (`ChordIRError` naming the qualifier and its DEFERRED-AUTHORISED-to-WS-4 disposition), for earliest loudness; alternative locus: ast.py at materialisation. Zero shipped examples use qualifiers (audit §2.4) → low breakage risk, verify empirically | `builder.py` **XM8-pinned if chosen** — re-pin | Qualifier-authored source → loud failure at parse/IR; all shipped examples stay green |
| 6c | `chord/ir/types.py` | `StageIR` scheduling fields (758–794 — *audit-cited*) | Fields carried but die at the hop | No code change; covered by the disposition table (Area 8) | Pinned; no edit | Disposition-table cross-check |

### Area 7 — Unsupported-construct diagnostics

| # | Path | Symbol | Current | Required | Freeze |
|---|---|---|---|---|---|
| 7a | `chorais/runtime/stage_executor.py` | unsupported-kind pattern (175–181) | `runtime.stage.unsupported_stage_type` typed loud failure — the reference pattern | No change; reuse the pattern for 3b/6b diagnostics; pattern-conformance test for new diagnostic codes | Pinned (edit only via 3b) |
| 7b | `chorais/scena/canonicalisation/…`, `chord/validation/minor_validator.py` | `validate_minor` (:468 — *audit-cited*) | Not on the bootstrap path (only `ir_validator` + test adapter; audit §2.2 A8) | D7: "WIRE or explicit exclusion — record decision". No code change in WS-1 unless Authority directs wiring; record the exclusion in the disposition table | Record only |
| 7c | `chorais/scena/expansion/` vs `chord/expansion/engine.py` | dual expansion engines | Bootstrap uses `chorais/scena/expansion/`; `chord/expansion/engine.py` + `chord/expander.py` off the bootstrap chain | D7: "MERGE or explicit dual-role record" — **out of WS-1 scope** (separate disposition per DECISION-PACKAGE D3); record in disposition table | Record only |

### Area 8 — Semantic disposition tracking + golden/regression tests

| # | Path | Symbol | Current | Required | Freeze |
|---|---|---|---|---|---|
| 8a | **NEW** (e.g. `chord/conformance/dispositions.py` + fixture) | — | §9 audit matrix exists as prose only; EBC-1(2)/EBC-1A accounting requires a **machine-checkable** table with fate ∈ {CONSUMED, DEFERRED-AUTHORISED, REJECTED-LOUD}; unlisted construct = conformance failure (binding immediately upon ratification, DECISION-PACKAGE §4.2) | New conformance artefact carrying every executable grammar construct with its fate; a test walks the grammar's construct set against the table | NEW/unpinned |
| 8b | `tests/test_golden_runtime.py`, `tests/mvp/test_xm7_full_system_validation.py`, `tests/mvp/test_xm8_lockdown.py` | golden fingerprints | Golden estate covers structure but zero qualifier/anchor coverage (audit §2.4) | Extend goldens with `> tool`-anchored, qualifier-bearing (expecting loud), provider-identity, argument-carriage fixtures | Unpinned; lockdown doc-example determinism applies to any doc example |
| 8c | `test_effective_ir_to_scena_ast_x5410a1.py`, `test_stage_executor_x542a.py`, `test_chord_to_scena_x5410a.py`, `test_tool_invoker_x1355.py`, `tests/fastlane/test_tool_invoker_fastlane_x13.py` | existing suites | Cover pre-change behaviour | Extend per Areas 1–6 | Unpinned |
| 8d | `tests/fixtures/mvp/lockdown_manifest.json` | hash entries | Hashes freeze current bytes | Re-pin under explicit authority after each pinned-file change; keep `test_xm8_lockdown.py` green | Manifest itself unpinned; the act is an authority decision |

### Class-B conflicts (returned for Authority determination — never self-classified as permitted)

1. **Frozen tool vocabulary** `_TOOL_CAPABILITY_IDS` / `capability_for_tool_id` (`chorais/runtime/provider_binding_v1.py:9–19, 203–207`; exported via pinned `chorais/runtime/__init__.py:225–233`; export list frozen by `test_runtime_api_surface_freeze_x140.py:76`) — the WS-1 exit gate requires a "registry-resolved plugin invocation"; `DefaultProviderAdapter.bind_target` resolves capability strictly from this closed table (`provider_adapter.py:214–227`). A probe capability outside the vocabulary cannot bind without a vocabulary extension (CONFLICT — needs the ratified D10 model realised through a further authority determination) or the MCP route (rejected: not canonical plugin participation). Related: `chorais/runtime/mcp/provider.py:83–97` falls back to `intrinsic.local`/`intrinsic.<tool>` for unknown ids.
2. **`provider_adapter.py`** (`bind_target` 194–253; `_provider_records` 255–283): any change to provider-record construction/discovery/binding — CONFLICT (certified, excluded).
3. **`tool_invoker.py`** (incl. `_validate_provider_output` `:666–669` using the frozen vocabulary; refusal decision `:167–179` — *audit-cited*): the EBC-1E reference implementation; modifications prohibited — CONFLICT.
4. **`tool_governance.py`** — CONFLICT (certified).
5. **`provider_runtime.py`** (also XM8-pinned) — CONFLICT.
6. **`delegated_provider.py`**, **`cli/provider_transport.py`** — certified (Batch-P) though *not* XM8-hash-pinned (authority-class protection) — CONFLICT if delegation wiring routes through them.
7. **`admission_security_gate.py`** (also XM8-pinned) — CONFLICT; probe admission wiring must route through `chorais/execution/admission*.py` (WS-1 scope per D11) instead.
8. **`providers/registry.py`**, **`provider/backend/interface.py`** (both XM8-pinned) — CONFLICT.

**Non-conflict clarification:** the `chorais/pyproject.toml` entry-point declaration (new `chorais-probe` packaging) and the minimal canonical manifest loader are WS-1 scope per D11 and neither is CS-B nor XM8-pinned. Note: `chorais/pyproject.toml` currently declares zero entry points (verified).

### Smallest coherent Class-B change set

**Code changes (3 pinned files + 2 unpinned canonicalisation files + 1 new module + 1 conditional):**
1. `chorais/scena/ast.py` (pinned, re-pin): authored `provider_id` extraction (4a); L1 field carriage/disposition with providers/memory wired into the metadata keys `context_builder` already reads (1a/1b); `entry_stage` carriage (1d); `_to_python_value` `.parts` hygiene (2a).
2. `chorais/runtime/stage_executor.py` (pinned, re-pin): tool stage consumes `config["invocations"]` arguments (3a/5a); invocation-bearing custom stages emit loud typed diagnostics (3b).
3. `chord/ir/builder.py` (pinned, re-pin): loud typed diagnostic for scheduling qualifiers with recorded WS-4 deferral (6b).
4. `chorais/scena/canonicalisation/engine.py` + `drift_guard.py` (unpinned): honour authored `entry_stage` (1d).
5. NEW `chord/conformance/dispositions.py` (+ conformance test): machine-checkable EBC-1 disposition table (8a).
6. `chorais/runtime/context_builder.py` (pinned, re-pin): `provider_id` unknown-reference loud validation (4b) — conditional; if deferred the set shrinks to two runtime-pinned files.

**No-code authority/flow items:** XM8 re-pin per pinned file (freeze-path discipline); `> tool` conformance examples; golden/regression extensions (8b/8c); probe distribution packaging + manifest loader (Class A / D11 scope).

**Where the plugin leg stands:** with 4a done, authored provider identity reaches `ToolInvocationRequest.provider_id` and resolves through `_to_persona_runtime_context`'s name→self bindings (4c, no change). **But** the plugin-invocation terminal leg is blocked by U-2 B-1/B-2 (frozen literals in `provider_backed_tools.py`; XM8-pinned `run_chord.py` wiring) and, where a capability requires vocabulary participation, by Class-B conflict item 1. The smallest coherent set deliberately stops at that boundary; the bridge resolution is the Authority's (D3 options 1–3).

**Class-B uncertainties (verify-before-commission):** `_resolve_bindings` internals below `stage_executor.py:306` not fully read — Area-5 design assumes provider-agnostic resolution; `_unbound_target` invocation-time behaviour (loud vs silent) unverified — if silent, 4b becomes mandatory; custom-stage diagnostic blast radius on shipped examples is medium-high confidence via audit §2.4, not re-verified by running the suite; some audit-cited line ranges not independently re-verified (marked *audit-cited*).

## D7 — Consolidated Exclusion and Stop-Condition Register

**Exclusions (fail-closed, from the ratified CS-B + Class-B conflicts):** `provider_runtime.py` · `delegated_provider.py` · `cli/provider_transport.py` · `tool_invoker.py` · `tool_governance.py` · `provider_adapter.py` · `providers/registry.py` · `provider/backend/interface.py` · `admission_security_gate.py` — all pinned/certified, consumed unchanged. Frozen intrinsic tool-vocabulary symbols `_TOOL_CAPABILITY_IDS`/`capability_for_tool_id` and the `chorais.runtime.__all__` export freeze. Frozen literals of `chorais/runtime/provider_backed_tools.py` (pending the bridge ruling). Core `pyproject.toml` changes (the probe distribution's own packaging is separate and permitted). Persona/cluster dispatch. Cluster activation. Parallel scheduling implementation. MCP transport development. Lattice integration. Frontend development. New canonical runtimes. Governance bypass. Unauthorised frozen-API changes. Unauthorised grammar changes.

**Stop conditions (binding on the implementation commission):**
- **ST-1:** any required change outside the Class-A permitted-surface list or the issued Class-B schedule → stop, record, return to Authority.
- **ST-2:** D9 carrier not constructible as specified through supported Python packaging → implementation pauses and requests a narrow amendment (per ratified D9's own clause). *(Per D2, ST-2 is not expected to fire: the mechanism is constructible; the required amendment is exactly CS-P3.)*
- **ST-3:** ~~hub.py contact~~ — **CLOSED by U2-A**: hub contact is not required; if evidence during implementation contradicts this, the finding is a new authority question, not a self-grant under CS-P4.
- **ST-4:** any indication that canonical admission, registry or governance machinery must change to admit or invoke the probe → stop (further-ruling territory; includes Class-B conflict items 1–8 and U-2 B-1/B-2 if implementation evidence shows the bridge options are insufficient).
- **ST-5:** deterministic-path byte-identity breakage not resolvable within permitted surfaces → stop.
- **ST-6:** frozen-literal contact beyond the bridge ruling's grant (e.g. any need to extend `_PROVIDER_BACKED_TOOL_SPECS` or the vocabulary) → stop.
- **ST-7:** discovery that unbound-target invocation yields silent success on the probe route → stop and return (makes Class-B 4b mandatory; may widen the change set).

## D8 — C-1..C-6 Implementation Condition Matrix

| Condition | Status for commission drafting | Carriage into the commission |
|---|---|---|
| **C-1 Ratifications recorded** | SATISFIED | Consolidated ratification + CS-B ratification filed verbatim in programme history; cited as authority lineage in the commission preamble |
| **C-2 Certified-surface authority** | SATISFIED | CS-B ratified (refresh 455); commission carries the D5 Class-A schedule verbatim; all certified-surface modifications stay within CS-P1..P5 (CS-P4 fallen away per U2-A) |
| **C-3 Freeze-path discipline** | BINDING | Commission carries: one re-freeze event for `admission.py` (CS-P3); XM8 re-pin acts for each Class-B pinned file (`ast.py`, `stage_executor.py`, `chord/ir/builder.py`, conditional `context_builder.py`); the bridge ruling's `run_chord.py` re-freeze if Option 1 adopted; no silent pin repair |
| **C-4 Scope fence** | BINDING | No persona/cluster execution, scheduler, MCP transport, Lattice integration or frontend implementation; WS-1 scope per the Class-B schedule only |
| **C-5 Acceptance gates** | BINDING | Gate set per D10 (WS1-A..WS1-E); SP-01..SP-06/08..SP-12 passing; SP-13/14 specified not implemented; SP-15 per the D4 parity contract; `tests/unit` 9687-green baseline preserved unmodified except additive; EBC-1 semantic accounting via the 8a disposition artefact; no silent executable-construct disappearance within scope |
| **C-6 Maintenance separation** | BINDING | The 61-test batch/integration population remains M-1's; does not block authorised WS-1 preparatory work; recorded disposition required before WS-1 closure; no permissive version aliasing or silent normalisation to make tests pass |

## D9 — R-17-6 and Standing-Pause Carriage Record

**R-17-6:** the accepted sixteen-concern ledger (`DECISION-PACKAGE.md` D7 ledger, promoted at `…/CHORAIS-MVP-ER-01/preimplementation/DECISION-PACKAGE.md`) is incorporated **by reference** into the implementation authority envelope. Status posture unchanged: CF-LRV2-1..3 OPEN (future-LRV2 destinations preserved); CF-WSG-1..3 CLOSED/RESOLVED (closure determinations preserved); CF-WSG-4..5 ACTIVE STANDING CONSTRAINTS (documentation and invocation guidance remain binding); CF-WSS-1..2 OPEN (destination ECOS-F:18 preserved); DP-1..6 ACCEPTED/CLOSED within commissioned scope (successor concerns preserved). No concern is reopened, absorbed, reassigned or silently closed. The ledger accompanies the WS-1 implementation opening package.

**Standing pauses:** all thirteen remain RETAIN (ledger at promoted `DECISION-PACKAGE.md:201–252`; pause #6 certified-surface at `:212`). Applicable WS-1 restrictions: ADR-RX-01 paused; cluster execution/activation ungranted; XM8 freeze discipline binding (one authorised re-freeze for `admission.py` under CS-P3; re-pins per Class-B; `run_chord.py` re-freeze only under the bridge ruling); O-R10 binding (`first_non_empty` ≠ cognitive consensus); certified-surface authority bounded to CS-P1..P5 (CS-P4 fallen away). **No pause is lifted by this commission or by the CS-B ratification.**

**R-17-4:** serial commissioning preserved. The authority envelope prepared here is not implementation authority; no workstream becomes active until the implementation commission issues.

## D10 — WS-1 Implementation Acceptance Framework

Proposed gates for the future implementation commission (measurable; none authorise execution under this commission):

**Gate WS1-A — Semantic Fidelity.** Every required Chord field within the accepted WS-1 scope is carried or explicitly dispositioned via the machine-checkable disposition artefact (8a); authored provider identity survives to `ToolInvocationRequest.provider_id` (4a + 4c); invocation arguments reach execution (3a); unsupported executable constructs fail explicitly (3b, 6b, 7a pattern); no invocation-bearing stage silently reports success without execution.

**Gate WS1-B — Canonical Plugin Execution.** Real `chorais-probe` distribution installation; canonical `chorus.providers` discovery and admission with the D9 version carrier (per D2: name-encoded declaration + `ep.dist.version` cross-validation + manifest agreement, exact-match fail-closed); registry-mediated capability resolution; independent shell subprocess execution; correct zero-argument (`system_name`) and parameterised (`greet`, `delayed_echo`) invocation; fixed fixture retrieval (`read_fixture`); bounded delayed execution preserving invocation identity; correct result propagation. **Conditional on the bridge ruling (D3 B-1/B-2):** this gate cannot be evidenced end-to-end until the Authority determines the plugin-invocation bridge.

**Gate WS1-C — Governance and Evidence.** Refusal before subprocess start with process-non-start evidence (SP-08 real-wired); explicit unknown-capability failure (SP-09); plugin identity and version provenance (D9 validated identity in provenance and replay); trace and replay evidence; deterministic-path byte-identity wherever contacted.

**Gate WS1-D — Entry-Point Parity.** SP-15 per the D4 parity contract: the probe composition produces canonical-execution-parity results across `chord run`, `chorais run` (default mode), `run_chord_source`/`run_chord_file`, and Sutarti `POST /api/execute`; negative-path assertions at cause level (G-3); presentation and operational parity recorded, not conflated.

**Gate WS1-E — Regression and Preservation.** `tests/unit` 9687-green baseline remains green, unmodified except additive; required freeze/re-freeze and re-pin events completed under authority; R-17-6 ledger consumed (by reference, no concern disappearance); standing-pause restrictions honoured; M-1 disposition recorded before closure.

## D11 — Implementation Commission Readiness Assessment

**READINESS: READY WITH CONDITIONS.**

Prerequisites satisfied: audit accepted · G-14 A′+D ratified · EBC-1 ratified with progressive applicability · all thirteen pauses individually assessed (RETAIN) · all sixteen R-17-6 concerns dispositioned/preserved · D9/D10/D11 rulings ratified · CS-B ratified (C-2 satisfied) · U-1 CLOSED (mechanism constructible, evidence-backed) · U-2 resolved for its commissioned question (U2-A: no hub modification; CS-P4 falls away) · U-3 CLOSED (parity scope explicit and testable without excluded-surface changes).

**Conditions before the implementation commission can issue:**
- **A-1 (Authority decision — D9 carrier reading):** pin the D9 "declared entry-point version" reading (recommended: name-encoded `Name@Version` declaration + `ep.dist.version` distribution cross-validation + manifest agreement, all exact-match; alternative manifest-only). One line in the commission text.
- **A-2 (Authority decision — plugin-invocation bridge):** determine the bridge for the terminal invocation leg (D3 options): recommended **Option 1** — new unpinned bridge module at the workspace-adapter seam + narrow XM8 re-freeze of `chord/bootstrap/run_chord.py` limited to wiring/injection (`:672–687, 716–723`), preserving `provider_backed_tools.py` frozen literals and every excluded surface. Options 2 (bounded `provider_backed_tools.py` extension) and 3 (MCP route — not recommended) recorded. Without A-2, Gate WS1-B cannot be evidenced end-to-end.
- **A-3 (verify-before-commission, Executor action inside the commission's opening phase):** close the residual uncertainties — unbound-target invocation-time behaviour (loud vs silent; ST-7), `_resolve_bindings` internals, custom-stage diagnostic blast radius on shipped examples, Sutarti hub-gate behaviour (G-2) and the `chord run` pipeline/fallback divergence (G-4). These are narrow, read-only-then-test verifications, not new architecture.

**What the commission must carry:** C-1..C-6 (D8); the three plugin rulings; the CS-B permitted-surface list + exclusions + gates + stop conditions (D5/D7) verbatim; the Class-B schedule (D6) as the separately enumerated semantic-fidelity permission set; the R-17-6 ledger by reference (D9); the SP-15 parity scope pinned per D4; explicit closure requirements for A-1..A-3; the WS1-A..E gate framework (D10); the 61-test M-1 separation (C-6).

**No implicit authority:** no change is authorised merely because it is required for EBC-1; every proposed surface carries an authority and freeze classification (D5/D6); everything outside Classes A and B is excluded and fail-closed (D7).

## D12 — Authority Decision Briefing

**Which Chord constructs are genuinely executable today?** The bootstrap pathway faithfully executes sequential prompt/decision/composite/terminal/error stages and `> tool`-anchored tool stages (dispatch works, though no shipped example exercises the anchor). Everything else — authored `providers{}`/`memory{}` blocks, `entry_stage`, governance fields, scheduling qualifiers, invocation arguments, custom-stage invocations, persona/cluster/memory anchors — is silently dropped or loud-failed per the audit's matrices; the Class-B schedule closes the silent set within WS-1 scope and defers the rest under authority.

**Which are silently discarded / merely carried?** See D6 Areas 1–6: the L1 silent-discard set, the `provider_id` forcing, the dead `config["invocations"]` arguments, the silently-successful custom stages, the dying scheduling qualifiers. The WS-1 remedy is carriage + loud diagnostics + the machine-checkable disposition artefact — not realisation (that is WS-3/4/5/6/7).

**Which runtime capabilities are disconnected?** The plugin-admission substrate has no production consumer; the ADR-0104 resolution machinery is test-consumed only; the hub-mediated `ScenaExecutor`/`ExecutionEngine` path is a separate, prompt-shaped executor family never entered by the bootstrap route (U-2). This is retained-machinery posture per the ratified dispositions, not a defect to fix in WS-1 beyond the bridge.

**Which historical acceptance claims require qualification?** Those already recorded in the accepted audit and preimplementation packages (R1–R5 model now governs claims). No new overstatement findings arose from this commission's investigations.

**What is the recommended G-14 decision?** Already ratified (A′+D); this commission produced no evidence challenging it. The U-2 route map independently confirms the bootstrap-canonical route and the delegation-bridge pattern's adequacy.

**What is the smallest implementation needed for System Probe?** Class A (probe distribution, manifest loader, D9 carrier in pinned `admission.py` under one re-freeze, additive SP tests — CS-P4 fallen away) + Class B smallest set (three pinned files: `ast.py`, `stage_executor.py`, `chord/ir/builder.py`; two unpinned canonicalisation files; one new disposition module; conditional `context_builder.py`) + **the bridge (A-2)**. Everything else is excluded, consumed unchanged, or deferred under authority.

**What should be commissioned next?** The R-17-4 WS-1 implementation commission, carrying D5–D10 verbatim, with A-1 and A-2 decided in or before its text and A-3 verifications in its opening phase.

**Remaining Authority decisions:** A-1 (D9 carrier reading — narrow), A-2 (plugin-invocation bridge — the one material new question this commission surfaced). No pause lift is requested. No concern is reopened. No excluded surface needs touching on the evidence gathered.

---

## Acceptance Criteria Trace

| AC | Status | Where |
|---|---|---|
| AC-01 CS-B recorded as an Authority ratification | SATISFIED | D1 (instrument filed verbatim in programme history; refresh 455) |
| AC-02 CS-B grant preserves the certified-surface exclusions | SATISFIED | D1/D5/D7 (exclusion list carried verbatim; fail-closed) |
| AC-03 U-1 concrete evidence-backed resolution | SATISFIED | D2 (mechanism constructible, live-verified; no amendment request; one non-blocking clarification for authority) |
| AC-04 U-2 establishes whether hub modification is necessary | SATISFIED | D3 (U2-A — no; CS-P4 falls away; blockers returned per §7.4, not self-authorised) |
| AC-05 U-3 defines the required entry-point parity scope | SATISFIED | D4 (four routes pinned; equivalence classes separated; gaps G-1..G-5 recorded; deferred list explicit) |
| AC-06 Certified-surface permissions separately enumerated | SATISFIED | D5 (Class A schedule; CS-P4 outcome recorded) |
| AC-07 Semantic-fidelity permissions separately enumerated | SATISFIED | D6 (Class B schedule, eight areas, per-row authority/freeze classification) |
| AC-08 No change implicitly authorised because required for EBC-1 | SATISFIED | D6 conflicts list; D7 ST-1/ST-6; D11 no-implicit-authority clause |
| AC-09 Every proposed surface has an authority and freeze classification | SATISFIED | D5/D6 tables (pinned/unpinned/new/certified per row) |
| AC-10 All excluded surfaces remain fail-closed | SATISFIED | D7 register |
| AC-11 Conditions C-1..C-6 incorporated | SATISFIED | D8 matrix |
| AC-12 R-17-6 ledger preserved | SATISFIED | D9 (by reference; no concern disappearance) |
| AC-13 All thirteen standing pauses remain in force | SATISFIED | D9 (RETAIN posture; no lift requested) |
| AC-14 System Probe acceptance gates measurable | SATISFIED | D10 (WS1-A..E wired to SP tests, D9 carrier, EBC-1 artefact) |
| AC-15 Entry-point parity testable | SATISFIED | D4 (SP-15 scope pinned; routes and negative paths verified live) |
| AC-16 Governance and replay requirements remain binding | SATISFIED | D3/D6/D10 (refusal machinery, governance preflight, replay metadata — consumed unchanged) |
| AC-17 Unresolved conflicts explicitly recorded | SATISFIED | D3 B-1/B-2; D6 conflicts 1–8; D4 G-1..G-5; D2/A-1 clarification; D6 uncertainties |
| AC-18 No implementation work performed | SATISFIED | Read-only investigation; baseline `5ddbb88c` unchanged; only governance/working-state records written |
| AC-19 Final readiness identifies remaining Authority blockers | SATISFIED | D11 conditions A-1..A-3; D12 |
| AC-20 Readiness determination supported by the complete package | SATISFIED | D1–D12 + AC trace |

## Unresolved Matters Register

- **A-1** — D9 carrier-interpretation pin (Authority; one line).
- **A-2** — plugin-invocation bridge determination (Authority; recommended Option 1 with `run_chord.py` narrow re-freeze).
- **A-3** — residual verifications (unbound-target behaviour; `_resolve_bindings` internals; custom-stage blast radius; Sutarti hub gate G-2; `chord run` pipeline/fallback divergence G-4).
- **NC-carryovers unchanged:** ADR-0151 erratum (preparation approved; protected-area write pending approval); NC-4 WS-S state/registry divergence (R-4 refresh); NC-5 ConsensusEngine documentation correction (M-1); NC-6 61-test population (M-1; disposition before WS-1 closure).
- **Housekeeping observation (no action taken):** promoted-audit copy parity was outline-verified, not byte-compared this session (the promotion itself was cmp-verified byte-faithful at refresh 454); debug-CLI locator staleness recorded as G-5.

End of Package — AUTHORITY-CHORAIS-MVP-ER-01-WS1-IMPLEMENTATION-READINESS-01.
