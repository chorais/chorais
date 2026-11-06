# CORE-D2 — ADR-0103 Resource Architecture: Implementation Record

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:4:resource-architecture` (Stratum 2)
ADR: ADR-0103 — Resource Architecture, Observation, Freshness & Federation
Date: 2026-11-04
Authority basis: AD-ECOS-CORE-OQ7-01 Decision A (proceed, dependency order); §12.5 inventory guardrail; deterministic-path byte-identity guardrail

## 1. Module created (net-new; zero existing files modified)

`chorais/execution/resource_contract.py` — the complete ADR-0103 resource dimension, outside RegistryHub, in the Stratum-1 module style. Depends on nothing from the capability modules (§13A: Resource is a distinct dimension, never a collapse into Capability/Trait/Constraint/Identity).

## 2. Surface ↔ digest map

| Digest surface (§2) | Implementation |
|---|---|
| Resource concept/type (§5.1, §4) | `Resource` (frozen) — observation-based, measurable, potentially changing; not a Capability/Trait (§13A), not an identity (§4A NR-7), not a registry category (§19 OQ-1) |
| Observation record model (§7.2, NR-2/NR-3) | `Observation` (source + time + value + surface class) + `ObservationSource`. Source attribution enforced REQUIRED (SHOULD per §7.2 tightened to SHALL locally — an observation without source cannot underwrite Observed, so the module refuses to mint one). Determinism posture: times are caller-supplied epoch floats; machinery never reads the wall clock |
| State vocabulary (§7.3) | `ObservationState` — OBSERVED / UNKNOWN / UNAVAILABLE, structurally non-collapsible: Observed requires an observation; Unknown forbids one; Unavailable requires an availability-class observation on an Availability Surface |
| Surface classes (§7.4) | `SurfaceClass` — MEASUREMENT / AVAILABILITY, distinguished and never merged (observation surface class must match resource surface class; Unavailable requires an Availability Surface) |
| Freshness (§10, NR-4) | `observation_age_seconds`, `evaluate_freshness` (CURRENT/STALE/NO_OBSERVATION); staleness is a recorded status — stale values remain retrievable, never deleted or auto-invalidated (§10.3) |
| Evaluation topology (§11.5) | `EvaluationTopology` + `freshness_label` (local → `current (just-in-time)`; federated → `recent (most recently known state)`) + `assert_federated_not_current` guard — no code path can present federated data as Guaranteed Current State |
| Federation exchange (§11, §11.3) | `ObservationExchange` (visibility-scoped) — records observations across nodes; conflicting values (Node A=X, Node B=Y) retained simultaneously; `conflicting_values` surfaces conflicts, never resolves them (OQ-8 deferred) |
| Transport integrity guardrail (§11.6, NR-8) | `assert_observation_transport_governed` — a `verify_signatures=False` transport posture without an explicit ADR-0105 `governance_record` raises `ObservationTransportIntegrityError` (the estate sync engine posture consumed by reference, not inherited) |
| Resource Filtering (§12) | `ResourceRequirement` + `ResourceFilter.filter` → `FilterResult` (reduced candidate possibilities + evidence-string exclusions; stage carrier `resource-filtering` enforced); non-conforming excluded (§12.2); Unknown/Unavailable excluded with reasons (plausibility requires an observation, §12.4); order preserved; no scores/selection/scheduling |
| Declared-vs-observed (§8.4) | `assert_declared_not_observed` — any attempt to convert declared grammar data into observed Resources raises `DeclaredObservedCollapseError`; the declared `resources` block stays ADR-0106 grammar (decorative at the seam) |
| §12.5 migration posture | `NonResourceCompatibilityInput` + `explicit_non_resource_input` — explicitly typed non-Resource compatibility inputs; the filter rejects raw unattributed attributes with a §12.5-cited reason. X7CP25/X7CP26 (`execution/evaluators/compatibility.py` L230-249) consumed unchanged this stratum |
| Inventory guardrail (§12.5) | Satisfied by Stratum 0 `CORE-D2-ESTATE-INVENTORY-VERIFICATION.md` (26/26 surfaces verified, including X7CP25/X7CP26 locators) |
| Vocabulary binding (§13A) | `RESOURCE_VOCABULARY_TERM = "Resource"` — new ADR-0099-vocabulary addition; canonical #8/#9/#10 untouched |
| Extensibility (§8.3) | `register_resource_category` — open/closed: new categories registered without modifying `CORE_RESOURCE_CATEGORIES`; unregistered categories rejected |

## 3. Acceptance criteria disposition (CORE-R5 record `CORE-D2-ADR-0103-ACCEPTANCE-CRITERIA.md`)

**15/15 criteria MET** at unit/structural level:

- AC-0103-1 NR-2: Observed-without-observation rejected; assumed state surfaces as Unknown (unit + dark DT-0103-01).
- AC-0103-2 §7.3: three states distinct and correctly formed; Unknown → no default value; observed-unreachable → Unavailable (unit + dark DT-0103-02).
- AC-0103-3 NR-3: source/time/value attribution present; source-less observation rejected (unit + dark).
- AC-0103-4 §7.4: measurement/availability never merged; cross-class constructions rejected (unit + dark DT-0103-02).
- AC-0103-5 NR-4: age tracked; stale marked, value retrievable; NO_OBSERVATION distinct (unit + dark DT-0103-03).
- AC-0103-6 §11.5: topology labels asserted (unit golden posture); CORE-D6 golden assembly outstanding.
- AC-0103-7 §11.3/NR-5: conflicting observations coexist; no resolution (unit).
- AC-0103-8 §12: ≥24GB filter excludes Node B; order preserved; no selection fields (unit).
- AC-0103-9 §4A NR-7: `assert_identities_unchanged` guards Plugin/Registry/Capability identity across resource operations (unit).
- AC-0103-10 NR-8: no trust machinery in module (structural).
- AC-0103-11 §11.6: ungoverned transport posture rejected; governed posture admitted (unit + dark DT-0103-05).
- AC-0103-12 §8.4: declared-block conversion rejected (unit + dark DT-0103-04).
- AC-0103-13 §12.5: non-Resource marker type; unattributed attributes rejected by the filter (unit).
- AC-0103-14 §12.5 inventory: Stratum 0 record.
- AC-0103-15 §8.3: category extensibility open/closed verified (unit).

**Outstanding for VALIDATED (CORE-R3):** integration (federation exchange wiring; transport posture check in live paths), golden (freshness-label assembly — CORE-D6).

## 4. Boundary compliance

- **No selection/resolution/admission/scheduling** (§12.4): `ResourceFilter` carries none of the forbidden API surface; `FilterResult` stage carrier is enforced.
- **No identity mutation** (§4A NR-7): identity guard supplied; matching/filtering consume identity references verbatim.
- **No trust semantics** (NR-8, §15): `ObservationSource` carries provenance only — no trust/integrity/governance-consequence fields; trust transport posture is guarded, not implemented (ADR-0105 owns it).
- **No registry category** (§19 OQ-1): the deferral is respected — categories are a Resource-architecture concept, not RegistryCategory members.
- **No query syntax** (§16): requirements are structured objects, not grammar.
- **§13A anti-collapse:** Resource shares no type, base, or vocabulary entry with Capability/Trait (ADR-0102 modules untouched).
- **Deterministic-path byte-identity:** no existing file modified; X7CP25/X7CP26 consumed unchanged.

## 5. Validation evidence

- Covered by the **38 unit + 14 dark** suite (`tests/unit/test_ecoscore_capability_resource.py`, `tests/dark/test_ecoscore_capability_resource_dark.py`) — PASS (14 of the dark tests are DT-0103 series).
- Full unit suite 9651 passed, 1 skipped — no estate regression.

## 6. OQ posture

OQ-1 (registry category): deferred, not adopted. OQ-2 (freshness-threshold governance): thresholds are caller-supplied parameters — governance deferred. OQ-3 (taxonomy governance): extensibility boundary only. OQ-4 (conflicting federated observations): recorded, never resolved. OQ-5/OQ-7 (provenance systems; observation artefacts): observations are node-owned in-memory records; no artefact model created. OQ-6 (cross-boundary exposure): transport guarded, exposure surface not built. OQ-8 (authoritative conflict selection): deferred to ADR-0104/0105.