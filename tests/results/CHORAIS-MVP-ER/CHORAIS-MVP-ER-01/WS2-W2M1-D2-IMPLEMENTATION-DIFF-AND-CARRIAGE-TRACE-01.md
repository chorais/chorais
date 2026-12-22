# W2-M1-D2 — Implementation Diff and Cognition-Carriage Trace

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `4a4ff049`

## 1. Diff inventory (working tree at time of writing; committed in D7)

| File | Change |
|---|---|
| `chorais/runtime/cluster_executor.py` | +70/−1: shared helpers `_plain_value_to_value_ir` + `_declared_payload_fields`; declared-cognition carriage in `_route_personas`; additive `persona_ids` harvest in `_extract_persona_refs` |
| `chorais/runtime/assembly_executor.py` | +90/−8: `_resolve_declared_payload`; declared cognition/config carriage in `_build_persona_ir`/`_build_cluster_ir`; pre-existing `AssemblyNodeError` mis-construction corrected (see §4) |
| `chorais/runtime/scena_executor.py` | +181/−18: stage-target declaration resolution (`_stage_category_registry`, `_lookup_declared_payload`, `_resolve_stage_target`, `_resolve_stage_persona`, `_resolve_stage_cluster`); stage dispatch now resolves declared targets |
| `tests/unit/test_ws2_w2m1_cognition_carriage.py` | NEW, 633 lines, 18 tests |

Total: **3 files changed, 314 insertions(+), 27 deletions(−)**. No new runtime module, no new evaluator/resolver/scheduler/engine, no grammar/CLE syntax, no fixture/manifest/pin/protected-surface change.

## 2. Carriage trace — loss point by loss point

### LP-1 `cluster_executor.py` `_route_personas` (assessment line 159)
Registry-routed persona reconstruction previously built `PersonaIR(cognition={}, ...)`. Now `cognition=_declared_payload_fields(payload, "cognition")` — declared cognition converted to ValueIR (`StringIR`/`BooleanIR`/`NumberIR`/`NullIR`/`ListIR`/`MapIR`); non-convertible values skipped, never fabricated. `_payload_to_persona_config` unchanged. Consumer merge (`_persona_fields`: cognition then config) preserves config-overrides-cognition on collision.

### LP-2 `assembly_executor.py` `_build_persona_ir` (assessment line 463)
Referenced persona payload resolved via `registry_hub.personas.get("Name@Version")` through `_resolve_declared_payload` (any lookup failure → `None` → pre-W2-M1 behaviour exactly). Declared cognition carried; declared config carried by `setdefault`; top-level `provider`/`model` binding fills first (matching the registry's established binding view), then the payload `config` block fills only what the binding did not declare. Node-level config overrides the declaration. Node-level `provider`/`model` override the declared binding. Absence keeps prior behaviour — payload-absent nodes never fail and never gain fabricated values.

### LP-3 `assembly_executor.py` `_build_cluster_ir` (assessment line 486)
Cluster payload resolved via `registry_hub.clusters.get(...)`. Declared cognition carried verbatim under its declared keys; declared `persona_ids` member list carried (via `cognition.setdefault`) under its declared key; declared config carried by `setdefault` (node `args` override). Declared NodeIR absence of a cognition field is distinguished from the referenced entity's declared cognition — node cognition is never fabricated.

### LP-4 `scena_executor.py` `_execute_node` stage dispatch (assessment lines 776–796)
Persona/cluster stage targets previously reconstructed as `PersonaIR/ClusterIR(name=target_ref, version="1.0.0", cognition={}, config={})`. Now resolved through the persona executor's `registry_hub` (same coerced-hub route `ClusterExecutor` uses):
- `Name@Version` resolves exactly; bare name resolves only via exactly one registered version (sorted `list()` prefix scan) — deterministic, no invention.
- Zero matches → typed failure; multiple matches → typed "ambiguous" failure naming the registered versions.
- Resolved declaration carries cognition, declared config, top-level binding, and the resolved version.
- **No resolvable registry (stub-executor populations)** → the pre-W2-M1 fallback IR shape exactly (`version or "1.0.0"`, `cognition={}`, `config={}`) — existing managed scena populations unaffected (guarded by `test_stub_executor_fallback_shape_preserved`).

### M1-B real managed cluster-stage executability
`_resolve_stage_cluster` resolves the declared member list; the real `ClusterExecutor` route executes actual declared members through `PersonaExecutor` → registry → provider. A bare synthetic `ClusterIR` with no declared members fails typed (`ClusterRoutingError`), never disguised as success. The flagship integration test executes both declared members through the REAL route with **no fake executor substitution** (AC-03).

## 3. Typed-error construction correction (disclosed, pre-existing defect)

The PC-2/ADR-0151 versionless-`using` raises inside `_build_persona_ir` and `_build_cluster_ir` (pre-existing code, not introduced by W2-M1) called `AssemblyNodeError(message)` with a single string — the message landed in the `node_id` parameter and the required `reason` was missing, so the documented fail-closed rejection surfaced as `TypeError`, not the canonical typed error. Corrected to `AssemblyNodeError(node_id, reason)` — same fail-closed semantics, correctly typed (AC-04). No existing test asserted the broken `TypeError`. This is the only behaviour correction beyond carriage and is disclosed here for Authority review.

## 4. Precedence statement (binding)

1. Node-level config (`node_ir.args`) overrides all declared payload config.
2. Payload top-level binding (`provider`/`model`) overrides the payload `config` block (consistency with `PersonaRegistry.get_persona_binding`, which reads the top-level binding).
3. Payload `config` block overrides payload `cognition` at the consumer merge only (`_persona_fields` / `merge_cognition_and_config`) — carriage keeps the fields separate; no collision flattening in carriage.

## 5. What was NOT changed

Canonical Chord authored-identity carriage; WS6-C/D agreement/decision semantics; WS-4 `ParallelCoordinator`; WS-7 error identity/attribution/journal/zero-call replay; XM8/M7/parser pins; reserved-word pin 118; all fixtures/manifests; no second engine; no new grammar; CLE `CHORD-LANGUAGE-EXTENSIONS` untouched (OPEN / DESIGNED / RATIFIED / NOT STARTED).

— W2-M1-D2 END —
