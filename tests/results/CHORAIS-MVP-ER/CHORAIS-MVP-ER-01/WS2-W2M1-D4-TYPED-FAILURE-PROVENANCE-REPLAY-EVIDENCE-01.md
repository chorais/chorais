# W2-M1-D4 — Typed Failure, Provenance, Governance and Replay Compatibility Evidence

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01`
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `4a4ff049`

## 1. Typed failure evidence (live capture, unresolvable persona stage target)

Executed `Missing@1.0` persona stage against the real-route hub with declared population registered. Live result:

```
run status: failed | node status: failed | provenance outcome: failed
diagnostic keys: [code, details, error_code, error_type, message, provenance_ref]
error_code:  runtime.scena.execution_failed
error_type:  TypedScenaExecutionError
source:      PersonaExecutionError   (details["source_error_type"])
message:     Persona declaration 'Missing@1.0' is not resolvable: no declared payload for
             'Missing@1.0' in the persona registry
```

Cluster-stage equivalents carry `source_error_type = ClusterRoutingError` (e.g. `Cluster declaration '…' is not resolvable: no declared payload …`; zero-declared-members bare `ClusterIR` still reproduces the historical `Cluster routing resolved zero personas` typed failure). None is disguised as success; none fabricates output.

## 2. Provenance evidence

- Failed nodes: `provenance["outcome"] == "failed"` with typed wrapper identity (`TypedScenaExecutionError`, `runtime.scena.execution_failed`) and preserved source error type — WS-7 attribution shape unchanged.
- Successful real-route cluster execution: `cluster_log` diagnostics include `cluster.persona.execute.ok persona=<Name@Version>` per executed member; provenance/journal surfaces untouched by the diff.
- Governance refusal precedence untouched: governance-related scena suites in `tests/mvp/scena/` (governance typed errors, failure cascade) pass unchanged (106/106).

## 3. Replay compatibility

- WS-7 M1–M4 suites (`test_ws7_m1_governance_evidence.py`, `test_ws7_m2_error_taxonomy.py`, `test_ws7_m3_error_propagation.py`, `test_ws7_m4_ad5_compatibility.py`, `test_ws7_m4_stage_router.py`): **178 passed** — canonical error identity, attribution, accepted-output journal and zero-call recorded replay contracts verified unchanged on the modified runtime.
- Zero-call replay relies on accepted-output journaling, which W2-M1 does not modify; no journal/provenance code path was edited (diff limited to target resolution and carriage — D2 §1).
- `merge_cognition_and_config` / `_persona_fields` consumer semantics unchanged: carriage keeps cognition and config separate; collision resolution remains consumer-side (config wins), so replay of recorded cognition/config IR is unaffected.

## 4. Boundary verification

- `test_runtime_api_surface_freeze_x140.py` + `test_runtime_api_freeze_x141.py`: passed — x140/x141 API surfaces unchanged (helpers are module-private, no exported surface added).
- WS6-A/B/C/D suites: passed except the three standing carried qualifications (C-1 M7 exempt-surface digest, C-2 persona M7 pin, C-3 DS18 stale XM8 manifest constant), reproduced and attributed — carried, never waived.
- No new public API; no second evaluator/resolver/scheduler; no grammar or CLE syntax.

— W2-M1-D4 END —
