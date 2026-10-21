# ADR Preparation Material — Unified Stage & Action Semantic Contract

**Status of this artefact:** PREPARATION MATERIAL — **PROPOSED, NOT RATIFIED.** Not an ADR. Held in the ECOS-A tranche record directory pending authority approval for submission to `docs/adr/` (approval-gated; DECOR exit expectation 1; authority Q13). Number is provisional — assigned at submission.

**FILED 2026-10-15** as `docs/adr/ADR-0094-unified-stage-action-semantic-contract.md` (README index updated). Authority approval: submission-candidate approval + Open Items 1–2 rulings + sequencing ruling of 2026-10-15 (session-log §6, "ADR-0094 Authority & Filing").

**Prepared by:** WU-2, ECOS-A, 2026-10-15 · **Design basis:** `WU2-SEMANTIC-CONTRACT-DRAFT.md` · **Evidence basis:** `WU1-SEMANTIC-MODEL-SURVEY.md` (40-fork register)
**Authority rulings consumed:** G1–G6 (session-log §6)

---

## Provisional title / filename

`ADR-0094-unified-stage-action-semantic-contract.md` *(provisional number; assign at submission)*

## Status line for the submitted ADR

```text
Status: PROPOSED → (authority gate) → ACCEPTED
Supersedes: nothing (this ADR binds; it does not replace ADR-0074/0077/0078 — it consumes them)
Consumes/binds: ADR-0074 (runtime spine), ADR-0077 (IR v2 posture), ADR-0078 (ratification precondition),
                ADR-0058 (run lifecycle), ADR-0089 (timeout units), CDC (concurrency determinism),
                X.8.9.6 evaluator envelope spec, X.8.9.8 canonical runtime continuity contract
```

---

## DRAFT ADR TEXT (verbatim submission candidate)

### Context

Chorais execution semantics are forked across surfaces. A 2026-10-15 survey (ECOS-A WU-1, `WU1-SEMANTIC-MODEL-SURVEY.md`) registered **40 semantic forks** across stage (S1–S10), action (A1–A9), tool invocation (T1–T8), orchestration (O1–O7), and cross-cutting (X1–X6) concerns. Material examples: five-plus closed stage-kind vocabularies (S1); a documented authority conflict between ADR-0074 and the X.11 wiring blueprint over the v1/v2 runtime spine (S2); transition kinds renamed three times with a dead canonical mapping and a live legality-validation defect (A2/A3); four provider-invocation paths with three fallback policies (T1/T2); four orchestration stacks plus a planner/scheduler split-brain (O1/O2); a lossy, non-authoritative pipeline_v2 shadow of the IR (X1).

Per-surface forks make the execution surfaces un-consumable by a single contract: lowering and runtime cannot both consume one semantic model while each surface re-derives its own.

### Decision

Adopt the **Unified Stage & Action Semantic Contract** (full normative text: `WU2-SEMANTIC-CONTRACT-DRAFT.md`, which this ADR binds as its normative annex):

1. **Four layer-anchors, one authority each:** semantic model = `chord/ir/types.py` (per authority ruling G2); canonical scena = `scena/canonical.py`; executable model = `rt/hydration.py` + v2 planner types (per G1); execution spine = `RuntimeLoopV2` (per ADR-0074 and G1: where an ADR and an architecture blueprint disagree, the ADR wins).
2. **Two-axis stage descriptor** — semantic category `{provider, memory, persona, cluster, tool, custom}` (intent) × execution shape `{prompt, tool_call, decision, composite, terminal, error}` (mechanics) — replacing every overloaded stage "kind" vocabulary; pipeline phases are `OrchestratorPhase`, not stage kinds.
3. **Closed invocation-kind vocabulary** `{tool, persona, cluster, memory, custom}` (per G3). Provider selection is out-of-band **binding material** (capability resolution via RegistryHub, unify-first-extend-second); action semantics and provider-binding semantics are separate contract concerns joined only by capability resolution.
4. **One transition vocabulary, one mapping, applied once** — authored `{goto, when, on_error, default}` → canonical predicates `{always, conditional, error}` at L2 canonicalisation, with the priority/default rules and the edge-kind legality matrix defined in the contract (fixing the A3 legality defect).
5. **One dispatch route and one recovery policy for tool invocation** — `DefaultToolInvoker` + `tool_governance` hot path; `RecoveryEngineV2` sole fallback authority; MCP homed in `rt/mcp/`; capability envelope wired into executor preflight; policy layering: capability contract (scena) / policy (plan) / recovery (execution).
6. **Three named orchestration concerns** — StageNavigation, CapabilityRouting, DistributedPlacement — with one `RoutePlan` vocabulary and the v2-outcome→`EdgeType` projection defined in the contract; the CEIT-2.7.1 planner/scheduler duplication merges (proposal R11).
7. **One external semantic contract, multiple internal implementations** (G5): sutarti internals converge at `sutarti_bridge`; the bridge surface speaks this contract.
8. **Determinism posture:** authored `source_order` threaded to canonical index; logical tick is the only hashed time (CDC CI-2); digest-chain state advance (`StateTransitionEngineV2`) is canonical; total, closed mappings everywhere.

### Dispositions (proposals bound by this ADR upon acceptance; none enacted before)

R1 Retire `scena/compiled.ExecutionPlan` · R2 Merge the two ExpandedScena models · R3 Retire the routing `ExecutionPlan` name collision · R4 Retain v1 loop types as adapters during convergence · R5 Adapt transition-legality validation to the edge-kind matrix · R6 Retire the `never` predicate value · R7/R8 Merge provider-invocation paths and fallback policies into the hot path/`RecoveryEngineV2` · R9 Wire `build_scena_execution_envelope` into preflight · R10 Merge MCP branching into `rt/mcp/` · R11 Merge the split-brain planner/scheduler · R12 Adapt `sutarti/scena_ir` rules to the bridge-external surface.

### Consequences

- **Positive:** a single consumable semantic contract for lowering and runtime (ECOS-A closure criterion); fork register S/A/T/O/X closes per the WU-2 traceability table (all 40 mapped); provider-intent/deployment separation becomes enforceable; determinism hashes gain a single definition surface.
- **Costs/risks:** adapter period while v1 paths converge (suite must stay green throughout — authority Q8 clause); implementation work is deferred to later ECOS WUs and is **not** authorised by this ADR's acceptance alone; grammar-adjacent defects (AsBlock, phantom `input`, raising fidelity) are explicitly **out of scope** (G4) and remain future authority events.
- **Preconditions still open at acceptance:** ADR-0078 ratification package (lossless v2 types, vocabulary convergence, merge capability, round-trip matrix, digest surfaces) per G2; X.11 blueprint correction via its own approval gate (S2 correction item).

### Alternatives considered

- **v1 as the spine** (X.11 blueprint reading): rejected — contradicts ADR-0074; G1 fixes authority with the ADR.
- **pipeline_v2 types as the semantic model**: rejected — lossy (X1) and non-authoritative until ADR-0078 ratifies (G2); v2 convergence is a precondition, not a starting point.
- **`provider` as an invocation kind**: rejected per G3 — a provider is where execution happens, not what semantic action occurs; mixing intent with deployment re-creates the fork it purports to close.
- **Sutarti dialect recognition**: rejected absent explicit future authority (G5) — one external contract, multiple internal implementations.

### Conformance (how compliance is evidenced)

1. Layer-boundary vocabulary checks (kinds, predicates, ordering keys, hash inputs) assert single-vocabulary conformance on the reference corpus and golden fixtures.
2. L1→L2→L3 derivation is total: no field, kind, or ordering at L3 without an L1 provenance rule.
3. Suite green at every landing; failures raised and surfaced immediately.
4. xm8 pins and the HITL-3 five-fixture sentinel unchanged; any touch is a separate authority event.

### Open questions (for the accepting authority)

1. `default`-edge priority semantics as drafted (lowest-priority unconditional fallback; single `always`-class edge per priority class).
2. `provider` *stage category* retention (distinct from the G3 invocation-kind ruling).
3. Numbering and submission timing relative to the ADR-0078 ratification package.

---

## Submission checklist (for the approval gate)

- [x] Authority review of this draft and the normative annex (`WU2-SEMANTIC-CONTRACT-DRAFT.md`) — completed 2026-10-15 (submission-candidate approval + Open Items 1–2 rulings)
- [x] Provisional number confirmed against `docs/adr/` sequence — ADR-0094 (dir topped out at three 0093-variants)
- [x] `docs/adr/` write performed only after explicit approval (protected area) — filed 2026-10-15
- [ ] X.11 blueprint correction item filed separately (approval-gated; not part of this submission) — OPEN, S2 correction item
- [ ] ADR-0078 ratification package tracked as its own submission (G2) — OPEN, sequenced next per authority ruling

*End of ADR preparation material. Proposed only — ratification occurs solely through the recorded authority gate.*