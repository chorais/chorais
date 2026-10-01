# ADR-0092: Ownership Boundaries and Cognition Delegation

**Status:** Ratified — HITL-3 Batch M, M.3.3 directive (Authority: Calum, tech lead), 2026-09-29
**Date:** 2026-09-29
**Anchor:** Batch M M.3 evidence phase (M.3.0 → M.3.1 → M.3.1a → M.3.2)
**Tranche:** HITL-3 / Batch M — M.3 Cognition Integration, Runtime Attachment & Capability Ownership
**Related:** [ADR-0078: Effective IR v2](./0078-effective-ir-v2.md) (proposed; pipeline_v2 disposition remains open)

---

## Context

Batch M.3 conducted an evidence-first investigation of cognition's place in the architecture across
four phases: **M.3.0** (cognition state-of-the-union refresh), **M.3.1** (cognitive-materialisation
reinterpretation), **M.3.1a** (lineage resolution across the blueprint and runtime lineages), and
**M.3.2** (adversarial feasibility validation of the Hybrid Lineage and the execution-boundary model).

The evidence phase concluded with the following ratified findings:

1. **No fatal contradiction exists.** The M.3.2 adversarial stress test of the Hybrid Lineage
   (`docs/design/cognition/m3-hybrid-lineage-feasibility.md`) found 3 of 9 clauses supported,
   5 partially supported, and 0 fatal contradictions. Every partial verdict degrades on the
   *cognition-executes* boundary, not on the ownership boundaries themselves.
2. **Ownership boundaries survive.** Workflow execution, memory persistence, execution flow,
   governance/admissibility, determinism and replay sealing are implemented and exercised on the
   Chorais side (`docs/design/cognition/m3-execution-boundary-map.md`, §I.1). Cognitive
   materialisation (persona/cluster resolution → adapter → prompt builder) is real on the cognition
   side (`cognition/registry/resolve.py:277-286` → `cognition/registry/chord_adapter.py:40-76` →
   `cognition/prompt_builder/persona.py:59-100`).
3. **The primary architectural deficiency is the absence of a formal Chorais ↔ Cognition
   delegation boundary.** No production delegation exists: cognition imports inside the runtime
   occur only in dead host modules (`chorais/chorais/cli/cognition_commands.py:14-19`;
   `chorais/chorais/cli/cognition_integration.py:35-41,:49-55`), and persona/scena/assembly/cluster
   execution paths synthesize `cognition={}`. Contradiction C-1 (major).
4. **Five envelope families exist and none is a delegation contract.** The runtime
   `ExecutionEnvelope` is scena-shaped — it embeds a `RuntimeScena` and carries no query, context,
   memory references, execution namespace, or actor fields
   (`chorais/chorais/runtime/envelope.py:80-201`). EE-1.0 defines a second, unrelated
   `ExecutionEnvelope` (a cognition-provenance wrapper around CRC-1.0;
   `docs/design/cognition/execution-envelope-contract.md:21-22,:57-87`). Contradiction C-2 (major).
5. **The cognition engine does not execute.** The engine loop invokes no provider; Stage 5
   fabricates payloads (`cognition/engine/orchestrator.py:200-204,:230-237`). Provider call sites
   exist only in the cognition CLI and simulation tooling. Contradiction C-3 (major).
6. **Arbitration terminology is overloaded.** "Arbiter" has carried three historical referents and
   four de-facto owners; the authored schema is capability-shaped
   (`standard_library/clusters/arbiter/1.0.0/arbiter.chord:82-95,:149-152,:207-255`) while
   execution is identity-bound to a single asset (`docs/design/cognition/m3-arbitration-capability-analysis.md`).

The lineage question (Blueprint Lineage vs Runtime Lineage vs Hybrid Lineage vs Specialised
Lineage) was adjudicated in `docs/design/cognition/m3-superseding-decision-draft.md`. **This ADR
supersedes that decision space.** It does not select a lineage label; it ratifies the ownership and
delegation architecture that the evidence phase demonstrated survives, and defines the delegation
boundary the architecture is missing.

Standing rules in force for everything this ADR touches: **M-S8** (no rename without ownership
proof), **M-S9** (no silent semantic degradation), **M-S10** (extension beats creation), **C-Q1/AF-6**
(no CognitionIR / ProvenanceIR / ProviderIR / RuntimeIR — map and extend), **C-Q6** (round-trip
contract authority withheld), and the **M-S7 mutation gate** (closed for code; this ADR establishes
architecture, not implementation).

## Decision

Ratify the six-authority ownership model and the Chorais → Cognition delegation model defined
below. The contracts defined here are **conceptual boundary contracts**: they specify semantics and
ownership, deliberately not wire formats, transports, or IR types.

### 1. Authoritative Ownership Model

| Authority | Owns | Evidence anchors |
|---|---|---|
| **Chord** — *Definition Authority* | Language; parsing; validation; lowering; EffectiveIR creation | `chord/ir/types.py` (AF-1 authoritative IR); `chord/grammar/Chord.g4`; `chord/effective_builder.py` (AF-2) |
| **Chorais** — *Workflow Execution Authority* | Orchestration; workflow execution; scheduling; routing; retries; runtime governance; execution state; persistence; memory coordination; execution lifecycle | `chorais/chorais/execution/engine.py:29-39`; evaluator pipeline `chorais/chorais/execution/evaluators/pipeline.py:32-40,:54-60`; `chorais/chorais/runtime/runtime_loop_v2.py:20-28`; memory registry `chorais/chorais/memory/registry.py:41-51`; replay sealing `chorais/chorais/scena/execution_envelope.py:127-137` |
| **Cognition** — *Cognitive Execution Authority* | Actor resolution; materialisation; persona construction; cluster construction; prompt generation; cognitive execution; cognitive consensus; cognitive adjudication; cognitive governance | Facade `cognition/engine/runtime.py:36-96`; orchestrator `cognition/engine/orchestrator.py:35`; materialisation `cognition/registry/resolve.py:277-286` → `cognition/registry/chord_adapter.py:40-76`; prompt builder `cognition/prompt_builder/persona.py:59-100` |
| **Memory** — *Memory Authority* | Memory persistence; memory retrieval; memory policy | `chorais/chorais/memory/registry.py:41-51`; `chorais/chorais/execution/memory/runtime.py:89-99,:169,:226`; backends `chorais/chorais/memory/backends/*`; persona namespaces `chorais/chorais/memory/adapter.py:121-127` |
| **Tools** — *Tool Execution Authority* | External execution; MCP integration; tool invocation | `chorais/chorais/runtime/__init__.py:45-58,:232-240,:350-356`; `chorais/chorais/runtime/intrinsic_tools.py:69-79`; MCP `chorais/chorais/runtime/mcp/client.py:12-16`, `chorais/chorais/runtime/mcp/provider.py:31-35` |
| **Governance** — *Governance Authority* | Execution constraints; admissibility; policy enforcement | `chorais/chorais/runtime/admissibility.py:43-157` (RuntimeGovernanceEnvelope); precedence engine `chorais/chorais/execution/precedence_engine.py:25-32`; evaluator governance/security phases `chorais/chorais/execution/evaluators/pipeline.py:32-40` |

Two ownership notes recorded with the model:

- **Memory authority is exercised inside the Chorais tree today.** Chorais owns *memory
  coordination* (which memories an execution touches, when); the Memory authority owns the
  *substrate* semantics (persistence, retrieval, policy). Cognition's own memory substrate writes
  nothing (`cognition/memory/manager.py:119-147`) and holds no memory authority.
- **Tools authority is declared here as the target state.** The runtime tool family is fully
  implemented and determinism-accounted but has zero production construction sites (C-5). The
  authority assignment is ratified; liveness is follow-on work (§ Follow-on Work Required).

### 2. Critical Architectural Decision

**Chorais does not perform cognition. Cognition does not own workflow execution.**

**Chorais orchestrates. Cognition executes cognition.**

These are separate responsibilities, and the distinction is normative:

- A provider call occurring inside Cognition does **not** transfer execution ownership to Cognition.
  Execution ownership (workflow flow, state, persistence, lifecycle) remains Chorais-owned regardless
  of where a provider socket happens to open (M.3.2 execution-model realignment).
- Conversely, workflow orchestration (scheduling, routing, retries, evaluator phases, sealing) never
  becomes a cognitive activity.
- Today this separation exists only accidentally — because the two sides are entirely disconnected
  (zero attachment). This ADR makes the separation **formal**: the delegation boundary is the sole
  sanctioned seam between workflow execution and cognitive execution.

### 3. Delegation Model

The delegation lifecycle ratified as the target architecture:

```
Stage Reached
      ↓
Actor Required
      ↓
Build Delegation Request
      ↓
Delegate To Cognition
      ↓
Receive Cognitive Result
      ↓
Persist Result
      ↓
Continue Workflow
```

Refinements grounded in the envelope evidence:

- **The Delegation Request is a distinct conceptual contract created at the delegation point.** It is
  *not* the scena-shaped runtime `ExecutionEnvelope`, which keeps its existing scope unchanged
  (RuntimeScena carrier, new/replay modes, determinism hashes; `chorais/chorais/runtime/envelope.py:80-201`).
  Reusing any existing envelope family as the delegation carrier is prohibited (C-2 class).
- **No production delegation exists today** (C-1). This model is the ratified target that follow-on
  tranches implement; nothing in this ADR authorises code mutation.
- **Persist Result remains Chorais-owned.** Cognition returns results; Chorais persists them and
  advances the workflow. The response contract must therefore carry enough metadata for Chorais to
  persist results under its own scoping (the current absence of an execution namespace — C-7 — is
  recorded as follow-on work; the scoping mechanism is an implementation decision).

### 4. Cognition Request Contract (semantics only)

Sent from Chorais to Cognition when a stage requires a cognitive actor. Conceptual fields:

| Field | Semantics |
|---|---|
| `execution id` | Ties the delegation to the governing Chorais execution |
| `stage id` | Workflow position at which the actor is required |
| `actor reference` | Authored reference to the required actor (e.g. `name@version`) |
| `actor type` | Class of actor: persona, cluster, arbiter, reviewer, or other cognitive actor class |
| `query` | The cognitive task posed to the actor |
| `context` | Execution context payload the actor may consume |
| `runtime metadata` | Determinism/runtime data Chorais attaches to the delegation |
| `governance metadata` | Chorais-owned governance posture, requirements and forbids travelling with the request |
| `memory references` | Pointers into memory the actor is authorised to read |
| `execution parameters` | Constraints on the delegation (e.g. expected io schema, multiplicity, limits) |

Explicit constraints, per the directive:

- **No implementation format is chosen.** No serialisation, no schema language, no wire format.
- **No NATOS decision is made.** Evidence shows NATOS is dormant and unwired for cognition as built:
  cognition imports nothing from natos, produces and consumes no `NatosEnvelope`
  (`cognition/execution_integration.py:247-275` is a plain dict despite its "Wrap in NatosEnvelope"
  docstring `:248`; `docs/design/cognition/m3-execution-boundary-map.md` §5). Whether NATOS carries
  the delegation contract is a future, evidence-led decision.
- **These are not new IR types** (C-Q1/AF-6; M-S10). This is a boundary contract; materialising it
  as concrete types is deferred implementation work requiring its own governance review.

### 5. Cognition Response Contract (semantics only)

Returned by Cognition to Chorais. Semantic groups:

| Group | Semantics |
|---|---|
| `execution id` | Echo of the governing execution identity |
| `actor reference` | Echo of the actor that executed |
| `outputs` | The cognitive results produced by the actor |
| `traces` | Cognition trace references (the cognition trace engine is hash-chained: `cognition/trace/engine.py:74-108`) |
| `metadata` | Cognition metadata accompanying the results |
| `governance outcomes` | Cognitive governance decisions reached during execution |
| `adjudication outcomes` | Adjudication results where the delegation involved arbitration |
| `memory outputs` | Memory effects the delegation produced, for Chorais-coordinated persistence |

Implementation notes recorded, not decided: a typed `CognitionExecutionResult` exists
(`cognition/engine/contracts.py:167-177`) but no producing pipeline returns it today (F9); whether it
becomes the implementation carrier is an implementation decision. The producing pipeline currently
emits an untyped pseudo-envelope dict (`cognition/execution_integration.py:247-275`).

### 6. Arbitration Decision

1. **Arbitration is a capability** — the act of adjudicating between competing cognitive outputs or
   proposals.
2. **Arbiters are cognitive actors** — specialised adjudicative actors (personas or clusters) that
   exercise the capability.
3. **`Arbiter@1.0` is one implementation** of the capability — the stdlib adjudicative cluster —
   not the mechanism itself.
4. **Arbitration is not equivalent to the runtime.**

Two distinct concerns are formalised:

- **Runtime arbitration** — execution *selection* within workflow execution: which candidate result
  or path is taken. Chorais-owned (first-success cluster selection
  `chorais/chorais/runtime/cluster_executor.py:233-244`; X.8 precedence/escalation
  `chorais/chorais/execution/precedence_engine.py:25-32`). CIET-2.10.3's ratification of
  arbiter-free first-success as the runtime default is unaffected.
- **Cognitive arbitration** — adjudication and *judgement* over cognitive content: weighing outputs,
  dissent, authority-model dials. Cognition-owned (cognitive adjudication is in Cognition's
  ownership list, §1), expressed by authored arbiters as cognitive actors.

Grounding: the authored schema is already capability-shaped — the arbiter cluster's
`authority_model` is a four-value dial (adjudication / pass_through / filtering / threshold;
`standard_library/clusters/arbiter/1.0.0/arbiter.chord:149-152`), its io_schema consumes a
`persona_output_list` and emits an `adjudication` (`:207-255`), the Mediator shares the adjudication
output type, and `safety_officer` alone holds `can_escalate_to_arbiter: true` — while execution is
identity-bound to the single asset and no LLM-driven or authored-weight adjudication is implemented
anywhere (`docs/design/cognition/m3-arbitration-capability-analysis.md`, C1–C6). The capability
model resolves the naming overload without renaming anything (M-S8 respected: no rename is made).

## Cognition Deficiencies Register

Recorded, **not solved**. Resolving each requires the delegation boundary to exist first.

| # | Deficiency | Evidence anchor |
|---|---|---|
| 1 | Fabricated orchestration outputs — Stage 5 fabricates payloads (confidence 0.5, score None, dissent False); no LLM in the engine loop | `cognition/engine/orchestrator.py:200-204,:230-237` |
| 2 | Absent provider execution in the engine — provider call sites exist only in CLI/simulation tooling | `cognition/cli/main.py:141`; `cognition/simulation/persona_scoring.py:43` |
| 3 | Inert consensus — consensus stages produce no model-mediated consensus | `orchestrator.py` fabrication class; WS F (`docs/design/cognition/m3-cognitive-topology-report.md`) |
| 4 | Inert arbitration — the cognition arbiter's persona-output path is never called | `cognition/governance/arbiter.py:18-129,:28-51` |
| 5 | Unwired tools — complete runtime tool family, zero production construction sites; CTC 1.0 / ELEC Gate 4 describe tool use cognition does not perform | `chorais/chorais/runtime/__init__.py:45-58`; `docs/design/cognition/cognitive-tooluse-contract.md:4-23`; `docs/design/cognition/execution-layer-enforcement-contract.md:100-104` |
| 6 | Inert authored semantics — weights and hooks hardcoded at materialisation; dynamic_rules have zero consumers | `cognition/registry/chord_adapter.py:49,:54-57,:125,:142` |
| 7 | Hydration loss — production hydration drops authored persona cognition, so the authoritative cognition field does not survive into hydrated runtime surfaces (MP-6) | `chorais/chorais/cli/runtime_cli.py:318-320`; `chorais/chorais/runtime/hydration.py:900-958,:929-941` |

## Envelope Decision

Five envelope families exist today:

| Family | Location / definition | Scope (unchanged) |
|---|---|---|
| Runtime `ExecutionEnvelope` | `chorais/chorais/runtime/envelope.py:80-201` | Scena-run wrapper: embedded RuntimeScena, new/replay modes, 7 determinism hashes, lineage, governance metadata |
| `ScenaExecutionEnvelope` + `ExecutionEnvelopeSeal` | `chorais/chorais/scena/execution_envelope.py:813-817`; seal `:127-137` (X.8.1.N §7) | Scena sealing/attestation |
| EE-1.0 `ExecutionEnvelope` (contract) | `docs/design/cognition/execution-envelope-contract.md:21-22,:57-87` (Status "Final (Locked)") | Cognition-provenance wrapper around CRC-1.0; "not part of the cognitive output" |
| NATOS `NatosEnvelope` | `chorais/chorais/natos/*`; dormant on live output paths (`docs/design/cognition/m3-execution-boundary-map.md` Part II) | Notation/interchange schema at output boundaries |
| Cognition pseudo-envelope | `cognition/execution_integration.py:247-275` (plain dict, `cognition_version: "8b9"`) | Isolated cognition CLI/simulation output |

Decisions:

**(a) Which boundary owns delegation contracts?** The **Chorais ↔ Cognition boundary owns the
delegation contracts.** Neither Chorais' runtime envelope families nor Cognition's pseudo-envelope
may own or absorb them. No existing family carries actor references, query, context, memory
references, or delegation semantics — the evidence (F5/C-2) establishes that a delegation-shaped
contract does not exist and cannot be borrowed.

**(b) Is a distinct delegation contract required?** **Yes.** A distinct delegation contract family
(request + response, per §4 and §5) is required. All five existing families keep their scopes
unchanged. No final shape (serialisation, transport, NATOS carriage) is decided here.

**EE-1.0 name collision** (a second, unrelated `ExecutionEnvelope` defined by a locked contract) is
recorded. Renaming is **deferred per M-S8** — it requires the ownership proof this ADR partially
supplies plus a separate governance ruling; it is listed in Follow-on Work Required, not solved here.

## Out of Scope

This ADR does **not**:

- redesign cognition, arbitration, tools, memory, NATOS, provider, or governance internals;
- choose implementation details (formats, transports, serialisations, type definitions);
- open new investigations or speculative archaeology;
- create IR types (C-Q1/AF-6; M-S10 — the delegation contracts are conceptual, not IR);
- ratify ADR-0078 or decide pipeline_v2 disposition (AF-7 remains open);
- enforce or ratify the round-trip contract (C-Q6 authority withheld);
- rename anything (M-S8 — including EE-1.0);
- authorise any code mutation (M-S7 gate remains closed).

## Alternatives Considered

1. **Ratify one of BL / RL / HL / SL outright.** Rejected: the evidence phase established no fatal
   contradiction and surviving ownership boundaries; selecting a lineage label would re-litigate
   settled evidence and add nothing actionable. This ADR supersedes the lineage decision space
   instead.
2. **Reuse the runtime `ExecutionEnvelope` as the delegation carrier.** Rejected: it is scena-shaped
   and carries none of the delegation fields (query, context, memory references, actor references —
   C-2); conflating scena execution with cognition delegation would recreate exactly the drift Batch
   M exists to eliminate.
3. **Defer the delegation decision until cognition internals are repaired** (fabrication, inert
   consensus, unwired tools). Rejected: the deficiencies are consequences of the missing boundary;
   the directive ordering — boundary first, deficiencies after — reflects the dependency, not a
   preference.
4. **Treat arbitration as a single asset (`Arbiter@1.0`) owned by one subsystem.** Rejected: the
   authored schema is capability-shaped across multiple clusters/personas (Mediator, safety_officer,
   authority_model dials); single-asset ownership would contradict the language surface and freeze
   the capability to one implementation.

## Final Ownership Model

Chord = Definition Authority. Chorais = Workflow Execution Authority. Cognition = Cognitive
Execution Authority. Memory = Memory Authority. Tools = Tool Execution Authority. Governance =
Governance Authority. (Full lists: §1.)

Chorais does not perform cognition. Cognition does not own workflow execution. Chorais
orchestrates; Cognition executes cognition.

## Final Delegation Model

Stage Reached → Actor Required → Build Delegation Request → Delegate To Cognition → Receive
Cognitive Result → Persist Result → Continue Workflow.

The delegation request is a distinct contract created at the delegation point — never a reuse of an
existing envelope family. Persistence of results is Chorais-owned. No production delegation exists
yet; this model is the ratified target for follow-on tranches.

## Final Chorais↔Cognition Boundary

The boundary owns a distinct two-sided delegation contract family:

- **Request** (Chorais → Cognition): execution id, stage id, actor reference, actor type, query,
  context, runtime metadata, governance metadata, memory references, execution parameters.
- **Response** (Cognition → Chorais): execution id, actor reference, outputs, traces, metadata,
  governance outcomes, adjudication outcomes, memory outputs.

Semantics only. No implementation format, no NATOS carriage decision, no IR types. All five existing
envelope families keep their scopes; the EE-1.0 collision is recorded with renaming deferred (M-S8).

## Final Arbitration Position

Arbitration is a capability. Arbiters are cognitive actors. `Arbiter@1.0` is one implementation.
Runtime arbitration (execution selection) is Chorais-owned and remains governed by CIET-2.10.3.
Cognitive arbitration (adjudication and judgement) is Cognition-owned and is expressed by authored
adjudicative actors.

## Follow-on Work Required

In dependency order; each requires its own governance review and tranche authority:

1. **Implement the delegation seam** — the first production Chorais → Cognition attachment point
   (C-1). The delegation model of §3 is the specification target.
2. **Materialise the request/response contracts** — choose the implementation format under
   governance; decide whether NATOS carries the contract (evidence-led); decide whether
   `CognitionExecutionResult` becomes the response carrier.
3. **Resolve the deficiencies register** (items 1–7) — each depends on the boundary existing:
   real provider execution in the engine, real consensus, wired cognitive arbitration, wired tools,
   authored-semantics survival through materialisation and hydration.
4. **EE-1.0 rename decision** (M-S8-gated) — resolve the `ExecutionEnvelope` name collision.
5. **Execution-namespace persistence decision** (C-7) — whether delegation results need
   execution-scoped persistence beyond run_id/persona namespaces.
6. **Tool wiring** (C-5) — connect the implemented, determinism-accounted runtime tool family to a
   live path; reconcile CTC 1.0 / ELEC Gate 4 with the delegation boundary.
7. **Cognitive-arbitration wiring** — make authored arbiters executable as cognitive actors under
   the capability model (§6), including authority-model dials and escalation semantics.

None of the above is authorised by this ADR. The M-S7 mutation gate remains closed.

## Consequences

**Positive**

- A single ratified ownership vocabulary replaces the lineage ambiguity: six authorities, each with
  an explicit list, each grounded in verified evidence.
- The missing delegation seam becomes explicit, named, and governable rather than an undocumented
  gap; the Chorais → Cognition bridge now has a defined target.
- Arbitration ambiguity (three referents, four de-facto owners) is resolved into a capability model
  without renaming anything.
- The five-family envelope landscape is disambiguated with a boundary-owned contract family, ending
  the risk of delegation semantics being silently absorbed into the scena envelope.
- The deficiencies are registered with a dependency order (boundary first), giving future tranches a
  prepared work programme rather than a discovery problem.

**Negative**

- The ADR ratifies a target architecture whose central feature (the delegation seam) has no
  production implementation today; until follow-on work lands, the architecture is formal but not
  realised.
- It creates an obligation set (seven follow-on items) that future tranches must schedule.
- The EE-1.0 name collision persists until the M-S8-gated rename decision.

**Risk**

- Implementation tranches may be tempted to reuse existing envelope families as delegation carriers;
  this is explicitly prohibited (C-2 class) and must be enforced in review.
- Drift between this ADR and future implementations if contracts are materialised without the
  governance review each follow-on item requires.
- All standing rules remain in force for every consequence above: M-S7 (mutation gate), M-S8 (no
  rename without ownership proof), M-S9 (no silent semantic degradation), M-S10 (extension beats
  creation), C-Q1/AF-6 (no new IR families), C-Q6 (round-trip authority withheld).

## References

### M.3 evidence base (primary)

- `docs/design/cognition/m3-hybrid-lineage-feasibility.md` — HL stress test, flow validation, contradiction register
- `docs/design/cognition/m3-arbitration-capability-analysis.md` — arbitration capability evidence (C1–C6)
- `docs/design/cognition/m3-execution-boundary-map.md` — ownership matrix (B1–B6) and NATOS boundary evidence (E1–E7)
- `docs/design/cognition/m3-cognition-cli-alignment.md` — CLI role reassessment
- `docs/design/cognition/m3-cognitive-topology-report.md` — single-agent vs multi-actor topology evidence
- `docs/design/cognition/m3-superseding-decision-draft.md` — lineage decision space superseded by this ADR

### M.2 architectural findings

- `docs/design/ir/state-of-the-union.md` — AF-1 (authoritative IR), AF-2 (EffectiveIR), AF-3 (Chain A/B), AF-5 (provider fragmentation), AF-6 (cognition owns no IR), AF-7 (pipeline_v2 shadow)
- [ADR-0078: Effective IR v2](./0078-effective-ir-v2.md) — proposed, not ratified by this ADR

### Contracts and blueprint

- `docs/design/cognition/execution-envelope-contract.md` — EE-1.0 (Final (Locked); name collision recorded)
- `docs/design/cognition/cognitive-tooluse-contract.md` — CTC 1.0
- `docs/design/cognition/execution-layer-enforcement-contract.md` — ELEC Gate 4
- `docs/design/chorais/persona-cognition-engine.md` — blueprint lineage (consensus default, arbiter policy-triggered)

### Governance

- `conversation_history/HITL-3/Batch-M/session-log.md` — standing rules M-S7…M-S10, C-Q1, C-Q6, rulings R-A…R-H, and the M.3.3 directive record (§15.5)

### Code anchors (verified this session)

- `chorais/chorais/runtime/envelope.py:80-201` — runtime `ExecutionEnvelope` (scena-shaped)
- `chorais/chorais/scena/execution_envelope.py:127-137,:813-817` — seal + `ScenaExecutionEnvelope`
- `chorais/chorais/runtime/runtime_loop_v2.py:20-28` — workflow states
- `chorais/chorais/execution/engine.py:29-39`; `chorais/chorais/execution/evaluators/pipeline.py:32-40,:54-60`; `chorais/chorais/execution/precedence_engine.py:25-32`
- `chorais/chorais/runtime/admissibility.py:43-157,:290-300`; `chorais/chorais/runtime/cluster_executor.py:233-244`; `chorais/chorais/runtime/hydration.py:900-958,:929-941`
- `chorais/chorais/memory/registry.py:41-51`; `chorais/chorais/execution/memory/runtime.py:89-99,:169,:226`; `chorais/chorais/memory/adapter.py:121-127`; `chorais/chorais/memory/backends/in_memory.py:15-25`
- `chorais/chorais/runtime/__init__.py:45-58,:232-240,:350-356`; `chorais/chorais/runtime/intrinsic_tools.py:69-79`; `chorais/chorais/runtime/mcp/client.py:12-16`; `chorais/chorais/runtime/mcp/provider.py:31-35`; `chorais/chorais/runtime/determinism_contract.py:181-186,:222-229`
- `cognition/engine/runtime.py:36-96`; `cognition/engine/orchestrator.py:35,:200-204,:230-237`; `cognition/engine/contracts.py:167-177`
- `cognition/registry/resolve.py:277-286`; `cognition/registry/chord_adapter.py:40-76,:49,:54-57,:115-128,:125,:142`; `cognition/prompt_builder/persona.py:59-100`
- `cognition/execution_integration.py:247-275`; `cognition/governance/arbiter.py:18-129,:28-51`; `cognition/trace/engine.py:74-108`; `cognition/memory/manager.py:119-147`
- `chorais/chorais/cli/cognition_commands.py:14-19`; `chorais/chorais/cli/cognition_integration.py:35-41,:49-55`; `chorais/chorais/cli/runtime_cli.py:318-320`
- `standard_library/clusters/arbiter/1.0.0/arbiter.chord:82-95,:149-152,:154-175,:207-255`