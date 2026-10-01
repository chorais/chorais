# M.4.2 — Cognition Entry-Point Analysis (WS B)

**Batch:** HITL-3 / Batch M · **Phase:** M.4.2 · **Executor:** Zed (GC)
**Status:** COMPLETE — PAUSED UNDER M-S7
**Companion:** `implementation-surface-ownership-review.md`

Directive question answered here:

> *What is the authoritative runtime entry point today? What currently executes
> cognition? Which path is production? Simulation? Tooling? Abandoned? Is
> `CognitionEngineRuntime` genuinely the authoritative ingress, or merely the
> currently active ingress?*

Status legend: **Active** = reachable from a production entry point ·
**Dormant** = implemented + tested, no production caller · **Tooling** =
developer/debug surface · **Simulation** = simulated decisions · **Legacy** =
superseded, retained · **Dead** = defined but unreachable (no importer, no
registration).

---

## 1. Ingress inventory

### 1.1 `cognition/engine/runtime.py` — `CognitionEngineRuntime` facade — **ACTIVE · AUTHORITATIVE**

- Real implementation: ctor accepts hooks / memory / behaviour / epistemic_ops /
  weights / consensus / metadata / validator / trace / governance (:36-96);
  `execute(cluster_model, persona_models, context) -> CognitionExecutionResult`
  runs the orchestrator then `governance.evaluate_final_output` stamps
  metadata["governance"]; `execute_persona_only` at :98.
- Consumed by (verified importers): `cognition/cli/main.py:7`,
  `cognition/simulation/cli.py:6`, `cognition/tools/benchmark.py:5`,
  `cognition/tools/debug_personas.py:5`, `cognition/ui/persona_viewer.py:6`,
  `cognition/verification/runner.py:11`,
  `tests/integration/test_cognition_end_to_end.py:8`, and — the only
  chorais-package importer — `chorais/cli/cognition_integration.py:36`
  (itself unregistered, see 1.5).
- **No `chorais/chorais/runtime/**` file constructs it.** The production
  runtime has never called cognition.
- Known defect: TAB indentation. Known deficiency: no provider execution
  inside the pipeline (see 1.6).

### 1.2 `cognition/engine/__init__.py` — stub duplicate — **LEGACY**

- :3-10: "The implementations are stubs – methods simply raise
  NotImplementedError. This file serves as a contract and a starting point for
  the MVP implementation."
- Duplicate class `CognitionEngineRuntime` (:455-513) + stub result (:92-97).
- Import trap: `from cognition.engine import CognitionEngineRuntime` → stub;
  `from cognition.engine.runtime import CognitionEngineRuntime` → real. All
  observed consumers use the correct path; no consumer imports the stub
  variant today.

### 1.3 `cognition/cli/main.py` — cognition CLI harness — **TOOLING (the only full loop)**

- `run` (:100-171): resolve persona/cluster references
  (`cli/resolve.py` → `registry/resolve.py`) → facade `execute` (:131) →
  select persona → build persona prompt (:139) → `_build_client` (:52-56,
  provider flag > env > config > default) → **`client.generate(persona_prompt)`**
  (:140-141) → truncation detection → print selected persona / llm_output /
  trace_hash.
- Permissive rights on context construction (:47-48 family — governance
  context built without runtime governance resolution).
- This harness exercises engine + provider + trace end-to-end — it is the
  rehearsal environment M.3.1-E hypothesised, and the natural post-bridge
  validation surface.

### 1.4 `cognition/simulation/` — **SIMULATION**

- `simulation/cli.py:90-100` runs the facade on adapted JSON manifests;
  `simulation/persona_scoring.py:43` is one of only two provider call sites in
  cognition. Simulated decision-making; no runtime role.

### 1.5 Chorais-side cognition CLI — **DEAD (both designs)**

- `chorais/cli/cognition_commands.py` — `setup_cognition_commands` (:176-186)
  and `setup_cognition_standalone_commands` (:215-247) are defined but **never
  called**; wired to `cognition/execution_integration.py` handlers
  (:15-19, :28-38, :76-86, :124-134).
- `chorais/cli/cognition_integration.py` — `register_cognition_subcommand`
  (:59-69) defined but **never called**. Only chorais-package importer of
  `CognitionEngineRuntime` (:36). All five handlers are stubs/fabrications:
  placeholder run result (:243-250), fabricated explanation steps (:290-298),
  fabricated registry data (:328-341), fabricated trace with hard-coded
  2026-09-08 timestamps (:377-386), stub replay claiming
  `trace_hash_match: True` (:413-419). Uses `CLIOutputWrapper` + NATOS
  fragments/types (:20-24).
- `chorais/cli/main.py` contains **zero** occurrences of "cognition" (grep
  verified) — no cognition subcommand is registered in the production CLI.
- Competing-design risk: matrix #6 in `duplicate-intent-matrix.md`.

### 1.6 `cognition/execution_integration.py` (Phase 8B.9) — **DORMANT / TOOLING**

- CLI-diagnostics pipeline: `CognitionContext` (wall-clock timestamp default),
  `CognitionSemanticPipeline` (5 heuristic stages), six handlers
  (trace/profile/replay/determinism/lineage/distributed),
  `CognitionIntegrationRegistry` + `get_cognition_registry()` (:503-513).
- Pseudo-envelope stage :247-275 (`envelope_type: f"cognition.{cli_source}"`,
  `cognition_version: "8b9"` :266) — the D-10 retirement target.
- Consumers: unregistered `cognition_commands.py` +
  `tests/phase8b9_integration_tests.py:23-25` only. No production reachability.

### 1.7 Tooling / verification ring — **TOOLING / VERIFICATION**

- `cognition/tools/benchmark.py` (wraps engine stage methods with timers
  :83-93), `cognition/tools/debug_personas.py` (prompt dashboard :89-99),
  `cognition/ui/persona_viewer.py` (prompt preview :107-117),
  `cognition/debugger/bridge.py` (trace loading; consumed by
  `tests/integration/test_cognition_end_to_end.py:9`),
  `cognition/verification/runner.py` (deterministic two-runtime trace-hash
  comparison :76-86).

### 1.8 Dormant contract-family subsystems (context for ingress decisions)

- `cognition/crc/` (CIC→CEIT-1.5→1.7→1.8→1.9→EE-1.0 skeleton) — test-only
  importers (`tests/cognition/test_crc_assembler.py:1-11`,
  `test_execution_wrapper.py:1-11`).
- `cognition/replay/` (RDBC 1.0/RDE 1.0) — internal + tests only.
- `cognition/query/` (QNC 1.0) — internal + tests only.
- `cognition/contracts/` (CEG 1.0) — internal + tests only.
- `cognition/e2e_envelope/` (ECE 1.0) — internal +
  `cognition/final_verification/fvc_failure_classifier.py:9-16,154-166`.
- `cognition/runtime_orchestration/` (ROL 1.0 + DRE/ELE/EMM/MES/ODE/OVC/OVC2) —
  internal + tests only; future-facing (M.3.0-E).

---

## 2. Verdict — authoritative vs merely active

**`CognitionEngineRuntime` (the `engine/runtime.py` facade) is genuinely the
authoritative ingress, not merely the currently active one:**

1. It is the only complete ingress (full subsystem wiring: hooks, memory,
   behaviour, epistemic ops, weights, consensus, metadata, validator, trace,
   governance — :36-96).
2. It is the only ingress that stamps governance outcomes
   (`metadata["governance"]` via `evaluate_final_output`).
3. It is the only ingress with deterministic verification coverage
   (`verification/runner.py` trace-hash comparison).
4. The stub duplicate and the CLI harness both defer to its orchestrator; the
   CEIT chain (dormant) is a payload-discipline layer beneath the same
   contracts, not an alternative ingress.

**But it is not yet a production ingress:** no Chorais runtime path reaches
it, and its direct consumers are harnesses, tools, and tests. Authoritative
≠ attached. That attachment is exactly the M.4 Stage 3 work.

## 3. Path classification summary

| Path | Classification | Production? |
|---|---|---|
| Chorais runtime → persona/cluster/assembly executors → X.9 provider | Production workflow execution | Yes (no cognition) |
| `cognition/cli/main.py` → facade → provider | Tooling harness (full loop) | No |
| `cognition/simulation/cli.py` + persona_scoring | Simulation | No |
| `cognition/tools/*`, `ui/`, `debugger/` | Tooling | No |
| `cognition/verification/runner.py` | Verification | No |
| `cognition/engine/runtime.py` facade | Authoritative ingress (harness-attached) | Not yet |
| `cognition/engine/__init__.py` stub | Legacy | No |
| `cognition/execution_integration.py` (8B.9) | Dormant/tooling (pseudo-envelope) | No |
| `chorais/cli/cognition_commands.py` | Dead (unregistered) | No |
| `chorais/cli/cognition_integration.py` | Dead (unregistered, stub-filled) | No |
| CEIT chain (crc/invocation) | Dormant (test-covered) | No |
| ROL/DRE/ELE/EMM/MES/ODE/OVC/OVC2 | Dormant (future-facing) | No |

**Status: PAUSED UNDER M-S7.**