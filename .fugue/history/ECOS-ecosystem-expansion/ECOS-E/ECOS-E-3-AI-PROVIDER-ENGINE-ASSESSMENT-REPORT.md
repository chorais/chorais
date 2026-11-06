# ECOS-E:3 — AI Provider Engine Assessment Report

## 1. Identification

| Field | Value |
|---|---|
| Programme | ECOS (ECOS-ecosystem-expansion) |
| Tranche | ECOS-E — Provider Expansion: Cognition & Memory |
| Work Unit | ECOS-E:3 — AI Provider Engine Assessment |
| Stream | C — Engine Specialisation |
| Classification | Assessment / Validation / Baseline Consumption |
| Status | COMPLETE — PENDING RECONCILIATION |
| Implementation Authority | NONE |
| Architecture Authority | NONE |
| Expected Outcome | AI Provider Engine Assessment Report (this artefact) |
| Consumer | ECOS-E:6 — Reference AI Providers (successor dependency MANDATORY) |
| Date | 2026-11-05 |
| Executor | Zed (for figurativelycthulhu, Programme Authority / Tech Lead) |

## 2. Consumed Inputs

### 2.1 Work-unit outputs

| Input | Role |
|---|---|
| `ECOS-E-1-AI-PROVIDER-CLASSIFICATION-REPORT.md` | Provider landscape evidence: §5 matrices, §7 deficiencies D-1…D-6, §10 escalations AE-1…AE-5, §11 ledger entries |
| `ECOS-E-1-EVIDENCE-A.md` / `ECOS-E-1-EVIDENCE-B.md` | Per-provider observation record (six-provider diversity set) |
| `ECOS-E-2-AI-PROVIDER-OBJECT-MODEL-V1.md` | **Object Model v1 — the declaration baseline under assessment** (authorised as such by `ECOS-E-2-AUTHORITY-CONTEXT-NOTE.md`) |
| Five ECOS-I Concern Records (`ECOS-I-CR-001…005`) | Reviewed to avoid duplicating or prematurely resolving reserved concerns |

### 2.2 Accepted baseline (read-only consumption; no modification)

| Decision | Sections consumed |
|---|---|
| ADR-0093 (EBA-P) | §2 host/boundary/engine responsibilities + M.4 precedent (engine-owned provider execution retired, S8); M1 single-crossing; M4 host-issued identity echo; M6 policy-gated registry-informed admission; M8 ownership separation; forbidden-ownership list; §8 Engine Onboarding Model; §11 recorded limitations ("no fourth EBA-P layer" for capability discovery) |
| ADR-0101 | §5.3 declaration schemas reserved for discovery; §6 version-is-identity; §7 composed identity; §10 hydration |
| ADR-0102 | §8 registration chain (Plugin→Manifest→Declaration→Hydration→Registry Object); §9 traits; §11 matching (requirement→matching→candidate production; §11.4 property tests; output = candidates only); §12 candidate sets governed by ADR-0104; §13 hydration + Consumption Principle |
| ADR-0103 | §5.4 observation subjects; §6 environment-owned resources (referenced, never owned); §7.2/§7.3 observation model (Observed ≠ Unknown ≠ Unavailable); §8.4 declared vs observed; §9.2 availability states |
| Code (verified) | `chorais/runtime/provider_runtime.py::invoke_provider` — host-side provider execution authority, X.9-gated; corroborated by `cognition/engine/runtime.py` comments ("execution authority remains with the host") |

## 3. Method

1. For each Object Model v1 slot (MA-1…MA-7), identify the EBA-P ownership surface the slot touches.
2. Ask the commission's question per slot: *can the accepted engine architecture consume, expose, select, govern, and execute against this slot without architectural change?*
3. Classify using the five-level scale: BASELINE SUFFICIENT / BASELINE SUFFICIENT WITH GUIDANCE / BASELINE PRESSURE / BASELINE DEFICIENCY / ARCHITECTURAL CONCERN.
4. Record pressure precisely — naming the exact section of the accepted baseline where strain is observed — without redesigning it (R1).
5. Apply the six-provider diversity set (Ollama, llama.cpp, vLLM, OpenAI-Compatible family, Exo, Unsloth) as the falsification set throughout (R2/R3).
6. Preserve the declaration/ownership boundary: provider owns declaration content; engine consumes it (R4).

Standing burden from the authority context: **"Why can this not be achieved using the accepted platform?"** — not "how should the platform change?" Every classification below is made under that burden.

## 4. Mapping Analyses

### MA-1 — Identity & Origin

**Object Model slot:** Identity & Origin (OMv1 §4.1; per-provider registry-object identity, per-surface declarations without independent identity, instances identified by observation).
**Assessment targets:** ADR-0101 (§5.3, §6, §7); ADR-0093 M4; ADR-0102 §8.

Assessment:

- OMv1 identity is exactly ADR-0101 composed identity (Plugin Identity + Registration Identity, version-is-identity). OMv1 adds no new identifier kind: surfaces are addressed provider-relatively, instances are ADR-0103 §5.4 observation subjects, capability sources are referenced not identified. **Nothing in OMv1 requires a new identity concept.**
- M4 requires the engine to echo host-issued identity and never derive it. OMv1's provider-relative surface addressing is compatible: the engine receives (provider, surface) references from the host and does not mint identity for either.
- Origin metadata (§4.8: INTERNAL / STANDARD_LIBRARY / WORKSPACE / PLUGIN) flows as declaration content through the boundary for governance consumption (M6/M8); no AI-specific origin behaviour is demanded by any of the six providers.

Falsification check (R2/R3): Exo's three shapes and llama.cpp's four shapes all resolve to one governed provider identity under this model — no single provider forces identity specialisation.

**Classification: BASELINE SUFFICIENT.**

### MA-2 — Protocol Surfaces

**Object Model slot:** Protocol Surfaces (OMv1 §4.2; per-surface declarations: shape, endpoint, encodings, auth-posture, constraints, capability-reachability).
**Assessment targets:** ADR-0093 boundary protocol (NATOS) and M1 single-crossing; ADR-0101 §5.3.

Assessment — this was flagged as the expected most important area; the commission asked specifically whether EBA-P "cares about OpenAI / Anthropic / Ollama / Native APIs":

- **It does not, and need not.** EBA-P's protocol is the *host↔engine seam* (NATOS boundary protocol). Provider-facing wire conventions (`ollama-native`, `openai-chat`, `websocket-realtime`, …) are **provider-owned declaration content** crossing the seam as manifest data (ADR-0101 §5.3 declaration schemas reserved for discovery). The two protocol concepts occupy different ownership planes and do not collide — confirmed in OMv1 §4.2 and unchanged here.
- **M1 compatibility:** multiple provider surfaces behind one engine boundary is the same shape as multiple capability declarations behind one boundary — one bridge ingress, one crossing. The single-crossing rule constrains how surfaces *cross the seam*, not how many exist. No provider in the set requires a second crossing.
- **M.4/S8 precedent materially reduces engine burden:** engine-owned provider execution was retired; provider invocation authority is host-side (`chorais/runtime/provider_runtime.py::invoke_provider`, X.9-gated). The engine therefore consumes surface declarations and produces capability-bearing candidates; it does not terminate provider wire protocols as an execution authority. Provider transport remains engine-internal detail.
- OMv1's placement decisions (streaming/encoding as surface attribute, not capability; "openai-compatible" not a trait) remove what would otherwise have been genuine pressure on the capability and trait slots.

Guidance required (not architecture change): the AI Provider Engine, when onboarded via ADR-0093 §8, must define its own M2 contract family such that per-surface declaration content (encodings, reachability, auth-posture) survives the boundary as validated declaration data — loud validation per ADR-0093 boundary responsibility. This is the §8 onboarding path doing its designed job.

**Classification: BASELINE SUFFICIENT WITH GUIDANCE.**

### MA-3 — Capabilities (incl. conditional gating)

**Object Model slot:** Capabilities + reachability Conditions (OMv1 §4.3; scopes model/configuration/deployment; surface-bindings; state verified/asserted/unknown).
**Assessment targets:** ADR-0102 §8 (registration), §11 (matching), §11.4 (property tests); ADR-0103 §9.2 (post-AE-4 confirmation).

Assessment:

- **Registration is clean.** ADR-0102 §8: capabilities describe registry objects and are not objects themselves. OMv1 capability declarations are manifest content hydrating onto the provider registry object — exactly the §8 chain. CED-5's extended vocabulary (rerank, image-generation, audio-in/out, fine-tune) needs no machinery change.
- **Conditions are lawful declaration content** (ADR-0101 §5.3 hook; AE-4 confirmation in OMv1 §9: §9.2 states describe evaluated outcomes, conditions are declaration-level, no ADR change).
- **The strain is in §11's matching vocabulary.** ADR-0102 §11 defines matching as requirement→matching→candidate production with output = candidates only, and §11.4 provides the property-test pattern for declared predicates. But §11's vocabulary contains **no condition-evaluation concept and no nested-declaration concept**: it does not name where in the requirement→matching→candidate flow a condition-bearing capability is evaluated, by whom (engine matching vs host selection vs admission), or how a condition's `state: unknown` propagates into candidate production. OMv1 conditions with surface-bindings *can* flow through matching as declaration data, and the §11.4 property-test pattern is the natural evaluation route — but the consumption pattern must be established by the successor, not read off the baseline.
- Honest boundary-check against ARCHITECTURAL CONCERN: the architecture does not *forbid* condition evaluation anywhere; the forbidden-ownership list is silent on it; §11.4 already evaluates declared predicates. The strain is vocabulary-shaped, not structure-shaped.

**Classification: BASELINE PRESSURE** — architecture works, strain observed precisely at ADR-0102 §11 (matching vocabulary has no condition-evaluation/nested-declaration concept). Recorded as PR-1 / CED-10. Not routed to ECOS-I at this stage: no architectural change is demonstrated necessary; ECOS-E:6 validation will show whether the strain resolves through consumption guidance or hardens into an architectural question.

### MA-4 — Traits

**Object Model slot:** Traits (OMv1 §4.4; descriptive, non-identity, extensible, attribute-carrying).
**Assessment targets:** ADR-0102 §9, §11.4.

Assessment:

- OMv1's trait positions (traits affect selection/execution descriptively; admission/governance consume origin not traits) sit inside ADR-0102 §9's model: descriptive, extensible, no fixed hierarchy, no admission-specific slot required.
- CED-6's attribute-carrying traits (mesh join-gates: cluster name, version/build matching; training methods: LoRA/QLoRA/DPO/GRPO) fit §9's extensibility without new trait machinery.
- Consumption guidance: §11.4 treats trait filtering as property tests against declared predicates. Attribute-carrying traits require those property tests to be **generically consumable** (the evaluator must handle attribute detail without per-trait engine code). §9.3 extensible traits already anticipate this; the guidance is that the AI Provider Engine's M2 contract family must carry trait attributes as opaque declaration data, not enumerated fields.

Falsification: Unsloth (training-first, thin serving) and Exo (mesh) — the two trait-heaviest providers — both remain representable through §9 extensibility.

**Classification: BASELINE SUFFICIENT WITH GUIDANCE.**

### MA-5 — Model Profiles

**Object Model slot:** Model Profiles (OMv1 §4.7; provider-owned declarations, *not* registry objects; carriers of model-scope facts: context window, dimensionality, modality, conditions).
**Assessment targets:** ADR-0093 engine selection/resolution responsibility; ADR-0102 §11/§12; ADR-0103 §8.4.

Assessment — this was flagged as the expected pressure area; the evidence confirms it:

- **Not a registry object:** OMv1 deliberately keeps Model Profiles as provider-owned declaration content (no cross-provider model identity is evidenced). The registry-object machinery of ADR-0102 §8 therefore does not receive model profiles through hydration — they exist inside the provider declaration. An engine consuming "the provider family" must reach *inside* a declaration to match over model-scope facts.
- **Model-scope condition evaluation:** capability conditions scoped `model` (vLLM pooling class, Ollama reasoning models, OpenAI dimension-dependent embeddings) mean correct candidate production requires the engine to evaluate conditions against model-profile facts *and* environment observations *and* provider configuration simultaneously. §11's flat requirement→matching→candidate vocabulary again has no named pattern for this (compounding PR-1).
- **Selection-time answerability:** OMv1's stated purpose — "what will this capability actually deliver?" answerable at selection time — pushes model-scope facts into ADR-0104's select→resolve→admit→execute flow (§12 routes candidate sets there). ADR-0104 separation is preserved structurally, but the *content* of candidates must now carry model-profile-derived facts, which is new consumer-side behaviour built entirely on existing architecture.
- Honest boundary-check: no architectural rule is violated — model profiles are declaration content, matching consumes declarations, ADR-0104 owns selection. The strain is the absence of a named consumption pattern for matching/selection over nested declaration facts. Whether that absence is guidance-shaped or architecture-shaped cannot be fully resolved by assessment; it requires ECOS-E:6 validation with real providers.

**Classification: BASELINE PRESSURE** — recorded as PR-2 / CED-11. Escalation candidate held: if ECOS-E:6 shows model-profile matching cannot be expressed through declaration consumption without new architectural primitives, this graduates (authority disposition) to an ECOS-I concern record.

### MA-6 — Constraints

**Object Model slot:** Constraints (OMv1 §4.8 + per-surface constraint notes; e.g. "parameter subset — no logprobs/tool_choice"; "/invocations unauthenticated").
**Assessment targets:** ADR-0093 governance consumption; ADR-0102 §11/§12.

Assessment — constraint classification by consumption plane:

| Constraint class | Examples (evidence) | Consumption plane | Baseline home |
|---|---|---|---|
| Informational | Surface parameter subsets (Ollama `/v1` documented subset) | Declaration content; candidate annotation | ADR-0101 §5.3 |
| Selection-relevant | `num_ctx` unsettable via `/v1` → affects surface choice | Candidate production / §11.4 property tests | ADR-0102 §11.4 |
| Governance-relevant | Unauthenticated `/invocations` (vLLM auth gap); origin/constraint posture | Host governance; M6 policy-gated admission | ADR-0093 M6; ADR-0102 §8 |
| Execution-relevant | Concurrency posture, rate limits (provider-scope, OMv1 §4.5) | Host provider runtime at invocation | `chorais/runtime/provider_runtime.py` (X.9-gated) |

Every constraint class OMv1 produces has an existing consumption home. The engine owns none of them (R4: provider owns the constraint declaration; host governance and provider runtime consume the relevant classes). Guidance: the AI Provider Engine's contract family must distinguish the four classes so governance-relevant constraints reach M6 and execution-relevant constraints reach the host runtime rather than dying as engine-internal annotations.

**Classification: BASELINE SUFFICIENT WITH GUIDANCE.**

### MA-7 — Environment Interaction (Ownership-Separation Validation)

**Object Model slot:** Environment observations (ADR-0103) as one of three ownership scopes (OMv1 §4.5).
**Assessment targets:** ADR-0103 §5.1/§6/§7.3/§8.4; ADR-0093 M6/M8 and forbidden-ownership list.

Assessment — the commission requires explicit validation of Environment/Provider/Model ownership separation:

- **Environment scope = ADR-0103 exactly.** OMv1's `environment` facts are ADR-0103 observed Resources, owned by execution environments, referenced never owned (§6). The engine consumes environment facts **as host-supplied observations** — it never observes environment state on its own authority, matching the forbidden-ownership list (engines do not own registry, identity issuance, policy, orchestration, persistence — environment observation is likewise host-mediated).
- **Provider scope = declaration content** (concurrency posture, rate limits) — ADR-0103 §8.4's declared-characteristic class, hydrating per ADR-0102 §8.
- **Model scope = Model Profiles** (MA-5) — declared, provider-owned.
- **Separation is preserved end-to-end:** M8 (ownership separation) and M6 (policy-gated, registry-informed admission) require the engine to treat the three scopes as distinct inputs from distinct owners. OMv1's three-scope split *strengthens* conformance: D-4's error (collapsing context/dimensionality into provider facts, or hardware into provider declarations) would have produced ownership confusion at the boundary; the split does not.
- §7.3 semantics (Observed ≠ Unknown ≠ Unavailable, never collapsed) flow through unchanged; OMv1 condition `state` vocabulary reuses it directly.

**Classification: BASELINE SUFFICIENT.**

## 5. Mandatory Mapping Matrix

| Slot | EBA-P Already Owns? | EBA-P Consumes? | EBA-P Ignores? | Pressure Exists? |
|---|---|---|---|---|
| Identity & Origin | Host owns registry & identity issuance (M4: engine echoes, never derives) | Yes — declaration content via boundary | No | **No** |
| Protocol Surfaces | No (provider-owned declarations; boundary protocol NATOS is a different plane) | Yes — validated declaration data across the seam | Provider-facing wire shapes ignored by boundary protocol (correct by design) | No (guidance only: M2 contract family at §8 onboarding) |
| Capabilities | Engine owns capability (EBA-P responsibility); registered per ADR-0102 §8 | Yes — declarations hydrate; matching consumes | No | **Yes — PR-1** (§11 matching vocabulary lacks condition-evaluation concept) |
| Traits | No (registry-object descriptive content) | Yes — §11.4 property tests | No | No (guidance: generic attribute consumption) |
| Model Profiles | No (provider-owned declaration content, not a registry object) | Must — matching/selection over model-scope facts | Partly — §11/§12 have no named pattern for nested-declaration consumption | **Yes — PR-2** (no named consumption pattern) |
| Constraints | Host owns governance consumption (M6); host runtime owns execution consumption | Yes — four consumption planes (MA-6 table) | No | No (guidance: constraint-class distinction in contract family) |
| Environment Observations | Host/environment owns (ADR-0103 §6); engine consumes host-supplied observations only | Yes — referenced, never owned | No | **No** |

## 6. Engine Sufficiency Assessment — Summary

| Area | Classification |
|---|---|
| MA-1 Identity & Origin | BASELINE SUFFICIENT |
| MA-2 Protocol Surfaces | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-3 Capabilities (conditional) | BASELINE PRESSURE |
| MA-4 Traits | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-5 Model Profiles | BASELINE PRESSURE |
| MA-6 Constraints | BASELINE SUFFICIENT WITH GUIDANCE |
| MA-7 Environment Interaction | BASELINE SUFFICIENT |

**Counts:** BASELINE SUFFICIENT ×2 · SUFFICIENT WITH GUIDANCE ×3 · PRESSURE ×2 · DEFICIENCY ×0 · ARCHITECTURAL CONCERN ×0.

**Central-question determination:** **Yes — the accepted EBA-P engine architecture can faithfully consume, expose, select, govern, and execute against AI Provider Object Model v1 without architectural modification.** The two pressure areas are consumption-pattern gaps (vocabulary/pattern-shaped), not demonstrated structural deficiencies. No slot required, and none received, an architecture change in this assessment.

Critically, the accepted baseline was not merely *tolerant* of the object model — several of its provisions actively carry the model: ADR-0101 §5.3 (declaration schemas) makes OMv1 content lawful; ADR-0102 §9/§11.4 (extensible traits, property tests) consumes traits and conditions; ADR-0093 M.4/S8 (host-side provider execution) removes transport burden from the engine; ADR-0103 §7.3 (unknown semantics) supplies condition-state honesty. ADR-0093 §11's finding — "no fourth EBA-P layer is required" for capability discovery — is re-validated under a far more diverse model than existed when it was recorded.

## 7. Pressure Register

| ID | Pressure | Location in accepted baseline | Evidence | Disposition |
|---|---|---|---|---|
| PR-1 | §11 matching vocabulary has no condition-evaluation or nested-declaration concept; where conditional capabilities are evaluated (engine matching / host selection / admission) is unnamed | ADR-0102 §11 (compounded by OMv1 §4.3 conditions + surface-bindings) | MA-3 | CED-10; consumption guidance to be established by ECOS-E:6; escalate to ECOS-I only if validation shows architectural strain |
| PR-2 | No named consumption pattern for matching/selection over nested declaration facts (model profiles inside provider declarations) | ADR-0102 §11/§12; ADR-0104 select→resolve→admit→execute boundary | MA-5 | CED-11; ECOS-E:6 validation is the deciding consumer; escalation candidate held for authority |
| PR-3 | Capability reachability is per-surface (surface-bindings); matching must produce surface-annotated candidates — candidate granularity (per provider? per surface?) is unnamed | ADR-0102 §11 → §12 (ADR-0104 candidate sets) | MA-2/MA-3 (Exo 3 shapes, llama.cpp 4 shapes; Ollama `/v1` subset) | CED-12; ECOS-E:6 |

No pressure reached BASELINE DEFICIENCY: in each case the architecture *works* — strain is the absence of a named consumption pattern, which is successor-work guidance territory per ADR-0102 §13 and ADR-0103 §8.4's own successor-work framing.

## 8. ADR-0102 §13 Consumption Principle — ECOS-E:6 Prerequisites

ADR-0102 §13 obliges successor implementation to inventory existing capability-enforcement surfaces and disposition ADR-0068 before any new catalogue. **This work unit performs neither** (implementation authority NONE) but records the obligation as a mandatory ECOS-E:6 prerequisite:

1. **Inventory** (per §13): provider-capability admissibility envelope path (currently test-fixture-only); evaluator required/provided compatibility; governance capability-class checks; persona routing gates; tool & provider invocation gates.
2. **Disposition ADR-0068** (Provider Capability Catalogue) before any new catalogue is adopted for AI providers.
3. Condition-evaluation (PR-1) and model-profile matching (PR-2) must be designed *against* that inventory, not in parallel to it.

## 9. Illustrative Selection Walkthrough (optional artefact)

Requirement: `embed` with dimensionality ≥ 1536. Candidate: vLLM (provider `X@v`, embedding surface), per OMv1 §8 coverage.

1. **Requirement crossing (M1):** requirement enters via the engine's single bridge ingress; NATOS boundary protocol; loud validation of the requirement contract (engine's M2 family — §8 onboarding).
2. **Matching (ADR-0102 §11):** engine matches the `embed` capability declaration. Conditions attach: vLLM embeddings carry `model`/`deployment` scope conditions (pooling class; deployment-exclusive posture) — OMv1 §4.3. §11.4 property-test pattern is the evaluation route (PR-1: pattern unnamed in §11, recorded as pressure, not patched here).
3. **Candidate production:** output = candidates only. Candidate carries surface-binding (embedding surface), condition states (`verified`/`asserted`/`unknown` per ADR-0103 §7.3), and model-profile facts (dimensionality — model-scope declaration). Engine does not select (ADR-0104 owns selection per §12).
4. **Selection/Resolution (ADR-0104):** host selects among candidates with conditions + model facts; divergence between declared and observed state resolves in favour of observation (ADR-0103 §8.4).
5. **Admission (M6):** policy-gated, registry-informed; origin/constraint metadata consumed by host governance; identity echoed per M4 — never engine-derived.
6. **Execution (M.4/S8):** provider invocation authority is host-side — `chorais/runtime/provider_runtime.py::invoke_provider`, X.9-gated. The engine does not execute provider calls; execution-relevant constraints (provider-scope) flow to the host runtime.

Every step lands on an existing architectural provision; no step required new architecture. The walkthrough is illustrative and creates no precedent (§10 of the commission: optional output).

## 10. Architecture Escalation Register — Update

| Candidate | Source | Assessment outcome |
|---|---|---|
| AE-1 Transport/encoding declaration | ECOS-E:1 | **No engine-architecture pressure.** OMv1 placed encodings as surface attribute (provider-owned); EBA-P boundary protocol is a different plane (MA-2). CR-001 retirement candidate pending ECOS-E:6 — unchanged. |
| AE-2 Embedding boundary | ECOS-E:1 | No engine-architecture pressure. AI-side representation (conditions + model profiles) consumed by baseline (MA-3/MA-5); cross-family question remains ROUTED (CR-002). |
| AE-3 Provider identity granularity | ECOS-E:1 | **No engine-architecture pressure.** Per-provider identity consumed unchanged via ADR-0101/M4 (MA-1). CR-003 retirement candidate pending ECOS-E:6 — unchanged. |
| AE-4 Deployment-gated capability semantics | ECOS-E:1 | **Confirmed resolved within baseline** (OMv1 §9 + MA-3): declaration-level conditions + §9.2 outcome states; no ADR change. CR-004 retirement candidate pending ECOS-E:6 — unchanged. |
| AE-5 Authentication posture metadata | ECOS-E:1 | No engine-architecture pressure. Descriptive per-surface `auth-posture` consumed as declaration content at M6 (MA-2/MA-6); trust definition remains ECOS-H/ECOS-I territory (CR-005 remains ROUTED). |
| **NEW — conditional-capability matching vocabulary (PR-1)** | ECOS-E:3 | Not escalated. Guidance-shaped; ECOS-E:6 decides. |
| **NEW — model-profile matching/selection pattern (PR-2)** | ECOS-E:3 | **Escalation candidate held** for authority: graduates to an ECOS-I concern record only if ECOS-E:6 validation shows architectural strain. No concern record created at assessment stage. |

## 11. Contract Evolution Delta Ledger — Updates

New entries (append to ledger §4; see ledger edit in session-log §13):

| ID | Work Unit | Observed Pressure | Type | Evidence | Disposition | Stream |
|---|---|---|---|---|---|---|
| CED-10 | ECOS-E:3 | ADR-0102 §11 matching vocabulary lacks a condition-evaluation / nested-declaration concept; evaluation locus for conditional capabilities unnamed | Escalation (deferred question) | Report MA-3, PR-1 | OPEN — consumption guidance owned by ECOS-E:6; escalate to ECOS-I only if architectural strain emerges | C |
| CED-11 | ECOS-E:3 | No named consumption pattern for matching/selection over nested declaration facts (model profiles within provider declarations) | Escalation (deferred question) | Report MA-5, PR-2 | OPEN — ECOS-E:6 validation is deciding consumer; escalation candidate held for authority | C |
| CED-12 | ECOS-E:3 | Per-surface capability reachability requires surface-annotated candidate production; candidate granularity unnamed in §11→§12 flow | Escalation (deferred question) | Report PR-3 | OPEN — ECOS-E:6 | C |

CED-9 (DE-2/DE-3) remains OPEN and untouched. No entry in this ledger constitutes a contract or architecture decision.

## 12. Risk Compliance

| Risk | Compliance |
|---|---|
| R1 Architecture drift | No architecture was redesigned. Every strain is recorded at its exact baseline location and routed (PR-1…PR-3); escalation is held for authority, not self-executed. |
| R2 Provider bias | The engine assessment consumed the six-provider diversity set; Exo (3 shapes, flag-gated capability, absent embeddings, mesh) and Unsloth (training-first) served as falsification cases. No provider forced engine specialisation. |
| R3 Consumer bias | Assessments are made against the provider *family* model (OMv1), not against the sample set; MA-5's pressure exists precisely because the family (not Ollama) demands model-profile matching. |
| R4 False deficiencies | Declaration/ownership boundary preserved throughout: provider owns declaration content (surfaces, conditions, traits, profiles, constraints); engine consumes declarations and owns capability matching only. No declaration content was classified as engine responsibility. |

## 13. Closure Determination

### Against commission closure criteria

- Every object-model slot (MA-1…MA-7) mapped to EBA-P responsibility — **done** (mandatory matrix §5).
- Every pressure area classified on the five-level scale — **done** (§6); zero DEFICIENCY, zero ARCHITECTURAL CONCERN.
- Every architectural concern dismissed / recorded / routed — **done** (§10: five AE candidates resolved as no-pressure; PR-1/PR-3 recorded and routed to ECOS-E:6; PR-2 recorded, escalation candidate held for authority).
- Determination on whether EBA-P can host OMv1 without architecture modification — **Yes, with recorded pressures** (§6).

### Closure Question

> Can the accepted EBA-P engine architecture faithfully consume AI Provider Object Model v1, and if not, exactly where does evidence show pressure?

**Answered:** Yes, it can — faithfully, and without architectural modification. Where evidence shows pressure, it is exactly here: **ADR-0102 §11's matching vocabulary has no named pattern for (a) condition evaluation on conditional capabilities, (b) matching/selection over nested model-profile declarations, and (c) surface-annotated candidate production.** All three are consumption-pattern gaps recorded as PR-1…PR-3 / CED-10…CED-12, with ECOS-E:6 as the deciding validation consumer — assessment, not implementation, and no architecture modified.

**Recommendation to Authority:** ECOS-E:3 is ready for reconciliation and closure as SUCCESSFUL, per E-R1 (baseline not redefined), E-R6 (EBA-P compliance maintained; deviations none), and E-R8 (escalations recorded and routed, not self-executed).