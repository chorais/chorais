# Delegation Boundary Design — Chorais ↔ Cognition (M.4.0 Design Package)

| Field | Value |
|---|---|
| **Status** | RULED — all M.4.0 decisions ruled 2026-09-29 (Q-M4-1 → Option C; D-1…D-7, D-9, D-10 APPROVED; D-8 APPROVED IN DESIGN, final ratification during implementation review) · consolidated under M.4.1 Design Consolidation |
| **Date** | 2026-09-29 |
| **Tranche** | HITL-3 / Batch M — Phase M.4.0 (DESIGN MODE) |
| **Authority** | Calum (figurativelycthulhu, tech lead) — rulings required |
| **Executor** | Zed (GC) |
| **Governing ADR** | `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md` (Ratified, 2026-09-29) |
| **Related** | ADR-0092; `docs/design/cognition/m3-hybrid-lineage-feasibility.md`; `m3-execution-boundary-map.md`; `m3-arbitration-capability-analysis.md`; `m3-cognitive-topology-report.md`; `m3-cognition-cli-alignment.md`; `docs/design/ir/state-of-the-union.md`; `docs/design/ir/round-trip-seams.md`; session log §16 (`conversation_history/HITL-3/Batch-M/session-log.md`) |
| **Mode constraints** | M-S7 mutation gate CLOSED for code (design artefacts only). M-S8, M-S9, M-S10, C-Q1/AF-6, C-Q6 in force. |

---

## 0. Purpose, Mode, and Compliance Invariant

### 0.1 What this document is

This is the **decision package** for the Chorais ↔ Cognition delegation boundary,
produced under the M.4.0 DESIGN MODE directive and under **Ruling 3
(decision-package model)**: this document *analyses, compares, and recommends*.
**It makes no architectural choices.** Every recommendation surfaces its
alternatives and carries a DECOR block (Decisions, Evidence, Consequences,
Options, Risks). The tech lead issues individual rulings; each decision in the
register (§1) remains non-binding until ruled.

**Ruled 2026-09-29 (M.4.1 consolidation):** every register decision has now been
ruled. Dispositions are recorded in §17 and folded into the body sections
below; the register (§1) records the ruled status of each decision. The
consolidated implementation handoff artefact is the Implementation Readiness
Package (`docs/design/cognition/delegation-implementation-readiness.md`).

When the tech lead authorises IMPLEMENTATION MODE, this document becomes the
authoritative design package for implementing the bridge and boundary between
Chorais and Cognition, such that:

1. Chorais can pass parameters (such as an input query) to the cognition engine;
2. the cognition engine receives and can access those parameters;
3. the cognition engine runs the cognition process; and
4. output is returned to the Chorais execution point.

### 0.2 Mode constraints (binding)

- **M-S7:** no code, runtime, or cognition mutations during design mode. This
  document is the only sanctioned output of M.4.0 besides session-log records.
- **M-S8:** no rename without ownership proof. Nothing here renames any surface;
  EE-1.0 is untouched.
- **M-S9:** no silent semantic degradation. Boundary designs must preserve,
  canonicalise, or fail — never silently weaken authored semantics.
- **M-S10:** extension beats creation. No new IR family. The boundary extends
  existing patterns (evidence: §3.4); creating `CognitionIR`-class structures is
  prohibited absent a proven triple gap (ownership / attachment / capability).
- **C-Q1 / AF-6:** cognition owns no IR. Delegation contracts are **boundary
  contracts, not IR** (§3.4).
- **C-Q6:** round-trip contract authority withheld. Replay/determinism content
  in §10–§11 is recorded as design notes, not contract enforcement.

### 0.3 First principle (compliance invariant)

> Chorais does not perform cognition.
> Cognition does not own workflow execution.
> Chorais orchestrates.
> Cognition executes cognition.

Every design in this package is checked against this invariant. A design that
collapses the distinction (Chorais reasoning about results; Cognition deciding
what executes next) is non-compliant and is rejected on that basis alone.

Note (ADR-0092, M.3.2 realignment): a provider call occurring *inside* Cognition
does not transfer execution ownership to Cognition. Execution ownership and
cognitive execution are separate concerns.

### 0.4 Recorded tension for the tech lead

The M.4.0 directive states: *"The implementation seam does not yet exist, but
MUST exist by the time M.4 is closed."* Ruling 1 states: *"Batch M closure no
longer depends on implementation of the delegation bridge."*

Executor reconciliation reading: Ruling 1 removed the *additional*
Batch-M-level integration requirement inherited from the original M.3 charter;
M.4's own closure terms are set by its implementation-mode directive (scope,
success criteria, rollback criteria, validation requirements) — which includes
the seam-existence obligation.

**RESOLVED (tech lead, 2026-09-29):** the reconciliation is accepted. The
apparent conflict evaporates when viewed correctly: Ruling 1 changed **Batch M
closure**; it did not automatically change **M.4 closure**. Batch M no longer
requires full cognition integration; M.4 may still require delegation
implementation depending on the implementation directive. Those are different
scopes.

---

## 1. Decision Register

Every entry below was a recommendation under Ruling 3. All entries were ruled
by the tech lead on 2026-09-29 (dispositions in §17). Full analysis and DECOR
blocks are in the referenced sections.

| ID | Decision | Recommendation | Status |
|---|---|---|---|
| **D-1** | Delegation seam placement (WS A) | Cognitive-actor execution entry — the persona node execution boundary inside the Chorais runtime executors; cluster fan-out and assembly dispatch consume the same seam | **APPROVED** — persona-gated cognitive execution seam (2026-09-29) |
| **D-2** | Authored-semantics carriage (WS B) | Actor-reference registry resolution (existing path), not inline payload materialisation | **APPROVED** (2026-09-29) |
| **D-3** | Contract placement & import direction (WS B) | Contracts owned by cognition in a single module (`cognition/delegation/contracts.py`); Chorais runtime imports that module only — the single sanctioned production Chorais→cognition import; contracts are boundary contracts, not IR | **APPROVED** with caveat: boundary-owned contract family — physically resident in Cognition, conceptually a Boundary Contract, not a Cognition internal type (2026-09-29) |
| **D-4** | Memory transport (§9) | Values-in-context: Chorais resolves memory references and passes values; cognition never touches the memory store; response memory outputs are declarations persisted by Chorais | **APPROVED** (2026-09-29) |
| **D-5** | Governance transport (§8) | Read-only governance envelope in the request (derived from RGE); cognition may not widen posture (M-S9); response governance outcomes always audited by Chorais | **APPROVED** (2026-09-29) |
| **D-6 / Q-M4-1** | NATOS role (WS D — named in the directive) | **Option C — inter-authority lingua franca, at boundary granularity**: the delegation contract is NATOS-native at the seam; cognition is NATOS-aware at its boundary handler only; no parallel translation representation | **APPROVED — Option C**, with clarifications (2026-09-29) |
| **D-7** | Replay treatment (§10) | Per-delegation response artefacts persisted as bounded assets referenced by the scena seal; replay never re-delegates (lineage-reuse) | **APPROVED** (2026-09-29) |
| **D-8** | Determinism treatment (§11) | Stable-field identity hashing (no wall-clock in identity — x8133 `_stable_meta` precedent); delegation counter analog to `tool_invocation_counter`; fresh-hub regression guard extended | **FULLY RATIFIED** — DR-1 approved (2026-09-29); counter scope: per scena execution; concrete lifecycle ratified as presented (readiness §9) |
| **D-9** | Escalation propagation (WS F) | Cognitive escalation (`can_escalate_to_arbiter`) maps to runtime `ESCALATE` via the precedence engine as the target state; audit-only propagation is the minimum viable floor | **APPROVED** — audit-first with mapping to runtime escalation (2026-09-29) |
| **D-10** | Cognition pseudo-envelope (§6) | Retire at implementation-mode switch (replaced by the delegation response contract) | **APPROVED** — retire when the delegation seam becomes real; replace, do not preserve (2026-09-29) |

**M.4.2 review addendum (2026-09-29):** the tech lead's M.4.2 review rulings
refined the implementation dispositions of this register — NATOS taxonomy
extension restricted to V1 (R1), CEIT discipline/authority split (R2),
provider-dispatch authority location (R3), delegation-policy owner (R4),
registry-resolution activation (R5), CLI ownership and Mode A/B strategy
(R6/R7/R8), Stage 5 retirement sequencing (R9), Stage 6 pull-forward (R10),
M.5 boundary confirmation (R11), binding mutation principle (R12). Recorded
in full in §18. **D-8 remains PROVISIONALLY APPROVED** — final ratification
during implementation review (decision request DR-1 in the M.4.3
authorisation package).

**M.4.3 update (2026-09-29):** the authorisation package was ACCEPTED and
DR-1 was APPROVED — **D-8 is now FULLY RATIFIED**, with delegation-counter
scope **per scena execution** (see §19).

---

## 2. Workstream A — Delegation Seam Placement

### 2.1 The four questions

| Question | Answer (recommended, D-1) |
|---|---|
| Where does Chorais hand off? | At the **cognitive-actor execution boundary**: the point where a Chorais executor is about to execute a persona/arbiter cognitive actor (today: the persona provider-invocation gate). |
| Where does Cognition receive? | At the **CognitionEngineRuntime facade boundary** — a new delegation entry on `cognition/engine/runtime.py` (`CognitionEngineRuntime`, `cognition/engine/runtime.py:36-96`); orchestrator internals unchanged in design. |
| Where does Cognition return? | A **delegation response contract** delivered back into the calling executor's context (§4). |
| Where does Chorais resume? | In the calling executor: validate → persist → attach audit/trace references → advance workflow state. |

### 2.2 Verified seam context (implementation reality)

- Chorais **currently performs cognition** at the persona provider invocation
  gate: `_invoke_provider` runs `run_x9_gate_with_session_log(call_site="persona",
  category="providers", …)` and blocks on refusal via `PersonaProviderError`
  (`chorais/chorais/runtime/persona_executor.py:328-352`). This is the exact
  point where workflow execution today reaches past the boundary into cognitive
  territory — the seam replaces this direct crossing.
- Persona consumption of IR: `_persona_fields` merges `persona_ir.cognition` +
  `persona_ir.config` into a `dict[str, ValueIR]`
  (`chorais/chorais/runtime/persona_executor.py:724-731`).
- Cluster fan-out is a **consumer of the persona seam**: broadcast iterates
  `sorted(routed_personas.keys())` and calls `self._persona_executor.execute(…)`
  per persona (`chorais/chorais/runtime/cluster_executor.py:55-78`, fan-out at
  `:65-70`).
- Assembly dispatch composes both executors
  (`chorais/chorais/runtime/assembly_executor.py:85-97`).
- The runtime loop already marks the orchestration window: loop state
  `PERSONA_GATED` among PREPARED/ROUTED/PLANNED/EXECUTING/…
  (`chorais/chorais/runtime/runtime_loop_v2.py:20-28`).
- Engine ABC consumes `AssemblyEffectiveIR`
  (`chorais/chorais/execution/engine.py:29-39`;
  `chorais/chorais/execution/sync_engine.py:70-74`).

### 2.3 Candidate seam matrix (five candidates, per the directive)

| Candidate | Complexity | Ownership compliance | Determinism impact | Replay impact | Governance impact | Verdict |
|---|---|---|---|---|---|---|
| **A. Persona-execution entry** (cognitive-actor boundary) | Low–moderate: one seam, reused by cluster/assembly | **Full**: Chorais keeps selection + flow; Cognition gets one actor at a time | Bounded: per-actor identity (D-8) | Bounded: per-delegation artefacts (D-7) | RGE envelope in; outcomes audited out (D-5) | **RECOMMENDED** |
| B. Cluster-execution entry (whole-cluster delegation) | Moderate | **Violates WS F preserve**: actor selection moves into Cognition | Cluster-level identity coarser | Cluster-level artefacts | Governance context diluted | REJECTED |
| C. Scena-execution entry (whole-scena delegation) | High | **Violates first principle**: workflow execution ownership would cross into Cognition | Poor: scena identity is runtime-owned | Replay substrate already owns scena artefacts | RGE is scena-level; handing the whole scena over blurs admissibility | REJECTED |
| D. Assembly-execution entry | Moderate–high | assembly + effective surfaces are IR-adjacent; delegation at this level drags IR across the boundary | Assembly identity couples to IR hashes | IR-hash coupling complicates lineage reuse | Acceptable but indirect | REJECTED |
| E. Runtime-loop boundary only | Low | Compliant but **useless**: no actor identity at loop boundaries — nothing cognitive is being delegated | None | None | None | REJECTED |

### 2.4 Recommendation (D-1)

**Recommended seam: candidate A — the cognitive-actor execution entry.**

> **RULING (D-1, 2026-09-29): APPROVED — persona-gated cognitive execution
> seam.** The handoff occurs at **Actor Required → Actor Resolution →
> Delegation** — not at cluster ownership and not at workflow ownership, which
> would shift authority into Cognition in ways ADR-0092 explicitly disallows.
> Chorais owns orchestration, stage progression, and workflow state; Cognition
> owns actor execution.

- **Delegation point:** the persona/arbiter node execution boundary inside the
  Chorais runtime executors, at the site where the runtime currently crosses
  directly into provider invocation (`persona_executor.py:328-352`).
- **Consumed by:** cluster fan-out (each persona in the sorted broadcast is one
  delegation; `cluster_executor.py:65-70`) and assembly dispatch
  (`assembly_executor.py:85-97`). The seam is defined once; cluster and assembly
  delegation are fan-out/facade uses of the same seam — no separate seams.
- **Orchestration marker:** `PERSONA_GATED` (`runtime_loop_v2.py:20-28`) remains
  the loop's record that the workflow is paused at a cognitive-actor boundary.
- **Receive point:** the `CognitionEngineRuntime` facade
  (`cognition/engine/runtime.py:36-96`) gains a delegation entry method. Its
  existing `execute(cluster_model, persona_models, context)` /
  `execute_persona_only(...)` signatures remain internal surfaces; the design
  does not change orchestrator internals.
- **Return point:** the delegation response contract (§4) returned to the
  calling executor's frame.
- **Resume point:** the calling executor validates the response, persists
  outputs/declarations, attaches audit + trace references, and advances the
  workflow (loop states continue under Chorais control).

#### DECOR — D-1

- **Decisions:** one seam at the cognitive-actor execution boundary; cognition
  receives one actor per delegation; Chorais keeps selection, flow, and
  persistence.
- **Evidence:** X.9 gate is today's crossing point
  (`persona_executor.py:328-352`); cluster broadcast is per-persona
  (`cluster_executor.py:55-78`); first-success arbitration is runtime-side
  (`cluster_executor.py:233-244`); facade exists
  (`cognition/engine/runtime.py:36-96`); loop state `PERSONA_GATED` exists
  (`runtime_loop_v2.py:20-28`).
- **Consequences:** + maximal ownership compliance; + finest-grained identity
  for determinism/replay; + cluster/assembly reuse without new seams; −
  per-persona delegation calls (fan-out cost is a per-call boundary crossing —
  acceptable at design level; batching is an implementation-mode performance
  note, not a design change).
- **Options:** candidates A–E above.
- **Risks:** seam could creep outward (cluster-level delegation) if later
  convenience demands it — guarded by the first principle; fan-out latency for
  large clusters — recorded, not solved.

### 2.5 Rejected alternatives (recorded per directive)

- **Whole-cluster delegation (B):** moves actor selection into Cognition —
  directly violates the WS F preserve requirement and collapses the
  orchestration/cognition distinction.
- **Whole-scena delegation (C):** transfers workflow execution ownership —
  prohibited by the first principle.
- **Loop-boundary-only (E):** no actor identity exists at loop boundaries; a
  delegation with no actor is not a cognitive delegation.

---

## 3. Workstream B — Request Contract Design

### 3.1 Conceptual model (expansion of ADR-0092 §4 — ten fields)

Semantics only; no implementation format is chosen here (ADR-0092 out-of-scope
rule carried forward; format materialises as NATOS kinds only if Q-M4-1 is
ruled accordingly, §5).

| # | Field | Semantics | Source (owner) | Determinism treatment |
|---|---|---|---|---|
| 1 | `execution_id` | Chorais-owned execution identity; stable across the whole delegation round-trip | Chorais runtime | Never regenerated inside Cognition; echo-only in response |
| 2 | `stage_id` | Workflow position (scena stage / node identity) at which the actor is required | Chorais runtime | Stable workflow identifier, not a wall-clock derivative |
| 3 | `actor_reference` | Authored reference of the required cognitive actor (e.g. `Persona@1.0`, `Arbiter@1.0`) | Chorais (from authored IR/effective surfaces) | Stable authored string; resolved via registry (D-2) |
| 4 | `actor_type` | Capability role: persona / cluster / arbiter (ADR-0092 capability model) | Chorais | Stable enum |
| 5 | `query` | The delegation query — the cognitive task input | Chorais execution context | Stable input; becomes the renderer's `query` key source (§3.3) |
| 6 | `context` | Execution context values visible to the actor (incl. memory-resolved values per D-4) | Chorais (resolved) | Value-typed, hash-stable |
| 7 | `runtime_metadata` | Runtime-supplied metadata (execution posture, identifiers) | Chorais | Stable fields only for identity; lifecycle wall-clock fields excluded from identity (x8133 precedent, D-8) |
| 8 | `governance_metadata` | Read-only governance envelope derived from RGE (D-5) | Chorais governance | Snapshot-hashable; posture cannot be widened in-bound |
| 9 | `memory_references` | Declared memory references | Chorais (authored) | References resolved to values pre-delegation (D-4) |
| 10 | `execution_parameters` | Bounded execution parameters: io schema, io multiplicity, metadata rules, hooks/signals declarations, timeouts, model bindings | Chorais (authored + runtime) | Parameter set hashable; cognition consumes, never rewrites |

### 3.2 Reuse vs new contract definitions

| Existing artefact | Reusable? | Role in the request contract |
|---|---|---|
| `ExecutionContext` (runtime execution context) | **Yes** | Source for `execution_id`, `stage_id`, `context`, `runtime_metadata` |
| `ValueIR`-typed context values (`persona_executor.py:724-731`) | **Yes** | Value typing for `context` entries |
| Registry resolution path (`cognition/registry/resolve.py:277-286` → `chord_adapter.py:40-76`) | **Yes** | `actor_reference` → materialised actor (D-2) |
| Authored io_schema / io_multiplicity / metadata rules | **Yes** | Carried inside `execution_parameters` |
| Persona io/metadata contract fields | **Yes** | Same carriage |
| `ToolInvocationRequest` / `ToolInvocationResult` + Protocol pattern (`chorais/chorais/runtime/__init__.py:45-58,232-240,350-356`) | **Yes (pattern)** | The established boundary-contract pattern the delegation contracts extend (D-3) |
| Runtime `ExecutionEnvelope` | **No** | Scena-shaped runtime surface — reuse prohibited (ADR-0092 envelope decision; C-2 class) |
| Any of the five envelope families as delegation carrier | **No** | ADR-0092: a distinct delegation contract family is required |
| **New (required)** | — | The delegation request/response carriers themselves — two contract definitions at the boundary (NOT IR; see §3.4) |

### 3.3 Structural repair carried by the request contract

The renderer reads a `query` key that the prompt builder never emits, so the
USER section is always empty
(`cognition/provider/render.py:7-32`; `:9`; `:29-30`). Under D-1, the delegation
`query` field becomes the source of the renderer's `query` key at the
delegation entry — the empty-USER-section defect is repaired **structurally**
by the boundary rather than patched inside the engine. Recorded here; the fix
lands in implementation mode.

### 3.4 Contract placement & import direction (D-3)

**Recommendation:** the delegation contracts live in **one cognition-owned
module** (working name `cognition/delegation/contracts.py`) and the Chorais
runtime imports **that module only** — the single sanctioned production
Chorais→cognition import.

- **Import-direction evidence:** today there are **zero** `from chorais` /
  `import chorais` occurrences anywhere under `cognition/**` (verified this
  session by grep). Cognition has no dependency on the Chorais runtime. D-3
  preserves that direction: contracts are defined next to their primary
  producer (cognition), consumed by Chorais.
- **Precedent:** `ToolInvocationRequest` / `ToolInvocationResult` + Protocol
  declarations (`chorais/chorais/runtime/__init__.py:45-58`) are the existing
  boundary-contract pattern in this codebase; the delegation contracts are the
  same pattern applied at the cognition boundary. **Extension, not creation**
  (M-S10).
- **Not IR:** these are boundary contracts (request/response semantics at an
  authority seam), not IR types. C-Q1/AF-6 prohibit `CognitionIR`-class IR
  families; M-S10 requires the ownership/attachment/capability triple-gap proof
  before any new structure — the gap here is a *boundary* gap, satisfied by a
  boundary contract, not by an IR family.
- **Packaging note (recorded, implementation-mode item):** packaging currently
  omits cognition packages from discovery (MP-5 finding); implementing D-3
  requires the packaging fix. Recorded; no design impact.

> **RULING (D-3, 2026-09-29): APPROVED** — `cognition/delegation/contracts.py`,
> with one caveat: this is a **boundary-owned contract family**. Although
> physically resident in Cognition, it is conceptually a **Boundary Contract**,
> not a Cognition internal type. This distinction should be documented when
> implementation mode begins (carried into the Implementation Readiness
> Package).

#### DECOR — D-3

- **Decisions:** cognition-owned contract module; single sanctioned
  Chorais→cognition import; contracts are boundary contracts (not IR).
- **Evidence:** zero cognition→chorais imports (grep, this session);
  `ToolInvocationRequest`/`Result` pattern (`runtime/__init__.py:45-58`);
  ADR-0092 §4/§5 semantics; C-Q1/AF-6; M-S10.
- **Consequences:** + import direction stays one-way; + one canonical contract
  definition (no mirror drift — the drift class Batch M eliminates); − Chorais
  gains a build-time dependency on a cognition module (the alternative —
  Chorais-owned contracts imported by cognition — would invert the import
  direction cognition has never had, and make cognition depend on the runtime
  it must not depend on).
- **Options:** (i) cognition-owned contracts, Chorais imports (recommended);
  (ii) Chorais-owned contracts, cognition imports — rejected: inverts the
  existing dependency direction; (iii) duplicated contract definitions on both
  sides — rejected: mirror drift.
- **Risks:** contract evolution discipline (versioning of the boundary contract
  — carried into §13 handoff notes); accidental deep imports from Chorais into
  cognition internals — guarded by the single-module rule.

### 3.5 Authored-semantics carriage (D-2)

**Recommendation:** authored semantics travel by **actor-reference registry
resolution** (the existing path: `cognition/registry/resolve.py:277-286` →
`cognition/registry/chord_adapter.py:40-76`), not by materialising authored
payloads inline in the request.

- The request carries the *reference* and bounded execution parameters;
  materialisation remains a cognition-internal responsibility using its
  existing adapter path.
- Known adapter hardcoding (weights hardcoded `chord_adapter.py:49,:125,:142`;
  hooks `:54-57`) and the MP-6 hydration drop
  (`chorais/chorais/runtime/hydration.py:900-958,:929-941`) are **deficiencies
  enabled by the boundary** (§12), repaired in implementation mode — the
  boundary gives authored semantics a defined carriage path, which is the
  precondition for repairing them (ADR-0092 deficiency register).
- Alternative surfaced and rejected: inline authored-payload carriage in the
  request — would drag materialised semantics across the boundary, duplicate the
  adapter's role, and freeze materialisation into the contract.

> **RULING (D-2, 2026-09-29): APPROVED — registry-resolved actor references.**
> Do not embed actor definitions into delegation payloads. The contract carries
> the **actor reference**, not the fully expanded actor definition. This
> preserves authority, versioning, and ownership and avoids payload drift.

#### DECOR — D-2

- **Decisions:** reference-based carriage; materialisation stays in cognition.
- **Evidence:** existing resolution path (`resolve.py:277-286`,
  `chord_adapter.py:40-76`); adapter hardcoding findings; MP-6 finding.
- **Consequences:** + no authored-semantics duplication across the boundary; +
  adapter fixes remain engine-internal; − until the adapter is repaired,
  inert authored semantics persist (known, recorded, §12).
- **Options:** (i) registry resolution (recommended); (ii) inline payload —
  rejected above; (iii) hybrid (reference + override payload) — deferred; not
  required by current evidence.
- **Risks:** contract under-specification (parameters that cognition needs but
  the reference cannot express) — mitigated by `execution_parameters` field and
  implementation-mode validation.

---

## 4. Workstream C — Response Contract Design

### 4.1 Field model

Semantics only (ADR-0092 §5 groups, plus the directive-added replay metadata).

| # | Field | Producer / owner | Lifecycle | Persistence expectation |
|---|---|---|---|---|
| 1 | `execution_id` (echo) | Cognition (echo of request) | Round-trip identity; never rewritten | Not persisted (identity already runtime-owned) |
| 2 | `actor_reference` (echo) | Cognition (echo) | Confirms which actor produced the result | Attached to audit record |
| 3 | `outputs` | Cognition (cognitive execution result) | Cognition-owned until return; Chorais-owned after receipt | Persisted by Chorais into the execution namespace; scena-sealed per X.8.1.N |
| 4 | `traces` | Cognition trace engine (hash-chained: `cognition/trace/engine.py:74-108`) | Referenced, not duplicated | Chorais persists trace *references*; chain integrity remains cognition-side |
| 5 | `governance_outcomes` | Cognition governance evaluation (`cognition/engine/runtime.py:36-96` — `governance.evaluate_final_output(...)`; metadata stamp `evaluated: True`) | Advisory-to-runtime data, never enforcement | Always audited by Chorais (D-5) |
| 6 | `adjudication_outcomes` | Cognition (cognitive arbitration — capability model, §7) | Actor-level adjudication result + escalation declaration | Persisted; escalation propagates per D-9 |
| 7 | `memory_outputs` | Cognition (declarations only) | Declarations for Chorais to persist | Chorais persists via Memory authority, run_id-scoped precedent (`scena_executor.py:823-885`); cognition writes nothing itself (today's engine writes nothing: `cognition/memory/manager.py:119-147`) |
| 8 | `replay_metadata` | Cognition, under Chorais-defined identity rules (D-7/D-8) | Per-delegation identity: stable hashes + delegation counter | Persisted as bounded assets referenced by the scena seal (`chorais/chorais/scena/execution_envelope.py:127-137`) |

### 4.2 Sealing interplay

Delegation response artefacts are **bounded assets** referenced by the scena
execution seal (X.8.1.N, `execution_envelope.py:127-137`;
`ScenaExecutionEnvelope` at `:813-817`). The scena seal remains the runtime's
closure mechanism; delegation artefacts join the sealed asset set rather than
becoming a new sealing authority. No EE-1.0 involvement; no envelope-family
modifications (M-S8).

### 4.3 Determinism-critical rule

Response fields are **echoed or produced** — never *re-derived* by Cognition
from its own wall-clock state. Identity-relevant response content is limited to
stable fields (§11). This is the response-side half of D-8 and the M-S9-compliant
way to keep the boundary replay-safe.

#### DECOR — Response contract (WS C)

- **Decisions:** eight-field response model; cognition produces and echoes;
  Chorais persists and audits; replay metadata is a first-class response field.
- **Evidence:** facade result surface (`cognition/engine/runtime.py:36-96`);
  typed `CognitionExecutionResult` (`cognition/engine/contracts.py:167-177`;
  stub duplicate `cognition/engine/__init__.py:92-97,:455-513` — consolidation
  is an implementation-mode item, not a design choice); trace hash-chaining
  (`trace/engine.py:74-108`); memory writes nothing today
  (`memory/manager.py:119-147`); seal mechanics (`execution_envelope.py:127-137`).
- **Consequences:** + clear ownership handoff at return; + replay-safe by
  construction; − response contract is wider than today's result type
  (implementation-mode mapping work); − memory_outputs require new
  declaration semantics in the engine (enabled-by-boundary deficiency, §12).
- **Options:** (i) full eight-field model (recommended); (ii) minimal
  outputs-only response — rejected: loses governance/adjudication/replay
  semantics ADR-0092 already ratified; (iii) response = today's
  `CognitionExecutionResult` re-exported — rejected: incomplete for replay and
  adjudication.
- **Risks:** field drift between request/response identity rules (guarded by
  D-8 counter and stable-field rule); audit volume (bounded by reference-based
  traces).

---

## 5. Workstream D — NATOS Role Analysis (Q-M4-1)

### 5.1 Directive question

> **Q-M4-1 — What is NATOS?**
> Option A — Boundary envelope only
> Option B — Transport representation
> Option C — Inter-authority lingua franca

No predetermined outcome (Ruling 4). This is the **primary ruling request**.

### 5.2 Evidence base

- **Self-description:** "Consistent schema across CLI, Web, WebSocket, Persona,
  Scena, IR, Registry" (`chorais/chorais/natos/__init__.py:13`); "unified
  deterministic I/O notation system" (`AUDIT-REPORT.md:12`).
- **No transport code exists in `natos/`** — NATOS is schema/notation, not wire
  machinery.
- **Live surfaces bypass it:** `chorais run` emits plain dicts
  (`chorais/chorais/cli/main.py:1045-1054`; replay path
  `chorais/chorais/cli/runtime_cli.py:901-936, :912-936`);
  `CLIOutputWrapper` has zero live callers (`chorais/chorais/cli/cli_output_wrapper.py`).
- **Batch F** ("NatosEnvelope Specification & Implementation", 2026-09-08) built
  schema, converters, wrapper, versioning, abyss support; **handler wiring never
  landed** (D-14 "All new cognition commands → specific envelope types",
  `conversation_history/HITL-3-BATCH-F-SESSION-LOG.md:69`; D-16 wrapper
  `:79-116`; per-CLI defaults Chorais=text / Cognition=json `:99`).
  H.3.4 deferred language-layer wrapping
  (`conversation_history/HITL-3-H.3.4-CLI-HANDOFF.md:139-144`).
- **Only two raw `NatosEnvelope` constructions exist:** `sdk/hydration.py:76-88`,
  `sdk/versioning.py:37-46,:69-73`; `NatosEnvelopeV2` is imported only by dead
  `chorais/chorais/cli/cognition_commands.py:18-20`.
- **Cognition produces and consumes zero NATOS today** (full analysis:
  `docs/design/cognition/m3-execution-boundary-map.md` Part II, E1–E7).
- Cognition's pseudo-envelope is a plain dict with a "Wrap in NatosEnvelope"
  docstring (`cognition/execution_integration.py:247-275`, docstring at `:248`,
  `cognition_version: "8b9"` at `:266`) — an unwired NATOS intention at exactly
  the boundary this design defines.

### 5.3 Option evaluation matrix

| Criterion | Option A — boundary envelope only | Option B — transport representation | Option C — inter-authority lingua franca |
|---|---|---|---|
| Batch F alignment | Partial: justifies the built schema but narrows it to envelopes | Weak: Batch F's schema work exceeds transport framing | **Strong:** schema-unification reading matches Batch F's converters/versioning scope |
| ADR-0092 alignment | Adequate (delegation envelope = A's scope) | Adequate but shallow | **Strong:** delegation request/response as authority-boundary contracts is exactly a lingua-franca use |
| ECOS implications | Neutral | Negative: a transport-only NATOS has little cross-language value (C-Q5) | **Positive:** stable boundary schema is the ECOS surface |
| Authority scaling (Memory, Tools, Governance, future ECOS boundaries) | Each new boundary needs its own bespoke envelope decision | Same, plus transport coupling | **Scales:** one notation for all authority boundaries; per-boundary kinds |
| Complexity | **Lowest** | Moderate | Moderate: one notation at boundaries, internals unchanged |
| Replay implications | Envelope = persistable artefact (fine) | Transport adds no replay value | **Good:** schema-stable artefacts; determinism by notation |
| Determinism implications | Neutral | Neutral | **Good:** notation-level canonical form (NATOS is explicitly "deterministic I/O notation") |

### 5.4 Ruled position (D-6 / Q-M4-1): **Option C — at boundary granularity**
(APPROVED 2026-09-29)

NATOS is recommended to be adopted as the **lingua franca of authority
boundaries — not of internals**:

- **Where NATOS begins:** at the delegation seam. The delegation request is
  materialised into its NATOS representation at the moment Chorais delegates.
- **Where NATOS ends:** at cognition's boundary handler. The handler
  de-materialises the request into the engine's internal call; cognition
  internals remain NATOS-free.
- **Cognition becomes NATOS-aware at the boundary handler only** — one module
  touchpoint, not engine-wide adoption.
- **No parallel translation representation:** the NATOS boundary schema *is*
  the contract's representation (per D-3's single-definition rule). A separate
  internal contract mirrored into NATOS would be exactly the two-representations
  drift class Batch M exists to eliminate.
- **Native participation cost vs bridge-translation cost:** native participation
  reuses Batch F's built schema/converters/versioning and adds new envelope
  kinds for delegation; cost = a natos dependency in-repo for the cognition
  boundary handler (precedent: `cognition_commands.py` already imports natos v2,
  `:18-20`). Bridge translation cost = maintaining a second representation of
  the same contract plus a translation layer plus drift risk — strictly worse
  under M-S9/M-S8 discipline.
- **Future authorities:** the same boundary-granularity pattern extends to
  Memory, Tools, Governance, and ECOS boundaries without re-litigating NATOS per
  boundary.

**Fallback (if the tech lead prefers minimal commitment):** Option A —
delegation contracts remain plain boundary contracts with NATOS supplying only
an envelope at persistence/observability surfaces. Option A is viable; it
forfeits the scaling and ECOS benefits. **Option B is rejected:** transport-only
framing undersells NATOS's schema-unification role (its own self-description is
schema consistency, not transport) and offers no ECOS value (C-Q5).

> **RULING (Q-M4-1, 2026-09-29): APPROVED — Option C.** NATOS is the
> inter-authority lingua franca at boundary granularity, with an important
> clarification:
>
> - NATOS is **NOT** the mandatory internal representation of every authority.
> - NATOS **IS** the canonical representation at authority boundaries.
>
> Therefore:
>
> - Chord ↕ NATOS ↕ Chorais
> - Chorais ↕ NATOS ↕ Cognition
> - Chorais ↕ NATOS ↕ Memory
> - Chorais ↕ NATOS ↕ Tools
> - Chorais ↕ NATOS ↕ Governance
>
> while Cognition internals may remain native. This avoids "NATOS everywhere"
> while eliminating "one custom representation per authority" — which becomes
> increasingly problematic in an ECOS-scale future.
>
> **Specifically approved:** NATOS begins at delegation materialisation; NATOS
> ends at cognition boundary handling. Boundary = NATOS; internal execution =
> native. This gives a single representation, single schema, single contract
> family, single replay story, and single persistence story — without forcing
> Cognition to become NATOS internally.

#### DECOR — D-6 / Q-M4-1

- **Decisions:** recommend Option C at boundary granularity; NATOS begins at
  delegation materialisation, ends at the cognition boundary handler; no
  parallel representation; native over bridge.
- **Evidence:** §5.2 (all anchors); pseudo-envelope docstring showing the
  unwired NATOS intention at this exact boundary
  (`execution_integration.py:248`).
- **Consequences:** + one notation for all authority boundaries (scales to
  Memory/Tools/Governance/ECOS); + reuses Batch F artefacts rather than
  discarding them; + cognition stays NATOS-free internally; − cognition gains a
  dependency on the in-repo natos package at one touchpoint; − NATOS wiring
  debt (Batch F never landed handlers) becomes M.4 implementation work.
- **Options:** A / B / C as evaluated; recommendation C; A is the sanctioned
  fallback; B rejected.
- **Risks:** NATOS scope creep into cognition internals (guarded: handler-only
  touchpoint); new envelope-kind proliferation (guarded: kinds defined per
  boundary contract, not per command); Batch F handler wiring debt
  under-estimated — flagged for implementation-mode planning.

---

## 6. Workstream E — Envelope Family Analysis

### 6.1 Five-family register

| Family | Location (evidence) | Lifecycle | Ownership | Boundary | Interaction with delegation design |
|---|---|---|---|---|---|
| Runtime `ExecutionEnvelope` | `chorais/chorais/runtime/envelope.py` (determinism hashes `:80-201,:304-314,:385-389,:484-488`) | Created per runtime execution; hashed; sealed | Chorais runtime | Runtime execution record | **Not** the delegation carrier (ADR-0092 prohibition; C-2 class); supplies determinism precedent (D-8) |
| `ScenaExecutionEnvelope` | `chorais/chorais/scena/execution_envelope.py:813-817` (seal X.8.1.N `:127-137`) | Scena-scoped; seals bounded assets | Chorais (scena layer) | Workflow closure | References delegation artefacts (§4.2); unchanged |
| EE-1.0 `ExecutionEnvelope` | EE-1.0 surface (name collision recorded in ADR-0092) | Spec-level envelope family | Unassigned (collision unresolved) | Spec | **Untouched** (M-S8); rename deferred; no interaction in this design |
| NATOS Envelope | `chorais/chorais/natos/` (schema/converters/versioning; Batch F artefacts) | Schema/notation layer; handler wiring never landed | NATOS schema authority | Notation | Becomes the delegation contract's boundary representation **if Q-M4-1 → Option C** (§5) |
| Cognition pseudo-envelope | `cognition/execution_integration.py:247-275` (plain dict) | Ad-hoc dict; unwired | Cognition (accidental) | None | **Retired at implementation-mode switch (D-10)** — replaced by the response contract |

### 6.2 ADR-0092 envelope decisions — confirmed

1. The **Chorais ↔ Cognition boundary owns the delegation contracts** —
   confirmed; no existing family is repurposed as the delegation carrier.
2. A **distinct delegation contract family is required** — confirmed; the
   request/response contracts of §3/§4 are that family (boundary contracts, not
   IR).
3. All five existing families keep their scopes — confirmed; §6.1 records zero
   scope changes.
4. EE-1.0 collision recorded, renaming deferred — confirmed; M-S8 honoured.

### 6.3 Remaining unresolved questions

- The delegation contract family's **materialised shape** resolves only with
  Q-M4-1 (Option C ⇒ NATOS kinds; Option A ⇒ plain boundary contracts + NATOS
  envelope at persistence only).
- Pseudo-envelope disposition (D-10) — retirement timing is tied to the
  implementation-mode switch.
- EE-1.0 rename remains deferred indefinitely under M-S8 (ownership proof not
  yet produced; not an M.4 item).

### 6.4 Directive compliance

No renaming performed; no EE-1.0 modifications; M-S8 active throughout.

> **RULING (D-10, 2026-09-29): APPROVED — retire the pseudo-envelope when the
> delegation seam becomes real.** ADR-0092 already effectively obsoleted it.
> Implementation should **replace** it rather than preserve it.

---

## 7. Workstream F — Arbitration Path

### 7.1 The ratified split (ADR-0092, restated as design constraints)

- **Arbitration is a capability. Arbiters are cognitive actors.
  `Arbiter@1.0` is one implementation. Arbitration is not the runtime.**
- **Runtime arbitration** = execution selection → **Chorais-owned**. The
  CIET-2.10.3 arbiter-free first-success default is unaffected
  (`cluster_executor.py:233-244` — `_arbitrate` returns the first non-empty
  persona output).
- **Cognitive arbitration** = adjudication and judgement → **Cognition-owned**,
  expressed through delegated arbiter actors.

### 7.2 Delegation and return points

| Step | Location | Owner |
|---|---|---|
| Adjudication required (authored or escalation) | Cluster/assembly execution point | Chorais |
| Arbiter actor delegated | Delegation seam (D-1) with `actor_type = arbiter` | Chorais → Cognition |
| Arbiter materialised + executed | Registry resolution + engine (`resolve.py:277-286`; facade `runtime.py:36-96`) | Cognition |
| Adjudication outcome returned | Response contract field 6 (§4.1) | Cognition → Chorais |
| Escalation declared | Response `adjudication_outcomes` | Cognition |
| Escalation propagated | Runtime precedence `ESCALATE` (D-9) | Chorais |
| Selection/flow continue | Loop states, executor control | Chorais |

Authored capability evidence: `arbiter.chord` authority dial
(`standard_library/clusters/arbiter/1.0.0/arbiter.chord:82-95,:149-152,:154-175,:207-255`);
Mediator shares adjudication output
(`standard_library/clusters/mediator/1.0.0/mediator.chord:241`);
`can_escalate_to_arbiter` solely on safety_officer
(`standard_library/personas/core/safety_officer/1.0.0/safety_officer.chord:92-98,:159-163`);
grammar is capability-generic
(`chord/grammar/Chord.g4:1163-1172`; `chord/parser/ast.py:1830-1852`);
blueprint consensus-default/arbiter-policy-triggered
(`docs/design/chorais/persona-cognition-engine.md:195-212,:436-439,:536-537`).

### 7.3 Escalation propagation (D-9) — options

| Option | Mechanism | Assessment |
|---|---|---|
| (i) Audit-only | Escalation recorded in audit trail; no runtime state change | **Minimum viable floor** — preserves M-S9 (no silent loss: the escalation is visible) |
| (ii) Precedence mapping (recommended target) | Cognitive escalation maps to runtime `ESCALATE` state in the precedence engine (`chorais/chorais/execution/precedence_engine.py:25-32`) | Makes authored escalation semantically real in workflow terms; the evaluator pipeline already carries a precedence stage (`execution/evaluators/pipeline.py:32-40`) |
| (iii) Veto / governance-halt | Escalation halts or fails execution | Rejected for M.4: no evidence authored escalation intends hard failure; excessive for a capability model |

**Recommendation:** design for (ii) with (i) as the guaranteed floor — the
response carries the escalation declaration either way; the mapping to
`ESCALATE` is the target behaviour, implemented in implementation mode. Under
M-S9, audit-only without an eventual mapping would leave authored escalation
semantically weaker than authored intent — hence (ii) is the target, not (i).

> **RULING (D-9, 2026-09-29): APPROVED — audit-first, with mapping to runtime
> escalation.** Consistent with Runtime Arbitration versus Cognitive Arbitration
> as defined in ADR-0092.

#### DECOR — D-9

- **Decisions:** runtime selection stays Chorais; cognitive adjudication owned
  by Cognition; escalation floors at audit-only, targets precedence `ESCALATE`.
- **Evidence:** §7.2 anchors; first-success default (`cluster_executor.py:233-244`);
  precedence states (`precedence_engine.py:25-32`); evaluator pipeline
  (`pipeline.py:32-40`); ADR-0092 arbitration decision.
- **Consequences:** + authored escalation becomes transportable and visible; +
  runtime default behaviour unchanged (CIET-2.10.3); − escalation semantics
  dormant until implementation mode wires (ii).
- **Options:** (i)/(ii)/(iii) as above.
- **Risks:** escalation loops (arbiter delegating adjudication recursively) —
  guarded by Chorais-side delegation depth control (implementation-mode item,
  noted in §13).

---

## 8. Governance Transport (D-5)

### 8.1 Request side — read-only governance envelope

- Chorais derives a **read-only governance envelope** from the runtime
  governance evaluation (RGE: `chorais/chorais/runtime/admissibility.py:43-157`;
  audit record with `execution_id` at `:290-300`) and places it in
  `governance_metadata`.
- Cognition consumes it as **advisory input to cognitive governance**. It may
  not widen posture: governance posture is Chorais-owned, and a cognition-side
  widening would be silent semantic escalation — prohibited by M-S9 (the
  mirror-image of the prohibited degradation).
- Enforcement never moves: the runtime evaluator pipeline
  (governance → security → precedence → federation → compatibility →
  REPLAY_SEALING, `chorais/chorais/execution/evaluators/pipeline.py:32-40,
  :54-60`) remains the sole enforcement authority.

### 8.2 Response side — outcomes always audited

- Cognition's internal governance evaluation result
  (`cognition/engine/runtime.py:36-96` — `governance.evaluate_final_output`,
  metadata stamp `evaluated: True`) crosses the boundary as **data, not
  enforcement**, and is always audited by Chorais.
- Cognition's internal governance (arbiter enforcement-only today:
  `cognition/governance/arbiter.py:18-129`, `evaluate_persona_output` never
  called at `:28-51`) remains internal; its activation is a deficiency item
  (§12), not a boundary-design change.

### 8.3 Options surfaced

| Option | Assessment |
|---|---|
| (i) Read-only envelope in request + audited outcomes in response (**recommended**) | Preserves single enforcement authority; M-S9 compliant both directions |
| (ii) Two-way governance negotiation | Rejected: creates a second enforcement authority — collapses Governance authority into Cognition |
| (iii) No governance carriage | Rejected: cognitive execution would be governance-blind; authored governance semantics degrade silently (M-S9 violation) |

> **RULING (D-5, 2026-09-29): APPROVED — read-only governance envelope.**
> Specifically: Cognition may **narrow**. Cognition may **annotate**. Cognition
> may **recommend**. Cognition may **NOT widen**. Governance authority
> ownership is preserved.

---

## 9. Memory Transport (D-4)

### 9.1 Recommendation: values-in-context

- Chorais resolves `memory_references` **before** delegation and passes the
  resolved values inside `context` (§3.1 field 6).
- **Cognition never touches the memory store** — no read, no write.
- Response `memory_outputs` are **declarations**; Chorais persists them via the
  Memory authority, using the run_id-scoped scena memory-operation precedent
  (`chorais/chorais/runtime/scena_executor.py:823-885`).
- Today's reality is consistent with this design: the cognition engine writes
  nothing to memory (`cognition/memory/manager.py:119-147`) — D-4 formalises
  the existing ownership rather than inventing one (M-S10).

### 9.2 Options surfaced

| Option | Assessment |
|---|---|
| (i) Values-in-context (**recommended for M.4**) | Ownership-clean; replay/determinism-simple (values are hashable inputs); no new authority surface |
| (ii) Cognition memory read-port (scoped read authority) | Evolution path — legitimate future enhancement, but requires a new authority grant; premature without an ownership-gap proof under M-S10 |
| (iii) Direct cognition memory access | Rejected: splits Memory authority; breaks replay lineage (cognition mutating state outside Chorais persistence); determinism hazard |

> **RULING (D-4, 2026-09-29): APPROVED — values-in-context.** Stores remain
> Chorais-owned. Cognition may **read** (from the values it was given),
> **reason**, and **suggest writes** (declarations) — but should never become
> the **memory persistence authority**. ADR-0092 ownership is preserved.

---

## 10. Replay Treatment (D-7)

- **Per-delegation response artefacts** (outputs, traces references,
  adjudication outcomes, replay metadata) are persisted by Chorais as **bounded
  assets referenced by the scena seal** (X.8.1.N,
  `chorais/chorais/scena/execution_envelope.py:127-137`).
- **Replay never re-delegates.** Deterministic replay reconstructs cognition
  results from the recorded artefacts — the `hydrate_replay` lineage-reuse
  precedent (`chorais/chorais/cli/runtime_cli.py:912-936` replay path;
  hydration lineage discipline `chorais/chorais/runtime/hydration.py:900-958`).
- Delegation identity (D-8) makes each delegation a replay-stable unit: identical
  logical inputs ⇒ identical delegation identity ⇒ artefact lookup succeeds.
- **C-Q6 note:** round-trip contract authority remains withheld; this section is
  a design note for replay behaviour, not contract enforcement.

> **RULING (D-7, 2026-09-29): APPROVED — replay does not re-delegate.** This is
> crucial: replay replays the **recorded cognitive result**, not fresh
> cognition. Otherwise replay ceases to be replay.

---

## 11. Determinism Treatment (D-8)

Recorded as **confirm-by-precedent** — every element has a ratified in-repo
precedent from Batch M:

| Element | Mechanism | Precedent |
|---|---|---|
| Stable-field identity hashing | Identity hashes computed over stable fields only; wall-clock lifecycle metadata excluded **from hashing** while remaining present operationally (timestamps, diagnostics, governance metadata preserved — only hash representation normalised) | x8133 root-cause fix, `_stable_meta` normalisation (session log §14/§15; Q-M2.1-4 Option 1, APPROVED 2026-09-28) |
| Delegation counter | Per-execution monotonic delegation ordinal in the identity chain, analog to `tool_invocation_counter` (`chorais/chorais/runtime/determinism_contract.py:181-186,:222-229`) | Existing determinism contract |
| Fresh-hub regression guard | Two fresh hubs, same logical inputs ⇒ identical identity hashes; extended to delegation identity | Q-M2.1-4 regression guard (APPROVED) |
| Envelope hash discipline | Determinism hashes + deterministic hydration precedent (`chorais/chorais/runtime/envelope.py:80-201,:304-314,:385-389,:484-488`) | Existing runtime envelope |

**M-S9 compliance:** normalising hash representation does not remove any
metadata — it removes non-deterministic *influence* on identity, the exact
defect class x8133 established. No semantic field changes.

> **RULING (D-8, 2026-09-29): PROVISIONALLY APPROVED.** The direction is agreed
> (stable identity; delegation counters; fresh-execution guard), but
> implementation mode must present the **concrete identity lifecycle** before
> final ratification. Status: **APPROVED IN DESIGN — FINAL RATIFICATION during
> implementation review.** The concrete identity lifecycle is presented in the
> Implementation Readiness Package
> (`docs/design/cognition/delegation-implementation-readiness.md`, §9).

---

## 12. Workstream G — Deficiency Mapping (map only — do not fix)

ADR-0092's seven-deficiency register mapped onto the proposed boundary.
Classification per directive: **solved by boundary / enabled by boundary /
unrelated to boundary**.

| # | Deficiency | Evidence | Classification | Notes |
|---|---|---|---|---|
| 1 | Fabricated orchestration outputs (Stage 5 fabricates confidence 0.5 / dissent False / score None — no LLM) | `cognition/engine/orchestrator.py:200-204,:230-237` | **Enabled by boundary** | Real delegation gives Stage-5-class stages a legitimate producer path; actual repair is follow-on engine work |
| 2 | Absent provider execution in engine (call sites only CLI + simulation) | `cognition/cli/main.py:141`; `cognition/simulation/persona_scoring.py:43` | **Enabled by boundary** | The boundary defines the entry through which provider execution can be wired for engine runs |
| 3 | Inert consensus | Consensus substrate present, unused in live paths | **Enabled by boundary** | Response carries consensus outcomes once consensus executes; activation is follow-on |
| 4 | Inert arbitration (`evaluate_persona_output` never called) | `cognition/governance/arbiter.py:28-51` | **Enabled by boundary** | §7 gives arbitration its delegation/return path; activation is follow-on |
| 5 | Unwired tools (zero production construction sites) | `chorais/chorais/runtime/__init__.py:45-58,232-240,350-356`; `intrinsic_tools.py:69-79`; `mcp/client.py:12-16`; `mcp/provider.py:31-35` | **Unrelated to boundary** | Tools are a separate authority with their own boundary pattern (the precedent D-3 extends); wiring is Tools-authority work |
| 6 | Inert authored semantics (weights/hooks hardcoded; metadata bridge) | `cognition/registry/chord_adapter.py:49,:54-57,:125,:142`; MP-6 | **Enabled by boundary** | D-2 gives authored semantics a defined carriage path; adapter repair is implementation-mode work enabled by the boundary |
| 7 | Hydration loss (authored persona cognition dropped MP-6) | `chorais/chorais/runtime/hydration.py:900-958,:929-941` | **Unrelated to boundary** | Occurs pre-boundary in the hydration layer; recorded concern; separate repair |

Additionally recorded (not in the 7-item register): the renderer `query`-key
gap is **solved by design** — the delegation `query` field becomes the
renderer's source (§3.3); fix lands in implementation mode.

No deficiency is fixed by this document. The boundary's role is the
precondition ADR-0092 already stated: resolving the enabled deficiencies
*requires the delegation boundary to exist first*.

---

## 13. Implementation-Mode Handoff Notes

### 13.1 What the implementation-mode directive must specify (per the M.4.0 directive)

scope · mutation authority · success criteria · rollback criteria · validation
requirements.

The consolidated handoff artefact is the **Implementation Readiness Package** —
`docs/design/cognition/delegation-implementation-readiness.md` (M.4.1) —
containing the final ruled architecture, contract family, NATOS position, seam
placement, mutation plan, validation plan, rollback plan, and the concrete D-8
identity lifecycle presented for final ratification.

### 13.2 Expected implementation surfaces (design-level pointers; nothing mutated yet)

1. **New cognition module:** `cognition/delegation/` — request/response
   contracts (D-3), boundary handler (NATOS touchpoint per Q-M4-1 outcome).
2. **Chorais seam wiring:** persona/cluster executor delegation call-sites
   (`persona_executor.py:328-352` region; `cluster_executor.py:55-78` fan-out).
3. **NATOS kinds:** delegation request/response kinds registered (if Q-M4-1 →
   Option C), reusing Batch F schema/converters/versioning.
4. **Pseudo-envelope retirement** (D-10): `cognition/execution_integration.py`
   pseudo-dict path replaced by the response contract.
5. **Determinism guards (D-8):** delegation counter; fresh-hub-style regression
   guard for delegation identity.
6. **Packaging:** MP-5 packages-find fix so `cognition.delegation` is importable
   from the runtime side.
7. **Engine-internal consolidations enabled by the boundary** (implementation
   candidates, individually ruled later): real-vs-stub `CognitionExecutionResult`
   (`cognition/engine/contracts.py:167-177` vs `cognition/engine/__init__.py:92-97,:455-513`);
   adapter hardcoding repair (D-2); renderer query wiring (§3.3).

### 13.3 Explicit non-goals carried forward

No cognition-internals redesign; no provider redesign; no runtime redesign; no
orchestration deletion; no cognition deletion; no contract rewrites; no new IR
types; no canonicality reassignments; no EE-1.0 changes (M-S8); no round-trip
enforcement (C-Q6); no Batch O determinism programme (x8133 boundary stands).

### 13.4 Sequencing recommendation for the tech lead (informational)

Suggested implementation-mode order: (1) contracts module + packaging; (2)
seam wiring with response contract; (3) determinism guards; (4) NATOS kinds (if
ruled C); (5) pseudo-envelope retirement; (6) enabled-deficiency repairs as
individually ruled items. Ordering subject to the implementation-mode directive.

---

## 14. Reference Flow Walkthrough (design-level)

End-to-end walkthrough demonstrating the directive's required capability —
Chorais passes parameters, cognition receives and accesses them, runs the
cognition process, and returns output to the Chorais execution point.

```
Workflow execution (Chorais-owned)
────────────────────────────────────────────────────────────────────
 1. Scena/assembly/cluster execution reaches a stage requiring a
    cognitive actor (loop state PERSONA_GATED — runtime_loop_v2.py:20-28).
 2. Chorais selects the actor (authored reference; runtime selection
    ownership preserved — WS F).
 3. Chorais builds the Delegation Request (§3):
      execution_id, stage_id, actor_reference, actor_type,
      query, context, runtime_metadata, governance_metadata,
      memory_references (resolved to values — D-4), execution_parameters.
    [NATOS materialisation here if Q-M4-1 → Option C — §5]
 4. Chorais delegates at the seam (D-1).
        │
        ▼
Cognitive execution (Cognition-owned)
────────────────────────────────────────────────────────────────────
 5. Cognition's boundary handler receives the request
    (facade entry — cognition/engine/runtime.py:36-96).
    Parameters are accessible: query, context values, parameters,
    governance envelope (read-only — D-5). Cognition holds no Chorais
    internals (import direction preserved — D-3).
 6. Cognition resolves the actor by reference (D-2 — registry path,
    resolve.py:277-286 → chord_adapter.py:40-76).
 7. Cognition runs the cognition process: materialisation → prompt
    generation → (provider execution where wired) → consensus →
    adjudication where the actor requires it → governance evaluation.
    Orchestrator internals unchanged by this design.
        │
        ▼
Return & resume (Chorais-owned)
────────────────────────────────────────────────────────────────────
 8. Cognition emits the Delegation Response (§4): outputs, traces
    (references), governance_outcomes, adjudication_outcomes,
    memory_outputs (declarations), replay_metadata.
 9. Chorais resumes in the calling executor: validate → persist
    outputs/declarations (run_id-scoped precedent — scena_executor.py:823-885)
    → attach audit/trace references → escalation propagation per D-9
    → advance workflow state.
10. Response artefacts join the sealed asset set (X.8.1.N —
    execution_envelope.py:127-137). Replay reuses artefacts; it never
    re-delegates (D-7). Identity was stable throughout (D-8).
────────────────────────────────────────────────────────────────────
```

**Compliance check against the first principle:** steps 1–4 and 8–10 are
Chorais (orchestration, selection, persistence, flow); steps 5–7 are Cognition
(actor execution). No step collapses the distinction. Chorais performs no
cognition; Cognition owns no workflow execution.

---

## 15. Ruling Requests

**All requests were ruled 2026-09-29 — dispositions recorded in §17.** The
original request record is retained below (Ruling 3 decision-package model);
recommendations are in §1 (register) with full analysis per section.

| Priority | Request | Recommendation | Section |
|---|---|---|---|
| **Primary** | **Q-M4-1 — NATOS role** (named in the directive): Option A / B / C | **Option C** — inter-authority lingua franca at boundary granularity (Option A = sanctioned fallback; B rejected) | §5 |
| 1 | **D-1** — seam placement | Cognitive-actor execution entry | §2 |
| 2 | **D-3** — contract placement & import direction | Cognition-owned contracts; single sanctioned Chorais→cognition import; boundary contracts, not IR | §3.4 |
| 3 | **D-2** — authored-semantics carriage | Actor-reference registry resolution | §3.5 |
| 4 | **D-4** — memory transport | Values-in-context; cognition never touches the store | §9 |
| 5 | **D-5** — governance transport | Read-only envelope in; outcomes always audited out | §8 |
| 6 | **D-7** — replay treatment | Per-delegation artefacts; replay never re-delegates | §10 |
| 7 | **D-9** — escalation propagation | Audit-only floor; precedence `ESCALATE` target | §7.3 |
| 8 | **D-10** — pseudo-envelope | Retire at implementation-mode switch | §6.1 |
| — | **D-8** — determinism treatment | Confirm-by-precedent (x8133 + determinism-contract lineage); recorded | §11 |
| — | **Tension ruling** — "seam MUST exist by M.4 closure" vs Ruling 1 | Executor reconciliation reading recorded (§0.4); confirmation requested with the implementation-mode authorisation | §0.4 |

---

## 16. References

**Governing:** `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md`;
M.4.0 opening directive (session log §16.1); rulings 1–4 (§16.2).

**M.3 evidence set:** `docs/design/cognition/m3-hybrid-lineage-feasibility.md`;
`m3-execution-boundary-map.md`; `m3-arbitration-capability-analysis.md`;
`m3-cognitive-topology-report.md`; `m3-cognition-cli-alignment.md`;
`m3-superseding-decision-draft.md` (superseded by ADR-0092).

**M.2 findings:** `docs/design/ir/state-of-the-union.md`;
`docs/design/ir/canonicality-matrix.md`; `docs/design/ir/semantic-ownership-map.md`;
`docs/design/ir/round-trip-seams.md`; `docs/design/ir/round-trip-contract-draft.md`.

**Runtime anchors:** `chorais/chorais/runtime/runtime_loop_v2.py`;
`runtime/persona_executor.py`; `runtime/cluster_executor.py`;
`runtime/assembly_executor.py`; `runtime/scena_executor.py`;
`runtime/envelope.py`; `runtime/hydration.py`; `runtime/admissibility.py`;
`runtime/determinism_contract.py`; `runtime/__init__.py` (tool contracts);
`chorais/chorais/execution/engine.py`; `execution/sync_engine.py`;
`execution/precedence_engine.py`; `execution/evaluators/pipeline.py`;
`chorais/chorais/scena/execution_envelope.py`.

**Cognition anchors:** `cognition/engine/runtime.py`; `cognition/engine/contracts.py`;
`cognition/engine/__init__.py`; `cognition/engine/orchestrator.py`;
`cognition/registry/resolve.py`; `cognition/registry/chord_adapter.py`;
`cognition/prompt_builder/persona.py`; `cognition/provider/render.py`;
`cognition/trace/engine.py`; `cognition/memory/manager.py`;
`cognition/governance/arbiter.py`; `cognition/execution_integration.py`;
`cognition/cli/main.py`.

**NATOS/Batch F:** `chorais/chorais/natos/` (`__init__.py:13`);
`AUDIT-REPORT.md:12`; `chorais/chorais/cli/main.py:1045-1054`;
`cli/runtime_cli.py:901-936`; `cli/cli_output_wrapper.py`;
`cli/cognition_commands.py:18-20`; `sdk/hydration.py:76-88`;
`sdk/versioning.py:37-46,69-73`;
`conversation_history/HITL-3-BATCH-F-SESSION-LOG.md:69,79-116,99`;
`conversation_history/HITL-3-H.3.4-CLI-HANDOFF.md:139-144`.

**Arbitration:** `standard_library/clusters/arbiter/1.0.0/arbiter.chord`;
`standard_library/clusters/mediator/1.0.0/mediator.chord:241`;
`standard_library/personas/core/safety_officer/1.0.0/safety_officer.chord`;
`chord/grammar/Chord.g4:1163-1172`; `chord/parser/ast.py:1830-1852`;
`docs/design/chorais/persona-cognition-engine.md:195-212,436-439,536-537`;
CIET-2.10.3 (first-success runtime default).

---

## 17. Ruling Record — M.4.0 Decisions (tech lead, 2026-09-29)

Recorded substantially as issued (full record: session log §16.5).

- **Q-M4-1 — NATOS architectural role: APPROVED, Option C.** NATOS is the
  inter-authority lingua franca at boundary granularity. NATOS is NOT the
  mandatory internal representation of every authority; NATOS IS the canonical
  representation at authority boundaries. Boundary pairs: Chord ↕ NATOS ↕
  Chorais; Chorais ↕ NATOS ↕ Cognition; Chorais ↕ NATOS ↕ Memory; Chorais ↕
  NATOS ↕ Tools; Chorais ↕ NATOS ↕ Governance — while Cognition internals may
  remain native. Avoids "NATOS everywhere" while eliminating "one custom
  representation per authority" (an ECOS-scale problem). Specifically approved:
  NATOS begins at delegation materialisation; NATOS ends at cognition boundary
  handling. Boundary = NATOS; internal execution = native. Yields single
  representation, single schema, single contract family, single replay story,
  single persistence story — without forcing Cognition to become NATOS
  internally.
- **D-1 — Seam placement: APPROVED.** Persona-gated cognitive execution seam.
  Handoff at Actor Required → Actor Resolution → Delegation; not at cluster
  ownership and not at workflow ownership (those would shift authority into
  Cognition in ways ADR-0092 explicitly disallows). Chorais owns orchestration,
  stage progression, workflow state; Cognition owns actor execution.
- **D-2 — Authored semantics: APPROVED.** Registry-resolved actor references.
  Do not embed actor definitions into delegation payloads; the contract carries
  the actor reference, not the fully expanded actor definition. Preserves
  authority, versioning, ownership; avoids payload drift.
- **D-3 — Contract placement: APPROVED** — `cognition/delegation/contracts.py`,
  with one caveat: boundary-owned contract family. Although physically resident
  in Cognition, it is conceptually a Boundary Contract, not a Cognition internal
  type. This distinction should be documented when implementation mode begins.
- **D-4 — Memory transport: APPROVED.** Values-in-context; stores remain
  Chorais-owned. Cognition may read, reason, suggest writes — but should never
  become the memory persistence authority. ADR-0092 ownership preserved.
- **D-5 — Governance transport: APPROVED.** Read-only governance envelope, and
  specifically: Cognition may narrow; may annotate; may recommend; may NOT
  widen. Governance authority ownership preserved.
- **D-7 — Replay: APPROVED.** Replay does not re-delegate. Replay replays the
  recorded cognitive result, not fresh cognition — otherwise replay ceases to
  be replay.
- **D-8 — Determinism: PROVISIONALLY APPROVED.** Direction agreed (stable
  identity; delegation counters; fresh-execution guard), but implementation
  mode should present the concrete identity lifecycle before final
  ratification. APPROVED IN DESIGN; FINAL RATIFICATION during implementation
  review.
- **D-9 — Escalation: APPROVED.** Audit-first, with mapping to runtime
  escalation — consistent with Runtime Arbitration vs Cognitive Arbitration in
  ADR-0092.
- **D-10 — Pseudo-envelope: APPROVED.** Retire it when the delegation seam
  becomes real; ADR-0092 already effectively obsoleted it. Implementation
  should replace it rather than preserve it.
- **Recorded tension: RESOLVED.** The reconciliation is accepted: Ruling 1
  changed Batch M closure; it did not automatically change M.4 closure. Batch M
  no longer requires full cognition integration; M.4 may still require
  delegation implementation depending on the implementation directive. Those
  are different scopes.
- **Next (M.4.1 directive):** M.4 is NOT closed. M.4.1 Design Consolidation
  issued: fold the rulings into the design package and produce the
  **Implementation Readiness Package** containing the final ruled architecture,
  final ruled contract family, final ruled NATOS position, final ruled seam
  placement, mutation plan, validation plan, rollback plan — then wait for
  tech-lead review.

## 18. Ruling Record — M.4.2 Review Rulings (tech lead, 2026-09-29)

Recorded substantially as issued (full record: session log §16.9). These
rulings refine the implementation dispositions of the register (§1) without
re-opening any design decision.

- **R1 — NATOS taxonomy: APPROVED.** Stage 2 extends NATOS V1
  (`chorais/natos/natos_envelope.py`). Do not extend V2; no V3; no second
  delegation representation. V2 untouched unless explicitly required for
  compatibility. Embedded instruction: confirm V2's role is a versioning
  detection and verification capability, not a substantial uplift of V1 —
  **confirmed** in the M.4.3 authorisation package (§3, V2-role finding).
- **R2 — CEIT chain disposition: APPROVED.** The CEIT chain splits into
  discipline and authority: the deterministic discipline of CEIT-1.8/CEIT-1.9
  may be reused; provider execution authority shall NOT be reused —
  `cognition/invocation/provider_invoker.py` shall not become the
  provider-execution authority for ADR-0092 delegation. Preserve discipline;
  retire authority.
- **R3 — Provider dispatch authority: APPROVED.** Provider execution
  authority remains owned by Chorais runtime (`runtime/provider_runtime.py`,
  `provider/backend/interface.py`, `execution/provider/execution_runtime.py`).
  Delegation must not create a second provider-routing authority; the bridge
  consumes the existing runtime execution environment. (Mode A harness
  provider invocation remains harness tooling, not an authority conflict.)
- **R4 — Delegation policy: APPROVED.** `DelegationProfile`
  (`identity_governance.py`) is the authoritative delegation policy owner;
  the bridge consults it; no second delegation policy system; policy
  ownership and bridge mechanics remain separate concerns.
- **R5 — Registry resolution: APPROVED.** The dormant runtime-hub resolution
  path is accepted as the D-2 solution; owner `cognition/registry/resolve.py`;
  activate, not replace; no parallel resolution path.
- **R6 — CLI ownership: SUPERSEDES PRIOR RETIREMENT RECOMMENDATION.**
  `chorais/cli/cognition_commands.py` and `cognition_integration.py` shall
  NOT be retired now — implementation proven stale, ownership direction not
  proven wrong; command-surface concept retained.
- **R7 — Cognition CLI strategy: APPROVED.** Mode A Developer Harness
  (`cognition/cli/main.py` — clean-room: envelope → provider → runtime → raw
  output; no scena/assembly/memory/abyss/workflow dependency) and Mode B
  Chorais Cognition Mode (`chorais/cli` — memory/abyss/governance/runtime-
  registry access, context assembly, delegation boundary execution; thin
  runtime-backed cognition command, not a workflow runner). Mode B uplift
  instruction issued for the two CLI files.
- **R8 — CLI implementation direction: APPROVED.** One cognition
  implementation, one cognition runtime, one delegation bridge; Modes A and B
  share the same cognition execution core; the distinction is execution
  context (direct vs runtime-backed), not cognition implementation.
- **R9 — Stage 5 retirement: AMENDED.** `execution_integration.py` remains a
  valid retirement target subject to implementation review; the two CLI
  files undergo CLI integration review first; retirement only after useful
  ownership, command semantics and CLI alignment are extracted or explicitly
  rejected.
- **R10 — Stage 6 query repair: APPROVED, pulled forward into M.4.** The
  bridge is not fully demonstrable unless `DelegationRequest.query` reaches
  rendering; small isolated repair; classification bridge-completion.
- **R11 — M.5 boundary: CONFIRMED.** M.4 wires the bridge; M.5 repairs the
  engine (fabricated execution, absent provider execution, inert consensus,
  inert arbitration, adapter hardcoding, hydration loss, governance
  activation, tool-use activation, memory persistence activation, engine
  stub consolidation) unless explicitly pulled forward.
- **R12 — Implementation principle: BINDING.** Mutation > extension >
  creation; creation authorised only where M.4.2 proved no authoritative
  owner exists — current approved creation `cognition/delegation/contracts.py`.
- **Authoritative end state:** one bridge; one contract family; one ingress
  path; one response path; one replay path; one provider authority; one
  delegation policy owner; one registry resolution path; one cognition
  runtime; developer harness retained; Chorais cognition command added; no
  duplicated cognition execution logic.
- **Directive:** "Proceed to M.4.3 implementation authorisation preparation.
  Pause under M-S7 pending execution directive."

## 19. Ruling Record — M.4.3 Acceptances and DR-1 (tech lead, 2026-09-29)

Recorded substantially as issued (full record: session log §16.11).

- **M.4.0 Design Package: ACCEPTED.**
- **M.4.1 Readiness Package: ACCEPTED.**
- **M.4.2 Ownership Review: ACCEPTED.**
- **M.4.3 Authorisation Package: ACCEPTED.**
- **DR-1: APPROVED — D-8 FULLY RATIFIED.** Delegation counter scope: **per
  scena execution** (Option (i), as recommended in the authorisation package
  §4). The concrete identity lifecycle is ratified as presented in readiness
  §9: stable fields only; wall-clock excluded from the hash representation
  per the `_stable_meta` x8133 precedent; metadata remains operationally
  present; identity computed, not stored canonically; fresh-hub guard; loud
  failure semantics (no silent fallback).
- **S7 clarification (binding on the uplift):** Extract command ownership.
  Extract CLI semantics. Extract CLI alignment patterns. Do not preserve
  fabricated handlers, fabricated traces, fabricated registry output, or
  fabricated replay paths.
- **Effect:** Stage S4's ratification gate is lifted; no open decision
  requests remain; the tranche is ready for the implementation-mode
  directive. Executor paused under M-S7 pending that directive.

## 20. Implementation Standing Rule — Ownership Authority (tech lead, 2026-09-29)

Recorded substantially as issued (full record: session log §16.13).

- The M.4.2 ownership review is now **authoritative**. The implementation
  phase is not authorised to reopen ownership decisions.
- Where implementation friction is discovered: **extend the authoritative
  owner** rather than create a new owner.
- Any proposal for a **new ownership surface requires a fresh tech-lead
  ruling**; contradictions, frictions and required clarifications are raised
  to the tech lead for decision-making.
- **Alignment with R12:** consistent and tighter. The already-ruled creation
  `cognition/delegation/contracts.py` stands (M.4.2 proof by elimination,
  D-3, R12); this rule governs frictions discovered during implementation,
  not decisions already taken.
- Friction candidates discovered during implementation are recorded against
  the pre-dispositioned register in the authorisation package §7.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — M.4.0/M.4.1 Delegation Boundary Design & Implementation Readiness (DESIGN MODE)