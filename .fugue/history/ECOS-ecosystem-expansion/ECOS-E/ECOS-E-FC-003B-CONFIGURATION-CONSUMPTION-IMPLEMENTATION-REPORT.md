# ECOS-E-FC-003B — Provider Configuration Consumption Implementation Report

Tranche:
ECOS-E

Concern:
ECOS-E-FC-003B — Provider Configuration Consumption Implementation

Origin:
ECOS-E-FC-003A authority disposition — the configuration gap is **wiring**, not missing baseline capability (G-1 admission validation hop; G-2 hydration → runtime consumption hop).

Status:
IMPLEMENTED — AWAITING AUTHORITY DISPOSITION

Date:
2026-11-05

---

## 1. Mandate Compliance

FC-003B commissioned implementation wiring only, within the two seams bounded by FC-003A:

| Seam | Commissioned Capability | Delivered |
| --- | --- | --- |
| G-1 Admission Validation | Required Present / Required Missing / Unknown Values / Admission Outcome via existing admission seams | ✅ Delivered (§3) |
| G-2 Hydration → Runtime Consumption | Forwarded hydrated configuration into provider execution for AI providers AND memory providers | ✅ Delivered (§4, §5) |
| I-1 Provenance | Value origin / admission outcome / hydration outcome recorded without exposing secret values | ✅ Delivered (§6) |

Mandatory validation targets: at least one AI provider AND at least one memory provider demonstrated through Requirement → Value → Admission → Hydration → Runtime Consumption. Both demonstrated (§7).

### Explicit Exclusions — Respected

No typed configuration schemas, secret channels, credential stores, trust models, ADR changes, manifest version changes, Chord grammar changes, or scenario changes were introduced. No architecture modification occurred. No ADR modification occurred. All implemented logic lives inside existing structures: the registry registration seam, the runtime context fields, the hydration bridge, the provider request build path, and the memory retrieve path.

---

## 2. Change Inventory (Diff Review)

Eight production files and one test file. All changes are additive wiring; no existing call contract changed shape.

| File | Change | Purpose |
| --- | --- | --- |
| `chorais/registry/base_registry.py` | Module helpers `parse_configuration_requirements` (L32), `configuration_requirement_missing` (L81, underscore-tolerant; None/absent/empty-string = missing), `undeclared_configuration_values` (L98, public keys only); no-op hook `_validate_configuration_requirements` (L453) invoked from `BaseCategoryRegistry.register` (L244) before identity-contract build | G-1 seam — opt-in; the nine existing `_validate_metadata_extensions` overrides are untouched and base behaviour without declared requirements is unchanged |
| `chorais/providers/registry.py` | Override of `_validate_configuration_requirements` (L~361–415): redacted `configuration_admission` metadata domain, `ProviderMetadataError` on missing required values, warning diagnostic (code `X7402`, `severity: warning`) for undeclared supplied values | G-1 for AI providers |
| `chorais/memory/registry.py` | Mirror override (L~361): redacted `configuration_admission`, `MemoryMetadataError` on missing required, `X7A02` warning diagnostic | G-1 for memory providers |
| `chorais/registry_entry_boundary_adapter.py` | `attach_boundary_metadata` fixed domain list extended with `configuration_requirements` + `configuration_admission` (L135–136) | Entries carry only the fixed domain list — without this the admission outcome never reached entry metadata |
| `chorais/runtime/context.py` | `ProviderContext.provider_declarations` (L289) + `MemoryContext.memory_declarations` (L413) fields; normalizers `normalize_provider_declarations` / `normalize_memory_declarations` (L172/177, fail loudly via `ExecutionContextError`); deterministic matchers `declaration_config_for` (L182, sorted-alias merge, later alias wins per key) and `declaration_aliases_for` (L203); declaration carriage in `_clone_provider_context` (L134) | G-2 carriage — canonical declaration home on the runtime context |
| `chorais/runtime/hydration.py` | `provider_declarations_from_runtime_scena` (L206) bridging `RuntimeProviderInstance` → canonical declarations | G-2 hydration bridge — chord `providers { svc: { provider: …, max_tokens: 77 } }` map-form values hydrate into `RuntimeProviderInstance.config` (R-C Hybrid pattern, FC-001 C2/C6) and cross into execution |
| `chorais/runtime/scena_executor.py` | `_coerce_context` dict-branch populates both declaration fields from `initial_context["provider_declarations"]` / `["memory_declarations"]` (L2571–2581), normalized; malformed shapes raise `ExecutionContextError` | G-2 entry point from scenario execution |
| `chorais/runtime/provider_runtime.py` | `_build_provider_request` (L162) merges declaration config with deterministic precedence **request > declaration > context** (L170–176); `_configuration_provenance` (L137) attaches `request_metadata["configuration_provenance"]` per-key origin (`context` / `declaration:<alias>` / `request`) only when declarations exist — zero impact on requests without declarations | G-2 (AI) + I-1. Selection (`select_provider`) is untouched — declaration-blind |
| `chorais/memory/runtime.py` | `memory_retrieve` consumes declaration config for the resolved backend (L89–107): kwargs into retrieve with a `TypeError` fallback to kwargs-only for `MemoryBackend`-protocol backends; `_memory_declaration_config` (L302); provenance log line `config_source=declaration:<alias> keys=[...]` (L95) | G-2 (Memory) + I-1 |
| `tests/unit/test_ecose_fc003b_configuration_consumption.py` | 16-test suite (§7) | Validation evidence |

---

## 3. G-1 Evidence — Admission Validation

Both provider and memory registries validate declared `configuration_requirements` during registration, through the existing registration seam (no new admission architecture):

- **Required Missing → rejected.** `configuration_requirement_missing` treats absent keys, `None`, and empty strings as missing; underscore-prefixed private attributes are inspected tolerantly. `ProviderMetadataError` / `MemoryMetadataError` raised with key names only (`chorais/providers/registry.py` L371–377).
- **Required Present → admitted**, with a redacted `configuration_admission` metadata domain recording `status` (`admitted` / `admitted_with_warnings`), `required_declared`, `optional_declared`, `required_satisfied`, `missing_required`, `undeclared_values`, and `redacted: True`. The hook runs before identity-contract build, so the recorded domain lands in entry metadata and identity hash.
- **Unknown Values → warning, not rejection.** `undeclared_configuration_values` inspects public adapter-config keys only (a `{"repr"}` fallback yields no conclusion) and attaches diagnostic `X7402` (providers) / `X7A02` (memory) with key names only.
- **Malformed requirement shapes fail loudly** rather than silently degrading.

The seam is opt-in: the base implementation is a no-op (`chorais/registry/base_registry.py` L453), and registrations without declared requirements behave exactly as before.

## 4. G-2 (AI) Evidence — Hydration → Runtime Consumption

End-to-end path demonstrated with the real pipeline (real hub, real production Ollama adapter family, real hydration, real `invoke_provider` with the X.9 gate; only the network boundary replaced by a deterministic recording poster — ECOS-E:6 real-path precedent):

```
Chord providers { svc: { provider: "fc003b-ollama", max_tokens: 77 } }
  → hydration map-form → RuntimeProviderInstance.config          (hydration.py)
  → provider_declarations_from_runtime_scena → canonical
    ProviderContext.provider_declarations                        (hydration.py L206)
  → ScenaExecutor._coerce_context normalization                 (scena_executor.py L2571)
  → select_provider (declaration-blind, unchanged)
  → _build_provider_request merge, request > declaration > context
                                                                 (provider_runtime.py L170)
  → Ollama backend: request.parameters["max_tokens"] →
    options.num_predict = 77                                     (ollama_llm.py L44–51)
```

The declared `max_tokens: 77` overrode the default completion budget (512) on the wire — that is the wire-consumption demonstration. Precedence (`request > declaration > context`) and unchanged behaviour for declaration-free requests are both test-asserted.

## 5. G-2 (Memory) Evidence — Hydration → Runtime Consumption

Demonstrated with a durable SQLite memory backend: three entries stored, declarations `{"journal": {"provider": "fc003b-sqlite", "config": {"top_k": 1}}}` entering via `ScenaExecutor._coerce_context`, consumed by `memory_retrieve` — exactly 1 entry retrieved, with the provenance log line `config_source=declaration:journal keys=['top_k']` recorded. Deterministic alias merge and adapter-style unchanged behaviour are test-asserted.

## 6. I-1 Evidence — Provenance Without Secret Exposure

- **Admission provenance:** the `configuration_admission` metadata domain records statuses and key names only, with `redacted: True` (§3).
- **Runtime provenance (AI):** `request_metadata["configuration_provenance"]` maps each configuration key to its origin — `context`, `declaration:<alias>`, or `request` — with later origins overwriting earlier ones per the precedence rule. A test declares `api_key: "sk-never-record-this-value"` and asserts the secret value never appears in serialized metadata (`tests/unit/…` L364–396).
- **Runtime provenance (memory):** the `_log` line records the declaring alias and sorted key names only (`chorais/memory/runtime.py` L95).

## 7. Validation Results

Test file: `tests/unit/test_ecose_fc003b_configuration_consumption.py` — **16/16 passed**.

| Suite | Coverage |
| --- | --- |
| `TestG1ProviderAdmission` (5 tests, L168) | missing-required rejection; redacted admission outcome; X7402 undeclared warning; malformed shapes fail loudly; no-requirements unchanged |
| `TestG1MemoryAdmission` (2 tests, L259) | underscore-private attribute satisfaction; missing-required rejection |
| `TestG2AIConfigurationConsumption` (6 tests, L296) | declaration values reach provider wire (77 → num_predict); deterministic hydration; provenance keys-only incl. secret non-exposure; precedence; declaration-free requests unchanged; malformed declarations fail loudly; deterministic alias merge |
| `TestG2MemoryConfigurationConsumption` (2 tests, L463) | durable SQLite e2e consumption + provenance; adapter-style backends unchanged |

Regression validation:

| Suite | Result |
| --- | --- |
| Full `tests/unit` (repo root) | **9858 passed, 4 skipped, 236 subtests passed** |
| `test_hitl_3_batch_k_runtime_hydration` + `test_hitl_3_batch_m_m5s3_provider_execution` + `test_provider_systems_x286` + `test_hitl_3_batch_i_runtime_cli` | 96 passed |
| `test_runtime_safety_memory_hooks` + `test_memory_runtime_hub_x434` + `test_ecose6_reference_ai_provider_validation` | 63 passed, 3 skipped |
| `test_memory_runtime_orchestration_x435` + `test_hitl_1_batch_c` | 47 passed |

Pre-existing failures note: the root-level non-unit suite contains 93 failures in `tests/mvp/test_xm8_lockdown.py` (frozen-manifest hashes) and three `tests/golden/test_hitl_3_batch_m_s*_golden.py` bridge tests. These were reproduced on a clean (stashed) tree without the FC-003B changes and are unrelated to this work unit.

---

## 8. Honest Findings

**F-1 (pre-existing, recorded, not repaired): the no-declaration memory retrieval gap.** `memory/runtime.py` passes the context positionally to resolved backends when no declarations apply (`backend.retrieve(query, context)`). `MemoryAdapter`-protocol backends accept this; `MemoryBackend`-protocol backends (SQLite) do not, so `memory_retrieve` against a SQLite backend without declarations fails with `MemoryRetrievalError`. This gap predates FC-003B (it exists on the baseline), is preserved as recorded evidence by the suite's control assertion, and supports the FC-003A finding that consumption wiring — not baseline capability — was the gap. Repairing the positional-argument convention for the no-declaration path is outside the FC-003B scope (it changes baseline behaviour unrelated to configuration).

**F-2 (consumption-vocabulary pressure, consistent with CED-21 / PR-2): declaration config carriage beyond `temperature` / `max_tokens`.** The AI-side runtime merge currently feeds `request.parameters` (temperature, max_tokens), which is the only configuration surface the Ollama backend consumes today. A provider declaration carrying arbitrary keys (e.g. `keep_alive`, `format`, `mirostat`) is admitted, hydrated, and merged correctly — but has no backend carriage path to the wire. This is the same declaration-consumption pressure family ECOS-E:6 and ECOS-E:7 independently recorded; it was observed, not repaired (repair would require backend surface work beyond the commissioned seams). Consistent with the FC-003A/FC-003B rule: the platform can now *carry* provider configuration end-to-end; *which* keys each backend consumes remains provider-backend contract surface.

---

## 9. Contract Evolution Note

CED-21 (configuration consumption wiring) is the ledger entry this work unit directly addresses. A candidate disposition of **Resolved Within Baseline** is proposed for authority consideration — the G-1 and G-2 seams are implemented and validated for both provider families within the accepted baseline, with no architecture modification. Proposal only; the disposition remains an authority act.

## 10. Closure Question

> Can provider configuration flow from declaration to runtime consumption through the accepted platform structures?

**Answered — YES**, through implementation and evidence rather than redesign: G-1 and G-2 are closed for both AI and memory providers, with provenance recorded key-names-only, and no architecture, ADR, Chord grammar, manifest schema, or scenario modification.

## 11. Successor Dependency

This report is a mandatory input to **ECOS-E:8** (uncommissioned). Mandatory inherited artefacts:

- This implementation report
- FC-003A Provider Configuration Consumption Model v1
- FC-001 Matrix (C2 / C6 transferability, re-confirmed by ECOS-E:7)
- The recorded consumption-vocabulary pressure (F-2) alongside CED-21 / PR-2
