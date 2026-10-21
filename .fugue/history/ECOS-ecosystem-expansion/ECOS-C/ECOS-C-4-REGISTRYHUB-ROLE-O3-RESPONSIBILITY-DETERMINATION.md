# ECOS-C:4 — RegistryHub Role & O3 Responsibility Determination

```text
Work unit:      ECOS-C:4 (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  RegistryHub Role & O3 Responsibility Determination
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment (Classification → Interpretation, non-design)
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis) ·
                ECOS-C:1:B (Resolution Convergence & RegistryHub Participation Assessment) ·
                ECOS-C:2 (Semantic Resolution Model Assessment) ·
                ECOS-C:3 (Trait Resolution & Identity Freeze Assessment)
```

**Constraints honored:** directive non-goals verbatim — **no architectural recommendation made**; **no ADR created or amended**; **no RegistryHub enhancement proposed**; **no RegistryHub designation or promotion recorded**; **no trait schema defined**; **no dependency grammar defined**; **no query language defined**; **no O3 satisfaction determination made** (O3 is decomposed only — satisfied/partial/unsatisfied determinations belong to ECOS-C:5 per the commissioning directive, VT-5); **no planning or sequencing recommendations for ECOS-D…I** (RH-8 classification only). Rulings: **C-R1** classification-first throughout; **C-R2** resolution surfaces before any unification question; **C-R3** Single Resolution as interpretive lens only (RH-7 descriptive); **C-R4** classification before implementation; **C-R5** duplication lessons active; **C-R6** owner / host / consumer / authority held as separate classifications in every matrix row — no row collapses them (where owner and host genuinely coincide, the evidence proving the coincidence is recorded in the row); **C-R7** C-2 provenance work untouched; **C-R8** FM-M1/M2/M3 trial posture, no version-header alignment; **C-R9** P-S4–P-S8 re-adopted, none engaged by this read-only unit. Routed-away estates observed as boundary evidence only, never absorbed (plugin architecture → ECOS-D; persistence/memory → ECOS-E per P-6; knowledge sources → ECOS-F; data/flow → ECOS-G; Sutarti/distributed substrate/mesh non-goals; XM8 programme-close discipline unchanged). Read-only — no code, test, spec, grammar, or protected-area writes; suite untouched (static survey — nothing executed).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §10 R-3 stream + **APPROVED WITH AMENDMENTS** rulings C-R1…C-R6 (`DECOR.md` §Governance Rulings). Predecessor evidence: `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md`, `ECOS-C-1-A-RESOLUTION-AUTHORITY-TERMINATION-ANALYSIS.md`, `ECOS-C-1-B-RESOLUTION-CONVERGENCE-REGISTRYHUB-PARTICIPATION-ASSESSMENT.md`, `ECOS-C-2-SEMANTIC-RESOLUTION-MODEL-ASSESSMENT.md`, `ECOS-C-3-TRAIT-RESOLUTION-IDENTITY-FREEZE-ASSESSMENT.md` (all COMPLETE). Commissioning authority act: "ECOS-C:4 — RegistryHub Role & O3 Responsibility Determination" (2026-10-20, session-log §6) with framing ("the last major interpretation unit before O3 assessment"), core question, RH-1…RH-8, evidence-matrix requirements, deliverables D1–D7, verification tests VT-1…VT-5, success condition, ECOS-C:5 handoff. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; exit expectations (b)/(c)/(d) engaged as evidence inputs only — determinations remain authority's at tranche level. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:4`. |
| **Evidence** | §4–§9 below. Every determination carries `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

Predecessor chain: **ECOS-C:1** established *what registry families exist*; **ECOS-C:1:A** established *how authority and termination operate*; **ECOS-C:1:B** established *how resolution paths converge*; **ECOS-C:2** established *what resolution means*; **ECOS-C:3** established *whether trait selection and identity freeze already coexist*. **ECOS-C:4** is the last major interpretation unit before O3 assessment: it determines what RegistryHub already is (responsibility census + non-responsibilities), decomposes O3 into separately assessable responsibilities, maps semantic-domain participation (capabilities / traits / constraints / identity held distinct), assigns freeze-chain ownership, classifies RegistryHub against the Single Resolution lens, and records which findings are dependencies for ECOS-D…I. The purpose is not to determine what RegistryHub could become — it is an evidence-only determination of what RegistryHub already is, leaving ECOS-C:5 able to perform a clause-by-clause O3 posture assessment over decomposed, evidenced responsibilities.

**Core investigation question (verbatim):** "What responsibilities are presently owned, hosted, carried, enforced, or coordinated by RegistryHub, and how do those responsibilities map against O3?"

**Definitions used:**

- **Responsibility** — an evidenced function performed at a surface (composition, carriage, hosting, enforcement, coordination, termination), classified from evidence without inferred ownership.
- **Owner** — the surface that holds the responsibility (creates, defines, or disposes of it).
- **Host** — the surface at which the responsibility executes or is accessed.
- **Consumer** — the surface that uses the responsibility's outcome.
- **Authority** — the contract or governance source under which the responsibility binds.
- **RegistryHub participation** — the evidenced role of the hub in that responsibility (participant / host / carrier / none).
- **Semantic domains (held separate per VT-4):** **Capabilities** — declared-support models consumed as appropriateness evidence; **Traits** — describable properties consumed by trust/precedence/federation/lifecycle evaluation; **Constraints** — policy instruments that narrow candidate space or gate outcomes; **Identity** — the addressing and freeze substrate (keys, hashes, digests).

## 2. Method — Survey Performed (read-only, with locators)

1. **Predecessor consumption:** census (`ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` F1–F11); 1:A RA-1…RA-7 (answers RA-2/RA-6/RA-7 quoted §3); 1:B RC-1…RC-7 (answers RC-5/RC-6/RC-7 quoted §3), entry surfaces E1–E12; ECOS-C:2 SR-1…SR-8 (inputs I1–I15, authority map, lifecycle, flow); ECOS-C:3 TR-1…TR-10 (trait inventory T1–T13, freeze chain, hub census closure).
2. **O3/O8 verbatim extraction:** `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3 (L32–33 — O3 clause set + O8 anchor), §4 (L36–37 — capability objective, "RegistryHub confirmed as the definitive local registry entrypoint" framing), §11 (L111–112 — success criteria (a)–(g)); `programme-completion-model.md` §2 (L21–32 — O3 row, O4/O5/O8/O9 rows).
3. **Hub pipeline read:** `execution/hub.py` L377–417 (`get_entry`: canonicalize → registry lookup → `_assert_entry_valid` → canonical evaluators → enforcement hooks → return; plugin-injected fallback path L395–417 with `BoundaryContext(boundary="runtime_hub_resolution", source="runtime_hub_fallback")`); L419–463 (`_run_entry_enforcement_hooks` — docstring "Central choke point for authoritative enforcement wiring" with X.8.2+…X.8.7+ mapping L420–428; X.9 gate "first authoritative gate" L429–453 with `PermissionError` raise; then `_enforce_entry_governance` L455/L465+, `_enforce_protected_core_identity` L456/L476+, `_enforce_entry_precedence` L457/L514+, `_enforce_entry_lifecycle` L458/L526+, `_enforce_entry_federation` L459/L554+; pipe triple `_enforce_pipe_governance`/`_enforce_pipe_security`/`_enforce_pipe_compatibility` L460–463).
4. **Hub targeted greps (this session):** enforcement defs (`_enforce_entry_governance` L463–467, `_enforce_entry_precedence` L514–518, `_enforce_entry_lifecycle` L526–530, `_enforce_entry_federation` L554–558, `_enforce_protected_core_identity` L476–485); evaluator verbs (`evaluate_scena_creation` L597–601, `evaluate_scena_ingestion_materialization` L639–643, `evaluate_scena_persistence_retrieval` L682–686, `evaluate_scena_execution_envelope` L725–729, `_run_canonical_evaluator_pipeline` L784–788, `_build_registry_resolution_subject` L956–960); cache invalidations (`invalidate_evaluator_cache_for_scena` L867–871, `…_registry_change` L872–876, `…_metadata_change` L877–881, `…_posture_trust_change` L913–917, `…_federated_change` L933–937, `…_lifecycle_state` L941–945); `_pipe_caps` L1625–1629; pipe-execution family L1847–2253 (census consumption); snapshots L2441–2617; provenance chains L2625–2646; boundary diagnostics L2710–2734; typed errors L360–375.
5. **Registration-host probe:** grep `def register\w*\(|def unregister\w*\(|def add_entry|def ingest\w*\(` on `execution/hub.py` — **zero matches** (absence evidence: no registration methods exist on the hub; registration flows directly to category registries, census F5; ECOS-C:2 I2 registration paths).
6. **Freeze-chain reads (ECOS-C:3 locators re-verified where cited):** `runtime/orchestration_surface.py` L8940–8999 (per-stage records + `provider_selection` freeze + outer bundle); L2546–2588 (`ChorusProviderInvocationCanonical` re-freeze + `invocation_hash` + `to_dict` serialization L2578–2588); L11450–11465 (retry consumption); `runtime/admissibility.py` L224–234 (`ProviderSelectionRecord`), L285–300 (`RuntimeAuditRecord`), L1133–1135 (`last_audit_record` engine attribute init), L1310–1314 (audit construction in `evaluate_admissibility`), L1400–1414 (`restart_from_stasis` audit events), L1593–1597 (`_finalize_restart_audit`), L1978–1991 (`_append_audit_events` frozen reconstruction), L2003–2019 (`_refresh_last_provenance_bundle` + `hash_provenance_bundle`), L2327–2344 (`_provider_selection_record`/`_ceiling_state_record`); `runtime/replay_harness.py` L216–220 and L479–483 (replay consumes `governance.engine.last_audit_record`), L518–531 (`governance_outcome_from_replay`), L534–562 (re-derivation with `selected_*` UNSET), L673–677 (`_provider_defaults` reads audit `provider_selection`); `persona/capability_resolution.py` L15–16, L73–94, L450–453.
7. **Persistence probe:** package grep `persist_to_store` — single site `scena/registry.py` L376–380 ("Serialize the HOT-tier scena and write it to the given persistence store") — durable persistence lives at registry level, ECOS-E boundary (P-6 routing).
8. **Tranche-map read:** `.fugue/state/tranche-map.md` L21–22 (state header), L100–123 (ECOS-D "Plugin Formalisation & Architecture — 1st Pass" deps ECOS-A/B/C; ECOS-E "Provider Expansion: Cognition & Memory" deps ECOS-D; ECOS-F "Provider Expansion: Knowledge & Content" deps ECOS-D; ECOS-G "Provider Expansion: Data & Flow" deps ECOS-D; ECOS-H "Provider Expansion: Identity & Trust" deps ECOS-D; ECOS-I 2nd pass), L132–133 (opening rules), L144–149 (confidence).
9. **Predecessor answer extraction (verbatim, §3):** 1:A §4.3/§4.7/§4.8 (RA-2, RA-6, RA-7); 1:B §4.5/§4.6/§4.7 (RC-5, RC-6, RC-7).

## 3. Recorded Baseline Expectations (verbatim basis)

> "What responsibilities are presently owned, hosted, carried, enforced, or coordinated by RegistryHub, and how do those responsibilities map against O3?" — commissioning directive core question (session-log §6, 2026-10-20).

> "I would frame C:4 very deliberately as the last major interpretation unit before O3 assessment. The purpose is not to determine what RegistryHub should become. The purpose is to determine what RegistryHub already is, what O3 responsibilities already exist elsewhere, and whether RegistryHub is the owner, host, carrier, convergence point, or enforcement surface for those responsibilities." — commissioning directive framing (session-log §6).

> "The outcome of ECOS-C:4 should leave ECOS-C:5 able to perform a clause-by-clause O3 posture assessment using decomposed, evidenced responsibilities rather than a single undifferentiated O3 statement." — commissioning directive, ECOS-C:5 handoff.

> O3: **"One deterministic registry hub — registry family unified; semantic (capability-aware) resolution; RegistryHub as the definitive local registry entrypoint for a singular chorais instance; canonical registry layer serving blueprints, providers, capabilities, extensions"** (`SUCCESSOR_TRANCHE_CHARTER.md` §3 L32–33; `programme-completion-model.md` §2). O8 (anchored in ECOS-C consolidation, not part of O3): **"Unified ecosystem discovery model — one model across local, registry, provider, capability, blueprint, extension discovery"** (charter §3; completion model §2).

> RC-5: "RegistryHub is best classified as a **composite responsibility** surface: category-registry composition + resolution-enforcement pipeline host + X.9 choke point + termination/unwrap + convergence target." — 1:B §4.5.

> RC-6: "authoritative resolution becomes binding at a **combination** of layered points — registration-time guards (category level), evaluator/arbitration gates, and the X.9 enforcement-hook set as the last retrieval-time rejection-capable gate in the hub pipeline, with arbitration as the binding gate at the coercion boundary." — 1:B §4.6.

> RC-7: "the evidence supports the structure *multiple entrypoints → shared contracts → shared trust/precedence → shared pipeline → deterministic outcome* for the hub-mediated estate, with the chord stdlib domain participating via governed handoff and the legacy estate via governed coercion. Alternative structures (competing authoritative resolution models) are not evidenced." — 1:B §4.7.

> RA-2: "success terminates at a `RegistryEntry` (metadata) or an adapter instance (runtime object) via `_unwrap_adapter`; failure terminates through typed exceptions (`NotFound` family, `EvaluatorPipelineBlockedError`, `PermissionError` family from X.9 hooks, `PrecedenceError`). Every evidenced termination is typed." — 1:A §4.3.

> RA-6: "no. RegistryHub mediates the evidenced runtime capability-resolution composition, but four evidenced surfaces resolve authoritative content outside hub accessors (legacy engine backend path; chord stdlib domain; CLI RegistryLoader primary path; `_CliScenaRegistry`). Mediation coverage is broad but not total." — 1:A §4.7.

> RA-7: "no competing authoritative resolution path is evidenced. Every apparent multiple tested under C-R5 resolved as governed handoff, deprecation-with-shim, or shadow-mode acceptance." — 1:A §4.8.

## 4. Findings — RH-1 … RH-8

### 4.1 RH-1 — RegistryHub Responsibility Census (D1)

Directive candidate-classification disposition first, then the full evidence matrix. Evidence only; no inferred ownership.

**Candidate-classification disposition (13 directive candidates):**

| Directive candidate | Disposition | Evidence pointer |
|---|---|---|
| Composition | Evidenced | H1 (composition surface) |
| Metadata carrier | Evidenced | H3 |
| Contract host | Evidenced (access host for entry-carried contracts; contracts originate at registration) | H3 |
| Trust participant | Evidenced (consumer/enforcer; trust attach is NOT at the hub — discovery-gate theatre per 1:B OBS-B1) | H5, H6 |
| Precedence participant | Evidenced | H6 |
| Enforcement participant | Evidenced | H5 |
| Resolution participant | Evidenced | H2, H4 |
| Resolution host | Evidenced (host of the hub-mediated resolution pipeline) | H4 |
| Identity participant | Evidenced (identity-keyed access host; NOT identity authority, NOT freeze owner) | H2 |
| Audit participant | Evidenced (trace retention + diagnostic sinks; runtime audit-record ownership is elsewhere — RH-6) | H10, H11 |
| Freeze participant | **Not evidenced** (selection freeze owned by orchestration/admissibility/persona — RH-6; hub snapshots are timestamped captures, a distinct function) | D2 row F8 |
| Convergence participant | Evidenced (hub-mediated estate; chord stdlib via governed handoff, legacy via governed coercion) | H12 |
| Termination participant | Evidenced | H13 |

**Evidence matrix (columns per directive; owner/host/authority never collapsed):**

| # | Responsibility | Evidenced | Owner | Host | Consumer | Authority | RegistryHub participation | Locator |
|---|---|---|---|---|---|---|---|---|
| H1 | Category-registry composition incl. plugin-injected categories | KNOWN | `RuntimeRegistryHub` (holds `_registries`; plugin injection via `RegistryProvider`) | Hub instance | Runtime, orchestration, CLI, cognition inspection | Hub class structure (code-defined composition) | **Composition surface (is the composition point)** | `execution/hub.py` L2342–2346 (`get_registry`), L2372–2405 (category properties), L2406–2410 (`categories()` "including plugin-injected ones"), L2411–2419 |
| H2 | Identity-keyed entry access | KNOWN | Category registries (storage, `registry/base_registry.py` L192–246) + hub access facade | Hub (`get_entry`, typed accessors, `get_scena(run_id)`, `get_registry(category)`) | All hub-mediated resolution; CLI; cognition | Canonical registry contract (validation at access) | **Identity access host** | `execution/hub.py` L377–417, L2325–2346; `execution/runtime_registry.py` L9–20 |
| H3 | Entry-metadata transport + contract access hosting | KNOWN | `BaseCategoryRegistry` entries (`metadata_extensions`) | Hub accessors + contract getters (L2431–2546) | Evaluators, enforcement hooks, domain machineries, CLI | Canonical contract mandatory domains (registration-time, ECOS-C:2 I2) | **Metadata carrier + contract-access host** | `execution/hub.py` L2431–2546; `registry/base_registry.py` L104–114 |
| H4 | Canonical evaluator pipeline hosting (X.8.2 six evaluators; resolution-subject construction; scena-lifecycle evaluation verbs) | KNOWN | Evaluator modules (`execution/evaluators/*`; order `pipeline.py` L54–61) | Hub (`_run_canonical_evaluators_for_registry_entry` at `get_entry` L384–391/L408–415; `_run_canonical_evaluator_pipeline` L784–788; `_build_registry_resolution_subject` L956–960; `evaluate_scena_creation` L597–601, `…ingestion_materialization` L639–643, `…persistence_retrieval` L682–686, `…execution_envelope` L725–729) | Every hub-mediated entry resolution; scena lifecycle gates | Canonical evaluator order (X.8.2 contract) | **Evaluation host (pipeline hosted at the hub)** | `execution/hub.py` L377–417, L597–729, L784–788, L956–960 |
| H5 | Enforcement choke point (X.9 gate + entry enforcement family + pipe triple) | KNOWN | Hub enforcement methods (code-owned); X.9 gate mechanism | Hub (`_run_entry_enforcement_hooks` L419–463) | Every hub-mediated entry retrieval (callers receive typed outcomes) | Entry contract metadata (governance/precedence/shim/federation/protection contracts) | **Enforcement host** ("Central choke point for authoritative enforcement wiring" L420; X.9 "first authoritative gate" L429–453; five enforce methods L455–459 + defs L463–558; pipe triple L460–463) | `execution/hub.py` L419–463, L463–558 |
| H6 | Precedence participation | KNOWN | Precedence contract (`registry_precedence_overlay_contract.py` L17–63) + `PrecedenceEvaluator` | Hub pipeline (evaluator stage) + `_enforce_entry_precedence` L514–518 | Resolution arbitration; candidate ordering | X.8.6.5 six-layer deterministic contract (ECOS-C:2 I6) | **Evaluation host + enforcement host** (not the precedence authority) | `execution/hub.py` L514–518; ECOS-C:2 I6 |
| H7 | Pipe execution routing (pipes + chains) | KNOWN | Hub (methods defined and executed on the hub class — owner/host coincidence evidenced) | Hub | Scena runtime, pipe-chain consumers | Pipe capability contract + pipe governance/security/compatibility enforcement | **Execution-routing host** | `execution/hub.py` L1847–1851 (`execute_pipe`), L1907–1911, L1925–1933 (`get_chain`), L1977–1981, L2080–2084, L2145–2149, L2249–2253 (`optimize_chain`); `_pipe_caps` L1625–1629 |
| H8 | Scena provenance-chain record/lookup | KNOWN | Hub | Hub in-memory store (`ScenaProvenanceNotFoundError` L363–368) | Replay, audit, inspection surfaces | Provenance contract metadata | **Provenance host (in-memory)** | `execution/hub.py` L2625–2646 |
| H9 | Snapshot capture (runtime/provider/memory/persona/cluster/scena) | KNOWN | Hub | Hub in-memory snapshot cache (`SnapshotNotFoundError` L370–375) | Inspection surfaces (CLI/cognition) | Snapshot shape validation (`_assert_snapshot_shape` L2613–2617); capture is `datetime.now`-timestamped — a capture function, distinct from selection freeze | **Snapshot host** | `execution/hub.py` L2441–2617 (builders L2459–2546, `_build_snapshot` L2576+ timestamp, `get_snapshot` L2600–2604) |
| H10 | Cache coordination + evaluator-trace retention | KNOWN | Hub (evaluator cache, runtime cache, `evaluator_traces`) | Hub | Evaluation consistency across six invalidation dimensions; trace inspection | Cache fingerprint contracts (`canonical_hash`, `canonical_runtime_cache_fingerprint`) | **Cache/lifecycle coordinator + trace-retention host** | `execution/hub.py` L867–871 (scena), L872–876 (registry), L877–881 (metadata), L913–917 (posture-trust), L933–937 (federated), L941–945 (lifecycle state); `_snapshot_evaluator_results` L2675–2683 |
| H11 | Boundary diagnostics aggregation | KNOWN | Hub | Hub | Diagnostics/inspection consumers | Typed `BoundaryDiagnostic` contract | **Diagnostics host** (incl. X.9 diagnostic sink L437–449) | `execution/hub.py` L2710–2734 |
| H12 | Resolution convergence target (hub-mediated estate) | KNOWN | Hub-mediated resolution composition (1:B RC-2/RC-7) | Hub | Runtime capability resolution | Shared contracts → shared trust/precedence → shared pipeline (RC-7) | **Convergence participant** (chord stdlib via governed handoff; legacy via governed coercion — not total mediation, RA-6) | 1:B §4.2, §4.7; `execution/hub.py` L377–463 |
| H13 | Typed termination surface | KNOWN | Hub pipeline + registries | Hub | Callers (runtime, orchestration, CLI) | Typed-exception contract (NotFound family, `EvaluatorPipelineBlockedError`, `PermissionError`, `PrecedenceError`) | **Termination participant** | 1:A §4.3 (RA-2); `execution/hub.py` L377–463, L360–375 (typed error classes) |

**Answer RH-1 — KNOWN:** thirteen evidenced responsibility clusters; twelve of the directive's thirteen candidate classifications are evidenced at the hub (freeze participation is not — it moves to the non-responsibility matrix). Owner, host, consumer, and authority are recorded separately per row; the only owner/host coincidence (H7 pipe execution) carries its evidence in-row.

### 4.2 RH-2 — RegistryHub Non-Responsibilities (D2)

Responsibilities explicitly NOT evidenced at RegistryHub. Absence is evidence. All rows KNOWN (absence) with the evidence boundary.

| # | Non-responsibility | Absence evidence | Locator |
|---|---|---|---|
| F1 | Trait selection (traits→identity) | No traits→identity verb in the closed 100-definition hub census; `RuntimeRegistry` protocol is `get`/`list`/`capabilities` — all identity-keyed | ECOS-C:3 §4.7 + §2 item 2; `execution/runtime_registry.py` L9–20 |
| F2 | Capability ranking at lookup time | None located at any lookup surface (selection is domain-distributed) | U-C2-1 (ECOS-C:2 §7); ECOS-C:3 §4.4 |
| F3 | Persona capability resolution | Owned by `PersonaCapabilityResolutionEngine` (inference, graph walk, binding); hub participates only as metadata carrier | `persona/capability_resolution.py` L157–266, L268–410; ECOS-C:3 §4.4 |
| F4 | Provider selection | Owned by the orchestration named-phase chain + admissibility fallback; hub supplies registry policy inputs (I11) but performs no selection | `runtime/orchestration_surface.py` L8766–8830; `runtime/admissibility.py` L439–480; ECOS-C:2 I11 |
| F5 | Dependency arbitration | No dependency grammar or arbiter located; stage `depends_on` is validated in the scena domain, not the hub | ECOS-C:3 §4.9 + §2 item 8; `runtime/scena_executor.py` L562–566 |
| F6 | Requirement matching (`required_capabilities`/`required_tool_capabilities`) | Consumed in provider-selection/admissibility domains; no hub-side requirement matcher located | `runtime/admissibility.py` L452–454; ECOS-C:2 I8 |
| F7 | Trait expression evaluation | The pipeline evaluates contract compliance on entries; no trait-expression language exists anywhere (ECOS-C:3 TR-9); hub evaluates nothing trait-expressional | ECOS-C:3 §4.9; `execution/hub.py` L377–463 (contract evaluation only) |
| F8 | Selection freeze (identity freeze of runtime selections) | Freeze chain owned by orchestration (`_freeze_mapping` L8967–8999; `ChorusProviderInvocationCanonical` L2559–2565) and persona (`CapabilityLineage` digest L80–94); hub snapshots are `datetime.now`-timestamped captures — a different function, recorded as distinct | ECOS-C:3 §4.5; `execution/hub.py` L2576+ (timestamp) |
| F9 | Registration hosting | Zero `register`/`unregister`/`add_entry`/`ingest` definitions on the hub (grep §2 item 5); registration flows directly to category registries (mandatory domains enforced at registration, ECOS-C:2 I2) | Grep §2 item 5 (zero matches); census F5 |

**Answer RH-2 — KNOWN (absence evidence):** nine responsibility families are explicitly not evidenced at the hub. The hub's role boundary is: carry, host evaluation/enforcement, compose, route pipe execution, retain traces/snapshots/provenance, terminate typed — not select, not rank, not resolve traits, not freeze selections, not host registration.

### 4.3 RH-3 — O3 Responsibility Decomposition (D3)

O3 decomposed into separately assessable responsibilities — **definitions only; no assessment** (VT-5: no satisfied/partial/unsatisfied language; assessment belongs to ECOS-C:5). The decomposition preserves the O3 clause order and adds the charter §11 criterion mapping as evidence pointers for ECOS-C:5.

| ID | O3 responsibility (decomposed) | Source clause (verbatim basis) | Charter §11 criterion mapping | Assessment status |
|---|---|---|---|---|
| O3-R1 | **Registry-family unification** — the registry estate constitutes one family under one coherent structure | "registry family unified" (charter §3; completion model §2) | (a) authority/ownership/competition classification recorded on evidence | Decomposed — not assessed here |
| O3-R2 | **Deterministic registry behaviour** — registry resolution behaviour is deterministic (typed termination; identity-then-validate substrate; no silent fallback) | "One deterministic registry hub" (charter §3) | (b) one deterministic resolution model — no competing authoritative resolution paths | Decomposed — not assessed here |
| O3-R3 | **Semantic (capability-aware) resolution** — resolution consumes capability/semantic information (capabilities, traits, constraints as separate domains per RH-4) | "semantic (capability-aware) resolution" (charter §3) | (d) semantic resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/` | Decomposed — not assessed here |
| O3-R4 | **RegistryHub definitive-local-entrypoint status** — RegistryHub as the definitive local registry entrypoint for a singular chorais instance ("confirmed" framing in charter §4) | "RegistryHub as the definitive local registry entrypoint for a singular chorais instance" (charter §3; §4) | (c) RegistryHub evidenced as the definitive local registry entrypoint | Decomposed — not assessed here |
| O3-R5 | **Canonical registry layer** — a canonical registry layer serving blueprints, providers, capabilities, extensions | "canonical registry layer serving blueprints, providers, capabilities, extensions" (charter §3) | (a) + (g) (classification recorded; no hidden compatibility architecture) | Decomposed — not assessed here |

**O8 linkage (recorded separately — O8 is not an O3 clause):** "Unified ecosystem discovery model — one model across local, registry, provider, capability, blueprint, extension discovery" is anchored in ECOS-C consolidation (charter §3 L32–33; completion model §2 L29) with criterion (AC4 posture verified at tranche level, charter §11). Recorded as a linkage note for ECOS-C:5; not folded into the O3 decomposition.

**Evidence inputs already recorded for each responsibility (predecessor bank):** O3-R1 ← census F1–F11; O3-R2 ← 1:A RA-2 (typed termination), RA-7 (no competing paths), 1:B RC-7; O3-R3 ← ECOS-C:2 SR-1/SR-3/SR-8 (Partially Evidenced at work-unit level), ECOS-C:3 TR-4/TR-5; O3-R4 ← 1:A RA-6 (broad but not total mediation; four surfaces resolve outside hub accessors), 1:B RC-5 (composite responsibility), RH-1 matrix; O3-R5 ← canonical contracts (census F4; ECOS-C:2 I2 mandatory domains; 8-value `RegistryCategory`).

**Answer RH-3 — KNOWN (decomposition only):** five assessable O3 responsibilities (O3-R1…O3-R5) with definitions, clause sources, criterion mappings, and evidence inputs; zero posture determinations recorded (VT-5 honored).

### 4.4 RH-4 — Semantic Participation Map (D4)

Where semantic information originates, travels, is interpreted, and is enforced — with **capabilities, traits, constraints, and identity held as separate domains** (VT-4). Consumption basis: ECOS-C:2 (I1–I15, SR-4, SR-7) and ECOS-C:3 (TR-3, TR-4, TR-7). All rows KNOWN.

| Domain | Origin (producer) | Travel (carrier) | Interpretation (interpreter/arbitrator) | Enforcement (enforcer) | RegistryHub participation |
|---|---|---|---|---|---|
| **Capabilities** (declared-support models — 10 classes, 35 sites) | Backend declarations + registration paths (ECOS-C:2 I1); persona seven-source inference (I13) | `metadata_extensions` via hub `get_entry` + capability-contract getters; `RuntimeContext`; IR surfaces | CompatibilityEvaluator; provider named-phase selection; admissibility nine checks; persona binding (ECOS-C:2 SR-4) | Evaluator BLOCK; `_pipe_caps` streaming rejection (`execution/hub.py` L1625–1629); nine capability checks (`runtime/admissibility.py` L395–435) | **Carrier + evaluation host + enforcement host** (pipe triple L460–463); NOT a capability selector (D2 F1/F4) |
| **Traits** (trust, posture, federation, lifecycle, namespace, version, provenance, security, ordering — T1–T13) | Registration + discovery-gate trust attach (1:B OBS-B1); governance/safety configs (`SafetyPostureCanonical` construction `runtime/orchestration_surface.py` L15143–15153) | Same carrier path (contract getters L2431–2546); hub trait-extraction helpers feed evaluation (`_posture_from_entry`, `_security_level_from_entry`, `_workspace_id_from_entry` — ECOS-C:3 §4.7) | SecurityEvaluator (`_TRUST_RANK`); FederationEvaluator; PrecedenceEvaluator; lifecycle blocking in CompatibilityEvaluator | `_enforce_entry_lifecycle` L526–530; `_enforce_entry_federation` L554–558; evaluator BLOCK | **Carrier + extraction + evaluation/enforcement host**; NOT a trait selector (D2 F1) |
| **Constraints** (governance postures/allow-lists; forbidden sets; ceilings; X.9 schema checks) | `GovernancePolicy` static config; workspace policy source (ECOS-C:2 I7); safety-posture canonical (T5) | Governance/protection/shim contracts on entries; `RuntimeGovernanceEnvelope`; canonical bundles | GovernanceEvaluator (posture gates); X.9 schema checks | X.9 gate — "first authoritative gate" with `PermissionError` raise (`execution/hub.py` L429–453); evaluator BLOCK; coercion `RuntimeError` | **Enforcement host** (X.9 choke point + governance/protected-core enforcement L455–456/L465–485) |
| **Identity** (name@version keys, run_id, execution_id, lineage_digest, invocation_hash) | Registration (names/versions); scena machinery (run_id canonical key, ADR-0058); admissibility (uuid5 execution_id, GRE-01 — `runtime/admissibility.py` L2304–2308); persona (sha256 lineage digest — `persona/capability_resolution.py` L15–16, L73–94); orchestration (`invocation_hash` L2566–2576) | Registry keys; frozen canonical bundles (`to_dict` L2578–2588); audit records (`RuntimeAuditRecord` L290–300) | Identity-then-validate substrate (ECOS-C:2 SR-1); freeze binds selection→identity (ECOS-C:3 TR-5) | Typed termination on miss (`KeyError` family; 1:A RA-2); freeze/audit integrity (hash-addressed records) | **Identity access host** (`get_entry`/typed accessors; `get_scena(run_id)` L2325–2329; provenance-chain lookup by run_id L2625–2646); NOT a freeze owner (D2 F8) |

**Domain-distinction record (VT-4):** capabilities are appropriateness evidence about declared support; traits are describable properties consumed by trust/precedence/federation/lifecycle evaluation; constraints are policy instruments that narrow or gate; identity is the addressing and freeze substrate. No domain is collapsed into another: the same hub surface may carry all four while playing a different participation role per domain (carrier for capabilities/traits, enforcement host for constraints, access host for identity).

**Answer RH-4 — KNOWN:** four semantic domains mapped origin → travel → interpretation → enforcement with per-domain hub participation; domains never collapsed.

### 4.5 RH-5 — Trait Resolution Ownership

Which surfaces currently own trait production, transport, consumption, enforcement, and freezing. Owner/Host/Consumer/Authority held separate (C-R6); hub participation per row. All rows KNOWN.

| Trait stage | Owner | Host | Consumer | Authority | RegistryHub participation |
|---|---|---|---|---|---|
| Trait production | Backends + registration paths (capability/trust/governance/provenance metadata); persona inference engine; governance/safety config builders | Category registries + entry metadata; persona domain; orchestration config surfaces | Resolution machinery (via transport) | Canonical contract (mandatory domains at registration) | **None** — hub receives produced metadata (D2: not a producer; registration-host absence F9) |
| Trait transport | `BaseCategoryRegistry` + hub access facade | Hub `get_entry` + contract getters (L2431–2546) | Evaluators; enforcement hooks; domain machineries; CLI | Canonical contract | **Primary carrier** (H3) |
| Trait consumption | Evaluator modules; persona/provider-selection/admissibility engines | Hub pipeline (evaluators hosted at hub) + domain surfaces | Resolution decisions (appropriateness, ordering, gating) | Evaluator contracts (X.8.2 order; posture/trust ranks) | **Consumption host** (hosts evaluator consumption); NOT a direct selector (D2 F1–F4) |
| Trait enforcement | Hub enforcement methods + evaluator BLOCK + X.9 gate | Hub (`_run_entry_enforcement_hooks` L419–463) | Callers (typed outcomes) | Entry contract metadata | **Enforcement host** (H5) |
| Trait freezing | Orchestration (`_freeze_mapping` `runtime/orchestration_surface.py` L8967–8999; `ChorusProviderInvocationCanonical.__post_init__` L2559–2565) + persona (`CapabilityLineage.__post_init__` `persona/capability_resolution.py` L80–94) | Orchestration/persona surfaces | Replay, audit, retry consumption (L11460–11462) | Deterministic-selection contracts (C.17 bundle; GRE-01; `"selection_profile": "deterministic.lexical"` L450–453) | **None evidenced** (D2 F8 — absence) |

**Answer RH-5 — KNOWN:** trait ownership is distributed — production at registration/backend/persona/config surfaces; transport primarily through the hub; consumption hosted at the hub pipeline but decided in domain engines; enforcement hosted at the hub; freezing owned entirely outside the hub.

### 4.6 RH-6 — Identity Freeze Ownership (D5)

Freeze-chain ownership map — Selection → Freeze → Persistence → Audit → Replay → Recovery — with owner/host/consumer/authority separate per C-R6. Consumption basis: ECOS-C:3 TR-5. All rows KNOWN unless labelled.

| Chain stage | Owner | Host | Consumer | Authority | RegistryHub participation |
|---|---|---|---|---|---|
| Selection | Orchestration named-phase chain (provider); persona binding (capability); admissibility first-allowed fallback (envelope) | `runtime/orchestration_surface.py` L8766–8830; `persona/capability_resolution.py` L393–410; `runtime/admissibility.py` L439–480 | Freeze stage | Named-phase order; deterministic.lexical; first-allowed contract | **None** — supplies registry policy input only (ECOS-C:2 I11) |
| Freeze | Orchestration (`_freeze_mapping` + `ChorusProviderInvocationCanonical`) + persona (`CapabilityLineage` digest) | `runtime/orchestration_surface.py` L8967–8999, L2559–2565; `persona/capability_resolution.py` L80–94 | Persistence, audit, replay | Deterministic canonical bundle contracts (C.17; GRE-01) | **None evidenced** (absence — D2 F8) |
| Persistence | Canonical serialization (`to_dict` L2578–2588); hub in-memory provenance/snapshot stores; `ScenaRegistry.persist_to_store` (durable, HOT-tier scena) | Orchestration (serialized payload); `execution/hub.py` L2625–2646 (provenance), L2441–2617 (snapshots); `scena/registry.py` L376–380 (store) | Replay, recovery, inspection | Provenance-bundle hashing (`hash_provenance_bundle`, `runtime/admissibility.py` L2003–2019) | **In-memory provenance + snapshot host**; durable persistence NOT hub-owned (single `persist_to_store` site at registry level — ECOS-E boundary, P-6) |
| Audit | `RuntimeAdmissibilityEngine` (constructs/reconstructs `RuntimeAuditRecord`) | Engine attribute `last_audit_record` (`runtime/admissibility.py` L1133–1135; construction L1310–1314; `_append_audit_events` L1978–1991; provenance refresh L2003–2019) | `ReplayOrchestrator.run` (`runtime/replay_harness.py` L216–220, L479–483); `_provider_defaults` L673–677 | RGE / governance envelope | **None direct** — hub-retained evaluator traces (H10) are a separate artefact family from the runtime audit record |
| Replay | `ReplayOrchestrator` + re-derivation machinery | `runtime/replay_harness.py` L534–562 (re-derivation with `selected_*` UNSET); equivalence L518–531 | Governance outcome (`approve`/`reject_or_escalate`) | X7R replay-sealing evaluator; `governance_outcome_from_replay` threshold 0.85 | **None** |
| Recovery | Engine restart surfaces | `runtime/admissibility.py` L1400–1414 (`restart_from_stasis`), L1593–1597 (`_finalize_restart_audit`) | Post-restart execution | Restart-audit contract | **None** — recovery depth remains thin (U-C1B-1 carried) |

**Answer RH-6 — KNOWN:** every freeze-chain stage is owned outside the hub (orchestration, persona, admissibility engine, replay harness, scena registry); the hub's sole evidenced participation is in-memory provenance-chain and snapshot hosting within the persistence stage. Durable persistence is a registry-level function (ECOS-E boundary). Freeze ownership per C-R6: owner/host/consumer/authority recorded separately per stage — no collapse.

### 4.7 RH-7 — Single Resolution Classification (D6)

RegistryHub classified against the directive's role list, using Single Resolution purely as an interpretive lens (C-R3). Evidence-only; no designation, no recommendation, no promotion. Basis: 1:B RC-5/RC-6/RC-7, 1:A RA-2/RA-6/RA-7, and the RH-1 matrix.

| Directive role | Classification | Evidence |
|---|---|---|
| Convergence point | **Evidenced** (for the hub-mediated estate) | 1:B RC-7 (multiple entrypoints → shared contracts → shared trust/precedence → shared pipeline → deterministic outcome); chord stdlib via governed handoff, legacy via governed coercion; mediation broad but not total (RA-6) |
| Composition surface | **Evidenced** | H1 (composition incl. plugin-injected categories) |
| Resolution participant | **Evidenced** | H2/H4 (identity-keyed access + hosted evaluator pipeline) |
| Resolution authority | **Not evidenced** | Binding occurs at a combination of layered points (RC-6) — registration guards, evaluator/arbitration gates, X.9 hooks; no single authority surface located; hub hosts but does not own the binding authority |
| Resolution host | **Evidenced** (hub-mediated pipeline) | H4; 1:B RC-4 (partially shared model — hub-mediated runtime resolution is the shared model; stdlib participates via governed handoff) |
| Trust authority host | **Not evidenced** | Trust attach at the discovery gate (1:B OBS-B1); trust evaluation in SecurityEvaluator; hub enforces the federation contract (`_enforce_entry_federation` L554–558) — an enforcement host role, not trust authority |
| Precedence authority host | **Not evidenced** | Precedence authority lives in the contract + evaluator (X.8.6.5; `PrecedenceRule` layers); hub enforces (`_enforce_entry_precedence` L514–518) — enforcement, not authority |
| Enforcement host | **Evidenced** | H5 (X.9 choke point + five enforce methods + pipe triple); RC-6 ("X.9 enforcement-hook set as the last retrieval-time rejection-capable gate in the hub pipeline") |
| Identity authority | **Not evidenced** | Identity substrate owned by registries + canonical contract (validation at registration); hub is the access host (H2); freeze/execution identity owned by admissibility/persona/orchestration (RH-6) |
| Termination surface | **Evidenced** | 1:A RA-2 (typed success/failure termination in the hub chain) |

**Answer RH-7 — KNOWN (classification only):** RegistryHub classifies as convergence point + composition surface + resolution participant + resolution host + enforcement host + termination surface; resolution authority, trust authority host, precedence authority host, and identity authority are not evidenced — those authorities live in contracts, evaluators, registration guards, and the freeze-chain domains. This is the RC-5 composite-responsibility classification refined to the directive's role list; no designation is made and no role is promoted.

### 4.8 RH-8 — Future-Tranche Dependency Analysis (D7)

Which ECOS-C:4 findings are dependencies for ECOS-D…I. Classification only — no planning, no sequencing. Tranche frame: `.fugue/state/tranche-map.md` L100–123 (ECOS-D deps ECOS-A/B/C; ECOS-E/F/G/H deps ECOS-D; ECOS-I deps E–H). All rows KNOWN.

| Tranche | Frame (tranche map) | ECOS-C:4 findings it consumes | Classification |
|---|---|---|---|
| ECOS-D — Plugin Formalisation & Architecture (1st pass) | "Plugin Formalisation & Architecture — 1st Pass", deps ECOS-A/B/C (L101–102); charter §7: "ECOS-C consolidates registries; it does not draft the plugin architecture" | Plugin-injected category mechanism (H1, `categories()` L2406–2410); load order stdlib→plugins→workspace (census F6); precedence layers incl. workspace overlay + plugin override (census F3; ECOS-C:2 I6); registration ingestion paths (F9 absence at hub — registration is registry-side); entry-surface census E1–E12 (1:B); CLI Mode B routed item (charter §7) | Dependency findings present — recorded for consumption |
| ECOS-E — Provider Expansion: Cognition & Memory | deps ECOS-D (L103–104); P-6 routed here (charter §7) | Durable-persistence boundary (single `persist_to_store` site, `scena/registry.py` L376–380); in-memory-only hub stores (H8/H9 — provenance chains, snapshots); recovery depth (U-C1B-1); freeze-chain persistence linkage (RH-6 persistence/audit rows); P-6 versioning stubs (routed) | Dependency findings present — recorded for consumption |
| ECOS-F — Provider Expansion: Knowledge & Content | deps ECOS-D (L105–106) | Knowledge-source absence finding (ECOS-C:3 TR-1 S12, U-C3-1 — no knowledge-source registry surface located); registry-category extension mechanism (H1 — plugin-injected categories as the structural intake point for new domains) | Dependency findings present — recorded for consumption |
| ECOS-G — Provider Expansion: Data & Flow | deps ECOS-D (L107–108) | Pipe execution-routing family (H7, L1847–2253); pipe capability contracts + streaming checks (`_pipe_caps` L1625–1629); ingress/governor registries (ECOS-C:3 S8/S9); chain execution semantics (linear/branching/conditional, L2080–2149) | Dependency findings present — recorded for consumption |
| ECOS-H — Provider Expansion: Identity & Trust | deps ECOS-D (L109–110) | Trust/federation enforcement surfaces (`_enforce_entry_federation` L554–558; SecurityEvaluator/FederationEvaluator); identity access host boundary (H2; identity authority NOT at hub — RH-7) | Dependency findings present — recorded for consumption |

**Answer RH-8 — KNOWN (classification only):** every downstream tranche consumes a defined subset of this record's matrices; no planning or sequencing recommendation is made, and no routed surface is absorbed.

## 5. Deliverables Index (D1–D7)

| Deliverable | Location in this record |
|---|---|
| D1 — RegistryHub Responsibility Matrix | §4.1 (candidate disposition + 13-row evidence matrix) |
| D2 — RegistryHub Non-Responsibility Matrix | §4.2 (nine absence rows F1–F9) |
| D3 — O3 Responsibility Decomposition | §4.3 (O3-R1…O3-R5 + O8 linkage note) |
| D4 — Semantic Participation Map | §4.4 (capabilities / traits / constraints / identity held distinct) |
| D5 — Freeze Ownership Map | §4.6 (selection → freeze → persistence → audit → replay → recovery) |
| D6 — RegistryHub Classification | §4.7 (role list classified, evidence-only) |
| D7 — Future-Tranche Dependency Matrix | §4.8 (ECOS-D/E/F/G/H consumption sets) |

## 6. Verification Tests (VT-1 … VT-5)

| VT | Requirement | Method | Result |
|---|---|---|---|
| VT-1 | No recommendation language; no "should"; no "must"; no preferred future architecture | Full-record audit: the only "should" occurrences are inside verbatim authority quotes (§3 directive framing "what RegistryHub should become"; §3 ECOS-C:5 handoff "should leave ECOS-C:5 able"); zero "must" occurrences; zero recommendation predicates outside negations ("no architectural recommendation made", §7 zero-recommendations statement, §8 wording-audit row) | PASS |
| VT-2 | No trait schema; no dependency grammar; no query language; no RegistryHub enhancement proposal; no ADR content | §4–§5 inspected: classification tables only — no schema block, no grammar block, no query-language definition, no enhancement proposal, no ADR text | PASS |
| VT-3 | Owner / host / consumer / authority remain independently classified | Every D1 row (H1–H13) and every D5 row fills each column separately; the single owner/host coincidence (H7) carries its evidence in-row; no row merges columns | PASS |
| VT-4 | Capabilities / traits / constraints / identity never collapsed into a single semantic domain | §4.4 maps four separate domains with distinct origin/travel/interpretation/enforcement rows plus an explicit domain-distinction record; §4.5 separates trait stages; §4.6 separates identity-freeze stages | PASS |
| VT-5 | O3 only decomposed — no satisfied/partial/unsatisfied determinations (those belong to ECOS-C:5) | §4.3 records definitions, sources, criterion mappings, and evidence inputs only; "Assessment status" column reads "Decomposed — not assessed here" for every row; no posture language anywhere in the record | PASS |

## 7. Success Condition Check (directive)

| Directive question | Recorded answer | Recommendation made? |
|---|---|---|
| What is RegistryHub? | A composite responsibility surface: composition point, identity-access host, metadata/contract carrier, evaluation host (six-evaluator pipeline + scena-lifecycle verbs), enforcement host (X.9 choke point + entry family + pipe triple), precedence/trust enforcement participant, pipe execution-routing host, in-memory provenance/snapshot host, cache/trace coordinator, diagnostics host, convergence participant, typed termination surface (§4.1, §4.7) | No |
| What is RegistryHub not? | Not a trait selector, capability ranker, persona-capability resolver, provider selector, dependency arbitrator, requirement matcher, trait-expression evaluator, selection freezer, or registration host; not a resolution/trust/precedence/identity authority (§4.2, §4.7) | No |
| Which O3 responsibilities already exist? | Evidence inputs recorded per decomposed responsibility: family classification (census), deterministic typed behaviour (RA-2/RA-7), capability-aware machinery (ECOS-C:2/3), hub composition/enforcement/convergence (RC-5/RC-6; §4.1), canonical contract layer (F4/I2) — §4.3 evidence-inputs row | No |
| Which O3 responsibilities belong elsewhere? | Resolution binding authority (combination of registration guards, evaluator gates, X.9 hooks — RC-6); trust attach (discovery gate); freeze ownership (orchestration/admissibility/persona); durable persistence (registry-level, ECOS-E); trait selection (domain engines) — §4.5–§4.7 | No |
| Where do capabilities participate? | Origin at backend/registration/persona inference; carriage via hub; interpretation by evaluators + domain selection; enforcement by evaluator BLOCK, `_pipe_caps`, nine checks (§4.4 row 1) | No |
| Where do traits participate? | Origin at registration/gate-attach/config; carriage via hub; interpretation by trust/precedence/federation/lifecycle evaluators; enforcement by hub hooks (§4.4 row 2; §4.5) | No |
| Where does identity freeze participate? | Selection/freeze/audit/replay/recovery owned by orchestration, persona, admissibility engine, and replay harness; hub participates only as in-memory provenance/snapshot host within persistence (§4.6) | No |
| How does RegistryHub participate in the overall resolution model? | As the convergence/enforcement/hosting substrate of the hub-mediated estate under the RC-7 single-resolution structure — carrying, hosting, enforcing, and terminating, while selection, ranking, freezing, and authority remain distributed (§4.1, §4.7) | No |

**Zero recommendations recorded.** No architectural recommendation, no ADR, no RegistryHub enhancement, no trait schema, no dependency grammar, no query language, no O3 satisfaction determination, and no sequencing recommendation appears in this record.

## 8. Unknowns

| ID | Unknown | Evidence boundary |
|---|---|---|
| U-C4-1 | Durable persistence of audit records and provenance chains beyond in-memory engine/hub stores | Not evidenced — single durable site is `ScenaRegistry.persist_to_store` (HOT-tier scena, `scena/registry.py` L376–380); durable linkage sits at the ECOS-E boundary (P-6) |
| U-C4-2 | Population of plugin-injected registries still on the `get_entry` fallback path | The fallback exists ("for plugin-injected registries that have not migrated yet", `execution/hub.py` L395–417); which injected registries currently use it was not censused |
| U-C1-1 (carried) | Legacy-vs-hub production usage share | Census §U; bounds O3-R4 evidence inputs |
| U-C1A-2 (carried) | Runtime enforcement site of the documented hub→stdlib actor fallback | 1:A §7; bounds RH-7 convergence classification |
| U-C1B-1 (carried) | Recovery-lifecycle depth beyond restart-audit surfaces | 1:B §7; bounds RH-6 recovery row |
| U-C2-1 (carried) | Capability-ranked lookup at lookup time | None located (ECOS-C:2 §7); bounds D2 F2 |
| U-C2-2 (carried) | Registry-side activation and eviction lifecycle depth | ECOS-C:2 §7; bounds H10 boundary |
| U-C2-3 (carried) | Full consumer set of `required_tool_capabilities` | ECOS-C:2 §7 |
| U-C2-4 (carried) | Exit-(d) validation-artefact population | `tests/results/ECOS/ECOS-C/` empty at survey (2026-10-20); bounds O3-R3 evidence inputs |
| U-C3-1 (carried) | Knowledge-source surfaces | None located (ECOS-F downstream); bounds RH-8 ECOS-F row |
| U-C3-2 (carried) | Chord-file dependency/requirement grammar | Unsurveyed (grammar domain); bounds D2 F5/F7 |

## 9. Consistency Verification

| # | Claim | Primary locator | Cross-check | Result |
|---|---|---|---|---|
| 1 | X.9 runs first within the enforcement hooks; hooks run after evaluators in `get_entry` | `execution/hub.py` L429–453 (X.9 "first authoritative gate"); L384–392 (evaluators before `_run_entry_enforcement_hooks`) | RC-6 "last retrieval-time rejection-capable gate in the hub pipeline" (1:B §4.6 — consistent: last *stage* of the pipeline, first *within* the hook set) | PASS |
| 2 | Enforcement family completeness (five methods + pipe triple) | `_run_entry_enforcement_hooks` L455–463 | Defs: governance L465+, protected-core L476+, precedence L514+, lifecycle L526+, federation L554+; census (ECOS-C:3 §4.7) | PASS |
| 3 | No registration methods on the hub | Grep `def register…|def add_entry|def ingest…` zero matches (§2 item 5) | Registration at registries with mandatory domains (ECOS-C:2 I2; census F5) | PASS |
| 4 | Freeze ownership entirely outside the hub | D2 F8 + RH-6 rows (orchestration L8967–8999; persona L80–94; engine audit L1310–1314; replay L534–562) | ECOS-C:3 TR-5 freeze chain | PASS |
| 5 | Durable persistence is registry-level, not hub-level | `scena/registry.py` L376–380 (single `persist_to_store` site) | Hub stores in-memory only (H8/H9; `SnapshotNotFoundError` L370–375) | PASS |
| 6 | Replay consumes the engine-held audit record | `runtime/replay_harness.py` L216–220, L479–483, L673–677 | `last_audit_record` init/construction `runtime/admissibility.py` L1133–1135, L1310–1314 | PASS |
| 7 | O3 decomposition preserves clause order, adds no determination | §4.3 (O3-R1…O3-R5 vs charter §3 L32–33) | Completion model §2 O3 row; charter §11 criteria (a)–(g) mapping | PASS |
| 8 | Four semantic domains held distinct | §4.4 domain-distinction record | ECOS-C:2 SR-2/SR-4; ECOS-C:3 TR-3/TR-7 | PASS |
| 9 | Non-responsibility census consistent with hub census closure | D2 F1–F9 | ECOS-C:3 §4.7 (100 defs, no traits→identity verb); §2 item 5 (registration probe) | PASS |
| 10 | Downstream consumption sets match the tranche map | RH-8 rows | `.fugue/state/tranche-map.md` L100–123 (ECOS-D deps A/B/C; E/F/G/H deps D; I deps E–H) | PASS |
| 11 | Non-goals honored (wording audit: no recommendation/designation/enhancement/ADR/posture language outside verbatim quotes and negations) | Full-record audit (this §9 row) | §4–§7 checked — classification vocabulary only | PASS |

## 10. Reconciliation

**PENDING** — disposition occurs at tranche reconciliation (DECOR-ECOS.3). No reconciliation claim is made in this record.