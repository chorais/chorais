# WS1-SCOPE-CONSISTENCY-RECORD-01

**Parent commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01
**Authority:** figurativelycthulhu (Calum Shaw-Mackay)
**Executor:** Zed
**Classification:** Binding preimplementation scope verification (Addendum B §B.7)
**Status:** Complete — opening determination recorded herein
**Baseline:** `main@5ddbb88c` (unchanged since WS1-OPENING-VERIFICATION-01; no behavioural edits performed)
**Date:** 12 December 2026

---

## 1. Purpose and method

Addendum B §B.3 makes SC-01..SC-12 a mandatory pre-behavioural gate. This record determinates each check against:

- The issued commission text (§§3–8, §§11–15, Addendum A/B) at `COMMISSION.md`.
- The ratified certified-surface schedules: readiness package D5 (Class A, verbatim-carried into commission §6) and D6 (Class B, verbatim-carried into commission §7), including the U2-A narrowing of CS-P4 and the A-2 Option 1 resolution of the readiness package's Class-B conflict item 1.
- WS1-OPENING-VERIFICATION-01 (A3-1..A3-6 findings and conditions C-O1..C-O5).
- Direct working-tree verification performed this session (cited `path:line` below). No production file was read into modification state, no test was re-run, and no fixture was touched.

Technical necessity has been treated throughout as creating no authority (Addendum B §B.1).

## 2. Consolidated authority classes as in force

The readiness-package schedules, as modified by the commission's determinations:

**Class A — Certified-surface permissions (commission §6, from D5):**
`chorais-probe` distribution (CS-P1, new); minimal YAML-to-PluginManifest loader (CS-P2, new); D9/A-1 three-source version-carrier implementation confined to `chorais/execution/admission.py` version-sourcing expressions (CS-P3, XM8-pinned, one authorised re-freeze); additive SP conformance tests (CS-P5). CS-P4 (`chorais/execution/hub.py`) **fell away per U2-A** and is excluded. The list is closed.

**Class A2 — Additional bridge permission (commission §4, A-2 Option 1):**
One new unpinned plugin-invocation bridge module implementing the workspace-adapter interface at the existing seam, plus narrow workspace-adapter construction and injection changes in `chord/bootstrap/run_chord.py` only. Restriction: no changes to frozen intrinsic tool vocabulary or to the `_PROVIDER_BACKED_TOOL_SPECS` literals. Bridge stop condition §4.7 binding (any contact with `provider_backed_tools.py`, `provider_adapter.py`, `tool_invoker.py`, `tool_governance.py` or any excluded surface → stop).

**Class B — Semantic-fidelity permissions (commission §7, from D6):**
`chorais/scena/ast.py` (Areas 1, 2, 4a); `chorais/runtime/stage_executor.py` (3a/3b/5a); `chord/ir/builder.py` (6b); `chorais/scena/canonicalisation/engine.py` + `drift_guard.py` (1d); **conditional** `chorais/runtime/context_builder.py` (4b — mandatory only if opening verification establishes silent provider fallback; A3-1/A3-2 evidence indicates it does, see SC-03 note); **new** `chord/conformance/dispositions.py` (8a); associated tests, examples and explicitly recorded fixture rewrites (8b/8c, C-O3).

**Excluded (fail-closed, unchanged from D7 + A-2):** `provider_runtime.py` · `delegated_provider.py` · `cli/provider_transport.py` · `tool_invoker.py` · `tool_governance.py` · `provider_adapter.py` · `provider_backed_tools.py` (literals at `:13` verified in place) · `providers/registry.py` · `provider/backend/interface.py` · `admission_security_gate.py` · `chorais/execution/hub.py` (U2-A) · core `pyproject.toml` (see §7.3 path correction) · frozen intrinsic vocabulary `_TOOL_CAPABILITY_IDS`/`capability_for_tool_id` (`chorais/runtime/provider_binding_v1.py:9, :203` verified) · the `chorais.runtime.__all__` export freeze · persona/cluster dispatch · cluster activation · parallel scheduling implementation · MCP transport · Lattice integration · frontend development · new canonical runtimes · governance bypass · unauthorised frozen-API or grammar changes.

## 3. Consistency check determinations

| Check | Result | Determination and evidence |
|---|---|---|
| **SC-01** | **PASS** | The complete proposed modification inventory (§4 below) classifies every proposed change into Class A, A2 or B. No proposed change falls outside the three classes. Anything later discovered outside them → ST-1. |
| **SC-02** | **PASS** | A-2 grants exactly two things: one new bridge module, and narrow `run_chord.py` workspace-adapter construction/injection changes. The seam is verified to exist: adapter construction at `chord/bootstrap/run_chord.py:672–687` (`workspace_adapter: ProviderBackedWorkspaceAdapter | OllamaWorkspaceBridge` assignment block) and executor/invoker wiring at `:716–723` (`DefaultToolInvoker(provider_adapter=DefaultProviderAdapter(workspace_adapter=workspace_adapter), governance_enforcer=DefaultToolGovernanceEnforcer())` inside `DefaultStageExecutor` construction). The grant reopens no other CS-B surface: CS-P4 stays excluded; the other CS-P permissions are untouched. The bridge stop condition §4.7 remains binding and is restated in the stop-condition register (§6). |
| **SC-03** | **PASS** | Each Class-B file was checked against the exclusion list: `ast.py`, `stage_executor.py`, `chord/ir/builder.py`, `engine.py`, `drift_guard.py`, `dispositions.py` (new), tests/examples — none is a certified-excluded surface. `stage_executor.py`, `ast.py` and `chord/ir/builder.py` are XM8-pinned (freeze pathway per SC-07) but certified-excluded surfaces they are not. The Area-1b design deliberately wires authored provider/memory blocks into the metadata keys `context_builder` already reads, avoiding a `context_builder.py` edit for carriage; the **conditional** 4b validation edit is justified by the opening evidence (A3-2: no producer of `model_provider_id` exists in `chorais/chorais/**`; fabricated `"tool-provider"` literal at `stage_executor.py:305`; unknown bindings resolve silently to `None`) and is classified as Class-B permitted, not as an implicit EBC-1 grant — it is exercised only within its recorded narrow purpose (explicit provider-reference validation). |
| **SC-04** | **PASS** | No proposed change modifies intrinsic tool execution: `provider_backed_tools.py` literals (`_PROVIDER_BACKED_TOOL_SPECS:13`, `_PROVIDER_BACKED_TOOL_IDS:43` verified), `tool_invoker.py`, `tool_governance.py`, `provider_adapter.py` are all excluded and none appears in the inventory. Intrinsic tool stages keep their existing dispatch, governance and refusal behaviour; the bridge adds a pathway *to* the existing governed invocation machinery, not a replacement of it. Pattern-level conformance: Class-B diagnostics reuse the existing typed loud-failure pattern (`runtime.stage.unsupported_stage_type`, `stage_executor.py:175–181`) rather than altering it. |
| **SC-05** | **PASS** (design-level; dynamic confirmation in Phase 3) | The bridge consumes: canonical entry-point discovery and admission (`admit_plugin`, `plugin_admission.py:323–365`) fed unchanged by the CS-P2 loader; registry-mediated capability resolution per the ratified D10 model; governed invocation through the existing `DefaultToolInvoker` + `DefaultToolGovernanceEnforcer` chain (wiring verified at `run_chord.py:716–723`); refusal-before-execution via the existing refusal machinery (`tool_invoker.py:167–179`, audit-cited, unchanged). No bespoke admission, resolution or enforcement pathway is proposed. Phase 3 must demonstrate this dynamically before WS1-B can pass. |
| **SC-06** | **PASS** | The bridge implements the workspace-adapter interface consumed by the canonical bootstrap loop; it is not a runtime, scheduler, registry or engine. No second plugin registry, parallel capability-identity system, or new governance enforcer appears anywhere in the inventory. The canonical Chord bootstrap execution pathway (G-14 A′+D, principle C-1/C-3) is preserved by construction: `DefaultRuntimeLoop` remains the sole loop (A3-5 verified the production routing). |
| **SC-07** | **PASS WITH BINDING CONDITION** | Pinned files proposed for modification: `chorais/execution/admission.py` (CS-P3), `chord/bootstrap/run_chord.py` (A2), `chorais/scena/ast.py`, `chorais/runtime/stage_executor.py`, `chord/ir/builder.py`, and conditionally `chorais/runtime/context_builder.py`. The authorised pathway exists: the established re-freeze procedure (`.fugue/future/fcqr/AUTHORITY-AD-XM8-REFREEZE-01.md`; last exercise 2026-11-25; manifest `tests/fixtures/lockdown_manifest.json` — 397 entries, enforced by `tests/mvp/test_xm8_lockdown.py:45–72`). **Binding condition (carries C-O1):** the single re-freeze request must cover (i) the four pre-existing stale manifest entries recorded in WS1-OPENING-VERIFICATION-01 §2 (`node_executor.py`, `chord/emitter/common.py`, `chord/ir/builder.py`, `chord/ir/effective_builder.py` — stale at baseline, not repaired per §11) and (ii) every authorised pinned-file modification above, with per-file original/resulting digests recorded per Addendum B §B.5. No manifest edit occurs before that Authority act (ST-11). |
| **SC-08** | **PASS** | No proposed change touches `_TOOL_CAPABILITY_IDS` or `capability_for_tool_id` (`chorais/runtime/provider_binding_v1.py:9, :203`; export pinned by `tests/unit/test_runtime_api_surface_freeze_x140.py:76`), the `chorais.runtime.__all__` export freeze, the `provider_backed_tools.py` frozen literals, or any other frozen API symbol. Plugin capabilities participate through the D10 registry-mediated model via the bridge; the vocabulary is not extended (that was readiness conflict item 1, resolved by A-2 Option 1 without vocabulary contact). |
| **SC-09** | **PASS** | Persona/cluster/memory anchors already fail loudly (`runtime.stage.unsupported_stage_type`, A3-1 verified `:175–181`); 6b adds loud typed diagnostics for scheduling qualifiers (deferral to WS-4 recorded), which is a diagnostic, not a scheduler implementation. `delayed_echo` is sequentially invocable only (commission §8.3); no concurrency, joins or cancellation are proposed. No inventory item realises persona/cluster/scheduling behaviour. |
| **SC-10** | **PASS WITH BINDING CONDITION** | Accounting state at opening: the silent set identified by the audit and A3 findings — custom-stage invocations silently succeeding (3b), authored arguments unconsumed (3a), provider identity forced to `"default"` (4a), scheduling qualifiers dying silently (6b), L1 fields silently discarded (1a/1c) — is precisely the set the Class-B schedule closes, each as CONSUMED, DEFERRED-AUTHORISED (loud-diagnosed), or REJECTED-LOUD. Residual explicit non-realisation within WS-1: SP-07 partial (WS-3), SP-13/SP-14 specify-only (WS-4), persona/cluster realisation (WS-5/6, already loud), expansion-engine dual-role record and `validate_minor` exclusion (7b/7c, record-only). **Binding condition:** the machine-checkable disposition artefact (`chord/conformance/dispositions.py`, 8a) must be completed and its grammar-walk test passing before the WS1-A gate can be assessed; any executable construct absent from the table is a conformance failure (EBC-1A binding). |
| **SC-11** | **PASS** | A-1 (three-source carrier) is reflected: implementation is confined to the `admission.py` version-sourcing expressions (currently reading a nonexistent `ep.version` — every real distribution refused today, per the readiness D2 finding); entry-point name encodes `probe@0.1.0`; `ep.dist.version` cross-validation; manifest agreement; exact-match fail-closed; the synthetic `ep.version` doubles in `test_registry_autoload.py:76–87` are updated without a production compatibility exception. U2-A is reflected: `chorais/execution/hub.py` appears in no inventory item (existence verified; not modified). The CS-P4 instantiation question (Executor reading: contact = modification; `RuntimeRegistryHub` instantiation in a test fixture = consumption) is carried for Authority visibility per C-O4 — it cannot widen anything here because hub.py is excluded either way. U-3 is reflected: SP-15 covers the five routes (A3-5 confirms `chord run`/`run_chord_source` take the production path; the Sutarti leg uses pre-wired `SutartiRuntime`/`create_sutarti_api` with Sutarti unmodified, C-O4). |
| **SC-12** | **PASS** | All thirteen standing pauses remain in force; no inventory item requires or effects a lift. R-17-6 sixteen-concern ledger is incorporated by reference; no concern is reopened, reassigned, absorbed or silently closed. O-R10 remains binding (no `first_non_empty` representation as consensus is proposed). XM8 discipline: see SC-07. ADR-RX-01 paused; cluster execution/activation ungranted; certified-surface authority bounded to Class A + the A-2 extension. |

## 4. Proposed modification inventory

Complete inventory at scope-consistency time. Freeze class: **XM8-pinned** (re-pin required) / **unpinned** / **new**.

| # | Surface | Class | Purpose | Freeze |
|---|---|---|---|---|
| I-1 | New `chorais-probe` distribution (proposed location: new `distributions/chorais-probe/` packaging unit with its own `pyproject.toml`) | A (CS-P1) | Provider adapter, four operations, shell execution, manifest, `chorus.providers` entry point `probe@0.1.0`, provenance, packaged fixture | New/unpinned; independently installable |
| I-2 | New minimal YAML-to-PluginManifest loader module | A (CS-P2) | Feed `admit_plugin` unchanged; no execution authority | New/unpinned |
| I-3 | `chorais/execution/admission.py` version-sourcing expressions | A (CS-P3) | A-1 three-source carrier: `Name@Version` entry-point name, `ep.dist.version` cross-validation, manifest agreement, exact-match fail-closed | **XM8-pinned — re-pin (one event, with I-4..I-8)** |
| I-4 | `chord/bootstrap/run_chord.py` workspace-adapter construction/injection points (`:672–687`, `:716–723` region only) | A2 | Inject the plugin-invocation bridge as an additional workspace-adapter pathway; canonical loop, intrinsic tools, provider selection and governance preserved | **XM8-pinned — re-pin (same single event)** |
| I-5 | New unpinned plugin-invocation bridge module (workspace-adapter seam) | A2 | Connect admitted/resolved plugin capabilities to the governed invocation chain; fail-closed on unknown capability; no subprocess before authorisation | New/unpinned |
| I-6 | `chorais/scena/ast.py` | B | L1 carriage/disposition (1a/1b/1c); `entry_stage` carriage (1d); `.parts` hygiene (2a); authored `provider_id` extraction (4a) | **XM8-pinned — re-pin (same single event)** |
| I-7 | `chorais/runtime/stage_executor.py` | B | Tool-stage consumes `config["invocations"]` arguments (3a/5a); invocation-bearing custom stages loud-fail (3b) | **XM8-pinned — re-pin (same single event)** |
| I-8 | `chord/ir/builder.py` | B | Loud typed diagnostic for scheduling qualifiers, WS-4 deferral recorded (6b) | **XM8-pinned — re-pin (same single event)** |
| I-9 | `chorais/scena/canonicalisation/engine.py` + `drift_guard.py` | B | Honour authored `entry_stage`; loud on unknown reference (1d) | Unpinned |
| I-10 | `chorais/runtime/context_builder.py` | B (conditional 4b) | Explicit provider-reference loud validation; exercised only on opening-evidence justification (SC-03) | **XM8-pinned — re-pin (same single event, if exercised)** |
| I-11 | New `chord/conformance/dispositions.py` + grammar-walk test | B (8a) | Machine-checkable CONSUMED/DEFERRED-AUTHORISED/REJECTED-LOUD table; unlisted construct = conformance failure | New/unpinned |
| I-12 | Additive tests: SP-01..SP-06, SP-08..SP-12 (SP-15 per U-3); Class-B area tests; golden/regression extensions | A (CS-P5) + B (8b/8c) | Conformance and regression coverage | Unpinned |
| I-13 | Explicit recorded rewrites: 3 accepted golden/digest fixture families (per A3-3: `tests/golden/*/runtime_result.json` ×6, `ensemble/onboarding/examples/*/expected_canonical.json`, `tests/ecos_hello/expected/replay_digest.txt` + `records/EH-06-replay-record.json`) | B (C-O3) | Accommodate the 3b loudness change | Unpinned; rewrites explicit and recorded in D2/D9 |

**No modification** of any excluded surface appears in this inventory. Scope may not grow except by Authority determination (ST-1).

## 5. Freeze requirements summary

- **One consolidated re-freeze request** under the established procedure, covering: the four pre-existing stale manifest entries (opening §2) + I-3, I-4, I-6, I-7, I-8, and I-10 if exercised. Per-file: original digest, authorised change, applicable tests, resulting digest (Addendum B §B.5).
- No `lockdown_manifest.json` edit before the Authority re-freeze act.
- API export freeze (`x140`) and frozen vocabulary verified untouched throughout (SC-08).
- Doc-example determinism guard (`test_xm8_lockdown.py:74–96`) must stay green for any shipped example added under I-12.

## 6. Exclusion and stop-condition verification

Exclusion list restated in §2; verified against the working tree this session (`provider_backed_tools.py:13` literals; `provider_binding_v1.py:9/:203` frozen symbols; all excluded files present and unmodified). The binding stop conditions carry over unchanged, with two status notes:

- **ST-3** (hub contact): CLOSED by U2-A; any contradicting implementation evidence is a new authority question, not a self-grant.
- **ST-7** (unbound-target silent success): already confirmed as an existing defect at opening (A3-1) whose remedy is exactly Class-B B3/4b; ST-7 fires only if the necessary correction exceeds those surfaces.

All other conditions ST-1, ST-2, ST-4..ST-12 remain binding as issued. The bridge stop condition (commission §4.7) additionally binds I-5: contact with `provider_backed_tools.py`, `provider_adapter.py`, `tool_invoker.py`, `tool_governance.py` or any excluded surface during bridge implementation → stop and return.

## 7. Remaining Authority-facing items

1. **XM8 re-freeze request (SC-07/C-O1):** the single consolidated request described in §5, to be submitted with digests when the pinned modifications are complete. No manifest edit until ratified.
2. **CS-P4 instantiation reading (C-O4):** Executor's reading — certified-surface "contact" under CS-P4 means modification; instantiating `RuntimeRegistryHub` in a pre-wired test fixture is consumption, not contact. Submitted for visibility only; hub.py remains excluded in either reading, so no determination is required for WS-1 to proceed.
3. **Packaging path correction (recorded, no authority change):** readiness package D6 §"Non-conflict clarification" and D2 cite `chorais/pyproject.toml`; no such file exists — the core packaging is the repo-root `pyproject.toml` (verified: sole `pyproject.toml` in the tree; zero `[project.entry-points]` declarations). Substance preserved: core packaging remains excluded and unmodified; the probe distribution's packaging is separate (I-1) and permitted under CS-P1/D11. The probe's entry-point declaration therefore lives in the new distribution's own `pyproject.toml`, satisfying D11's "independently installable" requirement. Flagged so the Authority briefing carries the correction rather than a stale path.

## 8. Final opening recommendation

**PASS WITH CONDITIONS.**

All twelve consistency checks pass; two carry binding conditions (SC-07 consolidated re-freeze; SC-10 disposition-artefact completeness before the WS1-A gate). Three Authority-facing items are recorded (§7), none blocking behavioural implementation within the issued authority.

Behavioural implementation MAY commence (Phase 1, Class B semantic fidelity), subject to:

- C-O1..C-O5 from WS1-OPENING-VERIFICATION-01, restated and now enforced through this record;
- the modification inventory (§4) as the closed surface list;
- the stop conditions (§6) including the bridge stop condition;
- no `lockdown_manifest.json` edit before the consolidated Authority re-freeze.

A failed authority-boundary check cannot be waived by the Executor; any later discovery outside §4 stops implementation (ST-1).

End of WS1-SCOPE-CONSISTENCY-RECORD-01.
