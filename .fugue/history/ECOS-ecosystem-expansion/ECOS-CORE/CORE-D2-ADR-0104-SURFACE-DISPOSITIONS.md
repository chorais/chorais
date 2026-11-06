# CORE-D2 — ADR-0104 §21 Resolution Estate Surface Inventory & Disposition

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:4:resolution-selection-admission` (Stratum 3)
Authority basis: ADR-0104 §21 guardrail — seven estate surfaces inventoried before extension, each recorded as CONSUME or MIGRATE; digest L305–405; AD-ECOS-CORE-OQ7-01 Decision B
Date: 2026-11-04

## 1. Purpose

ADR-0104 §21 requires that the seven existing resolution-adjacent estate surfaces be inventoried **before** any extension of resolution, selection or admission behaviour, with a recorded per-surface disposition. This record is that inventory, rendered before ADR-0104 implementation begins. It satisfies the §21 inventory audit requirement of the ADR-0104 acceptance criteria.

## 2. Per-surface inventory & disposition

| # | Surface (§21 named) | Live estate location (verified) | Current state | Disposition | Rationale |
|---|---|---|---|---|---|
| 1 | Selection precedence implementation | `chorais/execution/canonical_registry_contract.py` — `PrecedenceRule` (L453), `PrecedenceError` (L522), `PrecedenceResolver` protocol (L643); `chorais/execution/precedence_engine.py` — `PrecedenceArbitrationEngine` / `EvaluatorSignal` / `PrecedenceResultState` (exported via `execution/__init__.py` L129–142); consumed by `execution/compat/provider_registry_shim.py` (L296+, authoritative precedence check blocks on conflict) and `execution/discovery.py` (L77+) | Live production precedence arbitration machinery | **CONSUME** | §8.5 receives the four policy layers as a participation model; §8.4 fixes determinism to begin at Selection. ADR-0104 selection-stage implementation consumes the existing precedence contract as upstream arbitration evidence rather than introducing a parallel precedence engine. The OQ-7 layer-precedence policy (governance → intent → node defaults → fallback) is recorded in the Resolution Policy Contract, not retrofitted into `PrecedenceRule`. |
| 2 | Evaluator package and pipeline stop behaviour | `chorais/execution/evaluators/` package — `pipeline.py` (`EvaluatorPhase` strict canonical order L32+, `EvaluatorInvocationContext` incl. `REGISTRY_ENTRY_RESOLUTION` L43+, `EvaluatorPipelineTrace` L85+, `EvaluatorPipelineContractError` L96+); evaluator families `governance.py`, `security.py`, `federation.py`, `precedence.py`, `compatibility.py`, `replay_sealing.py`; `cache.py` `EvaluatorCacheStore` | Live, load-bearing evaluator pipeline with canonical ordering and blocking semantics | **CONSUME** | ADR-0104 §10 explicitly distinguishes resolution-time evaluator surfaces from admission-time evaluation. The evaluator pipeline is not an admission mechanism and is not absorbed into the new admission stage; the admission stage consumes evaluator *results* as evidence only. Pipeline stop behaviour remains unchanged. |
| 3 | Hub evaluator gating during resolution | `chorais/execution/hub.py` — `RuntimeRegistryHub.get_entry` (L377+) runs `_run_canonical_evaluators_for_registry_entry` on every registry-entry get and raises nested `EvaluatorPipelineBlockedError(PermissionError)` (L335+) when the pipeline blocks; `chorais/execution/orchestrator/runtime.py` (L649+) detects "Evaluator pipeline blocked" failure messages and records `OrchestratorError` | Live resolution-context gating inside the hub get path | **CONSUME** | Hub gating is existing resolution-context behaviour. ADR-0104 §15A/ADR-0097 place Selection/Resolution/Admission outside the hub as net-new modules; the hub's gating is consumed as-is and is not re-owned, re-implemented, or bypassed by the new stages. |
| 4 | Compatibility gate shadow mode | `chorais/compatibility_gate.py` — `CompatibilityShadowResult`, `evaluate_compatibility_shadow_contract` (L101+), `evaluate_compatibility_for_resolution` (L383+); never-throws shadow posture | Live resolution-side compatibility evaluation in shadow posture | **CONSUME** | Resolution-time compatibility results feed ADR-0104 resolution evidence by reference. The shadow (never-throw) posture is preserved; ADR-0104 does not convert shadow evaluation into a blocking mechanism — blocking remains with the governance/admission layers per §10. |
| 5 | Distributed scheduler modules | `chorais/execution/distributed_registry_sync_engine.py`, `distributed_registry_conflict_resolver.py`, `distributed_registry_consistency_contract.py`; scheduling appears only as an extension-point *name* in `registry_federation_readiness_contract.py` (`"distributed_registry_sync"`, L201+, L257+); no scheduler classes exist in the estate | Registry-sync machinery only; scheduling is a named future extension point, not implemented | **CONSUME (by reference)** | ADR-0104 §15.4 receives scheduling ownership but defers the scheduling model; §15.2 excludes execution/scheduling semantics from the resolution pipeline. The sync-engine modules are consumed by reference as evidence that no scheduling model is being created this stratum; the extension-point name is untouched. |
| 6 | Replay verify-equality validation | `chorais/runtime/validation.py` — `RuntimeValidationLayer._validate_determinism_replay` (L829+: "verify equality, do NOT recompute"); `chorais/runtime/execution_engine.py` — `execute_end_to_end_pipeline` stages DETERMINISM_GATES / REPLAY_EQUIVALENCE (L308+); `chorais/execution/security_determinism.py` — `assert_replay_deterministic` (L552+), `validate_security_determinism` (L645+) | Live replay-verify-equality machinery (hash verification without recomputation) | **CONSUME** | ADR-0104 §7.4/§13 fix replay semantics: replay proceeds from recorded decision inputs with no alternate logic path. The new pipeline's `ResolutionRecord` replay evidence follows the same verify-equality posture; the existing machinery is consumed as the estate precedent, not duplicated or modified. |
| 7 | Raise-based failure recording | `chorais/execution/hub.py` — nested typed errors `EvaluatorPipelineBlockedError(PermissionError)` (L335+), `RuntimeSnapshotError` (L360+), `ScenaProvenanceNotFoundError` (L363+), `SnapshotNotFoundError` (L370+); `chorais/execution/orchestrator/runtime.py` (L649+) converts failures and non-exception failures into recorded `OrchestratorError` with error-type routing | Live loud-failure posture: typed raises at gate points, recorded at orchestrator level | **CONSUME** | ADR-0104 §11.3 mandates loud failure; §11.5 resolves FB-3 in favour of loud failure. The raise-then-record pattern is the estate's established failure posture and is adopted (consumed) as the style for the new first-class Outcome/failure-class model — not replaced by a new failure-recording mechanism. |

## 3. FB-3 exception (sanctioned existing-code modification)

The §21 guardrail requires inventory before extension; it does not cover the one modification the authority has separately sanctioned:

- **FB-3 synthesis path:** `chorais/execution/hub.py` L395–417 — the `get_entry` fallback that synthesises a `RegistryEntry` with `BoundaryContext(source="runtime_hub_fallback")` for registries lacking `get_entry`. ADR-0104 §11.5 resolves FB-3 **in favour of loud failure**; the authority commission directs "FB-3 removal".
- **Detection machinery retained:** `chorais/execution/plugin_admission.py` `FABRICATED_SOURCE_MARKERS = ("runtime_hub_fallback",)` (L80+), `is_fabricated_source`, `assert_fabrication_distinguishable` **remain unchanged** — they are the §11.5/ADR-0101 §13.4 fabrication-distinguishability detection surface and continue to reject any fabricated marker at admission.
- **Test impact:** `tests/unit/test_ecosd_plugin_substrate_real_wired.py::TestRealWiredFallbackPopulation::test_get_entry_fallback_synthesises_entry_for_registry_without_get_entry` characterises the removed behaviour and is updated to characterise the loud-failure replacement as part of the sanctioned removal. All other `runtime_hub_fallback` references (DT-0101-05 dark test, snapshot-authority goldens, fabricated-marker unit tests) are detection/negative assertions and are unaffected.

## 4. Disposition summary

- **7 CONSUME, 0 MIGRATE, 0 SUPERSEDE** across the §21 named surfaces.
- One separately sanctioned removal: FB-3 (§3 above), implemented per ADR-0104 §11.5 with detection machinery retained.
- ADR-0104 implementation proceeds net-new in `chorais/execution/` (ADR-0101/0102 module-style precedent), outside RegistryHub per §15A/ADR-0097, touching none of the seven surfaces except the FB-3 block under its own authority act.

## 5. Consequences for ADR-0104 implementation

- Selection consumes the existing precedence contract (surface 1) as upstream evidence; the OQ-7 layer policy lives in the Resolution Policy Contract.
- The admission stage consumes evaluator/compatibility *results* (surfaces 2–4) as evidence; it never re-runs or re-owns pipeline gating.
- No scheduling model is created (surface 5, §15.2/§15.4).
- Replay evidence follows verify-equality semantics (surface 6).
- New failure outcomes use the raise-based loud-failure posture (surface 7, §11.3).

## 6. Record status

§21 INVENTORY & DISPOSITION COMPLETE. Implementation gate cleared. FB-3 removal authorised separately under the Stratum 3 commission.