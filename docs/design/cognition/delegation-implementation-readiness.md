# Delegation Boundary — Implementation Readiness Package (M.4.1)

| Field | Value |
|---|---|
| **Status** | READY FOR TECH-LEAD REVIEW · IMPLEMENTATION NOT AUTHORISED · M.4 OPEN |
| **Date** | 2026-09-29 |
| **Tranche** | HITL-3 / Batch M — Phase M.4.1 (Design Consolidation, DESIGN MODE) |
| **Authority** | Calum (figurativelycthulhu, tech lead) |
| **Executor** | Zed (GC) |
| **Governing** | `docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md` (Ratified); `docs/design/cognition/delegation-boundary-design.md` (ruled, 2026-09-29); M.4.0 ruling record (session log §16.5) |
| **Mode constraints** | DESIGN MODE continues — M-S7 mutation gate CLOSED for code. This package contains **plans only**; nothing is mutated until the implementation-mode directive lands. |

---

## 1. Purpose

Produced under the M.4.1 **Design Consolidation** directive (tech lead, 2026-09-29):

> I would not close M.4. I would issue M.4.1 Design Consolidation, where Zed
> folds these rulings into the design package and produces an Implementation
> Readiness Package containing: Final ruled architecture · Final ruled contract
> family · Final ruled NATOS position · Final ruled seam placement · Mutation
> plan · Validation plan · Rollback plan. Then wait for me to look at the
> implementation readiness package.

This document is that package. It contains **no implementation**. After tech-lead
review, implementation mode begins only on an explicit directive specifying
scope, mutation authority, success criteria, rollback criteria, and validation
requirements.

### 1.1 Ruled decision summary (M.4.0, 2026-09-29)

| ID | Disposition |
|---|---|
| Q-M4-1 (NATOS) | **APPROVED — Option C** (inter-authority lingua franca at boundary granularity), with clarifications |
| D-1 (seam) | **APPROVED** — persona-gated cognitive execution seam |
| D-2 (authored semantics) | **APPROVED** — registry-resolved actor references |
| D-3 (contract placement) | **APPROVED** — `cognition/delegation/contracts.py`; caveat: boundary-owned contract family |
| D-4 (memory transport) | **APPROVED** — values-in-context |
| D-5 (governance transport) | **APPROVED** — read-only envelope |
| D-7 (replay) | **APPROVED** — replay does not re-delegate |
| D-8 (determinism) | **PROVISIONALLY APPROVED** — approved in design; final ratification during implementation review (concrete lifecycle in §9) |
| D-9 (escalation) | **APPROVED** — audit-first with mapping to runtime escalation |
| D-10 (pseudo-envelope) | **APPROVED** — retire when the seam becomes real; replace, do not preserve |
| Recorded tension | **RESOLVED** — Ruling 1 changed Batch M closure, not M.4 closure; different scopes |

---

## 2. Final Ruled Architecture

### 2.1 First principle (unchanged, binding)

> Chorais does not perform cognition.
> Cognition does not own workflow execution.
> Chorais orchestrates.
> Cognition executes cognition.

### 2.2 Ownership split (as ruled, D-1)

| Authority | Owns |
|---|---|
| **Chorais** | orchestration · stage progression · workflow state · actor selection · persistence · governance enforcement · memory authority · replay |
| **Cognition** | actor execution (materialisation → prompt generation → cognitive process → outputs) |
| **NATOS** | canonical representation **at authority boundaries** |
| **Governance** | governance authority (enforcement stays runtime-owned) |
| **Memory** | memory persistence authority |
| **Tools** | tool execution authority (separate boundary, same pattern) |

### 2.3 Ruled handoff chain (D-1)

```
Actor Required
      ↓
Actor Resolution
      ↓
Delegation
```

The handoff does **not** occur at cluster ownership and does **not** occur at
workflow ownership — those would shift authority into Cognition in ways
ADR-0092 explicitly disallows.

### 2.4 Authority boundary pairs (as ruled, Q-M4-1)

- Chord ↕ NATOS ↕ Chorais
- Chorais ↕ NATOS ↕ Cognition
- Chorais ↕ NATOS ↕ Memory
- Chorais ↕ NATOS ↕ Tools
- Chorais ↕ NATOS ↕ Governance

**NATOS is NOT the mandatory internal representation of every authority; NATOS
IS the canonical representation at authority boundaries.** Cognition internals
may remain native. Boundary = NATOS; internal execution = native.

### 2.5 What the boundary is NOT (compliance guardrails)

- Not the scena-shaped runtime `ExecutionEnvelope` (reuse prohibited — ADR-0092).
- Not an IR family (C-Q1/AF-6/M-S10 — boundary contracts only).
- Not a second enforcement authority (governance enforcement stays runtime-owned).
- Not a memory persistence authority (D-4).
- Not a transfer of cluster or workflow ownership (D-1).

---

## 3. Final Ruled Contract Family

### 3.1 Placement and ownership (D-3 as ruled)

- **Physical location:** `cognition/delegation/contracts.py` — one module.
- **Conceptual ownership:** a **boundary-owned contract family**. Although
  physically resident in Cognition, it is conceptually a Boundary Contract, not
  a Cognition internal type. **This distinction must be documented in the module
  when implementation mode begins** (ruled caveat).
- **Import direction:** Chorais runtime imports this module only — the single
  sanctioned production Chorais→cognition import. Cognition retains zero
  `chorais` imports (verified: grep over `cognition/**` finds none).
- **Pattern:** extends the established `ToolInvocationRequest` /
  `ToolInvocationResult` + Protocol boundary pattern
  (`chorais/chorais/runtime/__init__.py:45-58,232-240,350-356`). **Not IR**
  (C-Q1/AF-6; M-S10: extension beats creation).
- **Carriage:** actor **reference**, not the fully expanded actor definition
  (D-2) — preserves authority, versioning, ownership; avoids payload drift.

### 3.2 Request contract — final field set

| # | Field | Owner | Notes |
|---|---|---|---|
| 1 | `execution_id` | Chorais | Echo-only in response; never rewritten in Cognition |
| 2 | `stage_id` | Chorais | Stable workflow identifier |
| 3 | `actor_reference` | Chorais | Authored reference (e.g. `Persona@1.0`); resolved via registry (D-2) |
| 4 | `actor_type` | Chorais | persona / cluster / arbiter (capability model) |
| 5 | `query` | Chorais | Becomes the renderer's `query` key source (§3.4) |
| 6 | `context` | Chorais | Execution context values, incl. memory-resolved values (D-4) |
| 7 | `runtime_metadata` | Chorais | Stable fields only for identity (D-8) |
| 8 | `governance_metadata` | Chorais | Read-only envelope derived from RGE (D-5) |
| 9 | `memory_references` | Chorais | Resolved to values before delegation (D-4) |
| 10 | `execution_parameters` | Chorais | io schema, io multiplicity, metadata rules, hooks/signals declarations, timeouts, model bindings |

### 3.3 Response contract — final field set

| # | Field | Producer | Persistence |
|---|---|---|---|
| 1 | `execution_id` (echo) | Cognition | Not persisted (identity runtime-owned) |
| 2 | `actor_reference` (echo) | Cognition | Attached to audit record |
| 3 | `outputs` | Cognition | Persisted by Chorais; scena-sealed |
| 4 | `traces` | Cognition (hash-chained, `cognition/trace/engine.py:74-108`) | References persisted; chain integrity cognition-side |
| 5 | `governance_outcomes` | Cognition | Always audited by Chorais (D-5) |
| 6 | `adjudication_outcomes` | Cognition | Persisted; escalation propagates per D-9 |
| 7 | `memory_outputs` | Cognition (declarations only) | Persisted by Chorais via Memory authority (D-4) |
| 8 | `replay_metadata` | Cognition under Chorais identity rules | Bounded assets referenced by the scena seal (D-7) |

### 3.4 Structural repair carried by the contract

The renderer reads a `query` key the prompt builder never emits — USER section
always empty (`cognition/provider/render.py:7-32`; `:9`; `:29-30`). Under the
ruled seam, the delegation `query` field becomes the renderer's `query` source
at the delegation entry: the defect is repaired **structurally by the boundary**
(Stage 6 of the mutation plan).

---

## 4. Final Ruled NATOS Position (Q-M4-1 — Option C)

- **Role:** inter-authority lingua franca at boundary granularity. Canonical
  representation at authority boundaries; NOT the mandatory internal
  representation of any authority.
- **Where NATOS begins:** at delegation materialisation (the seam).
- **Where NATOS ends:** at cognition boundary handling (de-materialisation into
  the engine's internal call).
- **Touchpoint discipline:** Cognition is NATOS-aware at the boundary handler
  only; engine internals stay NATOS-free (internals may remain native — ruled).
- **No parallel representation:** the NATOS boundary schema *is* the contract's
  representation (single representation; no translation layer, no mirror drift).
- **Reuse:** Batch F artefacts are reused, not discarded — schema, converters,
  versioning (`sdk/versioning.py:37-46,:69-73`; `sdk/hydration.py:76-88`
  construction precedent), plus **new delegation request/response kinds**.
- **Five single-stories achieved:** single representation · single schema ·
  single contract family · single replay story · single persistence story.
- **Scaling:** future authority boundaries (Memory, Tools, Governance, ECOS)
  inherit the same pattern — no per-authority custom representation (the ruled
  ECOS-scale rationale).

---

## 5. Final Ruled Seam Placement (D-1)

**Persona-gated cognitive execution seam.**

| Point | Location |
|---|---|
| **Delegate** | The persona node execution boundary where the runtime currently crosses directly into provider invocation: `chorais/chorais/runtime/persona_executor.py:328-352` region. The X.9 gate **remains Chorais-side and gates the delegation call** (no gate removal — M-S9: gate behaviour preserved) |
| **Consume** | Cluster fan-out calls the same executor entry per persona (`cluster_executor.py:55-78`, fan-out `:65-70`); assembly dispatch composes the executors (`assembly_executor.py:85-97`) — one seam, reused |
| **Receive** | New delegation entry on the `CognitionEngineRuntime` facade (`cognition/engine/runtime.py:36-96`); orchestrator internals unchanged |
| **Return** | Delegation response contract (§3.3) into the calling executor's frame |
| **Resume** | Calling executor: validate → persist → attach audit/trace references → advance workflow state |
| **Marker** | Loop state `PERSONA_GATED` (`runtime_loop_v2.py:20-28`) unchanged |
| **Preserved** | Runtime selection ownership + first-success default (CIET-2.10.3; `cluster_executor.py:233-244`) |

---

## 6. Mutation Plan

> **Amended 2026-09-29 (M.4.2 review rulings):** the authoritative amended
> stage schedule is §12 (Amendment Record), restated with per-stage
> authority/validation/rollback in the M.4.3 authorisation package
> (`m4-implementation-authorisation-package.md`). §6 below is preserved as
> the original M.4.1 plan; where §6 conflicts with §12, §12 governs.

> **Not authorised.** Executed only under the implementation-mode directive.
> Stages are ordered; each has an explicit authority request and constraint
> compliance.

### Stage 1 — Contract family + packaging

- **Work:** create `cognition/delegation/contracts.py` — request/response
  contracts (Protocol-style, mirroring `runtime/__init__.py:45-58`), with the
  boundary-owned-contract-family documentation required by the D-3 caveat.
- **Packaging:** fix packages-discovery so `cognition.delegation` is importable
  from the runtime side (MP-5).
- **Surfaces:** `cognition/delegation/` (new), packaging config.
- **Authority request:** create boundary-contract module; amend packaging.
- **Compliance:** not IR (C-Q1/AF-6); extends an existing pattern (M-S10); no
  renames (M-S8).

### Stage 2 — NATOS delegation kinds

- **Work:** register delegation request/response NATOS kinds, reusing Batch F
  schema/converters/versioning; implement materialisation (seam) and
  de-materialisation (cognition boundary handler).
- **Surfaces:** `chorais/chorais/natos/` (kinds), `cognition/delegation/`
  (handler touchpoint — the only NATOS-aware cognition surface).
- **Authority request:** extend NATOS kind registry; cognition handler.
- **Compliance:** no parallel representation (Q-M4-1); internals stay native.

### Stage 3 — Chorais seam wiring

- **Work:** replace the direct provider crossing at the persona gate with the
  delegation call; X.9 gate evaluation remains Chorais-side, pre-delegation.
  Fan-out and assembly dispatch unchanged (they call the same executor entry).
  Facade gains the delegation entry; return/resume path implemented in the
  calling executors.
- **Surfaces:** `chorais/chorais/runtime/persona_executor.py` (delegation
  call-site), `chorais/chorais/runtime/cluster_executor.py` (consumer — no
  behavioural change), `cognition/engine/runtime.py` (entry method).
- **Authority request:** runtime executor mutation + cognition facade entry.
- **Compliance:** X.9 gate preserved (M-S9); selection ownership preserved
  (WS F); loop states unchanged.

### Stage 4 — Determinism identity lifecycle (D-8) — gated on final ratification

- **Work:** implement the identity computation, delegation counter, and
  fresh-hub regression guard **as specified in §9**, after the tech lead
  ratifies the concrete lifecycle during implementation review.
- **Surfaces:** delegation contract identity fields; determinism-contract
  adjacent registration; regression-guard tests.
- **Authority request:** gated on D-8 final ratification.
- **Compliance:** no wall-clock in identity (x8133 `_stable_meta` precedent);
  metadata preserved operationally (M-S9).

### Stage 5 — Pseudo-envelope retirement (D-10)

- **Work:** replace the pseudo-envelope dict path
  (`cognition/execution_integration.py:247-275`, incl. the
  `cognition_version: "8b9"` ad-hoc stamp at `:266`) with the response
  contract. Replacement, not preservation (ruled).
- **Surfaces:** `cognition/execution_integration.py`; callers.
- **Authority request:** retire/replace the recorded surface.
- **Compliance:** ADR-0092 already effectively obsoleted the pseudo-envelope.

### Stage 6 — Renderer query wiring

- **Work:** delegation `query` becomes the renderer's `query` key source
  (`cognition/provider/render.py:7-32`), repairing the empty-USER-section
  defect structurally.
- **Surfaces:** `cognition/provider/render.py` and/or the
  delegation→prompt-builder path (`cognition/prompt_builder/persona.py:59-100`).
- **Authority request:** engine-internal structural repair (design §3.3).

### Deferred — individually ruled items (not in the initial stage set)

| Item | Evidence | Reason deferred |
|---|---|---|
| Adapter hardcoding repair (weights/hooks) | `cognition/registry/chord_adapter.py:49,:54-57,:125,:142` | Enabled by the boundary; separate ruling |
| `CognitionExecutionResult` stub consolidation | `cognition/engine/__init__.py:92-97,:455-513` vs `cognition/engine/contracts.py:167-177` | Engine-internal; separate ruling |
| Escalation → `ESCALATE` activation (D-9 target) | `chorais/chorais/execution/precedence_engine.py:25-32` | Audit-first is the floor; activation is follow-on |
| Memory-output persistence wiring (D-4) | `chorais/chorais/runtime/scena_executor.py:823-885` precedent | Declarations arrive via response; persistence wiring follows |
| Governance annotation surface (D-5) | RGE `chorais/chorais/runtime/admissibility.py:43-157` | Narrow/annotate/recommend mechanics need their own ruling |

### Sequencing rationale

Contracts before wiring (import dependency) → NATOS kinds before seam wiring
(materialisation needs kinds) → seam wiring before pseudo-envelope retirement
(replacement target must exist) → determinism guard after identity fields
exist. Stage 6 is independent (can run alongside Stage 3+).

### Constraints honoured at every stage

No new IR types (C-Q1/AF-6) · no renames (M-S8) · no silent semantic
degradation (M-S9) · no round-trip enforcement (C-Q6) · no wall-clock in
identity (D-8) · X.9 gate preserved (M-S9) · runtime selection ownership
preserved (WS F/ADR-0092) · no EE-1.0 modifications (M-S8) · no Batch O
determinism programme.

---

## 7. Validation Plan

| Stage | Validation |
|---|---|
| 1 | Contract materialise/de-materialise round-trip tests; import-direction guard (zero `chorais` imports under `cognition/**` remains true post-implementation); packaging import test |
| 2 | NATOS kind conformance tests (schema validation; versioning round-trip) |
| 3 | Seam round-trip tests through persona + cluster execution; X.9 gate still blocks on refusal (`PersonaProviderError` path preserved); first-success arbitration unchanged; loop states unchanged |
| 4 | Fresh-hub regression guard — two fresh hubs, identical logical inputs ⇒ identical identity hashes (extends the approved Q-M2.1-4 guard pattern); x8133 guard remains green |
| 5 | Retirement tests — no pseudo-envelope path remains; response contract path exercised end-to-end |
| 6 | Renderer USER-section test — delegation `query` flows through to rendered output |
| Gates | Targeted suite per stage → golden census where behaviour-visible surfaces change → **C-Q7 user-run full suite (M-S1)** as the closure gate (result destination per the implementation-mode directive) |

No grammar mutations occur in M.4, so grammar/envelope contract tests are
untouched by this plan.

---

## 8. Rollback Plan

- **Stage isolation:** every stage is independently revertable.
  - Stage 1 additive (new module) — rollback = stop importing; no deletions
    required.
  - Stage 2 additive (new kinds) — rollback = stop materialising kinds; no
    schema deletions.
  - **Stage 3 is the only behavioural runtime change** — rollback = revert the
    call-sites to the direct gate path; pre-delegation behaviour is fully
    preserved behind the seam call, so rollback restores today's semantics
    exactly.
  - Stage 5 retirement is executed only after Stage 3+4 validation is green;
    rollback = restore the path (kept retired-eligible but revertable until
    verified).
  - Stage 4: guard failure ⇒ revert identity-chain changes; identity is
    **computed, not stored canonically**, so no persisted-format backout exists.
- **Rollback triggers:** any stage validation failure ⇒ stop, revert that
  stage, report under M-S7 pause discipline; no partial-stage advancement.
- **Replay/data safety:** delegation artefacts are persisted assets referenced
  by the scena seal; a rollback never invalidates recorded artefacts, and
  replay lineage is unaffected (D-7 — replay consumes artefacts regardless of
  whether the seam is wired).

---

## 9. D-8 Concrete Identity Lifecycle (presented for final ratification)

> Presented per the ruled requirement: implementation mode presents the
> concrete identity lifecycle before final ratification.
>
> **RATIFIED (2026-09-29, DR-1 APPROVED): D-8 is FULLY RATIFIED.** The
> lifecycle below is ratified as presented. The §9.3 counter-scope open
> point is resolved: **per scena execution**.

### 9.1 Identity inputs (stable fields only)

1. `execution_id`
2. `stage_id`
3. `actor_reference`
4. `actor_type`
5. stable context-values hash
6. execution-parameters hash
7. **delegation counter** value

### 9.2 Excluded from identity

Wall-clock lifecycle timestamps and any non-deterministic runtime metadata —
normalised out of the **hash representation** per the `_stable_meta` precedent
(Q-M2.1-4 Option 1, APPROVED 2026-09-28). The metadata itself remains
operationally present (envelope contents, diagnostics, governance metadata —
nothing removed; M-S9).

### 9.3 Delegation counter

- Chorais-assigned, per-execution monotonic ordinal — analog to
  `tool_invocation_counter` (`chorais/chorais/runtime/determinism_contract.py:181-186,:222-229`).
- Assigned at delegation time; included in response `replay_metadata`.
- **Proposed scope: per scena execution** (matches the run_id-scoped
  persistence precedent, `scena_executor.py:823-885`). **Ruled (DR-1,
  2026-09-29): per scena execution** — the proposed option (i) is adopted;
  per-hub-lifetime is rejected.

### 9.4 Identity consumers

Response `replay_metadata`; bounded-asset referencing under the scena seal
(X.8.1.N, `chorais/chorais/scena/execution_envelope.py:127-137`).

### 9.5 Guard (regression protection)

Two fresh hubs + identical logical inputs ⇒ identical delegation identity
(extends the approved fresh-hub guard pattern). Plus a replay
non-re-delegation assertion: replay consumes recorded artefacts and never
re-delegates (D-7).

### 9.6 Failure semantics

Identity computation failure ⇒ **delegation fails loudly** — no silent
fallback, no default identity (M-S9: preserve, canonicalise, or fail).

---

## 10. Out of Scope (carried forward — unchanged)

No cognition-internals redesign · no provider redesign · no runtime redesign ·
no orchestration deletion · no cognition deletion · no contract rewrites · no
new IR types · no canonicality reassignments · no EE-1.0 changes (M-S8) · no
round-trip enforcement (C-Q6) · no Batch O determinism programme · no NATOS
internal adoption by any authority (Q-M4-1 clarification).

---

## 11. Awaiting

1. **Tech-lead review of this Implementation Readiness Package.**
2. Implementation-mode directive specifying: scope · mutation authority ·
   success criteria · rollback criteria · validation requirements.
3. **D-8 final ratification** during implementation review (§9), including the
   delegation-counter scope open point (§9.3).
4. M.4 remains **OPEN**; design mode remains active until the directive lands.
   M.4 is not closed by this package.

> **Update (2026-09-29):** items 1 and 3 are RESOLVED — the readiness package
> was ACCEPTED and D-8 was FULLY RATIFIED (DR-1 APPROVED; counter scope per
> scena execution). Item 2 remains: the implementation-mode directive (to
> carry the DR-3 result destination and DR-2 governance expectations). Item 4
> stands.

---

## References

`docs/adr/ADR-0092-ownership-boundaries-and-cognition-delegation.md` ·
`docs/design/cognition/delegation-boundary-design.md` (ruled; §17 ruling
record) · session log §16.4–§16.6
(`conversation_history/HITL-3/Batch-M/session-log.md`) · runtime anchors as
cited per section (`chorais/chorais/runtime/…`, `chorais/chorais/execution/…`,
`chorais/chorais/scena/…`) · cognition anchors as cited per section
(`cognition/…`) · NATOS/Batch F anchors (`chorais/chorais/natos/`,
`sdk/…`, `conversation_history/HITL-3-BATCH-F-SESSION-LOG.md`).

## 12. Amendment Record — M.4.2 Review Rulings (tech lead, 2026-09-29)

The M.4.2 review rulings (session log §16.9; design-package §18) amend this
plan. The readiness package is treated as the working implementation plan —
accepted through refinement rather than a separate ratification act — and
final plan ratification now rests with the implementation-mode directive.

| Stage | Amendment | Ruling |
|---|---|---|
| S1 Contract family + packaging | Unchanged; sole approved creation (`cognition/delegation/contracts.py`) reaffirmed; packaging fix retained | R12 |
| S2 NATOS delegation kinds | **V1-only**: extend `chorais/chorais/natos/natos_envelope.py`; V2 untouched; no V3; no second delegation representation | R1 |
| S3 Chorais seam wiring | Unchanged in scope; registry resolution explicitly **activate, not replace** (`cognition/registry/resolve.py` runtime-hub preference) | R5 (D-1 unchanged) |
| S4 Determinism identity lifecycle | Unchanged; **gated on D-8 final ratification** (PROVISIONALLY APPROVED); counter-scope open point carried as decision request DR-1 | D-8 |
| S5 Pseudo-envelope retirement | **Sequencing amended**: Mode B CLI uplift first; `cognition_commands.py`/`cognition_integration.py` undergo CLI integration review before retirement; `execution_integration.py` remains a valid target subject to review; CLI files NOT retired (R6) | R9, R6 |
| S6 Renderer query wiring | **Pulled forward into M.4** (bridge-completion repair; early position after S3 for bridge demonstrability) | R10 |
| S7 Mode B CLI uplift (NEW) | Uplift `chorais/cli/cognition_commands.py` + `cognition_integration.py`, wire into the cognition engine, register in standard CLI setup; shared execution core with Mode A; thin runtime-backed command | R6, R7, R8 |
| S8 Provider invoker authority retirement (NEW) | `cognition/invocation/provider_invoker.py` shall NOT become the provider-execution authority for delegation; CEIT-1.8/1.9 deterministic discipline may be reused; retire authority, preserve discipline; Chorais runtime owns provider execution | R2, R3 |

Standing constraints unchanged: M-S7 (closed for code until directive), M-S8,
M-S9, M-S10, C-Q1/AF-6, C-Q6, Q-M4-1 Option C, D-1…D-10 as ruled, and the
binding principle R12 (mutation > extension > creation). Delegation policy
consulted, not re-created (R4). Final sequencing proposal and decision
requests (DR-1…DR-3): `m4-implementation-authorisation-package.md`.

**Update (2026-09-29):** DR-1 APPROVED — **D-8 FULLY RATIFIED**; counter
scope **per scena execution**; S4's ratification gate is lifted. S7
clarification binds the uplift: extract command ownership, CLI semantics and
CLI alignment patterns; do not preserve fabricated handlers, fabricated
traces, fabricated registry output, or fabricated replay paths. DR-2/DR-3
remain directive inputs (DR-2 acknowledged via package acceptance; DR-3 to
be specified by the directive — proposal on file:
`tests/results/HITL-3/Batch-M/testsuite-M4.json`).

**Standing rule (2026-09-29):** the M.4.2 ownership review is
**authoritative** — the implementation phase may not reopen ownership
decisions; friction is resolved by **extending the authoritative owner**;
any new ownership surface requires a **fresh tech-lead ruling**, with
frictions and required clarifications raised to the tech lead at the point
of friction. The ruled creation `cognition/delegation/contracts.py` stands
(M.4.2 proof by elimination; D-3; R12). Friction candidates and their
pre-dispositions: authorisation package §7.

---

**Prepared By:** Zed (GC)
**For:** Calum (figurativelycthulhu, tech lead)
**Scope:** HITL-3 Batch M — M.4.1 Implementation Readiness Package (DESIGN MODE)