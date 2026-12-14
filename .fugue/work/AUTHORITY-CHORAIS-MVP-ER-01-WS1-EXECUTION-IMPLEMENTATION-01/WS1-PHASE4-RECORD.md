# WS1-PHASE4-RECORD — System Probe Canonical Execution, Conformance Validation and RC-I11-2 Closure Evidence

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-PROCEED-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/`)
Parent: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation · Tranche CHORAIS-MVP-ER-01 · WS-1 Phase 4
Date: 12 December 2026
Classification: Executor evidence record — no self-acceptance, no closure

---

## 0. Executive summary

Phase 4 demonstrates all four System Probe operations executing from **actual Chord compositions** through the canonical `run_chord_source` pathway into **independent shell subprocesses**, with typed governance refusal occurring **before subprocess start**, independently observed process-non-start evidence, stable deterministic invocation identity, and full plugin provenance. All 23 Phase-4 conformance tests pass; the full unit regression suite is **9988 passed / 12 skipped / 0 failed** (accepted Phase-3 baseline 9965 + exactly the 23 new tests; no regression).

One defect was found and corrected within the authorised I-4 surface (`chord/bootstrap/run_chord.py`): authored `tool_denylist` values were **silently dropped** on the canonical pathway because parsed Chord lists materialise as tuples while the converter accepted only `list`. The correction is separately attributable in the freeze ledger (I-4 Phase-4 sub-modification, original → resulting digests recorded).

**Executor recommendation: PASS WITH RESIDUAL CONCERNS** (bounded qualification RC-I11-2-Q1 and new concern RC-P4-1, both recorded in `WS1-RESIDUAL-CONCERNS-REGISTER.md`). RC-I11-2 is **eligible for closure: CLOSURE RECOMMENDED WITH QUALIFICATIONS** — final closure remains reserved to the Authority.

No excluded certified surface was modified. No standing pause lifted. No R5 claim is made (R5 remains Phase-5-gated via SP-15 entry-point parity).

---

## 1. Authority-envelope confirmation (§9 boundaries)

- Modified implementation surfaces: `chord/bootstrap/run_chord.py` (authorised I-4 surface only — one-line-region tuple acceptance in `_to_persona_runtime_context`, Phase-4 §9 defect correction) and the additive test module `tests/unit/test_ws1_phase4_canonical_execution.py`.
- Evidence scripts (`probe_phase4_canonical.py`, `probe_phase4_negative.py`, `probe_phase4_grammar.py`) moved to the work directory as non-product evidence artefacts.
- Not modified (verified): `provider_runtime.py`, `delegated_provider.py`, `cli/provider_transport.py`, `tool_invoker.py`, `tool_governance.py`, `provider_adapter.py`, `provider_backed_tools.py`, `providers/registry.py`, `provider/backend/interface.py`, `admission_security_gate.py`, `chorais/execution/hub.py`, frozen intrinsic tool vocabulary (`_TOOL_CAPABILITY_IDS`, `capability_for_tool_id`), frozen API exports, `chorais-probe` distribution sources.
- XM8 lockdown manifest untouched; the consolidated re-freeze request carries the new I-4 resulting digest (`ST-11` discipline; ledger updated, no silent hash restore).
- All thirteen standing pauses in force; R-17-6 sixteen-concern ledger preserved (no concern absorbed; RC-I11-1 remains OPEN and routed; RC-I11-2 evidence recorded, closure reserved).
- No persona/cluster dispatch, parallel scheduling, join semantics, MCP transport, Lattice integration, frontend or registry work performed.

## 2. P4-D1 · Canonical Execution Evidence

**Pathway (every boundary executed):** Chord source → `chord_to_scena` → `build_runtime_context` → `_to_persona_runtime_context` → executable plan → governed bootstrap loop → `DefaultStageExecutor` → `DefaultToolInvoker` (governance preflight) → `DefaultProviderAdapter` → **PluginInvocationBridge** (A-2 Option 1) → admitted `probe@0.1.0` adapter → `chorais_probe.operations._run` → **independent shell subprocess** → canonicalised result → stage outputs/trace.

**Fixture pattern (sanctioned):** no providers block; the tool row authors the provider directly — `tool greet(value: "Calum", provider_id: "probe@0.1.0")` inside a `: tool`-anchored stage. (`probe@0.1.0` cannot be a providers-block key — grammar `mapKey` has no versioned keys; EBC-1B validation is correctly skipped when the registry is empty.)

| Operation | Chord row | Result (observed) | Subprocess argv (observer) |
|---|---|---|---|
| `greet` | `tool greet(value: "Calum", …)` | status `terminated`, final stage `stage_End`, `output_text: "Hello Calum"` | `['printf', 'Hello %s', 'Calum']` |
| `system_name` | `tool system_name(…)` | `terminated`; uname-derived value (environmental) | `['uname', '-s']` |
| `read_fixture` | `tool read_fixture(…)` | `terminated`; byte-identical packaged fixture content | `['cat', <packaged probe_fixture.txt>]` |
| `delayed_echo` | `tool delayed_echo(identifier: "ID-42", delay: 1, …)` | `terminated`; `"ID-42"` after bounded delay (latency ≥ 1000 ms) | `['sleep', '1.0']`, `['printf', '%s', 'ID-42']` |

Evidence: `tests/unit/test_ws1_phase4_canonical_execution.py` — `TestCanonicalSystemProbeExecution` (6 tests), all passing. Every run used the **real installed `chorais-probe` wheel** (built from `distributions/chorais-probe` and installed into an isolated per-module target via `uv`; no test double substitutes for the mandatory canonical-path tests — §8 evidence-integrity rule).

## 3. P4-D2 · System Probe Conformance Matrix

| Test | Requirement | Status | Evidence |
|---|---|---|---|
| SP-01 | Independent shell execution from Chord | **PASS** | observer argv `printf/uname/cat/sleep`; `execution_model: independent-shell-subprocess` |
| SP-02 | Zero-argument invocation | **PASS** | `system_name` runs with `['uname','-s']`; no fabricated arguments |
| SP-03 | Exact argument fidelity | **PASS** | authored `"Calum"` reaches argv verbatim |
| SP-04 | Fixed fixture retrieval | **PASS** | output equals `src/chorais_probe/data/probe_fixture.txt` bytes; plugin-derived path only |
| SP-05 | Provider identity fidelity | **PASS** | `provider_name`, `raw_output.plugin_identity`, trace `provider_id` all `probe@0.1.0` |
| SP-06 | Canonical capability resolution | **PASS** | `probe_provenance`: entry-point group `chorus.providers`, name `probe@0.1.0`, namespace `plugins`, distribution `chorais-probe`, A-1 version carrier |
| SP-07 | Output propagation | **PARTIAL (WS-3 successor)** — structured result reaches stage outputs; presentation/propagation widening remains WS-3 |
| SP-08A–E | Governance refusal before subprocess start | **PASS** | §4 below |
| SP-09A–E | Explicit negative paths | **PASS** | §5 below |
| SP-10A–D | Provenance & attribution | **PASS** | §6 below |
| SP-11A–D | Replay evidence | **PASS** | §6 below |
| SP-12 | Bounded delayed execution | **PASS** | sequential `sleep`→`printf`; delay bounded by adapter; no concurrency (WS-4 reserved) |
| SP-13 | Parallel readiness | **SPECIFIED ONLY** — `delayed_echo` is sequentially invocable; parallel fan-out/cancellation deferred to WS-4 (commission §8.3) |
| SP-14 | Join semantics | **SPECIFIED ONLY** — ALL/ANY/NAMED/QUORUM joins deferred to WS-4 |
| SP-15 | Entry-point parity | **DEFERRED to Phase 5** (CLI / `chorais run` / `run_chord_source` / `run_chord_file` / Sutarti `/api/execute`) |

**Gate P4-A: PASS** (SP-01..SP-06, SP-12). **No direct Python shortcut substitutes for Chord execution** — every test originates from a Chord composition via `run_chord_source`.

## 4. P4-D3 · Governance Refusal Report (SP-08, Gate P4-B)

Scenario: authorised Chord composition + scena metadata governance block (canonical four fields + `tool_denylist: ["greet"]`). Governance refusal pathway: `DefaultToolGovernanceEnforcer.validate_request` via `DefaultToolInvoker` governance preflight — **before** provider binding and **before** any subprocess construction.

- **SP-08A (authorised control, RC2-09):** same fixture without the denylist → `terminated`, `Hello Calum`, exactly one subprocess start. The refusal is governance-caused, not pathway breakage.
- **SP-08B (unauthorised invocation, RC2-04/05):** typed refusal `runtime.policy.tool_disallowed` ("Tool in denylist"), origin `tool_invoker`, `error_type: schema_error`, `recoverability_class: FAIL_STOP` — distinguishable from `runtime.tool.invocation_failed`.
- **SP-08C (attribution, RC2-08):** requested capability `greet`, plugin `probe@0.1.0`, stage `stage_Greet`, reason "Tool in denylist" — preserved in the canonical error and the tool trace (`tool_invocation`/`tool_result(status=error)` events).
- **SP-08D (process non-start, RC2-06):** a Popen-boundary observer installed in the isolated child process **before any Chorais import** records every `subprocess.run`/`subprocess.Popen` start at the stdlib process boundary — independent of the returned status. Observed starts for the refused run: **zero**.
- **SP-08E (permitted continuation):** after the refused run, an equivalent authorised invocation executes normally (existing execution policy preserved).

**Defect corrected en route (I-4, authorised surface):** `_to_persona_runtime_context` accepted only `list` for authored `tool_denylist`; parsed Chord lists materialise as tuples, so authored denylists were silently reset to `[]` and the invocation proceeded to a generic capability error — silent loss of authored governance semantics, prohibited by the commission. Correction (single-line region, tuple acceptance) restored the typed refusal; freeze ledger updated with original `862e99cd…` → resulting `a0c85617…` digests, separately attributable from the Phase-3 bridge injection.

**Mandatory security distinction (verbatim):** SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented. Observed separately: the refused canonical run imports the plugin module (`plugin_imported: true` — loading precedes governance) while the shell subprocess never starts; unauthorised-posture runs (SP-09B/D/E) import neither. Post-load admission is not represented as equivalent to pre-load verification.

## 5. Negative Paths (SP-09)

| Test | Scenario | Observed outcome |
|---|---|---|
| SP-09A | Unknown capability (`tool nonexistent_op(…)` on `probe@0.1.0`) | `runtime.tool.unsupported_capability` naming the tool and provider; zero subprocess starts; no fallback provider executed (trace shows only `probe@0.1.0`) |
| SP-09B | Unadmitted plugin (no policy) | Strict posture: bridge inactive, plugin module **not imported**, loud `runtime.tool.unsupported_capability` refusal, zero starts |
| SP-09C | Malformed arguments (`greet(value: 42)`) | Typed fail-closed validation: `runtime.tool.invocation_failed`, "greet requires exactly one string argument 'value'; got int 42 (typed fail-closed validation — §8.2)"; zero starts |
| SP-09D | Version mismatch (policy `0.2.0` vs installed `0.1.0`) | Fail-closed at admission (canonical admission boundary: no provider admitted; plugin never imported) + loud canonical-path invocation refusal (I11-10 posture). Qualification RC-I11-2-Q1 / RC-P4-1: the admission-refusal reason is not echoed into the Chord-visible error |
| SP-09E | Missing local authorisation (wheel installed, policy absent) | Strict loading posture retained; plugin not imported; loud refusal; zero starts |

Admission-boundary verification (real installed wheel, isolated `PYTHONPATH`): authorised policy admits `['probe@0.1.0']`; version-mismatch and no-policy admit `[]`. All behaviour is loud and fail-closed; no synthetic success, no fallback, no subprocess.

## 6. P4-D5 · Provenance and Replay Report (SP-10/SP-11, Gate P4-C)

- **SP-10A plugin identity:** `probe_provenance` carries distribution `chorais-probe`, `plugin_identity probe@0.1.0`, `plugin_name probe`, `plugin_version 0.1.0`, entry-point group/name, namespace `plugins`, adapter `chorais_probe.adapter:ProbeProviderAdapter`, declared operations, and the A-1 three-source version-carrier marker.
- **SP-10B/C capability & invocation identity:** bridge invocation identity is the deterministic SHA-256 of `(provider_id, tool_id, canonical arguments)`; present in result metadata and `raw_output.invocation_id` (correlated).
- **SP-10D process attribution:** `execution_model: "independent-shell-subprocess"`, `exit_status: 0`, observer argv traces.
- **SP-11B deterministic identity:** two identical canonical runs produce the **same** bridge invocation id (deterministic-path stability). Environmental outputs (`uname`) are distinguished from deterministic orchestration evidence per §5.3.
- **SP-11C failure replay:** refused runs remain fully attributable (§4).
- **SP-11D no provenance fabrication:** provenance keys/values contain no signature or verification claims; missing signature evidence remains missing, never represented as verified.

## 7. P4-D6 · Regression and Freeze Report

- Targeted pre-validation: `test_run_chord_x5410c.py`, `test_ws1_a2_plugin_invocation_bridge.py`, `test_bootstrap_governance_x881.py`, `test_behavioral_drift_governance_metadata_x563.py` — **57 passed**.
- New conformance module: **23 passed** (`tests/unit/test_ws1_phase4_canonical_execution.py`).
- Full unit suite: **9988 passed / 12 skipped / 0 failed** (baseline 9965/12/0 + 23 new; zero regressions). The 61 pre-existing batch/integration failures remain assigned to M-1.
- Freeze ledger: I-4 Phase-4 sub-modification recorded (original `862e99cda61a087fbe04232cf774b15e04f99b7b430f2e7dc222549bb5ea5a5b` → resulting `a0c856178f281ccc5848a18196b6bb5cd0856e1293d22cd8ffe2cda200728178`); I-3/I-11 remain separately attributable; lockdown manifest untouched; consolidated re-freeze remains pending (C-O1).

## 8. P4-D4 · RC-I11-2 Closure Assessment

| Criterion | Result | Evidence |
|---|---|---|
| RC2-01 canonical entry point | **PASS** | refusal originates from `run_chord_source` on an actual Chord composition |
| RC2-02 admitted plugin | **PASS** | authorised local-development posture; admission boundary admits `probe@0.1.0`; provenance recorded |
| RC2-03 valid capability | **PASS** | `greet` exists and executes in the authorised control |
| RC2-04 explicit governance denial | **PASS** | `runtime.policy.tool_disallowed` from the runtime governance mechanism (`DefaultToolGovernanceEnforcer`), not simulated by the adapter |
| RC2-05 refusal-before-execution ordering | **PASS** | governance preflight precedes binding/invocation structurally (`tool_invoker.py` preflight → bind → invoke) and observationally (zero starts) |
| RC2-06 independent process-non-start proof | **PASS** | Popen-boundary observer installed before any Chorais import in the isolated child process; zero starts recorded independently of returned status |
| RC2-07 no fallback execution | **PASS** | trace shows only `probe@0.1.0` invocation; zero subprocess starts; no intrinsic substitute |
| RC2-08 attribution | **PASS** | capability, plugin identity, invocation context, governance decision and reason preserved in canonical error + trace |
| RC2-09 permitted execution control | **PASS** | SP-08A authorised control executes successfully |
| RC2-10 regression | **PASS** | full unit suite green (§7) |

**Security property separation (mandatory statement):** SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented. Separately recorded: refused canonical run → plugin imported (`true`), subprocess started (`false`), governance authorised invocation (`false`); unauthorised-posture runs → plugin imported (`false`), subprocess started (`false`), strict loading refusal. Post-load admission ≠ pre-load verification.

**Executor classification: CLOSURE RECOMMENDED WITH QUALIFICATIONS** (qualification RC-I11-2-Q1: admission-refusal reason not echoed to the canonical error, §5 SP-09D). **Final closure remains reserved to the Authority.**

## 9. P4-D7 · Residual Concerns Update

- **RC-I11-1** (admitted identity collision): remains OPEN, routed to ECOS-J; Phase-4 evidence confirms the collision-free sole-identity posture of the authorised path; no collision observed; no stop triggered.
- **RC-I11-2**: closure evidence recorded (§8); recommendation submitted; closure reserved.
- **NEW RC-P4-1** (admission-refusal reason not echoed to canonical error): recorded, OPEN, destination ECOS-J Plugin Formalisation or a separately authorised bridge-diagnostic commission. Class: attribution fidelity; fail-closure integrity itself verified.

## 10. P4-D8 · Phase-4 Completion Assessment

**Recommendation: PASS WITH RESIDUAL CONCERNS.**

- All mandatory acceptance criteria AC-P4-01..AC-P4-18 are satisfied (AC-P4-11: I11-15/I11-23 exercised canonically; AC-P4-12: RC2-01..RC2-10 individually assessed; AC-P4-17: no R5 claim made; AC-P4-18: this record submits the recommendation without self-acceptance).
- Residual matters, explicitly bounded: RC-I11-2-Q1 / RC-P4-1 (attribution fidelity of admission-level refusal reasons); SP-07 partial (WS-3); SP-13/SP-14 specified only (WS-4); SP-15 pending (Phase 5); M-1 batch/integration disposition pending before WS-1 closure.
- Evidence classes per §8: **Observed** — all SP-01..SP-06/SP-08..SP-12 canonical executions (real wheel, child-process isolation, Popen observer); **Component-tested** — admission-boundary admit/refuse lists (canonical admission builder invoked directly with the real installed distribution); **Structurally verified** — governance-before-binding ordering in `tool_invoker.py`; **Deferred** — SP-07 widening (WS-3), SP-13/SP-14 (WS-4), SP-15 parity (Phase 5).
- **Phase 5 readiness: READY** — SP-15 entry-point parity (`chord run`, `chorais run` default mode, `run_chord_source`/`run_chord_file`, Sutarti `POST /api/execute`), wider regression, remaining replay validation, freeze obligations (consolidated re-freeze request C-O1) and final realisation assessment remain.

---

Authority acceptance of this evidence, RC-I11-2 closure determination and any WS-1 completion remain **reserved to figurativelycthulhu**. The Executor does not self-certify.

End of Phase-4 Record.
