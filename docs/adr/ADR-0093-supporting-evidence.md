# ADR-0093 Supporting Evidence Report

| Field | Value |
|---|---|
| **Status** | Supporting evidence for ADR-0093 (EBA-P) — **Ratified** (tech-lead ruling, 2026-10-01) |
| **Date** | 2026-10-01 |
| **Tranche** | HITL-3 / Batch M — post-M.4-closure architecture authoring |
| **Authority** | Calum (figurativelycthulhu, tech lead) — authoring directive 2026-10-01 |
| **Executor** | Zed (GC) |
| **Companion ADR** | `docs/adr/ADR-0093-engine-boundary-architecture-and-protocol.md` |
| **Mode constraints** | Architecture authoring only. No production code changes, no test changes, no behavioural changes, no implementation work. The only writes performed are this report, the ADR, the amendment review (plus the session-log record) — including the surgical amendment recorded below. |
| **Amendment** | 2026-10-01 — surgical amendment: registry codified as a Host authority concern (directive: registry belongs to Host; no fourth layer) — **ACCEPTED** by tech-lead ruling, 2026-10-01. See `ADR-0093-amendment-review-registry-ownership.md`. |
| **Path convention** | Package-relative paths as used by the governing M.4 documents (`chorais/runtime/persona_executor.py` denotes `chorais/chorais/runtime/persona_executor.py`; `cognition/...` is repo-root resident). All code anchors re-verified 2026-10-01 against the current tree. |

---

## 0. Purpose and Method

This report discharges the directive requirement that ADR-0093 be produced with a
supporting evidence report identifying:

- the M.4 evidence relied upon,
- assumptions,
- exclusions,
- deferred concerns.

**Method — derivation discipline.** The directive's primary question was: *"Using ONLY
evidence gathered during M.4, answer: what architecture was actually proven to work?"*
Every normative rule in ADR-0093 was therefore written by extraction, not invention:

1. The rule was stated as it was implemented and validated in M.4 (S1–S8).
2. The rule was traced to the ruling that authorised it (ADR-0092, D-1…D-10, R1…R12,
   DR-1, DR-S3, DR-S6-1..5, DR-S7-1) and to the review evidence that verified it
   (M.4.2 ownership review; M.4 Final Acceptance Assessment reports 1–8).
3. The rule was generalised from "cognition" to "engine family" **only where the M.4
   evidence itself shows the property is engine-independent** (Final Acceptance §2.4
   and §7 assessed portability of transport abstraction, ownership separation, identity
   lifecycle, replay model, NATOS alignment).
4. Where M.4 evidence does **not** establish a generalisation, the ADR records it as an
   assumption, an exclusion, or a deferred concern — never as a guaranteed property.

**Verification performed for this report (2026-10-01):** direct reads of the boundary
contract family (`cognition/delegation/contracts.py`), the bridge facade
(`cognition/engine/runtime.py`), the NATOS V1 taxonomy (`chorais/natos/natos_envelope.py`),
the identity module (`chorais/natos/execution_identity.py`), the policy owner
(`chorais/runtime/orchestration/identity_governance.py`), and the production seam
(`chorais/runtime/persona_executor.py`), plus targeted greps of all governing anchors.
Deeper censuses (crossing census, absence verification of retired surfaces, import
analysis) were performed by the M.4 Final Acceptance Assessment on the same tree and are
cited rather than repeated.

---

## 1. Evidence Inventory — M.4 evidence relied upon

### 1.1 Design and governance evidence (M.4.0 → M.4.3)

| Artefact | What it establishes that ADR-0093 relies on |
|---|---|
| `docs/design/cognition/delegation-boundary-design.md` (M.4.0, RULED) | Q-M4-1 Option C (NATOS = inter-authority lingua franca at boundary granularity; boundary = NATOS, internals = native); D-1…D-10; the decision-package model that separated recommendation from ruling |
| `docs/design/cognition/delegation-implementation-readiness.md` (M.4.1) | Consolidated rulings into an implementation handoff; §9 identity lifecycle (D-8); §4.3 echo-or-produce response rule |
| `docs/design/cognition/implementation-surface-ownership-review.md` (M.4.2, AUTHORITATIVE) | The ownership map (which surface owns which intent, with importer censuses); the duplicate-intent matrix (WS E); mutation > extension > creation with burden of proof; the rule that friction extends the authoritative owner |
| `docs/design/cognition/m4-implementation-authorisation-package.md` (M.4.3) | Stage scope boundaries; sole-approved-creation rule (`cognition/delegation/contracts.py`); validation classes (unit/integration/golden/dark) |
| `conversation_history/HITL-3/Batch-M/session-log.md` §16, §16.29 | Rulings DR-1, DR-S3 (seam semantics + sub-rulings), DR-S6-1..5 (query lineage), DR-S7-1 (Mode B policy consult); tranche closure ratification |
| `docs/adr/0001-runtime-registry-hub-architecture.md` (Accepted) and the registry ADR series (`0002…0052`) | Registry-architecture precedent: the runtime hub was created to eliminate duplicated, incompatible registry surfaces (the founding duplicate-registry anti-pattern); models for reference precedence, provenance, compatibility, security, and federation already exist |
| `docs/adr/0068-provider-capability-catalogue.md` (Proposed) | Capability metadata is established as a documentation layer — "documentation-only and not a runtime registry"; capability discovery rides the same host-owned reference discipline rather than forming a separate runtime layer |

### 1.2 Implementation evidence (S1–S8)

| Stage | What it proved | ADR-0093 rules grounded in it |
|---|---|---|
| S1 — Contract family + packaging | Boundary-owned explicit contracts; loud validation semantics (`TypeError`/`ValueError`; unknown keys rejected; query verbatim); import-direction guard frozen at the corrected baseline (tech-lead ruling: baseline = what exists); docstring-only packaging for dormant families | M2, M5, M8 |
| S2 — NATOS taxonomy extension | V1 extended with `delegation.request`/`delegation.response`; V2 untouched (version-detection capability); no second representation | M3; transport versioning |
| S3 — Delegation seam | X.9 gate → `DelegationProfile` consult → bridge ordering; default-green; DR-S3 sub-rulings (actor_reference targets; `max_depth` counts bridge crossings; `require_explicit` composition; exact string match) | M6; host governance authority |
| S6 — Query-lineage repair | Canonical task-input lineage (producer-side repair; `DelegationRequest.query → user_intent → prompt query → renderer USER`); query is canonical task input, not the prompt | Boundary translation without semantic mutation; §"does not guarantee" (prompt projection) |
| S4 — D-8 identity lifecycle | Host-side stable-field identity; wall-clock exclusion; per-scena-execution counters; per-attempt issue semantics; echo-or-produce; loud failure semantics; replay-echo enforcement | M4; §9 identity/replay model |
| S7 — Mode B CLI uplift | One cognition runtime shared by both modes; execution-context distinction (R7/R8); registered CLI surface; real bridge exercised end to end | M1; O3 harness mode |
| S5 — Pseudo-envelope retirement | Fabricated transport/replay/registry authorities retired after R9 extraction review; standing retirement principle applied with connection/purpose evidence | §7 anti-patterns P6/P7/P8; retirement guidance |
| S8 — Provider-invoker retirement | Would-be second provider authority retired; provider authority singular and Chorais-owned | §7 anti-pattern P1; host authority singularity |

### 1.3 Review evidence (M.4 Final Acceptance Assessment)

`docs/design/cognition/m4-final-acceptance-assessment.md` — reports 1–8, the primary
verification base:

| Report | ADR-0093 reliance |
|---|---|
| R1 — Authoritative execution path | Layer model (§1); host/boundary/engine step attribution; sequence convergence of two ingress modes on one bridge |
| R2 — Envelope transformation | Boundary translation duties (§3): contracts, validation, transport, materialisation/dematerialisation, information accounting (preserved/transformed/discarded) |
| R3 — Identity/replayability | §9 identity and replay model; determinism scope statement (infrastructure vs response content) |
| R4 — Prompt construction | Task-input lineage; the "query is not the prompt" boundary of EBA-P guarantees |
| R5 — Mode A / Mode B | O3 harness mode; one-runtime evidence; execution-context distinction |
| R6 — Authority retirement | Anti-pattern register (§7): every retirement verified by absence; one-of-each verdicts |
| R7 — ECOS/future readiness | §11 suitability assessment (strengths/limitations/cautions/scaling), incl. contract schema-versioning debt and per-engine facade translation |
| R8 — Gap analysis | What EBA-P does **not** guarantee (engine-internal quality, cluster semantics, governance-ingress design, ingress convergence) |

### 1.4 Validation evidence

- `tests/results/HITL-3/Batch-M/testsuite-M4.json` — tranche aggregate: **17,933 passed /
  0 failed / 17 standing skips** (unit, integration, golden, dark).
- Key pinning tests cited by ADR-0093: S1 import-direction guard; S5/S8
  `test_response_originates_from_the_one_bridge`; S4 `test_recording_validates_without_redelegation`
  (bridge monkeypatched to raise; recording still validates); S3/S7 hydration-fidelity
  and round-trip tests; V2-protection tests (V2 unchanged, no delegation members,
  enum cardinality pinned).

---

## 2. Derivation Map — ADR-0093 rule → M.4 evidence

| ADR-0093 rule | Source ruling | M.4 implementation evidence | Verification status |
|---|---|---|---|
| Layer model: Host / Boundary / Engine | ADR-0092 §1–§2; D-1 | Seam (`persona_executor.py:341-383,470-523`), facade (`runtime.py:172-235`), orchestrator split | Verified (Final Acceptance R1) |
| Single crossing per family (M1) | M.4 authorisation ("one bridge") | Census: `execute_delegation` defined once, 2 production callers, all other refs test-side | Verified (Final Acceptance R1, R6) |
| Explicit boundary contracts (M2) | D-3 + caveat; M.4.3 sole-approved creation | `contracts.py:1-80`; frozen slots; loud `from_dict` | Verified (S1 suite; read 2026-10-01) |
| NATOS boundary representation (M3) | Q-M4-1 Option C; R1 | `natos_envelope.py:24-34,67-74` (R1 comment in-code); V2 untouched | Verified (S2 suite + V2-protection tests; read 2026-10-01) |
| Host-issued identity, echo carriage (M4) | D-8 (fully ratified); DR-1 | `execution_identity.py:178-183,233-247,262-272`; echo block `runtime.py:230-235`; double enforcement `persona_executor.py:737-778` | Verified (S4 suite; read 2026-10-01) |
| Loud boundary validation (M5) | M-S9; S1 secondary defaults | `runtime.py:197-212`; `contracts.py:193-215`; loud identity at materialisation `persona_executor.py:698-701` | Verified (S1 suite; read 2026-10-01) |
| Policy-gated admission (M6) | R4; DR-S3 (+ 4 sub-rulings + default-green clarification) | `persona_executor.py:341-383` (X.9 first), `:511-521` (policy), `:549-563` (authorisation) | Verified (S3 suite; read 2026-10-01) |
| Recorded-artefact replay (M7) | D-7 | S4 integration test (bridge monkeypatched to raise; recording validates) | Verified (S4 suite) |
| Ownership separation (M8) | S1 import-direction ruling (Option 1: baseline = what exists; set may shrink, not grow) | `contracts.py:10-21`; facade comment `runtime.py:172-180`; guard test | Verified (S1 suite; read 2026-10-01) |
| Governance read-only carriage (M9) | D-5 | `contracts.py:61-65`; governance envelope defaults at facade translation | Verified (S1/S3 suites) |
| Host authority singularity (identity/policy/persistence/replay/audit/provider) | ADR-0092 §1; R2/R3/R4; D-4/D-7 | `identity_governance.py:597-607`; `execution_identity.py:262-272`; `provider_runtime.py:239`; S5/S8 retirements verified by absence | Verified (Final Acceptance R6) |
| Registry as a Host authority concern (§2 Registry row; Registry-versus-Resolution §4; single-registry-owner property §6; P10 §7; onboarding steps 1/7 §8) | R5 (hub pass-through; no parallel registry-resolution path); ADR-0001; ADR-0068 | `chorais/execution/hub.py:190-245`; `cognition/registry/resolve.py:159-175,289-295`; `persona_executor.py:723-733` | Verified (reads 2026-10-01, amendment session) |
| Engine owns capability; internals native | Q-M4-1 Option C; ADR-0092 §1 | Orchestrator execution; `_delegation_execution_context` translation; renderer/prompt builder native | Verified (Final Acceptance R1, R4) |
| Determinism scope statement | D-8 ratification; Final Acceptance §3.2 | Identity layer TRUE for "identical inputs → identical identities/artefacts regardless of execution time"; two precisely-scoped operational exceptions (both excluded from identity by construction) | Verified (S4 suite + Final Acceptance R3) |
| Onboarding model (§8) | M.4 stage sequence as the proven instance | S1→S8 stage outcomes map 1:1 onto onboarding steps 1–9 | Derived from verified stages |
| Anti-pattern register (§7) | D-10; R2/R3/R6/R9; M.4.2 WS E | S5/S7/S8 retirements verified by absence; duplicate-intent matrix | Verified (Final Acceptance R6) |
| ECOS suitability (§11) | Final Acceptance §2.4, §7 | Extensibility assessment; couplings-to-note; portability assessment | Assessed (pattern-level), not exercised |

---

## 3. Assumptions

Explicit assumptions under which ADR-0093's generalisations hold. Each is labelled; none
is silently baked into a guarantee.

| # | Assumption | Basis | If falsified |
|---|---|---|---|
| A1 | Future engine families will present capability through actor-type-shaped references and the ADR-0092 authority vocabulary | `ActorType` already encodes the capability model rather than a concrete engine (Final Acceptance §2.4) | New actor classes or authorities would be needed → fresh tech-lead ruling (never self-authorised) |
| A2 | Host-layout parameterisation (`repo_root`, `runtime_hub`) remains acceptable while engines integrate within the Chorais repository | Current crossing signatures (`runtime.py:182-188`) | External-runtime/multi-host families require parameterisation before onboarding (§8 caveat) |
| A3 | M.5 work (provider-execution wiring, engine activation) will not alter boundary contract shapes | M.4/M.5 boundary rulings (R11; Final Acceptance R8) | If contract shapes change, EBA-P compliance review re-applies to the modified family |
| A4 | The six-authority model of ADR-0092 remains the authority vocabulary; EBA-P adds no authorities | ADR-0092 §1 ratified; standing rule against new ownership surfaces | A new authority requires a fresh ADR/ruling, not an EBA-P amendment |
| A5 | NATOS V1 remains the single boundary taxonomy; V2 remains a version-detection/verification capability, not an extension vehicle | R1 (confirmed at M.4.2 and S2); zero delegation members in V2 | A taxonomy change is a fresh ruling (V2 extension or V3 explicitly prohibited today) |
| A6 | Engine capability classes reachable in future (ECOS, plugin, analysis, simulation, planning) can be admitted through the §8 workflow without new bridge kinds beyond their contract + taxonomy allocation | Transport abstraction proven extensible at S2 | The onboarding workflow would need amendment — a future ADR, not a silent change |
| A7 | The `RuntimeRegistryHub` category model (with the `extra_registries` extension point) covers the routing needs of future engine families | The hub accepts extension categories (`hub.py:236`); ADR-0001 architecture | A new registry *category* enters via the hub extension point; a new registry *authority* still requires a fresh ruling |

---

## 4. Exclusions — what the M.4 evidence does NOT establish

These are claims ADR-0093 deliberately does **not** make, because no M.4 evidence
supports them. They mirror §"What EBA-P Does Not Guarantee" in the ADR; recorded here
with the reason for exclusion.

| # | Excluded claim | Why excluded |
|---|---|---|
| X1 | Multi-engine concurrent operation is proven | Only one engine family (cognition) has crossed the boundary; the pattern is assessed portable (Final Acceptance §7) but never exercised for a second family |
| X2 | Engine-internal correctness/quality | The cognition engine's deficiency register (fabricated execution, inert consensus/arbitration, adapter hardcoding, stub families) is R11-confirmed M.5 work; the boundary transports truthfully regardless |
| X3 | Response-content determinism for probabilistic capabilities | Delegated cognition is currently deterministic scaffolding *because* provider execution is not wired inside cognition (M.5); once wired, content becomes probabilistic — the guarantee is infrastructure-only |
| X4 | External-runtime / multi-host operation | Crossing parameters assume the host repository layout; no external runtime has crossed the boundary |
| X5 | Performance/throughput characteristics of the boundary | Never measured in M.4; out of scope |
| X6 | Cluster fan-out delegation semantics | Deferred under §16.25.2 (binding through M.4 closure); cluster-scoped identity/counters/bridge semantics remain unimplemented by ruling |
| X7 | Prompt-projection architecture | M.4 established task-input lineage only (DR-S6); persona-semantic projection and prompt-synthesis architecture remain future cognition design work |

---

## 5. Deferred Concerns (carried forward, not part of ADR-0093)

Recorded so that ratifying ADR-0093 does not implicitly absorb them. All are already on
the carried-forward register from M.4 closure (session log §16.29.3); repeated here
where they touch EBA-P.

| Concern | Class | EBA-P relationship |
|---|---|---|
| Cluster work (cluster-executable delegation, cluster-scoped identity/counters, `ActorType.CLUSTER` activation) | §16.25.2 deferral | EBA-P deliberately says nothing about cluster semantics; onboarding of cluster execution would be the first multi-actor-family test of the protocol |
| DR-S7-1 — CLI governance-ingress design (Mode B does not consult `DelegationProfile`; the command itself is the explicit request) | Future ruling required | M6 has a proven workflow-seam instance; a CLI-ingress policy-consult pattern would be a second instance, requiring its own ruling |
| LC-M4-S6-INGRESS — canonical `user_intent` convergence across six ingress/tooling surfaces | Future ruling required | Touches engine-side translation (§4 capability), not boundary contracts; no repair authorised |
| Dormant duplicate-intent families (`cognition/e2e_envelope/`, `cognition/crc/`, `cognition/replay/`, `cognition/engine/__init__.py` stub family incl. duplicate `CognitionEngineRuntime` name, `cognition/adapter/provider_adapter.py`, `provider_normaliser.py` dead tail) | Future disposition under the standing retirement principle | Are not EBA-P violations (dormant, test-consumed only) but must not be revived as engine bridges without evidence-based retirement review |
| Contract-level schema versioning (O1) | Architectural debt (Final Acceptance R5) | Becomes material when a second contract family exists; until then transport versioning via NATOS `envelope_version` suffices |
| Static crossing guard (extending the S1 import-direction pattern to ingress counts) | Future hardening option | Would mechanise M1/P3 enforcement if engine families multiply |
| x499 stochastic latent concern; x78/x8132 runner contention; M.2 pre-existing failures; docs-drift register (M.6 candidate) | Recorded, non-blocking | No EBA-P relationship |

---

## 6. Evidence Quality Statement

- **Method:** direct file reads of every production surface cited (line-numbered anchors
  re-verified 2026-10-01 against the current tree); repo-wide greps and censuses
  performed by the M.4 Final Acceptance Assessment on the same tree; per-stage test
  suites (unit, integration, golden, dark) aggregated at tranche level
  (17,933 passed / 0 failed / 17 standing skips).
- **Confidence:** HIGH for the central architectural claims (single crossing, ownership
  realisation, loud validation, identity determinism, retirement verification) — each
  rests on cited implementation and test evidence. MEDIUM for dormancy classifications
  of the duplicate-intent families (static import analysis; dynamic/reflective imports
  cannot be fully excluded, though none were observed) — this uncertainty does not
  affect any ADR-0093 rule, because the families are dormant either way and their
  disposition is future work under the standing retirement principle.
- **Scope caveat:** EBA-P's generalisations beyond cognition (§11) are pattern-level
  assessments derived from M.4 portability evidence, not multi-family exercises; the
  exclusions in §4 record exactly where the evidence stops.