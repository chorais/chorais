# CORE-D2 — ADR-0102 Capability & Trait Architecture: Implementation Record

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:3:capability-trait-architecture` (Stratum 2)
ADR: ADR-0102 — Capability & Trait Architecture (ratified 2026-10-27, AD-ADR-0102-RATIFICATION-01)
Date: 2026-11-04
Authority basis: AD-ECOS-CORE-OQ7-01 Decision A (proceed, dependency order); §13.3 Consumption Principle; deterministic-path byte-identity guardrail

## 1. Modules created (net-new; zero existing files modified)

| Module | Implements |
|---|---|
| `chorais/execution/capability_contract.py` | Capability & Trait concept types (§5.1–5.2, §7.1, §9); controlled vocabulary core + extensible (§7.2); manifest capability-declaration surface — the flagship estate-gap closure (§7.3, §13); dependency declarations at both carriers, recorded distinctly (§10, OQ-7); hydration with NR-7 no-implicit-capabilities guards (§8, §13.1–13.2); NR-1 implementation-reference rejection (RA-4, NR-8/OQ-8 version-form rejection) |
| `chorais/execution/capability_matching.py` | Capability Matching engine (§11.1–11.3, NR-6): requirement → candidate possibilities; trait filtering as property-test narrowing (§11.4); recorded stage terminus `candidate-production` (§11.3); §10.3 satisfaction predicate (NR-5); boundary assertions |

Both modules sit outside RegistryHub (ADR-0097). Style follows the Stratum-1 substrate precedent: `from __future__ import annotations`, frozen dataclasses, loud `RuntimeError`/`ValueError` subclasses, `__all__`.

## 2. Surface ↔ digest map

| Digest surface (§2) | Implementation |
|---|---|
| Capability concept/type | `Capability` (frozen; no version field — NR-8/OQ-8; not an identity — §14A) |
| Trait concept/type | `Trait` (frozen; non-identity; properties carrier; no hierarchy — §9.3) |
| Controlled vocabulary (§7.2) | `CORE_CAPABILITY_VOCABULARY` (7-name minimal core) + `register_extensible_capability`; `validate_capability_name` rejects free-form strings; core set never mutated by extension. OQ-3/OQ-4 governance mechanics deferred — rejection boundary only |
| Manifest capability-declaration surface (§7.3, §13 — estate gap) | `parse_manifest_capability_declarations` reads the reserved `capabilities` key on the **existing opaque `PluginManifest.declarations` carrier** — the ADR-0101 module is unmodified (its §5.3 declarations schemas were explicitly reserved for future ADRs; ADR-0102 is that future ADR) |
| Hydration path (§8, §13.1–13.2) | `hydrate_capability_declarations` (Plugin→Manifest→Declaration→Hydration→Registry Object metadata, plugin-origin attribution NR-4); `assert_no_implicit_capabilities` (NR-7); duplicate-declaration and re-hydration guards |
| Dependency declaration (§10) | `CapabilityDependency` with `carrier ∈ {manifest, registry-object}` recorded distinctly (OQ-7: no location adopted; plan §4 ruling adopted); `parse_manifest_capability_dependencies` / `parse_registry_object_capability_dependencies`; implementation-named and version-qualified dependencies rejected (NR-5, RA-4) |
| Matching engine (§11, NR-6) | `CapabilityMatchingEngine.match` → `MatchingResult` (possibilities + evidence-string exclusions; §12 no outcome taxonomy adopted — descriptive strings only); order-preserving; no scores |
| Trait filtering (§11.4) | `TraitFilter` property-test narrowing + `required_traits` narrowing inside matching; no scoring/ranking; no query syntax (BC-4) |
| Inventory & dispositions (§13.3) | `CORE-D2-ADR-0068-DISPOSITION.md` (SUPERSEDED by ADR-0102 — recorded **before** implementation) + `CORE-D2-ADR-0102-SURFACE-DISPOSITIONS.md` (5 named surfaces: 5 CONSUME / 0 SUPERSEDE) |
| Vocabulary binding (§14A) | `RESOURCE_VOCABULARY_BOUNDARY_NOTE` records the BC-1 boundary; capability vocabulary module carries no identity mechanism (estate's persona-routing `CapabilityIdentity` **not absorbed** — documented hazard, preserved distinct) |

## 3. Acceptance criteria disposition (CORE-R5 record `CORE-D2-ADR-0102-ACCEPTANCE-CRITERIA.md`)

**14/14 criteria MET** at unit/structural level:

- AC-0102-1 NR-1: unit + dark (DT-0102-01) — implementation-named capability rejected.
- AC-0102-2 NR-2: traits carried verbatim; trait-only object cannot satisfy a requirement (unit).
- AC-0102-3 NR-4: unattributed declarations rejected (unit + dark DT-0102-02).
- AC-0102-4 declaration surface + hydration chain: unit (traceable source on every hydrated entry).
- AC-0102-5 NR-7: hydrated set == declared set; injected implicit capability detected (unit + dark DT-0102-03).
- AC-0102-6 §7.2: free-form rejected; core/extensible accepted (unit + dark DT-0102-04).
- AC-0102-7 NR-6: possibilities only; no selection/decision fields; inputs unmutated (unit).
- AC-0102-8 NR-5: two independent providers each satisfy; substitution-insensitive predicate (unit).
- AC-0102-9 §11.4: narrowing preserves order, removes non-conforming, emits no scores (unit).
- AC-0102-10 §11.3: `MATCHING_STAGE_TERMINUS = "candidate-production"`; engine API carries no select/resolve/admit/execute/schedule/score/rank (structural + dark DT-0102-06).
- AC-0102-11 NR-8/OQ-8: no compatibility machinery in module source; no version model (structural + unit).
- AC-0102-12 §14A: no identity minting; capability ≠ plugin identity (structural + dark DT-0103-08 for matching).
- AC-0102-13 §13.3: both disposition records pre-date implementation.
- AC-0102-14 BC-1/3/4: no resource/trust machinery in module source; no query surface (structural).

**Outstanding for VALIDATED (CORE-R3):** integration (hydration/matching wiring into live registration flows — Stratum 3), golden (vocabulary + matching determinism — CORE-D6).

## 4. Boundary compliance

- **BC-1 Resources:** zero resource semantics in capability modules; boundary recorded as a module constant.
- **BC-2 Selection:** matching terminates at candidate production; no state mutation; no execution.
- **BC-3 Trust:** no trust scoring anywhere.
- **BC-4 Language:** property-test carrier only; no chord/query syntax.
- **§14A/RA-5/6/7:** no identity creation; persona-routing `CapabilityIdentity` preserved untouched per the §13.3 disposition record.
- **Deterministic-path byte-identity:** no existing file modified; all machinery net-new in `chorais/execution/`.

## 5. Validation evidence

- **38 unit tests** (`tests/unit/test_ecoscore_capability_resource.py`) — PASS.
- **14 dark tests** (`tests/dark/test_ecoscore_capability_resource_dark.py`, DT-0102-01…06 + DT-0103 series) — PASS.
- Full unit suite 9651 passed, 1 skipped — no estate regression.
- Stratum-1 suites 35/35 and ECOS-D sentinel 4/4 re-run PASS.

## 6. OQ posture

OQ-1/OQ-2 (registry categories): not adopted — no RegistryCategory member introduced. OQ-3/OQ-4 (vocabulary governance): rejection boundary only. OQ-5 (matching algorithms): deterministic inclusion + narrowing implemented as the minimal conformant algorithm. OQ-6 (strong/weak traits): not adopted. OQ-7 (dependency location): both carriers accepted, recorded distinctly per plan §4 ruling. OQ-8 (capability versions): no version model — version-qualified forms rejected loudly.