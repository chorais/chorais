# AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01

Formal WS3-A implementation commission. Prepared by Zed as a draft under §18 of AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01 (draft committed at `de8b85b0`), incorporating the Authority's GOV-1 determination of 14 December 2026 (MVP-GOV1-01; recorded verbatim at `MVP-GOV1-01-RESOLUTION-LOCUS-DETERMINATION-AND-DESIGNATION-01.md`, same directory), and **ISSUED by the Authority decision of 14 December 2026** ("I would now issue the prepared WS3-A implementation commission, incorporating this GOV-1 determination"). Append-only programme-history record; no alteration to prior accepted evidence.

---

AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01
Authority Commission: Stage-1 Binding Producers, Qualified Reference Resolution and Invocation Loud-Failure Realisation

Authority: figurativelycthulhu
Executor: Zed
Programme: Chorais MVP Execution Realisation
Tranche: CHORAIS-MVP-ER-01
Workstream: WS-3 Stage 1 (WS3-A), Reference Resolution
Parent ratification: AUTHORITY-CHORAIS-MVP-ER-01-WS3-DESIGN-ACCEPTANCE-AND-ARCHITECTURE-RATIFICATION-01
Governance determination: MVP-GOV1-01 (Binding-Level Governance and Admission) — APPROVE WITH CONDITIONS
Classification: Bounded implementation commission
Status: ISSUED (Authority decision of 14 December 2026)
Implementation authority: Bounded to the Stage-1 scope in §3

## 1. Purpose

The Authority commissions WS3-A, Stage 1 of the ratified four-stage WS-3 sequence, to resolve C-8a (Invocation Reference Resolution) through the ratified canonical binding contract.

WS3-A SHALL establish:

Binding producers for the ratified author-facing roots.
Invocation argument resolution through one canonical contract.
Loud, attributable failure for unavailable, unknown, ambiguous or prohibited references.
Hosted-input carriage as the `inputs.` source (AD-16).
Binding provenance attributable to value origin.
Reserved-key protection (B-G-1) before any stage-binding exposure.

WS3-A SHALL NOT implement join-result binding (Stage 2), interpolator filter chains (Stage 3) or memory integration (Stage 4) beyond what the shared resolution locus necessarily requires.

## 2. C-8a determination carried (instrument §4, AD-2)

An interpolation-marker string is a reference requiring resolution; a reference SHALL NOT silently become a literal argument because its target is unavailable. The WS-1 accepted silent `${...}` serialisation behaviour is superseded for WS-3 invocation-binding consumption (narrow EBC-1A evolution; WS-1 acceptance not retrospectively invalidated). Both silent-serialisation surfaces — `chorais/scena/ast.py` and `chorais/runtime/hydration.py` — SHALL be treated consistently; no alternative silent fallback. Loud diagnostics required before the dependent tool or memory operation executes for: unknown binding root; unknown reference path; unavailable value; prohibited value access; invalid type conversion; failed interpolation. AD-3/AD-4: no escape syntax, no optional-absence syntax — unsupported literal-marker intent receives an explicit diagnostic; absence remains loud.

## 3. Implementation scope (per the Authority's commissioning posture)

1. C-8a reference resolution.
2. Binding-producer wiring.
3. The five qualified roots (`inputs.` / `stages.` / `joins.` / `memory.` / `error.`) as the canonical binding model. Stage 1 authoritatively populates `inputs.` (hosted-input channel per AD-16) and `error.` (existing attributable error information), and `stages.` only in its protected, B-G-1-corrected form for stage outputs already existing in the baseline; `joins.` and `memory.` consume the same resolution locus but their authoritative population belongs to Stages 2 and 4 respectively and SHALL NOT be invented in WS3-A.
4. Explicit unresolved-reference diagnostics (the six §4.2 loud-failure conditions).
5. Hosted-input carriage: `inputs.` bindings sourced from the verified `initial_payload` chain (`chord/bootstrap/run_chord.py:473–518` → `stage_executor.py:1096–1097`), subject to explicit source and scope validation per AD-16.
6. Binding provenance: binding origin attributable (R5), distinguishing compile-time from runtime consumption surfaces (§7.2).
7. B-G-1 reserved-key protection: `_policy_state`, `__last_error__` and analogous internal keys SHALL NOT become author-facing bindings; the correction must preserve internal runtime and governance functionality (§11.1).
8. System Probe SP-A1..SP-A4 end-to-end validation.

## 4. MVP-GOV1-01 governance determination (binding conditions)

The Authority APPROVES the canonical resolution locus as the host of binding-source eligibility enforcement, consuming `_effective_governance_metadata` (`chorais/runtime/stage_executor.py:1718–1726`), WITH the following binding conditions:

- GC1: No new governance authority may be invented by the resolver.
- GC2: Existing memory-operation preflight remains authoritative.
- GC3: Existing tool-invocation governance remains authoritative.
- GC4: Binding resolution must not bypass either enforcement boundary.
- GC5: Prohibited references must fail before the dependent operation executes.
- GC6: Refusal evidence must identify the source root, requested path, consuming stage and governing decision.
- GC7: Reserved runtime keys must remain inaccessible through author-facing bindings.
- GC8: Missing or unavailable governance context must fail closed where authorisation is required.

Existing enforcement boundaries preserved: memory-operation preflight (`_governance_preflight` → `memory_governance.validate_request`, `stage_executor.py:1244–1270`) and tool-invocation governance (`tool_invoker.py:164–170`, allow/deny from `context.governanceMetadata`, `tool_governance.py:72–115`). WS3-A SHALL NOT introduce an independent binding-governance authority (AD-12 §10.2).

## 5. Permitted implementation surfaces

Governed by D12 §3 (verified pinned-surface exposure) and D12 §4 classification discipline. Every pinned-surface modification becomes a new interim ledger row (or extends existing rows 1–2) with attribution to this commission, under the §6.3 gate reconciliation of the transition disposition and ratification §14.

| Surface | Pinned? | WS3-A role |
|---|---|---|
| `chorais/runtime/stage_executor.py` (`_resolve_binding` `:1081–1114`, `_lookup_path` `:1895–1906`, `_extract_binding_error` `:1906–1910`, `_effective_governance_metadata` `:1718–1726`) | PINNED | Canonical resolution contract; loud failure; reserved-key read admission; approved MVP-GOV1-01 enforcement host |
| `chorais/scena/ast.py` (`:57–97`) | PINNED | Silent-serialisation surface 1 → loud treatment |
| `chorais/runtime/hydration.py` (`:97–120`) | UNPINNED | Silent-serialisation surface 2 → loud treatment (no XM8 cost; disclosed in evidence) |
| `chorais/runtime/runtime_classes.py` (`:29–49` frozen trace vocabulary) | PINNED | Binding-provenance events only if the frozen vocabulary permits; extension requires explicit disclosure |
| `chorais/runtime/runtime_loop.py` | PINNED (drift row 1) | Only if provenance or root exposure requires it; extends existing row 1 |
| `chord/bootstrap/assembly_lowering.py` (`:208`, sole `input_bindings` producer site) | UNPINNED | Binding-spec producers (no XM8 cost) |
| `chorais/runtime/context_builder.py` | PINNED | Only if scope sourcing requires it |
| New WS3-A modules | n/a | Preferred shape where functionally equivalent (D12 §4 design guidance) |

Compile-time assembly interpolation (`chord/ir/effective_builder.py`, `chord/ir/builder.py`) is NOT in WS3-A scope (§7.2: existing assembly-scoped compile-time behaviour unchanged).

## 6. Exclusions (instrument §17 + standing pauses)

No grammar or parser changes; no AST or EffectiveIR schema changes; no new interpolation syntax; no new filters (AD-8); no predicate carriage (AD-14); no `with` repurposing (AD-15); no declared bindings (AD-17); no new memory backends or namespaces (AD-9); no `joins.`/`memory.` authoritative population (Stages 2/4); no System Probe extension (SP-X2 awaits its separate bounded commission per AD-10); no XM8 manifest modification or re-freeze; no aggregate-body execution mechanism (AD-6); no WS-5 opening; no remote push; no closure of C-8a or C-8b (closure follows accepted evidence, by Authority determination).

## 7. Acceptance matrix

Populations C8A (10), SP-A (4) and GOV1 (10), per ratification §13, D10, and the MVP-GOV1-01 determination. C8A-01..06 carry the earlier WS3-C8A-01..06 requirements, extended not superseded.

### C8A — reference resolution

| ID | Scenario | Required outcome |
|---|---|---|
| C8A-01 | Valid composition input | Correct value consumed |
| C8A-02 | Unknown reference | Explicit failure |
| C8A-03 | Intentional literal | Preserved unchanged |
| C8A-04 | Multiple possible bindings | Explicit precedence or ambiguity |
| C8A-05 | Typed argument | Type preserved |
| C8A-06 | Replay | Binding source attributable |
| C8A-07 | Missing optional value | Contract-defined absence — loud by default per AD-4 (no implicit null/empty/fallback) |
| C8A-08 | Prohibited reference | Governance refusal |
| C8A-09 | Reference used in tool arguments | Actual value reaches provider |
| C8A-10 | Invalid field path | Actionable diagnostic |

### SP-A — System Probe conformance

| ID | Scenario | Required outcome |
|---|---|---|
| SP-A1 | Input to tool (`greet`) | The shell subprocess receives the resolved value, not an unresolved interpolation token |
| SP-A2 | Tool output to tool input (`system_name` → `greet`) | The second subprocess receives the actual first result |
| SP-A3 | Invalid reference | Explicit failure before the dependent tool executes |
| SP-A4 | Literal preservation | Intentionally literal interpolation-like string remains literal under an explicit authoring contract |

### GOV1 — MVP-GOV1-01 binding-level governance

| ID | Required outcome |
|---|---|
| GOV1-01 | Authorised input reference resolves |
| GOV1-02 | Prohibited binding source is refused |
| GOV1-03 | Reserved runtime key cannot be accessed |
| GOV1-04 | Refusal prevents dependent System Probe execution |
| GOV1-05 | Memory reference preserves existing preflight |
| GOV1-06 | Tool invocation preserves existing governance |
| GOV1-07 | Refusal provenance is attributable (source root, requested path, consuming stage, governing decision) |
| GOV1-08 | Missing required authority fails closed |
| GOV1-09 | No competing governance mechanism introduced |
| GOV1-10 | Existing governance regressions remain green |

Evidence standard (ratification §13.1): every claimed capability demonstrated through Chord source → Parser → AST → IR → EffectiveIR → Materialisation → Runtime consumption → Observable result, using real System Probe subprocess invocation; component-only tests insufficient. Fixtures: representative `.chord` fixtures for every new supported behaviour; `chord-sanity-all` green against the 106-fixture baseline. Regression (§13.3): WS-1 System Probe conformance, WS-4 parallelism, aggregate-strategy conformance, existing memory governance, parser/lowering tests, full unit regression (10,262/12 baseline) — no existing acceptance test weakened.

## 8. Gates

- Gates WS3-G1..G3, G5, G7–G11 (ratification §14): one coherent binding model; authoring clarity; C-8a integrity; interpolator compatibility of the shared locus; System Probe end-to-end proof; language preservation; governance and replay; preservation (interim XM8 treatment per modified pinned surface); implementation readiness.
- **Gate MVP-GOV1-01: SATISFIED BY DETERMINATION** — the canonical resolution locus is approved with binding conditions GC1–GC8 and acceptance tests GOV1-01..10. The conditions are implementation constraints, not optional guidance.
- **Gate B-G-1 (§11.1)**: reserved-key protection demonstrated before any stage-binding exposure is accepted.

## 9. Stop conditions

The Executor SHALL stop and return to the Authority if:

1. Any §16 precondition fails at implementation time.
2. The approved MVP-GOV1-01 locus cannot honour conditions GC1–GC8 (in particular GC5/GC8: pre-consumer failure and fail-closed behaviour) without inventing new governance authority or bypassing an existing boundary.
3. The B-G-1 correction cannot preserve internal runtime/governance functionality.
4. Implementation requires grammar, parser, AST or EffectiveIR schema changes.
5. Any XM8 drift arises without an authorised ledger row (§6.2 of the transition disposition: stop-and-return).
6. Any required change exceeds this commission's scope.
7. Any existing acceptance test would need weakening.

## 10. Deliverables

D1: Implementation record with per-surface modification log and pinned-surface digest before/after.
D2: Interim XM8 ledger rows (new/extended) with attribution to this commission.
D3: C8A-01..10 acceptance evidence (Chord-source, end-to-end).
D4: SP-A1..A4 System Probe conformance evidence.
D5: MVP-GOV1-01 implementation note (approved locus, GC1–GC8 honouring, refusal-evidence format, GOV1-01..10 results).
D6: B-G-1 reserved-key protection evidence.
D7: Loud-serialisation before/after evidence for both surfaces (including negative-path: no silent `${...}` carriage remains for invocation binding).
D8: Regression record (sanity 106/106; targeted; full unit 10,262/12; lockdown reconciled by exact path and digest).
D9: Residual-concern disposition and recommendation (accept / accept with conditions / return for reanalysis / blocked).

## 11. Final determination required

Acceptance of WS3-A, closure of C-8a, and authorisation of the Stage-2 (WS3-B) commission each remain separate Authority determinations. Nothing in this commission closes a concern or opens a workstream. WS3-B/C/D are NOT authorised by this instrument. WS-5 remains unopened. The interim XM8 ledger continues to track every authorised pinned-surface change; the consolidated re-freeze remains deferred until WS-3 completion.

Sign-off

Authority: figurativelycthulhu
Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3A-REFERENCE-RESOLUTION-IMPLEMENTATION-01
Status: ISSUED
Implementation: STAGE-1 SCOPE ONLY
Governance: MVP-GOV1-01 APPROVED WITH CONDITIONS (GC1–GC8, GOV1-01..10)

End of Authority Commission.
