# W2-M1-D1 — Entry Evidence, Current-Path Ownership Map and Impact Ledger

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01
**Workstream:** WS-2 (Cognitive Orchestration Realisation, D-REG-1 adjudicated)
**Milestone:** W2-M1 (M1-A cognition carriage + M1-B real managed cluster-stage executability)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Entry HEAD:** `4a4ff049` (main; commission recorded; local only, no remote push)
**Entry scratch:** 15 pre-existing untracked entries (unchanged; preserved).

---

## 1. Entry verification (commission §1)

| Precondition | Verified |
|---|---|
| HEAD `4a4ff049` on `main`, commission + D-REG-1 recorded | YES (`git log`; commission verbatim at `4a4ff049`) |
| WS-LE closure recorded (Gate A `2fa5c70b`, Gate B `26d67d1f`) | YES (session-log/tranche-map/active-tranche entries present) |
| WS2-D1..D7 assessment evidence present | YES (`WS2-ALL-EVIDENCE-DELIVERABLES.md`; assessment commit `ebbde6d9` lineage) |
| x140 frozen API list | YES — `chorais/runtime/api_freeze_manifest.json`: `api_surface_version 1.0.0-beta`, 76 `frozen_symbols`, frozen modules `chorais.runtime`, `chorais.runtime.entrypoint`. Executor symbols frozen: `ScenaExecutor`, `StageExecutor`, `DefaultStageExecutor`, tool executors. Freeze test: `tests/unit/test_runtime_api_freeze_x141.py` (metadata checks use `issubset` — additive metadata keys permitted; signatures must not change). |
| Pre-existing scratch preserved | YES — 15 entries inventoried, none touched by this commission so far |

## 2. Current-path ownership map (verified at entry HEAD)

### Loss point 1 — `chorais/runtime/cluster_executor.py` `_route_personas`
- Context-bindings route first (`metadata["persona_irs"]` — **test-only writers**, no production writers; confirmed by grep over `chorais/`).
- Registry route: refs harvested from `cluster_ir.cognition/config` field `personas` (ListIR of `StringIR` `Name@Version`); each ref resolved via `registry.get("Name@Version")` on the persona registry exposed through `persona_executor.registry_hub`; `PersonaIR(..., cognition={}, config=_payload_to_persona_config(payload))`. **Declared cognition dropped.** Payload `provider`/`model` only → config (with `resolve_provider_mapping` fallback).
- Registry payloads are plain dicts (`PersonaRegistry.register_persona_payload(name, version, payload)` keys `Name@Version`).

### Loss points 2/3 — `chorais/runtime/assembly_executor.py` `_build_persona_ir` / `_build_cluster_ir`
- `using` refs are fail-closed `Name@Version` (PC-2 / ADR-0151: versionless → `AssemblyNodeError`).
- Persona route: node `providers`/`models`/`args` → config; **declared persona-payload cognition not resolved or carried** (`cognition={}`); node-declared provider is required (payload declarations never consulted).
- Cluster route: `ClusterIR(..., cognition={}, config=node_ir.args)`; **declared cluster-payload cognition (incl. member lists) not carried**.
- Registry access available via `self._persona_executor.registry_hub` (coerced hub exposes `.personas` / `.clusters` RuntimeRegistry with `get(Name@Version)` and `list()`).

### Loss point 4 — `chorais/runtime/scena_executor.py` `_execute_node` stage dispatch
- Persona stage: `PersonaIR(name=target_ref, version="1.0.0", cognition={}, config={}, profile="major")` — bare target ref, **empty cognition/config, hard-coded version**.
- Cluster stage: `ClusterIR(...)` same shape → real `ClusterExecutor` route harvests zero refs → reproduced `ClusterRoutingError: Cluster routing resolved zero personas` (WS2-D2 §1.4).
- `target_ref` from `_resolve_target`: `node["persona"]` / `node["cluster"]` values (bare names or `Name@Version`).
- **Test-estate mask confirmed:** managed scena tests (`test_scena_e2e_golden_x1111.py`, `test_scena_provenance_golden_x116.py`, x11 series) inject stub/fake persona & cluster executors; no managed-path test executes the real persona or cluster stage route. The fake `_E2EClusterExecutor` will NOT be used in the new acceptance test (commission §2 M1-B).
- Failure carriage: typed errors raised in `_execute_node` surface via `_build_failed_node_result` with typed payload (`error_code`/`error_type`/`details`) — existing canonical path for explicit dark failures.

### Declaration sources (authorised, existing)
- **Persona registry payloads** (`registry_hub.personas`): plain dicts; existing convention `{provider, model}` (+ arbitrary declared fields; `cognition` mapping where declared).
- **Cluster registry payloads** (`registry_hub.clusters`): repo convention `clusters/alpha-personas.json`: `cluster_id, version, description, cognition{...}, config{...}, persona_ids [...], weights, metadata`. Member list vocabulary on the managed path is **`persona_ids`**; the authored-Chord cluster cognition vocabulary is **`personas`** (both harvested additively — see §3).
- **`merge_cognition_and_config` / `_persona_fields` semantics (binding):** consumers merge cognition then config → config overrides cognition on collision. Carriage preserves this by keeping declared cognition and config in their separate IR fields; no collision logic in the carriage itself.

### Existing engines (binding, reused unchanged)
`ClusterExecutor` (deterministic sorted-key fan-out, first_non_empty arbitration, honest metadata), `AssemblyExecutor` (Kahn ordering, per-node typed wrap `AssemblyNodeError`), `PersonaExecutor` (provider resolution precedence: context override → expansion → persona fields → typed `PersonaExecutionError`), canonical Chord `StageExecutor` path — untouched by W2-M1.

## 3. W2-M1 design (additive carriage only)

1. **Shared conversion helpers** — added to `chorais/runtime/cluster_executor.py` (module-level private functions; no new module) — **as implemented, M1.1 amendment 1**: the two planned helpers were consolidated into one key-parameterised helper plus one converter:
   - `_plain_value_to_value_ir(value)` — converts a plain JSON-able value to ValueIR (`StringIR`/`BooleanIR`/`NumberIR`/`NullIR`/`ListIR`/`MapIR`); returns `None` for non-convertible values — never fabricates.
   - `_declared_payload_fields(payload, key)` — reads declared mapping `payload[key]` (`"cognition"` or `"config"`) and converts each value via `_plain_value_to_value_ir`; non-convertible values are skipped, never fabricated.
   - Reused (imported) by `assembly_executor.py` and `scena_executor.py` (both already import from `cluster_executor`).

2. **`cluster_executor._route_personas`** — routed `PersonaIR` receives `cognition=_declared_payload_fields(payload, "cognition")` (was `{}`); `_payload_to_persona_config` unchanged; consumer merge preserves config-overrides-cognition.

3. **`cluster_executor._extract_persona_refs`** — additively harvests declared member list key `persona_ids` (registry payload vocabulary) alongside the existing `personas` key (authored vocabulary). Refs still parsed as strict `Name@Version`.

4. **`assembly_executor._build_persona_ir`** — resolves the referenced persona payload (`registry_hub.personas.get("Name@Version")`); carries declared cognition into `PersonaIR.cognition`; carries declared payload `provider`/`model` into config **only where the node does not already declare them** (node config overrides declaration). **M1.1 amendment 2 — declared precedence refined during implementation:** declared precedence is node config > payload top-level binding (`provider`/`model`, matching the registry's established binding view via `get_persona_binding`) > payload `config` block; the top-level binding never loses to a supplementary `config` field of the same declaration. Registry lookup failure (payload absent / no registry) preserves today's behaviour exactly — no fabricated values, no new failure mode for payload-absent nodes (node-declared provider remains required).

5. **`assembly_executor._build_cluster_ir`** — resolves the referenced cluster payload (`registry_hub.clusters.get(...)`); carries declared cognition (including declared `persona_ids` member list, carried verbatim under its declared key); config remains node `args` (overrides). Lookup failure preserves today's behaviour.

6. **`scena_executor._execute_node` stage dispatch** — persona/cluster stages resolve the target declaration through the executor's registry (`persona_executor.registry_hub`, the same coerced-hub route used by `ClusterExecutor`):
   - `Name@Version` refs resolve exactly; bare names resolve by unique registered version (`list()` scan for `Name@`); **multiple registered versions → typed failure (ambiguous); zero → typed failure (unresolvable)**.
   - Resolved declaration: cognition and declared config carried into the IR; resolved version used (never invented).
   - **No resolvable registry (stub executors in existing tests)** → today's exact fallback IR shape (empty cognition/config; version "1.0.0" for bare refs; parsed name/version for `Name@Version` refs) — existing managed scena populations unaffected.
   - Persona stage unresolvable target with a resolvable registry → typed `PersonaExecutionError` ("persona declaration not resolvable"); cluster stage → typed `ClusterRoutingError` ("cluster declaration not resolvable / resolves zero personas"). Both surface through the existing `_build_failed_node_result` typed payload — never disguised as success.
   - Real managed cluster stage with a declared member list executes through the real `ClusterExecutor` route (M1-B acceptance test; no fake executor).

## 4. Impact ledger

| File | Change | Surface risk |
|---|---|---|
| `chorais/runtime/cluster_executor.py` | Additive conversion helpers; `cognition` carriage in `_route_personas`; `persona_ids` harvest in `_extract_persona_refs` | Low — additive fields; existing populations use `{}` cognition or authored `personas` key |
| `chorais/runtime/assembly_executor.py` | Declaration resolution + cognition/config carriage in `_build_persona_ir`/`_build_cluster_ir` | Low — existing tests register no persona/cluster payloads → behaviour unchanged |
| `chorais/runtime/assembly_executor.py` (typed-error correction) | **M1.1 amendment 3:** two PRE-EXISTING latent defects on the touched path — the PC-2/ADR-0151 versionless-`using` raises in `_build_persona_ir`/`_build_cluster_ir` called `AssemblyNodeError(message)` with a single string (message lands in `node_id`; required `reason` missing → `TypeError`, not the documented typed rejection). Corrected to `AssemblyNodeError(node_id, reason)` so the fail-closed versionless rejection surfaces as the canonical typed error (AC-04). No behavioural widening: the same fail-closed rejection, now correctly typed. | Low — previously unreachable-as-typed path; no existing test asserted the broken `TypeError` |
| `chorais/runtime/scena_executor.py` | Target declaration resolution in stage dispatch | Low — stub-executor tests have no registry → legacy fallback; real-route populations are new |
| Tests (new) | Focused unit tests per loss point + real-route integration golden/dark | New files only |

**Protected surfaces:** no changes planned to XM8, M7 pins, parser pins, certified surfaces, manifests, grammar, NATOS, blueprints. `ScenaExecutor` is a frozen symbol — internal private-method changes only; no public signature changes; freeze test `test_runtime_api_freeze_x141.py` in regression set.

**x140/API surface:** no signature changes; additive execution metadata only (freeze manifest metadata check is `issubset`).

**Not in scope (commission §3):** W2-M2 parallelisation, W2-M3 arbitration metadata, plugin/tool work, CLE, second engines, grammar.

## 5. Targeted regression population (planned)

- `tests/unit/test_cluster_executor.py`, `tests/unit/test_assembly_executor.py`, `tests/unit/test_execution_cluster.py`, `tests/unit/test_execution_assembly.py`, `tests/unit/test_runtime_context.py`
- `tests/mvp/scena/` (managed scena populations incl. x1111 e2e golden/dark, provenance, governance typed errors, failure cascade)
- `tests/unit/test_runtime_api_freeze_x141.py` (x140 freeze)
- WS-7: `tests/unit/test_ws7_m*.py`; WS6: `tests/unit/test_ws6a_cluster_dispatch.py`, `test_ws6b_collective_results.py`, `test_ws6c_*.py`, `test_ws6d_*.py`
- Full-unit sweep deferred to milestone gate per commission §4 M1.3 (decision documented in D5).

## 6. Standing expected failures (carried, NOT to be "fixed" here)

- M7 exempt-surface digest pin; persona M7 pin; DS18 stale XM8 manifest constant (LE-M5 C-1..C-3 accepted carried qualifications).
- Roundtrip g26 d01/d13 marker-convention gap; fastlane `foreach_blocks` fingerprint movement (successor concerns).
- WS3-C historical 39+1 residual (RC-WS3C-3 triage unissued — separate successor).

## 7. Dated amendments (truthfulness record)

**2026-12-22, M1.1 execution:** original §3 planned helper names `_declared_cognition_fields`/`_declared_config_fields` were consolidated during implementation into `_plain_value_to_value_ir(value)` + `_declared_payload_fields(payload, key)` (amendment 1, §3.1/§3.2 corrected in place above); §3.4 declared precedence refined (amendment 2); the pre-existing `AssemblyNodeError` mis-construction found and corrected on the touched path (amendment 3, §4). The original planned text was never committed, so amendments are recorded here and in-place rather than by supersession of a committed artefact. No protected surface, pin, fixture or language file was touched.

— W2-M1-D1 END —
