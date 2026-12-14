# Investigation C — Memory Contracts, Namespace Applicability, Governance and Preservation Constraints

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D1 (memory + governance/history half), feeding design area WS3-D (memory/persistence) and the §3 design-gate namespace question.
**Classification:** Read-only investigation. Design input only — grants no implementation authority.
**Date:** 2026-12-14 · **Executor:** Zed
**Scope:** Areas 1–7 below; the Lattice knowledge system is out of WS-3 mandatory scope and is noted only as a boundary (§2).

§3 gate question being answered (commission L110–111, verbatim): *"…crucially how internal memory namespaces and storage qualifiers can work within this, with potential ideas that were realised in ECOS-E (memory and storage providers) — and consider whether namespaces are applicable AT ALL within a scena's, chorus's or assembly's notion of execution memory."*

Evidence convention: code claims carry `file:line` at the current working tree; history claims carry the exact record path. All lockdown-manifest membership in §7 was verified by direct read of `tests/fixtures/mvp/lockdown_manifest.json` (397 entries; keys `files`, `locked_surfaces`, `status`, `version`, `rebaseline`). The manifest was not modified.

---

## 1. Chorais memory contracts — API surface, keying, provenance, admission

### Verified facts

**Family B — durable/provider memory (`chorais/memory/`)**

- `chorais/memory/models.py:158–217` — `MemoryEntry` is a frozen record: `id`, `text`, `source`, `timestamp`, `embedding`, `metadata`; `metadata` is a `MappingProxyType` (immutable after construction). `MemoryWriteEntry` at `models.py:291–318`; `MemoryRetrievalResult` at `models.py:324–363`; `ScoredEntry` also defined.
- `chorais/memory/backend.py:57–183` — the provider surface is the `MemoryBackend` Protocol: `embed`, `retrieve(query, top_k, filters)`, `score`, `write`, `capabilities`. `backend.py:189–206` provides `assert_backend_conformance` (behavioural conformance check for provider implementors).
- `chorais/memory/memory_runtime.py` — `MemoryRuntime` is the persona-path durable-memory façade: `embed` :115, `retrieve` :142, `write` :175, `write_json` :209, `read_json` :252, `search_json` :321, `delete_json` :380. `MemoryOperationResult` dataclass at :79–86.
  - **Keying:** `build_persona_namespace(persona_id, scope)` → `"persona:{id}:{scope}"`; entry id = `f"{namespace}:{key}"` (`_to_entry_for_write` :439–457). This is the only namespace convention realised in code today.
  - **Provenance:** `_provenance` :459–467 stamps `memory_backend_id`, `namespace`, `key`, `operation`, `timestamp`.
  - `read_json` :281–298 contains the INV-9-8 remediation (ECOS-E:14) — an identity-check fallback so a stale/moved backend record cannot be silently mis-returned.
  - Backend resolution goes only through the registry hub (`_resolve` :424–430); no direct backend construction.
- `chorais/memory/adapter.py:121–127` — legacy `MemoryAdapter` ABC (`retrieve`/`embed`/`write`, context-carrying); `build_persona_namespace` re-declared here at :121–127; `ensure_json_serializable` :130–135.
- `chorais/memory/write_pipeline.py` (X.4.3.3) — the admission pipeline for durable writes: stages **Policy → Capability → Size → Write** (`write()` :178–199). `MemoryWritePolicy` enum `ALLOW_ALL / DENY_ALL / CONDITIONAL` :68–88; `MemoryWriteConfig` (policy, `backend_name`, `allowed_sources`, `max_entry_size`) :94–134. `allowed_sources` is the provenance admission check: entries from non-allowed sources are rejected at the pipeline, not silently accepted.
- `chorais/memory/runtime.py` (persona-path hooks) — `memory_retrieve` :84 and `memory_writeback` :130 invoked from the persona runtime; `MemoryRuleSet` (enabled / writeback_enabled / mode / max_entries); **persistent mode is intentionally stubbed**: `persistent_queue` :149–156 logs `memory.writeback.persistent.stubbed`. FC-003B declaration-config consumption lives at `_memory_declaration_config` :310–340 (scena `metadata{}`-sourced backend configuration). `_resolve_memory_backend` :42–81 enforces PC-2 fail-closed versioning, boundary validation, and a compatibility gate before any backend is accepted.
- `chorais/memory/boundary.py` (ADR-0110 realisation, ECOS-E:11) — reserved metadata namespace `META_PREFIX = "chorais."` :65–131 with 13 reserved keys (execution_id, correlation_id, lifecycle_state/transitions, persona, scena, replay_sequence/input, boundary_version, persisted_at, restored_at, retention_hint, deletion_provenance). `MemoryLifecycleState` :167–179 (Ephemeral / Persistent / Archived / Deleted; Hibernated is execution-memory-only). Lifecycle transitions are recorded as events :182–194. `MemoryContinuityClass` :207–217 — `REPLAY_SURVIVABLE` is deliberately absent and derived, never declared. `CanonicalMemoryRecord` :356. `MemoryBoundary` :674 with `promote` :706, `restore` :870, `recover` :895, `capture_replay_inputs` :974.
- `chorais/memory/governance_surface.py` (ECOS-E:12) — module header :1–52 declares the facts-not-verdicts posture (exposes information; never evaluates trust/admissibility/maturity). `CapabilityConditionKind` :89–103 (config / deployment / reachability / durability / continuity). `CapabilityClass` :161–191 implements the ADR-0114 taxonomy (A contract-core / B behavioural / C declarative / D derived / unclassified); Class B/C vocabulary and derived-misadvertisement keys (notably `replay_survivable`) at :197–231; loud diagnostics for declaring a derived key (:622–647, E12-CT-002 violation). `ProviderDescriptor` / `GovernanceSurface` / `GovernanceCatalogue` / `MemoryRegistryProjection` are read-only projections — a second authority is structurally prohibited.
- `chorais/memory/backends/` — in_memory, sqlite, faiss_vector, redis, qdrant (Redis/Qdrant/etc. providers are *mechanics present but assessed-only* per ECOS-E D-25; see §3).

**Family A — execution memory in the runtime (`chorais/runtime/`)**

- `chorais/runtime/stage_executor.py` — `DefaultStageExecutor` :59–64 carries `tool_invoker`, `memory_adapter`, `predicate_evaluator`, `memory_governance`. Stage-binding sources `_resolve_binding` :1103–1119 recognise `memory_read`, `memory_search`, `memory_write`, `memory_delete`. `_memory_operation` :1235+ emits `memory_operation_start/end`, `memory_adapter_call`, and `memory_governance_preflight` events, in preflight → adapter → postflight order. `state.memory_deltas.setdefault(stage_id, [])` :88. `WS4_JOIN_EVIDENCE_KEY = "__ws4_join_evidence__"` at :45 (WS-4 join evidence carrier, distinct from the WS-3 binding surface).
- `chorais/runtime/memory_adapter.py` — `MemoryBackendProtocol` :37 (scope-keyed, context-carrying), `MemoryAdapterProtocol` :54 (typed results), `InMemoryBackend` :68–113 with **fixed scopes** `short_term` / `long_term` / `persona` / `session` seeded :74–79; `DefaultMemoryAdapter` :117+ is the governance-first wrapper.
- `chorais/runtime/memory_governance.py` — `DefaultMemoryGovernanceEnforcer.validate_request` :61–127: scope allowlist/denylist, per-scope operation permissions, sensitive-pattern blocking, retention-flag requirement, per-stage rate limit (`memory_max_ops_per_stage`), and redaction — all sourced from `context.governanceMetadata`.
- `chorais/runtime/context_builder.py:220–251` (§8 Memory registry) — `memory_scopes` are taken from scena `metadata{}` when present, else auto-discovered from stage invocations with `kind=="memory"`; missing declared scopes raise `ChordIRError("missing memory scope: …")` :237–241 (fail-closed, loud).

**Chord visibility.** Per the accepted WS-1 audit: the `memory {}` scena block is SILENTLY-DISCARDED at materialisation (L1) — `chorais/scena/ast.py:218–371` never reads it; runtime memory scopes are sourced from `metadata{}` only (`context_builder.py:223–226`). Memory-operation stages are LOUD when anchored (`> memory` → `runtime.stage.unsupported_stage_type`, `stage_executor.py:159–181`); binding-driven memory ops exist on the loop (`stage_executor.py:620–715`) but Chord never populates bindings (WS-1 AUDIT-PACKAGE.md §2.2 A6, `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01/AUDIT-PACKAGE.md`).

### Interpretation (labelled)

- The estate has **two deliberately separate memory contracts**, matching ADR-0107's two-layer separation. Family A (execution memory) is scope-keyed, execution-local, governance-first, and *has no entry identity or namespace*; Family B (durable/provider memory) is namespace-keyed, identity-carrying, pipeline-admitted, and boundary-mediated. Any WS-3 binding design must name which family a construct belongs to before deciding its keying or persistence behaviour.
- The only **realised namespace** is the persona-path `"persona:{id}:{scope}"` prefix and the derived entry id `namespace:key` — a single-level convention, not the ratified three-layer model (see §4).
- Admission to durable memory is **pipeline-mediated** (Policy/Capability/Size) and provenance-gated (`allowed_sources`); admission to execution memory is **governance-enforcer-mediated** at operation time. These are two different admission contracts and must not be merged (risk R-8).

### Proposed action (design inputs only)

- WS-3 D-design should present one inventory table per family (see table (a)) and require any binding proposal to declare family membership explicitly.
- Preserve `build_persona_namespace`/`namespace:key` as the sole durable-keying convention unless the Authority approves a namespace extension (ADR-0112 reserves the direction; see §4).

---

## 2. The three storage notions (R-8 separation)

### Verified facts

1. **RuntimeState execution-local values** — `chorais/runtime/runtime_classes.py:465–475`: `current_stage_id`, `logical_time`, `stage_counter`, `tool_invocation_counter`, `recursion_depth`, `accumulated_outputs`, `memory_deltas`, `stage_locals`, `terminated`. `accumulated_outputs` holds participant results under `stage:<id>` keys (WS3-COMMISSIONING-INPUTS-01.md §7); `memory_deltas` is a per-stage record of memory operations (`stage_executor.py:88`). **These are not memory** — they are the execution's own bookkeeping.
2. **Execution Memory family** — the two Family A surfaces: (i) the `ExecutionContext.memory_state` buffer on the persona/scena path, and (ii) the stage-executor scope store (`InMemoryBackend` fixed scopes, process-global, governed per operation) — per `ECOS-E-FC-005-EXECUTION-MEMORY-REPORT.md` (both surfaces recorded; see §3).
3. **Durable/provider memory contracts** — `chorais/memory/` Family B: `MemoryBackend` protocol, `MemoryRuntime`, write pipeline, boundary, backends. Persistence across executions is the exclusive province of this family.
4. **Lattice knowledge** — out of WS-3 mandatory scope. Boundary note only: WS-1 D11 records Lattice as a separate realisation line (`F:15 "LATTICE REALISED WITH CARRIED ITEMS"`, VALID-CONTRACT with carried items; WS-1 AUDIT-PACKAGE.md §5 C3/C4), and WS-1's exclusion list states "no Lattice integration (WS-10)" (§12 step 5). WS-3 must not route binding or memory design through Lattice constructs.

### Interpretation (labelled)

- The classic drift failure is using `RuntimeState` (notion 1) as if it were memory (notions 2/3), or using the execution scope store (notion 2) as if it were durable. The 9 authorised drift rows and the XM8 lockdown exist partly to make such conflation visible (§7).
- A binding model for C-8b will naturally live in notion 1 (`accumulated_outputs` / result bindings) with *promotion* into notion 2/3 only when a contract says so — mirroring how `MemoryBoundary.promote` is the sole deliberate crossing from execution into durable memory (ADR-0110 realisation, `boundary.py:674,706`).

### Proposed action (design inputs only)

- The WS-3 contract should require every data-flow element to declare which of the three notions it touches, and treat any implicit crossing between notions as a loud event, matching the boundary's transition-as-event discipline (`boundary.py:182–194`).

---

## 3. ECOS-E realisation record — memory and storage providers

### Verified facts

All paths under `.fugue/history/ECOS-ecosystem-expansion/ECOS-E/` unless noted.

- **`ECOS-E-8B-MEMORY-NAMESPACE-REPORT.md`** — found **two namespace families** already present in the estate: (1) **declaration-config partitioning** — Redis prefix / Qdrant collection / SQLite db-file chosen via declaration config (probe `TestPB3DeclarationNamespacePartitioning`); (2) **stage-executor purpose-scope vocabulary** — `short_term / long_term / persona / session` (probe `TestPB4StageExecutorScopeIsolation`). It explicitly records that **execution identity is not a scope**; a Global→Shared→Scena→Execution scope hierarchy is expressible but **none of it is declared, named, or discovered today**; collision prevention is currently an operator burden (finding P-B2); four advisory recommendations, including: do not conflate the two families; compose as substrate-namespace × scope; entry metadata is the lowest-risk carrier; if scopes become platform expectations, collision prevention must become a platform expectation.
- **`ECOS-E-8C-NAMESPACE-MODEL-REPORT.md`** (CMP-4) — designed the **three-layer namespace model**: L-1 substrate partition (declaration config) → L-2 space name `space-kind:{owner-id}` over space kinds global / lane / assembly / scena / persona, with **execution-unique segments explicitly excluded from L-2** → L-3 execution scope (the Family A vocabulary). Compositions are named declaration constructs, not namespaces; fan-in requires per-source attribution; **L-2 did not exist in code at design time**.
- **`ECOS-E-8E-NAMESPACE-ENFORCEMENT-REPORT.md`** — assessed enforcement of the L-2 design: derivation table for the five space kinds; canonical entry id `"{L2-space}:{key}"` to be stamped by the boundary at promotion; grants at the boundary, owner-declared, default-deny. **Required backend repairs found:** SQLite, Redis and Qdrant `retrieve()` honour only the `source` filter — the namespace filter is **silently ignored**; declarations carry no namespace field; L-3 never reaches providers (per ADR-0108 / PF-MEM-002).
- **`ECOS-E-FC-005-EXECUTION-MEMORY-REPORT.md`** — recorded the **two Execution Memory surfaces**: (1) `ExecutionContext.memory_state` buffer (persona/scena path — no entry id, no identity, no namespace; persistent_queue stub); (2) the stage-executor scope store (governed, process-global, execution-blind internals). Key finding: execution memory identifies *what kind* of scope, never *which execution*. Status: production-wired; `PersonaRuntimeContextBuilder` is test-only.
- **`ECOS-E-FC-006-EXECUTION-MEMORY-ARCHITECTURE-REPORT.md`** — proposed formalising execution memory as an `ExecutionMemoryAdapter` contract (advisory; became ADR-0108), with an in/out contract table; found the **name collision** of two `InMemoryBackend` classes (`chorais/runtime/memory_adapter.py` Family A vs `chorais/memory/backends/in_memory.py` Family B — family-explicit naming is required in all WS-3 material); identified the process-global scope store as where any future execution-scoped isolation would land.
- **Ratified ADR set (all Ratified 2026-11-06, `docs/adr/`):** ADR-0107 `memory-layer-separation` (two-layer separation: Execution Memory / Provider Memory / Boundary as first-class surface; one-way dependency runtime→memory); ADR-0108 `execution-memory-contract` (scope-keyed read/write/search/delete, governance-first, context-validating-never-context-persisting; **exclusions include namespace policy definition**; fixed scope vocabulary — new scopes require governance-model extension); ADR-0109 `provider-memory-contract`; ADR-0110 `memory-boundary-layer`; ADR-0111 `identity-carriage-model`; ADR-0112 `memory-space-topology`; ADR-0113 `memory-lifecycle-persistence-recovery-model`; ADR-0114 `memory-provider-capability-model`.
- **`docs/adr/ADR-0112-memory-space-topology.md`** — the normative namespace record. Status section (:29–46): ratified as a single unified ADR; adopted space kinds **Persona Space, Scena Space, Assembly Space, Shared Lane, Global Space** as recognised Provider Memory space kinds. Context (:48–72): records **PF-MEM-002** and states "The topology model is design, not implementation: L-2 space names, grants, composition resolution, and space observation do not exist in code." Decision (:118–166, verbatim anchors):
  - Taxonomy (PF-MEM-002 normative, :120–129): "Memory spaces exist only within Provider Memory; Execution Memory contains scopes, not spaces, and remains Private, Execution-Bound, Non-Hierarchical — positioned outside the Provider Memory topology." Five kinds: S-1 Persona, S-2 Scena, S-3 Assembly, S-4 Shared Lane, S-5 Global. "Project Space is rejected (no construct exists); **'session' is a Family A scope name only; chorus is a governance scope, not a space owner**" (:127–129).
  - Hierarchy (:130–133): "Execution Memory is not a hierarchy level (authority explicitly accepts the amendment and rejects restoration)."
  - Ownership (:134–137): singular; ownership ≠ access.
  - Visibility (:138–141): declared, default deny; reference ≠ visibility.
  - Sharing (:142–146): explicit, target model; implicit sharing reclassified as **Disclosed Co-tenancy** — documented current behaviour, superseded per declared space, never topology.
  - Composition (:147–150): declared, one-level; spaces contain records, not spaces.
  - **Namespaces (:151–157): "three layers, Compose Never Conflate. L-1 Substrate Partition (declaration config) → L-2 Memory Space (derived from declared construct identities; execution-unique segments excluded) → L-3 Execution Scope (fixed Family A vocabulary)."** Namespace-scoped entry IDs are the intended resolution direction for the P-B2 overwrite surface.
  - Global memory (:158–161): S-5 valid and recognised; **Ambient Globality rejected** — global memory exists only through explicit declaration and governance (Declared, Attributed, Governed, Write-Restricted).
  - Governance surfaces (:162–166): Read/Write/Share/Compose/Delegate/Observe; Share/Compose/Delegate are declaration-time; Read/Write operation-time; "Providers remain governance-neutral; governance remains a platform concern."
- **`BATCH_ECOS-E_CAPABILITY_ASSESSMENT.md`** §2 (realised-status matrix) — D-6 memory boundary ownership **Operational** (ADR-0110 ratified; E:11 35/35; E:15 INT-1); D-7 identity carriage **Operational** (ADR-0111; E:15 RP-4); D-8 persistence & recovery **Operational**; D-9 replay **Operational**; D-21 capability-aware runtime chain **Operational** (loud failure model; silent degradation prohibited and tested FAIL-1…FAIL-5); D-10 capability model / D-13 continuity descriptors / D-15 governance surfaces **Demonstrated**; D-25 external memory provider mechanics beyond reference providers (Redis, PostgreSQL/pgvector, S3, Qdrant, mem0) **"Not realised — assessed only"** (:78); D-4 reference memory providers (in-memory, FilePersistent) **Demonstrated**, FilePersistent replay posture Conditionally Satisfied (E:14). §1 records **E-R3 (earned posture)**: posture claims are earned through evidence, never inherited.
- **`SUCCESSOR_INPUTS.md`** §2 — carries the estate forward: rows 1–2 (memory core concerns and the capability-aware runtime chain, both Operational) as successor patterns including the loud-failure model; row 7: external memory provider mechanics "Assessed only — not realised… not inherited as capability"; §3 row 3: the ratified ADR-0107–0114 Memory Governance Set is the template successor families extend.
- INV-9-8 remediation (identity-check fallback) — realised in code at `chorais/memory/memory_runtime.py:281–298`; originates from ECOS-E:14 (`BATCH_ECOS-E_CAPABILITY_ASSESSMENT.md` basis, header :16–20).

### Interpretation (labelled)

- **Design-vs-realised discipline:** the L-2/L-3 namespace *design* (8C) is ratified normative direction (ADR-0112) but is **not realised in code**; 8E verified that providers still ignore the namespace filter, and no declaration carries a namespace field. The only realised namespace conventions remain the persona-path prefix and entry-id composition (§1). WS-3 material must carry this status explicitly and must not cite 8C/8E as existing behaviour.
- The two "families" in 8B map exactly onto ADR-0112's L-1 (substrate partition via declaration config) and L-3 (execution scope). 8B's composition recommendation ("substrate-namespace × scope") is precisely what ADR-0112 ratified as Compose Never Conflate.
- ECOS-E's Operational-tier verdicts (boundary, identity, persistence, recovery, replay) mean WS-3 inherits working, tested machinery for anything that crosses the execution→durable boundary — it does not need to rebuild identity carriage or promotion.

### Proposed action (design inputs only)

- WS-3 should treat the boundary (`MemoryBoundary`) as the only sanctioned crossing into durable memory and should design any result-persistence option through it, not around it.
- Any WS-3 use of storage qualifiers (backend selection, partitioning) should ride the FC-003B declaration-config pathway (`chorais/memory/runtime.py:310–340`), which is the realised L-1 substrate.

---

## 4. Namespace applicability analysis (INTERPRETATION — clearly labelled)

**Question:** are namespaces applicable *at all* within a scena's, chorus's or assembly's notion of execution memory?

**Verdict: No — namespaces are not applicable to execution memory in any of the three execution notions. Namespaces (memory spaces, L-2) attach exclusively to durable/Provider Memory. The natural scoping unit inside an execution is the fixed purpose-scope vocabulary (L-3); the natural scoping unit across executions is the declared construct identity (persona / scena / assembly / shared lane / global), never the execution itself.**

Reasoning, grounded in the records:

1. **The ratified normative record answers directly.** ADR-0112 (:120–129): "Memory spaces exist only within Provider Memory; Execution Memory contains scopes, not spaces, and remains Private, Execution-Bound, Non-Hierarchical." The hierarchy determination (:130–133) states "Execution Memory is not a hierarchy level" — the Authority explicitly accepted that amendment and rejected restoration. PF-MEM-002 was adopted as a normative interpretation of ADR-0107/0108/0109 (ADR-0112 Context :52–56).
2. **ADR-0108 excludes the namespace question from the Execution Memory contract by name.** The ratified ExecutionMemoryAdapter contract's exclusions include namespace/sharing policy definition, and its scope vocabulary is fixed — new scopes require a governance-model extension. WS-3 cannot add a namespace to execution memory without reopening ADR-0108.
3. **Execution-unique segments are excluded from L-2 by design.** 8C's namespace model and ADR-0112 (:153) both exclude execution-unique segments from space names. Even in the target durable model, an execution id must never become part of a shared space name — so an execution-scoped namespace is not merely unrealised, it is outside the ratified model.
4. **Per execution notion:**
   - *Scena:* scena-execution memory is Family A scopes (Private, Execution-Bound). The *Scena Space* (S-2) that exists is a Provider Memory space owned by the declared scena construct — a different layer, keyed by construct identity, not by the execution. Authoring a scena "execution namespace" would conflate the two, which ADR-0112 names as the anti-pattern (Compose Never Conflate).
   - *Chorus:* ADR-0112 :128–129 verbatim: "chorus is a governance scope, not a space owner." No Chorus Space kind exists and none was adopted; chorus-level memory sharing would have to be expressed as governance over existing spaces (grants, visibility), not as a namespace.
   - *Assembly:* an Assembly Space (S-3) **does** exist — but again as a Provider Memory space owned by the declared assembly construct, per-source-attributed for fan-in (8C), not as a namespace over the assembly's execution memory.
5. **What ECOS-E realised supports this.** The two realised namespace ideas are exactly L-1 (declaration-config substrate partitioning — realised and probe-verified) and L-3 (purpose scopes — realised, fixed). L-2 is designed and ratified but unrealised (8E: namespace filters silently ignored by SQLite/Redis/Qdrant). Nothing realised gives executions namespaces; everything ratified forbids it.
6. **The binding-namespace caution is separate but adjacent.** WS3-COMMISSIONING-INPUTS-01.md §6 (ST-10 inheritance): "No new binding namespace or precedence rule without explicit Authority approval." A WS-3 *result-binding* namespace (e.g. addressing `stage:<id>` entries, participant-qualified results) is a data-flow question, not a memory-space question — but any new binding namespace likewise requires explicit Authority approval. The two namespace questions must be answered separately and not cross-contaminated: memory namespaces are settled normatively (execution memory: no; durable memory: yes, per ADR-0112's three layers); binding namespaces are open and Authority-gated.

**Natural scoping unit conclusion:** for execution memory — the execution's own fixed purpose scopes (L-3), which never name the execution; for durable memory — the declared construct identity per ADR-0112 S-1…S-5 (persona / scena / assembly / shared lane / global), derived from construct ids in the registries with execution-unique segments excluded. The composition (scena/chorus/assembly) is the *owner or governance surface* of durable spaces, never a namespace over its own execution memory.

### Proposed action (design inputs only)

- The WS-3 design-gate answer should present the above verdict as the §3 response, citing ADR-0112 verbatim and 8E's enforcement findings, and should pose the *binding* namespace question to the Authority as a separate determination under the ST-10 constraint.
- If WS-3 wants execution-context continuity across restart, the ratified instrument is the boundary's identity carriage (ADR-0111 / `boundary.py` reserved keys), not a namespace.

---

## 5. Governance and provenance — values crossing boundaries

### Verified facts

**Tool governance (runtime policy, governanceMetadata-fed):**
- `chorais/runtime/tool_governance.py` — `GovernanceDecision` :9–15 (allowed, canonical_errors, normalized_arguments, redaction_applied, diagnostics); `SanitizedResponse` :18–23; `ToolGovernanceEnforcerProtocol` :26–48 (validate_request / sanitize_response, both context- and stage-policy-parameterised). `DefaultToolGovernanceEnforcer.validate_request` :59–126 enforces, in order: tool allowlist/denylist from `context.governanceMetadata` (:72–77), provider allowlist (:79–81), per-stage `max_tool_calls` budget (:83–92), tool policy `allowed=False` (:94–95), argument schema validation (:97–104, validator :148–185), sensitive-pattern blocking (:106–112, matcher :205–216), and metadata-driven redaction (:114–115, map :218–228). `sanitize_response` :128–146 redacts response payloads; debug decision emission :287–315. Refusal is retained as evidence (`canonical_errors` with stage/tool/provider metadata, :230–285).
- The decision point in the invocation path is `chorais/runtime/tool_invoker.py:167–179` (per WS-1 audit §3 #3, unit-tested green).

**Memory governance (per-operation, Family A):**
- `chorais/runtime/memory_governance.py:61–127` — scope allow/deny, per-scope operation permissions, sensitive patterns, retention-flag requirement, per-stage rate limit, redaction — all from `context.governanceMetadata`. Stage executor emits `memory_governance_preflight` before every memory adapter call (`stage_executor.py:1235+`).

**Memory admission pipeline (Family B):**
- `chorais/memory/write_pipeline.py:178–199` — Policy → Capability → Size → Write; `allowed_sources` provenance gate; fail/reject semantics per `MemoryWritePolicy` (:68–88).

**Backend acceptance gates:**
- `chorais/memory/runtime.py:42–81` (`_resolve_memory_backend`) — PC-2 fail-closed versioning, boundary validation, compatibility gate; declaration config consumption :310–340 (FC-003B).

**Plugin/capability admission (record-cited; not re-audited here):**
- WS-1 audit §3 #17: plugin admission/registry/capability resolution execute with entry-point groups `chorus.providers/.memory/.safety/.pipes/.scenas` and version fail-closed — evidence `admission.py:514–561, 892–900`; `admission_runtime.py:160–275`; the repo currently declares zero entry points (`pyproject.toml`). Admission security/addressability gates: `admission_security_gate.py:49–389`; `addressability.py:72–130` (naming gates X7500–X7549).
- Governance matrices are enforcement-side, not Chord-fed on the bootstrap path: `governance_matrices.py:42,54` (WS-1 audit §2.2 A1).
- EBC-1 rule 6 (governance carriage): governance envelopes, capability restrictions and refusal decisions MUST be attributable to their authored or runtime-policy source, with refusal evidence retained (WS-1 AUDIT-PACKAGE.md §10 rule 6; existing refusal pathway cited as the reference implementation).

**Boundary governance (durable crossing):**
- `chorais/memory/boundary.py` — reserved `chorais.*` metadata keys :65–131 carry execution_id/correlation_id/persona/scena across promotion; lifecycle transitions as events :182–194; `promote` :706 is the sole execution→durable crossing instrument (ADR-0110).
- `chorais/memory/governance_surface.py` — facts-not-verdicts surfaces (:1–52); read-only projections (ProviderDescriptor / GovernanceCatalogue / MemoryRegistryProjection) that never adjudicate; loud diagnostic when a provider misdeclares a derived capability key (:622–647).

**Actor/stage restrictions:** per-stage budgets are enforced on both surfaces (`max_tool_calls` for tools, `memory_max_ops_per_stage` for memory); scope and provider allowlists are context-fed, i.e. an execution can only be restricted by what its governance metadata carries — there is no Chord-authored enforcement surface on the bootstrap path today (all L1 governance fields discarded per WS-1 §2.1).

### Interpretation (labelled)

- The governance pattern is consistent and reusable: **(i) context-carried policy** (`governanceMetadata`) → **(ii) preflight decision with retained refusal evidence** → **(iii) redaction on both directions** → **(iv) event emission**. A WS-3 binding model introduces new value-crossings (participant → downstream stage; stage → memory; execution → boundary) and must respect this pattern — most importantly rule EBC-1.6: every refused or restricted crossing must be attributable and evidenced.
- Two governance "directions" coexist and must not be merged: operation-time enforcement (tool/memory enforcers) and declaration-time admission (write pipeline, backend gates, plugin admission). ADR-0112 (:162–166) already formalises the same split for memory spaces (Share/Compose/Delegate declaration-time; Read/Write operation-time).
- Because all current governance inputs arrive via `context.governanceMetadata` and scena `metadata{}`, a WS-3 binding contract has no authored-policy surface available on the bootstrap path today — governance extensibility for bindings must ride the same context-carriage, or require the L1 governance-carriage work (WS-7 sequencing per WS-1 §9).

### Proposed action (design inputs only)

- The WS-3 binding contract should specify: which governance surfaces a binding read/write passes through (memory enforcer? tool enforcer? new binding gate?), what refusal evidence it emits, and what provenance fields it stamps — reusing `governanceMetadata` carriage and the preflight/event pattern rather than inventing a third governance mechanism.

---

## 6. Prior accepted WS-1 contracts WS-3 must build on

### Verified facts

Source: `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-WS1-SEMANTIC-REALISATION-AUDIT-01/AUDIT-PACKAGE.md` (accepted WS-1 audit) and `.fugue/work/WS3-COMMISSIONING-INPUTS/WS3-COMMISSIONING-INPUTS-01.md`.

**EBC-1 — Execution Boundary Contract (§10, :364–377).** Ten rules; the ones binding WS-3 directly:
1. **No silent loss (carriage rule):** every `ScenaEffectiveIR` field must at materialisation be (a) mapped to a runtime-consumable form, (b) explicitly deferred with recorded disposition, or (c) rejected with a loud diagnostic. The L1 discard set (`providers, memory, safety, ingress, allow, deny, resources, entry_stage, artifact_graph, governance_envelope, stage_order, concurrency_determinism, replay_metadata`) violates this today; **`memory` is in that set** — so wiring the `memory {}` block is squarely a WS-3-adjacent fidelity obligation (WS-1 §9 disposition row: "`metadata{}`-sourced providers/memory — RETAIN; WIRE authored `providers{}`/`memory{}` blocks to feed the same runtime sources").
4. **Invocation carriage:** authored invocations must carry canonical tool identity, extracted provider selection, typed arguments, result/failure contracts into `ExecutableStage` payloads; interim: invocation-bearing stages that will not execute must emit a loud diagnostic.
6. **Governance carriage:** refusal evidence retained; attributable to authored or runtime-policy source.
7. **Failure typing:** unsupported constructs produce typed loud failures; silent success without execution prohibited for invocation-bearing stages.
8. **Provenance:** every executed stage identifies plugin/capability/invocation provenance.
9. **Entry-point parity (SP-15):** same semantic contracts across CLI/HTTP/programmatic.

**System Probe spec SP-01..15 (§11, :398–416) — WS-3's named leg:**
- **SP-07 "Subsequent stage consumes a prior result"** is marked **partial (binding-propagation leg)** for WS-1 and assigned to **WS-3 (full typed carriage)** (:408). This is the conformance instrument WS-3 inherits: once WS-3's binding contract exists, SP-07's full typed carriage becomes testable through the canonical Chord pathway.
- SP-13/SP-14 (execution model / join semantics) are "specify now, implement WS-4" — WS-3's result-binding design must not contradict them.
- The probe's purpose (§11 preamble): convert the ECOS-HELLO VALID-CONTRACT posture into execution-proof through the canonical pathway; governance requirements include admission through the canonical registry and refusal of unauthorised operations *before* execution with evidence (SP-08), explicit failure not silent success (SP-09).

**Fidelity layers L0–L4 (§2.1, :61–69):** the four-layer model (L0 declaration exclusion, L1 field discard at materialisation, L2 intra-stage routing loss, L3 dispatch non-consumption, L4 registry-reconstruction loss) is the accepted anatomy of where data dies between Chord and runtime. For WS-3: A6 records `memory {}` SILENTLY-DISCARDED (L1) and memory bindings never populated from Chord (L3-side); interpolation is CONSUMED with loud unknown-ref behaviour (`effective_builder.py:1630,1635–1667`), with a raw-object leak risk on unresolved `InterpolatedStringIR`/`HeredocIR` (`ast.py:14–33`).

**D11 sequencing (§13, :452):** "(4) WS-3 data-flow commission immediately after (SP-07 dependency)." WS-3 is the named successor for the SP-07 full typed carriage.

**WS3-COMMISSIONING-INPUTS-01.md framing:**
- **C-8a (§2):** invocation reference resolution — `{{name}}` resolving against nothing reaches runtime as literal text with no diagnostic (the `${name}`-literal pin is AB-09, WS-1 finding 2a). WS-3 shall establish: literal-vs-reference distinction, the authoritative invocation-binding environment, resolution precedence (**existing precedence must be identified from implementation evidence first; no new precedence rule may be invented silently**), missing-reference loud behaviour, type preservation, error attribution, provenance/replay. Acceptance population WS3-C8A-01..06 (valid declared input / unknown reference explicit failure / intentional literal preserved / conflicting sources documented precedence or explicit ambiguity / typed argument preserved / replay binding-source attributable).
- **C-8b (§3):** participant result accessibility — results retained in `RuntimeState.accumulated_outputs` under `stage:<id>` keys with no authoring access mechanism. WS-3 shall establish the canonical result-binding contract: participant-qualified access, selected aggregate access, ANY/FIRST/QUORUM eligibility, failed/refused participant treatment, late-result exclusion, binding ambiguity handling (silent arbitrary selection/overwrite is a correctness concern), deterministic result identity, cross-stage propagation, downstream governance. Required principle (§6.2): a downstream stage SHALL consume only results admitted by the completed join decision, through explicit and attributable bindings. Acceptance WS3-C8B-01..10.
- **§4 design question:** aggregate result → subsequent tool-stage execution (bounded wiring of aggregate bodies vs canonical aggregate → result → subsequent `: tool` stage; Authority prefers the second unless evidence compels otherwise).
- **§6 boundary constraints:** no new interpolation syntax pre-selected; **no new binding namespace or precedence rule without explicit Authority approval (ST-10)**; intentional literal-string behaviour must remain available; WS-3 SHALL NOT introduce an independent result-binding mechanism for WS-5 personas to bypass; D3 §4 NAMED wait semantics and accepted ALL/FIRST/ANY/quorum_n strategies unchanged absent separate authority.

### Interpretation (labelled)

The constraints these contracts impose on the WS-3 design, condensed:
1. **One binding contract.** There is exactly one result-binding/reference-resolution contract; WS-5 personas must consume it, and WS-3 may not create a bypassable second mechanism. The authoritative binding environment must be identified from implementation evidence before any precedence rule is touched.
2. **Loud failure on silent loss.** Every disappearance (unresolved reference, missing participant result, unaddressable aggregate output, discarded `memory {}` block) must be either resolved, explicitly deferred with a recorded disposition, or loudly rejected — inherited from EBC-1 rules 1/4/7 and R-17-6.
3. **System Probe as conformance instrument.** SP-07 full typed carriage is WS-3's acceptance spine: a prior stage's result must be consumable by a subsequent stage through the canonical Chord pathway with type, identity, provenance and governance evidence intact. WS3-C8B-08/09 are the same requirement in the C-8b population.
4. **Provenance and replay are first-class.** WS3-C8A-06/C8B-09 require binding-source attribution and source-to-runtime-to-result evidence; EBC-1 rule 8 requires stage provenance; the boundary's `capture_replay_inputs` is the durable analogue.
5. **Authority gates.** New binding namespaces/precedence (ST-10), interpolation syntax, and any memory-space work beyond ADR-0112's direction require explicit Authority acts.

### Proposed action (design inputs only)

- WS-3's D-series design documents should open from the EBC-1 rules as acceptance invariants and should map each WS3-C8A/C8B population row to a design element and a future SP-07-style conformance test before any implementation planning.

---

## 7. Interim XM8 preservation ledger and pinned-surface exposure

### Verified facts

Source: `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`; manifest `tests/fixtures/mvp/lockdown_manifest.json` (read directly this session; **not modified**).

- Manifest digest `c29c6aeb…`, **397 entries**; keys `files`, `locked_surfaces`, `status`, `version`, `rebaseline`.
- **9 authorised drift rows:** 1 `chorais/runtime/runtime_loop.py`; 2 `chord/ir/builder.py`; 3 `chord/parser/ast.py`; 4 `chord/parser/generated/ChordParser.py`; 5 `tests/fixtures/mvp/golden_artifact_fingerprints.json`; 6–9 the four golden error fixtures (`ir_error.chord/.json`, `validation_error.chord/.json`).
- **3 unpinned changed surfaces:** `tests/golden/errors/scena_validation_error.chord` (new; needs 397→398), `tests/mvp/test_xm7_full_system_validation.py`, `tests/test_golden_errors.py`.
- §6.3 gate checklist (:176–183): interim drift population reconciled by exact path-and-digest at every WS-3 implementation gate; subtest-failure counts never a substitute; any mismatch without a ledger row is a blocking integrity failure.

**WS-3-relevant manifest membership (verified by direct read this session):**

| Path | Pinned? |
|---|---|
| `chorais/runtime/stage_executor.py` | PINNED |
| `chorais/runtime/context_builder.py` | PINNED |
| `chorais/runtime/memory_adapter.py` | PINNED |
| `chorais/runtime/memory_governance.py` | PINNED |
| `chorais/runtime/runtime_classes.py` | PINNED |
| `chorais/runtime/executable_plan.py` | PINNED |
| `chorais/runtime/context.py` | PINNED |
| `chorais/runtime/tool_governance.py` | PINNED |
| `chorais/runtime/tool_invoker.py` | PINNED |
| `chorais/runtime/runtime_loop.py` | PINNED (and drift-row 1) |
| `chorais/memory/__init__.py`, `adapter.py`, `backend.py`, `memory_runtime.py`, `models.py`, `pipeline.py`, `registry.py`, `runtime.py`, `write_pipeline.py` | all 9 top-level modules PINNED |
| `chord/ir/builder.py` | PINNED (and drift-row 2) |
| `chorais/runtime/parallel_coordinator.py` | UNPINNED |
| `chorais/memory/boundary.py` | UNPINNED |
| `chorais/memory/governance_surface.py` | UNPINNED |
| `chorais/memory/capability_runtime.py` | UNPINNED |
| `chorais/memory/backends/*`, `chorais/memory/nodes/*` | UNPINNED |

### Interpretation (labelled)

- **Everything WS-3's binding/memory design would most plausibly touch on the runtime side is pinned:** binding resolution and memory operations (`stage_executor.py`), scope sourcing (`context_builder.py`), both Family A protocols and the enforcer (`memory_adapter.py`, `memory_governance.py`), the state containers a binding contract would read/write (`runtime_classes.py` — `accumulated_outputs`, `memory_deltas`, `stage_locals`), plan carriage (`executable_plan.py`), governance carriage (`context.py`), and the tool governance hooks (`tool_governance.py`, `tool_invoker.py`). All nine `chorais/memory/` top-level modules, including the write pipeline and `memory_runtime.py` keying, are pinned.
- The **unpinned but WS-3-relevant** files are the boundary (`boundary.py`), the governance surface (`governance_surface.py`), the capability runtime, backends, and the parallel coordinator (`parallel_coordinator.py` — the join/eligibility machinery C-8b consumes). A future WS-3 implementation that needs to modify pinned files must do so under the interim ledger discipline: reconciliation by exact path-and-digest at every gate; the consolidated post-WS-3 re-freeze is a separate Authority act (WS3-COMMISSIONING-INPUTS-01.md §5).
- `runtime_loop.py` and `chord/ir/builder.py` are already authorised drift rows — a WS-3 implementation touching them must carry the existing ledger rows forward, not create new unauthorised drift.

### Proposed action (design inputs only)

- WS-3 design should prefer unpinned surfaces where functionally equivalent (e.g. any new binding module), and should enumerate in its implementation plan every pinned file it intends to modify, with the expected path-and-digest reconciliation cost stated up front.

---

## (a) Memory contract inventory table

| # | Contract (family-explicit) | Operation | Scope | Keying | Provenance | Governance | Chord-visible? |
|---|---|---|---|---|---|---|---|
| 1 | Family A stage-executor scope store (`runtime/memory_adapter.py:37–113` + `stage_executor.py:1103–1119,1235+`) | read / write / search / delete (binding-driven `_memory_operation`) | Fixed purpose scopes: `short_term` / `long_term` / `persona` / `session` (ADR-0108 vocabulary) | Scope + context-carried keys; **no entry identity, no namespace** (FC-005) | `memory_operation_start/end`, `memory_adapter_call`, `memory_governance_preflight` events | `DefaultMemoryGovernanceEnforcer` per-op: scope allow/deny, per-scope op permissions, sensitive patterns, retention flag, per-stage rate limit, redaction (`memory_governance.py:61–127`) | Scopes via scena `metadata{}` (`context_builder.py:220–251`); `> memory` anchor LOUD-unsupported; `memory{}` block discarded (L1) |
| 2 | Family A execution buffer (`ExecutionContext.memory_state`, persona/scena path; `memory/runtime.py:84–156`) | memory_retrieve / memory_writeback | Per-execution persona path | None (no id/identity/namespace) | None at buffer level | `MemoryRuleSet` (enabled / writeback_enabled / mode / max_entries) | No (internal to persona path) |
| 3 | Family B `MemoryRuntime` durable façade (`memory/memory_runtime.py:115–380`) | embed / retrieve / write / write_json / read_json / search_json / delete_json | `persona:{id}:{scope}` namespace (only realised namespace) | entry id = `namespace:key` (`_to_entry_for_write` :439–457) | `_provenance` dict: backend_id, namespace, key, operation, timestamp (:459–467); INV-9-8 identity fallback (:281–298) | Hub-only backend resolution (:424–430); PC-2 fail-closed versioning/compatibility gate (`memory/runtime.py:42–81`); FC-003B declaration config (:310–340) | Partial — declaration config from scena `metadata{}`; `memory{}` block discarded (L1) |
| 4 | Family B `MemoryBackend` provider protocol (`memory/backend.py:57–206`) | embed / retrieve(query, top_k, filters) / score / write / capabilities | Backend-defined; filters on retrieve | Provider-defined | `MemoryEntry.source`, `MemoryWriteEntry` metadata | Write pipeline admission (row 5); `assert_backend_conformance` :189–206; governance surfaces read-only (row 6) | No direct; via declaration-config backend selection |
| 5 | Family B write admission pipeline (`memory/write_pipeline.py:68–199`) | write admission (Policy → Capability → Size → Write) | Per-backend config (`MemoryWriteConfig`) | n/a (gate, not store) | `allowed_sources` provenance check; size bound | `MemoryWritePolicy` ALLOW_ALL / DENY_ALL / CONDITIONAL | No |
| 6 | Memory Boundary (`memory/boundary.py:65–974`, ADR-0110) | promote / restore / recover / capture_replay_inputs | Execution→durable crossing; lifecycle states Ephemeral/Persistent/Archived/Deleted (+ Hibernated execution-only) | Canonical entry id (persona convention today; `"{L2-space}:{key}"` is target design, unrealised) | Reserved `chorais.*` metadata: execution_id, correlation_id, lifecycle events, persona, scena, replay_sequence/input, boundary_version, persisted_at, restored_at, retention_hint, deletion_provenance | Sole sanctioned execution→durable crossing; transitions as events; REPLAY_SURVIVABLE derived-never-declared | No (platform concern) |
| 7 | Governance surfaces (`memory/governance_surface.py`, ECOS-E:12) | Read-only projection (ProviderDescriptor / GovernanceCatalogue / MemoryRegistryProjection) | n/a (facts, not verdicts) | n/a | Descriptors carry provider metadata (`governance_surface.py:715` per BATCH assessment D-14) | Facts-not-verdicts: exposes, never adjudicates; loud diagnostic on derived-key misadvertisement (:622–647) | No |

Lattice knowledge: out of scope (boundary note, §2). Not included as a row.

## (b) ECOS-E ideas table

| Idea | Record citation | Realised status (earned per E-R3) | WS-3 applicability |
|---|---|---|---|
| Declaration-config namespace partitioning (L-1 substrate: Redis prefix / Qdrant collection / SQLite db-file) | `ECOS-E-8B-MEMORY-NAMESPACE-REPORT.md` (probe `TestPB3DeclarationNamespacePartitioning`); `ECOS-E-8C-NAMESPACE-MODEL-REPORT.md` L-1 layer; ADR-0112 :151–152 | **Realised** — production consumption via FC-003B (`memory/runtime.py:310–340`); D-5 Demonstrated (BATCH assessment) | Applicable to durable memory backend selection; the model WS-3 must not conflate with scopes |
| Stage-executor purpose-scope vocabulary (L-3: `short_term/long_term/persona/session`) | `ECOS-E-8B-MEMORY-NAMESPACE-REPORT.md` (probe `TestPB4StageExecutorScopeIsolation`; execution identity explicitly NOT a scope); ADR-0112 :154 | **Realised** in code (`runtime/memory_adapter.py:68–79`); fixed vocabulary per ADR-0108 | Preserve as-is; extending scopes requires governance-model extension (ADR-0108 exclusion) |
| L-2 Memory Space names `space-kind:{owner-id}` (5 kinds: Persona/Scena/Assembly/Shared Lane/Global) | `ECOS-E-8C-NAMESPACE-MODEL-REPORT.md` (CMP-4); ratified ADR-0112 :120–129; 8E derivation table | **Designed and ratified, NOT realised in code** — ADR-0112 Context: "L-2 space names, grants, composition resolution… do not exist in code" (:66–68); 8E: namespace filters silently ignored by SQLite/Redis/Qdrant; declarations carry no namespace field | Durable-memory-only target direction; must not be wired into execution memory (PF-MEM-002) |
| Canonical namespace entry id `"{L2-space}:{key}"` stamped by boundary at promotion | `ECOS-E-8E-NAMESPACE-ENFORCEMENT-REPORT.md`; ADR-0112 :155–156 | **Designed, not realised** — today only `persona:{id}:{scope}` + `namespace:key` convention exists | Future durable-keying direction; WS-3 should not assume it exists at the provider layer |
| Grants at the boundary (owner-declared, default-deny) | `ECOS-E-8E-NAMESPACE-ENFORCEMENT-REPORT.md`; ADR-0112 :138–141 | **Designed, not realised** | Durable-space access model; separate from operation-time governance |
| ExecutionMemoryAdapter contract (governance-first, context-validating-never-context-persisting) | `ECOS-E-FC-006-EXECUTION-MEMORY-ARCHITECTURE-REPORT.md` → ADR-0108 ratified | **Realised (contract)** — `runtime/memory_adapter.py:37–127` production-wired (FC-005); D-6 family Operational | The Family A contract WS-3 binding ops must pass through |
| Execution-identity carriage (execution/correlation ids across promotion) | ADR-0111; `ECOS-E-11-*` / E:15 RP-4 (BATCH assessment D-7) | **Realised — Operational** (reserved `chorais.*` keys, `boundary.py:65–131`) | Reuse for any WS-3 persistence of results; never via namespaces |
| Facts-not-verdicts governance surfaces | `ECOS-E-12-*` dispositions; `governance_surface.py:1–52` | **Realised — D-15 Demonstrated** | Pattern for any new WS-3 governance exposure |
| Capability-aware runtime chain with loud-failure model (silent degradation prohibited) | `ECOS-E-13-*` (INT-1…INT-5, FAIL-1…FAIL-5); `SUCCESSOR_INPUTS.md` §2 rows 1–2 | **Realised — D-21 Operational** | The failure model WS-3 binding must inherit (C-8a-02, C-8b-05/07) |
| Persistent execution-memory queue (durable writeback from persona path) | `ECOS-E-FC-005-EXECUTION-MEMORY-REPORT.md` (stub finding) | **NOT realised** — stubbed: `memory/runtime.py:149–156` logs `memory.writeback.persistent.stubbed` | Candidate deferral surface; durable path exists only via the Boundary |
| External memory provider mechanics (Redis, PostgreSQL/pgvector, S3, Qdrant, mem0) | `BATCH_ECOS-E_CAPABILITY_ASSESSMENT.md` D-25; `SUCCESSOR_INPUTS.md` §2 row 7 | **Not realised — assessed only**; mechanics files exist in `memory/backends/` but not inherited as capability | Landscape only; no WS-3 dependency may assume them as capability |
| Implicit Global→Shared→Scena→Execution scope hierarchy (expressible, undeclared) | `ECOS-E-8B-MEMORY-NAMESPACE-REPORT.md` (candidate hierarchy; none declared/named/discovered) | **Rejected as ratified model** for memory (ADR-0112: Execution Memory not a hierarchy level, :130–133) | Do not propose; ADR-0112 explicitly rejected restoration |

## (c) Namespace-applicability verdict

**Verdict (interpretation, grounded in the ratified record): namespaces are not applicable to execution memory — in scena, chorus, or assembly execution — at all. They apply exclusively to durable/Provider Memory.**

Reasoning:

1. **Normative:** ADR-0112 :120–129 (PF-MEM-002, verbatim): "Memory spaces exist only within Provider Memory; Execution Memory contains scopes, not spaces, and remains Private, Execution-Bound, Non-Hierarchical — positioned outside the Provider Memory topology." The hierarchy determination (:130–133): "Execution Memory is not a hierarchy level (authority explicitly accepts the amendment and rejects restoration)." ADR-0108 excludes namespace/sharing policy definition from the Execution Memory contract outright.
2. **Design-consistent:** the ratified three-layer model (ADR-0112 :151–157) assigns L-3 (execution scope) to the fixed Family A vocabulary and excludes execution-unique segments from L-2 space names — an execution-scoped namespace is outside the target model, not merely unrealised.
3. **Per notion:** scena — Family A scopes only; the Scena Space (S-2) is a Provider Memory space owned by the declared scena construct. Chorus — ADR-0112 :128–129: "chorus is a governance scope, not a space owner"; chorus-level memory sharing would be governance over spaces (grants/visibility), never a namespace. Assembly — Assembly Space (S-3) exists but as a Provider Memory space owned by the declared assembly construct, with per-source-attributed fan-in (8C), not as a namespace over assembly execution memory.
4. **Realisation-consistent:** the only realised namespace ideas are L-1 (declaration-config partitioning) and L-3 (purpose scopes). L-2 is ratified design with confirmed unrealised enforcement (8E: namespace filters silently ignored; no declaration namespace field). Nothing realised contradicts the verdict; nothing realised supports execution namespaces.
5. **Scoping unit:** inside an execution — the fixed purpose scopes (L-3), which never name the execution. Across executions — the declared construct identity per ADR-0112 S-1…S-5, derived from construct ids with execution-unique segments excluded. The composition (scena / chorus / assembly) is the owner or governance surface of durable spaces, never a namespace over its own execution memory.
6. **Adjacent, separate question:** a WS-3 *binding* namespace (addressing `stage:<id>` / participant-qualified results) is a data-flow question governed by the ST-10 constraint — "no new binding namespace or precedence rule without explicit Authority approval" (WS3-COMMISSIONING-INPUTS-01.md §6). It must be designed and approved independently of the memory-namespace answer above; the two namespace senses must never be conflated in WS-3 documents (this is the same Compose Never Conflate discipline applied to the design estate itself).

## (d) Pinned-surface exposure table for WS-3-relevant files

Membership verified by direct read of `tests/fixtures/mvp/lockdown_manifest.json` (397 entries). Pinned = listed in the manifest; modification requires the interim ledger discipline (`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md` §6.3; WS3-COMMISSIONING-INPUTS-01.md §5).

| File | Pinned? | WS-3 relevance |
|---|---|---|
| `chorais/runtime/stage_executor.py` | PINNED | Binding resolution (`_resolve_binding` :1103–1119), memory ops, WS4 join-evidence key |
| `chorais/runtime/context_builder.py` | PINNED | §8 memory scopes sourcing; failure surface for missing scopes |
| `chorais/runtime/memory_adapter.py` | PINNED | Family A backend/adapter protocols, fixed scope store |
| `chorais/runtime/memory_governance.py` | PINNED | Per-operation memory governance enforcer |
| `chorais/runtime/runtime_classes.py` | PINNED | `RuntimeState.accumulated_outputs` / `memory_deltas` / `stage_locals` — the C-8b substrate |
| `chorais/runtime/executable_plan.py` | PINNED | Binding carriage into executable stages |
| `chorais/runtime/context.py` | PINNED | `governanceMetadata` carriage (governance hook) |
| `chorais/runtime/tool_governance.py` | PINNED | Tool governance hooks a binding hand-off must respect |
| `chorais/runtime/tool_invoker.py` | PINNED | Governance refusal decision point |
| `chorais/runtime/runtime_loop.py` | PINNED (drift row 1) | Canonical loop; already authorised drift |
| `chorais/runtime/parallel_coordinator.py` | UNPINNED | Join decisions / eligibility populations (C-8b, AG-03..AG-06) |
| `chorais/memory/__init__.py` | PINNED | Module surface |
| `chorais/memory/adapter.py` | PINNED | Legacy adapter + `build_persona_namespace` |
| `chorais/memory/backend.py` | PINNED | Provider protocol + conformance |
| `chorais/memory/memory_runtime.py` | PINNED | Namespace/keying/provenance conventions |
| `chorais/memory/models.py` | PINNED | Entry/write/retrieval records |
| `chorais/memory/pipeline.py` | PINNED | Memory pipeline surface |
| `chorais/memory/registry.py` | PINNED | Backend registry hub |
| `chorais/memory/runtime.py` | PINNED | Persona hooks, declaration config, backend gates, persistent stub |
| `chorais/memory/write_pipeline.py` | PINNED | Durable write admission (Policy/Capability/Size) |
| `chorais/memory/boundary.py` | UNPINNED | Execution→durable crossing; reserved metadata |
| `chorais/memory/governance_surface.py` | UNPINNED | Facts-not-verdicts surfaces |
| `chorais/memory/capability_runtime.py` | UNPINNED | Capability chain (negotiation→selection→consumption) |
| `chorais/memory/backends/*` | UNPINNED | Provider mechanics (namespace filter currently ignored) |
| `chorais/memory/nodes/*` | UNPINNED | Memory nodes |
| `chord/ir/builder.py` | PINNED (drift row 2) | Chord-side IR construction (e.g. reference resolution changes) |

---

**Closing note.** This document is a design input to the WS-3 commission. It grants no implementation authority, modifies nothing, and commits to nothing. The three settled positions it hands forward are: (1) the two-family memory separation with distinct admission contracts must be preserved (R-8); (2) namespaces do not apply to execution memory per the ratified ADR-0112 record, and apply to durable memory only through the three-layer Compose Never Conflate model whose L-2 layer is designed but unrealised; (3) every WS-3 data-flow crossing inherits EBC-1's no-silent-loss rule, the loud-failure model, provenance/replay attribution, and the SP-07 conformance instrument — under the interim XM8 lockdown, whose relevant exposure is tabulated in (d).
