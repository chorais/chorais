# ADR-0100: Architectural Identity Model

**Status:** Ratified — AD-ECOS-C-6-B, 2026-10-21 (RATIFIED WITH AMENDMENTS; amendments A1–A5 incorporated in this revision)
**Date:** 2026-10-21
**Anchor:** DECOR-ECOS.3 (ECOS-C Tranche Activation)
**Tranche:** ECOS-C — Registry Unification & Semantic Resolution (ECOS-ecosystem-expansion)
**Directive:** ECOS-C:6:B — ADR-0100 Architectural Identity Model (continuance of ECOS-C:6:A — Identity Model Evidence Collection & Architectural Framing; the formalisation classified as Future ECOS Candidate row 1 of the ECOS-C:6:A future-concerns register, adopted here by authority commissioning)
**Consumes:** ECOS-C:6:A (primary evidence source) · ECOS-C:3 · ECOS-C:4 · ECOS-C:5 + AD-ECOS-C-5 · [ADR-0095](./ADR-0095-semantic-resolution-domains.md) · [ADR-0096](./ADR-0096-deterministic-selection-identity-freeze.md) · [ADR-0097](./ADR-0097-registryhub-architectural-role.md) · [ADR-0098](./ADR-0098-semantic-resolution-participation-model.md) · [ADR-0099](./ADR-0099-common-resolution-vocabulary.md) · [ADR-0058](./0058-scena-lifecycle-contract.md) · [ADR-0059](./0059-scena-retention-policy-specification.md)
**Related:** [ADR-0095 Semantic Resolution Domains](./ADR-0095-semantic-resolution-domains.md) · [ADR-0096 Deterministic Selection & Identity Freeze](./ADR-0096-deterministic-selection-identity-freeze.md) · [ADR-0097 RegistryHub Architectural Role](./ADR-0097-registryhub-architectural-role.md) · [ADR-0098 Semantic Resolution Participation Model](./ADR-0098-semantic-resolution-participation-model.md) · [ADR-0099 Common Resolution Vocabulary](./ADR-0099-common-resolution-vocabulary.md) · [Identity Freeze Lifecycle](../design/resolution/identity-freeze-lifecycle.md)
**Ratification:** AD-ECOS-C-6-B — Authority Disposition "ADR-0100 Architectural Identity Model" (figurativelycthulhu, Tech Lead, 2026-10-21): disposition **RATIFIED WITH AMENDMENTS**; ratification granted subject to amendments A1–A5, incorporated in this revision (disposition recorded in `ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md` §Authority Disposition; session-log §8)

---

## Context

ECOS-C evidenced identity everywhere — in registry resolution, semantic resolution, deterministic selection, identity freeze, replay, governance, provenance, and recovery — but always as a distributed concept carried by many mechanisms rather than one named architecture. ECOS-C:6:A consolidated that evidence into a single framing record: twelve identity forms, an eleven-responsibility model, a nine-stage lifecycle, and a stability model, all classified from inherited locators with zero new census work. ECOS-C:6:A's future-concerns register classified the formalisation of that framing as a dedicated identity-domain ADR — the sanctioned extension path under the ADR-0095 no-collapse rule. This ADR is that formalisation, commissioned as ECOS-C:6:B. It ratifies what the evidence already shows as architecture so that future engineers, tranches, and programmes can answer identity questions directly against this record instead of re-reading ECOS-C:1–6:A history.

## Evidence basis (VT-1)

Every claim traces to the ECOS-C:6:A framing record (primary input), whose own evidence bottoms out in the ECOS-C:1–5 predecessor records; locators below are inherited through ECOS-C:6:A. Supporting anchors: ECOS-C:3 (trait resolution and freeze), ECOS-C:4 (hub role, RH-6/RH-7), ECOS-C:5 + AD-ECOS-C-5 (posture), ADR-0095–0099 (series baselines, Proposed — consumed as commissioned inputs), ADR-0058/ADR-0059 (Accepted).

- **Twelve identity forms** (ECOS-C:6:A §4.1, F1–F12, all KNOWN): `namespace/name@version` entries (`registry/base_registry.py` L192–246; `registry_entry_boundary_adapter.py` L63–71); eight-value `RegistryCategory` (`execution/canonical_registry_contract.py` L39–49); `canonical_hash` and in-memory provenance chains (L136–183; `execution/hub.py` L2625–2646); scena `run_id` (ADR-0058; `execution/hub.py` L2325–2329); `scena_id` + `effective_ir_hash`; `execution_id = uuid5(scena_id|effective_ir_hash)` with the GRE-01 explicit not-wall-clock comment (`runtime/admissibility.py` L2298–2310, L2304–2308, field L292); the twelve-field frozen selection bundle with `tie_break: "lexicographic"` inside `{deterministic: True, canonical_hash, trace_hash, replay_hash}` (`runtime/orchestration_surface.py` L8967–8999); `invocation_hash` / `ChorusProviderInvocationCanonical` C.17 re-freeze (L2546–2588); `CapabilityIdentity` five-field composite (`persona/capability_resolution.py` L63–68); `lineage_digest` sha256 (L15–16, L73–94); provider-selection identity via the named-phase chain and nine-field `ProviderSelectionRecord` (`orchestration_surface.py` L8766–8830; `runtime/admissibility.py` L395–480, L224–234); stage `depends_on` (`runtime/scena_executor.py` L562–566).
- **Eleven identity responsibilities** (ECOS-C:6:A §4.2): addressing, resolution substrate, ownership separation, provenance, selection-outcome recording, replay, recovery, persistence, governance, federation, discovery.
- **Lifecycle** (ECOS-C:6:A §4.4): eight stages evidenced — Creation → Transport → Consumption → Freeze → Audit → Persistence → Replay → Recovery; **Retirement not evidenced** as an identity-form lifecycle stage (ADR-0059 retention adjacency "without redefining lifecycle semantics"; eviction bounded U-C2-2).
- **Freeze map** (ECOS-C:6:A §4.6; ADR-0096 stage table): three freeze sites — orchestration `_freeze_mapping` (L8967–8982), `ChorusProviderInvocationCanonical.__post_init__` re-freeze (L2559–2565), `CapabilityLineage.__post_init__` digest freeze (L73–94); freeze-created vs freeze-participating identities mapped; replay re-derivation with all `selected_*` UNSET (`runtime/replay_harness.py` L534–562) and equivalence threshold 0.85 with concurrency-drift → `reject_or_escalate` (L518–531); durable persistence single site (`scena/registry.py` L376–380, U-C4-1); hub snapshots are `datetime.now`-timestamped captures — "a different function, recorded as distinct" (ECOS-C:4 F8).
- **Governance consumption** (ECOS-C:6:A §4.8): admissibility nine checks (L395–480); X.9 first authoritative gate (`execution/hub.py` L429–453); `_enforce_entry_lifecycle` (L526–530) and `_enforce_entry_federation` (L554–558); discovery trust gate GUEST/TRUSTED/AUTHORIZED (`execution/discovery_security_gate.py` L7–11, L808–865); evaluator BLOCK and `_pipe_caps` (L1625–1629); `hash_provenance_bundle` integrity (L2003–2019); ADR-0059 retention metadata visible to governance/security/precedence evaluators.
- **RegistryHub posture** (ECOS-C:6:A §4.9; ECOS-C:4 RH-4/RH-7/F8; ADR-0097): identity access host (`get_entry`/typed accessors; `get_scena(run_id)` L2325–2329; provenance-chain lookup L2642–2646); identity carrier (E1–E12 convergence); in-memory provenance/snapshot host (L2441–2617); **not** identity authority (RH-7), **not** freeze owner; no traits→identity verb (ECOS-C:3 100-definition census; `execution/runtime_registry.py` L9–20 identity-keyed protocol).
- **Stability model** (ECOS-C:6:A §4.10): all six classes evidenced — Transient (in-memory hub stores; pre-freeze candidates), Persistent (frozen artefacts; single durable site), Deterministic (uuid5; lexicographic tie-break; sha256; payload-hash), Derived (from `scena_id|effective_ir_hash`; from lineage content), Canonical (X.6/X.7 + `canonical_hash`; C.17 bundle; frozen bundle), Composite (`CapabilityIdentity`; `name@version`; `execution_id`).
- **Domain posture** (AD-ECOS-C-5 row 5; ADR-0095 Decision): capabilities, traits, constraints, and identity accepted as demonstrated-distinct, independent architectural domains; ADR-0098 participation rows — Lookup E (identity-keyed), Resolution I/F, Execution Routing E.

## Interpretation (VT-6)

The evidence describes identity as a first-class architectural domain realised through a *layered, distributed, deterministic* family of forms rather than a single identifier. No single identity authority is evidenced: authority for different identity categories resides in different surfaces (registration and contract layers, runtime engines, the persona domain, the scena domain), and the forms compose — scena identity feeds execution identity; selection identity freezes into invocation identity; lineage identity freezes persona-side selections. Multiple identity forms coexisting is not fragmentation (C-R5 lessons: apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines); it is the evidenced shape of one coherent model in which every form is deterministically derivable or deterministically recorded, which is precisely the property that makes freeze, replay, and recovery coherent. Read through the Single Resolution lens (C-R3, interpretive only): many identity forms, one deterministic identity discipline.

## Architectural Findings

Ratified as architecture (each anchored in ECOS-C:6:A evidence):

- **AF-1 — Identity is a first-class architectural domain.** Identity is not merely metadata. It participates in resolution (identity-then-validate substrate; identity-keyed lookup and access), freeze (three evidenced freeze sites), audit (frozen `RuntimeAuditRecord`), replay (re-derivation and equivalence), recovery (persisted frozen artefacts), and governance (eight evidenced consumption surfaces) (ECOS-C:6:A §4.2–4.4, §4.6, §4.8).
- **AF-2 — Identity is distributed.** No single identity authority is evidenced. Identity authority is distributed across registry contracts (entry and category identity), runtime systems (execution and provenance identity), persona systems (capability and lineage identity), scena systems (scena and dependency identity), and audit systems (execution identity and frozen audit records) (ECOS-C:6:A §4.3; ECOS-C:4 RH-7).
- **AF-3 — Identity is layered.** Identity exists at multiple layers — registry, runtime, execution, persona, provenance (ECOS-C:6:A §4.5 scope matrix). The existence of multiple identity forms does not imply architectural conflict; layering is the evidenced mechanism by which distinct concerns own distinct identity stages.
- **AF-4 — Identity is deterministic.** Evidenced identity forms derive from deterministic selection (lexicographic tie-breaks, `deterministic.lexical`), deterministic derivation (`uuid5(scena_id|effective_ir_hash)`, GRE-01 — explicitly not wall-clock), deterministic hashing (sha256 `lineage_digest`; payload-hash `invocation_hash`), and deterministic freeze (`{deterministic: True, canonical_hash, trace_hash, replay_hash}`) (ECOS-C:6:A §4.10).
- **AF-5 — Identity freeze creates architectural stability.** Freeze is the mechanism by which Selection → Execution → Replay → Recovery remain coherent: a recorded winner with tie-break, a canonical identity, re-derivable selection, an auditable frozen record, and a deterministic envelope (ADR-0096 five requirements; ECOS-C:6:A §4.6).
- **AF-6 — Identity equality is a replay primitive.** Replay operates as re-derive → compare → validate equivalence — not blind replay of stored execution: the harness re-derives with all `selected_*` UNSET and the equivalence report (threshold 0.85; concurrency drift → `reject_or_escalate`) validates that re-derived identity matches frozen identity (ECOS-C:6:A §4.6; `runtime/replay_harness.py` L534–562, L518–531).

## Architectural Decision (VT-6)

1. **Identity is formalised as a first-class architectural domain**, realised through the ten identity categories adopted in §Identity Categories below. This formalisation records evidenced behaviour; it creates no new mechanism, schema, or runtime path.
2. **The domain rule is ratified verbatim:** "Capabilities answer what something can do. Traits answer what properties something possesses. Constraints answer what is required. Identity answers what thing was selected." Identity participates in common resolution machinery with the other three domains but is not the same semantic domain ([ADR-0095](./ADR-0095-semantic-resolution-domains.md)).
3. **The no-collapse rule is binding.** Identity ↔ Capability, Identity ↔ Trait, and Identity ↔ Constraint are *relationships*, not mergers. Interaction evidence is recorded per-role-per-use (ADR-0095 Decision 2). Future readers are explicitly prohibited from interpreting `CapabilityIdentity` — a composite identity form that *carries* capability fields — as proof that identity and capability are identical domains; the same prohibition applies to any identity form carrying trait-like or constraint-like fields. Any merge, rename, or re-scope of these domains is an authority act expressed in its own ratifying ADR.
4. **The participation model (§Identity Participation Model) is adopted as the architectural account** of how identity participates in resolution, freeze, governance, replay, and recovery.
5. **The RegistryHub relationship (§RegistryHub Relationship) and the cognition boundary (§Cognition Boundary) are ratified as recorded** — classifications consumed from ADR-0097 and the Cognition Protection Clause; neither is altered here.
6. **No implementation is authorised or proposed.** This ADR changes no code, no schema, no runtime behaviour; it is an architecture record.

### Boundaries and non-goals

- No implementation work, runtime modification, refactoring, or behavioural change is authorised or proposed.
- No schema, identifier format, hashing specification, or data model is defined beyond what the evidence already records.
- No query language, trait-resolution engine, or dependency grammar is created.
- No RegistryHub redesign, enhancement, or designation is made.
- No cognition redesign, migration, or ownership transfer is proposed.
- Future concerns (§Future Concerns) are recorded as concerns only — no solution design, no architecture beyond evidenced findings.

## Identity Categories

Ten categories, mapped from the twelve evidenced forms (ECOS-C:6:A §4.1; F5 folds into Scena Identity as its derivation substrate; F7 and F11 fold into Selection Identity). Purpose / Scope / Authority / Participation recorded separately per category. Authority held distinct from ownership and hosting per C-R6.

**Amendment A1 (AD-ECOS-C-6-B) — architectural categories, extensible not exhaustive:** "The ten categories defined in this ADR represent architectural categories evidenced at the time of ratification. Future identity forms may emerge without invalidating the category structure. The category model is therefore extensible rather than exhaustive."

| # | Category | ECOS-C:6:A form(s) | Purpose | Scope | Authority | Participation |
|---|---|---|---|---|---|---|
| 1 | **Registry Identity** | F1 `namespace/name@version` | Addressing of registry entries; the identity-then-validate substrate | Registry · Runtime | Registration and contract layer (not the hub — RH-7) | Identity-keyed lookup and access; discovery; namespace allowlist enforcement |
| 2 | **Category Identity** | F2 eight-value `RegistryCategory` | Ownership partition of the registry family | Programme · Registry | Canonical contract (`canonical_registry_contract.py` L39–49) | Ownership separation; substrate routing; contract-layer membership |
| 3 | **Provenance Identity** | F3 `canonical_hash`; provenance chains; `provenance_hash`; `hash_provenance_bundle` | Tamper-evident lineage of canonical payloads | Execution · Registry | Contract layer + runtime engines | Audit integrity; governance evaluation; replay verification; in-memory chain hosting (hub, bounded U-C4-1) |
| 4 | **Scena Identity** | F4 `run_id`; F5 `scena_id` + `effective_ir_hash` | Addressing of scena executions and the derivation substrate for execution identity | Execution · Persistence | Scena domain (ADR-0058) | Hub access (`get_scena(run_id)`); provenance-chain lookup; retention adjacency (ADR-0059); execution-identity derivation input |
| 5 | **Execution Identity** | F6 `execution_id = uuid5(scena_id|effective_ir_hash)` | Deterministic identity of an execution — explicitly not wall-clock (GRE-01) | Execution | Runtime engine (`RuntimeAdmissibilityEngine`) | Frozen audit record; replay equivalence; governance evaluation |
| 6 | **Selection Identity** | F7 frozen selection bundle + nine `selected_*` surfaces; F11 `ProviderSelectionRecord` | The frozen record of which candidate won, by which tie-break, through which chain | Execution · Provider | Selection chain (registry > annotation > scena > lexicographic) + admissibility gate | Freeze input and freeze-created artefact; audit; replay re-derivation; retry-profile consumption |
| 7 | **Invocation Identity** | F8 `invocation_hash` / `ChorusProviderInvocationCanonical` (C.17) | Deterministic identity of a provider invocation payload | Provider · Execution | Orchestration (deterministic C.17 re-freeze) | Canonical re-freeze; serialization; retry-profile consumption |
| 8 | **Capability Identity** | F9 `CapabilityIdentity` (capability_id + capability_version + family_id + namespace + source) | Composite identity of a resolved capability — carries capability fields, remains an identity form | Persona | Persona domain (`deterministic.lexical`) | Binding carriage; cognition-domain evidence (boundary: §Cognition Boundary; no-collapse rule above) |
| 9 | **Lineage Identity** | F10 `lineage_digest` (sha256) | Deterministic digest freezing a capability lineage | Persona | Persona domain (`CapabilityLineage.__post_init__`) | Created by freeze; binding carriage; selection-profile metadata |
| 10 | **Dependency Identity** | F12 stage `depends_on` | Identity-keyed references within the execution graph | Execution | Scena validation (`SCENA_STAGE_REFERENCE_UNKNOWN`); not the hub (ECOS-C:4 F5) | Execution routing and stage ordering |

## Identity Participation Model

How the identity categories participate in the evidenced lifecycle (ECOS-C:6:A §4.4–§4.9):

- **Resolution.** Identity enters resolution at lookup, which is identity-keyed (ADR-0098 Lookup = E): entries resolve by committed identity through the identity-then-validate substrate before validation layers engage. Resolution and freeze participate as I/F — identity freezes through resolution into canonical outcome. Execution routing consumes frozen identity (E). Identity resolution, trait resolution, and capability resolution remain three distinct interaction models (ECOS-C:6:A §4.7).
- **Freeze.** Selection Identity, Capability Identity, and Lineage Identity participate in freeze; Execution Identity, Invocation Identity, and the bundle hashes (Provenance/Selection families) are created by freeze. Freeze ownership rests with orchestration, persona, and admissibility surfaces — never the hub (ADR-0096; ECOS-C:4 RH-6; ECOS-C:6:A §4.6). **Amendment A4 (AD-ECOS-C-6-B) — freeze scope:** "Identity Freeze is an architectural pattern rather than a specific runtime implementation. Current implementations provide the evidence base for the pattern but do not exclusively define it."
- **Governance.** Identity is an input to enforcement and validation at eight evidenced surfaces: admissibility nine checks, X.9, lifecycle/federation enforcement, discovery trust gate, evaluator pipeline, replay equivalence as governance-grade validation, provenance-hash integrity, and retention-metadata visibility (ECOS-C:6:A §4.8). Authority remains distributed; no single governance authority over identity is evidenced.
- **Replay.** Identity equality is the replay primitive (AF-6): the harness re-derives identity with all `selected_*` UNSET and validates equivalence — identity that cannot be deterministically re-derived is not replayable identity. Determinism (AF-4) is what makes this possible.
- **Recovery.** Persisted frozen artefacts only: the durable single site (`scena/registry.py` L376–380, bounded U-C4-1) and frozen audit records consumed by restart audits (`runtime/admissibility.py` L1400–1414, L1593–1597). In-memory hub provenance chains and snapshots do not survive (ECOS-C:6:A §4.6; U-C4-1). Recovery depth remains bounded (U-C1B-1).
- **Retirement.** Not evidenced as an identity-form lifecycle stage. ADR-0059 retention policy is lifecycle-adjacent storage policy ("defines retention windows and storage transitions without redefining lifecycle semantics"), not identity retirement; eviction remains bounded (U-C2-2). Recorded as a future concern, not solved here.

## RegistryHub Relationship

Consumed from [ADR-0097](./ADR-0097-registryhub-architectural-role.md) and ECOS-C:4 (RH-4/RH-7/F8); reaffirmed, not altered:

- **RegistryHub is evidenced as:** identity access host (identity-keyed accessors; `get_scena(run_id)`; provenance-chain lookup by `run_id`); identity carrier (entries and identity-bearing metadata transport through hub composition); provenance host (in-memory provenance chains and snapshots, bounded U-C4-1).
- **RegistryHub is not evidenced as:** identity authority (RH-7 — identity authority resides in registration/contract surfaces and domain engines); identity freeze owner (hub snapshots are `datetime.now`-timestamped captures — "a different function, recorded as distinct", ECOS-C:4 F8); and carries no traits→identity verb (ECOS-C:3 100-definition census; identity-keyed `RuntimeRegistry` protocol, `execution/runtime_registry.py` L9–20).
- **Amendment A3 (AD-ECOS-C-6-B) — identity authority boundary:** "Identity Authority and Identity Access are distinct concerns. Identity Authority determines identity. Identity Access consumes identity. RegistryHub is evidenced as an identity access host and carrier. RegistryHub is not evidenced as the identity authority for any ratified identity category."
- No redesign language and no enhancement language appear in this ADR; the classification is restated as architecture.

## Cognition Boundary

The HITL3-M cognition estate remains evidence source, example source, and pattern source. `CapabilityIdentity` and `lineage_digest` are admissible evidence of persona-domain identity behaviour, consumed here as such. The ADR states explicitly:

> **"The existence of identity forms within cognition does not establish cognition as the owner of the architectural identity domain."**

Capability Identity and Lineage Identity are classified with persona-domain authority as evidenced; they are not elevated to programme-wide identity authority, and no migration, ownership transfer, or re-platforming proposal appears in this ADR. The capability-binding vs lineage-freeze distinction inside cognition is one of the load-bearing frames supporting the four-domain separation (ADR-0095; ECOS-C:5 FS-3).

## Consequences

- **Positive:** the ten-category identity model and the six architectural findings are durable, ratifiable architecture; future tranches (ECOS-D dependency semantics, ECOS-E persistence/memory identity, ECOS-F knowledge resolution, ECOS-G flow identity) align against this record instead of re-deriving identity from session history; the success condition is met — the questions a future engineer asks about identity are answerable from this ADR alone.
- **Costs/risks:** none at runtime — this ADR changes no code. A documentation-alignment cost exists where earlier or future records use "identity" loosely for non-identity metadata; conformance runs against the §Identity Categories classification and ADR-0099 vocabulary.
- **Open bounds carried, unchanged:** durable persistence beyond the single evidenced site (U-C4-1); activation/eviction unmeasured (U-C2-2); recovery depth thin (U-C1B-1); lookup-time capability ranking unevidenced (U-C2-1); usage share unknown (U-C1-1). These bound the model's evidenced coverage and remain recorded unknowns — this ADR resolves none of them.

## Future Concerns

Recorded as concerns only — no solution design, no architecture beyond evidenced findings (ECOS-C:6:A §4.11 register; rows restated here as future concerns, not recommendations):

1. **Cross-domain identity correlation surfaces** — per-domain derivations are individually evidenced (`execution_id` from `scena_id|effective_ir_hash`; `lineage_digest` from lineage; `invocation_hash` from payload; `run_id` at scena registration), but no unified correlation surface joining execution, persona, and scena identity domains is evidenced. **Amendment A2 (AD-ECOS-C-6-B) — correlation-surface non-decision:** "This ADR neither requires nor implies the existence of a unified identity correlation surface. Future consideration of such a surface requires separate evidence, authority direction, and architectural review."
2. **Identity retirement lifecycle absence** — Retirement is not evidenced as an identity-form lifecycle stage (§Identity Participation Model); the concern is bounded by U-C2-2 and adjacent to ADR-0059 retention policy.
3. **Identity-model evolution** — additional identity categories or re-classifications, if ever evidenced and directed, enter through a dedicated ratifying ADR under the ADR-0095 no-collapse rule.
4. **Future trait-request → identity-outcome architecture** — the evidenced chain (trait-informed deterministic selection → recorded winner + tie-break → freeze → canonical identity outcome; ECOS-C:6:A §4.7) is classified here; any formalisation beyond that classification is a future authority act. **Amendment A5 (AD-ECOS-C-6-B) — trait→identity boundary:** "This ADR recognises the existence of trait-informed deterministic selection ending in identity outcomes. This ADR does not define a generic Trait→Identity resolution mechanism. No such mechanism is ratified by this decision."

## Alternatives considered

- **A single unified identifier:** rejected — contradicts AF-2/AF-3; the evidence shows a distributed, layered family whose forms compose (scena identity feeds execution identity; selection freezes into invocation identity); collapsing them would erase evidenced per-stage ownership (ECOS-C:4 RH-6).
- **Naming RegistryHub the identity authority:** rejected — contradicts RH-7 and the census negative (no traits→identity verb); authority is evidenced in contracts, domain engines, and freeze domains.
- **Deferring formalisation until correlation surfaces exist:** rejected — the ECOS-C:6:A success condition and the directive's success condition both require identity questions answerable from ratified architecture; deferral would force future engineers back into history records.

## References

- ECOS-C:6:A — `ECOS-C-6-A-IDENTITY-MODEL-EVIDENCE-COLLECTION-ARCHITECTURAL-FRAMING.md` (primary evidence source; §4 deliverables D1–D7)
- AD-ECOS-C-6-B — Authority Disposition (2026-10-21): **RATIFIED WITH AMENDMENTS**; amendments A1–A5 incorporated in this revision; recorded in `ECOS-C-6-B-ARCHITECTURAL-IDENTITY-MODEL-ADR.md` §Authority Disposition (session log §8)
- ECOS-C:3 — Trait Resolution & Identity Freeze Assessment · ECOS-C:4 — RegistryHub Role & O3 Responsibility Determination · ECOS-C:5 — O3 Posture Assessment (ACCEPTED per AD-ECOS-C-5)
- [ADR-0095 Semantic Resolution Domains](./ADR-0095-semantic-resolution-domains.md) · [ADR-0096 Deterministic Selection & Identity Freeze](./ADR-0096-deterministic-selection-identity-freeze.md) · [ADR-0097 RegistryHub Architectural Role](./ADR-0097-registryhub-architectural-role.md) · [ADR-0098 Semantic Resolution Participation Model](./ADR-0098-semantic-resolution-participation-model.md) · [ADR-0099 Common Resolution Vocabulary](./ADR-0099-common-resolution-vocabulary.md)
- [ADR-0058 Scena Lifecycle Contract](./0058-scena-lifecycle-contract.md) · [ADR-0059 Scena Retention Policy Specification](./0059-scena-retention-policy-specification.md)
- [Identity Freeze Lifecycle](../design/resolution/identity-freeze-lifecycle.md) · [Trait/Capability Domain Model](../design/resolution/trait-capability-domain-model.md)

---

**Filed:** ECOS-C:6:B (ECOS-C — Registry Unification & Semantic Resolution), 2026-10-21. Status Ratified — AD-ECOS-C-6-B (RATIFIED WITH AMENDMENTS; amendments A1–A5 incorporated). Added to the ECOS-C architectural baseline per the disposition closure guidance; ADR-0095–0099 remain Proposed pending separate authority acts.