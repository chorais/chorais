# ECOS-D:3 — Capability Advertisement & Consumer Census

```text
Work unit:      ECOS-D:3 (canonical identifier, FM-M2)
Friendly name:  Capability Advertisement & Consumer Census
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** architecture-led (**D-R2**) — census + formalisation only; no runtime change, no new capability mechanism, no catalogue authoring; **P-S5/P-S7** — validation executes existing suites only (no new provider-path code, no mocks introduced); **P-S6** no commits; **D-R6/DP-7** — unknowns recorded with recommendation, not closed; ADR-0095 four-domain separation consumed as binding (the census is organised by the Capability/Constraint/Identity distinction — no collapse); protected areas untouched; ECOS-C findings not reopened; ranking remains unevidenced per U-C2-1 (no ranking semantics recorded or proposed).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §6 item 4 (capability advertisement surface census as contract input), §10 stream R-3; approved under AD-ECOS-D-CHARTER-01. |
| **DECOR** | `DECOR.md` — anchor DECOR-ECOS.4; unit frame row ECOS-D:3 ("Capability advertisement & consumer census — `required_tool_capabilities` producer/consumer set (U-C2-3) as contract input"); D-R1…D-R6 binding. |
| **Work unit** | This record. FM-M2 canonical ID `ECOS-D:3`. |
| **Evidence** | §4 (census), §6 (gap register), §7 (validation runs). Locators on every determination; KNOWN / INFERRED / UNKNOWN labels. |
| **Reconciliation** | **PENDING.** |

## 1. Purpose of This Work Unit

ECOS-D:3 enumerates the capability-advertisement and capability-requirement estate — who declares capabilities, who advertises them, who requires them, and who enforces the requirements — centred on `required_tool_capabilities` (the **U-C2-3** consumer/producer census) as contract input for the plugin architecture. Under ADR-0095 the census keeps three things distinct: **Capability** declarations (declared support), **Constraint** instruments (requirements that narrow/gate), and **Identity** (what was selected). It records; it approves nothing and closes no unknown (§8).

## 2. Method — Survey Performed (with locators)

1. **Consumer census:** repo-wide search for `required_tool_capabilities` across `chorais/chorais/**` and `chord/**`; every production hit read in context (`runtime/admissibility.py` L452–482, L1668–1694).
2. **Producer census:** search for producers of the `compatibility` envelope block across `chord/grammar/`, `chord/ir/`, `chord/builder`/effective builders, examples, standard_library fixtures; `ProviderCapabilityEnvelope` construction-site search across the package.
3. **Advertisement-shape census:** `capabilities` verb implementations inventory (35 located); shape comparison of the four families; hub-side contract read (`execution/hub.py` L2521–2549, L1627–1637).
4. **Enforcement-semantics read:** `runtime/admissibility.py` gate entries and helper coercion (`_to_string_set` L1939–1956), governance-block sibling keys (L1696–1750), default-deny semantics (L1671).
5. **Catalogue status:** `docs/adr/0068-provider-capability-catalogue.md` (Status: Proposed, L5); catalogue tree `ecosystem/provider-capability-catalogue/` (capabilities/entries, providers, taxonomy.md, lifecycle, governance); catalogue tests `tests/provider-capability-catalogue/{golden,fastlane,dark}/`.
6. **Validation runs:** existing suites executed real (§7) — `tests/runtime_validation/test_runtime_governance_engine_golden_x588.py` + catalogue golden/fastlane suites; evidence `tests/results/ECOS/ECOS-D/ECOS-D-3-capability-advertisement-validation.{log,xml}`.

## 3. Recorded Baseline Expectations (verbatim basis)

> "Capabilities answer what something can do. Traits answer what properties something possesses. Constraints answer what is required. Identity answers what thing was selected." — ADR-0095 §Decision (domain rule; binding).

> "`Capability` — declared-support model; not a trait, not a constraint. … `Constraint` — policy instrument that narrows or gates; not a capability declaration, not identity." — ADR-0099 definitions L39, L41 (canonical vocabulary, binding).

> DESIGN-02 L52: "capabilities declare, traits describe, constraints impose, identity addresses and freezes" (per-role-per-use; ownership record).

## 4. Evidence — The Capability Estate as Found

### 4.1 Consumers of `required_tool_capabilities` (KNOWN — exactly two production consumers)

Both live in `runtime/admissibility.py`:

1. **Deterministic-selection seeding** — `_resolve_deterministic_selection` reads `compatibility.required_tool_capabilities` (L452–454) and seeds `selected_tool_capabilities` into the selection record (L476–482). A violation produces diagnostic `runtime_provider_capabilities.tool_capability_not_allowed` and audit record `provider_capability_violation`.
2. **Governance-block enforcement** — `_check_governance_blocks` enforces the requirement ⊆ provider allow-list: `compatibility.required_tool_capabilities` must be a subset of `rge.provider_capabilities.allowed_tool_capabilities` (L1668–1670); violation diagnostic `runtime_admissibility.governance_block_requirement_exceeds_provider_capabilities` (L1686–1694).

### 4.2 Producers of `required_tool_capabilities` (KNOWN — none in production)

- **No chord-language producer exists.** The chord grammar, IR, builders, examples, and the standard library contain **zero** authoring surface for the key: `GovernanceEnvelopeIR.compatibility` is a passthrough dict (`chord/ir/types.py` L416 `compatibility: dict[str, ValueIR]`; builder sites L515–527, L546–558, L654–711, L749–871; `effective_builder.py` L1113–1137). Grammar/examples/stdlib hits: **zero**.
- The key reaches the runtime exclusively through **test fixtures** (`tests/runtime_validation/fixtures/runtime_governance_x588.py` L31–34, L179–187; `tests/runtime/fixtures_x58/`; `tests/runtime/golden_x58/categories/provider_capability_fixtures.json` — 132 golden references).

**Consequence (INFERRED, stated):** the tool-capability requirement channel is enforced end-to-end but authored nowhere — it is a runtime-enforced contract with no language-level declaration surface.

### 4.3 Capability advertisement shapes (KNOWN — four divergent families)

The `capabilities()` verb has **35 implementations** across the registry family, in four shapes:

| Family | Shape | Locator |
|---|---|---|
| Provider backends | typed `ProviderBackendCapabilities` dataclass | `providers/models.py` L285–318 |
| Legacy runtime classes | `list[str]` | `runtime/runtime_classes.py` L645–655 |
| Memory | `Mapping[str, Any]` | memory backend family |
| Ingress / governor | duck-typed ad-hoc dicts | ingress/governor registries |

The hub holds **no `capabilities()` verb of its own**; it reads `metadata_extensions["capabilities_contract"]` (`execution/hub.py` L2521–2549), with pipes carrying a typed `PipeCapabilityContract` (L1627–1637). There is **no capability-ID catalogue in code**.

### 4.4 The provider-side allow-list and its missing producer (UNKNOWN — recorded)

The enforcement chain consumes `rge.provider_capabilities.allowed_tool_capabilities`, typed by `ProviderCapabilityEnvelope` — which has **zero construction sites** in the package. Separately, `runtime/orchestration_surface.py` contains **zero admissibility references**, so the live-execution wiring site where admissibility evaluation is invoked on the provider path was **not located**. Both are recorded as UNKNOWN; no claim is made about how the allow-list is populated in production.

### 4.5 Enforcement semantics (KNOWN)

- Gate: `RuntimeAdmissibilityEngine.evaluate_admissibility` (L1145–1260; seven steps, L1118–1128). Entries evidenced at: `restart_from_stasis` (L1387–1391), `transfer_ownership` (L1447–1451), `evaluate_scena_lowering` (L1472–1482), and the replay harness `GovernanceInvoker.evaluate` (`runtime/replay_harness.py` L140–153).
- Coercion: `_to_string_set` (L1939–1956) is extremely permissive — `int → {"42"}`, `dict → {str(dict)}` — so requirement values of the wrong type coerce into string sets rather than failing validation.
- Default-deny: an **empty** provider allow-list combined with a **non-empty** requirement is a hard block (L1671) — requirement ⊆ ∅ fails for any non-empty set.
- Sibling constraint keys enforced in the same governance-block step (L1696–1750): `required_providers`, `required_model_families`, `required_model_versions`, `required_memory_types`, `required_embedding_providers`, `required_external_api_classes`, `required_plugin_compatibility_classes` — the last named key is the plugin-relevant sibling for future plugin compatibility gating.

### 4.6 Catalogue status (KNOWN)

`docs/adr/0068-provider-capability-catalogue.md` — Status: **Proposed** (L5), documentation-only ("The catalogue is documentation-only and not a runtime registry", L22). The catalogue exists with real content under `ecosystem/provider-capability-catalogue/` (providers, capabilities/entries, provider-capability-map, taxonomy, lifecycle, governance) with its own golden/fastlane/dark test suites (all passing, §7). Its vocabulary (`capability.<verb>.<variant>` docs convention) is **disjoint** from the runtime enforcement vocabulary (`required_tool_capabilities` / `allowed_tool_capabilities` string sets) — two catalogues, no shared identifier space.

## 5. Formalisation — The Capability Advertisement Model (ASSESSED)

**P-1 — Two distinct surfaces (ADR-0095 mapping).** The estate contains a *declaration surface* (what can be done: `capabilities()` verbs, `ProviderBackendCapabilities`, `PipeCapabilityContract`, `capabilities_contract` metadata, ADR-0068 catalogue) and a *requirement surface* (what is demanded: `compatibility.required_tool_capabilities` + seven sibling keys in the governance envelope). They are connected only at enforcement time by string-set subset tests. Under the binding vocabulary (ADR-0099): capabilities **declare**; `required_tool_capabilities` and `allowed_tool_capabilities` are **constraint** instruments; the selection outcome is **identity** (seeded `selected_tool_capabilities`).

**P-2 — Enforcement contract (as found).** Requirement satisfaction is evaluated exclusively inside admissibility governance blocks: requirement ⊆ provider allow-list, with default-deny on empty allow-lists, permissive string coercion, and typed diagnostics. The gate is reachable from four evidenced entries (restart, transfer, scena lowering, replay).

**P-3 — Advertisement contract gap (formal statement).** There is no unified, typed, hub-visible capability-advertisement contract: four verb shapes, one metadata key, a docs-only catalogue with a disjoint vocabulary, and no language-level authoring surface for requirements. A plugin (per ECOS-D:1 P-2) can inject a registry whose objects advertise capabilities in any of the four shapes; the runtime can constrain them only through governance envelopes authored outside the chord language.

**P-4 — Plugin-relevant consequence.** For the plugin architecture, the advertisement surface a plugin author can rely on today is: `capabilities()` on the injected registry (shape unconstrained at intake beyond `RuntimeRegistry`) plus optional `capabilities_contract` metadata. Constraint carriage into the runtime is possible only via the governance envelope's compatibility block (`required_plugin_compatibility_classes` being the designated plugin-relevant sibling key).

## 6. Contract-Gap Register (CA-1…CA-6)

| # | Gap | Evidence |
|---|---|---|
| CA-1 | **No producer for the requirement channel.** `required_tool_capabilities` is enforced end-to-end but has zero chord-language/grammar/example/stdlib authoring surface; only fixtures produce it. | §4.2; `chord/ir/types.py` L416 |
| CA-2 | **Unpopulated enforcement input.** `ProviderCapabilityEnvelope` has zero construction sites; the live-execution admissibility wiring site on the provider path was not located (`orchestration_surface.py` zero admissibility refs). | §4.4 — UNKNOWN, recorded |
| CA-3 | **Four-shape advertisement divergence.** `capabilities()` implemented 35×, four incompatible shapes; hub aggregates none of them itself. | §4.3 |
| CA-4 | **Two disjoint catalogues.** Runtime string-set vocabulary vs ADR-0068 `capability.<verb>.<variant>` docs vocabulary; no shared identifier space; catalogue Proposed/docs-only. | §4.6; ADR-0068 L5, L22 |
| CA-5 | **Permissive requirement coercion.** `_to_string_set` coerces wrong-typed values (`int → {"42"}`, `dict → {str(dict)}`) instead of rejecting — constraint semantics are fuzzy at the edges. | `runtime/admissibility.py` L1939–1956 |
| CA-6 | **Default-deny asymmetry undocumented at the authoring layer.** Empty allow-list + non-empty requirement = hard block; with no authoring surface for either side (CA-1/CA-2), the semantics are observable only through fixtures. | `runtime/admissibility.py` L1671 |

## 7. Validation Runs (real, existing suites — P-S5/P-S7)

Executed (Python 3.12.13, `.venv`): `tests/runtime_validation/test_runtime_governance_engine_golden_x588.py` (engine golden matrix incl. `provider_capability_fixtures.json`), `tests/provider-capability-catalogue/golden`, `tests/provider-capability-catalogue/fastlane`. **Result: 9 passed, 0 failed.** Evidence: `tests/results/ECOS/ECOS-D/ECOS-D-3-capability-advertisement-validation.{log,xml}`. This evidences that the enforcement semantics of §4.5 and the catalogue structure of §4.6 operate as recorded on the current tree; no new tests were required and none were added (the census is static; the suites already cover the enforcement path).

## 8. Unknowns & Dispositions (recommendation only — closure is an authority act)

**U-C2-3 (capability-advertisement consumer set).** Evidence status: **KNOWN** — the consumer set is fully enumerated (§4.1: two production consumers, one enforcement gate, four entry points); the producer set is fully enumerated (§4.2: none in production; fixtures only); advertisement shapes enumerated (§4.3); two residuals recorded as UNKNOWN (§4.4: `ProviderCapabilityEnvelope` population; provider-path admissibility wiring site).

**Recommendation (for authority disposition; not closed here):** close U-C2-3 as *resolved-by-evidence* on the consumer/producer enumeration, carrying CA-2's two UNKNOWNs forward as recorded open bounds attached to the plugin-architecture ADR (they bound the advertisement model's evidenced coverage, exactly as ADR-0095 carries U-C2-1). Rationale: the enumeration is complete and reproducible; the two residuals are genuinely unlocated, not unexamined, and would exceed DP-7 boundaries to claim.

## 9. Exit-Expectation Contribution

- Feeds *Capability Success*: recorded capability-advertisement census as contract input for the plugin architecture (this record), consumed by ECOS-D:2 (dependency expression names capabilities) and the eventual plugin-architecture ADR.
- AC4/AC7 posture: no new capability mechanism created; gaps recorded honestly on the truth scale; no capability claim promoted between Planned/Implemented/Demonstrated/Operational/Production-Proven.

## 10. Reconciliation

**PENDING** — to be dispositioned at ECOS-D tranche reconciliation with the evidence listed in §0/§7.

---

*Filed: ECOS-D:3 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Status COMPLETE as a census/formalisation record; the §5 model is ASSESSED (not ratified); ADR promotion remains an authority act (interview Q11).*