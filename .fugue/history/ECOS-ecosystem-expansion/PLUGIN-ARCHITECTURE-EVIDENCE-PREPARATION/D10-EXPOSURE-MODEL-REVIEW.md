# D10 — Exposure Model Review

| Field | Value |
|---|---|
| Work unit | Plugin Architecture Evidence Preparation Review |
| Deliverable | D10 · Exposure Model Review |
| Status | COMPLETE |
| Date | 2026-10-22 |
| Commission | AUTHORITY-COMMISSION_PLUGIN-ARCHITECTURE-EVIDENCE-PREPARATION-REVIEW — Area 10 ("one of the most valuable areas") |
| Boundaries | Evidence only. No design, no ADR authoring, no optimisation, no invention. DP-7: evidence ≠ acceptance. |
| Classification | **Present** · **Implied** (inference labelled) · **Missing** (absence by recorded search) · **Unknown** |

Paths are repository-relative. ECOS-D records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-D/`.

---

## 1. Exposure chain census

| Exposure route | Evidence | Locator | Classification |
|---|---|---|---|
| Direct invocation (in-process) | Registry `get` / hub `get_entry` (incl. fallback synthesis) | `chorais/execution/runtime_registry.py` L9–49; `chorais/execution/hub.py` L375–417 | Present |
| Gated provider invocation | `invoke_provider` X.9-gated | ECOS-D:5 record (recorded locator L239–241) | Present |
| CLI Mode B (external operator) | `chorais cognition run <query> --persona <ref> [--provider <name>]` — authoritative Mode B surface per ADR-0092 R7; `run_cognition_delegation` seam; handler builds real hub + delegation request + context + transport when `--provider` set; deterministic path unchanged byte-for-byte when unset; `--model` required with `--provider` (loud resolution) | `chorais/cli/cognition_integration.py` L1–11, L61–65, L148–158, L183–187, L645–669, L923–934; `chorais/cli/cognition_commands.py` L125–129, L53–63; `chorais/cli/provider_transport.py` L1–25, L154–205 | Present |
| Delegated substrate (shared mechanism) | `execute_delegated_provider_request` — one mechanism for host and CLI; CR-08 gate parameterised | `chorais/runtime/delegated_provider.py` L21–97; `chorais/runtime/persona_executor.py` L872–893 | Present |
| Cluster-actor route | `ChorusExecutor.execute` delegates to `run_cognition_delegation` with `actor_type="cluster"` | `chorais/runtime/chorus_executor.py` L72–82 | Present |
| Through Sutarti (in-process, cross-package) | `sutarti/cli/main.py` L259–270 imports 8 chorais registries + `RuntimeRegistryHub`; `RegistryHubRuntime` isinstance guard; `_load_chorais_runtime_hub` / `_load_chorais_execution_engine` (chorais `ExecutionEngine` with hub as provider_registry + registry_hub); error mappers import `chorais.runtime.mcp.unified_error_mapping` | `sutarti/cli/main.py` L259–270; `sutarti/engine/registry/hub.py` L33–40; `sutarti/engine/runtime/engine.py` L982–993, L1003–1010 | Present (import-level coupling) |
| Web API | `/api/runtime/plugins` endpoint — web plugin system visibility; presence frontend (Registry.ts / loader.ts) | `docs/spec/test_plugin_hot_reload_x27.md` | Present (web plugin system) |
| Websocket surfaces | `sutarti/web/websocket_handlers.py` imports `chorais.web.live.resilience` | recorded census | Present (cross-package import) |
| Plugin → plugin invocation | No evidenced mechanism; registry indirection exists, but no recorded call path between plugin-contributed objects | — | Missing |
| General external API exposure of substrate plugins | Not recorded | — | Unknown |

## 2. Exposure asymmetries

1. **Two exposure systems:** substrate entry-point plugins (registry-mediated) vs web UI plugins (`/api/runtime/plugins` + presence frontend) — PG-7.
2. **Governance carriage differs by route:** host in-process invocation pins `require_governance_carriage=True`; the CLI operator route passes False with the operator invocation as authorisation, X.9 gate remaining enforcement (ECOS-D:5; `chorais/cli/provider_transport.py` L161–171, L198–205).
3. **Boundary style:** Sutarti consumes Chorais by direct import (in-process) at the recorded sites — no protocol boundary there; contrast with the EBA-P boundary model (ADR-0093 §3 L156–185, §5 Protocol L230–260).

## 3. The authority's questions answered

- **Invoked directly?** Yes — registry `get` / `get_entry`.
- **Called through Sutarti?** Yes — import-level, in-process.
- **Exposed via Chorais API?** Web plugin system yes (`/api/runtime/plugins`); substrate plugins via a general API — Unknown.
- **Exposed to external callers?** Yes — CLI Mode B; websocket surfaces at import level.
- **Can it call other plugins?** Missing — no evidenced mechanism.

## 4. What remains unknown

1. Whether substrate plugins gain an API/websocket exposure surface distinct from registry access.
2. Whether Sutarti↔Chorais coupling migrates to a protocol boundary (EBA-P §5) or remains import-level.
3. Whether plugin→plugin invocation will exist — registry indirection could enable it; nothing is recorded.