# CORE-D2 — Stratum 0: Estate Inventory Verification Record

Tranche: ECOS-CORE (ECOS-ecosystem-expansion)
Work unit: `ECOS-CORE:1:estate-inventory`
Date: 2026-11-04
Method: targeted greps + path verification against the live `chorais/chorais/` package, scoped to `chorais/chorais/**/*.py`; `docs/adr/` consulted read-only for surface 6
Input: CORE-D1-IMPLEMENTATION-PLAN.md §2 (26-surface consolidated inventory)
Status: VERIFIED — 26/26 surfaces confirmed; all dispositions confirmed as proposed

## 1. Purpose

The five inventory-before-extension guardrails (ADR-0102 §13.3, ADR-0103 §12.5, ADR-0104 §21, ADR-0105 §18C, ADR-0106 §19C) require that existing estate surfaces are inventoried **before extension**. The plan's §2 consolidated inventory named 26 surfaces with proposed dispositions. This record converts those from plan proposals into verified estate facts: each surface's live locator was confirmed this session, and the plan's disposition is confirmed unchanged.

No source code was modified by this work unit. No protected area was touched.

## 2. Verification results (per surface)

| # | Surface | Live locator (verified 2026-11-04) | Verified state | Plan disposition |
|---|---|---|---|---|
| 1 | Provider-capability admissibility envelope path | `chorais/runtime/admissibility.py` — `RuntimeAdmissibilityEngine` (L1118), `AdmissibilityResult` (L173) | Live; envelope checks present | **Consume** — CONFIRMED |
| 2 | Evaluator required/provided capability compatibility contract | `execution/evaluators/compatibility.py` (compatibility-contract evaluator); consumption wired in `execution/hub.py` `_build_effective_metadata_extensions` (L1273: `result["compatibility_contract"] = {**compatibility_default, **compatibility_existing}`) | Live | **Consume** — CONFIRMED |
| 3 | Governance principal & authority capability-class checks | `runtime/orchestration_surface.py` — `ProviderAccessRuleCanonical` L24434 (`capability_classes_required`, `authority_required`, `requires_security_class`); principal evaluation `_evaluate_provider_access_decision` L24670 (missing-caps/authority denial reasons); plugin class checks `_evaluate_plugin_load_decision` L25226 | Live | **Consume** — CONFIRMED |
| 4 | Persona routing capability gates | `chorais/persona/capability_resolution.py` exists (sha256 lineage digest, capability resolution) | Live | **Consume** — CONFIRMED |
| 5 | Tool & provider invocation capability gates | Pipe-capability gates: `execution/discovery.py` `_pipe_caps` (L173, L428), `execution/hub.py` `_enforce_pipe_governance` L1473 / `_enforce_pipe_security` L1534 / `_enforce_pipe_compatibility` L1586; nine admissibility capability checks in `runtime/admissibility.py` | Live | **Consume** — CONFIRMED |
| 6 | ADR-0068 Provider Capability Catalogue | `docs/adr/0068-provider-capability-catalogue.md` exists (Proposed, docs-layer). **No catalogue implementation in live code** — grep `capability_catalogue|catalogue` over `chorais/chorais/**/*.py` returns zero matches | Docs-layer ADR only; unimplemented | **Supersede** — CONFIRMED and materially simpler than assumed: no live register exists to migrate; the recorded supersede disposition is a documentation/record act before Stratum 2 introduces any capability register |
| 7 | X7CP25/X7CP26 environment gates | `execution/evaluators/compatibility.py` — X7CP25 L230-234 (`requires_gpu` vs `gpu_available`), X7CP26 L245-249 (required execution-context capabilities) | Live; unattributed environment attributes confirmed (no observation source/time) | **Consume** — CONFIRMED |
| 8 | Registry-object sync engine `verify_signatures=False` | `execution/distributed_registry_sync_engine.py` — `apply_registry_updates(..., verify_signatures: bool = False)` L186-190; conditional signature check L219-223 | Live. **Path correction recorded:** ADR-0103 drafting cited `chorais/runtime/distributed_registry_sync_engine.py`; the live location is `chorais/execution/` (ADR-0105 drafting/review cite `execution/` correctly). Estate fact unchanged | **Govern** — CONFIRMED |
| 9 | Selection precedence implementation | `runtime/orchestration_surface.py` — `_build_chorus_provider_invocation_profile` L8813-8828: fixed if/elif chain `registry_forced_provider` → `annotation_override` → `scena_default` → candidate | Live; unlayered as recorded (EC-5) | **Consume/migrate** — CONFIRMED |
| 10 | Evaluator package & pipeline stop behaviour | `execution/evaluators/pipeline.py` — `CANONICAL_EVALUATOR_ORDER` + per-context orderings (L58-81); `execution/hub.py` `EvaluatorPipelineBlockedError(PermissionError)` L335-339 | Live | **Consume** — CONFIRMED |
| 11 | Hub evaluator gating during resolution | `execution/hub.py` — `_run_canonical_evaluator_pipeline` L798, `_canonical_evaluators` L952 (catalog of Federation/Compatibility/ReplaySealing evaluators keyed by canonical phase order) | Live | **Consume** — CONFIRMED |
| 12 | Compatibility gate shadow mode | `chorais/compatibility_gate.py` — module docstring "Evaluates version compatibility in shadow mode (never throws)" L4-8; `evaluate_compatibility_shadow_contract` L101; `evaluate_compatibility_for_resolution` L382 | Live | **Consume** (ADR-0006 untouched) — CONFIRMED |
| 13 | Distributed scheduler modules | `chorais/routing/distributed_scheduler.py` (`DistributedScheduler` L111, `SchedulerConfig` L86); `chorais/runtime/distributed_scheduler.py` (parallel family, L68); wired via `distributed/endpoints/execution.py` L152-171 | Live (two module families — matches the estate's duplicate-family census posture) | **Consume** — CONFIRMED |
| 14 | Replay verify-equality validation | `execution/evaluators/replay_sealing.py` — `ReplaySealingEvaluator` L40 (X7R01 on missing `replay_sealing_contract`); hub replay-contract composition `_build_effective_metadata_extensions` L1273-1312 (core_identity_hash binding) | Live | **Consume** — CONFIRMED (extension with ADR-0101 §8.2 identity facts happens in Stratum 3, not here) |
| 15 | Raise-based failure recording | `execution/hub.py` — PermissionError raises in enforcement hooks: X.9 gate L448-452, governance metadata L470-474, protected-core identity L497-513, precedence L522-526, lifecycle L548-552, federation L558-562 | Live | **Migrate** — CONFIRMED |
| 16 | `runtime_hub_fallback` fallback synthesis (FB-3) | `execution/hub.py` `get_entry` — `BoundaryContext(... source="runtime_hub_fallback")` L402-406 | **Live — FB-3 conflict is live in the estate today**, as recorded by ADR-0104 §11.5 | **Remove/supersede** — CONFIRMED; remediation lands in Stratum 3 with loud failure |
| 17 | RegistrySignature, trust_rank, TrustScale, SecurityLevel | `execution/canonical_registry_contract.py` `RegistrySignature` L101; `execution/runtime_evaluator_invocation.py` L73-79 (`SecurityLevel` Literal, `TrustScale` Literal 0/1/2, `SecurityRuntimePosture` L196); `_TRUST_RANK` maps in `execution/evaluators/federation.py` L37 and `precedence.py` L38 and `discovery_security_gate.py` L884; `cli/registry_inspector.py` `RegistryEntry.trust_rank` L25 | Live; vocabulary present exactly as the §18C guardrail names it | **Consume unchanged** — CONFIRMED |
| 18 | Provenance chain machinery | `execution/canonical_registry_contract.py` `ProvenanceChainLink` L137; `distributed/endpoints/provenance.py` `get_provenance_chain` L125; `discovery_security_gate.py` provenance-chain checks L418-423/L564-568; hub provenance_contract in effective metadata L1090 | Live | **Consume unchanged** — CONFIRMED |
| 19 | Governance-fatal machinery | `runtime/admissibility.py` `RuntimeFailureSemanticsEngine` — `GOVERNANCE_FATAL_CODES` frozenset L693-697, `classify_outcome` L737 | Live | **Consume** — CONFIRMED |
| 20 | Attestation surfaces | `runtime/attestation.py` — `AttestationBundle` L96, `sign_provenance_bundle` L140, `verify_attestation` L184, serialize/deserialize L215-234 (Ed25519) | Live | **Consume unchanged** — CONFIRMED |
| 21 | Registry query CLI surfaces | `cli/registry_loader.py` — `class RegistryLoader` L64, `def query(` L405; `cli/main.py` present | Live | **Consume unchanged** — CONFIRMED |
| 22 | Distributed registry listing | `chorais/distributed/endpoints/registry.py` exists (endpoint family verified: audit, base, contracts, execution, governance, provenance, rbac, registry, routing, safety) | Live | **Consume unchanged** — CONFIRMED |
| 23 | Registry inspection surfaces | `cli/registry_inspector.py` — `RegistryInspector` L121, `DistributedRegistryTopology` L91, `show_trust_ranks` L264 | Live | **Consume unchanged** — CONFIRMED |
| 24 | Identity-keyed runtime surfaces | `execution/runtime_registry.py` exists; `execution/hub.py` `RuntimeRegistryHub` L190 with enumeration surfaces | Live | **Consume unchanged** — CONFIRMED |
| 25 | Query-vs-mutate RBAC | `chorais/distributed/endpoints/rbac.py` exists | Live | **Consume unchanged** — CONFIRMED |
| 26 | Declared `resources` grammar block, Chord/Scena | `runtime/hydration.py` — `RuntimeScena.resources` (MappingProxyType L457, canonical dict L489-493); `runtime/scena_persona_builder.py` `has_resources` / `resource_categories` L140-151 | Live; declared-vs-observed distinction intact (decorative at runtime this tranche) | **Consume unchanged** — CONFIRMED |

Substrate posture also re-verified: `runtime/delegated_provider.py` and `cli/provider_transport.py` live and wired (cognition_integration → provider_transport → delegated_provider; DP-1 no-second-pipeline discipline in module docstrings). Posture remains Implemented + Demonstrated, NOT Operational — never upgraded by this record.

## 3. Findings

**F0-1 — Inventory complete, dispositions confirmed.** 26/26 surfaces verified with live locators. No surface named by the ADR inventory guardrails is absent or materially relocated, except the one correction below. The plan §2 dispositions stand as recorded.

**F0-2 — Path correction (surface 8, Observed).** ADR-0103's drafting record cites the sync engine at `chorais/runtime/distributed_registry_sync_engine.py`; the live module is `chorais/execution/distributed_registry_sync_engine.py` (matching ADR-0105's citations). This is a locator correction only; the `verify_signatures=False` estate fact and boundary hazard are unchanged and live.

**F0-3 — Surface 6 is docs-layer only (Observed, simplifying).** The ADR-0068 Provider Capability Catalogue has no implementation anywhere in the live package. The §13.3 consume-or-supersede disposition is therefore a record-keeping act (to be recorded in the Stratum 2 capability-model implementation record), not a migration of live code. No second capability register may be introduced until that disposition is recorded — guardrail honoured.

**F0-4 — FB-3 is live (Observed, expected).** The `runtime_hub_fallback` synthesis path is present and reachable today (hub.py L402-406). It is the estate's most important negative case: it must remain untouched until Stratum 3 removes it in favour of loud failure, and dark tests must prove its removal (DT-set for ADR-0104; acceptance behaviour "the resolution pipeline never synthesises registry entries via the `runtime_hub_fallback` path").

**F0-5 — Trust vocabulary asymmetry (Observed, known).** Two distinct trust-rank vocabularies exist as recorded in ECOS-C/ECOS-D records: the evaluator `_TRUST_RANK` string→int maps and the inspector/legacy `trust_rank` float. Both are estate facts consumed unchanged per §18C; no harmonisation is attempted this tranche (ADR-0105 amendment review E-5 posture).

**F0-6 — Duplicate scheduler families (Observed, expected).** Two `DistributedScheduler` module families exist (`routing/` and `runtime/`), consistent with the estate's recorded duplicate-family census. Consumed as-is; no consolidation authorised this tranche.

## 4. Verification standard

Each row above cites a file that exists and, where cited, class/function/line evidence returned by a live grep this session. Surfaces 21-25 were verified by direct file existence plus, where quoted, class-level grep evidence. No behavioural execution was performed (that belongs to CORE-D6/D7); this is an inventory verification, per the guardrails' "inventory before extension" intent.

## 5. Conclusion

Stratum 0 (`ECOS-CORE:1:estate-inventory`) is COMPLETE. The consolidated estate inventory is verified against live code; all five inventory-before-extension guardrails are satisfied by this record; no contradictions with the ratified ADR corpus were found beyond the recorded locator correction (F0-2) and the simplifying surface-6 finding (F0-3).

Implementation may proceed to **Stratum 1 — ADR-0101 Plugin Substrate** (work unit `ECOS-CORE:2:plugin-substrate`), per authority Decision A (AD-ECOS-CORE-OQ7-01).