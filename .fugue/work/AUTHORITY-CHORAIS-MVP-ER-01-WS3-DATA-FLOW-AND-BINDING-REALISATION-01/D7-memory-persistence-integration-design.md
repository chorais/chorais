# D7 — Memory and Persistence Integration Design (WS3-D)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D7 (§13) — WS3-D: Memory and Persistence
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input — no implementation authorised
**Evidence base:** D1 gap register; investigations A/B/C (same directory); direct read-only code reads this session (file:line cited).

## 1. The five notions, distinguished

**Verified.** The commission's five conceptual categories map onto the three storage notions of [C §2] with no new runtime objects proposed:

| Notion | Runtime reality | Machinery | Family |
|---|---|---|---|
| **Execution-local values** | `RuntimeState` bookkeeping — `accumulated_outputs`, `stage_locals`, `memory_deltas` (`chorais/runtime/runtime_classes.py:465-475`) | The binding sources `accumulated_outputs` / `stage_locals` (`stage_executor.py:1098-1101`) | Notion 1 — **not memory** [C §2.1] |
| **Composition-scoped values** (durable across the composition's execution) | Family A execution memory: stage-executor scope store with fixed scopes (`chorais/runtime/memory_adapter.py:68-113`, seeded `:74-79`) and the persona-path `ExecutionContext.memory_state` buffer (`chorais/memory/runtime.py:84-156`) | Governed binding ops `memory_read/search/write/delete` (`stage_executor.py:1106-1113` → `_memory_operation` `:1223-1349`) | Notion 2 — Family A |
| **Durable memory** (persists beyond the execution) | Family B provider memory: `MemoryBackend` protocol, `MemoryRuntime` façade, write pipeline, `MemoryBoundary` (`chorais/memory/`, [C §1]) | Pipeline admission (`write_pipeline.py:178-199`); boundary promotion (`boundary.py:674, :706`) | Notion 3 — Family B |
| **Retrieved memory** | Values returned by a `memory_read`/`memory_search` binding op, normalised into binding payloads (`_memory_binding_payload`, `stage_executor.py:1547-1582`) and consumed as bound values downstream | The same Family A op pipeline; retrieved values become execution-local bindings at consumption | Crossing 2→1 (admitted read) |
| **Knowledge admission** | Two distinct admission contracts: Family A per-operation governance (`chorais/runtime/memory_governance.py:61-127`) and Family B declaration-time pipeline admission (Policy → Capability → Size, `allowed_sources` provenance gate, `write_pipeline.py:68-199`) | Verified per [C §1, §5] | Must not be merged (R-8, D1 §4.1) |

**Interpretation (labelled).** Retrieved memory is not a fourth store: a retrieved value leaves memory's admission regime the moment the binding payload is sanitised and becomes an execution-local value, subject thereafter to the ordinary binding-level rules of D2 (including the GOV-1 binding-admission question reserved to D11). Naming this crossing explicitly is what prevents the classic drift failure of treating a retrieved value as if it were still governed memory, or conversely treating execution-local state as if it were memory (R-8).

## 2. The design consumes existing memory contracts — no competing architecture

**Verified.** WS-3 introduces no new memory architecture, no new stores, and no new admission contract. The design's only memory surface is the D2 `memory.` author-facing root mapped onto machinery that already exists and is governed:

- **Family A (execution memory)** — the sole surface for WS-3 authoring. Binding sources `memory_read` / `memory_search` / `memory_write` / `memory_delete` are dispatched by `_resolve_binding` (`chorais/runtime/stage_executor.py:1106-1113`), executed through `_memory_operation` (`:1223-1349`) in preflight → adapter → postflight order, and governed per operation by `DefaultMemoryGovernanceEnforcer.validate_request` (`chorais/runtime/memory_governance.py:61-127`: scope allow/deny `:74-79`, per-scope operation permissions `:81-85`, sensitive-pattern blocking `:92-94`, retention-flag requirement `:96-98`, per-stage rate limit `:100-106`, redaction `:108-110`).
- **Family B (durable/provider memory)** — reached only through the existing durable contracts; the sole execution→durable crossing remains `MemoryBoundary.promote` (`chorais/memory/boundary.py:674, :706`, ADR-0110) [C §1, §2].
- This preserves R-8 (two families, two admission contracts, never merged — D1 §4.1; [C §1 interpretation]) and ADR-0107's one-way runtime→memory dependency.

## 3. The D2 `memory.` root mapped onto Family A

**Verified.** D2 §1's Memory row (`memory.<scope>.<key>`, loud governed refusal or loud missing-scope) lowers onto exactly the four binding sources above:

| D2 reference form | Binding source | Semantics (verified) |
|---|---|---|
| `memory.<scope>.<key>` (read) | `memory_read` (`stage_executor.py:1116-1136`) | Governed read; payload normalised to `{"scope", "records"}` (`:1547-1562`) |
| `memory.<scope>.<query>` (search) | `memory_search` (`:1138-1158`) | Governed search; `{"scope", "matches"}` (`:1564-1569`) |
| `memory.<scope>.<key> = value` (write) | `memory_write` (`:1160-1199`) | Governed write; nested binding values resolved before write (`:1176-1188`); acknowledgement payload `{"scope", "key", "acknowledged", "metadata"}` (`:1571-1580`) |
| delete | `memory_delete` (`:1201-1221`) | Governed delete; requires key |

**Verified.** The scope vocabulary is fixed: `short_term` / `long_term` / `persona` / `session`, seeded in `InMemoryBackend` (`chorais/runtime/memory_adapter.py:74-79`), fixed by ADR-0108 (new scopes require a governance-model extension; [C §1, §4]). The author-facing root exposes exactly this vocabulary — no new scope names, no namespaces (see §8). Scope declarations already flow from authored scena content: `memory_scopes` metadata → `RuntimeContext.memory_registry` (`chorais/runtime/context_builder.py:220-251`), with the loud fail-closed check `missing memory scope: …` (`:237-241`, ChordIRError).

**Interpretation (labelled).** Under D2 R2, the root is always named, so a memory reference cannot silently fall back to another value source; under R6/R8, refusal is attributed (the `__binding_error__` carrier, `stage_executor.py:1253-1270, 1301, 1325`) and provenance rides the memory event family plus the D4 §4 binding-provenance surface (`origin.kind: "memory"`).

## 4. GAP-A9 disposition (recommendation — not authorised)

**Verified.** `: memory` anchors and kind-`memory` invocations are admitted by grammar/builder — the IR builder accepts invocation kind `"memory"` (`chord/ir/builder.py:1368-1372`) and parses `memory{}` blocks into `MemoryConfigIR` (`:779-782`) — but are never executed: the stage-type dispatch has no memory branch (`stage_executor.py:193-215` → `runtime.stage.unsupported_stage_type` fallback `:209-215`), and non-tool invocation rows inside tool/parallel stages are refused loudly before dispatch (`runtime.stage.invocations_unexecuted`, `stage_executor.py:330-360` and `:515-551`). The only realised consumption of memory *naming* today is scope validation at materialisation (`context_builder.py:228-241`) and scope auto-discovery (`:242-251`). Memory operations execute only through binding sources (`:1106-1113`), which are currently dead on the scena pathway because no producer lowers bindings (GAP-A2, D1 §3).

**Recommended disposition (class A — no grammar change).** Keep the invocation-form loud refusal exactly as it stands: a `: memory` anchor or kind-`memory` row produces a typed, attributable `runtime.stage.unsupported_stage_type` / `runtime.stage.invocations_unexecuted` diagnostic, consistent with the EBC-1 rule 7 posture already ratified in WS-1. Prefer **binding-form operations**: authored `memory.<scope>.<key>` references lower to `memory_read/search/write/delete` binding specs through the same producer sites D4 §2.2 specifies for other roots — one lowering mechanism, no second dispatch path, no grammar change (class A, D1 §3). This also satisfies the WS-1 EBC-1 rule 6/7 inheritance: refusal stays loud for the form that is not executable, and the executable form inherits governance rather than bypassing it. Any future decision to give invocation-form memory operations live dispatch would be a new Authority act (it reopens GAP-A9 and the frozen stage-type dispatch), and is explicitly out of this design.

## 5. MEM-L1 disposition — with a material discrepancy against the handoff

**Verified (own read).** The FC-003B declaration-config pathway exists exactly as described: `_memory_declaration_config` at `chorais/memory/runtime.py:310-340` consumes `memory_context.memory_declarations`, merges declaration `config` for the resolved backend (sorted alias order), and returns provenance origin `declaration:<aliases>`. It is the realised L-1 substrate-partitioning channel ([C §3(b) row 1]).

**Verified (own read) — the handoff premise is stale.** The WS-1 L1 finding as carried into D1 (`memory {}` scena block *silently discarded* at materialisation, EBC-1 rule 1 violation; investigation C §1 "Chord visibility"; `ast.py:218-371 never reads it`) is **no longer true at repository HEAD**:

1. `ScenaAST.from_effective_ir` wires authored top-level `memory{}` blocks into the canonical `memory_scopes` metadata key (`chorais/scena/ast.py:620-628`), under the recorded EBC-1A D6 Area 1b remediation (`ast.py:16-20` header: "L1 effective-IR fields wired into runtime consumption (providers/memory/entry_stage) … none is silently discarded"), with recorded precedence (authored top-level block wins per key over `metadata{}`-embedded values, `:597-601`).
2. For assembly-shaped scenas (no inline stages), seeding is deliberately deferred to assembly lowering (ALPHA-DEMO:4 WP1), which writes `memory_scopes` from the same authored scena blocks (`chorais/chord/bootstrap/assembly_lowering.py:338-344, :486-490`) and refuses to clobber pre-existing values (`ast.py:603-610`).
3. The runtime consumes the result (`context_builder.py:220-251`) with the loud missing-scope gate (`:237-241`).

**Proposed disposition (recorded, not a wiring proposal).** MEM-L1 as stated is **remediated at HEAD**: the `memory{}` block is mapped to a runtime-consumable form at materialisation (EBC-1 rule 1 branch (a)), so no WS-3 wiring is required and the class-A "wire via FC-003B" proposal in the handoff is superseded. Two recorded clarifications close the gap register row honestly:

- **FC-003B is a different channel.** The declaration-config pathway (`memory/runtime.py:310-340`) carries *backend declaration config* (L-1 substrate partitioning — Redis prefix / Qdrant collection / SQLite db-file), not scope declarations. The `memory{}` → `memory_scopes` channel (`ast.py:620-628` → `context_builder.py:220-251`) is the scope-declaration pathway. The two are Compose-Never-Conflate layers ([C §3 interpretation]) and must not be conflated in future documents: if WS-3 ever needs authored durable-storage qualifiers, FC-003B is the correct realised instrument — but no WS-3 mandatory item requires it, and this design proposes none.
- **Residual observation for D11 (not a gap to close here):** the wiring is gated on inline-stage materialisation (`stage_rows`, `ast.py:620`); for assembly-shaped scenas the authored block reaches the runtime only through assembly lowering. This is a recorded, dispositioned design (`ast.py:603-610`), not silent loss — but D11 should confirm the ALPHA-DEMO:4 WP1 guard covers every scena shape before relying on it in acceptance probes.

Discrepancy recorded in §13.

## 6. B-G-4 disposition

**Verified.** `state.memory_deltas` (`chorais/runtime/runtime_classes.py:472`) is an ordered per-stage journal of memory operations — written by `_append_memory_delta` (`stage_executor.py:1884-1895`, called at `:1335-1340`; keyed per stage at `:88`), forked into participant states (`:696`), and surfaced on `RuntimeResult` (`runtime_loop.py:129-144`). No binding source reads it: the ten-source vocabulary (`stage_executor.py:1093-1113`) contains no `memory_deltas` source, and memory reads go through the adapter, not the delta log [B Area 1, Area (b) G-4].

**Disposition (recorded; Authority-reserved alternative noted).** The journal is an **internal evidence surface, not an author-facing value surface**. It exists to prove MEM-05/MEM-08 (per-operation provenance and deterministic retrieval evidence, §11) and to ride `RuntimeResult` for host consumption — that is its contract. It is deliberately not made a binding source: exposing the journal as a sixth binding source would create a second, ungoverned read channel for memory contents (the journal carries full request/result payloads, potentially pre-redaction values were it ever exposed without governance) and would expand the frozen binding-source vocabulary on a pinned file (`stage_executor.py`, XM8-pinned [C §7]). This is a disposition, not a gap: nothing in the WS-3 acceptance population requires journal access. Should the Authority later want author-visible operation history, that is a new binding-source + governance decision (ST-10-adjacent; class A mechanically, but a governance-model change), recorded here as available for a future Authority decision and out of WS-3 mandatory scope.

## 7. Durable persistence — only via the boundary

**Verified.** `MemoryBoundary.promote` (`chorais/memory/boundary.py:674, :706`) is the sole sanctioned execution→durable crossing (ADR-0110; [C §2, §3 proposed action]). The write pipeline (`write_pipeline.py:178-199`), reserved `chorais.*` metadata carriage (`boundary.py:65-131`), lifecycle transitions as events (`:182-194`), and identity carriage (ADR-0111) are all Operational-tier inherited machinery [C §3].

**Proposed action.** The WS-3 design states the persistence rule: **execution writes never write durable memory directly.** A `memory_write` binding op reaches only the Family A scope store through its governed pipeline; any promotion of a composition's values into durable memory is a boundary-mediated act under the existing pipeline admission and `allowed_sources` provenance gate. No WS-3 mechanism promotes execution values automatically: composition-scoped values stay composition-scoped unless a separate Authority-approved persistence construct exists. (The persona-path writeback's persistent queue remains a stub — `memory.writeback.persistent.stubbed`, `memory/runtime.py:149-156` [C §3(b)] — and is not revived by this design.)

## 8. Namespace verdict (mandatory — from investigation C §3-4)

**Verified and settled.** Namespaces do **not** apply to execution memory in any execution notion — scena, chorus, or assembly. ADR-0112 PF-MEM-002, verbatim (`docs/adr/ADR-0112-memory-space-topology.md:120-129`):

> "Memory spaces exist only within Provider Memory; Execution Memory contains scopes, not spaces, and remains Private, Execution-Bound, Non-Hierarchical — positioned outside the Provider Memory topology."

and, same passage: "'session' is a Family A scope name only; chorus is a governance scope, not a space owner." The hierarchy determination (`:130-133`) states "Execution Memory is not a hierarchy level" — the Authority explicitly accepted the amendment and rejected restoration. ADR-0108 excludes namespace/sharing policy definition from the Execution Memory contract outright [C §4].

Per notion: scena — Family A scopes only; the Scena Space (S-2) is a Provider Memory space owned by the declared scena construct, keyed by construct identity, not a namespace over execution memory. Chorus — a governance scope, never a space owner; chorus-level memory sharing would be governance over existing spaces (grants/visibility), never a namespace. Assembly — Assembly Space (S-3) exists only as a Provider Memory space owned by the declared assembly construct, per-source-attributed [C §4].

**Realisation status, stated honestly.** The three-layer Compose-Never-Conflate model (ADR-0112 `:151-157`: L-1 substrate partition → L-2 space names `space-kind:{owner-id}` → L-3 execution scope) is **ratified design but UNREALISED in code**: L-2 space names, grants, and composition resolution do not exist in code (ADR-0112 Context `:66-68`), and the ECOS-E 8E enforcement report found SQLite/Redis/Qdrant `retrieve()` silently ignore the namespace filter [C §3-4]. This document does **not** cite L-2 as realised behaviour; the only realised namespace conventions remain the persona-path `persona:{id}:{scope}` prefix and the `namespace:key` entry id ([C §1]), plus the realised L-1 declaration-config partitioning (§5).

**Distinguished from the open binding-namespace question.** This memory-namespace verdict is settled normatively and is not reopened here. The separate question of the *binding* namespace — whether the D2 five-root vocabulary (`inputs./stages./joins./memory./error.`) constitutes an approved binding namespace — remains open and reserved to the Authority under ST-10 ("no new binding namespace or precedence rule without explicit Authority approval", WS3-COMMISSIONING-INPUTS-01.md §6). The two namespace senses are never conflated: memory namespaces are settled (execution memory: no; durable memory: yes, per ADR-0112, L-2 unrealised); binding namespaces are open and Authority-gated (D4 §6.1 poses the ST-10 determination).

## 9. Governance and provenance inheritance

**Verified.** Memory binding ops inherit the existing governance pattern unchanged — no third governance mechanism is introduced (D2 R8; [C §5 proposed action]):

1. **Context-carried policy:** `context.governanceMetadata` feeds `DefaultMemoryGovernanceEnforcer.validate_request` (`memory_governance.py:61-127`); scope declarations arrive via `RuntimeContext.memory_registry` (`context_builder.py:220-251`).
2. **Preflight decision with retained refusal evidence:** `memory_governance_preflight` event (`stage_executor.py:1379-1390`); refusal returns `{"__binding_error__": error}` with the canonical error retained (`:1253-1270`) — refusal-before-execution, evidence-preserving (EBC-1 rule 6).
3. **Redaction both directions:** preflight payload normalisation/redaction (`memory_governance.py:108-110`) and postflight `sanitize_response` (`stage_executor.py:1304-1312`, `:1511-1545`).
4. **Events:** `memory_operation_start` / `memory_adapter_call` / `memory_operation_end` in preflight → adapter → postflight order (`:1235-1348`).

**Provenance per MEM-06/MEM-05:** every executed memory op appends its request/result record to `state.memory_deltas[stage_id]` (`:1335-1340`) and emits the structured event family — per-operation, attributable to stage and scope. The D4 §4 binding-provenance surface extends this to the consuming-reference level (`origin.kind: "memory"`, consuming stage, resolved type) without inventing a new event mechanism.

**Interpretation (labelled).** Because all governance inputs are context-carried, a WS-3 binding design adds no authored policy surface on the bootstrap path today ([C §5]); authored governance extensibility remains the L1 governance-carriage work (WS-7 sequencing per WS-1 §9), and this design depends on it for nothing mandatory.

## 10. Lattice integration

**Verified.** Lattice knowledge is out of WS-3 mandatory scope: WS-1's exclusion list records "no Lattice integration (WS-10)" and WS-1 D11 records Lattice as a separate realisation line [C §2, §6]. No WS-3 binding or memory design routes through Lattice constructs.

**Position (design input only):** integration of memory bindings with Lattice (e.g. retrieved-memory items carried into a lattice realisation line) is *desirable* and architecturally compatible — retrieved values are ordinary execution-local values under D2, so a Lattice consumer would consume them through the same binding model, not through a memory bypass — but it is **explicitly outside mandatory WS-3 acceptance** (commission §7) and requires its own Authority commission. Nothing in this document commits to it.

## 11. Acceptance mapping (MEM-01..08)

| Test | Contract element | Proving machinery (verified) | SP extension needed? |
|---|---|---|---|
| **MEM-01** store an authorised value | D2 `memory.` write form → `memory_write` (§3) | Preflight allow + adapter write acknowledgement (`stage_executor.py:1223-1349`; `memory_governance.py:74-85`); delta record `:1335-1340` | No |
| **MEM-02** retrieve the same execution | `memory_read` of a prior write within one execution | Scope store round-trip through `_memory_operation` (`:1116-1136`, `:1223-1349`); payload normalisation `:1555-1562` | No |
| **MEM-03** retrieve in a subsequent execution | Persistence across executions is Family B's exclusive province (§7) | `MemoryBoundary.promote` (`boundary.py:674, :706`) + write-pipeline admission (`write_pipeline.py:178-199`); Family A scope store is process-global and execution-blind ([C §3] FC-005) and proves *nothing* cross-execution by contract — incidental same-process reuse is ambient co-tenancy, not a guarantee (ADR-0112 sharing posture) | **Yes — SP-X3** (D8 planned assessment; cross-execution memory retrieval probe). **Marked Authority-reserved**: the retrieval instrument (boundary restore vs durable façade read) is not designed here |
| **MEM-04** preserve type | Value resolved before write, wrapping pinned at the write path (D2 R7 analogue) | `_memory_write` nested-value resolution (`stage_executor.py:1176-1188`); `{"value": …}` wrapping `:1186-1188`; typed adapter results (`runtime_classes.py:612-642` [B Area 1]) | No (end-to-end typed carriage proof rides D8 SP-X2) |
| **MEM-05** preserve provenance | Per-op event family + delta journal + D4 §4 binding provenance | `memory_operation_start/end`, `memory_adapter_call`, `memory_governance_preflight` (`:1235-1348`, `:1379-1390`); `memory_deltas[stage_id]` (`:1335-1340`, `runtime_loop.py:129-144`) | No |
| **MEM-06** refuse unauthorised storage | Loud preflight refusal, evidence retained | `_memory_operation` refusal branch returning `{"__binding_error__": error}` (`:1253-1270`); enforcer scope/op/sensitive/retention/rate gates (`memory_governance.py:74-106`) | No |
| **MEM-07** missing memory is explicit | Explicit-empty binding payload with scope attribution; refusal distinct from empty | `_memory_binding_payload` normalised shapes `{"scope", "records"/"matches"}` (`stage_executor.py:1555-1569`) — an absent key yields an explicit empty records/matches payload, never an undefined value or silent fallback to another source (D2 R2/R6); loud missing-*scope* at materialisation (`context_builder.py:237-241`); loud governance refusal distinct from empty (`:1253-1270`) | No (loudness refinement for missing-*key* diagnostics rides the D4 §3 diagnostic family, not a memory-specific mechanism) |
| **MEM-08** deterministic retrieval evidence | Deterministic, attributable operation evidence | Deterministic event ids and ordered delta journal [B §Area 1 G-4 row]; postflight-sanitised outputs (`:1304-1348`); D4 §4 provenance fields deterministically stamped | No |

## 12. Gate WS3-G6 statement

**Gate WS3-G6 (memory/persistence distinctness) is satisfiable by this design as stated:** persistent memory remains distinct from execution-local state at every layer — (i) the five notions of §1 are named and never merged (R-8); (ii) composition-scoped Family A memory is scoped, execution-bound, and non-hierarchical per PF-MEM-002, with no namespace and no implicit promotion (§8, §7); (iii) the sole execution→durable crossing is `MemoryBoundary.promote` under pipeline admission, and execution writes never reach durable memory directly (§7); (iv) retrieved memory is admitted at the governed operation and becomes an execution-local value thereafter, never retaining memory's admission regime (§1). No new memory architecture, namespace, grammar, or governance mechanism is introduced (§2, §4, §5, §6, §9).

## 13. Discrepancies recorded against the handoff

1. **MEM-L1 premise stale at HEAD (§5):** the `memory {}` scena block is not silently discarded — it wires into `memory_scopes` metadata (`chorais/scena/ast.py:620-628`, EBC-1A D6 Area 1b) for inline-stage scenas and via assembly lowering for assembly-shaped scenas (`assembly_lowering.py:338-344, :486-490`). Investigation C §1 carried the WS-1-era finding forward as current. Disposition updated accordingly; the proposed "wire via FC-003B" is superseded (nothing to wire).
2. **FC-003B channel scope (§5):** the pathway exists as described (`memory/runtime.py:310-340`) but carries backend declaration config (L-1), not memory-scope declarations — the handoff's proposed wiring conflated the two Compose-Never-Conflate layers. Recorded as a clarification, not an error of fact.
3. All other handoff facts verified against code this session: binding-op dispatch and op pipeline (`stage_executor.py:1106-1113, :1223-1349`), per-op governance (`memory_governance.py:61-127`), stage-type dispatch without a memory branch and non-tool-row refusal (`stage_executor.py:193-215, :330-360, :515-551`), `memory_deltas` unreachable by binding sources (§6), ADR-0112 PF-MEM-002 quote verbatim (`docs/adr/ADR-0112-memory-space-topology.md:120-129`).

**Closing note.** Design input only. This document grants no implementation authority, authorises no syntax, modifies nothing, and proposes no new memory architecture, namespace, grammar, or governance mechanism. Authority-reserved items explicitly flagged: SP-X3 cross-execution retrieval assessment (D8), the ST-10 binding-namespace determination (D4 §6.1), the GAP-A9 invocation-form execution question (§4, recommendation only), and any future author-visible memory-journal surface (§6).
