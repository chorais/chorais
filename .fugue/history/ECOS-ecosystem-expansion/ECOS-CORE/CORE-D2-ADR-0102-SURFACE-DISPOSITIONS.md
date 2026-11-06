# CORE-D2 — ADR-0102 §13.3 Capability-Enforcement Surface Inventory & Disposition

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:3:capability-trait-architecture` (Stratum 2)
Authority basis: ADR-0102 §13.3 Consumption Principle (binding "SHALL"s); verified live in Stratum 0 Estate Inventory Verification
Date: 2026-11-04

## 1. Purpose

ADR-0102 §13.3 requires successor implementation work to "inventory existing capability-enforcement surfaces before extending them, and SHALL record a per-surface disposition (consume or supersede)" before introducing new capability-enforcement mechanisms. This record is that inventory and disposition, rendered before ADR-0102 implementation begins. It satisfies AC-0102-13 alongside `CORE-D2-ADR-0068-DISPOSITION.md`.

## 2. Per-surface inventory & disposition

| # | Surface (§13.3 named) | Live estate location (verified) | Current state | Disposition | Rationale |
|---|---|---|---|---|---|
| 1 | Provider-capability admissibility envelope path | `chorais/execution/registry_governance_metadata_contract.py` — `RegistryCapabilityMetadata` (`capability_envelope`/`capability_constraints`/`capability_ceilings`/`capability_compatibility`, L47–51); projection via `chorais/execution/governance_metadata_bridge.py` `project_governance_metadata` (L98–102) | Contract layer exists; exercised only in test fixtures (`tests/unit/test_registry_governance_metadata_contract_x65.py`); no production admission path gates against it | **CONSUME** | §13.3 explicitly names this path. ADR-0102 capability declarations will extend this existing envelope metadata rather than introducing a parallel envelope. No new mechanism created. |
| 2 | Evaluator required/provided capability compatibility contract | `chorais/execution/evaluators/compatibility.py` — `CompatibilityEvaluator.evaluate` capability gate (L93–98), `_resolve_provided_capabilities` (L697–711), contract-shape validation (`required_capabilities`/`provided_capabilities`, L582–632); runtime posture carriers in `chorais/execution/runtime_evaluator_invocation.py` (`CapabilityRuntimeMetadata` L697+, `CompatibilityRuntimePosture` L319+) | Live production mechanism gating required-vs-provided capabilities at evaluation time | **CONSUME** | Live, load-bearing. The ADR-0102 capability vocabulary and hydration layer provide the declaration source this contract can draw from later; no parallel capability contract is introduced. The free-form string sets consumed here remain non-Resource compatibility inputs per ADR-0103 §12.5 posture. |
| 3 | Governance principal and authority capability-class checks | `chorais/runtime/orchestration_surface.py` — `PrincipalCanonical.direct_capabilities` (L14042+), `PrincipalResolution` effective-capability model (L14180+), `CapabilityAuthorityCanonical` / `SecurityClassSemantics` (module header L8–13: resident here per WU-9 commissioning review Option 3, migration deferred) | Live governance machinery; migration of these surfaces is a separately governed future item | **CONSUME (by reference; no migration this stratum)** | Governance-owned surfaces are outside ECOS-CORE's authorised write scope. ADR-0102 capability architecture creates no parallel principal/authority capability model; future alignment occurs under the separately governed WU-9 item, not this tranche. |
| 4 | Persona routing capability gates | `chorais/persona/capability_resolution.py` — `PersonaCapabilityResolutionEngine.infer_capabilities` (L154+), `CapabilityIdentity` (L63), `CapabilityRecord`/`CapabilityResolution`/`PersonaRouteEdge.capability_add`/`capability_remove` | Live, deterministic runtime-local capability inference for persona/scena/IR routing | **CONSUME (by reference)** | Live routing machinery. **Naming-collision hazard recorded:** the estate's `CapabilityIdentity` (persona routing, `capability_version: str = "1.0"`) is a runtime-local inference artefact, **not** the ADR-0102 Capability concept. ADR-0102 creates no identity mechanism (§14A, RA-5/RA-6) and no capability version model (§14, OQ-8). ADR-0102 implementation must not absorb, rename, or migrate this class this stratum; the name distinction is preserved rather than unified. |
| 5 | Tool and provider invocation capability gates | `chorais/cli/runtime_cli.py` `_build_audit_record` (`tool_classes`/`tool_capabilities`, L685–689); provider backend capability carriers (`ProviderBackendCapabilities`, `providers/models.py`; backend adapters in `cli/runtime_cli.py` L115–118, `cli/exec_scena.py` L46–49) | Live invocation/audit machinery carrying tool and provider capability sets | **CONSUME (by reference)** | Live invocation paths are outside the deterministic-path byte-identity guardrail — existing code paths are not modified this stratum. ADR-0102 capability declarations feed these gates via future wiring, not via a parallel gate mechanism. |

## 3. Disposition summary

- **5 CONSUME, 0 SUPERSEDE** across the §13.3 named surfaces. No new capability-enforcement mechanism is introduced in parallel with any of them.
- **ADR-0068: SUPERSEDED** by ADR-0102 — recorded separately in `CORE-D2-ADR-0068-DISPOSITION.md` (docs-layer only, never implemented, role subsumed by the ratified capability architecture).
- The ADR-0102 implementation adds the *declaration/vocabulary/hydration/matching* layer (the flagship new surface named in the digest — the manifest capability-declaration surface, recorded as an estate gap in ADR-0102 §7.3). It does not add a new *enforcement* mechanism: enforcement remains with surfaces 1–5.

## 4. Consequences for ADR-0102 implementation

- Implementation proceeds net-new in `chorais/execution/` (per ADR-0101 module-style precedent), outside RegistryHub, touching none of the five surfaces.
- The persona `CapabilityIdentity` collision is mitigated by naming: the new architecture's vocabulary types will not reuse the estate's identity-bearing names, and the implementation record will document the distinction.
- Surfaces 1–5 are not modified; their future convergence with the capability architecture is successor work.

## 5. Record status

§13.3 INVENTORY & DISPOSITION COMPLETE. Implementation gate cleared.