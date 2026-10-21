# ECOS-C:3 — Trait Resolution & Identity Freeze Assessment

```text
Work unit:      ECOS-C:3 (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  Trait Resolution & Identity Freeze Assessment
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis) ·
                ECOS-C:1:B (Resolution Convergence & RegistryHub Participation Assessment) ·
                ECOS-C:2 (Semantic Resolution Model Assessment)
```

**Constraints honored:** directive §5 non-goals verbatim — **no trait-resolution engine designed**; **no query language created**; **no RegistryHub enhancements designed**; **no CLI enhancements designed**; **no dependency language created**; **no plugin contracts designed**; **no governance syntax designed**; **no ADR created or amended**; **no implementation commissioned**; **no C-2 provenance work commissioned (C-R7)**; **no architecture recommendations made**; **RegistryHub neither declared authoritative nor non-authoritative**. Rulings: **C-R1** classification-first throughout; **C-R2** resolution surfaces before any unification question; **C-R3** Single Resolution as interpretive lens only (TR-10 descriptive, not normative); **C-R4** classification before implementation; **C-R5** duplication lessons active (apparent duplication ≠ authority conflict; multiple paths ≠ multiple pipelines; multiple compositions ≠ multiple resolutions); **C-R6** ownership / authority / execution / resolution held as separate classifications in every inventory row; **C-R8** FM-M1/M2/M3 trial posture, no version-header alignment; **C-R9** P-S4–P-S8 re-adopted, none engaged by this read-only unit. Routed-away estates observed as boundary evidence only, never absorbed (knowledge sources → ECOS-F; persistence/memory-lifecycle → ECOS-E per P-6 routing; P-5/P-8 → DX Programme; Sutarti/distributed substrate/mesh non-goals; XM8 programme-close discipline unchanged). Read-only — no code, test, spec, grammar, or protected-area writes; suite untouched (static survey — nothing executed).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §10 R-3 stream + **APPROVED WITH AMENDMENTS** rulings C-R1…C-R6 (`DECOR.md` §Governance Rulings). Predecessor evidence: `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md`, `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md`, `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md`, `ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md` (all COMPLETE). Commissioning authority act: "ECOS-C:3 — Trait Resolution & Identity Freeze Assessment" (2026-10-20, session-log §6) with core question, TR-1…TR-10, non-goals §5, deliverables D1–D7, success condition §7, strategic position §8. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; exit expectation (d) engaged as an evidence question only (§3, TR-4/TR-5) — determination remains authority's. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:3`. |
| **Evidence** | §4–§8 below. Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

Predecessor chain: **ECOS-C:1** established *what registry families exist*; **ECOS-C:1:A** established *how authority and termination operate*; **ECOS-C:1:B** established *how resolution paths converge*; **ECOS-C:2** established *what resolution means* (semantic inputs, authorities, lifecycle, flow, O3 posture). **ECOS-C:3** investigates the next question per the directive: whether resources can be selected by traits and capabilities rather than explicit identity while preserving determinism, replay, auditability, and governance. The objective is classification of existing behaviour and existing building blocks — an investigation, not a design effort and not an implementation effort.

**Core investigation question (verbatim):** "Can semantic trait-based resolution and deterministic identity-based execution coexist within a single authoritative resolution model?"

**Definitions used:**

- **Trait** — a describable property of a registry-managed entity (capability, trust level, version, governance posture, resource limit, compatibility declaration, namespace ownership, lifecycle state, security property, provenance) that can participate in selection or validation decisions.
- **Trait resolution** — selecting a resource by matching required traits against candidate traits, rather than addressing an explicit identity.
- **Identity freeze** — conversion of a semantic selection into a deterministic canonical identity plus an auditable, hash-addressed selection record that replay can re-derive or verify.
- **Identity-oriented surface** — a resolution surface where the entity is addressed by explicit identity (`name@version`, `run_id`) with selection fixed by authoring.

## 2. Method — Survey Performed (read-only, with locators)

1. **Predecessor consumption:** census (`ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` §F1–F11, unknowns U-C1-1…3); 1:A (`ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md` RA-1…RA-7); 1:B (`ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md` RC-1…RC-7, entry surfaces E1–E12); ECOS-C:2 (`ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md` SR-1…SR-8, inputs I1–I15).
2. **Hub definition census closure (this session):** grep `def \w+\(` on `execution/hub.py` — five pages (offsets 0/20/40/60/80), **100 definitions reviewed in total; census closed**. Tail reviewed this session: chain-execution verbs (`execute_pipe` L1847–1851, `execute_pipe_chain_single_hop` L1907–1911, `get_chain` L1925–1933, `execute_chain_branching` L1977–1981, `execute_chain_linear` L2080–2084, `execute_chain_conditional` L2145–2149, `optimize_chain` L2249–2253); scena/registry accessors (`get_scena` L2325–2329, `get_registry` L2342–2346); category properties (`providers`/`memory`/`safety`/`personas`/`clusters`/`pipes`/`workspace`/`ingress`/`governors` L2372–2405); enumeration (`categories()` L2406–2410, `list_registries()` L2411–2419, `list_entries(category)` L2415+); metadata/contract getters (L2431–2546: `get_metadata`, `get_governance_contract`, `get_security_contract`, `get_provenance_contract`, `get_federation_contract`, `get_precedence_contract`, `get_shim_contract`, `get_capabilities_contract`, `get_capabilities`, per-category `get_*_capabilities` incl. `get_pipe_capabilities`); snapshot builders and accessors (L2459–2617: `get_runtime_snapshot`, `get_provider_snapshot`, `get_memory_snapshot`, `get_persona_snapshot`, `get_cluster_snapshot`, `get_scena_snapshot(run_id)`, `get_snapshot(snapshot_id)`, `_assert_snapshot_shape`); provenance-chain record/lookup (`record_scena_provenance_chain` L2625–2629, `get_scena_provenance_chain` L2642–2646); boundary diagnostics (`collect_boundary_diagnostics` L2710–2714, `_collect_boundary_diagnostics` L2730–2734). **No query/filter/trait-discovery verb located in any of the 100 definitions.**
3. **Freeze-chain reads:** `runtime/orchestration_surface.py` L8940–8947 (per-stage records: `capability_checks`, `authority_checks`, `safety_posture_enforcement`, `registry_provider_effects`, `annotation_provider_effects`) and L8950–8965 (replay-side stage records); L8967–8982 (`provider_selection` `_freeze_mapping` twelve-field bundle); L8984–8999 (outer frozen bundle with `runtime: {deterministic: True, canonical_hash, trace_hash, replay_hash}`); L2546–2575 (`ChorusProviderInvocationCanonical` "Deterministic C.17 chorus provider invocation canonical bundle", `__post_init__` re-freeze, `invocation_hash` payload); L11450–11465 (retry profile consuming `provider_selection.get("selected_provider", "default")`); `runtime/admissibility.py` L224–234 (nine-field frozen `ProviderSelectionRecord`), L285–300 (frozen `RuntimeAuditRecord`), L2298–2310 (deterministic `execution_id` = `uuid5(scena_id|effective_ir_hash)`, GRE-01 comment); `runtime/replay_harness.py` L518–531 (`governance_outcome_from_replay`: approval_threshold 0.85, concurrency-drift → `reject_or_escalate`) and L534–562 (`_runtime_context_from_snapshot` rebuilds `RuntimeContext` with **all `selected_*` UNSET**).
4. **Persona freeze reads:** `persona/capability_resolution.py` L15–16 (`_digest` sha256), L63–68 (`CapabilityIdentity`: `capability_id`, `capability_version`, `family_id`, `namespace`, `source`), L73–94 (`CapabilityLineage` + `__post_init__` lineage-digest computation), L320–347 (`resolve_capabilities` lexically ordered `CapabilityRecord`s with `lineage_digest` metadata), L385–390/L405–409/L443–449 (`build_bindings` lineage-digest carriage), L450–453 (`"selection_profile": "deterministic.lexical"`).
5. **Registry protocol read:** `execution/runtime_registry.py` L9–20 (`RuntimeRegistry` protocol = `get(name)`, `list()`, `capabilities(name)` — all identity-keyed).
6. **CLI reads:** `cli/main.py` L598–608 (`registry inspect`), L610+ (`distributed-inspect` — non-goal boundary evidence only), L630–636 (`check-consistency`), L638–675 (`registry query`: pattern substring/--regex, `--namespace`, `--type`, `--version`, `--governance`, `--provenance`); `cli/cognition_integration.py` L835–839 and L892–896 (`cognition inspect` — "Inspect the registry surfaces cognition resolves against").
7. **Safety-posture reads:** `runtime/orchestration_surface.py` L14701–14715 (`SafetyPostureCanonical` fields: `forbidden_providers`, `forbidden_operations`, `maximum_retry_limit=3`, `maximum_memory_MB=0` unlimited, `maximum_context_visibility`, `replay_restricted`, `trace_redaction_rules`, `safety_posture_level`, `floor_security_classes`, `ceiling_capabilities_forbidden`, `posture_hash`), L15138–15153 (`CapabilityAuthorityCanonical` construction consuming `floor_security_classes` from governance metadata).
8. **Package-wide greps (`chorais/chorais/**/*.py`):** `pool_size|min_pool` — **zero matches** (closed); `depends`-form dependency grammar — only `depends_on` stage-graph keys (`runtime/scena_executor.py` L562–566; `scena/validation/passes/stage_validation.py` L266–310, identity-keyed stage references with `SCENA_STAGE_REFERENCE_UNKNOWN` validation); `resource_limit` — violation-type tuple member (`runtime/orchestration_surface.py` L12688–12692).

## 3. Recorded Baseline Expectations (verbatim basis)

> "Can semantic trait-based resolution and deterministic identity-based execution coexist within a single authoritative resolution model?" — commissioning directive core question (session-log §6, 2026-10-20).

> "The estate presently appears to operate primarily as: Identity → Validation → Execution rather than: Trait Requirements → Capability Selection → Identity Freeze → Execution. ECOS-C:3 investigates whether the second model exists in part, exists in full, or remains purely conceptual." — commissioning directive §3 Background.

> "ECOS-C should optimise for Single Resolution, not Single Registry. … The objective is to understand whether authoritative semantic resolution occurs through a coherent, evidence-backed resolution model, regardless of how many supporting structures participate in that process." — Authority Context, session-log §5 (FM-M3 first live trial, 2026-10-20).

> RC-7: "evidence supports the structure multiple entrypoints → shared trust model → shared precedence model → shared resolution model → deterministic authoritative outcome for hub-mediated resolution" — `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md` §4.7.

> ECOS-C:2 SR-1: "the estate resolves by identity-then-validate … with a semantic layer of evaluators, hooks, and domain-specific selection machinery layered above it"; SR-8: capability-aware resolution **Partially Evidenced** (persona/provider-selection/admissibility/evaluator domains; hub-wide selection semantics and capability-ranked lookup not evidenced). — `ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md` §4.1, §4.8.

> O3: "One deterministic registry hub — registry family unified; semantic (capability-aware) resolution; RegistryHub as the definitive local registry entrypoint for a singular chorais instance" (`ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3). Exit (d): "semantic (capability-aware) resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/`". Engaged as evidence questions only; determinations remain authority's at tranche level.

## 4. Findings — TR-1 … TR-10

### 4.1 TR-1 — Candidate Surface Census (D1)

Classification only — which registry-managed entities could legitimately participate in trait-based resolution. All rows KNOWN with locators; candidate-role classification per C-R6.

| # | Surface | Category registry | Trait-bearing evidence | Candidate-role classification | Locators |
|---|---|---|---|---|---|
| S1 | Providers | `providers` | `ProviderBackendCapabilities`; trust, version, allowed/forbidden policy; selection chain consumes candidates + `required_capabilities` | Trait-participating (active selection evidence) | `providers/models.py` L286–318; `runtime/orchestration_surface.py` L8766–8830; ECOS-C:2 I1/I11 |
| S2 | Memory systems | `memory` | `MemoryCapabilities` declared per backend | Trait-participating (capability metadata present); persistence ownership at ECOS-E boundary (P-6) | `memory/registry.py` L24–30 |
| S3 | Clusters | `clusters` | `ClusterCapabilities` | Trait-participating (capability metadata present) | `cluster/registry.py` L28 |
| S4 | Personas | `personas` | Seven-source capability inference + routing graph; identity root persona_id | Hybrid — identity root with trait-derived capability set | `persona/registry.py` L28; `persona/capability_resolution.py` L157–266 |
| S5 | Safety surfaces | `safety` | `SafetyCapabilities`; `SafetyPostureCanonical` resource-limit traits | Trait-participating (constraint/posture traits) | `safety/registry.py` L25; `runtime/orchestration_surface.py` L14701–14715 |
| S6 | Pipes | `pipes` | `PipeCapabilityContract` incl. streaming mode; trait-checked at execute time (`_pipe_caps`) | Trait-participating (execution-time capability check) | `pipes/registry.py` L53/L294; 1:B `_pipe_caps` evidence |
| S7 | Pipe chains | `pipe_chains` | Hop compatibility requirements | Trait-participating (compatibility traits) | `pipes/chains/registry.py` L30–32/L141 |
| S8 | Governors | `governors` | `GovernorBackendCapabilities` | Trait-participating (capability metadata present) | `governor/models.py` L387 |
| S9 | Ingress | `ingress` | `IngressBackendCapabilities` | Trait-participating (capability metadata present) | `ingress/models.py` L322 |
| S10 | Scenas | `scena` | Identity-oriented (run_id canonical key, ADR-0058); carries provider defaults + capability hints as authoring inputs | Identity-oriented surface carrying trait inputs | `scena/registry.py` L148/L528; census F2 |
| S11 | Workspace | `workspace` | Namespace ownership layer (user-specific registrations) | Ownership layer (namespace trait source) | `workspace/registry.py` L49/L206 |
| S12 | Knowledge sources | — none located | No registry-managed knowledge-source surface located in the current estate | Not evidenced — ECOS-F downstream boundary (directive TR-1 example) | Absence finding; U-C3-1 |
| S13 | Plugin-provided capabilities | plugins namespace / workspace-overlay layer | Registration through loader discovery; F6 load order stdlib→plugins→workspace | Trait-participating (extension registrations) | Census F6; `workspace/registry.py` L49/L206 |
| S14 | Execution engines | provider backends | Dual-shape capability declaration (`ProviderBackendCapabilities` vs `list[str]`) | Trait-participating (declared support surface) | `providers/adapter.py` L52; `runtime/runtime_classes.py` L645; ECOS-C:2 SR-3 |

**Answer TR-1 — KNOWN:** trait-participation candidate surfaces are evidenced across the eleven category registries (S1–S11, S13–S14); knowledge-source surfaces are absent from the current estate (S12, ECOS-F boundary). Classification only — no recommendation.

### 4.2 TR-2 — Identity-Only Surface Census (D1)

Classification only — which entities are addressed by explicit identity today.

1. **Scenas (KNOWN).** `run_id` is the canonical key (ADR-0058, census F2); hub accessor `get_scena(run_id)` (`execution/hub.py` L2325–2329).
2. **Chord stdlib entries (KNOWN).** `namespace.Name@version` identity with the namespace-protection family (census F6).
3. **Hub typed accessors (KNOWN).** `get(name)` / typed accessors address entries by explicit identity — e.g. `"Analyst@1.0"` (1:B E1); `RuntimeRegistry` protocol verb `get(name)` (`execution/runtime_registry.py` L13–14).
4. **Scena stage graph (KNOWN).** `depends_on` stage references are identity-keyed stage IDs with existence validation (`SCENA_STAGE_REFERENCE_UNKNOWN`) — `runtime/scena_executor.py` L562–566; `scena/validation/passes/stage_validation.py` L266–310.
5. **Pipe chains (KNOWN).** Chains addressed by name — `get_chain(name)` reads `pipe_chains` entries (`execution/hub.py` L1925–1933); specific assemblies/workflows are authored identity references.
6. **Personas (KNOWN, hybrid).** Identity root (`persona_id`) with trait-derived capability sets (§4.1 S4) — classified hybrid, not identity-only.

**Answer TR-2 — KNOWN:** identity-oriented surfaces are evidenced (scenas by run_id; stdlib by namespace.Name@version; stage graph by stage ID; hub accessors by name; chains by name). Personas classify as hybrid (identity root + trait-derived capabilities). No surface was reclassified; classification only.

### 4.3 TR-3 — Trait Inventory (D1)

Trait families already existing in the estate; source, owner, consumer, and current resolution usage recorded separately (C-R6). All rows KNOWN with locators.

| # | Trait family | Source | Owner | Consumer | Current resolution usage | Locators |
|---|---|---|---|---|---|---|
| T1 | Capabilities (10 metadata classes; 35 `capabilities` sites) | Backend declarations + registration | Category registries + backend interfaces | Admissibility nine checks; selection chain; evaluators | Capability matching / requirements | ECOS-C:2 I1 + §2 item 6; `providers/models.py` L286–318 |
| T2 | Trust level | Discovery-gate attach + registration | Provenance/security surfaces | SecurityEvaluator (`_TRUST_RANK`); FederationEvaluator; PrecedenceEvaluator | Trust evaluation in three evaluators | `execution/evaluators/security.py` L41–49; ECOS-C:2 I5 |
| T3 | Version metadata | Registration (semver variants) | Category substrate | X.6.2 compatibility levels; `PrecedenceRule` layers; CLI `--version` | Version selection + compatibility | `execution/canonical_registry_contract.py` L452–459; `cli/main.py` L659–662 |
| T4 | Governance posture + operation allow-lists | `GovernancePolicy` static config; workspace policy source | Governance surfaces | GovernanceEvaluator; CLI `--governance` | Operation-level gates | `execution/evaluators/governance.py` L32–37; `cli/main.py` L663–666 |
| T5 | Resource limits (`forbidden_operations`, `maximum_retry_limit=3`, `maximum_memory_MB=0` unlimited, `maximum_context_visibility`, `replay_restricted`, `ceiling_capabilities_forbidden`) | Safety posture canonical (governance metadata `safety_posture`) | `SafetyPostureCanonical` | Capability-authority canonical construction (governance band) | Constraint expression on capability authority | `runtime/orchestration_surface.py` L14701–14715, L15143–15153; violation type `resource_limit` L12688–12692 |
| T6 | Floor security classes (`floor_security_classes`) | Governance metadata `requires_sc` | `SafetyPostureCanonical` → `CapabilityAuthorityCanonical` | Capability-authority canonical | Trust/security requirement expression | `runtime/orchestration_surface.py` L14712, L15138–15151 |
| T7 | Compatibility declarations (`compatibility_contract`) | Registration/scena machinery | Entry metadata extensions | CompatibilityEvaluator | Capability/parameter/version/lifecycle gating | `execution/evaluators/compatibility.py` L61–77; ECOS-C:2 I3 |
| T8 | Namespace ownership | Registration (`namespace` field) + namespace-protected family | Canonical contract invariant (`validate_invariants` namespace set) | Registration validation; CLI `--namespace` | Ownership separation | `execution/canonical_registry_contract.py` L433–434; `cli/main.py` L651–654 |
| T9 | Lifecycle state | Entry lifecycle metadata | Entry metadata | CompatibilityEvaluator lifecycle-state blocking | Gating | `execution/evaluators/compatibility.py` L1–14; hub cache invalidation keyed by `lifecycle_state` |
| T10 | Security properties (`security_contract`, `SecurityPosture`) | Registration + discovery-gate attach | Security surfaces | SecurityEvaluator; hub helper `_security_level_from_entry` (default `"authorized"`) | Security evaluation | `execution/evaluators/security.py` L1–80; hub census (§2 item 2) |
| T11 | Provenance (chains, `provenance_contract`) | Registration + scena machinery | Provenance surfaces | `check-consistency`; CLI `--provenance`; audit records | Auditability + chain validation | `cli/main.py` L630–636, L667–670; `runtime/admissibility.py` L300 |
| T12 | Federation posture (`SourceType`/`TrustLevel`/`ConflictPolicy`) | Federation contract metadata | Federation surfaces | FederationEvaluator; hub helper `_posture_from_entry` (default `"restricted"`) | Location/trust minimums by posture | `execution/evaluators/federation.py` L63–72; hub census |
| T13 | Ordering/precedence traits (persona edge `precedence`/`match_all`; `PrecedenceRule` layers; six-layer hierarchy) | Routing graph + precedence contract | Persona/precedence surfaces | `resolve_capabilities` edge walk; PrecedenceEvaluator single-winner | Deterministic ordering | `persona/capability_resolution.py` L104–128; `execution/evaluators/precedence.py` L54–79 |

**Negative finding (KNOWN):** capacity-style traits of the directive's `pool_size` example form are **not located** — `pool_size|min_pool` returns zero matches package-wide (§2 item 8). The closest evidenced resource-limit traits are the `SafetyPostureCanonical` ceilings (T5). Whether the domain requires capacity traits is a domain question, not an evidence finding (U-C3-4).

**Answer TR-3 — KNOWN:** thirteen trait families evidenced with source/owner/consumer/usage held distinct (C-R6). Resource-limit traits exist in safety-posture form (retry ceiling, memory ceiling, context visibility, replay restriction, forbidden sets); capacity/pool-size traits are absent from the estate.

### 4.4 TR-4 — Trait Resolution Evidence (D2)

Observed semantic-selection behaviour using trait-like matching — classification of existing behaviour only; no new behaviour created. All items KNOWN.

1. **Persona deterministic capability resolution.** Seven-source inference; precedence-ordered routing-graph walk with cycle detection; per-invocation binding (explicit `capability_id` > `kind.target` > first resolved); explicit `"selection_profile": "deterministic.lexical"` (`persona/capability_resolution.py` L157–266, L393–410, L450–453).
2. **Provider named-phase selection chain.** `registry` (forced) > `annotation` (override) > `scena` (default) > `lexicographic`; candidate sets narrowed by registry allow/deny and annotation allow/deny; `required_capabilities`/`required_authority` carried into the frozen record (`runtime/orchestration_surface.py` L8766–8830, L8967–8982).
3. **Admissibility deterministic fallback + checks.** `_resolve_deterministic_selection` first-allowed resolution of unset surfaces; nine capability checks validate the selection against the envelope (`runtime/admissibility.py` L439–480, L395–435).
4. **Evaluator-level trait gating.** Compatibility (capability/parameter/version/lifecycle), governance (operation allow-lists by posture), security (trust ranks), federation (posture minimums), precedence (single-winner ordering) — six canonical evaluators in fixed order (`execution/evaluators/pipeline.py` L54–61; ECOS-C:2 SR-4).
5. **Pipe execution-time capability check.** `_pipe_caps` rejects pipes not supporting the required streaming mode (1:B evidence).
6. **Operator-level trait-shaped discovery (see TR-8).** `registry query` exposes namespace/type/version/governance/provenance filters (`cli/main.py` L638–675).

**Answer TR-4 — KNOWN:** trait-like selection behaviour is evidenced in five domain families (persona, provider-selection, admissibility, evaluator gates, pipe capability checks) plus operator-level filtering at the CLI. The estate already operates trait-aware selection machinery — classified as observed behaviour only (U-C2-1 bounds this: no lookup-time capability *ranking* was located; selection is domain-distributed).

### 4.5 TR-5 — Identity Freeze Model (D3)

Whether the estate already contains: semantic selection → deterministic winner → canonical identity → replayable execution. The freeze chain is evidenced end-to-end. All items KNOWN.

1. **Selection-evidence freeze at orchestration.** `provider_selection` is frozen as a twelve-field mapping — `candidates`, `registry_candidates`, `annotation_candidates`, `selected_provider`, `selected_version`, `selection_phase`, `registry_forced_provider`, `annotation_override`, `tie_break: "lexicographic"`, `aliases`, `required_capabilities`, `required_authority` — inside an outer frozen bundle carrying `runtime: {deterministic: True, canonical_hash, trace_hash, replay_hash}` (`runtime/orchestration_surface.py` L8967–8982, L8984–8999). Per-invocation-pipeline-stage records carry `capability_checks`, `authority_checks`, `safety_posture_enforcement`, `registry_provider_effects`, `annotation_provider_effects` (L8940–8947).
2. **Canonical bundle freeze.** `ChorusProviderInvocationCanonical` — docstring "Deterministic C.17 chorus provider invocation canonical bundle" — re-freezes `provider_selection` in `__post_init__` and computes an `invocation_hash` over the full payload (`runtime/orchestration_surface.py` L2546–2575). The retry profile later consumes the frozen selection: `provider_selection.get("selected_provider", "default")` (L11460–11462).
3. **Audit-record freeze.** Frozen `RuntimeAuditRecord` carries `execution_id`, `rge_hash`, `effective_ir_hash`, `admissibility`, `provider_selection` (nine-field frozen `ProviderSelectionRecord`), `ceiling_state`, `identity`, `events`, `provenance_hash` (`runtime/admissibility.py` L290–300; L224–234). `execution_id` is deterministic — `uuid5` over `scena_id|effective_ir_hash`, explicitly not wall-clock (GRE-01 comment, L2304–2308).
4. **Replay re-derivation model.** `_runtime_context_from_snapshot` rebuilds `RuntimeContext` from the ceiling snapshot with **all `selected_*` surfaces UNSET** (`runtime/replay_harness.py` L534–562) — replay **re-derives** selections deterministically rather than restoring them; equivalence is then verified via `ReplayEquivalenceReport` and `governance_outcome_from_replay` (approval_threshold 0.85; concurrency drift → `reject_or_escalate`, L518–531). Recorded model classification: **freeze selection evidence + execution hashes; re-derive on replay; verify equivalence** (X7R replay-sealing theatre).
5. **Persona lineage freeze.** `lineage_digest` is a sha256 digest computed in `CapabilityLineage.__post_init__` (`persona/capability_resolution.py` L15–16, L73–94), carried in capability-record metadata and bindings (L338–341, L385–390, L405–409, L443–449); the binding declares `"selection_profile": "deterministic.lexical"` (L450–453).

**Answer TR-5 — KNOWN:** the freeze chain exists in evidence: semantic selection → frozen selection bundle (candidates + phase + tie-break) → hash-addressed canonical bundle → audited nine-field `ProviderSelectionRecord` with deterministic `execution_id` → replay re-derivation with all selections unset + equivalence verification. Freeze machinery is evidenced at the orchestration, admissibility, replay, and persona surfaces; per ECOS-C:2 SR-1 the selection machineries are domain-distributed, and no additional hub-side registry-selection freeze surface was located beyond this chain.

### 4.6 TR-6 — Governance Participation (D4)

How governance participates in trait-based selection. Classification: **combination** — governance operates as selection criteria AND as validation/enforcement criteria. All items KNOWN.

**Selection-criteria evidence (narrowing candidate space before arbitration):**

1. Envelope allowed-sets (`allowed_providers`, `allowed_model_families`, `allowed_model_versions`, `allowed_memory_types`, `allowed_embedding_providers`, `allowed_external_api_classes`, `allowed_plugin_compatibility_classes`) define the space from which unset selections resolve first-allowed (`runtime/admissibility.py` L439–474).
2. Registry provider policy (forced provider, allowed/forbidden sets) and annotation allow/deny narrow candidates in the named-phase chain (`runtime/orchestration_surface.py` L8766–8815).
3. Persona route edges aggregate `capability_add`/`capability_remove` along the lineage (`persona/capability_resolution.py` L268–372).
4. `floor_security_classes` enters the capability-authority canonical as a trust/security requirement input (`runtime/orchestration_surface.py` L15138–15153).

**Validation/enforcement-criteria evidence (checks and gates after selection):**

5. Nine capability checks validate the selection against the envelope, emitting diagnostics and violation events (`runtime/admissibility.py` L395–435).
6. Six canonical evaluators gate resolution — governance BLOCK first, security, precedence, federation, compatibility, replay_sealing (`execution/evaluators/pipeline.py` L54–61).
7. X.9 hooks operate as the last rejection-capable gate at `get_entry` (ECOS-C:2 SR-4).
8. Constraint expressions bind outcomes: `forbidden_providers`, `forbidden_operations`, `ceiling_capabilities_forbidden`, `replay_restricted` (`runtime/orchestration_surface.py` L14701–14715); coercion `RuntimeError`; persona semantic enforcement (ECOS-C:2 SR-4).

**Requirement-expression forms already used by governance (observed):** requirements (`required_capabilities`, `required_tool_capabilities`, `floor_security_classes`); constraints (forbidden sets, retry/memory ceilings); allow-lists (operation allow-lists by posture); deny-lists (forbidden provider/operation sets); trust requirements (`minimum_remote_trust_by_posture`); compatibility requirements (X.6.2 levels).

**Answer TR-6 — KNOWN, classification combination:** governance participates both as selection criteria (narrowing the candidate space before arbitration) and as validation/enforcement criteria (checks and gates after selection). Some instruments play both roles (allowed-sets narrow and validate). Governance already expresses requirement, constraint, allow-list, deny-list, trust, and compatibility forms — classified as existing usage; no governance syntax designed.

### 4.7 TR-7 — RegistryHub Participation (D5)

RegistryHub's evidenced role in trait resolution — classification only, no designation, no promotion. **Hub definition census closed this session:** 100 definitions reviewed across five grep pages (offsets 0/20/40/60/80; §2 item 2); the tail comprises chain-execution verbs, scena/registry accessors, category properties, enumeration, metadata/contract getters, per-category capability getters, snapshot builders, provenance-chain record/lookup, and boundary diagnostics.

**Verb-family classification (all KNOWN):**

| Directive role | Classification | Evidence |
|---|---|---|
| Trait carrier | **Yes** | `metadata_extensions` carries capability/trust/governance/provenance/precedence/security/shim contracts; hub transports them to the evaluator pipeline (`get_entry` pipeline, `execution/hub.py` L375–463; contract getters L2431–2546) |
| Trait consumer | **Yes** | Evaluator invocation consumes trait metadata via `_build_registry_resolution_subject` and the six-evaluator pipeline (`evaluate_scena_*`, `_run_canonical_evaluator_pipeline`); trait-extraction helpers (`_posture_from_entry`, `_security_level_from_entry`, `_workspace_id_from_entry`) |
| Trait selector | **Not evidenced** | No traits→identity verb located in any of the 100 hub definitions; `RuntimeRegistry` protocol is `get(name)`/`list()`/`capabilities(name)` — all identity-keyed (`execution/runtime_registry.py` L9–20); selection machinery is domain-distributed (ECOS-C:2 SR-1) |
| Trait arbitrator | **Not evidenced** (hub level) | Arbitration occurs inside the evaluator pipeline (PrecedenceEvaluator single-winner) and domain machineries, not as a hub-level trait arbitration verb; `_enforce_entry_precedence` enforces recorded precedence outcomes |
| Trait resolver | **Not evidenced** | Same negative finding — no resolution-by-traits verb exists |
| Trait-neutral transport | **No** | The hub actively extracts and enforces trait-derived outcomes (`_enforce_entry_{governance,protected_core_identity,precedence,lifecycle,federation}`; `_pipe_caps` streaming-mode rejection) — it is not trait-neutral |

**Negative finding (KNOWN):** no query, filter, or trait-discovery verb exists anywhere in the hub definition census. Enumeration exists (`categories()` "including plugin-injected ones" L2406–2410, `list_registries()` L2411–2419, `list_entries(category)`), but every access verb is identity-keyed.

**Answer TR-7 — KNOWN (census-closed):** RegistryHub classifies as **trait carrier + trait consumer + trait-dependent enforcer**; trait selector, trait arbitrator, and trait resolver roles are **not evidenced** at the hub. The traits→identity selection step, where it exists, lives in the domain machineries (persona, provider-selection, admissibility). Classification only — RegistryHub is neither declared authoritative nor non-authoritative.

### 4.8 TR-8 — CLI and Operator Model (D2 operator evidence)

Operator-facing discovery patterns already exposing trait-shaped filtering — examples classified only; no command design, no feature design, no implementation recommendation. All items KNOWN.

1. **`registry query` exists** (`cli/main.py` L638–675): pattern filter (substring default, `--regex`), `--namespace` (stdlib/workspace/plugins), `--type` (persona/pipe/cluster/…), `--version`, `--governance` (posture/metadata), `--provenance` (hash/chain).
2. **`registry inspect`** (L598–608): summary statistics by namespace + entry metadata across stdlib/workspace/plugins.
3. **`check-consistency`** (L630–636): namespace collisions, version conflicts, governance metadata, stdlib immutability, provenance chains.
4. **`distributed-inspect`** (L610+): Sutarti/mesh territory — non-goal boundary evidence only, not absorbed.
5. **Workspace surfaces:** `workspace-list` / `workspace-overlays` (workspace layer inspection).
6. **`cognition inspect`** (`cli/cognition_integration.py` L892–896): "Inspect the registry surfaces cognition resolves against" — real runtime-hub inspection of personas, clusters, providers.
7. **Trace viewer + `governance defaults`:** deterministic inspect/filter views and governance posture display (1:B / census F8).

**Asymmetry recorded (observation, not evaluation):** trait-shaped filtering exists at the operator CLI layer (namespace, type, version, governance, provenance) while the runtime hub protocol exposes no equivalent traits→identity verb (TR-7). Operator discovery is trait-shaped; runtime resolution is identity-keyed with trait validation downstream. Production usage share of `registry query` is unknown (U-C3-3).

**Answer TR-8 — KNOWN:** operator-facing discovery already exposes trait-shaped filters; the runtime protocol does not. Examples classified only.

### 4.9 TR-9 — Plugin Dependency Implications (D6)

Existing expression forms for dependencies/requirements — classification of identity-driven, trait-driven, and hybrid patterns already present; no dependency model proposed. All items KNOWN with locators unless labelled.

1. **Identity-driven forms (KNOWN).** Chord stdlib `namespace.Name@version` references (census F6); typed accessor addressing (`"Analyst@1.0"`, 1:B E1); scena stage-graph `depends_on` stage-ID references with `SCENA_STAGE_REFERENCE_UNKNOWN` existence validation (`runtime/scena_executor.py` L562–566; `scena/validation/passes/stage_validation.py` L266–310).
2. **Trait-driven forms (KNOWN).** `capability_id` persona-invocation binding (`persona/capability_resolution.py` L393–410); `required_capabilities` envelope/IR requirement (`runtime/admissibility.py` L452–454, L979 area); `required_tool_capabilities` IR-compatibility requirement (ECOS-C:2 I8); `floor_security_classes` trust/security requirement (`runtime/orchestration_surface.py` L14712, L15150); `ceiling_capabilities_forbidden` constraint (L14713).
3. **Hybrid forms (KNOWN).** `CapabilityIdentity` = `capability_id` + `capability_version` + `family_id` + `namespace` + `source` — a capability identity record carrying trait-provenance fields (`persona/capability_resolution.py` L63–68); persona routing-edge `match_all` matching (L104–128).
4. **Directive's `depends:` example grammar (UNKNOWN for chord files; KNOWN absent for Python surfaces).** No `depends:`-style trait-requirement grammar exists in Python surfaces — the only `depends`-form matches are the identity-keyed `depends_on` stage keys (§2 item 8). The chord-file grammar surface was not surveyed (grammar domain, outside this tranche's read boundary — U-C3-2).
5. **`memory >= 2GB` / `pool_size >= 10`-form capacity requirements (KNOWN absent).** `pool_size|min_pool` returns zero matches package-wide; the closest evidenced forms are the `SafetyPostureCanonical` ceilings (`maximum_memory_MB`, `maximum_retry_limit`).

**Answer TR-9 — KNOWN (Python surfaces) / UNKNOWN (chord-file grammar):** the estate already expresses identity-driven, trait-driven, and hybrid requirement forms through existing mechanisms (capability identity records, envelope allowed-sets, security floors, stage `depends_on`). No dependency declaration grammar exists in Python surfaces; the chord-file grammar is unsurveyed. Classification only; no dependency language created.

### 4.10 TR-10 — Single Resolution Compatibility (D7)

Whether trait resolution could fit within the Single Resolution structure — Single Resolution used purely as an interpretive lens (C-R3); assessment descriptive, not normative.

1. **Structure fit (KNOWN, descriptive).** 1:B RC-7 evidenced the structure: multiple entrypoints → shared trust model → shared precedence model → shared resolution model → deterministic authoritative outcome. The three evidenced selection machineries (persona binding, provider selection chain, admissibility fallback) all terminate in the same audited/frozen chain — `ProviderSelectionRecord` → `RuntimeAuditRecord` → frozen canonical bundles — under the same evaluator pipeline and precedence contract (TR-5 locators). Trait-based selection, where it exists, feeds the shared trust/precedence/enforcement surfaces rather than bypassing them.
2. **Freeze as the coexistence mechanism (KNOWN, descriptive).** Identity freeze is already the mechanism by which semantic selection and deterministic execution coexist: trait-derived selections are bound to deterministic identity via the frozen selection bundle + `invocation_hash` + audited nine-field record + deterministic `execution_id` + replay re-derivation with equivalence verification (TR-5).
3. **Competing-model risk (KNOWN, negative finding).** A competing authoritative resolution model would require a trait-selection path that resolves authoritatively outside the shared trust/precedence/pipeline. No such path was located: every evidenced selection surface records through the same audit/freeze/evaluator surfaces (negative finding from the TR-4/TR-5 evidence set).

**Answer TR-10 — KNOWN (descriptive classification):** evidence supports that trait-resolution participation and deterministic identity-based execution coexist within one authoritative resolution model — the freeze chain is the existing coexistence mechanism, and no competing resolution path is evidenced. This assessment is descriptive (C-R3); it constitutes no architectural recommendation and no mandate.

## 5. Deliverables Index (D1–D7)

| Deliverable | Location in this record |
|---|---|
| D1 — Trait Inventory | §4.1 + §4.2 + §4.3 (candidate-surface census S1–S14; identity-only census; trait families T1–T13) |
| D2 — Trait Resolution Evidence Map | §4.4 + §4.8 (five evidenced selection families + operator evidence) |
| D3 — Identity Freeze Assessment | §4.5 (selection → freeze → audit → replay re-derivation chain) |
| D4 — Governance Participation Assessment | §4.6 (combination: selection criteria + validation/enforcement criteria) |
| D5 — RegistryHub Participation Assessment | §4.7 (carrier + consumer + enforcer; selector/arbitrator/resolver not evidenced) |
| D6 — Plugin Dependency Classification | §4.9 (identity / trait / hybrid forms; grammar absence) |
| D7 — Single Resolution Compatibility Assessment | §4.10 (descriptive fit; freeze as coexistence mechanism; no competing path) |

## 6. Success Condition Check (directive §7)

| Directive question | Recorded answer | Recommendation made? |
|---|---|---|
| Can resources be selected by traits? | Yes — trait-like selection evidenced in persona, provider-selection, admissibility, evaluator, and pipe-capability domains (TR-4); no hub-level traits→identity verb (TR-7) | No |
| What traits already exist? | Thirteen families T1–T13 (TR-3), incl. resource-limit traits in safety-posture form; capacity/pool traits absent | No |
| Who produces and consumes them? | Source/owner/consumer recorded per family in the TR-3 table (C-R6 columns held distinct) | No |
| Can semantic selection be converted into deterministic identity? | Yes — freeze chain evidenced end-to-end: frozen selection bundle → hash-addressed canonical bundle → audited `ProviderSelectionRecord` with deterministic `execution_id` (TR-5) | No |
| Can replay and audit remain valid? | Yes — audited frozen records + deterministic execution-id + replay re-derivation with all selections unset + equivalence verification (TR-5) | No |
| What role does governance play? | Combination — selection criteria (narrowing) and validation/enforcement criteria (checks/gates); requirement/constraint/allow/deny/trust/compatibility forms already in use (TR-6) | No |
| What role does RegistryHub play? | Trait carrier + trait consumer + trait-dependent enforcer; selector/arbitrator/resolver not evidenced; census closed at 100 definitions (TR-7) | No |
| Could trait resolution coexist with Single Resolution? | Descriptively yes — evidenced trait selection feeds the shared trust/precedence/pipeline and terminates in the freeze chain; no competing resolution path located (TR-10) | No |

**Zero recommendations recorded.** No implementation, architecture, consolidation, RegistryHub, ADR, dependency-language, or governance-syntax recommendation appears in this record, consistent with directive §5 and C-R1.

## 7. Unknowns

| ID | Unknown | Evidence boundary |
|---|---|---|
| U-C3-1 | Knowledge-source surfaces as trait-resolution candidates | None located in the current estate; ECOS-F downstream (directive TR-1 example absent) |
| U-C3-2 | Chord-file dependency/requirement grammar | Not surveyed — grammar domain, outside this tranche's read boundary; Python-surface classification complete |
| U-C3-3 | Production usage share of operator `registry query` | No usage census performed (adjacent to U-C1-1 legacy-vs-hub usage) |
| U-C3-4 | Capacity-style traits (pool sizes, concurrency floors) | None located (`pool_size|min_pool` zero matches, §2 item 8); whether the domain requires them is a domain question, not evidence |
| U-C2-1 (carried) | Capability-ranked lookup at lookup time | None located (ECOS-C:2 §7); directly bounds TR-4 — selection is domain-distributed, not lookup-internal |
| U-C1B-1 (carried) | Recovery-lifecycle depth beyond provenance/replay contracts | 1:B §7; directly bounds the TR-5 recovery dimension |
| U-C1A-2 (carried) | Runtime enforcement site of the documented hub→stdlib actor fallback | 1:A §7 |
| U-C1-1 (carried) | Legacy-vs-hub production usage share | Census §U |
| U-C2-2 (carried) | Registry-side activation and eviction lifecycle depth | ECOS-C:2 §7 |
| U-C2-3 (carried) | Full consumer set of `required_tool_capabilities` | ECOS-C:2 §7 |
| U-C2-4 (carried) | Exit-(d) validation-artefact population | `tests/results/ECOS/ECOS-C/` empty at survey (2026-10-20) |
| **CLOSED this session** | Hub-definition census tail (1:B E1 remainder) | Answered: five grep pages (offsets 0/20/40/60/80) on `execution/hub.py` — 100 definitions reviewed in total; **no traits→identity verb located**. Closure recorded here; predecessor record not modified. |

## 8. Consistency Verification

| # | Claim | Primary locator | Cross-check | Result |
|---|---|---|---|---|
| 1 | Freeze chain endpoints cohere | `runtime/orchestration_surface.py` L8967–8999 | `runtime/admissibility.py` L290–300 (audit record); `runtime/replay_harness.py` L534–562 (re-derivation) | PASS |
| 2 | `ProviderSelectionRecord` nine fields = `RuntimeContext.selected_*` nine surfaces | `runtime/admissibility.py` L224–234 | ECOS-C:2 I10 selection-surface census | PASS |
| 3 | Frozen selection consumed downstream (retry) | `runtime/orchestration_surface.py` L11460–11462 | Frozen bundle L8967–8982; `ChorusProviderInvocationCanonical` re-freeze L2559–2560 | PASS |
| 4 | Deterministic execution-id (GRE-01) | `runtime/admissibility.py` L2304–2308 (uuid5 + comment) | `RuntimeAuditRecord.execution_id` field L292 | PASS |
| 5 | Persona deterministic profile explicit | `persona/capability_resolution.py` L450–453 (`"selection_profile": "deterministic.lexical"`) | Lineage-digest chain L15–16, L80–94, L338–341 | PASS |
| 6 | Hub census closed; no traits→identity verb | Five grep pages offsets 0–80 (100 defs, §2 item 2) | `execution/runtime_registry.py` L9–20 (protocol identity-keyed) | PASS |
| 7 | Operator trait-shaped filters exist | `cli/main.py` L638–675 (`--namespace`/`--type`/`--version`/`--governance`/`--provenance`) | Asymmetry with hub protocol (TR-7/TR-8) | PASS |
| 8 | Resource-limit traits present; capacity traits absent | `runtime/orchestration_surface.py` L14701–14715 | `pool_size|min_pool` zero matches (§2 item 8); `resource_limit` violation type L12688–12692 | PASS |
| 9 | Hybrid capability identity shape | `persona/capability_resolution.py` L63–68 | Trait-driven requirement forms L393–410; admissibility L452–454 | PASS |
| 10 | No competing resolution path located | TR-4/TR-5 evidence set (all selection surfaces terminate in shared audit/freeze/evaluator chain) | 1:B RC-7 shared-model structure; ECOS-C:2 SR-7 no ungated semantic path | PASS |
| 11 | Non-goals honored (wording audit: no design/consolidation/adoption/implementation/ADR language in findings) | Full-record audit (this §8 row) | §4–§6 checked — classification vocabulary only | PASS |

## 9. Reconciliation

**PENDING** — disposition occurs at tranche reconciliation (DECOR-ECOS.3). No reconciliation claim is made in this record.