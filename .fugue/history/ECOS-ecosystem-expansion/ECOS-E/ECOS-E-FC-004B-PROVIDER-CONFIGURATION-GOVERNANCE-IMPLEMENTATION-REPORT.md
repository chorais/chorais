# ECOS-E-FC-004B — Provider Configuration Governance Implementation Report

Work Unit: ECOS-E-FC-004B — Provider Configuration Governance Implementation
Tranche: ECOS-E — Provider Expansion: Cognition & Memory
Commission: `ECOS-E-FC-004B-provider-configuration-governance-implementation.md` (COMMISSIONED, authority figurativelycthulhu, 2026-11-05)
Date: 2026-11-05
Classification: Implementation · Documentation · Provider Governance
Session log: §37 (commission recorded), §38 (execution)

## 1. Mandate Compliance

The commission's objective was documentation, consistency, provider
guidance, and engine governance — not architecture, runtime redesign,
schema systems, or Filtered enforcement. This execution is
documentation-only: six new files under `docs/providers/`, plus this
report. No production code was modified; no Chord, scenario, manifest,
schema, trust-model, or ADR change; no Filtered enforcement; FC-001 /
FC-003A / FC-003B / FC-004 decisions were not reopened.

Explicit exclusions — respected: Filtered enforcement (documented as
**Reserved — Not Implemented**), schema introduction, secret channels,
trust-model changes, ADR modifications, provider runtime changes.

## 2. Deliverables

| Workstream | Deliverable | Location |
|---|---|---|
| GI-1 | Canonical operator reference | `docs/providers/configuration.md` |
| GI-2 | Provider configuration blueprint (Addendum A2) | `docs/providers/provider_configuration_blueprint.md` |
| GI-3 | Machine-readable alignment | Validated — §4 below (registry `configuration_requirements` / `configuration_admission` are the source of truth; documentation mirrors them) |
| GI-4 | Engine admissibility guidance + engine blueprint (Addendum A3) | `docs/providers/engine_configuration_blueprint.md` |
| GI-5 | Future-family onboarding template | `docs/providers/family_onboarding_template.md` |
| Acceptance criterion | Filled provider examples (one AI, one memory) + one engine surface | `docs/providers/ollama.md`, `docs/providers/memory_sqlite.md`, engine surface inside the engine blueprint |
| — | Implementation report | this file |

All six docs are new files; no existing documentation was modified.

## 3. Content Summary

**`docs/providers/configuration.md` (GI-1).** Canonical operator
reference: consumed-or-disclosed platform expectation; configuration
lifecycle (Declaration → Values → Admission → Hydration → Runtime
Consumption → Observation) with the normative ownership model (provider
owns requirements, deployment owns values, admission owns validation,
runtime owns execution); governance-posture table (Reject ADOPTED,
Warn ADOPTED, Ignore PERMITTED-with-disclosure, Filtered RESERVED —
distinct posture, not implemented); machine-readable surfaces
(`configuration_requirements`, redacted `configuration_admission`,
runtime `configuration_provenance`, memory `config_source` log line);
provider-vs-engine configuration distinction; links to the blueprints,
filled examples, and the existing `capabilities.md` /
`provider_binding_v1.md` references. Cross-reference note:
`docs/guides/configuration.md` covers platform/Chord configuration (a
different concern) — as recommended by the FC-004 report.

**`docs/providers/provider_configuration_blueprint.md` (GI-2).** The
Addendum A2 template with fill rules: consumed-or-disclosed
classification for every key; Required/Optional lists must match
`configuration_requirements` exactly; consumed keys require demonstrated
behavioural effects; ignored keys require disclosed rationale; admission
behaviour (REJECT / WARN / DISCLOSED); provenance surfaces (key names
only); validation evidence with dates; DOC/MR/GOV acceptance criteria
referenced.

**`docs/providers/engine_configuration_blueprint.md` (GI-4).** Engines
govern configuration; providers consume it — stated as normative
following FC-001/FC-003A/FC-003B. Engine responsibility set (admission,
hydration, validation, routing, execution, observation); admissibility
surface table; admission rules; normative ownership boundaries;
observation surface; enforcement surface with Filtered marked
**Status: Reserved — Not Implemented**; guidance for future engine
surfaces (registration-seam validation, redacted outcome domains,
warn-not-reject for unknown keys, disclose every ignored key).

**`docs/providers/family_onboarding_template.md` (GI-5).** Six-step
onboarding checklist for new provider/engine families: declare
requirements; consume through the accepted path; document via the
provider blueprint; engine surfaces via the engine blueprint;
machine-readable alignment; validation evidence — mapped to the Addendum
A1 acceptance matrix, with the FC-004B explicit exclusions inherited.

**`docs/providers/ollama.md` (filled A2, AI provider).** Ollama family
surface: consumed keys (`model`, `max_tokens` → `options.num_predict`,
`temperature` → `options.temperature`, `stream`) with defaults;
deployment-owned engine channel (`endpoint`, `timeout_seconds`);
carried-only keys disclosed (`mirostat`, `keep_alive`, `format` — F-2
consumption-vocabulary pressure, consistent with CED-21/PR-2); admission
behaviour with the FC-003B reference declaration
(`required: [base_url], optional: [model]`); provenance surfaces; live
validation evidence (max_tokens 5→3 words vs 120→60 words, llama3.1:8b);
known disclosures (PR-2 `supported_models` inertness; no Filtered).

**`docs/providers/memory_sqlite.md` (filled A2, memory provider).**
SQLite memory family surface: required `db_path` (construction channel —
deployment-owned, recorded boundary: declaration config reaches
operation, not construction); consumed `top_k` (default 10) and `source`
filter with behavioural effects; admission behaviour (`MemoryMetadataError`,
`X7A02`, `security_contract.trust_level` requirement); provenance via
`config_source` log line; live validation evidence (top_k 1 vs 3 entries,
durability proven by reopening from disk); known disclosures (F-1
no-declaration retrieval positional gap; no Filtered).

**Engine surface (filled A3, inside the engine blueprint).** The registry
configuration-admission surface: `chorais/registry/base_registry.py`
(opt-in no-op hook, invoked from `BaseCategoryRegistry.register` before
identity-contract build), overridden by `chorais/providers/registry.py`
(AI: `ProviderMetadataError`, `X7402`) and `chorais/memory/registry.py`
(memory: `MemoryMetadataError`, `X7A02`), with outcomes carried onto
entries by `chorais/registry_entry_boundary_adapter.py`
(`configuration_requirements` + `configuration_admission` fixed-domain
extension). Every admission rule is demonstrated on that surface.

## 4. Machine-Readable Alignment (GI-3)

Documentation must not diverge from the machine-readable source of truth.
Alignment verified key-by-key against the implementation:

| Documented element | Machine-readable counterpart | Alignment |
|---|---|---|
| Required/Optional key lists (both filled examples) | `configuration_requirements` domain shape `{"required": [...], "optional": [...]}` (`chorais/registry/base_registry.py::parse_configuration_requirements`; enforced shapes: mapping-only, non-empty strings, no duplicates, no required/optional overlap — all fail loudly) | MATCH — Ollama reference registration `required:[base_url], optional:[model]` and SQLite `required:[db_path]` are exactly the FC-003B-registered domains |
| Admission behaviour (REJECT/WARN, outcome fields) | redacted `configuration_admission` domain: `status` (`admitted`/`admitted_with_warnings`), `required_declared`, `optional_declared`, `required_satisfied`, `missing_required`, `undeclared_values`, `redacted: True` | MATCH — every documented field is an implemented registry-metadata field; `redacted: True` documented verbatim |
| Warning codes | `X7402` (providers) / `X7A02` (memory) boundary diagnostics | MATCH |
| Provenance surfaces | runtime `configuration_provenance` origins `context` / `declaration:<alias>` / `request`; memory `config_source=declaration:<alias> keys=[...]` | MATCH |
| Governance postures | implemented engine behaviour (reject missing-required/malformed; warn undeclared; pass-through + disclosure for ignored; Filtered absent) | MATCH — documentation claims nothing the engine does not do, and documents Filtered as not implemented |

Evidence for MR-5 (admission outcomes observable): the FC-003B suite
asserts the committed `configuration_admission` domain on registry entries
(`TestG1ProviderAdmission`, `TestG1MemoryAdmission`).

## 5. Acceptance Matrix (Addendum A1) — Evidence Map

| ID | Requirement | Evidence | Result |
|---|---|---|---|
| DOC-1 | Provider documented | `docs/providers/ollama.md`, `docs/providers/memory_sqlite.md` + canonical reference | PASS |
| DOC-2 | Required keys documented | Both filled examples (Required Keys sections match declared domains) | PASS |
| DOC-3 | Optional keys documented | Both filled examples (Optional Keys sections) | PASS |
| DOC-4 | Consumed keys documented | Ollama: model/max_tokens/temperature/stream; SQLite: top_k/source | PASS |
| DOC-5 | Ignored keys documented | Ollama carried-only keys disclosed with rationale; SQLite no-ignored disclosure | PASS |
| DOC-6 | Behavioural effect documented | Runtime Effects tables (wire effects, retrieval cardinality) | PASS |
| DOC-7 | Defaults documented | Ollama: max_tokens 512 / temperature 0.0 / stream false / timeout 600.0; SQLite: top_k 10 | PASS |
| DOC-8 | Admission rules documented | Both filled examples + engine blueprint + canonical reference | PASS |
| MR-1 | configuration_requirements present | Registry metadata domain, carried by `attach_boundary_metadata` | PASS |
| MR-2 | configuration_admission present | Redacted admission domain on entries | PASS |
| MR-3 | Required keys machine-readable | `parse_configuration_requirements` enforced shape | PASS |
| MR-4 | Optional keys machine-readable | Same enforced shape | PASS |
| MR-5 | Admission outcomes observable | FC-003B suite assertions on committed entry metadata | PASS |
| CON-1 | Consumed keys demonstrated | FC-003B Validation Review V-1 (max_tokens, live) / V-2 (top_k, durable) | PASS |
| CON-2 | Admission enforced | V-1/V-2 negative admission live-demonstrated; suite rejection tests | PASS |
| CON-3 | Warn posture demonstrated | `X7402`/`X7A02` suite tests (undeclared values surfaced) | PASS |
| CON-4 | Provenance visible | V-3 (all five trace surfaces); provenance suite tests | PASS |
| CON-5 | Consumption documented | Documentation equals implementation (§4 alignment) | PASS |
| GOV-1 | Reject posture implemented | Registration-seam rejection (both registries), suite-asserted | PASS |
| GOV-2 | Warn posture implemented | `X7402`/`X7A02` diagnostics, suite-asserted | PASS |
| GOV-3 | Ignore posture disclosed | Carried-only keys disclosed in both filled examples | PASS |
| GOV-4 | Consumed-or-disclosed satisfied | No silent inertness: every documented key is consumed or disclosed | PASS |
| GOV-5 | Secret values absent | Key names only in all documented surfaces; secret non-exposure test-asserted in FC-003B suite | PASS |

**Full matrix PASS.** One criterion is documented-as-reserved rather than
implemented by design: the Filtered enforcement surface is recorded as
**Status: Reserved — Not Implemented** per the commission's explicit
exclusions and the FC-004 authority closure (Filtered RECOGNISED /
DISTINCT / RESERVED).

## 6. Additional Acceptance Criterion

> FC-004B is not complete until at least one AI provider and one memory
> provider have been documented using the canonical provider template,
> and at least one engine surface has been documented using the engine
> template.

**SATISFIED:**

- AI provider documented via the canonical template: `docs/providers/ollama.md`
- Memory provider documented via the canonical template: `docs/providers/memory_sqlite.md`
- Engine surface documented via the engine template: registry
  configuration-admission surface (filled A3 section inside
  `docs/providers/engine_configuration_blueprint.md`)

The templates are therefore proven workable before ECOS-E:8 inherits
them — the filled examples were written against real, live-validated
consumption surfaces, not idealised ones.

## 7. Validation

No production code was modified; the documentation is additive. Code-
level claims in the documentation were verified against the current tree
(`chorais/providers/ollama_llm.py`, `chorais/providers/ollama_runtime_transport.py`,
`chorais/memory/backends/sqlite_memory.py`, `chorais/registry/base_registry.py`,
`chorais/providers/registry.py`, `chorais/memory/registry.py`,
`chorais/registry_entry_boundary_adapter.py`) and against the FC-003B
suite and live validation review, which remain the validation evidence
(16/16 FC-003B suite; full `tests/unit` 9858 passed at FC-003B
execution). No test run was repeated for this documentation-only
execution; no behaviour changed.

## 8. Honest Findings

- **F-1 (carried into documentation, not repaired):** Ollama keys beyond
  the consumed set (`mirostat`, `keep_alive`, `format`) and any memory
  keys beyond `top_k`/`source` are carried, not consumed. This is
  disclosed in both filled examples — it is the same
  consumption-vocabulary pressure family recorded by ECOS-E:6, ECOS-E:7,
  and FC-003B (F-2/CED-21-closure context/PR-2). Documentation follows
  reality; it does not anticipate future backend carriage surfaces.
- **F-2:** The SQLite no-declaration retrieval positional gap (FC-003B
  honest finding F-1) is disclosed in `docs/providers/memory_sqlite.md`
  as a known limitation. It remains recorded baseline evidence.
- **F-3:** The FC-003B reference registrations
  (`required:[base_url], optional:[model]` / `required:[db_path]`) are
  test-scoped registrations, not permanent production registrations. The
  filled examples document them as the machine-readable source of truth
  *for those registrations*; production deployments declare their own
  requirements through the same opt-in seam.

## 9. Closure Question

> Can provider and engine configuration governance be implemented as
> reusable, documented standards for future ECOS families?

**Answered — YES**, through documentation proven against real surfaces:
a canonical reference, a reusable provider blueprint, a reusable engine
blueprint, a future-family onboarding template, and two filled provider
examples plus one filled engine surface — all aligned with the
machine-readable registry metadata, with no architecture modification
and no re-opening of FC-001/FC-003/FC-004 decisions.

## 10. Successor Dependency

ECOS-E:8 (Reference Memory Providers) inherits:

- Configuration: established (FC-001) ✓
- Consumption: implemented and live-validated (FC-003B) ✓
- Governance: adopted (FC-004) ✓
- Documentation: implemented as reusable standards (FC-004B) ✓

Future provider and engine authors start from
`docs/providers/family_onboarding_template.md`; reference memory
providers in ECOS-E:8 document their configuration surfaces via
`docs/providers/provider_configuration_blueprint.md` and are assessed
against the Addendum A1 acceptance matrix.

Disposition awaits authority review.
