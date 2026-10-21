# ECOS-C:5 — O3 Posture Assessment & Future-Scope Classification

```text
Work unit:      ECOS-C:5 (canonical identifier, FM-M2 / trial status per C-R8)
Friendly name:  O3 Posture Assessment & Future-Scope Classification
Tranche:        ECOS-C — Registry Unification & Semantic Resolution (DECOR-ECOS.3, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-20
Session:        ECOS-C-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Registry Classification,
                Semantic Resolution Assessment (Interpretation & Determination)
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
Predecessors:   ECOS-C:1 (Registry-Family Census) · ECOS-C:1:A (Resolution Authority & Termination Analysis) ·
                ECOS-C:1:B (Resolution Convergence & RegistryHub Participation Assessment) ·
                ECOS-C:2 (Semantic Resolution Model Assessment) ·
                ECOS-C:3 (Trait Resolution & Identity Freeze Assessment) ·
                ECOS-C:4 (RegistryHub Role & O3 Responsibility Determination)
```

**Constraints honored:** directive non-goals verbatim — this unit **determines posture, it does not design solutions**: **no ADR created or amended** (VT-2); **no registry enhancement proposed** (VT-3); **no trait schema designed** (VT-4); **no RegistryHub redesign proposed** (VT-5); **no cognition-engine redesign, refactoring proposal, or migration proposal** (VT-6, directive Special Treatment: cognition treated primarily as evidential and reference layer); **no implementation plan created**; every future opportunity **classified only** into Current ECOS / Future ECOS / Future GOV / Future DX / Future RC / Unknown with **no recommendation that work be executed** (VT-7). O8 assessed **separately from O3** — no folding. Rulings: **C-R1** classification-first posture discipline maintained (posture is classification, not commissioning); **C-R2** resolution surfaces before unification questions; **C-R3** Single Resolution as interpretive lens only; **C-R4** classification before implementation; **C-R5** duplication lessons active (blueprint absence and dual-category sites tested); **C-R6** ownership/authority/execution/resolution kept separate wherever cited; **C-R7** C-2 remainder recorded in its DECOR status (eligible follow-on, authorisation-in-waiting — not commissioned here); **C-R8** FM-M1/M2/M3 trial posture, no version-header alignment; **C-R9** P-S4–P-S8 re-adopted, none engaged by this read-only unit. **Posture ≠ exit determination:** no charter §11 criterion (a)–(g) satisfaction is claimed; criterion determinations remain authority's at tranche level (AC1 pattern — capability demonstrated via the tranche's own ratified closure criteria, never on analysis alone). Routed-away estates observed as boundary evidence only, never absorbed (plugin architecture → ECOS-D; persistence/memory → ECOS-E per P-6; knowledge sources → ECOS-F; data/flow → ECOS-G; P-5/P-8 → DX Programme; Sutarti/distributed/mesh non-goals; XM8 programme-close discipline unchanged). Read-only — no code, test, spec, grammar, or protected-area writes; suite untouched (nothing executed; `tests/results/ECOS/ECOS-C/` state unchanged).

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3 (O3/O8 verbatim, L32–33), §4 (capability objective, L36–37), §10 (R-1…R-7 streams), §11 (criteria (a)–(g), L111–112); APPROVED WITH AMENDMENTS rulings C-R1…C-R6 (`DECOR.md` §Governance Rulings L20–24). Predecessor evidence: all six ECOS-C records COMPLETE. Commissioning authority act: "ECOS-C:5 — O3 Posture Assessment & Future-Scope Classification" (2026-10-20, session-log §6) with core + secondary questions, O3-R1…O3-R5 + O8-R1 assessment domains, FS-1…FS-5, deliverables D1–D6, verification tests VT-1…VT-7, success condition. |
| **DECOR** | `DECOR.md` — anchor **DECOR-ECOS.3** (ECOS-C Tranche Activation, 2026-10-20, figurativelycthulhu); rulings C-R1…C-R9 binding; Routed DECOR Items rows 1–2 (C-2 successor-input status; `inheritance_sanity.py` standing input); Exit Expectations §L117–129 ((a)–(g) + strategic success) engaged as the authority-determination frame this record classifies evidence for — no criterion determination is made here. |
| **Work unit** | This record. Commissioned by authority directive 2026-10-20 (session-log §6). FM-M2 canonical ID `ECOS-C:5`. |
| **Evidence** | §4–§9 below. Every posture determination carries `<record §> <locator>` and/or `<path> <locator>`. Labels: **KNOWN** (directly evidenced), **INFERRED** (reasoned from evidence, inference stated), **UNKNOWN** (not established). |
| **Reconciliation** | **PENDING** — disposition occurs at tranche reconciliation; no reconciliation claim is made here. |

---

## 1. Purpose of This Work Unit

Predecessor chain: ECOS-C:1 established *what registry families exist*; 1:A *how authority and termination operate*; 1:B *how resolution paths converge*; ECOS-C:2 *what resolution means*; ECOS-C:3 *whether trait selection and identity freeze coexist*; ECOS-C:4 *what RegistryHub already is and how its responsibilities decompose O3 into O3-R1…O3-R5*. **ECOS-C:5 performs the first formal O3 assessment**: using the decomposed responsibility model, it determines which O3 responsibilities are evidenced, partially evidenced, not evidenced, or unknown — then classifies (never commissions) the future opportunities ECOS-C has surfaced.

**Core question (verbatim):** "Relative to the decomposed O3 model, what is the current evidential posture of the estate?"

**Secondary question (verbatim):** "Which future opportunities identified during ECOS-C belong within existing ECOS tranches, and which should be recorded for future programme consideration?"

**Posture scale (directive):** **Satisfied** — the decomposed responsibility is evidenced across its defined scope; only edge unknowns remain (bounds recorded). **Partially Satisfied** — substantial evidence exists alongside evidenced gaps or absent domains. **Not Evidenced** — no substantive evidence located. **Unknown** — evidence insufficient to classify.

**Standing distinction:** a posture determination is an *evidential classification* feeding authority's criterion determinations. It is not an exit determination, not an AC1 satisfaction claim, and not a closure claim. Charter §11 criteria and DECOR Exit Expectations (a)–(g) remain authority acts at tranche level; this record supplies the evidence posture those acts will evaluate.

**Definitions (consumed from ECOS-C:4 §1):** Responsibility, Owner, Host, Consumer, Authority, RegistryHub participation; semantic domains **Capabilities / Traits / Constraints / Identity** held separate (ECOS-C:4 RH-4/VT-4).

## 2. Method — Survey Performed (read-only, with locators)

1. **Predecessor consumption:** ECOS-C:1 (§4 F1–F11; §5 C-R2 answer; §6 status summary; §7 observations; §8 unknowns U-C1-1/2/3); ECOS-C:1:A (RA-2, RA-6, RA-7 — verbatim bank at ECOS-C:4 §3); ECOS-C:1:B (RC-5, RC-6, RC-7 — verbatim bank at ECOS-C:4 §3); ECOS-C:2 (§4.1 SR-1 Hybrid; §4.2 I1–I15; §4.3 SR-3; §4.4 SR-4; §4.5 SR-5; §4.6 SR-6 17-stage lifecycle; §4.7 SR-7 flow; §4.8 SR-8 **Partially Evidenced**; §7 unknowns); ECOS-C:3 (TR-4, TR-5 freeze chain, TR-9 hybrid identity, TR-10 Single Resolution coexistence — record §4–§6 + session-log §6 ECOS-C:3 entry); ECOS-C:4 (§4.1 H1–H13; §4.2 F1–F9; §4.3 O3-R1…O3-R5 decomposition + O8 linkage note; §4.4 semantic participation; §4.5–4.6 ownership maps; §4.7 RH-7 classification; §4.8 RH-8 tranche dependencies; §8 unknowns).
2. **Authority-source reads:** `ECOS-B/SUCCESSOR_TRANCHE_CHARTER.md` §3 L32–33 (O3 + O8 verbatim), §4 L36–37, §11 L111–112 (criteria (a)–(g)); `programme-completion-model.md` §2 L21–32 (O3/O8 rows) and §3 L37–43 (AC1 "no outcome is claimed satisfied on analysis alone"; AC4 registry posture; AC5 discovery unified; AC7 truth scale); `DECOR.md` Governance Rulings L20–24 (C-R1…C-R9), Routed DECOR Items L92–96 (C-2; `inheritance_sanity.py`), Exit Expectations L117–129.
3. **New verification probes (this session, read-only):** package-wide grep `blueprint` over `chorais/chorais/**/*.py` — **zero matches** (blueprint-domain absence evidence for O3-R5/O8-R1); `chorais/cli/cognition_integration.py` L80–130 read (hub-consumption + trace-location evidence) and L835–839/L892–898 locator confirmation (`cognition inspect` — "registry surfaces cognition resolves against").
4. **Posture classification:** each O3-R…row assessed against its ECOS-C:4 decomposed definition (§4.3) with the charter §11 criterion mapping used solely as an evidence pointer; O8-R1 assessed independently; FS-1…FS-5 classified per directive. No new code claims introduced beyond the two probes in item 3 — every other locator is inherited from a predecessor record and cited to that record.

## 3. Recorded Baseline Expectations (verbatim basis)

> "Relative to the decomposed O3 model, what is the current evidential posture of the estate?" — commissioning directive core question (session-log §6, 2026-10-20).

> "Which future opportunities identified during ECOS-C belong within existing ECOS tranches, and which should be recorded for future programme consideration?" — commissioning directive secondary question.

> O3: **"One deterministic registry hub — registry family unified; semantic (capability-aware) resolution; RegistryHub as the definitive local registry entrypoint for a singular chorais instance; canonical registry layer serving blueprints, providers, capabilities, extensions"** (`SUCCESSOR_TRANCHE_CHARTER.md` §3 L32–33; `programme-completion-model.md` §2 L25).

> O8: **"Unified ecosystem discovery model — one model across local, registry, provider, capability, blueprint, extension discovery"** (completion model §2 L30 — *"Cross-tranche; anchored in ECOS-C consolidation"*).

> ECOS-C:4 decomposition (assessed definitions): **O3-R1** "the registry estate constitutes one family under one coherent structure" ← criterion (a); **O3-R2** "registry resolution behaviour is deterministic (typed termination; identity-then-validate substrate; no silent fallback)" ← criterion (b); **O3-R3** "resolution consumes capability/semantic information (capabilities, traits, constraints as separate domains per RH-4)" ← criterion (d); **O3-R4** "RegistryHub as the definitive local registry entrypoint for a singular chorais instance ('confirmed' framing in charter §4)" ← criterion (c); **O3-R5** "a canonical registry layer serving blueprints, providers, capabilities, extensions" ← criteria (a)+(g). (ECOS-C:4 §4.3; every row was "Decomposed — not assessed here" — assessment happens here.)

> SR-8 (ECOS-C:2 §4.8): "**Answer SR-8 — classification only: Partly Evidenced** (outcome class **Partially Evidenced**). Capability-aware resolution behaviour is evidenced in the persona, provider-selection, admissibility, and evaluator-gating domains; a hub-wide capability-aware selection semantics and capability-ranked lookup are not evidenced."

> AC1 (completion model §3): "Each outcome O1–O9 is evidenced through its tranche's own ratified closure criteria (per the recorded frame's closure-criteria pattern); **no outcome is claimed satisfied on analysis alone**." AC4: "Unify-first executed before expansion… no new first-class registry systems created where consolidation of existing concepts suffices; RegistryHub confirmed as the definitive local registry entrypoint." AC5: "The unified discovery model is ratified and exercised across the six ECOS-owned discovery surfaces, with distributed/multi-node validation explicitly routed to HITL-4."

> Directive Special Treatment (verbatim): "The cognition engine developed and extended during HITL3-M shall be treated primarily as an evidential and reference layer. … ECOS-C:5 shall not propose redesigning, relocating, generalising, or re-platforming those cognition systems."

> DECOR Exit Expectations (authority frame, `DECOR.md` L117–129): strategic success — "O3 evidence posture present at ECOS-C closure such that ECOS-D and ECOS-E…I can consume the unified registry hub without reconstructing its intent from history"; criteria (a) authority/ownership/competition classification recorded; (b) one deterministic resolution model — no competing authoritative resolution paths; (c) RegistryHub evidenced as the definitive local registry entrypoint; (d) semantic resolution behaviour evidenced by recorded validation artefacts in `tests/results/ECOS/ECOS-C/`; (e) C-2 remainder explicitly dispositioned; (f) suite baseline stable; (g) no hidden compatibility architecture.

## 4. Findings — O3 Posture, O8 Posture, FS-1…FS-5

### 4.1 O3-R1 — Registry-Family Unification — **PARTIALLY SATISFIED**

**Decomposed definition (ECOS-C:4 §4.3):** "the registry estate constitutes one family under one coherent structure." Charter criterion pointer: (a).

**Evidence FOR one coherent structure (all KNOWN, inherited locators):**

1. One canonical entry/metadata contract layer (X.6/X.7) — `ECOS-C-1-REGISTRY-FAMILY-CENSUS.md` §F4 (`canonical_registry_contract.py` L1–200 head; 8-value `RegistryCategory` L39–49; provenance `canonical_hash()` L136–183); mandatory semantic domains enforced at registration across ten registries (ECOS-C:2 §4.2 I2 — `registry/base_registry.py` L104–114 + ten registry locators).
2. One codified precedence hierarchy, contract and code agreeing — census §F3 (`registry_precedence_overlay_contract.py` L17–63: RUNTIME_HUB > WORKSPACE_OVERLAY > SCENA_OVERLAY > PLUGIN_OVERRIDE > LOADER_DISCOVERY > STDLIB_DEFAULT; `deterministic: True`; `immutable_after_resolution: True`); layer vocabulary mirrored in ingestion code (`discovery.py` L3092–3098; census §5 item 2).
3. One hub composition — `RuntimeRegistryHub` "Holds one registry per category. Immutable after construction" (`hub.py` L191–195, L314–318; census §F1), assembled by `RuntimeRegistryHubBuilder` with static-over-discovered precedence (`discovery.py` L854–856; enforced L2113).
4. One shared mechanical substrate — `BaseCategoryRegistry` shared by ten-plus registries **across two domains** (chorais runtime + chord stdlib `StdlibRegistry`, `chord/stdlib/loader.py` L645–649); eleven surfaces conform to the `RuntimeRegistry` verb set (`runtime_registry.py` L10–20; census §7 item 3 — "Substrate unification is already partial and real").
5. One documentary authority agreeing with code — `docs/registry-contract.md` §1–§5; `docs/design/registry/registry-protected-core-vs-overrideable-surfaces.md` (census §F11; §5 item 7).
6. No competing authoritative resolution model — RA-7 ("no competing authoritative resolution path is evidenced; every apparent multiple tested under C-R5 resolved as governed handoff, deprecation-with-shim, or shadow-mode acceptance") and RC-7 (single-resolution structure *multiple entrypoints → shared contracts → shared trust/precedence → shared pipeline → deterministic outcome*).
7. The legacy family is governed, not hidden — deprecated-by-contract with official migration shim; "a governed compatibility surface, not hidden architecture" (census §F7 `registry.py` L127–134; §7 item 4).

**Evidence AGAINST total family membership (all KNOWN):**

1. The legacy execution-registry family remains **live-wired** — `ExecutionEngineFactory` sync/mock modes require the legacy ABC (`execution/factory.py` L37–43); `NodeExecutor.get_backend` calls the legacy API (`node_executor.py` L86–90) (census §F7).
2. The CLI `RegistryLoader` **primary** path is non-hub — hub path documented as fallback (`cli/registry_loader.py` L181–189; census §F8 row 6).
3. Four evidenced surfaces resolve authoritative content **outside hub accessors** — legacy engine backend path; chord stdlib domain; CLI RegistryLoader primary path; `_CliScenaRegistry` (RA-6, ECOS-C:4 §3).
4. The chord stdlib domain is a separate artifact-resolution authority participating via governed handoff (census §F6; RC-7).
5. Production usage share legacy-vs-hub is UNKNOWN (U-C1-1; census §F7/§8) — predominance not established.

**Answer O3-R1 — PARTIALLY SATISFIED (KNOWN).** One coherent structure is strongly evidenced — one contract layer, one precedence hierarchy, one substrate, one composition, one documentary authority, and no competing authoritative resolution model. Family *membership* is not total: the deprecated-but-live legacy family, the non-hub CLI primary loader path, and the governed-handoff chord domain sit outside the hub-mediated family, and their production weight is unknown (U-C1-1). The residual is convergence-of-membership, not model competition. Criterion (a) — authority/ownership/competition classification recorded on evidence — is fully supplied by the census and 1:A/1:B records; whether the criterion is *met* is authority's determination.

### 4.2 O3-R2 — Deterministic Registry Behaviour — **SATISFIED (evidence-bounded)**

**Decomposed definition (ECOS-C:4 §4.3):** "registry resolution behaviour is deterministic (typed termination; identity-then-validate substrate; no silent fallback)." Charter criterion pointer: (b).

**Evidence against the definition's three components (all KNOWN):**

1. **Typed termination** — "Every evidenced termination is typed" (RA-2, ECOS-C:4 §3): success terminates at `RegistryEntry` or adapter instance via `_unwrap_adapter`; failure terminates through typed exceptions (`NotFound` family, `EvaluatorPipelineBlockedError`, `PermissionError` family from X.9 hooks, `PrecedenceError`; typed error classes `execution/hub.py` L360–375).
2. **Identity-then-validate substrate** — exact-match then semver-variant identity lookup with `KeyError` on miss, no evaluator at lookup level; semantic layers above (SR-1, ECOS-C:2 §4.1; `registry/base_registry.py` L192–246; `execution/hub.py` L375–417).
3. **No silent fallback** — every evidenced degradation is deterministic and *recorded*: admissibility first-allowed fallback resolves unset selections deterministically and records them in `ProviderSelectionRecord`/audit events (`runtime/admissibility.py` L439–480, L377–393, L224–234); the plugin-injected-registry fallback inside `get_entry` is an in-pipeline alternative carrying an explicit `BoundaryContext(boundary="runtime_hub_fallback")` (`execution/hub.py` L395–417 — ECOS-C:4 §2 item 3); no silent/untyped degradation path was located in any predecessor survey (negative finding across ECOS-C:1 §F1–F11, 1:A RA-2, ECOS-C:2 §4.7).

**Corroborating deterministic machinery (all KNOWN):** precedence contract `deterministic: True` + `immutable_after_resolution: True` + `canonical_hash()` (`registry_precedence_overlay_contract.py` L46–63, L73–74); `PrecedenceArbitrationEngine` "Deterministic precedence arbitration engine (X.8.6.5)" (`precedence_engine.py` L159–169); persona selection profile explicitly `"deterministic.lexical"` (`persona/capability_resolution.py` L450–453); provider named-phase chain with lexicographic tie-break frozen in the twelve-field bundle (`runtime/orchestration_surface.py` L8817–8830, L8967–8982); deterministic `execution_id` = uuid5(scena_id|effective_ir_hash), GRE-01 (`runtime/admissibility.py` L2304–2308); replay re-derivation with `selected_*` UNSET + `ReplayEquivalenceReport` threshold 0.85, drift → `reject_or_escalate` (`runtime/replay_harness.py` L534–562, L518–531); deterministic chord load order + namespace reservation + shadowing prohibition (`chord/stdlib/loader.py` L278–520); distributed conflict resolver default CANONICAL_ORDERING — deterministic (`distributed_registry_conflict_resolver.py` L24–257; census §F10).

**Bounds recorded (UNKNOWN edges):** activation and eviction are not located as registry-side lifecycle stages (U-C2-2; ECOS-C:2 SR-6 rows "Not located") — behaviour in those stages is unmeasured; recovery depth is thin beyond provenance/replay contracts (U-C1B-1); legacy-path vs hub-path production weighting is unknown (U-C1-1). These bound the *scope* of the determinism evidence, not its direction.

**Answer O3-R2 — SATISFIED (KNOWN, evidence-bounded).** All three components of the decomposed definition are evidenced with locators, and the corroborating deterministic machinery spans contract, arbitration, selection, freeze, replay, and namespace domains. Posture is recorded with its bounds; criterion (b)'s word "demonstrated" at tranche level remains authority's determination (AC1 pattern), and the empty exit-(d)-adjacent artefact layer is not implicated here — (d) belongs to O3-R3.

### 4.3 O3-R3 — Semantic (Capability-Aware) Resolution — **PARTIALLY SATISFIED**

**Decomposed definition (ECOS-C:4 §4.3):** "resolution consumes capability/semantic information (capabilities, traits, constraints as separate domains per RH-4)." Charter criterion pointer: (d).

**Evidence FOR (all KNOWN):**

1. Capability metadata models — ten classes across category registries and backends, 35 `capabilities()` sites; the protocol makes `capabilities(name)` a first-class registry verb (ECOS-C:2 §4.2 I1 locators; `runtime_registry.py` L17–19; SR-3 item 1).
2. Persona deterministic capability resolution — seven-source inference, precedence-ordered lineage walk, explicit `capability_id` > `kind.target` > first-resolved binding, `"selection_profile": "deterministic.lexical"` (ECOS-C:2 §4.3 items 3–4; `persona/capability_resolution.py` L157–266, L393–410, L450–453).
3. Provider deterministic selection + admissibility checks — named-phase chain (registry > annotation > scena > lexicographic) with allow/deny narrowing; first-allowed fallback; nine capability checks (ECOS-C:2 §4.3 items 5–6; `runtime/orchestration_surface.py` L8817–8830; `runtime/admissibility.py` L395–480).
4. Evaluator-level capability/compatibility gating inside the one canonical pipeline (ECOS-C:2 §4.3 item 7; `execution/evaluators/compatibility.py` L1–14; `execution/evaluators/pipeline.py` L54–61).
5. Seven-domain canonical semantic-contract vocabulary carried on every entry (ECOS-C:2 §4.2 I2).
6. Semantic participation is domain-mapped and never collapsed — capabilities/traits/constraints/identity each with origin→travel→interpretation→enforcement rows (ECOS-C:4 §4.4).

**Evidence AGAINST full satisfaction (all KNOWN):**

1. **Capability-ranked lookup at lookup time is not located at any lookup surface** — the substrate is identity + semver variant; selection is domain-distributed (U-C2-1; SR-1; SR-8 negative item 1).
2. **No single hub-wide semantic-selection mechanism spans all registries** — hub lookup validates rather than selects (SR-1 Hybrid class; SR-8 negative item 2; ECOS-C:4 D2 F1/F4).
3. **Exit-(d) artefact layer is empty** — `tests/results/ECOS/ECOS-C/` exists with zero entries at survey (U-C2-4; ECOS-C:2 §4.8); this unit is read-only and executed no tests, so the layer's state is unchanged; criterion (d)'s "recorded validation artefacts" dimension remains unpopulated.
4. Dual-shape capability declaration observed (two `ProviderAdapter`-shaped protocols return capability descriptions differently — ECOS-C:2 §4.3 item 2) — recorded as estate fact; classified under C-R5 as explained variance, no conflict evidenced.

**Answer O3-R3 — PARTIALLY SATISFIED (KNOWN).** This refines predecessor SR-8 ("Partially Evidenced" at work-unit level) into the formal posture: capability-aware consumption is evidenced in persona, provider-selection, admissibility, and evaluator domains; lookup-time capability ranking and a hub-wide selection semantics are not evidenced; the criterion-(d) artefact layer remains unpopulated (U-C2-4).

### 4.4 O3-R4 — RegistryHub Definitive-Local-Entrypoint — **PARTIALLY SATISFIED**

**Decomposed definition (ECOS-C:4 §4.3):** "RegistryHub as the definitive local registry entrypoint for a singular chorais instance ('confirmed' framing in charter §4)." Charter criterion pointer: (c).

**Evidence FOR de-facto composition (all KNOWN):**

1. The hub is the de-facto authoritative resolution composition — census §5 INFERRED with stated basis (per-category aggregation, construction immutability, evaluator/precedence/shim/federation pipelines attached to resolution, `hub.py` L203–221, L290–312).
2. Universal production wiring across CLI surfaces — six evidenced hub wirings: `build_runtime_hub` (`cli/runtime_cli.py` L145–155), `build_integration_hub` (`cli/exec_scena.py` L66–78), main CLI hub (`cli/main.py` L1123–1125), cognition CLI (`cli/cognition_integration.py` L108–122), `GovernanceInspector.load_hub` (`cli/governance_utils.py` L23–31), builder+workspace pattern (census §F8).
3. Composite responsibility classification — category-registry composition + resolution-enforcement pipeline host + X.9 choke point + termination/unwrap + convergence target (RC-5; ECOS-C:4 §4.1 H1–H13: composition, identity access, metadata carriage, evaluation hosting, enforcement hosting, precedence participation, pipe routing, provenance, snapshots, cache/trace, diagnostics, convergence, typed termination).
4. Convergence point of the hub-mediated estate under the single-resolution structure (RC-7; ECOS-C:4 §4.7).
5. "Single resolver path" language exists in runtime code as the recorded anchor phrase (`runtime/chorus_executor.py` L14–18; `cli/cognition_integration.py` L112–114; census §7 item 7).

**Evidence AGAINST "definitive" in the full clause sense (all KNOWN):**

1. Four surfaces resolve outside hub accessors (RA-6) — mediation "broad but not total".
2. `RegistryLoader` primary path is non-hub; the hub path is its documented fallback (`cli/registry_loader.py` L181–189).
3. Production usage share legacy-vs-hub unknown (U-C1-1) — which path carries production traffic predominantly is not established.
4. The census explicitly declined to adjudicate: "Whether the hub is **the** definitive registry entrypoint is exit expectation (c) and remains an authority-level determination, not a census conclusion" (census §5 INFERRED note).

**Answer O3-R4 — PARTIALLY SATISFIED (KNOWN).** The hub is evidenced as the de-facto composition, convergence, and enforcement substrate of the hub-mediated estate with universal CLI wiring; the "definitive … entrypoint" framing of charter §4 is not yet fully evidenced — a non-hub primary CLI loader path, four external resolution surfaces, and unknown usage share stand between de-facto composition and the clause's "confirmed" status. Criterion (c) remains authority's determination.

### 4.5 O3-R5 — Canonical Registry Layer Serving Blueprints, Providers, Capabilities, Extensions — **PARTIALLY SATISFIED**

**Decomposed definition (ECOS-C:4 §4.3):** "a canonical registry layer serving blueprints, providers, capabilities, extensions." Charter criterion pointers: (a) + (g).

**Evidence FOR (all KNOWN):**

1. Canonical contract layer authoritative — X.6.0 "authoritative source of truth" for entry structure, 7-governance-pillar metadata, semantic versioning, trust boundaries, provenance chains with deterministic `canonical_hash()` (census §F4; `canonical_registry_contract.py` L1–200 head, L56–93, L136–183).
2. Mandatory-domain enforcement at registration on ten registries (ECOS-C:2 §4.2 I2) — the layer's contracts bind at every registration.
3. **Providers** — `ProviderRegistry` category `providers` with version/security/provenance/federation/governance domains (census §F2 row 1; `providers/registry.py` L57, L62).
4. **Capabilities** — served through the layer as ten capability metadata models (I1), the `capabilities()` protocol verb (L17–19; 35 sites), and the capability contract domain among the mandatory domains (I2) — capability information is served by the canonical layer, though not as a first-class registry *category*.
5. **Extensions** — `RegistryProvider` protocol supplies whole registry categories to the hub (`runtime_registry.py` L24–32); `RegistryCategoryLoader` discovers plugin-provided categories via `{prefix}.registry_providers` entry points (`discovery.py` L683–693); `extra_registries` extension point (`hub.py` L280–284); `categories()` includes plugin-injected ones (`hub.py` L2406–2410). Mechanism EXECUTED; installed instances UNKNOWN (U-C1-2; census §8).
6. Eight-value `RegistryCategory` taxonomy at two code sites, verified identical, boundary adapter a deliberate cycle-breaking shadow (C-R5 test passed; census §7 item 5).

**Evidence AGAINST (all KNOWN):**

1. **Blueprints: no code referent exists** — package-wide grep `blueprint` over `chorais/chorais/**/*.py` returns **zero matches** (this session, §2 item 3); no blueprint category in the 8-value `RegistryCategory`, none in the hub category set (9 core + 2 optional; census §F1); the nearest served artefact class is scenas (HOT-tier, run_id canonical key per ADR-0058, `scena/registry.py` L139–143). Whether "blueprints" names a concept outside current code, a synonym for an existing artefact class, or a future artefact class is an authority-interpretation question → recorded as **U-C5-1** (new this unit).
2. X.6 Protocol-family concrete implementations unknown (U-C1-3; census §8) — the contract layer's entry-validation core is executed at registration, but the depth of protocol implementations across Loader/Validator/Normalizer/etc. is not established.
3. Extension population unknown (U-C1-2) — the mechanism exists; exercised instances are not evidenced in this workspace.

**Answer O3-R5 — PARTIALLY SATISFIED (KNOWN).** The canonical layer is authoritative and enforced, and serves providers (as categories), capabilities (as metadata/verbs/contracts), and extensions (as a mechanism). The blueprint domain is absent from code entirely (zero referents), and extension population plus protocol depth are unknown. No new registry system is proposed or implied (AC4's "no new first-class registry systems where consolidation suffices" is recorded as the standing posture, not acted on).

### 4.6 D1 — Consolidated O3 Posture Matrix

| ID | Responsibility (ECOS-C:4 definition) | Posture | Headline evidence for | Headline evidence against / bounds | Criterion pointer (evidence supplied) |
|---|---|---|---|---|---|
| O3-R1 | Registry-family unification | **Partially Satisfied** | One contract layer (F4/I2); one precedence hierarchy contract+code agreeing (F3); one hub composition (F1); one substrate across two domains (F2/F6; census §7 item 3); no competing authoritative models (RA-7, RC-7) | Legacy family live-wired (F7); non-hub CLI primary loader path (F8 L181–189); four surfaces outside hub accessors (RA-6); usage share unknown (U-C1-1) | (a) — classification recorded |
| O3-R2 | Deterministic registry behaviour | **Satisfied** (evidence-bounded) | Typed termination everywhere (RA-2); identity-then-validate substrate (SR-1); no silent fallback (all degradations deterministic + recorded); deterministic precedence/arbitration/selection/freeze/replay machinery | Activation/eviction stages unmeasured (U-C2-2); recovery thin (U-C1B-1); usage share unknown (U-C1-1) | (b) — determinism evidenced; "demonstrated" determination is authority's |
| O3-R3 | Semantic (capability-aware) resolution | **Partially Satisfied** | Capability metadata + verb (I1; L17–19); persona/provider/admissibility/evaluator capability consumption (SR-3; RH-4) | No capability-ranked lookup (U-C2-1); no hub-wide selection semantics (SR-8); exit-(d) artefact layer empty (U-C2-4) | (d) — behaviour evidenced; artefact layer unpopulated |
| O3-R4 | RegistryHub definitive local entrypoint | **Partially Satisfied** | De-facto authoritative composition (census §5 INFERRED); six CLI wirings (F8); composite substrate RC-5/H1–H13; convergence RC-7; "single resolver path" anchor language | Four surfaces outside hub accessors (RA-6); RegistryLoader primary non-hub (F8); usage share unknown (U-C1-1); "confirmed" status is authority-level (census §5) | (c) — de-facto composition evidenced; definitive confirmation is authority's |
| O3-R5 | Canonical registry layer serving blueprints, providers, capabilities, extensions | **Partially Satisfied** | Authoritative contract layer + mandatory-domain enforcement (F4; I2); providers served (F2); capabilities served as metadata/verbs/contracts (I1/I2); extension mechanism executed (F1; `registry_providers` entry points) | Blueprint domain: zero code referents (grep, this session); extension instances unknown (U-C1-2); protocol depth unknown (U-C1-3) | (a)+(g) — layer evidenced; blueprint domain absent |

**Matrix reading rule:** posture rows classify evidence relative to the ECOS-C:4 decomposed definitions. No row claims criterion satisfaction; no row creates work. O8 is assessed separately below (§4.7), per the directive and the ECOS-C:4 linkage note (O8 is not an O3 clause).

### 4.7 O8-R1 — Unified Discovery Model — **PARTIALLY SATISFIED** (independent of O3)

**Clause (verbatim):** "Unified ecosystem discovery model — one model across local, registry, provider, capability, blueprint, extension discovery" (completion model §2 L30; "Cross-tranche; anchored in ECOS-C consolidation"). AC5 frames the end-state: "ratified and exercised across the six ECOS-owned discovery surfaces."

**Evidence FOR multi-domain discovery surfaces (all KNOWN):**

1. **Registry discovery** — `registry query` with trait-shaped filters (`--namespace`, `--type`, `--version`, `--governance`, `--provenance`; `cli/main.py` L638–675); `registry inspect` (L598–608); `check-consistency` (L630–636); hub enumeration `categories()` / `list_registries()` / `list_entries` (`hub.py` L2406–2419); `RegistryInspector` incl. `DistributedRegistryTopology` (`cli/registry_inspector.py` L121).
2. **Provider discovery** — `RegistryExtensionLoader` entry-point scan (`discovery.py` L149–159); `.discover()` scanning `chorus.providers|memory|safety|pipes` with precedence metadata (L2048–2120).
3. **Capability discovery** — the `capabilities()` protocol verb (L17–19; 35 sites) + `registry query --governance/--provenance` filters (L638–675).
4. **Local discovery** — workspace overlays + manifests ingested at build time (`with_workspace_overlays`/`with_workspace_assets`/pipe-manifest ingestion; census §F5) — the workspace layer participates in precedence (F3).
5. **Cognition-adjacent discovery** — `cognition inspect` — "Real runtime-hub inspection: personas, clusters and providers as registered in the runtime registry hub" (`cli/cognition_integration.py` L892–898; L835–839).
6. Anchor language — "single resolver path" (`runtime/chorus_executor.py` L14–18; `cognition_integration.py` L112–114).

**Evidence AGAINST one unified model (all KNOWN):**

1. **Blueprint discovery has no code referent** (zero grep matches, §4.5) — one of the six O8 domains has no discovered surface at all.
2. **Extension discovery instances unknown** (U-C1-2) — the entry-point mechanism exists; exercised instances are not evidenced.
3. The discovery surfaces are domain-shaped (registry-centric CLI + per-domain loaders + hub enumeration) — no single model spanning all six domains is evidenced anywhere in the predecessor surveys; unification into one model is precisely what O8's cross-tranche anchor leaves open.
4. `distributed-inspect` exists but sits in fenced/non-goal territory (census §F10 boundary; not counted toward O8).

**Answer O8-R1 — PARTIALLY SATISFIED (KNOWN, assessed independently).** Discovery surfaces exist and are coherent within the registry/provider/capability/local domains, and cognition inspects against hub reality; no unified model across all six O8 domains is evidenced, one domain (blueprint) has no referent, and extension population is unknown. O8 remains anchored in ECOS-C consolidation per the completion model; residual completion is recorded in FS-5 row 19 — classified, not commissioned.

### 4.8 FS-1 — Cognition Engine Boundary Assessment (D3)

Directive: cognition mechanisms "may be consumed as evidence"; no redesign/relocation/generalisation/re-platforming proposals. Four classifications, held **distinct** as required:

| Classification | Evidenced content | Locators (inherited unless noted) |
|---|---|---|
| **Evidence Sources** *(primary per directive)* | Persona capability resolution — seven-source inference, precedence-ordered lineage walk, deterministic.lexical binding, sha256 lineage digest; orchestration named-phase selection chain + twelve-field freeze bundle; admissibility deterministic fallback + nine capability checks + frozen `RuntimeAuditRecord`; replay re-derivation with `selected_*` UNSET + equivalence verification. These are the estate's evidenced semantic-selection and identity-freeze machinery, consumed by ECOS-C:2 (SR-3/SR-8), ECOS-C:3 (TR-4/TR-5), and ECOS-C:4 (RH-4/RH-5/RH-6) as posture evidence. | `persona/capability_resolution.py` L15–16, L73–94, L157–266, L393–410, L450–453; `runtime/orchestration_surface.py` L8766–8830, L8967–8999; `runtime/admissibility.py` L395–480, L224–234; `runtime/replay_harness.py` L518–562 |
| **Reference Implementations** | The deterministic-selection → identity-freeze → replay-equivalence pattern is the estate's working reference for how semantic selection coexists with deterministic identity execution (ECOS-C:3 TR-5/TR-10: "the freeze chain is the existing coexistence mechanism"). It demonstrates the pattern without implying generalisation. | ECOS-C:3 §4.5/§4.10; ECOS-C:4 §4.6 |
| **Shared Infrastructure** | The cognition CLI consumes the runtime hub as its ingress — `build_runtime_hub` mirrors the workspace-overlays live pattern (`cli/cognition_integration.py` L108–122); `cognition inspect` performs "Real runtime-hub inspection" of the registry surfaces cognition resolves against (L892–898; L835–839); cognition run traces persist to a dedicated runtime location distinct from test evidence (`DEFAULT_TRACE_DIR = Path.cwd()/"outputs"/"traces"`, L89–100 — P-R6/P-R7). Cognition rides registry/hub infrastructure; the registry does not depend on cognition. | `cli/cognition_integration.py` L80–130 (read this session), L835–839, L892–898 |
| **Future Alignment Targets** | ECOS-E — Provider Expansion: Cognition & Memory — is the recorded alignment frame (tranche map L103–104; P-6 versioning stubs routed there per charter §7). Alignment is recorded here as classification only; nothing is absorbed into ECOS-E scope, and no ECOS-E scope is created. | `.fugue/state/tranche-map.md` L103–104; charter §7 (P-6 row) |

**Answer FS-1 — KNOWN (classification only).** The cognition estate classifies primarily as **Evidence Sources** and **Reference Implementations**, secondarily as a **Shared Infrastructure** consumer of the hub, with **ECOS-E** as the recorded Future Alignment Target. All four classifications remain distinct. **No redesign, relocation, generalisation, or re-platforming proposal is made** (directive Special Treatment; VT-6).

### 4.9 FS-2 — HITL3-M Preservation Assessment (D3)

**Directive default:** "Consume as evidence. Do not redesign. unless strong contradictory evidence exists."

**Classification of findings:**

- **Demonstrations of capability modelling patterns (all of them):** deterministic lexical selection with explicit `selection_profile`; capability lineage integrity via digest freeze; deterministic first-allowed envelope fallback; nine-check validation; selection→freeze→audit→replay→recovery chain; replay equivalence gating. Every cognition finding consumed by ECOS-C:2–4 functions as a demonstration of these patterns (ECOS-C:3 §4–§5; ECOS-C:4 §4.4–§4.6).
- **Candidates for modification: none identified.** No ECOS-C predecessor record evidences a cognition-design defect. The two recorded anomalies adjacent to this space are registry-domain facts, not cognition defects, and create no modification case: (i) dual-shape capability declaration across `ProviderAdapter`-shaped protocols (ECOS-C:2 §4.3 item 2 — observation, C-R5-tested); (ii) dual `RegistryCategory` code sites, a deliberate cycle-breaking shadow (census §7 item 5). No strong contradictory evidence exists anywhere in the six-record evidence base.

**Answer FS-2 — KNOWN: the default holds.** The HITL3-M cognition work is preserved as demonstration-class evidence; zero modification candidates are recorded; nothing is proposed for redesign (VT-6).

### 4.10 FS-3 — Trait / Capability Domain Separation (D4)

**Distinct-domain evidence (consumed, KNOWN):** ECOS-C:4 RH-4 + VT-4 evidence the four domains as separate: **Capabilities** = declared-support models consumed as appropriateness evidence; **Traits** = describable properties consumed by trust/precedence/federation/lifecycle evaluation; **Constraints** = policy instruments that narrow candidate space or gate outcomes; **Identity** = the addressing and freeze substrate. The domains are never collapsed; the same hub surface may carry all four while playing a different participation role per domain (ECOS-C:4 §4.4 domain-distinction record).

**Importance classification per frame (classification only — no architecture proposed):**

| Frame | Why the separation is load-bearing (evidence) |
|---|---|
| **Cognition** | Capability inference/binding is distinct from identity digest: binding selects among resolved capability IDs while `CapabilityLineage` freezes identity (`persona/capability_resolution.py` L393–410 vs L73–94) — conflating them would destroy lineage integrity and replayability. |
| **Registry resolution** | Evaluators consume traits; compatibility consumes capabilities; the identity substrate addresses (SR-1/SR-5; ECOS-C:4 §4.4 rows) — the identity-then-validate substrate (O3-R2) presupposes the separation. |
| **Governance** | Constraints (envelope allowed-sets, forbidden sets, ceilings, X.9 schema checks) are enforcement instruments distinct from capability declarations; the nine capability checks validate *selections* against the envelope (`runtime/admissibility.py` L395–435) — constraint and capability are different roles in one decision. |
| **Plugin architecture** | Future dependency semantics would express requirements against capabilities/traits distinctly from identity (ECOS-C:3 TR-9 — identity forms, trait forms, and the hybrid `CapabilityIdentity` composing capability_id + version + family + namespace + source, `persona/capability_resolution.py` L63–68). The separation is the material ECOS-D would consume; maintaining it is recorded as classification, not as a design mandate. |

**Answer FS-3 — KNOWN (classification only).** The estate evidences four distinct domains (ECOS-C:4 VT-4), and the separation is load-bearing in all four frames surveyed. No future architecture is proposed (directive constraint honored).

### 4.11 FS-4 — ECOS Alignment Assessment (D6)

Directive: classify which discovered opportunities naturally align with ECOS-D/E/F/G; classification only; no work migration; no new scope allocation. Basis: ECOS-C:4 RH-8 dependency matrix + the unknown register.

| Tranche | Aligned findings (classification only) |
|---|---|
| **ECOS-D — Plugin Formalisation & Architecture** | Plugin-injected category mechanism incl. `get_entry` fallback population question (ECOS-C:4 H1; U-C4-2); load order stdlib→plugins→workspace (census §F6); precedence layers incl. workspace overlay + plugin override (§F3; ECOS-C:2 I6); registration ingestion paths — registration is registry-side, hub hosts none (F9 absence; census §F5); entry-surface census E1–E12 (1:B); CLI Mode B routed item (charter §7); dependency/requirement grammar material (U-C3-2; TR-9); capability-advertisement inputs (U-C2-3; U-C3-4); plugin-category instance census (U-C1-2). |
| **ECOS-E — Provider Expansion: Cognition & Memory** | Durable-persistence boundary — single `persist_to_store` site at registry level (`scena/registry.py` L376–380; U-C4-1); in-memory-only hub stores — provenance chains/snapshots (H8/H9); activation/eviction lifecycle absence (U-C2-2; SR-6 rows); recovery depth (U-C1B-1); freeze-chain persistence linkage (RH-6); P-6 versioning stubs (routed, charter §7); memory-provider capacity characteristics (U-C3-4 alignment). Cognition alignment target per FS-1. |
| **ECOS-F — Provider Expansion: Knowledge & Content** | Knowledge-source absence finding — no knowledge-source registry surface located (U-C3-1; ECOS-C:3 TR-1 S12); registry-category extension mechanism as the structural intake point for new domains (H1; `RegistryProvider` protocol). |
| **ECOS-G — Provider Expansion: Data & Flow** | Pipe execution-routing family (H7, `execution/hub.py` L1847–2253); pipe capability contracts + streaming checks `_pipe_caps` (L1625–1629); ingress/governor registries (ECOS-C:3 TR-1 S8/S9); chain execution semantics — linear/branching/conditional (L2080–2149). |
| **ECOS-H — Provider Expansion: Identity & Trust** *(tranche-map-evidenced additional row — directive lists D–G; the tranche map records ECOS-H, deps ECOS-D, `.fugue/state/tranche-map.md` L109–110)* | Trust/federation enforcement surfaces (`_enforce_entry_federation` L554–558; SecurityEvaluator/FederationEvaluator); identity access-host boundary — identity authority NOT at the hub (H2; ECOS-C:4 RH-7). |

**Answer FS-4 — KNOWN (classification only).** Every aligned finding already sits recorded in predecessor matrices; this table organises them by tranche frame. No work migrates; no scope is allocated; no ECOS-H scope is created beyond the tranche-map-evidenced frame.

### 4.12 FS-5 — Future Opportunity Register (D5)

Directive classes: **Current ECOS / Future ECOS / Future GOV / Future DX / Future RC / Unknown Future Domain**. No recommendation that work be executed; ownership-fit classification only.

| # | Opportunity (source) | Class | Basis |
|---|---|---|---|
| 1 | C-2 K.5-Q3 envelope-exit provenance remainder (ECOS-B successor input) | **Current ECOS** | DECOR Routed Items row 1 — adopted as successor input with re-scoped status (C-R7); eligible follow-on; authorisation-in-waiting; sole implementation-capable stream evidenced by ECOS-B; not commissioned here |
| 2 | `chord/lowering/inheritance_sanity.py` retirement (standing RETIRE CANDIDATE) | **Future GOV Candidate** | DECOR Routed Items row 2 — standing input, successor consumption only; no retirement/archive/code-modification authority granted; retirement is an authority act; RET-1 preservation doctrine (Copy → Verify → Archive → Then Retire; preserved path `archive/retired/chord/lowering/inheritance_sanity.py`) applies if ever elected |
| 3 | Legacy-vs-hub production usage share (U-C1-1) | **Current ECOS** | Bounds O3-R1/O3-R4 posture and exit (c); census §8 — resolvable via ECOS-C evidence work or declared out of scope by authority |
| 4 | Plugin-category entry-point instances (U-C1-2) | **Current ECOS** (aligns ECOS-D) | Census §8; plugin-ecosystem census question; ECOS-D territory per Authority Context |
| 5 | X.6 Protocol-family concrete implementations (U-C1-3) | **Current ECOS** | Census §8 — canonical-layer depth; bounds O3-R5; census-recorded follow-on ECOS-C candidate if authority commissions one |
| 6 | Capability-ranked lookup at lookup time (U-C2-1) | **Current ECOS** | O3-R3 evidenced gap (SR-1/SR-8); classification only — no design or implementation commissioned |
| 7 | Registry-side activation/eviction lifecycle (U-C2-2) | **Current ECOS** (aligns ECOS-E) | SR-6 "Not located" rows; ECOS-E boundary adjacency recorded |
| 8 | Full consumer set of `required_tool_capabilities` (U-C2-3) | **Current ECOS** (aligns ECOS-D) | ECOS-C:2 §7; capability-advertisement material for ECOS-D |
| 9 | Exit-(d) validation-artefact population (U-C2-4) | **Current ECOS** | `tests/results/ECOS/ECOS-C/` empty (ECOS-C:2 §4.8; state unchanged — this unit executed no tests); tranche closure-evidence question for authority |
| 10 | Recovery-lifecycle depth beyond restart-audit surfaces (U-C1B-1) | **Current ECOS** (aligns ECOS-E) | 1:B §7; bounds RH-6 recovery row and O3-R2 bounds |
| 11 | Runtime enforcement site of the hub→stdlib actor fallback (U-C1A-2) | **Current ECOS** | 1:A §7; bounds RA-6 mediation coverage and O3-R4/O8 posture |
| 12 | Knowledge-source surfaces (U-C3-1) | **Current ECOS** (aligns ECOS-F) | ECOS-C:3 §7 — none located; ECOS-F downstream intake |
| 13 | Chord-file dependency/requirement grammar (U-C3-2) | **Current ECOS** (aligns ECOS-D) | ECOS-C:3 §7 — unsurveyed grammar domain; ECOS-D dependency semantics |
| 14 | `registry query` production usage share (U-C3-3) | **Future RC Candidate** | ECOS-C:3 §7 — operator-surface measurement/characterisation; no measurement instrument exists or is proposed |
| 15 | Capacity/pool-size traits (U-C3-4) | **Current ECOS** (aligns ECOS-E) | ECOS-C:3 §7 — capacity-form traits absent; memory-provider characteristics territory |
| 16 | Durable audit/provenance persistence (U-C4-1) | **Current ECOS** (aligns ECOS-E) | ECOS-C:4 §8 — single durable site `scena/registry.py` L376–380; P-6/ECOS-E boundary |
| 17 | Plugin-injected registries on the `get_entry` fallback path (U-C4-2) | **Current ECOS** (aligns ECOS-D) | ECOS-C:4 §8 — fallback exists (`hub.py` L395–417); population not censused |
| 18 | Blueprint-domain referent (U-C5-1 — new this unit) | **Unknown Future Domain** | O3/O8 name "blueprints"; zero code referents exist (§4.5); whether the term names an out-of-code concept, a synonym, or a future artefact class is an authority interpretation |
| 19 | O8 discovery-model completion residual — one model across all six domains; blueprint referent absent; extension instances unknown | **Future ECOS Candidate** | O8 is "Cross-tranche; anchored in ECOS-C consolidation" (completion model §2 L30); ECOS-C anchors the consolidation; residual completion is programme-level, recorded not commissioned |
| 20 | P-5 upgrade chain + P-8 minor-chord expander (RETAIN PENDING) | **Future DX Candidate** | Already routed to the DX Programme (ECOS-B reconciliation rows 3–4; charter §7; DECOR Routed Items row 3) — restated here as recorded routing, classification only; not re-routed |

**Special-treatment note:** the register contains **no cognition re-platform/generalisation/re-location candidates** — per directive Special Treatment and VT-6, none may be created from this evidence base, and none was found independently (FS-2: zero modification candidates).

**Answer FS-5 — KNOWN (classification only).** Twenty opportunities classified across the six directive classes; zero implementation recommendations; every row's disposition authority belongs elsewhere (C-R7/DECOR routing, charter evaluation, or future authority acts).

## 5. Deliverables Index (D1–D6)

| Deliverable | Location in this record |
|---|---|
| D1 — O3 Posture Matrix (O3-R1…O3-R5, evidence-referenced) | §4.1–§4.5 (per-responsibility posture) + §4.6 (consolidated matrix) |
| D2 — O8 Discovery Posture (independent) | §4.7 |
| D3 — Cognition Boundary Assessment (+ HITL3-M preservation) | §4.8 (FS-1) + §4.9 (FS-2) |
| D4 — Capability / Trait / Constraint / Identity Domain Assessment | §4.10 (FS-3) |
| D5 — Future Opportunity Register (classified, no recommendations) | §4.12 (FS-5) |
| D6 — ECOS Tranche Alignment Matrix | §4.11 (FS-4) |

## 6. Verification Tests (VT-1 … VT-7)

| VT | Requirement | Method | Result |
|---|---|---|---|
| VT-1 | Every O3 posture determination cites explicit evidence | Each §4.1–§4.5 posture carries an evidence-for and evidence-against block whose every line cites a predecessor-record section or `<path> <locator>`; §4.6 matrix columns carry headline locators; no posture rests on assertion | PASS |
| VT-2 | No ADR creation | No protected-area writes performed; no ADR text appears in this record; ADR-relevant material appears only as recorded charter/DECOR context | PASS |
| VT-3 | No registry enhancement proposals | §4 contains posture and classification vocabulary only; no enhancement, redesign, or consolidation proposal appears; AC4's "no new first-class registry systems" posture is recorded, not acted on | PASS |
| VT-4 | No trait-schema design | §4.10 classifies existing domain separation; no schema, grammar, query language, or dependency language is defined | PASS |
| VT-5 | No RegistryHub redesign | §4.4 consumes ECOS-C:4's classification; no redesign, promotion, or designation proposal appears | PASS |
| VT-6 | No cognition-engine redesign/refactor/migration proposal | §4.8/§4.9 classify and preserve; the four FS-1 classifications remain distinct; zero modification candidates recorded (FS-2); special-treatment note under §4.12 | PASS |
| VT-7 | All future opportunities classified into Current ECOS / Future ECOS / Future GOV / Future DX / Future RC / Unknown with no implementation recommendation | §4.12 register: every row carries exactly one directive class; zero recommendation predicates; dispositions belong to C-R7/DECOR routing, charter evaluation, or future authority acts | PASS |

## 7. Success Condition Check (directive)

| Directive question | Recorded answer | Design/ADR/schema/enhancement/refactor/plan created? |
|---|---|---|
| What parts of O3 exist today? | O3-R2 deterministic behaviour (all three definition components + corroborating machinery); the coherent structure half of O3-R1 (one contract, one precedence, one substrate, one composition, no competing models); the capability-consumption and extension-mechanism and provider/canonical-contract halves of O3-R3/O3-R5; the de-facto composition half of O3-R4 (§4.1–4.5) | No |
| What parts of O3 do not exist today? | Capability-ranked lookup at lookup time (U-C2-1); any blueprint-domain referent (zero grep matches); a single unified discovery model across all six O8 domains (§4.7); "confirmed" definitive-entrypoint status beyond de-facto composition (non-hub primary path, four external surfaces, unknown usage share) | No |
| What parts are only partially evidenced? | O3-R1 family membership (legacy live-wired, chord handoff, usage share); O3-R3 hub-wide selection semantics + artefact layer; O3-R4 definitive status; O3-R5 blueprint domain + extension population + protocol depth; O8-R1 unification across domains | No |
| What role does RegistryHub actually satisfy within O3? | The convergence/composition/hosting/enforcement/termination substrate of the hub-mediated estate (ECOS-C:4 RH-7): it hosts evaluation and enforcement, carries metadata and identity access, converges entrypoints, and terminates typed — while resolution/trust/precedence/identity authority live in contracts, evaluators, registration guards, and freeze domains; de-facto composition evidenced, "definitive" confirmation not yet evidenced | No |
| What role does the cognition engine play as evidence? | Primary Evidence Source and Reference Implementation (deterministic selection + identity freeze + replay equivalence), secondary Shared-Infrastructure consumer of the hub, with ECOS-E as the recorded Future Alignment Target — consumed as evidence, preserved, not redesigned (§4.8–4.9) | No |
| Which discoveries belong to active ECOS work? | Register rows classed Current ECOS (rows 1, 3–13, 15–17): C-2 remainder (C-R7 status), posture-bounding unknowns (U-C1-1/3, U-C2-1/2/4, U-C1A-2, U-C1B-1), and ECOS-D/E/F-aligned census material (§4.12) | No |
| Which discoveries are better recorded for future programme work? | Future GOV (inheritance_sanity retirement), Future DX (P-5/P-8 recorded routing), Future RC (operator measurement U-C3-3), Future ECOS (O8 completion residual), Unknown Future Domain (blueprint referent U-C5-1) (§4.12) | No |

**Zero designs, ADRs, schemas, RegistryHub enhancements, cognition-engine refactors, or implementation plans appear in this record.**

## 8. Unknowns

| ID | Unknown | Evidence boundary |
|---|---|---|
| **U-C5-1 (new)** | The referent of "blueprints" in O3/O8 | Zero `blueprint` matches package-wide (grep this session); no blueprint category in the 8-value `RegistryCategory` or hub category set; nearest served artefact class is scenas (ADR-0058). Whether the term names an out-of-code concept, a synonym for an existing artefact class, or a future artefact class is an authority interpretation — recorded, not resolved |
| U-C1-1 (carried) | Legacy-vs-hub production usage share | Census §F7/§8; bounds O3-R1/O3-R4 |
| U-C1-2 (carried) | Plugin-category entry-point instances | Census §8; bounds O3-R5 extensions + O8 extension discovery |
| U-C1-3 (carried) | X.6 Protocol-family concrete implementations | Census §8; bounds O3-R5 protocol depth |
| U-C1A-2 (carried) | Runtime enforcement site of the hub→stdlib actor fallback | 1:A §7; bounds RA-6 mediation + O3-R4/O8 |
| U-C1B-1 (carried) | Recovery-lifecycle depth beyond restart-audit surfaces | 1:B §7; bounds O3-R2 |
| U-C2-1 (carried) | Capability-ranked lookup at lookup time | ECOS-C:2 §7 (none located); bounds O3-R3 |
| U-C2-2 (carried) | Registry-side activation/eviction lifecycle depth | ECOS-C:2 §7/SR-6; bounds O3-R2 |
| U-C2-3 (carried) | Full consumer set of `required_tool_capabilities` | ECOS-C:2 §7 |
| U-C2-4 (carried) | Exit-(d) validation-artefact population | `tests/results/ECOS/ECOS-C/` empty at survey and unchanged (read-only session); bounds O3-R3 criterion pointer |
| U-C3-1 (carried) | Knowledge-source surfaces | ECOS-C:3 §7 (none located); ECOS-F boundary |
| U-C3-2 (carried) | Chord-file dependency/requirement grammar | ECOS-C:3 §7 (unsurveyed) |
| U-C3-3 (carried) | `registry query` production usage share | ECOS-C:3 §7 |
| U-C3-4 (carried) | Capacity/pool-size traits | ECOS-C:3 §7 (absent) |
| U-C4-1 (carried) | Durable persistence of audit records/provenance chains | ECOS-C:4 §8 (single durable site, ECOS-E boundary) |
| U-C4-2 (carried) | Plugin-injected registries on the `get_entry` fallback path | ECOS-C:4 §8 (fallback exists, population uncensused) |

## 9. Consistency Verification

| # | Claim | Primary basis | Cross-check | Result |
|---|---|---|---|---|
| 1 | Posture rows assess exactly the ECOS-C:4 decomposed definitions, no new definitions invented | ECOS-C:4 §4.3 rows quoted §3 | Definitions in §4.1–4.5 match verbatim | PASS |
| 2 | Blueprint absence is a fresh, reproducible negative | Package grep `blueprint` over `chorais/chorais/**/*.py` — zero matches (§2 item 3) | Census §F2/§F4 (no blueprint category in any taxonomy) and hub category set (§F1) agree | PASS |
| 3 | O8 assessed separately, never folded into O3 | Directive + ECOS-C:4 §4.3 linkage note | §4.7 heading and matrix rule state independence; O8 absent from D1 | PASS |
| 4 | Posture ≠ exit determination | AC1 ("no outcome is claimed satisfied on analysis alone"); DECOR Exit Expectations | §1 standing distinction + every §4 answer defers criterion determination to authority; U-C2-4 state recorded unchanged | PASS |
| 5 | O3-R2 "Satisfied" is bounded, not absolute | Bounds rows (U-C2-2, U-C1B-1, U-C1-1) recorded in §4.2 | §4.6 matrix bounds column mirrors | PASS |
| 6 | O3-R3 refines SR-8 without contradiction | SR-8 "Partially Evidenced" (ECOS-C:2 §4.8) | §4.3 reaches the same classification at posture level with the same evidence set | PASS |
| 7 | FS-1 four classifications remain distinct | Directive requirement | §4.8 table: one row per class, no overlap claim; primary class marked | PASS |
| 8 | FS-3 domains never collapsed | ECOS-C:4 RH-4/VT-4 | §4.10 consumes the distinction record; adds only per-frame importance classification | PASS |
| 9 | FS-4/FS-5 classification-only | Directive ("no work migration; no new scope allocation"; "No recommendation that work be executed") | §4.11/§4.12 contain zero commissioning language; C-R7 and DECOR routing statuses quoted verbatim (rows 1–2) | PASS |
| 10 | All carried unknowns preserved with IDs | Predecessor §8 sections | §8 lists all fifteen carried IDs + one new (U-C5-1) | PASS |
| 11 | Read-only execution; suite untouched | §constraints; §2 method (two greps/reads + record reads only) | No code/test/docs writes; `tests/results/ECOS/ECOS-C/` state unchanged; no tests executed | PASS |
| 12 | FM-M2 canonical identifier; trial posture | C-R8; FM directive | Header `ECOS-C:5`; no version-header alignment performed | PASS |

## 10. Reconciliation

**PENDING** — disposition occurs at tranche reconciliation (DECOR-ECOS.3). No reconciliation claim is made in this record.

---

**End of record.** First formal O3 assessment complete on commissioned scope. Status: COMPLETE. The posture matrix (D1), O8 posture (D2), cognition boundary (D3), domain assessment (D4), opportunity register (D5), and alignment matrix (D6) stand as evidence for authority's criterion determinations and future commissioning decisions. Awaiting authority review.

---

## Authority Disposition (AD-ECOS-C-5, 2026-10-20)

Ruling received from **figurativelycthulhu** (Tech Lead) on this assessment's findings. Authority Record: **AD-ECOS-C-5**; disposition type: *Acceptance of Assessment, Interpretation, and Routing Determination*; recorded verbatim-structured. The posture matrix stands as ruled. The work unit is **ACCEPTED AS COMPLETE** for posture assessment, future-scope classification, authority decision support, and criterion evaluation input — the acceptance does not constitute tranche-exit determination, closure approval, remediation authorisation, or satisfaction of any Charter §11 criterion, and posture findings remain evidential classifications only.

| # | Disposition |
|---|---|
| 1 | Posture matrix **ratified** as the authoritative ECOS-C assessment baseline, all six rows accepted: O3-R1 **Partially Satisfied** (one coherent registry structure evidenced; membership convergence incomplete — live-wired legacy family elements and unresolved usage-share evidence); O3-R2 **Satisfied (evidence-bounded)** (deterministic selection, replay equivalence, identity assignment, precedence resolution, chord load behaviour; the executor's bounded caveats adopted without modification; not interpreted as a tranche-level completion claim); O3-R3 **Partially Satisfied** (capability awareness across multiple domains and consumers; hub-wide capability-ranked lookup semantics unevidenced); O3-R4 **Partially Satisfied** (de-facto composition, convergence, and enforcement substrate evidenced — not yet the definitive local entrypoint under the standards required for full posture elevation); O3-R5 **Partially Satisfied** (classification and associated bounds accepted); O8-R1 **Partially Satisfied** (independently assessable — shall not be collapsed into O3). |
| 2 | **Blueprint interpretation ruling (U-C5-1):** accepted as a valid assessment outcome; "blueprint" is presently unevidenced as an executable or registry-resident artefact class within the assessed estate → **Blueprint Status = Undefined Domain Concept**, pending future authority interpretation. Any implicit executor obligation to define, infer, implement, reinterpret, or retroactively map the term is **rejected**. No follow-on implementation activity is authorised from this finding. |
| 3 | **FS-1:** the four classifications are accepted (Evidence Sources · Reference Implementations · Shared Infrastructure · Future Alignment Targets). No cognition findings are absorbed into ECOS-C; no ECOS-C findings are absorbed into cognition work. |
| 4 | **FS-2:** HITL3-M preservation maintained; no cognition-defect interpretation accepted; no cognition-engine corrective work is authorised from ECOS-C findings. |
| 5 | **FS-3:** capabilities, traits, constraints, and identity are accepted as demonstrated-distinct, independent architectural domains. |
| 6 | **FS-4:** tranche routing classifications accepted; no new work commissioned; no future tranche ownership altered. |
| 7 | **FS-5:** the twenty-entry future-opportunity register classification model accepted without amendment; acceptance of classification does not constitute approval to commence any item. |
| 8 | **Criterion guidance:** this record provides admissible input toward Charter §11 criterion evaluation; **no criterion (a)–(g) is ruled satisfied within this disposition**; separate criterion determination remains required. Criterion-relevant until separately ruled: RegistryHub definitiveness questions; usage-share unknowns; discovery-model residuals; validation-artefact population considerations; blueprint-domain ambiguity. |
| 9 | **Result: no remediation commissioned; no additional ECOS-C work unit authorised; criterion determinations reserved to authority; tranche-closure decision deferred pending Charter §11 evaluation.** |

**Authority conclusions (adopted summary interpretation):**

- **Proven:** coherent registry structure · coherent precedence hierarchy · deterministic registry behaviour · RegistryHub convergence role · absence of competing resolution model · capability-aware consumption patterns.
- **Not Yet Proven:** full convergence of family membership · RegistryHub definitive status · production usage predominance · unified discovery completion · lookup-time capability ranking · blueprint-domain meaning.

Authority Disposition: COMPLETE. Session log: §7 (authority disposition record). The record body above is unchanged; this section records the disposition taken elsewhere and neither re-opens nor amends any finding of record.