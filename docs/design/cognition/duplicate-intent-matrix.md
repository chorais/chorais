# M.4.2 — Duplicate Intent Matrix

**Batch:** HITL-3 / Batch M · **Phase:** M.4.2 · **Executor:** Zed (GC)
**Status:** COMPLETE — PAUSED UNDER M-S7
**Companion:** `implementation-surface-ownership-review.md` (WS E summary; §7 matrix)

Purpose: identify every location where a proposed M.4.1 implementation would
**duplicate an existing intent**, and flag HIGH RISK candidates. Evidence is
importer-census based (`chorais/**/*.py` greps, 2026-09-29).

Risk legend: **HIGH RISK** = an implementer could realistically target the
wrong surface or create a second authoritative copy · MEDIUM = confusion/
churn risk · LOW = cosmetic or documented.

---

## Matrix

| # | Surfaces in collision | Ownership | Status | ADR-0092 relationship | Risk | Note |
|---|---|---|---|---|---|---|
| 1 | `cognition/engine/runtime.py:36-96` `CognitionEngineRuntime` (real facade) **vs** `cognition/engine/__init__.py:455-513` `CognitionEngineRuntime` (stub, NotImplementedError) | Cognition engine | Active vs Legacy | Ingress owner vs dead stub | **HIGH RISK** | Same class name; resolution depends on import path. All current consumers import from `cognition.engine.runtime` (verified: cli/main.py:7, simulation/cli.py:6, tools/benchmark.py:5, tools/debug_personas.py:5, ui/persona_viewer.py:6, verification/runner.py:11, chorais/cli/cognition_integration.py:36). Stub consolidation → M.5. Bridge ingress MUST be the facade. |
| 2 | `chorais/runtime/provider_runtime.py:239-249` `invoke_provider(context, provider, request)` (X.9-gated, live) **vs** `cognition/invocation/provider_invoker.py:10-29` `invoke_provider(provider_name, cic_data, registry)` (CEIT-1.5, dormant) | Chorais runtime vs Cognition dormant | Active vs Dormant | Provider invocation authority vs dormant duplicate | **HIGH RISK** | Identical function name, incompatible signatures/contracts, duplicate intent (provider invocation). Bridge work must not adopt CEIT-1.5 as the delegation provider path without a ruling (decision package: provider dispatch ownership). |
| 3 | Runtime `ExecutionContext` (e.g. `chorais/runtime/provider_runtime.py:239` signature; `runtime_loop_v2`, executors) **vs** `cognition/engine/contracts.py:76-91` `ExecutionContext` | Chorais runtime vs Cognition engine | Active vs Active | Boundary translation requirement | **HIGH RISK** | Same name, different fields/semantics. The delegation contract family must not mint a third context; translation happens at the seam, owned by Chorais. |
| 4 | `cognition/crc/replay_envelope.py` (EE-1.0 wrapper skeleton; replay_id uuid4, utcnow) **vs** `cognition/replay/replay_envelope.py` (RDE 1.0 `ReplayEnvelope` schema) | Cognition response chain vs Cognition replay | Dormant vs Dormant | EE-1.0 (M-S8 protected) vs cognitive replay provenance | MEDIUM | Same filename in sibling packages; neither has a production consumer (census: tests only). Do not confuse EE-1.0 construction with runtime replay authority. |
| 5 | `NatosEnvelopeType` in `chorais/natos/natos_envelope.py:36-80` (full taxonomy) **vs** `natos/natos_envelope_v2.py:32-43` (subset enum) | Chorais NATOS | Active (both imported by different consumers) | NATOS boundary representation (Q-M4-1 Option C) | MEDIUM | Duplicate enum within Batch F lineage. Stage 2 (delegation kinds) must pick one taxonomy — decision package — and must not create a third. |
| 6 | `chorais/cli/cognition_commands.py` (`setup_cognition_commands`, semantic-pipeline design, wired to execution_integration) **vs** `chorais/cli/cognition_integration.py` (`register_cognition_subcommand`, engine-runtime design, stub handlers) | Chorais CLI (both unregistered) | Legacy ×2 (dead) | None — both predate ADR-0092 | **HIGH RISK** | Two competing `chorais cognition` designs, **neither registered** (`chorais/cli/main.py` contains zero "cognition" occurrences — verified). `cognition_integration.py` is the only chorais-package importer of `CognitionEngineRuntime` and carries fabricated data (stub result :243-250, trace timestamps :377-386, registry data :328-341, replay stub :413-419). An implementer reviving either would create a third cognition CLI design. Dispositions → tech lead (decision package). |
| 7 | Envelope families: Runtime `ExecutionEnvelope` (`runtime/envelope.py:80-201`), `ScenaExecutionEnvelope` (`scena/execution_envelope.py:127-137`), EE-1.0 (`crc/replay_envelope.py` + doc), NATOS envelope (v1/v2), pseudo-envelope (`execution_integration.py:247-275`), **plus ECE 1.0** (`cognition/e2e_envelope/ece_schema.py:20-31`) | Various | Active ×2, Locked, Dormant ×3 | ADR-0092 §Envelope Decision | MEDIUM | Sixth family (ECE) was not among ADR-0092's five; sole external consumer is `cognition/final_verification/fvc_failure_classifier.py:9-16,154-166` (verification-only). ADR-0092 envelope decisions are confirmed: boundary owns delegation contracts (D-3 family), pseudo-envelope retires (D-10). ECE disposition: keep as verification surface; do not promote. |
| 8 | `cognition/provider/dispatcher.py:1-26` (env/config client factory) **vs** `chorais/provider/backend/*` + `chorais/execution/provider/execution_runtime.py:96-105` (X.9-gated backend runtime) | Cognition harness vs Chorais runtime | Active (CLI/simulation only) vs Active (production) | Provider invocation authority question | **HIGH RISK** | Duplicate provider-dispatch authority across authorities. Dispatcher call sites: `cognition/cli/main.py:141` + `simulation/persona_scoring.py:43` only. Which dispatch serves delegated cognition = decision package (M.2 AF-5 fragmentation context). |
| 9 | `cognition/trace/engine.py:74-108` (hash-chained cognitive trace) **vs** Chorais runtime provenance/session-log machinery | Cognition trace vs Chorais runtime | Active vs Active | Trace owner split (cognitive vs runtime) | LOW | Intentional split per ADR-0092 ownership; response contract carries `trace_hash` across the boundary. Not a defect. |
| 10 | Pseudo-envelope handlers (`execution_integration.py` six handlers) **vs** `cognition/trace/engine.py` diagnostics | Cognition CLI diagnostics vs Cognition trace | Dormant vs Active | D-10 retirement target | MEDIUM | Handler diagnostics value is duplicative of the live hash-chained trace engine; supports full-file retirement option in Stage 5. |
| 11 | `cognition/contracts/` (CEG 1.0 governance) name family ("contracts") **vs** proposed `cognition/delegation/contracts.py` | Cognition governance vs Boundary | Dormant vs Missing | Contract governance vs contract definition | MEDIUM | Name-family adjacency could cause import confusion. Mitigation: D-3 caveat documented in the new module; CEG stays governance-only. |
| 12 | `DelegationProfile` (`chorais/runtime/orchestration/identity_governance.py:597-605`) **vs** proposed delegation contract family | Chorais governance vs Boundary | **Active** (flows through EffectiveIR governance resolution; x562 tests :58-97) vs Missing | Policy owner vs mechanism | LOW (opportunity) | Not a defect: policy already exists and is live. The seam must consult it; the contract family must be able to carry allowed/forbidden targets + require_explicit. Recorded as an alignment requirement, not a collision. |
| 13 | `cognition/engine/orchestrator.py` 12-stage pipeline **vs** `cognition/runtime_orchestration/` ROL family (orchestrator, scheduler, loop engine, ~46 files) | Cognition engine vs Cognition future-facing | Active vs Dormant | None for M.4 | MEDIUM | Two "orchestration" concepts in cognition. ROL family has zero external importers (census: internal + tests only); M.3.0-E classified future-facing. ROL must not be read as the delegation ingress. |
| 14 | `CognitionExecutionResult` typed (`engine/contracts.py:167-177`) **vs** stub result (`engine/__init__.py:92-97`) | Cognition engine | Active vs Legacy | Response carrier | **HIGH RISK** | Response contract work must anchor on the typed model; stub consolidation → M.5. |

---

## HIGH RISK register (actionable)

1. **#1 / #14 — engine duality:** implementers must import
   `from cognition.engine.runtime import CognitionEngineRuntime`; stub
   consolidation is an M.5 item (individually ruled).
2. **#2 — `invoke_provider` collision:** any bridge provider decision must
   name its dispatch authority explicitly; CEIT-1.5 is not the runtime's
   provider path.
3. **#3 — ExecutionContext translation:** the seam owns translation
   (Chorais-side); the contract family must not add a third context type.
4. **#6 — dead cognition CLI designs:** dispositions required before
   implementation mode (they are the only places NATOS+engine appear together
   on the Chorais side; tempting but stub-filled).
5. **#8 — provider dispatch authority:** decision package required before
   Stage 3 wiring.

## Compliance

No surfaces were modified. Flags are recorded for ruling; duplicates were not
resolved unilaterally (Ruling 3 decision-package model).

**Status: PAUSED UNDER M-S7.**