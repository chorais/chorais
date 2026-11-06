# ECOS-E:7 — Memory Provider Engine Assessment Report

Work Unit: ECOS-E:7
Tranche: ECOS-E — Provider Expansion: Cognition & Memory
Streams: B + C
Classification: Assessment / Consumption / Baseline Validation
Authority: figurativelycthulhu (commission; disposition reserved)
Date: 2026-11-05
Status: EXECUTED — recommended for reconciliation and closure
Implementation Authority Exercised: NONE
Architecture Authority Exercised: NONE

---

## §1 Executive Summary

**Primary question:**

> Can the accepted platform consume Memory Provider Object Model v1
> without architectural modification?

**Answer: YES** — with recorded consumption-vocabulary pressures, and
not recorded architecture failures.

Every Memory Provider Object Model v1 declaration slot has a
consumption home in the accepted baseline:

- The provider is a first-class **registry category** (`RegistryCategory.MEMORY`,
  `chorais/registry_entry_boundary_adapter.py:15-23`).
- Capabilities, **traits with arbitrary attribute properties**, and
  declaration hydration all exist as first-class machinery
  (`chorais/execution/capability_contract.py:140-190`).
- Environment observations are generic over any measurable surface
  (`chorais/execution/resource_contract.py`).
- Execution-level deterministic replay exists as first-class platform
  machinery (`RuntimeReplayEngine`, `chorais/execution/replay_engine.py:1-7, 456-466`).

No assessed slot required new engine layers, new registry-object
classes, new identity machinery, or new architecture decisions.

**Sufficiency summary:**

| Classification | Count | Areas |
|---|---|---|
| BASELINE SUFFICIENT | 2 | MA-M7 Replay & Recovery; MA-M8 Embedding Participation |
| BASELINE SUFFICIENT WITH GUIDANCE | 6 | MA-M1 Identity; MA-M2 Storage Targets; MA-M3 Spaces; MA-M4 Persistence; MA-M6 Mutation & Lifecycle; MA-M9 Composition |
| BASELINE PRESSURE | 1 | MA-M5 Retrieval Fidelity (designated AE-7 consumer) |
| BASELINE DEFICIENCY | 0 | — |
| ARCHITECTURAL CONCERN | 0 | — |

**Shared AI-track pressures reconfirmed on the Memory side:** the
consumption gaps observed during ECOS-E:6 (condition evaluation PR-1,
nested-declaration consumption PR-2) apply identically to memory
declarations. They are declaration-consumption gaps, not architecture
failures.

**FC-002 (Abyss / Memory boundary)** is answered at assessment level:
the evidence supports **BESIDE** — Abyss is a distinct, versioned,
deterministic object-store/artifact system for large binary outputs,
not a Memory Provider under Object Model v1. Final disposition remains
an authority act (§8).

---

## §2 Commission and Consumed Inputs

Commissioned under ECOS-E (session log §27). Classification:
Assessment / Consumption / Baseline Validation. Implementation
authority: NONE. Architecture authority: NONE.

Mandatory inputs consumed:

| Input | File |
|---|---|
| ECOS-E:4 Memory Provider Classification Report | `ECOS-E-4-MEMORY-PROVIDER-CLASSIFICATION-REPORT.md` |
| ECOS-E:4 Evidence Packs | `ECOS-E-4-EVIDENCE-A.md`, `ECOS-E-4-EVIDENCE-B.md` |
| Memory Provider Object Model v1 | `ECOS-E-5-MEMORY-PROVIDER-OBJECT-MODEL-V1.md` |
| ECOS-E:5 Authority Closure Statement | `ECOS-E-5-AUTHORITY-CLOSURE-STATEMENT.md` |
| ECOS-E:6 Reference AI Provider Validation Report | `ECOS-E-6-REFERENCE-AI-PROVIDER-VALIDATION-REPORT.md` |
| FC-001 Matrix | ECOS-E:6 report §6.2 |
| Contract Evolution Delta Ledger | `contract-evolution-delta-ledger.md` §4.3, §5 |
| ECOS-I Concern Records | `ECOS-I-CR-002-embedding-boundary.md` (+ CR-001/003/004/005 state) |
| ECOS-E-FC-002 directive | `ECOS-E-FC-002-abyss-memory-boundary-assessment.md` |
| Accepted baseline (read-only) | ADR-0093, ADR-0101, ADR-0102, ADR-0103, ADR-0104 |

Platform evidence was gathered by direct read-only reconnaissance of
the codebase; every load-bearing citation in this report was verified
personally against the named file and lines.

---

## §3 Assessment Method

The ECOS-E:3 method is applied unchanged. For each Memory Provider
Object Model v1 slot:

- **Can the accepted platform discover it?** — is there a surface that
  reads the declaration at admission/discovery time?
- **Represent it?** — does a first-class construct carry it?
- **Consume it?** — does any engine path act on it?
- **Reason over it?** — can matching/selection/governance use it?
- **Observe it?** — can ADR-0103 observations carry its runtime truth?

For each slot the outcome is classified:

> BASELINE SUFFICIENT · BASELINE SUFFICIENT WITH GUIDANCE ·
> BASELINE PRESSURE · BASELINE DEFICIENCY · ARCHITECTURAL CONCERN

Burden discipline (R1): assess, record, design nothing. Where strain
is observed it is recorded as consumption pressure, never repaired.

---

## §4 Mapping Analysis

### MA-M1 Identity Consumption — BASELINE SUFFICIENT WITH GUIDANCE

**Assessment targets:** ADR-0101 registry identity; the four-level
identity ladder (Provider → Store → Space → Content; E:4 Evidence B
§10; AE-6).

**Platform evidence:**

- Memory is a first-class registry category:
  `RegistryCategory.MEMORY` (`chorais/registry_entry_boundary_adapter.py:15-23`).
  `MemoryRegistry` exists as a category registry
  (`chorais/memory/registry.py:41-49`) with required
  `security_contract` / `provenance_contract` metadata domains
  (`:46-49`).
- Registry entries carry versioned identity
  (`RegistryEntry`: id, category, namespace, `SemanticVersion`,
  `registry_entry_boundary_adapter.py:53-83`) with the namespace-family
  invariant `(stdlib, plugins, workspace, scena)` (`:67-68`).
- Composed addressing renders plugin-originated registry objects as
  `namespace.plugin-name.registration-name@version`
  (`chorais/execution/plugin_identity_contract.py:151-160`) — a
  plugin's registrations become independently addressable registry
  objects without new identity machinery.

**Assessment:** the ladder resolves exactly as the object model
intended (OM v1 §4.1): **Provider = registry identity** (the
`MEMORY`-category registry object); **Store and Space = provider-owned
declarations**, addressed provider-/target-relative — the platform has
no independent store or space identity machinery, and none is needed;
**Content = observation subject** per ADR-0103 §5.4. Invocation targets
(provider, target, space) tuples; governance targets the provider.

**Guidance recorded:** store/space identity must remain
declaration-addressing. If a future need to independently register
spaces as registry objects emerges, that is new identity machinery and
requires an authority act. Nothing in the observed landscape demands
it (E:4 Evidence B §10: every level is independently *addressable and
declared*, not independently *registered*).

**AE-6 outcome:** memory-space identity was correctly absorbed by the
object model. See §9.1.

### MA-M2 Storage Target Consumption — BASELINE SUFFICIENT WITH GUIDANCE

**Question:** can engine structures consume SQLite / Redis / S3 /
Qdrant / PostgreSQL / composite storage as declaration content — and
what *is* a Storage Target: identity, capability, trait, metadata?

**Platform evidence:**

- `MemoryCapabilities` carries boolean capability flags plus a free
  `metadata` mapping (`supports_embedding`, `supports_persistence`,
  `supports_retrieval`, `metadata: dict`,
  `chorais/memory/registry.py:24-30`).
- `MemoryRegistry` already kinds its registrations —
  `register_ephemeral_backend` / `register_durable_backend` /
  `register_vector_backend` stamp `metadata["backend_kind"]`
  (`chorais/memory/registry.py:76-137`, `_with_backend_kind`
  `:210-226`), and `select_backend(name, backend_kind)` kind-checks
  (`:198-208`).
- The ADR-0102 declaration carrier on plugin manifests is deliberately
  opaque (`PluginManifest.declarations: Mapping`,
  `chorais/execution/plugin_manifest_contract.py:72-89`, "reserved for
  future ADRs"), and unknown registration categories pass through
  rather than reject (`:52-61`).

**Assessment:** a Storage Target behaves as **provider-owned
declaration metadata** — not identity (MA-M1), not a capability, and
only partially a trait (its *persistence character* is trait content
per MA-M4). The existing `backend_kind` stamping demonstrates the
platform already consumes store-class distinctions as declaration
metadata. SQLite / Redis / S3 / Qdrant / PostgreSQL characteristics
(persistence class, loss bounds, recovery model) are declarable as
trait properties and target metadata without architecture change.

**Guidance recorded:** the free-form `metadata` maps are unstructured
today; a memory provider declaring multiple targets (mem0's two-target
shape) consumes as declaration content with the same
nested-declaration caveat as PR-2 — matching/selection does not
currently reason over nested declarations.

### MA-M3 Space Consumption — BASELINE SUFFICIENT WITH GUIDANCE

**Question:** can the engine consume namespaces / collections /
partitions / buckets / user scopes as the object model's Spaces?

**Platform evidence:**

- Namespaces are the dominant existing space concept: backend JSON
  CRUD is keyed by `(namespace, key)` with `PRIMARY KEY(namespace,
  key)` (`chorais/memory/backends/sqlite_memory.py:175-182`); FAISS
  namespaces with per-namespace state
  (`chorais/memory/backends/faiss_vector_memory.py:35-88`); persona
  namespace composition `build_persona_namespace(persona_id, scope)`
  (`chorais/memory/adapter.py:121-125`).
- Persona runtime contexts bind memory scopes with fail-closed
  validation: `_bind_memory_scopes` raises on unknown scope and failed
  binding (`chorais/runtime/context.py:900-916`); memory scopes are a
  construction invariant (`context.py:1017-1025`) with governance
  projection of `memory_scope_permissions` (`context.py:963`).
- Cognition-stack visibility enum `MemoryVisibility`
  (PUBLIC/PERSONA_PRIVATE/CRITICAL_ONLY,
  `chorais/cognition/memory/memory_item_schema.py:46-50`) is enforced
  by a visibility enforcer
  (`chorais/cognition/memory/memory_visibility_enforcer.py:39-73`).
- **NOT FOUND:** first-class `Space`, `tenant`/`tenancy`, `collection`,
  or `bucket` objects in active code.

**Assessment:** the space level is *consumable as declaration content*
(OM v1 §4.3: space-kind, visibility, tenancy-posture, lifecycle-policy
— all descriptive declaration fields), and the platform already binds
consumer-side scopes at runtime (`memory_scopes` bindings). The
three-scope separation holds: provider scope = declaration content;
consumer scope = existing shared-understanding consumer-side scope
traits and runtime bindings; governance scope = Identity & Origin
metadata (trust reserved, CR-005 posture).

**Guidance recorded:** no platform artefact names the provider-side
space (confirming E:4 B §10 obs. 2). Spaces as declarations need no
machinery; the lifecycle-policy home (S3-style rule-driven space-level
expiration vs item-level TTL) is declaration content per OM v1 §4.3/§4.4.

### MA-M4 Persistence Consumption — BASELINE SUFFICIENT WITH GUIDANCE

**Consumes:** M-D1 (loss-bound durability vocabulary), CED-13.

**Platform evidence:**

- The persistence signal in the runtime registry today is the boolean
  `supports_persistence` (`chorais/memory/registry.py:28`) — coarse,
  as M-D1 observed.
- The ADR-0102 **Trait construct is attribute-bearing by design**:
  `Trait(name, properties: Mapping[str, Any])`
  (`chorais/execution/capability_contract.py:154-166`), descriptive
  only, with property-test narrowing in matching (`TraitFilter`,
  `chorais/execution/capability_matching.py:74-77, 170`). OM v1's
  persistence trait (class / loss-bound / recovery-model /
  replay-posture / conditions / state, OM §4.5) fits this construct
  without modification.
- The controlled capability vocabulary already contains
  `memory-persistence`, `vector-storage`, `multi-turn-memory`
  (`chorais/execution/capability_contract.py:89-97`).
- ADR-0103 observations are generic over any measurable surface
  (`Observation`, `ObservationState` OBSERVED/UNKNOWN/UNAVAILABLE,
  `chorais/execution/resource_contract.py:160-245`) — runtime
  durability truth (does the fsync policy actually hold?) has an
  observation home, with `unknown` as a first-class honesty state.

**Assessment:** persistence consumes as **trait + conditions +
observations**, exactly the OM v1 position. Loss bounds are trait
attributes; class variability (Redis ephemeral→durable by
configuration) is condition content; the boolean
`supports_persistence` remains sufficient for today's first-party
backends and is *not falsified* by richer declarations.

**Guidance recorded:** CED-13's standardisation deferral stands —
which quantified loss-bound strings become normative vocabulary is
validation-stage work (E:8), not this assessment.

### MA-M5 Retrieval Fidelity Consumption — BASELINE PRESSURE

*(Highest-priority assessment area. Designated AE-7 consumer.
Consumes: AE-7, M-D5, CED-15.)*

**Platform evidence:**

- The runtime retrieval abstraction is deterministic by construction:
  `MemoryBackend.retrieve(query, top_k, filters)` returns candidates;
  `score(query_embedding, entries)` returns scored entries
  (`chorais/memory/backend.py:96-156`); all three first-party backends
  implement brute-force deterministic cosine with deterministic
  tie-breaking (`chorais/memory/backends/in_memory.py:51-61`,
  `sqlite_memory.py:58-64`, `faiss_vector_memory.py:58-64, 151-158`).
- Fidelity is expressed only as the boolean
  `capabilities()["supports_vector_search"]`
  (`in_memory.py:76-82` = False; `faiss_vector_memory.py:74-81` =
  True; `sqlite_memory.py:100-107` = False). There is **no
  exact/approximate distinction, no index-state notion, no
  fidelity-condition vocabulary** anywhere in the runtime path.
- The ADR-0102 machinery has **no condition concept at all** — grep
  for "condition" across `capability_contract.py` /
  `capability_matching.py` returns nothing; the only condition
  vocabulary in the provider path is fallback error-type conditions
  (`chorais/execution/provider/retry_fallback_runtime.py:155-170`) —
  the PR-1 finding, reconfirmed.
- Platform replay is a first-class **execution-level** determinism
  mechanism: `RuntimeReplayEngine` — "Authoritative deterministic
  replay engine (X.8.13.3)" with deterministic envelope
  reconstruction and continuity matrices
  (`chorais/execution/replay_engine.py:1-7, 456-485, 160-170`);
  plugin-identity replay freeze (`plugin_identity_contract.py:28-32`).
  Replay determinism binds *execution*, not the memory data plane.

**Assessment against the specific question** — *can platform
determinism and replay requirements truthfully host fidelity-bearing
retrieval systems?*

1. **Declaration side: yes.** OM v1's `kind: fidelity` conditions
   (reachability vs fidelity; scope incl. `state`; OM §4.4) are
   declaration content within ADR-0101 §5.3, carriable on the manifest
   declarations carrier like any other declaration. The declaration is
   representable and discoverable.
2. **Runtime side: strain observed.** No surface consumes conditions
   (PR-1), selection is declaration-blind (PR-2, live-validated in
   E:6), and no fidelity vocabulary exists at runtime. A provider
   declaring `retrieve-approximate` with index-state fidelity
   conditions would be *admitted and selected identically to one
   declaring exact retrieval* — the declaration is inert, exactly as
   model-profile declarations were demonstrated inert in E:6.
3. **Determinism tension: real but bounded.** The platform's
   determinism requirement binds execution replay (X.8.13.3), which
   the OM v1 model does not disturb. A fidelity-bearing provider is
   deterministic *per fixed configuration state* — the same posture
   the OM v1 fidelity condition declares. The strain is that the
   runtime has no vocabulary to (a) distinguish
   `retrieve-exact`/`retrieve-approximate` candidates during matching
   or (b) record that result composition varies with index state.
   Whether the runtime *protocol* needs that vocabulary — versus
   providers declaring it and consumers reading it — is precisely the
   unresolved AE-7 question.

**Classification: BASELINE PRESSURE** — architecture works
(declarations carryable; execution determinism preserved; first-party
backends unaffected), but strain is observed wherever fidelity-bearing
declarations meet matching/selection.

**AE-7 assessment outcome (§9.2):** the declaration-content position
was validated; the runtime-vocabulary question remains OPEN, and the
escalation-candidate status is retained for authority with materially
strengthened evidence. No ECOS-I concern record is self-created.

### MA-M6 Mutation & Lifecycle Consumption — BASELINE SUFFICIENT WITH GUIDANCE

**Consumes:** M-D3 (TTL clearing/transfer, DEL synthesis, policy
expiration, versioned overwrite), CED-16.

**Platform evidence:**

- TTL exists in the platform only in the cognition parallel stack:
  `MemoryItem.ttl_seconds: Optional[int]` with an `is_expired`
  predicate (`chorais/cognition/memory/memory_item_schema.py:79-83,
  135-143`) — declared, with no expiry engine consuming it; the memory
  backends implement no TTL/expiry at all (first-party gap, E:4 A §1.6).
- Trait properties (MA-M4 evidence) carry OM v1's semantics
  attributes (ttl-interaction, ttl-transfer, expiry-propagation,
  overwrite-semantics, ordering, atomicity — OM §4.4) as declaration
  content; Space lifecycle-policy carries S3-style rule-driven
  expiration (OM §4.3).
- ADR-0103 observations can carry the runtime truth of expiry
  behaviour (Redis `del`-synthesis vs `expired` events are observable
  surfaces).

**Assessment:** mutation/lifecycle semantics consume as **capability
semantics attributes + space lifecycle-policy declarations +
observations** — the OM v1 position — with no architecture change.
The unenforced cognition-stack `ttl_seconds` is recorded as evidence
of the same declaration-consumption pattern (a declared fact no engine
consumes), not as an architecture failure.

### MA-M7 Replay & Recovery Consumption — BASELINE SUFFICIENT

**Consumes:** Redis AOF, SQLite ACID, PostgreSQL WAL/PITR, Qdrant WAL
restore evidence (E:4 A §2, A §3, B §5, B §7).

**Assessment — replay ownership classification (assessment purposes
only, per commission):**

| Aspect | Home | Evidence |
|---|---|---|
| Execution determinism / replay continuity | **Platform concept** (X.8.13.3 `RuntimeReplayEngine`, identity freeze) | `replay_engine.py:1-7, 456-466`; `plugin_identity_contract.py:28-32` |
| Recovery model, replay-posture, version-ordered dedup | **Provider concept** (declared trait attributes; OM §4.5) | OM §4.5; declaration carrier |
| Persistence configuration (fsync, WAL mode, AOF setting) | **Deployment concept** (trait/target conditions) | OM §4.5 DQ-MO-6 split |
| Runtime durability truth (is the guarantee holding?) | **Environment observation** (ADR-0103) | `resource_contract.py:160-245` |

This four-way split is the OM v1 §4.5 position and it maps onto
existing platform constructs without modification. Platform replay
does not require memory-data-plane WAL machinery: first-party backends
are deterministic by construction (MA-M5), and provider-declared
recovery models (wal-replay, log-replay, acid-journal) are
descriptive declaration content consumed by selection/governance
readers, not by the replay engine.

**No pressure recorded.** The convergence observed in E:4 (four
independent systems implementing replay-as-recovery) is faithfully
describable in the accepted baseline.

### MA-M8 Embedding Participation Consumption — BASELINE SUFFICIENT

**Consumes:** CR-002, Embedding Participation slot, postures A/B/C.

**Platform evidence:**

- The platform's current placement is **Posture A** — `embed()` is a
  method on the `MemoryBackend` protocol itself
  (`chorais/memory/backend.py:92`); the FAISS backend accepts an
  injectable `embedding_fn` (**Posture B**,
  `chorais/memory/backends/faiss_vector_memory.py:18`).
- `supports_embedding` is a declared capability flag
  (`chorais/memory/registry.py:27`; backends' `capabilities()` dicts).
- OM v1 §4.6 records the platform's Posture-A placement as *recorded,
  not decided*; changing it is a cross-family decision reserved to
  CR-002.

**Assessment:** the Embedding Participation slot consumes as **pure
declaration content** — posture, embedder-ref, metric,
dimensionality, determinism posture — needing no engine machinery.
Consumption does not touch ownership. Posture C (external embedder,
e.g. an AI provider) composes via the OM v1 Composition slot (MA-M9),
not via engine support.

**CR-002 disposition: unchanged — ROUTED / Remain Open.** The
concern's status (`OPEN`, `ROUTED TO ECOS-I`) is untouched by this
assessment. Resolution leakage (R4) did not occur.

### MA-M9 Composition Consumption — BASELINE SUFFICIENT WITH GUIDANCE

**Consumes:** mem0 composition evidence, Composition slot,
Implementation Multiplicity.

**Platform evidence:**

- A manifest may register multiple registry objects under one plugin
  identity (`MANIFEST_REGISTRATION_CATEGORIES` incl. `memory`,
  `plugin_manifest_contract.py:54-61`; atomic admission
  `plugin_admission.py:30-35`); composed addressing makes each
  registration independently addressable
  (`plugin_identity_contract.py:151-160`).
- **NOT FOUND:** any provider-composed-of-providers machinery
  (`Composite*`, composer, composed_of — zero hits in active code).

**Assessment:** OM v1 declares *what a provider is composed of*
(component provider references with roles and target/space bindings —
OM §4.7); it deliberately does not declare how composition executes.
The declaration consumes through the existing manifest/registration
carrier: a composite memory provider is one registry identity whose
declarations reference component registry objects. Execution of
composition (instantiating the components, wiring embedder → vector
store → history store) is implementation-stage work for ECOS-E:8 or
later, not a consumption requirement of this assessment.

**Guidance recorded:** component references are provider references
into the registry; resolution of those references at admission time is
unnamed today and is recorded as declaration-consumption surface, not
architecture gap.

---

## §5 Assessment Matrix (mandatory)

| Slot | EBA-P/Platform Owns? | Platform Consumes? | Platform Ignores? | Pressure Exists? |
|---|---|---|---|---|
| Identity & Origin | YES — registry identity (MEMORY category, ADR-0101 §7) | YES — admission/hydration | — | None |
| Storage Targets | NO (provider-owned declaration) | YES — metadata/kind stamping | Runtime kind-check only | None (nested-declaration caveat, PR-2-shaped) |
| Spaces | NO (provider-owned declaration) | PARTIAL — namespace/binding machinery; no named space object | Consumer-side scope binding exists | None post-AE-6 absorption |
| Capabilities & Conditions | YES — capability machinery (ADR-0102) | Declarations YES; **conditions NO** | Conditions, fidelity vocabulary | **YES — PR-1 shared; MA-M5** |
| Traits | YES — attribute-bearing Trait construct | YES — hydration + narrowing | — | None |
| Model Profiles (AI OM) | N/A on Memory track | — | — | PR-2 carried from AI track |
| Embedding Participation | NO (declaration slot) | YES — as declaration | Ownership (by design, CR-002) | None |
| Composition | NO (declaration slot) | YES — via manifest registrations | Composition execution (out of scope) | None |
| Constraints | YES — governance metadata domains (`security_contract`, `provenance_contract` required) | YES — at registration | Trust semantics (reserved, CR-005) | None |
| Environment Observations | YES — ADR-0103 machinery, generic | YES — generic surfaces | Memory-specific producers (none exist) | None (honesty: no memory observation producers today) |

---

## §6 Engine Sufficiency Assessment

| Area | Classification |
|---|---|
| MA-M1 Identity & Origin | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-M2 Storage Target Consumption | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-M3 Space Consumption | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-M4 Persistence Consumption | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-M5 Retrieval Fidelity Consumption | **BASELINE PRESSURE** |
| MA-M6 Mutation & Lifecycle Consumption | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-M7 Replay & Recovery Consumption | BASELINE SUFFICIENT |
| MA-M8 Embedding Participation Consumption | BASELINE SUFFICIENT |
| MA-M9 Composition Consumption | BASELINE SUFFICIENT WITH GUIDANCE |

**Totals:** SUFFICIENT 2 · SUFFICIENT WITH GUIDANCE 6 · PRESSURE 1 ·
DEFICIENCY 0 · ARCHITECTURAL CONCERN 0.

**Primary determination:** the accepted platform can discover,
represent, admit, and observe Memory Provider Object Model v1 without
architectural modification. What it cannot yet do — evaluate
conditions, reason over nested declarations during selection, or
distinguish retrieval fidelity at runtime — is the same
declaration-consumption pressure family recorded by ECOS-E:3 and
live-validated by ECOS-E:6 (PR-1, PR-2, PR-3). No new pressure class
was discovered on the Memory side; the Memory track *reconfirms* the
AI track's finding that the baseline's gap pattern is declaration
consumption, not architecture.

---

## §7 FC-001 Inheritance Review — C2 / C6 Transferability

**Mandatory inherited input:** FC-001 Appendix A matrix (ECOS-E:6
report §6.2). C2 (Manifest Schema + External Values) and C6 (Hybrid)
are SUPPORTED WITH PRESSURE for AI providers; E8 (Memory Reusability)
scored PASS for both with the rationale: *"the requirements-declared /
values-supplied / admission-validated shape transfers directly to
memory providers (Redis endpoint, Qdrant URL, SQLite path)"*.

**Assessment — transferability validated with evidence:**

| Memory family | C2/C6 fit | Evidence |
|---|---|---|
| SQLite | PASS — path/URI as supplied value; requirements declared | `MemoryCapabilities.metadata`; `register_durable_backend` kind |
| Redis | PASS — endpoint + persistence configuration as supplied values; AOF/fsync as declared requirements (trait conditions) | E:4 A §2 persistence modes |
| PostgreSQL | PASS — DSN + WAL configuration; embedding posture C declared | E:4 B §5 |
| Qdrant | PASS — URL + collection (Space) declaration; WAL restore declared | E:4 B §7 |
| S3-class | PASS — bucket/region/prefix as supplied values; versioning/lifecycle declared at Space level | E:4 B §6 |
| mem0 | PARTIAL — composition adds embedder/key configuration; same C2/C6 shape, more supplied values | E:4 B §8 |

**Inherited pressure trio applies unchanged to memory:** (a) no
schema-validation mechanism for the declare→supply→**validate** hop —
the same missing hop that admission owns in the E:6 ownership finding
(provider owns requirements / deployment owns values / admission owns
validation / runtime owns execution); (b) no platform secret channel —
memory families raise this identically (Redis AUTH, S3 keys, mem0
per-user API keys); trust remains reserved (ECOS-H / CR-005 posture);
(c) scena providers block parsed-but-unconsumed.

**Conclusion:** C2/C6 are transferable to the memory-provider family
without modification. No new configuration workstream is authorised;
FC-001 remains answered; configuration-decision standardisation
remains reserved to authority.

---

## §8 FC-002 — Abyss / Memory Boundary Assessment (mandatory workstream)

**Consumes:** `ECOS-E-FC-002-abyss-memory-boundary-assessment.md`.
Explicit non-decisions honoured: no Abyss architecture, no memory
architecture changes, no new provider families, no ADR modifications,
no concern resolution. Disposition change: none authorised.

### §8.1 What Abyss is (evidence)

Abyss is **implemented and documented**:

- **Authoritative definition (most detailed prose):**
  *"Abyss is Chorais's distributed, versioned storage system. It
  stores objects (files, envelopes, artifacts) under namespaces, with
  versioning and canonical references."*
  (`chorais/docs/guides/abyss-storage.md:20`; concepts at `:24-28`.)
- **System-semantics definition:** "Abyss — Object Store for
  Large/Unstructured/Binary Outputs" with deterministic storage,
  integrity verification, lazy-loadable `AbyssRef` references,
  governance/encryption hooks, provenance
  (`chorais/natos/abyss.py:1-19`).
- **Implemented substrate:** filesystem (`FileAbyss`,
  `chorais/natos/abyss_file.py`; `AbyssFileStore`,
  `chorais/natos/abyss_backend_file.py`) and in-memory test store
  (`abyss_store.py`: "Production implementations would use distributed
  storage (S3, etc.)"). Cloud substrate: planned, never built
  (Batch-F audit roadmap item). Mesh resolution (`VirtualAbyss`,
  `natos/virtual_abyss.py`) implemented at Phase 5B.
- **As-built caveat (recorded, not assessed):** Batch M verdict —
  "Abyss today = reference grammar + CLI tooling + governance
  scanning; deep storage/routing test-only." Observed this session:
  `chorais/cli/main.py:1543-1554` lazily imports
  `chorais.cli.abyss_client` — a module that does not exist in the
  repo (the `chorais abyss` CLI path would raise `ModuleNotFoundError`).
  No Abyss ADR exists (`docs/adr/`: zero matches).

### §8.2 DQ-A1 — What problem does Abyss solve?

**Artifact preservation and deterministic reference, not memory
recall.** Abyss solves: storage of large/unstructured/binary execution
outputs (files, envelopes, artifacts, traces, audit logs) with
content-hash-deterministic IDs, versioning, integrity verification,
and governance metadata; lazy hydration into the NatosEnvelope stack;
replay-safe reference rewriting (`execution/versioning.py` rewrites
abyss refs for version-aware replay). Compare Memory Providers:
persistence and *retrieval of interaction state* (entries/points under
query/similarity). The problems overlap on persistence only.

### §8.3 DQ-A2 — Semantic scale of content

**Different scale.** Abyss content unit = `AbyssObject` — byte-level,
immutable, versioned objects (multi-MB binaries, dumps, diagrams)
addressed by canonical `AbyssRef` URI
(`abyss://namespace/folder/type/name@vN`). Memory content unit =
fine-grained entries/points/rows/keys (E:4 B §10 L4: "key / point /
row / entry id / version") subject to query and scoring. Abyss
operates one-to-two orders of magnitude coarser. Kinship signal:
`AbyssObjectKind` includes `EMBEDDING` and `MEMORY_SNAPSHOT`
(`chorais/natos/abyss.py:36-49`) — Abyss can *hold* memory-family
artifacts as opaque objects, but attaches no retrieval or similarity
semantics to them.

### §8.4 DQ-A3 — Overlap

| Concern | Memory Provider family | Abyss | Overlap? |
|---|---|---|---|
| Persistence | Declared trait spectrum (ephemeral→durable) | Always persistent, versioned, content-hashed | Substrate-level |
| Storage | Diverse (SQLite/Redis/S3/Qdrant/PG) | Filesystem (implemented); S3/GCS planned-only | Substrate-level (S3-class shared *candidate* substrate) |
| Retrieval | Query / similarity / traversal (capability-bearing, fidelity-conditioned) | Address-based resolution only (`AbyssRef` → object); no query, no similarity | **None** — the defining difference |
| Replay | Provider-declared recovery models (WAL/AOF/ACID) | Deeply integrated with execution replay (ref rewriting, deterministic IDs) | Adjacent — both subordinate to platform replay determinism |
| Audit | Provider-observed (INFO, key events) | First-class (integrity scans, governance metadata, drift classes) | Operational only |
| Embedding | Retrieval substrate; postures A/B/C (CR-002) | Object *kind* only (`EMBEDDING`); no vector index, no similarity | None functionally |

### §8.5 DQ-A4 — Relationship

Evidence supports: **disjoint systems with a documented-but-unwired
overflow relationship.**

- **Current code: zero coupling.** The entire `chorais/memory/`
  package contains no Abyss references. The Batch-F-era pattern
  ("small payloads inline, large → Abyss", API memory routes >10MB
  payloads to Abyss) is documented in HITL Batch-F audit records but
  is absent from the current memory estate.
- **Neither consumes the other** in the accepted baseline. The
  compositional pattern *memory provider with Abyss-backed large
  content* is expressible under OM v1 (Composition slot / Storage
  Target declarations) but is not implemented and is not claimed here.
- Abyss is **not** a Memory Provider under OM v1: it lacks retrieval
  capabilities, fidelity semantics, and space-level scope carriers as
  defined by the object model; its identity ladder would be
  namespace/folder/object@version — an object-addressing ladder, not a
  memory ladder.

### §8.6 DQ-A5 — Nature of the overlap

**Substrate and operational, not semantic or architectural.** Both
systems are persistent stores that could share object-storage
substrates (S3-class), both subordinate to platform replay
determinism, both carry governance metadata. The semantics differ:
memory = query-conditioned recall with fidelity characteristics;
Abyss = canonical reference resolution with integrity guarantees.

### §8.7 Boundary determination (assessment level)

**The evidence supports: BESIDE.** Abyss is a distinct
object-storage/artifact system — best described as a
knowledge/content-family concern (consistent with the programme map,
which routes "Abyss providers (large-file storage)" to ECOS-F,
`programme-map.md:46`) that sits beside — not inside, above, or
beneath — the Memory Provider family, with a *potential* future
consumer relationship (memory overflow/large-content backing)
expressible through the OM v1 Composition/Storage-Target slots but
neither implemented nor required by evidence.

**Recorded, not resolved:** the programme carries a routing tension —
ECOS-B routed P-6 versioning/persistence material to ECOS-E citing
Abyss-adjacent semantics, while the programme map routes Abyss
providers to ECOS-F. This assessment records the tension; resolving it
is an authority act. FC-002 closure condition ("explain whether Abyss
belongs inside / above / beside / or outside the Memory Provider
family, with evidence rather than assumption") is **answered at
assessment level: BESIDE (a distinct object-store family, closest
affinity ECOS-F Knowledge & Content)** — final disposition reserved to
authority.

---

## §9 Pressure Review

### §9.1 AE-6 — Memory-Space Identity (Retirement Candidate Validation)

**Commissioned determination required:** was memory-space identity
correctly absorbed by the object model?

**Assessment: YES.** The ECOS-E:5 resolution (Provider = registry
identity; Store and Space = provider-owned declarations; Content =
observation subject; "no new identity machinery is authorised") maps
onto the platform exactly:

- Provider-side: `RegistryCategory.MEMORY` + `MemoryRegistry` + ADR-0101
  identity machinery already exist; no change needed.
- Declaration-side: store/space declarations consume through the
  opaque declarations carrier and `metadata` mappings; the platform's
  absence of named space objects (MA-M3 NOT FOUND evidence) is
  *consistent* with the model, not contradicted by it.
- The platform's existing namespace/persona-scope/memory-scope
  machinery covers the consumer-side scope binding that OM v1
  deliberately left to consumer-side scope traits.

**Disposition: RESOLVED WITHIN BASELINE — Retirement Candidate
confirmed by assessment.** Final retirement remains an authority act.

### §9.2 AE-7 — Retrieval Fidelity Conditions (Assessment Required)

**Commissioned determination required:** strongest Memory-track
escalation candidate; assessment outcome required.

**Assessment outcome: BASELINE PRESSURE** (MA-M5, §4).

- The declaration-content position of ECOS-E:5 was **validated**:
  fidelity conditions are carriable, discoverable declaration content.
- The runtime-vocabulary question was **not resolved — it was
  sharpened**: the platform has no condition-evaluation machinery
  (PR-1 reconfirmed), selection is declaration-blind (PR-2,
  live-validated in E:6), and no fidelity vocabulary exists at
  runtime; a fidelity-bearing declaration would be inert. Platform
  execution replay determinism (X.8.13.3) is unaffected and does not
  conflict with per-configuration-state fidelity — the tension is
  vocabulary-shaped, not architecture-shaped.
- Evidence is materially stronger than at ECOS-E:5 (now grounded in
  specific runtime surfaces: `retrieve`/`score` protocol, capability
  dicts, matching engine with no condition concept, replay engine
  boundary).

**Disposition: REMAINS OPEN — escalation-candidate status retained for
authority.** No ECOS-I concern record is self-created. Consumers:
ECOS-E:8 (validation-stage), authority determination outstanding.

### §9.3 Contract Evolution Review — CED-13…CED-17

| ID | Pressure (summary) | Assessment outcome |
|---|---|---|
| CED-13 | Persistence condition-gated with quantified loss bounds vs categorical trait set | **Resolved Within Baseline (proposed)** — trait attributes + conditions consume as designed (MA-M4); standardisation deferred to E:8 |
| CED-14 | L3 memory-space identity absent from platform model | **Resolved Within Baseline (proposed)** — Spaces slot absorbs it; no machinery needed (MA-M1/M3); AE-6 retirement candidate confirmed |
| CED-15 | Condition-bearing approximate retrieval vs platform determinism | **Remain Open** — representation resolved; protocol-vocabulary question remains routed to AE-7 (§9.2); escalation candidate retained |
| CED-16 | Mutation–lifecycle metadata interaction unrepresented | **Resolved Within Baseline (proposed)** — capability semantics attributes + Space lifecycle-policy + observations (MA-M6) |
| CED-17 | Embedding ownership postures cross family boundary | **Remain Open — CR-002 unchanged** — Embedding Participation slot consumed as declaration; ownership untouched (MA-M8) |

No new ledger categories authorised; no new CED entries were created —
no novel pressure beyond the recorded set was observed during
assessment. (Ledger §5 carries the assessment record.)

---

## §10 Concern Review Update

| Concern | Review outcome |
|---|---|
| **CR-002 Embedding Boundary** (mandatory) | Consumed per MA-M8. AI-side and Memory-side representation both complete (E:2 §4.4; E:5 §4.6). Status `OPEN`, disposition `ROUTED TO ECOS-I` — **unchanged**. This assessment adds evidence (Posture A placement at `memory/backend.py:92`; FAISS Posture B injection) without resolving ownership. R4 honoured. |
| CR-001 / CR-003 / CR-004 | Retirement candidates confirmed by ECOS-E:6 authority; unchanged here; no new evidence affecting them. |
| CR-005 Authentication Posture Metadata | Unchanged — ROUTED. FC-001 secret-channel pressure (§7) strengthens its evidence base; trust ownership remains reserved. |

No concern record was created, closed, or re-dispositioned by this
work unit. Concern-state change remains an authority act.

---

## §11 Successor Dependency (ECOS-E:8)

The following are adopted as mandatory inputs for **ECOS-E:8
(Reference Memory Providers)**:

1. This report — Memory Provider Engine Assessment Report (incl. §5
   matrix and §6 sufficiency classifications).
2. AE-6 disposition (retirement candidate confirmed; final retirement
   an authority act).
3. AE-7 disposition (BASELINE PRESSURE; runtime fidelity vocabulary
   unresolved; escalation candidate retained for authority).
4. FC-002 boundary assessment (§8) — BESIDE determination at
   assessment level; authority disposition outstanding.
5. CED-13…17 assessment outcomes (§9.3).
6. FC-001 matrix + §7 transferability findings — C2/C6 configuration
   patterns apply to memory providers with the same pressure trio.
7. Inherited E:6 artefacts (enforcement inventory, PR-2 declaration
   inertness evidence) — reconfirmed as Memory-track-relevant by §6.

**E:8 validation obligations implied by this assessment:** standardise
consumption vocabulary only where evidence demands (loss bounds,
fidelity conditions, condition evaluation — PR-1/AE-7 family);
demonstrate at least one memory provider configured through C2/C6
patterns; produce memory observation evidence through ADR-0103.

---

## §12 Non-Goal Compliance

- No memory providers implemented. No ADRs modified (ADR-0093/0101/
  0102/0103/0104 consumed read-only). No memory model redesign — the
  OM v1 seven-slot structure was consumed, not amended. No CR-002
  resolution. No Abyss architecture created. No configuration
  architecture created; no Chord or Scenario modification. No new
  ledger categories; no new concern records; no pressure repaired in
  code (all observed gaps recorded as evidence).
- R1–R4 honoured: assessment-first throughout (R1); behaviour treated
  as primary over storage technology (R2); memory assessment completed
  before boundary assessment, with Abyss confined to §8 (R3); CR-002
  untouched (R4).

## §13 Closure Recommendation

All commissioned assessment areas executed; the assessment matrix,
AE-6/AE-7 dispositions, FC-002 boundary assessment, pressure review,
concern review, and contract-evolution review are complete. The
closure question —

> Can the accepted platform consume Memory Provider Object Model v1
> without architectural modification, and where does Abyss sit
> relative to the resulting Memory Provider family?

— is answered through assessment rather than redesign:

**YES (with recorded consumption-vocabulary pressures); Abyss sits
BESIDE the Memory Provider family (assessment-level determination).**

ECOS-E:7 is **recommended for reconciliation and closure.**
Disposition remains an authority act.