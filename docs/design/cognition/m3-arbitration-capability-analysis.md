# Batch M / M.3.2 — Arbitration Capability Analysis (Workstream C)

| Field | Value |
|-------|-------|
| Tranche | HITL-3 / Batch M |
| Phase | M.3.2 — Hybrid Lineage Feasibility & Execution-Boundary Validation (evidence) |
| Executor | Zed (GC) |
| Authority | Calum (figurativelycthulhu, tech lead) |
| Status | EVIDENCE COMPLETE — READ-ONLY — **M-S7 PAUSE** |
| Mutations performed | **None** |
| Date | 2026-09-29 |
| Companion deliverables | `m3-hybrid-lineage-feasibility.md`, `m3-execution-boundary-map.md`, `m3-cognition-cli-alignment.md`, `m3-cognitive-topology-report.md` |

**Purpose.** Reassess arbitration as evidence for the Hybrid Lineage (HL) interpretation. **Binding correction in force:** this document does *not* assume `Arbiter@1.0` is equivalent to "the arbitration mechanism". Hypothesis under test: **arbitration is a CAPABILITY; arbiters are cognitive actors; any cluster may require adjudication; any cluster may specify an arbiter implementation.** Sub-questions C1–C6 (terminology evolution, intended ownership, mechanism-vs-capability, intended level, determinism model, default-vs-specialised). **No verdict is issued** — the final section is FOR/AGAINST evidence input to ADR-M3 only.

**Convention.** Citations are repo-relative (runtime code nested under `chorais/chorais/…`). Chronology claims are bounded by the squash: git dates are first-appearance bounds only; pre-2026-05-31 chronology relies on internally dated `conversation_history/` and `docs/conversation_history/` logs (both trees cited).

---

## 0. Prior evidence relied on (M.3.0–M.3.1a)

Carried forward from predecessor phases (spot-verified where re-cited below): three arbitration surfaces + one adjacent surface (`m3-arbitration-lineage.md` §1–§5); four coexisting ranking conventions (D-M3-09); duplicate governance (D-M3-08); authored-weight inertness (D-M3-03, `chord_adapter.py:142`); IR validation profile-default finding (`chord/ir/validator.py:294-298`, `:394-397`); zero runtime attachment to `cognition/`; cognition CLI defaults `arbiter@1.0` (`cognition/cli/main.py:47-48`).

---

## 1. (C1) Terminology evolution — arbiter / adjudication / authority / veto / judgement / escalation / consensus

**Method.** Terms traced through both conversation trees (`conversation_history/` and `docs/conversation_history/`), stdlib assets, runtime/cognition code, and blueprint docs. Git dates are first-appearance **bounds** only (history squashed at `01e6b23`, 2026-05-31); pre-squash chronology relies on internally dated session logs.

### 1.1 Term-by-term evolution

**`arbiter`** — three distinct referents over time:

| Date | Surface | Meaning | Anchor |
|---|---|---|---|
| 2026-03-28 | Branch-0 task-8 log | `Arbiter@1.0` already exists as a **concrete stdlib cluster asset** — loader namespace example, locked namespace ID `arbiter`, regression assertion that it retains `reasoning_modality` | `conversation_history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-28-branch-0-task-8-stdlib-regression-suite.md:150,:405,:656` |
| 2026-03 (asset content, pre-squash era) | stdlib cluster | "A decision-making agent that evaluates persona outputs and selects the most coherent, well-supported argument, producing a structured adjudication"; `reasoning_modality: "adjudicative"`; `composability.primary: "adjudication"` | `standard_library/clusters/arbiter/1.0.0/arbiter.chord:3,:5,:35-38` |
| 2026-09-16 | PCE blueprint | **"Governance & Authority Arbiter"** = cognition subsystem 6: enforcement of `governance_boundaries` / `interaction_rights` / `authority_model` with ordered veto/escalation checks — a governance ENFORCEMENT subsystem, not the cluster | `docs/design/chorais/persona-cognition-engine.md:195-212` (order `:205`) |
| 2026-09 | cognition code | `GovernanceAuthorityArbiter` class = policy/redaction enforcement (rights gate, forbidden fields, redaction, required-rights check) | `cognition/governance/arbiter.py:18-129`; stub twin `cognition/engine/__init__.py:328-342` |
| 2026-09-29 | Batch M reframing | "arbiters are specialised adjudicative actors" — **plural, actor-class** reading | `conversation_history/HITL-3/Batch-M/session-log.md:3478-3483` (quote `:3481`) |

Meaning shift: concrete cluster asset → governance-enforcement subsystem → cognitive actor class. The compound term **"Authority Arbiter" is absent from both conversation_history trees** (searched) — it is a September-only construct of the CCE blueprint lineage. Note: the CURRENT content of `arbiter.chord` cannot be dated to March — post-squash commit `c383bd3` (2026-09-24) touched it (strategy→strategic rename; visible at `arbiter.chord:62`). See U-C8.

**`arbitration`** — four concurrent senses:

| Date | Surface | Meaning | Anchor |
|---|---|---|---|
| 2026-03-29 | Branch-0 task-10 | A **lifecycle phase of cluster execution** (context init → routing → fan-out → arbitration → result construction); default = "first successful output in deterministic order"; weighted/voting/scoring "intentionally deferred"; "advanced arbitration" deferred to Task 11+ | `conversation_history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-29-branch-0-task-10-execution-semantics-runtime-foundations.md:231-234,:276,:128` |
| 2026-05-26 | X.8.13 | "tranche-level adjudication" of governance-gate blockers (process sense) | `conversation_history/BRANCH-0_core-runtime/X11-X13_misc/2026-05-26-branch-0-x8-13-implementation-conformance-remediation-session-log.md:220` |
| 2026-05-26 | X.8.13 Delta 03 | "Hub Governance Contract Adjudication" — deterministic normalization of malformed governance contracts into evaluator-required shape | same file `:383,:391-434` |
| 2026-08-25 | CIET-2.10.3 | Ratified runtime strategy: Cluster Executor contract = "Deterministic persona routing, first-success arbitration" | `conversation_history/CIET-2.10/CIET-2.10.3-technical-blueprint.md:48` |
| 2026-09-16 | PCE | "Route unresolved conflicts to arbiter path **when policy requires**" — arbitration as exception path | `docs/design/chorais/persona-cognition-engine.md:436-439` |

**`adjudication`** — four concurrent senses:

1. **Authored output-contract type**: `Arbiter@1.0` outputs type `"adjudication"` (`standard_library/clusters/arbiter/1.0.0/arbiter.chord:244`; signals `adjudication_started`/`decision_finalised` `:179-180`; memory field `adjudication_notes` `:202`) — **and so does `Mediator@1.0`** (`standard_library/clusters/mediator/1.0.0/mediator.chord:241`; taxonomy confirms both, `docs/personas/cluster-field-taxonomy.md:113-114`).
2. **Persona composability mode**: `composability.primary: "adjudication"` on Arbiter (`arbiter.chord:36`); in the CIET-2.9.6 semantic-modelling audit, adjudication is **1 of 8 composability modes** (adversarial, evaluation, strategy, adjudication, mediation, exploration, integration, optimisation), "ALL 8 FULLY MODELED" (`conversation_history/CIET-2.9_cognition-engine-integration-tests/2.9.6_decision-synthesis/CIET-2.9.6-DEEP-DIVE-AUDIT.md:282-292,:329`; also `:505-515`).
3. **Runtime contract-remediation sense**: "Adjudicate malformed-but-present governance contracts deterministically into evaluator-required shape" (X.8.13 log `:383`).
4. **Registry state-adjudication sense**: distributed merge/conflict winner resolved lexicographically (`conversation_history/CIET-2.10/CIET-2.10.1.5-technical-blueprint.md:74-76,:359-360`, merge rules `:59-61`).

**`authority`** — enforcement vocabulary is September-cognition only:

- Authored field `authority_model` is a **multi-valued mode dial** across assets: `adjudication` default only on Arbiter (`arbiter.chord:149-152`); `pass_through`/`filtering` on OutcomeReviewer (`standard_library/clusters/outcome_reviewer/1.0.0/outcome_reviewer.chord:149-151`); `threshold` on five core personas — analyst (`standard_library/personas/core/analyst/1.0.0/analyst.chord:152-156`), ethicist (`:157-161`), researcher (`:159-163`), strategist (`:159-163`), and safety_officer (`standard_library/personas/core/safety_officer/1.0.0/safety_officer.chord:159-163`, whose modes are `["threshold"]` **only** — no pass_through).
- CCE mapping assigns `authority_model` → `AuthorityModelSpec` enforced by the Governance & Authority Arbiter subsystem, with an **open-ended** value list ("adjudication/pass-through/etc.") (`docs/design/chorais/persona-cluster-runtime-mapping.md:39` persona, `:73` cluster).
- `AuthorityViolation` error class exists only in cognition enforcement (`cognition/governance/arbiter.py:47,:96,:128`).

**`veto`** — four homes, one implemented (advisory):

- Authored right `can_veto`: `"never"` on Arbiter (`arbiter.chord:94`), `"conditional"` on safety_officer (`safety_officer.chord:97`) and ethicist (`docs/personas/persona-field-taxonomy.md:233`).
- Cognition ConsensusEngine: "veto" = `dissent_ratio > 0.66` flag — **informational only**; it nulls the selected id but nothing downstream acts on it (`cognition/consensus/engine.py:88-91`).
- Runtime: no veto consumption anywhere in cluster/persona execution.
- PCE: "conditional veto and escalation semantics" at Stage 5 (`docs/design/chorais/persona-cognition-engine.md:438`) — never wired.

**`escalation`** — two unrelated mechanisms share the word:

- Branch-0 safety hooks: "escalation model" in runtime safety semantics (task-10 log `:92`, 2026-03-29).
- Authored right `can_escalate_to_arbiter` on every asset — **true on safety_officer only** (`safety_officer.chord:95`; all clusters false per `docs/personas/cluster-field-taxonomy.md:74-77`).
- PCE subsystem 6 outputs "escalation directives" / `EscalationEvent` (`persona-cognition-engine.md:201,:203`) — unbuilt.
- X.8 precedence engine state `ESCALATE` (`chorais/chorais/execution/precedence_engine.py:32`) — evaluator-precedence escalation with **no arbiter referent**.

**`consensus`** — collides across two domains:

- Branch-0 registry sense: replication-consensus, **deliberately never built** — "No consensus or replication internals were introduced" (`conversation_history/BRANCH-0_core-runtime/X11-X13_misc/2026-05-31-sutarti.engine.registry.contract-suite-definition.md:56-58`; twin log `2026-05-31-sutarti.engine.registry.verification.contract-definition.md:54-56`).
- Persona voting sense: CIET-2.9.x trait modelling; PCE Stage 3 (`persona-cognition-engine.md:420-423`) and subsystem 7 (`:214+`).
- Cognition implementation: rank + advisory veto (`cognition/consensus/engine.py:78-91`); facade score-ranked variant (`cognition/engine/runtime.py:134-148`).
- Cluster-authored `consensus_behaviour`: voting disabled in **all** clusters (`docs/personas/cluster-field-taxonomy.md:82-86,:158-159`).

**`judgement` / `judgment`** — **negative evidence**: zero occurrences in any code under `chorais/`, `cognition/`, `chord/`, `standard_library/` (searched). The system's vocabulary consistently uses *adjudication*/*decision*. No "judgement" concept was ever adopted.

### 1.2 Chronology summary

- **2026-03-28/29 (Branch-0)**: `Arbiter@1.0` exists as a cluster asset; "arbitration" = deterministic output-selection phase of cluster execution; escalation = safety-hook concept.
- **2026-05 (X.8 arc)**: "adjudication" repurposed for deterministic governance-contract/registry-remediation semantics; consensus (replication sense) explicitly excluded.
- **2026-08 (CIET)**: adjudication = one of 8 persona composability modes (2.9.6); registry conflict-winner = lexicographic (2.10.1.5); runtime first-success arbitration ratified (2.10.3).
- **2026-09 (CCE)**: "Arbiter" re-enters as a governance-enforcement **subsystem** (PCE) and class; Batch M reframing generalises to "arbiters are specialised adjudicative actors" — the actor-class reading is the newest layer, and the blueprint lineage's Stage-5 arbiter path is policy-triggered, not default.

---

## 2. (C2) Intended ownership — runtime / cognition / governance / cluster / shared

Evidence per candidate owner, classified supported / contradicted / unknown. (Note: `docs/design/cognition/m3-ownership-map.md` contains **no arbitration rows** — grep-verified — so there is no predecessor ownership claim to reconcile.)

### 2.1 Runtime-owned (Branch-0 / X.8 lineage) — arbitration as execution semantics

- Arbitration was **defined inside cluster execution** from inception: "deterministic lifecycle phases: context initialization, routing, persona fan-out, arbitration, and result construction"; "default arbitration semantics as first successful output in deterministic order" (`conversation_history/BRANCH-0_core-runtime/X0-initial-tasks/X.1-x2-ebnf-ir/2026-03-29-branch-0-task-10-execution-semantics-runtime-foundations.md:231-234`).
- Implemented exactly so: `_arbitrate` returns the first non-empty output over key-sorted results (`chorais/chorais/runtime/cluster_executor.py:233-244`); metadata records `strategy: "first_success"` (`:84-90`).
- Ratified as contract: CIET-2.10.3 component table, Cluster Executor = "Deterministic persona routing, first-success arbitration" (`conversation_history/CIET-2.10/CIET-2.10.3-technical-blueprint.md:48`).
- The same lineage also "arbitrates" **governance contracts** deterministically (X.8.13 Delta 03, files changed `chorais/execution/hub.py` — log `:391-434`) and **evaluator precedence** incl. an `ESCALATE` state (`chorais/chorais/execution/precedence_engine.py:25-32`; pipeline order `chorais/chorais/execution/evaluators/pipeline.py:32-40`).
- **Limits**: runtime arbitration never consults authored arbiter data — the only authored cluster field consumed is the `personas` ref list (M.3.1a verified: `chorais/chorais/runtime/cluster_executor.py:160-182`); routed personas are rebuilt with `cognition={}` (facts bank: `cluster_executor.py:150-156`).

**Status: supported** — runtime owns *output-selection* arbitration, and owns it wholly without any arbiter actor.

### 2.2 Cognition-owned (CCE lineage) — arbitration as governance finalisation

- Blueprint intent: subsystem 6 "Governance & Authority Arbiter" **inside the cognition engine** — purpose "Enforce `governance_boundaries`, `interaction_rights`, `authority_model`, and conditional veto/escalation" (`docs/design/chorais/persona-cognition-engine.md:195-212`, check order `:205`); Stage 5 finalisation routes unresolved conflicts to the "arbiter path" when policy requires (`:436-439`).
- Implemented as **enforcement, not selection**: `GovernanceAuthorityArbiter` gates rights (`cognition/governance/arbiter.py:75-80`), forbids fields (`:82-96`), applies redaction/required-rights policy (`:98-129`). `evaluate_persona_output` (`:28-51`) is implemented but **never called anywhere** (M.3.1a verified); `evaluate_final_output` (`:53-73`) is the sole entry point.
- Selection surfaces in cognition are separate from the arbiter class: ConsensusEngine rank+veto (`cognition/consensus/engine.py:78-91`); facade `execute_cluster_only` score-ranked (`cognition/engine/runtime.py:134-148`); orchestrator inline `_evaluate_governance` (`cognition/engine/orchestrator.py:378-399`).
- **Limits**: the orchestrator fabricates its candidates — payload `{persona_id, prompt, input_payload}` (`orchestrator.py:200-204`), `confidence=0.5` (`:230`), `dissent=False` (`:231`), `score=None` (`:237`) — and no LLM runs inside the engine loop; the only provider call in the cognition lineage feeds a persona prompt in the CLI demo (`cognition/cli/main.py:139-141`). Cognition therefore owns a *governance-finalisation* arbiter over synthetic candidates, not a live adjudicative decision process.

**Status: supported** — cognition owns a governance-enforcement "Authority Arbiter" + ranking utilities; contradicted only by the expectation that it would *execute* `Arbiter@1.0` (it never does).

### 2.3 Governance-owned (X.8 evaluator stack) — arbitration as precedence/contract

- Evaluator pipeline governance→security→precedence→federation→compatibility→replay_sealing (`chorais/chorais/execution/evaluators/pipeline.py:32-40`); GovernanceEvaluator X.8.2.C (`chorais/chorais/execution/evaluators/governance.py:94-95` — M.3.0/M.3.1a verified).
- Precedence engine produces canonical states incl. `ESCALATE` (`chorais/chorais/execution/precedence_engine.py:25-32`) — escalation **without any arbiter referent**.
- Hub-level deterministic adjudication of governance contracts (X.8.13 log `:383,:391-434`).
- `GovernorRegistry` is **not** part of this: it registers X.4.7.1 token/concurrency/rate backends (`chorais/chorais/governor/registry.py:1-2,:21-29`) — a governor is a resource governor, not an arbiter.

**Status: supported** — the X.8 lineage owns *contract/precedence* arbitration; independent of both the Arbiter cluster and the cognition subsystem.

### 2.4 Cluster-owned (authored declaration) — arbitration as declared capability

- Every stdlib cluster and persona **declares** `governance_boundaries`, `interaction_rights`, `authority_model`, `consensus_behaviour` (e.g. `arbiter.chord:82-95,:116-123,:149-152`; pattern across all clusters: `docs/personas/cluster-field-taxonomy.md:70-77,:82-86`; persona variants: `docs/personas/persona-field-taxonomy.md:230-235`).
- The declaration is **role-relative**: rights reference an external "arbiter" role (`can_override_arbiter`, `can_escalate_to_arbiter`), not the declaring cluster itself — the Arbiter cluster *also* declares `can_override_arbiter: false` / `can_escalate_to_arbiter: false` about itself (`arbiter.chord:86,:92`).
- **Declared but inert**: zero consumers of `authority_model|interaction_rights|governance_boundaries|can_escalate_to_arbiter|can_override_arbiter|can_veto|consensus_behaviour` in `chorais/` and `cognition/` (grep-negative, this session). The only reads of anything named `forbidden_fields` come from `governance_spec` — which is materialised from **X.8 metadata families, not authored fields** (`cognition/registry/chord_adapter.py:63-71,:99-107`; Path A carries none, `:115-128`) — and no producer ever writes `forbidden_fields`.

**Status: supported for declaration, contradicted for ownership** — clusters declare an arbitration capability surface; nothing owns its execution.

### 2.5 Synthesis

| Candidate | Owns what | Key anchors | Reading |
|---|---|---|---|
| Runtime (Branch-0/X.8) | Output-selection arbitration + contract/precedence adjudication | task-10 `:231-234`; `cluster_executor.py:233-244`; CIET-2.10.3 `:48`; `precedence_engine.py:25-32` | Supported |
| Cognition (CCE) | Governance-enforcement arbiter + ranking utilities over synthetic candidates | `persona-cognition-engine.md:195-212`; `cognition/governance/arbiter.py:18-129`; `consensus/engine.py:78-91` | Supported (enforcement, not execution) |
| Governance (X.8) | Evaluator precedence, escalation state, hub contract adjudication | `evaluators/pipeline.py:32-40`; X.8.13 log `:391-434` | Supported (separate sense) |
| Cluster (authored) | Declaration of rights/authority/consensus surfaces; role references to "arbiter" | `arbiter.chord:82-95`; taxonomies `:74-77` | Declaration only — zero consumers |
| Shared wiring | Any mechanism binding cluster→arbiter or rights→enforcement | none found (§3.1, §3.8) | **Contradicted — no wiring exists** |

Under the HL interpretive rule (Chorais owns workflow execution; Cognition owns cognitive execution; a provider call inside Cognition does not transfer ownership): the evidence maps cleanly — runtime selection-arbitration is workflow-side; the cognition "Authority Arbiter" is cognitive-execution-side governance finalisation; neither transfers ownership, and no artifact ties them together.

---

## 3. (C3) Is Arbiter@1.0 the mechanism, or one implementation of a capability?

### 3.1 Grammar and IR are generic — no arbiter-specific construct

- Lexer tokens are field-level and capability-generic: `GOVERNANCE_BOUNDARIES`, `INTERACTION_RIGHTS`, `CONSENSUS_BEHAVIOUR`, `AUTHORITY_MODEL`, `BEHAVIOUR_MODES` — no `ARBITER` token (`chord/grammar/Chord.g4:1163-1172`).
- AST visitors treat each as a plain named map field (`chord/parser/ast.py:1830-1852`); IR stores them as opaque maps. No cluster→arbiter reference field, no arbiter-ref type, no binding mechanism exists anywhere in `chord/ir/types.py` or the validator.
- Validator interaction is profile-gating only: minor profiles **disallow** `governance_boundaries`, `interaction_rights`, `authority_model`, `consensus_behaviour`, `behaviour_modes`, `io_schema`, etc. for both personas (`chord/ir/validator.py:174-196`) and clusters (`:197-219`); profile defaults to "major" (`:294-298`); `_validate_minor_cluster` early-returns for non-minor (`:396-398`). I.e. the validator neither understands nor enforces any arbitration semantics — it only polices *which profiles may declare* the fields.
- The word "arbiter" appears in the chord layer only in loader **docstring examples** (`chord/stdlib/loader.py:14-18,:303-311`) and the namespace-reservation test (`tests/unit/test_stdlib_plugin_loader.py:229-232`, "Namespace 'arbiter' is reserved by the Standard Library.") — both path/namespace mechanics, not semantics.

### 3.2 The capability dial: `authority_model` is multi-valued

Observed values across stdlib (all verified this session):

| Value | Where |
|---|---|
| `adjudication` (default) | Arbiter only — `arbiter.chord:149-152`, modes `[adjudication, pass_through]` |
| `pass_through` (default) | All other clusters, e.g. OutcomeReviewer `outcome_reviewer.chord:149-151` (modes `[pass_through, filtering]`) |
| `filtering` (mode) | OutcomeReviewer `:151` |
| `threshold` | Five core personas — analyst `analyst.chord:152-156`; ethicist `ethicist.chord:157-161`; researcher `researcher.chord:159-163`; strategist `strategist.chord:159-163`; safety_officer `safety_officer.chord:159-163` (modes `["threshold"]` only) |

A single-cluster mechanism would not need a four-value mode field distributed across personas and clusters. The CCE mapping also treats the value set as open ("adjudication/pass-through/etc.", `docs/design/chorais/persona-cluster-runtime-mapping.md:39,:73`) — see U-C3.

### 3.3 Rights reference arbiter as an external ROLE

- `can_override_arbiter` and `can_escalate_to_arbiter` are declared by **every** cluster and persona, including the Arbiter itself (`arbiter.chord:86,:92` — both false about itself).
- **Only safety_officer** is granted `can_escalate_to_arbiter: true` (plus `can_veto: "conditional"`, `can_filter_outputs: true`) — `standard_library/personas/core/safety_officer/1.0.0/safety_officer.chord:92-98` (escalate `:95`, veto `:97`); taxonomy: "All clusters cannot override cluster identity or arbiter" (`docs/personas/cluster-field-taxonomy.md:74-77`); persona variants: ethicist + safety_officer conditional veto (`docs/personas/persona-field-taxonomy.md:232-233`).
- A graduated, role-relative rights surface (most actors none, one actor escalation entitlement, conditional veto on two) is consistent with *arbiter-as-role*, not *arbiter-as-the-one-mechanism*.

### 3.4 The adjudication output contract is not exclusive to Arbiter

- `Mediator@1.0` outputs type `"adjudication"` too (`standard_library/clusters/mediator/1.0.0/mediator.chord:241`; taxonomy `docs/personas/cluster-field-taxonomy.md:113-114` lists Mediator AND Arbiter under `io_schema.outputs`).
- Arbiter's own `composability.primary` is `"adjudication"` — a mode it *has*, listed alongside 7 other modes system-wide (`arbiter.chord:35-38`; CIET-2.9.6 audit `:282-292`).

### 3.5 Namespace reservation is path-derived, not semantic

- Loader keys derive from directory structure; `clusters/arbiter/1.0.0/` → `Arbiter@1.0` root-level, while namespaced clusters are supported (`clusters/supercluster/fred/…` → `supercluster.Fred@1.0` — `chord/stdlib/loader.py:14-18`; discovery outputs `:303-311`).
- The reservation test protects the `arbiter` namespace from plugin shadowing (`tests/unit/test_stdlib_plugin_loader.py:229-232`) — an asset-identity guard, not a statement that adjudication is reserved to this asset.

### 3.6 Negative searches (recorded as negative evidence)

- **No second adjudicative cluster in stdlib**: exactly 5 clusters (arbiter, mediator, outcome_reviewer, synthesiser, divergent_explorer — modalities enumerated at `docs/personas/cluster-field-taxonomy.md:88-93`) + 16 personas. Only Arbiter declares adjudicative modality (`:92`) and `authority_model` default `adjudication`.
- **No EthicsBoard / StrategicReviewBoard / ReviewBoard / Jury / Panel / Adjudicator** anywhere in code, tests, docs, or history trees — except a user-doc example `cluster > cognition ModelReviewBoard@1.0.0` with `voting_model: "unanimous"` and best practice "Use clusters for consensus" (`docs/user/chord/03-choruses-assemblies-clusters.md:442-448,:498`) — authored-user mental model of generic review clusters, not shipped assets.
- No arbiter/adjudication content in `examples/`, `ensemble/`, `sutarti/`, `spec/`.
- No `judgement`/`judgment` in any code (§1.1).

### 3.7 Execution is identity-bound even though schema is capability-shaped

- **Zero consumers** of the rights/authority field family in `chorais/` and `cognition/` (grep-negative, this session). The enforcement machinery reads only `governance_spec.forbidden_fields` (`cognition/governance/arbiter.py:88`; `orchestrator.py:386` — note the orchestrator reads a *different key*, `forbidden_output_fields`, from rights) — and **no producer ever writes `forbidden_fields`**.
- Every `GovernanceContext` in the cognition lineage hardcodes permissive rights: `rights={"execution_allowed": True}` at six sites — `cognition/cli/main.py:67-71`, `cognition/simulation/cli.py:79-83`, `cognition/tools/benchmark.py:62-66`, `cognition/tools/debug_personas.py:79-83`, `cognition/ui/cluster_viewer.py:91-95`, `cognition/ui/persona_viewer.py:97-101`. Enforcement is therefore permanently permissive.
- The only executed adjudication identity bindings are: CLI default cluster `arbiter@1.0` (`cognition/cli/main.py:47-48`) and the class name `GovernanceAuthorityArbiter` (`cognition/governance/arbiter.py:18`) — **name reuse across three unrelated artifacts** (stdlib cluster, cognition subsystem class, PCE subsystem 6).
- Mediator's adjudication-typed output is likewise never produced or consumed (orchestrator clusters emit generic payloads; `mediator.chord` is executed only as CLI/tests fixture material).

### 3.8 C3 reading (evidence classification, no verdict)

| Question | Answer the evidence gives |
|---|---|
| Is the *schema* capability-shaped? | **Yes** — generic grammar/IR fields (`Chord.g4:1163-1172`, `ast.py:1830-1852`), multi-valued `authority_model`, role-relative rights, adjudication type shared with Mediator, 8-mode composability space |
| Is the *execution* capability-shaped? | **No** — zero consumers, no binding mechanism, hardcoded permissive rights, identity-bound CLI default and subsystem naming |
| Is `Arbiter@1.0` one implementation of a capability? | **Supported by schema evidence; unsupported by any wiring** — the capability exists on paper across assets but has exactly one *named* implementation and no dispatch path to any other |

---

## 4. (C4) Intended level — persona / cluster / scene-scena / assembly / governance / runtime

| Level | Authored evidence | Executed evidence | Reading |
|---|---|---|---|
| **Persona** | Rights/veto declarations on personas (`safety_officer.chord:92-98`; `persona-field-taxonomy.md:230-235`); PCE Stage 2 step 7: "Enforce metadata requirements and authority boundaries" per persona (`docs/design/chorais/persona-cognition-engine.md:406-418`, step 7 `:414`) | `evaluate_persona_output` implemented but never called (`cognition/governance/arbiter.py:28-51`; M.3.1a verified call-site negative) | Persona-level authority was intended; persona-level enforcement is dead code |
| **Cluster** | `authority_model` + `adjudication_mode` (multi_input≥2 trigger) + io persona_output_list→adjudication (`arbiter.chord:149-175,:234-254`) | Arbitration IS a cluster-execution phase (task-10 `:231-234`; `chorais/chorais/runtime/cluster_executor.py:233-244`) — but it reads none of the authored fields | **Primary executed level (runtime sense)**; authored cluster semantics inert |
| **Scene-scena** | No scena-level arbitration construct found | Scena cluster nodes rebuild a bare `ClusterIR` (`cognition={}`) and delegate to ClusterExecutor (`chorais/chorais/runtime/scena_executor.py:746-756`) | Scena inherits cluster-level arbitration implicitly; authored semantics stripped. (Path note: facts bank said `execution/` — actual file is `runtime/`; see U-C6) |
| **Assembly** | None found | Assembly builds minimal `ClusterIR` with `cognition={}` (`chorais/chorais/runtime/assembly_executor.py:464-481`) and delegates (`:395-397`; wraps ClusterExecutor `:80-86`) | Same stripping as scena |
| **Governance (X.8)** | X.8 evaluator arc; governance-boundary metadata families | Pipeline (`evaluators/pipeline.py:32-40`), precedence states incl. `ESCALATE` (`precedence_engine.py:25-32`), hub contract adjudication (X.8.13 log `:391-434`) | Governance-level arbitration exists but arbitrates contracts/precedence, not persona outputs |
| **Runtime/registry** | Authority-surface compatibility declares arbitration modes `deterministic/majority/strict` (`chorais/chorais/runtime/orchestration_surface_compatibility.py:2827-2829`) — validation-only; registry conflict winner lexicographic (CIET-2.10.1.5 `:74-76`) | First-success ratified (CIET-2.10.3 `:48`) | Runtime-registry level has its own arbitration vocabulary, disjoint from clusters |
| **Cognition engine** | Subsystem 6 + Stage 5 (`persona-cognition-engine.md:195-212,:436-439`); R7/R8 map to Governance & Authority Arbiter (`:536-537`; `docs/personas/cognition-requirements-specification.md:50-64` per M.3.1a) | Enforcement-only arbiter (`cognition/governance/arbiter.py:18-129`); consensus rank+veto (`consensus/engine.py:78-91`); orchestrator governance (`orchestrator.py:378-399`) | Cognition-engine level owns finalisation, not adjudicative selection |

**Level reading.** The authored model places authority at persona+cluster level (declaration) with cognition-engine enforcement (blueprint). The executed model places arbitration at the cluster-execution level (runtime, first-success), the governance level (X.8 contracts/precedence), and the cognition-finalisation level (enforcement over synthetic candidates). Scene-scena and assembly levels strip cognition fields entirely, so any persona/cluster-level authority authored in chord assets cannot survive materialisation into either runtime path (`scena_executor.py:750`; `assembly_executor.py:478`) or the cognition registry path (Path A carries no authored fields, `chord_adapter.py:115-128`).

---

## 5. (C5) Determinism model per surface

Nine surfaces implement nine different arbitration/selection/adjudication conventions. All verified this session.

| # | Surface | Convention actually implemented | Anchor | Notes |
|---|---|---|---|---|
| 1 | Runtime `ClusterExecutor._arbitrate` | **First-success** over key-sorted persona results | `chorais/chorais/runtime/cluster_executor.py:233-244`; metadata `strategy: "first_success"` `:84-90` | Deterministic; no scores, no weights, no veto, no LLM. Ratified CIET-2.10.3 (`conversation_history/CIET-2.10/CIET-2.10.3-technical-blueprint.md:48`) |
| 2 | Cognition `ConsensusEngine.aggregate` | **Score-ranked** `(-score, dissent, persona_id)`; "veto" = dissent_ratio > 0.66, **informational** (nulls selection id, nothing acts downstream) | `cognition/consensus/engine.py:78-91` | Deterministic given scores; scores themselves absent on orchestrator outputs (row 5) |
| 3 | Cognition facade `execute_cluster_only` | **Score-ranked**, same sort key, **no veto gate** | `cognition/engine/runtime.py:134-148` | Diverges from row 2 (no veto) and row 1 (score-based) — D-M3-09 |
| 4 | Cognition `GovernanceAuthorityArbiter` | **Deterministic policy enforcement** (rights gate → forbidden fields → redaction → required/granted rights) — not a selector at all | `cognition/governance/arbiter.py:75-129` | "Arbiter" name, enforcement behaviour |
| 5 | Cognition orchestrator Stage 4 + inline governance | **Deterministic fabrication**: candidates carry `confidence=0.5`, `dissent=False`, `score=None`; governance = inline rights check | `cognition/engine/orchestrator.py:200-204,:230-237,:378-399` | Ranking inputs are degenerate — consensus/score ranking is vacuous over orchestrator output |
| 6 | Cognition simulation `simulate_cluster_decision` | **"highest_score_lowest_flag_count"** `(-score, flag_count, persona_id)`, dissent_threshold 0.5 | `cognition/simulation/cluster_simulator.py:14-33` (policy string `:32`) | Fourth ranking convention (D-M3-09) |
| 7 | X.8 precedence engine | **Deterministic state machine** over evaluator signals: dominant/fallback/suppressed/ambiguous/**escalate** | `chorais/chorais/execution/precedence_engine.py:25-32` | Escalation with no arbiter referent |
| 8 | Orchestration-surface compatibility | Declared authority-surface arbitration modes: **deterministic / majority / strict** — validation-only (unknown values rejected) | `chorais/chorais/runtime/orchestration_surface_compatibility.py:2827-2829` | A *third* mode taxonomy; no executor consumes it |
| 9 | Distributed registry (CIET-2.10.1.5) | **Lexicographic conflict winner** `(logical_timestamp, node_id)` | `conversation_history/CIET-2.10/CIET-2.10.1.5-technical-blueprint.md:59-61,:74-76,:359-360` | State adjudication sense |

**Cross-cutting findings:**

- **LLM-driven arbitration exists nowhere in an executed path.** `Arbiter@1.0` demands `include_confidence` / `include_argument_weights` (`arbiter.chord:220-226`) and its `adjudication_mode` requires confidence + argument weights in outputs (`:171-174`) — but orchestrator candidates hardcode `confidence=0.5`, `score=None`, `dissent=False` (`orchestrator.py:230-237`), so no ranking surface can consume what the asset requires. The only LLM call in the cognition lineage generates a persona prompt output (`cognition/cli/main.py:139-141`); it never feeds an arbitration decision.
- **Authored weights/dynamic_rules never reach any ranking surface** (D-M3-03): materialisation hardcodes `weights: {"base": 1.0}` at all four payload builders (`cognition/registry/chord_adapter.py:49,:89,:125,:142`); `governance_spec` is populated from X.8 metadata families, not authored governance fields (`:63-71,:99-107`).
- **Verdict per convention**: runtime = deterministic first-success (no LLM, no weights); cognition consensus = weighted-by-score with advisory veto (weighted in form, vacuous in practice); cognition arbiter = deterministic enforcement; simulation = deterministic score+flag policy; X.8 = deterministic precedence; registry = deterministic lexicographic. **No surface implements LLM-driven or consensus-voting adjudication as authored in `arbiter.chord`.**

---

## 6. (C6) Default vs specialised arbiters

### 6.1 Blueprint intent: arbiter path is a policy-triggered exception, not the default

- PCE Stage 3 makes **consensus ranking the default** candidate reduction (`docs/design/chorais/persona-cognition-engine.md:420-423`; ordering key in subsystem 7, `:224` — M.3.0 verified).
- Stage 5 then applies governance and only "route unresolved conflicts to arbiter path **when policy requires**" (`:436-439`).
- R7/R8 (governance enforcement, escalation) map to the Governance & Authority Arbiter subsystem (`:536-537`; requirement text `docs/personas/cognition-requirements-specification.md:50-64` — M.3.1a verified).
- The subsystem's declared integration point is the **Chorais governor** (`persona-cognition-engine.md:209`) — but the runtime governor layer has no arbiter concept whatsoever: `GovernorRegistry` registers X.4.7.1 token/concurrency/rate backends (`chorais/chorais/governor/registry.py:1-2,:21-29`). The named integration point does not exist on the other side.

### 6.2 Runtime intent: default is first-success, no arbiter actor at all

- CIET-2.10.3 ratifies first-success as the cluster arbitration contract (`conversation_history/CIET-2.10/CIET-2.10.3-technical-blueprint.md:43-52`, component row `:48`).
- Implementation matches (`chorais/chorais/runtime/cluster_executor.py:233-244`); no default arbiter cluster, no escalation hook, no rights check in the runtime path.

### 6.3 Cognition CLI: the Arbiter becomes the *default* — an inversion

- CLI defaults personas `analyst@1.0` + `core/researcher@1.0` and **default cluster `arbiter@1.0`** (`cognition/cli/main.py:40-48`; selection at `:108`). In the only executable cognition path, the arbiter cluster is the default stage, not a policy-triggered exception — the inverse of the blueprint's Stage-5 ordering.
- That "execution" is still fabricated internally (score=None etc., `orchestrator.py:230-237`) with the real LLM call afterwards (`cli/main.py:139-141`) — so even here `Arbiter@1.0` is a fixture identity, not a decision-maker.

### 6.4 Grammar: no support for "any cluster may specify an arbiter implementation"

- No `ARBITER` token, no arbiter-reference field, no binding mechanism in grammar or IR (`chord/grammar/Chord.g4:1163-1172`; `chord/ir/types.py`; `chord/ir/validator.py:174-219` gates only). Verified negative; see U-C2 for whether such an extension was ever planned.
- Specialised arbiters *could* be authored as namespaced clusters (loader supports namespaces, `chord/stdlib/loader.py:14-18`; root-level `arbiter` namespace is reserved against plugin shadowing, `tests/unit/test_stdlib_plugin_loader.py:229-232`) — but nothing binds them into any execution path, and the CCE mapping routes all authority/rights semantics to the single subsystem instead (`docs/design/chorais/persona-cluster-runtime-mapping.md:32-33,:39,:66-67,:73` — the mapping never mentions *executing* `Arbiter@1.0`).

### 6.5 Default-vs-specialised reading

| Claim | Evidence |
|---|---|
| Blueprint default = consensus ranking; arbiter = policy-triggered exception | Supported — PCE `:420-423,:436-439` |
| Runtime default = first-success, arbiter-free | Supported — CIET-2.10.3 `:48`; `cluster_executor.py:233-244` |
| Cognition practice = arbiter-as-default-cluster | Supported — `cli/main.py:40-48,:108` (inverts blueprint) |
| Grammar supports specialised arbiter implementations | **Contradicted** — no reference mechanism exists |
| Governor ↔ arbiter relationship | **Contradicted** — disjoint layers (PCE `:209` vs `chorais/chorais/governor/registry.py:1-2`) |
| Mapping doc treats arbiter as subsystem, not executable cluster | Supported — mapping `:32-33,:39,:66-67,:73` |

---

## 7. Verdict INPUT — arbitration-as-capability vs arbitration-as-single-cluster

**Not a ruling.** Both lists are evidence inventories for ADR-M3. The reading chosen determines whether HL's "arbiters are specialised cognitive actors" describes an existing capability or a proposed one.

### 7.1 FOR arbitration-as-capability (arbiter = one instance of a general capability)

1. Grammar/IR are field-generic: `governance_boundaries`, `interaction_rights`, `authority_model`, `consensus_behaviour`, `behaviour_modes` are named-map fields on any persona/cluster; no `ARBITER` token or reference mechanism exists (`chord/grammar/Chord.g4:1163-1172`; `chord/parser/ast.py:1830-1852`).
2. `authority_model` is a multi-valued dial with four observed values across assets — adjudication, pass_through, filtering, threshold (`arbiter.chord:149-152`; `outcome_reviewer.chord:149-151`; five personas incl. `analyst.chord:152-156`, `safety_officer.chord:159-163`).
3. Rights reference "arbiter" as an external ROLE from every asset — including from Arbiter itself (`arbiter.chord:86,:92`); exactly one actor holds escalation entitlement (`safety_officer.chord:95`) and two hold conditional veto (`safety_officer.chord:97`; `persona-field-taxonomy.md:233`) — a graduated role surface, not a singleton.
4. The `adjudication` output contract is shared with Mediator (`mediator.chord:241`; `cluster-field-taxonomy.md:113-114`) — not exclusive to Arbiter.
5. CIET-2.9.6 models adjudication as 1 of 8 composability modes system-wide (`CIET-2.9.6-DEEP-DIVE-AUDIT.md:282-292,:329`) — mode-space, not entity-space semantics.
6. Runtime arbitration is fully decoupled from any arbiter asset: first-success selection with no arbiter involvement (`cluster_executor.py:233-244`; CIET-2.10.3 `:48`) — arbitration demonstrably exists *without* an arbiter.
7. User-facing docs model review/consensus clusters generically (`ModelReviewBoard@1.0.0` with `voting_model: "unanimous"`, `docs/user/chord/03-choruses-assemblies-clusters.md:442-448`; "Use clusters for consensus" `:498`).
8. Namespace reservation is path-derived and permits namespaced specialised clusters (`chord/stdlib/loader.py:14-18`; reservation test `tests/unit/test_stdlib_plugin_loader.py:229-232`) — nothing structurally reserves adjudication to the root-level Arbiter asset.
9. Batch M's own reframing uses the plural actor-class form: "arbiters are specialised adjudicative actors" (`conversation_history/HITL-3/Batch-M/session-log.md:3481`).
10. Adjudication as a *word* spans an output type, a composability mode, a remediation process, and a merge rule (§1.1) — consistent with a capability concept distributed across layers, not one component.

### 7.2 AGAINST (evidence that arbitration in practice = the single Arbiter mechanism)

1. `Arbiter@1.0` is the only cluster with `authority_model` default `adjudication`, adjudicative modality, and a full adjudication behaviour mode (`arbiter.chord:5,:149-152,:154-175`).
2. No second adjudicative cluster exists anywhere in stdlib/code/tests/docs — only the user-doc `ModelReviewBoard@1.0.0` example (negative searches, §3.6).
3. There is no binding/reference mechanism: grammar has no cluster→arbiter field and IR no arbiter-ref type, so "any cluster may specify an arbiter implementation" is **unexercisable today** (`Chord.g4:1163-1172`; `chord/ir/validator.py:174-219`).
4. Zero consumers of the entire rights/authority field family in `chorais/` and `cognition/`; all six `GovernanceContext` constructors hardcode permissive rights (`cli/main.py:67-71`; `simulation/cli.py:79-83`; `tools/benchmark.py:62-66`; `tools/debug_personas.py:79-83`; `ui/cluster_viewer.py:91-95`; `ui/persona_viewer.py:97-101`) — the capability surface is inert.
5. Identity conflation in code: the cognition subsystem *class* is named `GovernanceAuthorityArbiter` (`cognition/governance/arbiter.py:18`; stub twin `cognition/engine/__init__.py:328-342`) and the CLI's default cluster is `arbiter@1.0` (`cli/main.py:47-48`) — practice binds "arbiter" to one asset identity in every executed path.
6. The CCE mapping assigns every authority/rights field to one subsystem named "Governance & Authority Arbiter" (`persona-cluster-runtime-mapping.md:32-33,:39,:66-67,:73`) — capability carried by a single named subsystem, not by a protocol other implementations could satisfy.
7. Every arbitration convention actually implemented (first-success, score-ranked, score+flags, precedence, lexicographic) is arbiter-asset-independent AND mutually inconsistent (D-M3-09) — so there is currently *no* capability contract that a second arbiter implementation could conform to; the only shared artefact is the `adjudication` output type, which is unvalidated at runtime.

### 7.3 Balance note for ADR-M3

The evidence splits by layer: **schema capability-shaped, execution identity-bound** (§3.8). The capability reading is supported by authored schema (grammar, rights, mode fields, role references) and by the runtime's arbiter-free default; the single-mechanism reading is supported by everything that actually executes or binds (nothing — plus identity-bound naming and CLI defaults). Both readings require *new work* to be true at runtime: capability reading needs a binding/dispatch mechanism and consumers of the rights family; single-mechanism reading needs the mediation of the four inconsistent implemented conventions (D-M3-09) and a wiring for the authored fields.

---

## 8. UNKNOWN register

| ID | Unknown | Why it matters / what would resolve it |
|---|---|---|
| U-C1 | Intent behind the ~20/21 identical all-negative rights blocks (boilerplate vs deliberate least-privilege) — only safety_officer differs | Determines whether role differentiation is designed or accidental; resolve by authoring-era history or interview (pre-squash asset history unavailable) |
| U-C2 | Whether a cluster→arbiter grammar/reference extension was ever planned | No evidence found in either history tree; a planned-but-unbuilt extension would strengthen the capability reading |
| U-C3 | `authority_model` value set is open-ended — mapping says "adjudication/pass-through/etc." (`persona-cluster-runtime-mapping.md:39,:73`); full enumeration never authored; **"threshold" semantics are undefined anywhere** (zero consumers, no doc) | An open value set implies intended extensibility; but no registry of legal values exists |
| U-C4 | `arbiter.chord` `adjudication_mode` (`:154-175`) is never executed — cluster-side `behaviour_modes` have no consumer engine (behaviour engine is persona-side per PCE Stage 2 `:406-418`) | Whether cluster behaviour modes were meant to be live is unresolved |
| U-C5 | Intent of Mediator emitting output type `"adjudication"` (`mediator.chord:241`) — conflict-map adjudication vs drafting for the same schema | Bears directly on capability-vs-mechanism (shared contract = capability signal) |
| U-C6 | Facts-bank path correction: scena cluster-node execution lives at `chorais/chorais/runtime/scena_executor.py:746-756` (bank and `m3-arbitration-lineage.md` cite `chorais/chorais/execution/scena_executor.py`) | Citation hygiene; WS D predecessor should be corrected in its next revision |
| U-C7 | Escalation-rights target: does `can_escalate_to_arbiter` target the cluster `Arbiter@1.0` or PCE subsystem 6? No doc disambiguates (authored role reference vs subsystem "escalation directives", `persona-cognition-engine.md:201`) | The capability reading needs an escalation *destination*; undefined today |
| U-C8 | True authoring date/content of `arbiter.chord` and the cognition vocabulary — asset is *referenced* by 2026-03-28 (task-8 `:656`) but current content includes the 2026-09-24 rename (`:62`); pre-squash content unknowable from git | Chronology of the capability vocabulary |
| U-C9 | Whether the runtime lineage (X.8/X.4) ever planned to consume `authority_model`/`interaction_rights` — X.8 standardised *metadata families*, not authored cognition fields (hub contract adjudication X.8.13 `:391-434`) | Determines if authored rights were ever runtime-intended or are CCE-only |
| U-C10 | Provenance/versioning of the `.txt` mirrors of stdlib persona files (e.g. `standard_library/personas/core/analyst/1.0.0/analyst.chord.txt`, `standard_library/personas/ethicist.chord.txt`) — duplicate authoritative-looking copies; which is canonical is undetermined | Asset hygiene; could mislead future field-taxonomy refreshes |

---

**M-S7 PAUSE** in force. No mutations performed or authorised. This document records evidence only; the arbitration ruling is reserved for **ADR-M3**.