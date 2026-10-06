# M.5.4.D-3 — Context Derivation & Trigger Activation Review (Readiness Assessment)

| Field | Value |
| --- | --- |
| Authority | fig (figurativelycthulhu, tech lead) |
| Executor | Zed (GC) |
| Date | 2026-10-02 |
| Tranche | HITL-3 / Batch M — M.5.4.D-3 Context Derivation and Trigger Activation Review |
| Status | COMPLETE — ACCEPTED — CLOSED (tech-lead review ratified 2026-10-02) |
| Mode | Design / implementation-planning only (no activation, no runtime mutation, no providers, no grammar changes) |

Authoritative inputs: D-2 acceptance + review note (operational impact blocked
behind context derivation and validation corpus work); G-1/G-2/G-3 gate
rulings; M.5.4.C DP-C5 priority order (this tranche = P2 readiness);
`persona-cognition-engine.md` §2/§4 (Intent & Risk Binding Layer; Behaviour
Mode Trigger Engine); D-3 directive (workstreams D3-1…D3-6, AC-D3-1…9).

Evidence artefacts (read-only census, verdict **PASS**):

- `tests/results/HITL-3/Batch-M/m5s4d3-context-trigger-census.py` + `.txt`
- `tests/results/HITL-3/Batch-M/m5s4d3-declared-trigger-census.json`
- `tests/results/HITL-3/Batch-M/m5s4d3-trigger-dependency-matrix.json`
- `tests/results/HITL-3/Batch-M/m5s4d3-context-inventory.json`

---

## 0. Primary Question Answered

**How should runtime context be represented, derived and owned before trigger
activation is considered?**

Evidence-backed answer, per the D-3 special instruction:

> **Do not activate triggers yet.**

Trigger activation is **not yet architecturally safe** — not because the
trigger engine is dead (it is demonstrably live for its designed rule shape),
but because the *context model* cannot produce the values the declared
trigger corpus requires, and the derivation needed to produce them is itself
a behaviour-changing architecture addition that requires a validation corpus
before becoming baseline (G-2). The detailed basis follows.

---

## 1. Context Inventory (D3-1)

### 1.1 ExecutionContext surfaces (engine-native contract)

`cognition/engine/contracts.py:76-91`. The delegated translation
(`cognition/engine/runtime.py:498-540`, `_delegation_execution_context`) is
the **only operational producer** (M.5.3+ delegated path). Values observed in
the accepted corpus path:

| Surface | Delegated source | Corpus value | Consumers | Authority |
| --- | --- | --- | --- | --- |
| `user_intent` | `request.query` verbatim (runtime.py:529) | verbatim query text | weights intent bias (`weights/engine.py:185`, truthy +0.1); dynamic_rules equality branches; behaviour rules + echo (`behaviour/engine.py:68,78`); prompt query lineage echo (`prompt_builder/persona.py:98,105`); cluster builder | Host delegates verbatim; engine consumes as-is — **no derivation** |
| `risk_level` | `governance_metadata["risk_level"]` else `"low"` (runtime.py:506-508) | always `"low"` (host never supplies the key) | weights risk bias (`engine.py:191`); dynamic_rules; behaviour rules + echo; prompt echo; consensus echo (`consensus/engine.py:100`) | governance ingress field exists but is unpopulated host-side; engine defaults |
| `cluster_type` | hard-coded `None` (runtime.py:531) | always `None` on persona delegation | weights cluster bias (skipped); dynamic_rules; prompt echo | Host-owned (delegation scope) |
| `input_payload` | `{query, memory_references}` (runtime.py:525-528) | query + memory refs | IO validator (cluster path); prompt query lineage | Host-owned |
| `governance` | GovernanceContext from governance_contract (runtime.py:532-536) | profile/policy/rights from X.9 envelope | governance surfaces; prompt governance carriage | Host-owned (authority ingress) |
| `determinism_seed` | runtime_metadata else execution_id (runtime.py:518-520) | execution_id-derived | determinism/replay | Host-owned |
| `routing_metadata` | provider/model from runtime_metadata (runtime.py:510-516) | provider+model on provider runs | routing; **excluded from prompt body** (A-2 Area C classification) | Host-owned (infrastructure) |
| `metadata` | `request.context` = `{execution_id, trace_id, memory_values}` (runtime.py:539; `chorais/runtime/persona_executor.py:622-628`) | identity inputs + memory values | D-8 delegation identity hash (host-side); **`memory_values` have NO cognition consumer** (inventory finding) | Host-owned |
| `execution_id`/`request_id` | host assignment | present | trace, memory scopes, infrastructure | Host-owned (infrastructure; excluded from prompts) |

### 1.2 Derived / analysis surfaces (the derivation gap)

| Surface | Status | Designed role |
| --- | --- | --- |
| `IntentRiskBinder` | **UNIMPLEMENTED skeleton** (`cognition/engine/__init__.py:291-293`, raises `NotImplementedError`) | bind `user_intent` + compute `risk_level` for dynamic rules and behaviour triggers (`persona-cognition-engine.md` §2) |
| `BehaviourModeTriggerEngine` | **UNIMPLEMENTED skeleton** (`cognition/engine/__init__.py:308-315`) | evaluate `behaviour_modes.*.triggers`, apply `actions.on_trigger`, enforce `output_requirements` (doc §4) |
| `SignalBus` | **UNIMPLEMENTED skeleton** (`cognition/engine/__init__.py:407-414`) | emit persona signals (doc Stage 2 step 9) |
| `cognition/signals.SignalDispatcher` | skeleton — stores `_last_signal` only, **no subscription** | signal carriage |
| `cognition/query/query_normalizer.py` | canonicalisation only (UTF-8/NFC/whitespace) — **no classification** | canonical query representation |
| hooks (`before_reasoning`/`after_reasoning` names) | declarative carriage; **no executable hook implementations** (`check_input_shape`, `initialise_contradiction_map` etc. resolve to nothing) | named analysis hooks |
| memory scope | declared fields allocated to `None`; **no injected values** (`memory/manager.py::_build_snapshot`) | runtime cognitive state (e.g. `contradiction_map`) |

**Inventory conclusion:** every cognition coordinate capable of activating a
declared trigger must come from one of these unimplemented surfaces. There is
**no producer today** for classified intent, numeric risk, or any declared
event/quality signal. (Host-side footnote: `chorais/runtime/persona_executor.py`
produces `memory_values` consumed only by the D-8 identity hash — a
producer-without-consumer gap recorded for future authority.)

---

## 2. Trigger Dependency Matrix (D3-2)

Declared corpus (census, 16/16 personas, each declaring exactly **one**
behaviour mode): **25 trigger instances across 16 distinct types**.

### 2.1 Classification

| Trigger type | Class | Required input | Present producer? | Satisfiability | Operator direction (declared semantics) | Instances |
| --- | --- | --- | --- | --- | --- | --- |
| `high_risk` | numeric-threshold-context | numeric risk score ≥ threshold | **none** (context carries categorical string) | Satisfiable with derivation | `>=` | analyst 0.7; researcher 0.6; safety_officer 0.5; strategist 0.6 |
| `low_risk` | numeric-threshold-context | numeric risk score ≤ threshold | **none** | Satisfiable with derivation | `<=` | creative 0.3 |
| `user_intent` | categorical-context | classified intent == declared value | **none** (intent is verbatim query) | Satisfiable with derivation | `==` | creative "creative" |
| `low_confidence` | numeric-threshold-result | confidence ≤ threshold (post-execution) | `PersonaExecutionResult.confidence` exists — but post-execution trigger evaluation semantics do not (post-eval recomputes pre-state only) | Satisfiable with derivation | `<=` | critic 0.4 |
| `multi_option` | numeric-count-analysis | option count ≥ 2 | none | Unsatisfiable without new surface | `>=` | optimiser 2 |
| `low_feasibility` | numeric-quality-analysis | feasibility score ≤ 0.5 | none | Unsatisfiable without new surface | `<=` | engineer |
| `low_context` | numeric-quality-analysis | context-sufficiency score ≤ 0.5 | none | Unsatisfiable without new surface | `<=` | historian |
| `low_structure` | numeric-quality-analysis | structure score ≤ 0.5 | none | Unsatisfiable without new surface | `<=` | librarian |
| `low_clarity` | numeric-quality-analysis | clarity score ≤ 0.5 | none | Unsatisfiable without new surface | `<=` | linguist |
| `contradiction_detected` | presence-event | named signal present at evaluation time | none (SignalBus unimplemented) | Unsatisfiable without new surface | any | researcher, critic, historian, linguist |
| `ethical_violation_detected` | presence-event | named signal present | none | Unsatisfiable without new surface | any | ethicist |
| `unsafe_argument_detected` | presence-event | named signal present | none | Unsatisfiable without new surface | any | safety_officer |
| `argument_received` | presence-event | named signal present | none | Unsatisfiable without new surface | any | 4 adversarial personas |
| `missing_constraints` | presence-event | named signal present | none — engineer emits `constraint_gap_detected` (vocabulary mismatch) | Unsatisfiable without new surface | any | engineer |
| `missing_metadata` | presence-event | named signal present | none — librarian emits `metadata_missing` (vocabulary mismatch) | Unsatisfiable without new surface | any | librarian |
| `resource_constraint` | presence-event | named signal present | none | Unsatisfiable without new surface | any | optimiser |

### 2.2 Corpus-level totals

| Class | Types | Instances | Share |
| --- | --- | --- | --- |
| Immediately satisfiable (engine possesses inputs today) | **0** | **0** | 0% |
| Satisfiable with derivation | 4 (`high_risk`, `low_risk`, `user_intent`, `low_confidence`) | 7 | 28% |
| Unsatisfiable without new surfaces (event/quality analysers) | 12 | 18 | 72% |

### 2.3 Why triggers are inert today — precise mechanism

Three independent structural facts, each census-verified:

1. **Adapter shape:** `_derive_behaviour_config` (`cognition/registry/chord_adapter.py:86-104`) carries `behaviour_config = {"active_modes": [...]}` only — **0/16 personas carry a `triggers` key** into `behaviour_config`. Declared typed trigger lists remain verbatim in `cognition["behaviour_modes"]` (documented adapter posture: "carry declared behaviour modes without inventing trigger semantics").
2. **Engine shape:** the live `BehaviourEngine.evaluate_pre_execution_behaviour` (`behaviour/engine.py:53-81`) evaluates a **mode-keyed mapping** `{mode: {user_intent?, risk_level?}}` with string-equality semantics — a shape **no persona declares** (16/16 declare typed `{type, threshold}` lists). Census engine-liveness proof: a synthetic model carrying the designed shape **does fire** (`triggered=['alert']`) — the engine is live; the declared shape never reaches it.
3. **Context values:** even in the designed shape, categorical equality can never match under the delegated context (`user_intent` = verbatim query text; `risk_level` = `"low"`; `cluster_type` = `None`).

Observed outcome (16/16 personas, delegated-style context): `triggered_modes == []`
and 0 dynamic rules fired — re-affirming accepted findings F-2 (A-1) and the
D-2 corpus-path finding.

### 2.4 Signal-vocabulary alignment (evidence for the event class)

Declared `signals.emits` vs trigger types: only **4/25** trigger instances
exactly match the declaring persona's own `emits` entries
(`contradiction_detected` ×2 — researcher/critic; `ethical_violation_detected`;
`unsafe_argument_detected`). Two semantic mismatches:
`missing_constraints` ↔ `constraint_gap_detected` (engineer),
`missing_metadata` ↔ `metadata_missing` (librarian). No persona declares an
`emits` entry for `argument_received` (the entire adversarial class) or
`resource_constraint`. Full alignment matrix in
`m5s4d3-trigger-dependency-matrix.json`.

---

## 3. Context Derivation Model & Ownership (D3-3)

### 3.1 Candidate derivation strategies (evidence-anchored)

| Candidate | Mechanism | Determinism | Assessment |
| --- | --- | --- | --- |
| Rule-based deterministic classification | Keyword/pattern rule table over the canonical query (doc §2 MVP: "rule-based intent/risk mapping"; ordered rule execution, first-match policy fixed by contract) | Deterministic by construction; replayable; explainable | **Viable** — matches the designed `IntentRiskBinder` contract. BUT: the class vocabulary it produces becomes a behavioural contract for dynamic_rules + triggers; choosing it is behaviour-changing and requires validation corpus (G-2) |
| Host-declared context | Host supplies categorical intent/risk in `DelegationRequest` (the `risk_level` ingress field already exists and overrides the engine default today) | Deterministic (declared, echoed) | **Viable for risk** (authority-owned ingress — governance already owns risk posture conceptually). **Not viable as the sole intent source**: intent classification from the query is a cognition capability, not an authority act; host-side classification would move capability across the EBA-P boundary |
| LLM classification | Model classifies its own intent/risk | **Non-deterministic** | **Rejected** — violates the authoritative requirement (derived context must be deterministic; the LLM may not be the authority). Documented per D3-5 and rejected |

### 3.2 Context ownership matrix

| Context dimension | Derived? | Owner | Rationale |
| --- | --- | --- | --- |
| `user_intent` (ingress) | No — verbatim echo | Host delegates; Boundary translates | Canonical lineage `query → user_intent` (AC-8) must remain byte-stable; **never mutated in place** |
| `user_intent` (classified) | Yes — proposed | **Engine** (deterministic rule binder; `IntentRiskBinder`-shaped) | Deriving cognition coordinates from the delegated query is engine capability; must be an **additive** surface (e.g. `metadata["derived_intent"]` or an `IntentRiskContext` object), leaving ingress untouched |
| `risk_level` (categorical ingress) | Existing field | **Host** (governance ingress; authoritative when supplied) | Already implemented at runtime.py:506-508; host never populates it today — an authority-side decision, not an engine one |
| `risk_level` (engine fallback) | Default `"low"` | Engine (deterministic default) | Current behaviour; unchanged |
| `risk_score` (numeric) — only if numeric triggers are ever activated | Yes — proposed | **Engine** (derived, deterministic) | Must be a **distinct surface** — must not be conflated with the governance categorical `risk_level` (two different concepts; §7 conflict C-6) |
| `cluster_type` | No | Host (delegation scope) | `None` on persona delegation; no engine derivation proposed |
| Event/quality signals (presence + analysers) | New surfaces | **Engine** (new capability subsystems) | Signal bus / analysers are new engine capability; out of D-3 implementation scope; deferred |
| Infrastructure surfaces (`execution_id`, `request_id`, routing, seeds, counters, identity) | No | Host | A-2 Area C classification stands |

### 3.3 Non-negotiable constraint: additive derivation

Derivation **must not mutate** `ExecutionContext.user_intent` (or any existing
ingress field). The canonical lineage `query → user_intent → builder query →
rendered query` and the prompt's verbatim query echo are ratified invariants
(AC-8, M.5.3). Classified intent/risk must ride in **new additive surfaces**.
Any implementation that rewrites ingress values is an EBA-P violation
candidate and shall be rejected at review.

---

## 4. Trigger Semantics Proposal (D3-4)

Aligned with ratified G-2 (fail-closed; evaluation timing Admission → Context
analysis → Trigger evaluation → Weight composition → Materialisation; numeric
`>=`; boolean equality; any = presence) and the D-2 dynamic-rules precedent
(exact string equality, machine-readable skip reasons, no best-effort).

### 4.1 Type→semantics contract (proposed)

| Trigger form | Matching semantics | Failure posture |
| --- | --- | --- |
| numeric threshold (`threshold: <number>`) | comparison against a **numeric** context/derived value; operator direction **per type contract** (§4.2 — open conflict with G-2's uniform `>=` reading for the `low_*` family) | context value absent, non-numeric, or malformed trigger → **do not execute**, record reason (no coercion, no best-effort) |
| categorical (`user_intent` style) | exact string equality against the classified intent vocabulary (D-2 dynamic-rules precedent; no normalisation beyond canonical query NFC) | vocabulary value absent from context → skip with reason |
| presence (`threshold: "any"`) | named signal/event present in an evaluation-time signal state; payload not interpreted | signal layer absent → the trigger can never match; skip (or type-gate at admission — §8) |
| boolean | strict `true`/`false` equality | non-boolean declared value → skip with reason |
| unknown `type` | **do not execute**; fail-closed with `unknown-trigger-type` | mandatory |

### 4.2 Operator direction — CONFLICT RAISED (requires ruling)

G-2 fixed numeric semantics as `threshold >= value`. The declared corpus uses
`low_*` trigger names whose **declared semantics are direction-inverted**
(`low_risk ≤ 0.3`, `low_confidence ≤ 0.4`, `low_feasibility/context/structure/clarity ≤ 0.5`):
under uniform `>=`, a `low_risk` trigger would fire when risk is HIGH — the
opposite of the declared intent. Options for ruling:

- **(a) Per-type operator contract** (recommended): `high_*`/`multi_option` → `>=`; `low_*` → `<=`. Derived from declared type semantics; no grammar change. Extends G-2 with an explicit type→operator table.
- **(b) Uniform `>=` (strict G-2 reading)**: `low_*` triggers then can never fire correctly → they must be permanently fail-closed (or re-declared) — a behavioural dead set.
- **(c) Declared-operator grammar extension** (e.g. `operator:` field): **not authorised** (grammar change).

D-3 records the conflict and takes **no position beyond the recommendation**;
activation must not proceed without a ruling.

### 4.3 Evaluation timing and ordering (proposed)

- **Pre-execution class** (context-derived: `high_risk`, `low_risk`, `user_intent`): evaluated in the G-2 slot — after context analysis, before weight composition. Modes in sorted mode-name order (doc §4 determinism rule); triggers within a mode in declared order; first-match per trigger, OR-semantics across a mode's trigger list (a mode fires if **any** of its triggers matches — the only reading consistent with `creative`'s two triggers on one mode; recorded as a proposal, not a ruling).
- **Post-execution class** (`low_confidence`): requires a post-execution trigger evaluation phase that does not exist today; deferred — not part of any near-term activation.
- **Event class** (presence): requires an implemented signal layer with a defined evaluation-time signal state; deferred.
- **Failure posture:** fail-closed everywhere (G-2 ratified; D-2 precedent). Malformed trigger objects (non-mapping, missing `type`, unknown type, malformed/non-scalar threshold) → do not execute; record `trigger-skip-reason`; execution failure preserves existing behaviour state (D-2 preservation semantics).

### 4.4 Actions layer (dependency finding — not proposed for implementation)

Every declared mode carries `actions.on_trigger` (`increase_weight` self ×11;
`veto` self; `escalate` actor **arbiter**; plus adversarial `invert`/`perturb`/
`attack_structure`/`simulate_threat`). **No executor exists for any action.**
If triggers are ever activated, fired actions must have defined semantics
before any action executes. The minimal safe posture (record-only
`ActionDirective` echo in `behaviour_state`) still requires a ruling, because
`escalate(actor: arbiter)` touches arbiter/governance surfaces that are
deferred (R-C7, §16.25.2).

---

## 5. EBA-P Assessment (D3-5)

| Boundary | Assessment |
| --- | --- |
| **Host owns authority** | Untouched by the proposed model. Authority surfaces (delegation, governance ingress incl. `risk_level`, execution identity, routing, infrastructure metadata) remain host-owned. Host-side intent classification is **rejected** as an ownership violation (capability, not authority). |
| **Boundary owns translation** | Untouched. `_delegation_execution_context` remains the one-way translation; derivation would occur **engine-side, after translation**, on the engine-native contract. No new translation surface proposed. |
| **Engine owns capability** | **Strengthened** — context derivation and trigger evaluation are engine capabilities (`IntentRiskBinder`/`BehaviourModeTriggerEngine` are engine-contract skeletons by design). |
| **Provider / LLM** | No authority. LLM-based derivation documented and **rejected** (non-deterministic; violates the authoritative determinism requirement). Materialisation continues to consume realised state as **echo** (LLM never authority) — A-2/B findings and R-C2 stand. |

Specific drift checks:

- **No ownership drift** in the proposed derivation model (additive engine-internal surfaces; host/boundary untouched).
- **No authority duplication**: derivation does not create a second execution, routing, transport, retry, or governance authority (CR-08 lineage intact).
- **No registry changes**: no grammar change (triggers ride `behaviourModesField : BEHAVIOUR_MODES mapValue` — generic carriage, verified `Chord.g4:178-179`); no registry/adapter semantics change proposed in D-3.
- **Lineage safety**: the additive-derivation constraint (§3.3) protects AC-8 lineage and D-7/D-8 replay/identity invariants.

**One warning to carry forward:** Option A/B implementation (if authorised)
would change effective weights and prompt bytes on the delegated path — i.e.
behaviour-changing — and is therefore gated on a validation corpus before
becoming baseline (G-2; D-2 review note). This is not a drift, but it is the
activation gate.

---

## 6. Conflicts & Clarifications Raised

| # | Conflict / clarification | Evidence | Disposition needed |
| --- | --- | --- | --- |
| C-1 | **G-2 numeric operator direction vs declared `low_*` family** (§4.2) | 6/25 instances need `<=` | Tech-lead ruling (options a/b/c) |
| C-2 | **Legacy design-doc sequence vs ratified G-2 sequence**: `persona-cognition-engine.md` Stage 2 composes weights (step 3) *before* trigger evaluation (step 4); G-2 orders trigger evaluation *before* weight composition | doc §"Stage 2" vs G-2 ruling | G-2 is the ratified authority; doc requires amendment at implementation time; recorded to prevent re-litigation |
| C-3 | **Mode activation semantics**: adapter currently carries ALL declared modes as `active_modes`; 16/16 personas declare exactly one mode. If triggers gate activation ("off until triggered"), every persona loses its mode under non-matching context — a whole-corpus behaviour change. If declared modes stay always-active, triggers become additive modifiers. | census A; adapter behaviour | Tech-lead ruling before any activation |
| C-4 | **Event-class vocabulary mismatch** (`missing_constraints` ↔ `constraint_gap_detected`; `missing_metadata` ↔ `metadata_missing`; `argument_received`/`resource_constraint` have no matching emits) | census C alignment matrix | Reconciliation authority needed before any event-class work |
| C-5 | **Actions layer has no executor**; `escalate(actor: arbiter)` touches deferred arbiter/governance surfaces | §4.4 | Ruling on action semantics (record-only echo vs deferral) before activation |
| C-6 | **`risk_level` overload**: governance categorical risk vs numeric trigger thresholds are two different concepts | §3.2 | Numeric triggers require a distinct derived `risk_score` surface; conflation rejected |
| C-7 | **`memory_values` produced but unconsumed** (host → identity hash only) | §1.1 metadata row | Inventory finding; no action authorised in D-3 |
| C-8 | **Stale engine docstrings**: `BehaviourEngine` and `EphemeralMemoryManager` still claim "MVP: all method bodies raise NotImplementedError()" while bodies are implemented | `behaviour/engine.py:24-27`, `memory/manager.py:21-24` | Documentation hygiene; no behaviour impact; candidate for a future housekeeping authorisation |

---

## 7. Implementation Options (D3-6)

### Option A — Context derivation only

Implement the deterministic engine-side context analysis stage
(`IntentRiskBinder`-shaped: rule-based intent classification + risk
normalisation) producing **additive** derived surfaces. **No trigger
activation.** Direct effect: dynamic_rules (D-2) begin firing on the
delegated path where categorical branches match — **this alone changes
effective weights and prompt bytes** (behaviour-changing; G-2/D-2-note gate
applies). Blast radius: all 16 personas' weight composition; corpus-wide
prompt deltas; validation corpus required before baseline.

### Option B — Context derivation + trigger activation

Option A plus `BehaviourModeTriggerEngine` implementation limited to the
**pre-execution context-derived class** (numeric risk triggers + categorical
intent triggers, 5 types / 8 instances), with typed semantics per §4, fail-
closed posture, and a ruling-resolved operator direction (C-1) and mode
semantics (C-3). The remaining 12 types (18 instances) remain unactivatable
absent new surfaces. Actions: record-only echo pending C-5 ruling. Highest
risk; two coupled behaviour-changing layers; requires validation corpus first.

### Option C — Deferred activation

Record findings; implement nothing; derivation design remains a decision
package. Consistent with the D-3 special instruction; loses nothing except
schedule.

**Evidence-based readiness statement:** the trigger corpus is 0% immediately
activatable; 28% activatable after a derivation subsystem exists; 72% blocked
behind new signal/analyser surfaces. Options A and B are both
behaviour-changing and corpus-gated. **The evidence supports Option C now,
Option A as the first implementation step when behaviour change is
authorised, and Option B only after A is validated.**

---

## 8. D-4 Recommendation Package

> Recommendations only. No implementation is authorised by D-3.

- **DP-D4-1 — Staged adoption**: adopt Option A (context derivation only) as the D-4 implementation scope IF behaviour change is authorised; triggers remain unactivated until a validation corpus (D-5-class) exists. Option C remains the default if behaviour change is not yet authorised.
- **DP-D4-2 — Trigger semantics contract**: ratify the §4 type→semantics contract **including a C-1 ruling** (operator direction) before any trigger implementation work.
- **DP-D4-3 — Mode semantics ruling**: resolve C-3 (always-active vs gated modes) before activation; the answer determines whether activation is corpus-wide behaviour change or additive.
- **DP-D4-4 — Deferred surfaces register**: event/signal class (12 types), post-execution class, quality analysers, and the actions layer are formally deferred pending new-surface authority; each requires its own design + validation cycle.
- **DP-D4-5 — Derivation contract constraints**: any derivation implementation must preserve (i) additive-only context surfaces, (ii) verbatim `user_intent` ingress, (iii) determinism + explainability + fail-closed posture (D-2 precedent), (iv) host `risk_level` ingress authority, and must be replayable/auditable (D-7/D-8-compatible).
- **DP-D4-6 — Validation prerequisite**: per G-2 and the D-2 review note, both context derivation and trigger activation are behaviour-changing; the validation corpus (D-5-class) is the gate to baseline status. D-5 remains unauthorised.

---

## 9. Mutation Inventory

**None.** D-3 performed no code, grammar, persona, prompt, materialiser, or
runtime mutations. Artefacts produced (analysis only):

- `tests/results/HITL-3/Batch-M/m5s4d3-context-trigger-census.py` + `.txt` (transcript, verdict PASS)
- `tests/results/HITL-3/Batch-M/m5s4d3-declared-trigger-census.json`
- `tests/results/HITL-3/Batch-M/m5s4d3-trigger-dependency-matrix.json`
- `tests/results/HITL-3/Batch-M/m5s4d3-context-inventory.json`
- `docs/design/cognition/m5s4d3-context-trigger-readiness.md` (this report)
- Session log §31

Accepted corpora (`materialisations/`, `-a2/`, `-M-5-4-B/`, `-d1/`, `-d2/`)
and all accepted matrices are untouched.

---

## 10. Validation & Evidence Quality

- Census executed read-only against the **accepted corpus** via the registry resolver (`resolve_reference`), exercising only existing engine surfaces (`BehaviourEngine.evaluate_pre_execution_behaviour`, `WeightCompositionEngine.compose_persona_weights_with_trace`) as observation. No provider, no delegation, no network, no OLLAMA; `OLLAMA_ENDPOINT`/`OLLAMA_MODEL` never read.
- Census verdict **PASS** (11/11 checks): 16/16 resolved; 16/16 single-mode; 25 triggers; 16 distinct types; full classification coverage (no unclassified, no phantom); 0/16 adapter `triggers` carriage; 16/16 `triggered_modes` empty; 0/16 dynamic rules fired; engine liveness proven; 16/16 echo fidelity.
- Classifications are grounded in code references cited per row; where evidence was insufficient (e.g. exact OR/AND semantics, action intent), the item is **recorded as a proposal or open conflict — not inferred as fact** (D-3 special instruction).

---

## 11. Tech-Lead Acceptance (2026-10-02)

M.5.4.D-3 is **REVIEWED — ACCEPTED — CLOSED**. Rulings recorded:

> C-1 — Option A approved
> (per-type operator contract: `high_*`/`multi_option` → `>=`,
> `low_*` → `<=`)
>
> C-3 — Always-active modes; triggers additive
>
> C-5 — Record-only actions
>
> DP-D4-1 — Option A ratified as future implementation path
>
> R-D3-1 — Trigger activation remains unauthorised until:
> context derivation exists, and a validation corpus has been
> authorised and executed.

Resolution mapping (the ruled dispositions, applied at future implementation
— the body sections above remain the historical assessment record):

- **C-1** resolves §4.2: the type→operator contract is the per-type table
  (`>=` for `high_risk`/`multi_option`; `<=` for the `low_*` family; `==`
  categorical; `any` presence) — supersedes a uniform `>=` reading for
  numeric triggers.
- **C-3** resolves §6-C-3 and the §7 blast-radius question: declared modes
  remain **always-active** (current adapter posture unchanged); trigger
  evaluation, when eventually authorised, is an **additive modifier layer**
  (`triggered_modes` + record-only directives) — not corpus-wide mode gating.
- **C-5** resolves §4.4: fired actions are recorded as **ActionDirective
  echoes** in behaviour state only — no execution; `veto`/`escalate` never
  execute without separate deferred-surface authority.
- **DP-D4-1** resolves §7/§8: **Option A (context derivation only)** is the
  ratified future implementation path; trigger activation is not part of it.
- **R-D3-1** formalises the dual gate: activation requires BOTH (a) context
  derivation existing AND (b) a validation corpus authorised **and executed**.
  Neither condition is met today; D-5 remains unauthorised.

No further work is authorised by this acceptance. D-4 has not been directed.

---

**PROGRAMME STATE:** M.5.4.D-3 paused as accepted and closed. No activation,
no implementation, no validation corpus. Awaiting the next authorisation
directive.

---

**Prepared By:** Zed (GC)
**For:** fig (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — Grammar Unification & Cognition Engine Integration