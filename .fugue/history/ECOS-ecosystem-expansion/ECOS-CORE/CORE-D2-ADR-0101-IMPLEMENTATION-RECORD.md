# CORE-D2 — ADR-0101 Plugin Substrate: Implementation Record

Tranche: ECOS-CORE (ECOS-ecosystem-expansion)
Work unit: `ECOS-CORE:2:plugin-substrate` (Stratum 1)
Date: 2026-11-04
ADR: ADR-0101 — Plugin Distribution, Manifest & Identity
Acceptance criteria: `CORE-D2-ADR-0101-ACCEPTANCE-CRITERIA.md` (authored before implementation, CORE-R5)
Status: **IMPLEMENTED** (unit + dark suites passing; integration/golden coverage outstanding → not VALIDATED per CORE-R3)

## 1. Surfaces implemented (mapped to digest §2)

| Digest surface | Implementation | Notes |
|---|---|---|
| Plugin identity model types (§6.1–6.3) | `chorais/execution/plugin_identity_contract.py` — `PluginIdentity` (frozen; `name@version`; version-sensitive equality; `admitted` realisation marker), `parse_plugin_identity`, `composed_registry_object_address` (§7.1 composed form `namespace.plugin-name.registration-name@version`) | No compatibility behaviour created (§6.3); no alias mechanism (§14) |
| Manifest concept & admission artefact (§5.3, §11) | `chorais/execution/plugin_manifest_contract.py` — `PluginManifest` carrier (identity, version, metadata, declarations, registrations, distribution descriptor) + `validate_manifest_admissibility` (mandatory namespace; adopted family model) + `assert_manifest_authoritative` (runtime metadata cannot override Manifest) | Carrier + admissibility rule only — declaration schemas explicitly NOT defined (§5.3/OQ-4); deployment format not mandated (§5.2) |
| Plugin-originated registration pipeline (§5.4, §12.1–12.3) | `chorais/execution/plugin_admission.py` — `admit_plugin` (fail-before-write → transactional sink commit), `derive_registrations` (from Manifest content), `PluginRegistrySink` contract + `InMemoryPluginRegistrySink` (all-or-nothing) | **Placed outside RegistryHub** (§5.5/§12.3, ADR-0097): no admission code in `execution/hub.py`; RegistryHub consumes the resulting Registry Objects |
| Registry Object provenance/origin fields (§9) | `plugin_admission.py` — `PluginOrigin` (distribution, plugin_identity, plugin_version, namespace), `PLUGIN_ORIGIN_METADATA_KEY = "plugin_origin"` carriage in metadata_extensions, `plugin_origin_from_metadata` / `assert_plugin_origin_preserved` (loss = loud `PluginOriginLossError`) | Enforcement semantics remain ADR-0105's (§9) — this is the preservation surface |
| Inheritance of Plugin Version (§6.7, §7) | `build_registration_entries` — every Plugin-originated object carries the Plugin version; payload-declared versions ignored; no independent deployment version | Composed addressing per §7.1; stdlib/workspace versioning untouched |
| Freeze/replay integration points (§8.1–8.2) | `plugin_identity_contract.py` — `FrozenPluginIdentityFacts` (three frozen facts, immutable), `freeze_plugin_identity_facts`, deterministic replay-record serialisation, `validate_replay_identity_facts` (mismatch → `ReplayIdentityMismatchError`) | Types + validation contract complete; wiring into the live replay producer is Stratum 3 (plan dependency #14) |
| Shorthand resolution (§6.6) | `resolve_shorthand` / `is_shorthand_reference` — `name` / `name@latest` resolve to concrete identity via lookup before execution; unresolvable → loud `ShorthandResolutionError`, no silent default | |
| Resolution-vocabulary binding (§6.1) | `PLUGIN_IDENTITY_VOCABULARY_TERM = "plugin identity"` — ADR-0099 admission recorded as vocabulary constant with provenance | |
| Namespace-family integration (§11) | `NAMESPACE_FAMILIES = ("stdlib", "plugins", "workspace", "scena")` — consumed from the estate's existing model (canonical_registry_contract invariant 4); no new namespace semantics | |
| Fabrication identifiability (§13.4) | `FABRICATED_SOURCE_MARKERS` (consumes the estate's `runtime_hub_fallback` marker), `is_fabricated_source`, `assert_fabrication_distinguishable`; admission never fabricates | FB-3 itself remains live and untouched until Stratum 3 removal |

Explicitly *not* built (per ADR): deployment-format mandate, RegistryHub category change, alias mechanism, capability/resource/trust machinery (§15 Neutral).

## 2. Validation executed this work unit

- `tests/unit/test_ecoscore_plugin_substrate.py` — 28 unit tests, **PASS** (0.07s): identity format/roundtrip, composed addressing, version-sensitive inequality, realised-immutability, identity-persistence-beyond-registrations, shorthand resolution, version inheritance (payload override rejected), manifest authority, namespace admissibility, coherent-set admission, zero-registration admission, duplicate-address rejection, origin completeness + loss guard, frozen facts immutability + replay roundtrip + mismatch invalidation + missing-facts invalidation, fabrication marker recognition + admission rejection, isolation-of-concerns structural check.
- `tests/dark/test_ecoscore_plugin_substrate_dark.py` — 7 dark tests, **PASS**: DT-0101-01 unresolvable shorthand loud failure; DT-0101-02 missing-namespace admission failure with registry unchanged; DT-0101-03 sink failure atomicity (no partial state); DT-0101-04 malformed registration = admission failure, not partial state; DT-0101-05 fabricated-source rejection; DT-0101-06 identity-component violations fail before write; DT-0101-07 sink contract enforcement.
- Regression: `tests/unit/test_ecosd_plugin_substrate_real_wired.py` — 4 **PASS** (existing ECOS-D substrate sentinel untouched); package imports clean.
- Total: 35/35 passing.

## 3. Acceptance criteria disposition

| AC | Result | Evidence |
|---|---|---|
| AC-0101-1 identity format | MET | unit tests (serialisation, composed form, version inequality) |
| AC-0101-2 immutability | MET | FrozenInstanceError tests on realised identity |
| AC-0101-3 persistence | MET | removal leaves identity intact and parsable |
| AC-0101-4 shorthand | MET | unit resolve tests + DT-0101-01 loud failure |
| AC-0101-5 version inheritance | MET | inheritance tests incl. payload-override rejection; stdlib/workspace unaffected |
| AC-0101-6 manifest authority | MET | override conflicts raise ManifestAuthorityError |
| AC-0101-7 namespace admissibility | MET | unit + DT-0101-02 |
| AC-0101-8 atomic admission | MET | coherent-set admission, duplicate rejection, DT-0101-03/04 |
| AC-0101-9 placement outside hub | MET | structural: no hub modification; sink-contract module standalone |
| AC-0101-10 provenance preservation | MET | origin stamped on all admitted objects; loss guard loud |
| AC-0101-11 freeze boundary | MET | frozen-facts immutability tests |
| AC-0101-12 replay facts | MET (types + validation; live-machinery wiring pending Stratum 3) | roundtrip + mismatch tests |
| AC-0101-13 fabrication identifiability | MET | marker recognition + admission rejection |
| AC-0101-14 isolation of concerns | MET | structural no-compat/no-alias check |

## 4. Boundary compliance

- No modification to `execution/hub.py`, `docs/adr/`, ADR-0097 RegistryHub machinery, ADR-0006 compatibility, ADR-0096 replay machinery, or any existing registration flow (§15 Negative migration surface deferred to wiring strata).
- The estate's loose "plugin" usages (`chorais/web/plugins/`, `chorais/runtime/fastlane/plugin_metadata.py`) are untouched and remain distinct from the defined Plugin (§6.1 distinction observed).
- Deterministic-path byte-identity: no existing code path altered.
- Fabrication (FB-3) left live intentionally; its removal is Stratum 3 scope.

## 5. Per-ADR status (CORE-R2)

**ADR-0101: IMPLEMENTED** — implementation exists, unit + dark suites pass, acceptance criteria dispositioned MET. **Not VALIDATED**: integration (wiring into live registration/replay flows) and golden coverage remain outstanding per the mandatory validation matrix (CORE-R3). Progression is evidence-gated only.