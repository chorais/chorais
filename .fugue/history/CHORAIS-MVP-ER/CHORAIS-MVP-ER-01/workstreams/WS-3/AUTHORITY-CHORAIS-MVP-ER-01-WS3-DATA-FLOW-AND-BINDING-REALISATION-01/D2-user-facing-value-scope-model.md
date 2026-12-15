# D2 — User-Facing Value and Scope Model

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D2 (§13) — satisfies the §3 mandatory design gate
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input — no syntax is authorised by this document
**Evidence base:** D1 gap register; investigations A/B/C (same directory).

## 0. The five questions (commission §3)

The design gate requires the model to answer, for every value an author can touch:

1. **What is this value?** — its category and observable type.
2. **Where did it originate?** — the producing construct, inspectable without reading Python runtime code.
3. **Where is it available?** — its scope and lifetime.
4. **How does the author reference it?** — the qualified form (proposed, not authorised).
5. **What happens if it is unavailable?** — contract-defined outcome, never silent.

The model below answers all five per category, then states the scope rules that make the answers predictable.

## 1. The eight value categories, reconciled against existing contracts

The commission's eight conceptual categories map onto exactly **five runtime environments** already implemented and one prospective one. No new canonical runtime objects are proposed.

| Category (commission §3.1) | Runtime environment (verified) | What it is / type | Origin | Availability | Proposed reference form | Unavailable → |
|---|---|---|---|---|---|---|
| **Input** | `PersonaRuntimeContext.initial_payload` (`runtime_classes.py:200-282`); binding source `initial_payload` (`stage_executor.py:1096-1097`); host `query` kwarg currently dropped (`run_chord.py:618-625`) [A §2, A §6] | Composition entry values; author-authored types | Supplied when the composition begins (host payload / `query`) | Whole execution, read-only | `inputs.<path>` | Loud reference failure (C8A-02) unless declared optional |
| **Local** | `stage_locals` per-stage scratch (`runtime_classes.py:473`; destroyed at stage end `stage_executor.py:170`) — **not promoted** (B-G-3) | Intra-stage scratch: `inputs`, `tool:<id>` invoked arguments, `decision`, `incoming_error` | The executing stage itself | Current stage only, destroyed at end | Not author-addressable cross-stage by design; intra-stage visibility documented only | n/a — locals are an execution detail, not a binding surface (recorded position) |
| **Stage output** | `accumulated_outputs[<bare stage_id>]` (`stage_executor.py:151-152`) | `canonical_payload` output — mappings canonicalised, scalars wrapped `{"value": ...}` (B-G-7) | A preceding executed stage | From stage completion onward, whole execution | `stages.<stage_id>.*` | Loud failure if stage not yet executed or path missing |
| **Tool output** | Payload of a tool invocation, keyed `outputs[tool_id]` inside the stage's outputs (`stage_executor.py:456-458`); replay metadata `provider_raw` attaches per call (`tool_invoker.py:577-616`) | Tool payload mapping (+ provenance) | A capability invocation inside a stage | Same as its stage output | `stages.<stage_id>.<tool_id>.*` (tool outputs are addressed through their stage) | As stage output |
| **Participant output** | Level-S: `accumulated_outputs["stage:<deferred_stage_id>"]` (`runtime_loop.py:1069, 1124-125`); Level-I: participant keys `tool:<target>#<index>` in merged outputs (`stage_executor.py:656-668, 765-780`) | `canonical_payload` participant outputs, merge-ordered | An independently executing deferred participant | From join flush onward | `joins.<join_stage_id>.participants.<key>.*` | Loud failure; never silently exposed (see D5 eligibility) |
| **Join result** | Merged outputs + `JoinResult.join_evidence` (statuses, completion/merge order, attribution — `parallel_coordinator.py:1039-1094`) riding `stage_end` metadata | The join-selected population (winner / selected set) | The completed join decision at a wait/aggregate locus | From join decision onward | `joins.<join_stage_id>.winner.*` / `joins.<join_stage_id>.selected` | Loud failure if join failed; failed join exposes results only as attribution (D5) |
| **Memory reference** | Family A governed binding ops `memory_read/search/write/delete` (`stage_executor.py:1106-1113`, governed `memory_governance.py:61-127`); durable family via `MemoryBoundary` only [C §1] | Governed read/search results; write acknowledgement | A memory operation, governed per-op | Operation-time; durable writes persist via boundary promotion | `memory.<scope>.<key>` | Governed refusal (attributed, per existing memory-governance evidence) or loud missing-scope |
| **Interpolated value** | Compile-time filter-chain model (`docs/design/chord/interpolation.md`: `InterpolationIR.filters`, deterministic left-to-right) riding on top of reference resolution | The transformed value of a resolved reference (or filter chain over literals) | A declared transformation over an underlying value | Same as its underlying value | `${ref \| filter(args)}` — documented canonical form | Underlying reference failure propagates loudly (D6) |

## 2. Scope rules (what makes the answers predictable)

**R1 — One resolution contract.** All reference resolution flows through the one binding model (D3); tools, interpolators, predicates and memory consume the same model (commission §2: WS3-C/D "consume that model rather than introduce competing value-resolution systems").

**R2 — Qualified roots only.** Every author-facing reference names its root explicitly (`inputs.`, `stages.`, `joins.`, `memory.`, `error.`). There is **no implicit unqualified lookup** that silently selects among multiple possible sources (Authority preferred direction, commission §3). This dissolves the C8A-04 ambiguity problem by construction: ambiguity cannot arise because the root is always named. Where a declared-binding layer (D3 Option B) is later added, it maps a local name to exactly one qualified source.

**R3 — Two key dialects are normalised at the contract, not exposed.** The runtime's bare `stage_<id>` vs `stage:<id>` bifurcation (B-G-6) is a runtime fact; the author-facing model exposes one vocabulary (`stages.` / `joins.`) and the contract layer performs the mapping. Authors never write a `stage:` prefix.

**R4 — Locals are not a binding surface.** `stage_locals` is destroyed at stage end (`stage_executor.py:170`) and its contents are never promoted (B-G-3). The model records this as deliberate: cross-stage flow goes through stage outputs or memory, never through locals. Tool-argument visibility (`stage_locals[f"tool:{id}"]`, `:442`) remains an execution detail.

**R5 — Origin is inspectable.** Every consumed value's origin is recorded by the binding-provenance surface specified in D4 §5 (closing B-G-5): which source root, which path, which producing stage/join/tool. This is the mechanism behind question 2 — an author (or a diagnostic) can answer "where did this value come from" from execution evidence, not runtime code.

**R6 — Unavailable is loud by default.** Every category's default missing-value behaviour is an explicit, attributable failure **before** the dependent execution (invocation, body, transformation) runs. Optional absence exists only where a contract declares it (D4 §4); it is never the default.

**R7 — Type is pinned where wrapping happens.** The `{"value": ...}` wrapping points (`canonical_payload`, `_normalize_output`, B-G-7) are fixed and documented per category in the table above; the contract layer never re-wraps. Typed carriage end-to-end is proven at the System Probe boundary (D8 SP-X2 assessment).

**R8 — Governance travels with the value crossing.** Value flow inherits the existing pattern (context-carried policy → preflight refusal evidence → redaction → events) at tool/memory boundaries; binding-level admission is dispositioned in D11 (GOV-1, R-5).

## 3. Authoring ergonomics checklist (commission §3.2)

| Question | Model answer |
|---|---|
| Discover available values | Qualified roots make the *kinds* of values enumerable by vocabulary alone; per-stage discovery (what stage ids/participants exist) is answerable from the composition text itself — every `stage`/participant is named in the source |
| Understand scope | R2/R4: roots carry scope semantics; no hidden environments |
| Distinguish one participant's output from another's | `joins.<id>.participants.<key>` — participant identity is the runtime's own merge-ordered key (`stage:<id>` / `tool:<target>#<index>`), preserved verbatim in the contract (D5) |
| Inspect available fields | Fields are whatever the producing construct emitted (`canonical_payload` shape, documented in the table); field-shape discovery beyond this is an authoring-tool concern, out of WS-3 scope |
| Understand types | R7: wrapping points pinned; `value`-wrapped scalars are part of the documented shape |
| Recognise unavailable values | R6: loud, attributable, pre-execution |
| Identify where a value was produced | R5: binding provenance surface |
| Useful diagnostics for incorrect references | Unknown root → "unknown reference root" diagnostic naming the root; missing path → "unresolved reference" diagnostic naming root + path + consuming stage (D4 §3) |

## 4. Interpretation and boundary

*(labelled interpretation)* This model deliberately contains **no new runtime objects and no new namespaces beyond the author-facing root vocabulary** (which is a binding-namespace determination explicitly reserved to the Authority under ST-10 — WS3-COMMISSIONING-INPUTS §6). It is a *naming and carriage layer* over verified machinery. Its one honest cost: the author-facing roots (`stages.`, `joins.`) do not literally exist in runtime keys — the contract layer maps them (R3). This indirection is the price of not exposing the bifurcated key dialect, and is judged worth paying because the alternative (exposing `stage:` prefixes) would make compositions brittle against a runtime implementation detail.

Proposed action: D3 evaluates the binding-model options against this model; D4/D5 contract reference resolution and join results in its terms.
