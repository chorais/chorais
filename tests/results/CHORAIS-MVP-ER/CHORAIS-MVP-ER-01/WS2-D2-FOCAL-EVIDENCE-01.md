# WS2-D2 — Focal Evidence: Cognition Loss, Arbitration, Fan-out, Failure, 33-Red Residual

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS2-SCOPE-REBASE-AND-TOOL-PLACEMENT-ASSESSMENT-01
**Executor:** Zed (FM-M7 Fugue-Fast) · **Assessment HEAD:** `e3feade3` · **Date:** 2026-12-22
All evidence read-only or tightly scoped test execution (commission §6). No product, test, fixture or pin modification.

## 1. Focal cognition-loss checks (mandatory)

### 1.1 `chorais/runtime/cluster_executor.py:159` — registry-route PersonaIR(cognition={})

Verified at HEAD. `_route_personas` resolves each `name@version` ref from the persona registry and reconstructs:

```python
routed_from_registry[key] = PersonaIR(
    name=name, version=version,
    cognition={},
    config=self._payload_to_persona_config(payload, registry, key),
    profile="major",
)
```

Only `provider`/`model` strings survive into `config`. Any other declared cognition field (purpose, weights, prompt-shaping hints) is discarded. **STILL LIVE.**

### 1.2 `chorais/runtime/assembly_executor.py:463` — node-route `_build_persona_ir` cognition={}

Verified at HEAD. Node-IR args merge into config; NodeIR carries no cognition field. For assembly *nodes* the empty cognition is structurally consistent with the node type, but any declared cognition of the referenced entity is not carried into the persona execution. **STILL LIVE (qualified).**

### 1.3 `chorais/runtime/assembly_executor.py:486` — `_build_cluster_ir` cognition={}

Verified at HEAD. When a cluster is invoked as an assembly node, the reconstructed `ClusterIR` carries `cognition={}`: declared cluster cognition is dropped before cluster execution. **STILL LIVE.**

### 1.4 NEW — `chorais/runtime/scena_executor.py:776-796` — stage-dispatch dual loss

Verified at HEAD. The managed-path stage dispatch builds, from a bare `target_ref` string:

```python
persona_ir = PersonaIR(name=target_ref, version="1.0.0", cognition={}, config={}, profile="major")
...
cluster_ir = ClusterIR(name=target_ref, version="1.0.0", cognition={}, config={}, profile="major")
```

This is a fourth cognition-loss point not named in the commission's focal list (the commission listed three). It is reported as an inventory addition, not a scope expansion.

**Consequence — REPRODUCED (narrow script, empty registries):**

Constructing exactly the IR shape the route builds (`ClusterIR(name="Router", version="1.0.0", cognition={}, config={}, profile="major")`) and executing it through `ClusterExecutor` with an empty `ExecutionContext` raises:

```
ClusterRoutingError: Cluster routing resolved zero personas
```

Routing chain (all read-verified): `_context_persona_bindings` → empty (metadata `persona_irs` written **only by tests**); `_extract_persona_refs` → empty (no cognition/config fields); `cluster_executor.py:56` raises. Production writers of `metadata["persona_irs"]`: none (grep over `chorais/` returns only the reader at `cluster_executor.py:228`).

Test-estate mask: `tests/mvp/scena/test_scena_e2e_golden_x1111.py::test_multi_node_...persona_cluster_targets` injects a fake `_E2EClusterExecutor`, so the real scena cluster route is never exercised against real routing anywhere in the suite.

**Classification:** the managed-path scena `cluster` stage is **unexecutable in production** (typed loud failure) unless a caller injects persona bindings; the scena `persona` stage executes but with fully synthetic identity (`cognition={}, config={}`, version hard-coded `1.0.0`).

### 1.5 `cluster_executor.py:172` — ref-extraction vs preservation

Verified: `fields.update(cluster_ir.cognition)` inside `_extract_persona_refs` is used solely to harvest `personas` list refs (`_parse_persona_ref`). No cognition value reaches execution state. The distinction the commission required is confirmed: this is extraction, not preservation.

## 2. Strategy / arbitration / weights

- **Managed path** (`cluster_executor.py:_arbitrate` ~line 254): first non-empty output in `sorted(persona_results)` order; metadata records `strategy/selected/attempted/successful/failed` but no declared strategy or weights. Comment anchors ALPHA-DEMO:2 Priority 4 + O-R10.
- **Canonical path** (`stage_executor.py`): default arbitration remains first_non_empty, but WS6-C M6 governed agreement is implemented: `_ws6c_authored_agreement_source` (`stage_executor.py:4337`) reads `consensus_behaviour { agreement { ... } }` from the authored cluster carriage **config**; validation is fail-closed before member dispatch; `explicit_member_weights` weighted procedures (WS6-D) resolve weights resolved against member references — "weights are always explicit; none are invented" (`stage_executor.py:5325`).
- **Declared cognition weights remain record-only** on both paths: `clusters/alpha-personas.json` (weights in cognition) has zero non-test consumers; the canonical carriage carries cognition but only validates its mapping-ness; the agreement evaluator reads config, not cognition.

## 3. Fan-out, concurrency, timeout/cancellation

- Managed path: sequential `for persona_key in sorted(...)` loop; no ThreadPool/asyncio anywhere in `cluster_executor.py`/`assembly_executor.py`; no stage timeout or cancellation.
- Canonical path: `_parallel_persona_work` (`stage_executor.py:4167`) dispatched via `ParallelCoordinator().join(...)` (`stage_executor.py:3888/3912`) under the `all` join strategy; `chorais/runtime/parallel_coordinator.py` implements deadline enforcement (`STATUS_TIMEOUT`, `CODE_PARTICIPANT_TIMEOUT = "runtime.join.participant_timeout"`, `CODE_TIMEOUT_PARTIAL = "runtime.join.timeout_partial"`) and deferred cancellation with bounded drain.

## 4. 33-red-test residual — re-rooted

**Provenance.** Root `chord-test-all-failures.json` (tracked, read-only): WS3-C-era full run, 18,523 executed, **39 failed + 1 error**, 40 files — matches WS3-C D11 "39+1". The WS3-C acceptance disposition classified this population as accepted drift pending a narrowly scoped post-WS-3 triage; the FCQR row `RC-WS3C-3` records the triage routing. **The triage commission was never issued** (no instrument exists anywhere in `.fugue/history/` or results) — a specific missing Authority decision.

**Tightly scoped re-checks executed at HEAD (allowed by commission §6):**

| Population | Result | Attribution |
|---|---|---|
| Batch O cluster tests (O1–O4) | 63 passed | Healed since WS3-C |
| admission_pipeline + registry_resolution + M5s3 | 34 passed | Healed |
| safety x442 | 26 passed | Healed |
| `tests/mvp/test_xm8_lockdown.py` | 32 failed subtests / 3 passed / 379 passed subtests | Exactly the LE-M5 report D14 standing attributed DS18 stale-manifest qualification (certified files amended post-freeze). NOT unexplained. |
| `tests/test_roundtrip_validation_g26.py` | 2 failed / 273 passed | Attributed below (§5) |
| `tests/fastlane/cli_diagnostics/test_cli_diagnostics_fastlane.py` | 1 failed / 4 passed | Attributed below (§6) |

**Residual classification:** the historical 33 count is **SUPERSEDED** (→ 39+1 WS3-C population → triage never commissioned → sampled populations now pass except the standing attributed XM8-lockdown subfailures and the two test-estate findings below). The unexamined remainder of the 40-file population is **UNVERIFIED** — a bounded triage commission remains the correct disposition vehicle. The original assessment's 85/100 confidence is not imported.

## 5. Attributed finding — roundtrip g26 (2 failures)

`test_roundtrip[tests/fixtures/wsle/language_features/dark/d01_duplicate_let.chord]` and `[d13_error_stage_body_foreach.chord]`.

- **Cause (verified):** the test honours only the `// @expect_ir_error` first-line marker convention; fixtures failing at *parse* are skipped (line 140), fixtures failing at *IR build* are skipped only when marked. The 16 WS-LE dark fixtures (added `15d0a2ce`, LE-M5 corpus commit) carry descriptive first lines with **no marker** (grep: 0/16). 14 of them fail at parse → skipped; `d01` (duplicate `let`) and `d13` (`for each` in ERROR-stage body) parse cleanly and fail at IR build → unmarked IR-level rejections are reported as roundtrip failures.
- **Classification:** attributed **test-estate convention gap** (WS-LE fixtures do not carry the roundtrip marker convention; the convention predates WS-LE). Not product drift. Not a grammar/runtime defect — the rejections themselves are correct.
- **Sweep-population resolution:** the LE-M5 full-unit sweep invoked `pytest tests/unit` (WSLE-M5 report line 152); `test_roundtrip_validation_g26.py` lives at `tests/` root and was **never in the sweep population**. The two failures therefore imply **no discrepancy against the recorded LE-M5 result (11,913/3/12/400)**.

## 6. Attributed finding — fastlane diagnostics pin (1 failure)

`test_snapshot_scena_ir_and_effective_ir_dumps_are_stable` — ir digest mismatch at line 144.

- **Both ir and eff pins have moved** (the test aborts at the ir assertion before reaching the eff assertion; isolated reproduction confirms eff also differs).
- **Attribution by digest inversion (commission-sanctioned method):** stripping ONLY `foreach_blocks` from the payloads reproduces **both** previous pins exactly (`946b8a40…` ir, `e397671b…` eff). The scena pin `d40faff6…` is unchanged.
- **Cause:** WS-LE LE-M3 bounded `for each` additive IR carriage serialises `foreach_blocks: []` on every stage — the same sanctioned additive-carriage pattern as WS6-D D2-L3 (`binding_decls`) and D2-L4 (`if_statements`), whose comment trail records reconciliation **deferred to programme-close per AD-10/E3**.
- **Classification:** attributed diagnostic-fingerprint movement from accepted WS-LE carriage; governed canonical form unchanged; NOT unexplained drift; NOT product drift.
- **Sweep-population:** `tests/fastlane/` is outside `tests/unit` → outside the LE-M5 sweep population; no LE-M5 record discrepancy.

## 7. Failure/error propagation in scope

- Managed path: `ClusterRoutingError` / `ClusterArbitrationError` typed failures; assembly `_propagate` is assembly-level only; no WS-7 canonical error carriage on the managed cluster route (the managed path predates WS-7 typed-error vocabulary and does not emit `canonical_error` structures).
- Canonical path: stage failures carry WS-7 canonical errors (`canonical_error(code=…)`, `origin="stage_executor"`, metadata); WS-6-A ceiling gate fails closed before dispatch; WS6-C agreement validation fails closed before member dispatch.

— WS2-D2 END —
