# D1 — Current Binding and Data-Flow Architecture Audit (Consolidated)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D1 — Current Binding and Data-Flow Architecture Audit (§13)
**Executor:** Zed · **Date:** 2026-12-14 · **Evidence baseline:** repository HEAD `91f7d8c3`, working tree unmodified by this commission
**Classification:** Design input. Read-only investigation. Grants no implementation authority.

## Scope and method

Three read-only investigations were executed in parallel and are preserved unchanged as the primary evidence base:

| Investigation file | Coverage |
|---|---|
| `investigation-A-chord-side.md` | Chord/compiler half: interpolation, argument carriage, brace surfaces, stage outputs, `with`, authoring-surface inventory, grammar magnitudes |
| `investigation-B-runtime-side.md` | Runtime half: `RuntimeState`, stage execution, context builder, tool invoker, WS-4 join machinery, aggregate boundary, lowering, governance, provenance |
| `investigation-C-memory-governance.md` | Memory contracts (Family A/B), ECOS-E realisation record, namespace applicability, governance/provenance surfaces, WS-1 inherited contracts, XM8 pinned-surface exposure |

This document consolidates them into the unified architecture picture and the single gap register the design deliverables (D2–D10) consume. Every claim's `file:line` evidence lives in the investigation files; this document cites them as `[A §n]`, `[B §n]`, `[C §n]`.

## 1. The verified architecture in one paragraph

Chord has exactly **one interpolation-resolution context** (assembly scope: `inputs` / node-ids / `uses` roots, `chord/ir/effective_builder.py:249-255, 1585-1631`) and it **never runs on the scena execution pathway** (`effective_builder.py:3167-3362` deep-copies without resolving) [A §1]. The runtime, conversely, possesses **fully implemented but unreachable consumer machinery**: a ten-source binding resolver (`chorais/runtime/stage_executor.py:1081-1114`), a recorded bindings-over-authored-arguments precedence (`:435-437`), a structured predicate evaluator over runtime namespaces (`chorais/runtime/predicate_evaluator.py:125-234`), governed memory operations (`:1223-1349`), and attributable join-result storage under `stage:<id>` keys (`chorais/runtime/runtime_loop.py:1069, 1124-1125`). The binding channel is dead because its sole producer emits `input_bindings: {}` (`chord/bootstrap/assembly_lowering.py:208`) [A §2, B §7]. WS-3's problem is therefore **not "build the consumers" — it is "build the naming and carriage layer between Chord text and the existing consumers."** [A §6]

## 2. Correction to the commissioning-era record

**GAP-A3:** the commission and WS-1-era claim "authored invocation arguments are never consumed" is **no longer true at HEAD**. WS-1 EBC-1B made authored arguments the primary argument source (`stage_executor.py:394-412`, merged `:437`) [A §2]. The surviving truth is narrower: the *binding layer* is a fully built, fully dead input channel. This correction is recorded so the design does not re-solve a solved problem.

## 3. Unified gap register

Chord-side gaps (A-series), runtime-side gaps (B-series G-1..G-7), and the two recorded obligations (C-8a, C-8b) consolidated. "Class" is the language-change magnitude from [A §7]: **A** existing syntax sufficient · **B** additive grammar rule · **C** new token(s) · **D** broad parser change.

| ID | Gap | Chord-visible? | Class | Design deliverable |
|---|---|---|---|---|
| **C-8a / GAP-A1** | Unresolved `${...}`/`{{...}}` in scena stage arguments serialise silently to literal `${path}` text (`scena/ast.py:57-97`, WS-1-ratified EBC-1A); second silent surface `runtime/hydration.py:97-120`; runtime never resolves references | Syntax yes, resolution no | **A** | D4 |
| **GAP-A2** | Binding channel dead: `input_bindings` produced only as `{}` (`assembly_lowering.py:208`); ten implemented binding sources unreachable; bindings would override authored args when populated (`stage_executor.py:437`) | No | **A** | D2/D3/D4 |
| GAP-A3 | *Not a gap* — authored arguments consumed (EBC-1B, `stage_executor.py:394-437`); corrected finding | Yes | n/a | recorded |
| **GAP-A4** | `${...}` vs `{{...}}` indistinguishable at IR level (same regex, `builder.py:2970`); **three brace surfaces** (reference markers; prompt-template `{field}` → silent empty via `stage_executor.py:1671-1674`; Python `{{...}}` escape) — author cannot know which surface a brace expression hits | Ambiguous | **A** | D4/D6 |
| **GAP-A5** | No stage-output authoring construct (`Chord.g4:518-523` closed vocabulary); runtime outputs land in unnameable namespaces | No | B/C (G8) | D5 |
| **GAP-A6** | Join-locus (wait/aggregate) bodies receive no participant data as inputs (`runtime_loop.py:364-480`); empty-scope wait validated, empty-scope aggregate refused loudly (C-7a model) | No | A for references; B/C for declarations | D5 |
| **GAP-A7** | Predicates cannot reference runtime state from Chord: single-`value` grammar (`Chord.g4:554-558`), string-only carriage (`executable_plan.py:130-146`), evaluator requires structured Mappings (`predicate_evaluator.py:125-131`) → non-`true` conditions fail `runtime.router.predicate_evaluation_error`; `when x == 1` is a syntax error | Partial | **C** | D11 (Authority decision) |
| **GAP-A8** | `with` blocks parsed and IR-carried but loudly refused at materialisation (`scena/ast.py:461-479`); persona-scoping intent; the Authority Q&A "data access" claim has **no code counterpart** | Syntactic only | **A** | D11 (disposition) |
| **GAP-A9** | `: memory` anchors + kind-`memory` invocations admitted by grammar/builder but never executed: no dispatch branch (`stage_executor.py:193-215`), non-tool-row refusal; memory ops only via dead binding sources | Partial (naming only) | **A** | D7 |
| **GAP-A10** | Composition inputs (`inputs.X`) resolvable only in assembly scope; dropped `query` kwarg (`run_chord.py:618-625`); `initial_payload` source unreachable | Partial | **A** | D4 |
| **B-G-1** | Reserved-key leakage: `_policy_state`, `__last_error__` share the dict the `accumulated_outputs` binding source reads; no admission check distinguishes reserved keys (`stage_executor.py:1743-1775` vs `:1098-1099`) | Incidentally yes | A | D4/D11 |
| **B-G-2** | `args_schema` dead carriage: authored arguments captured into `tool_registry` (`context_builder.py:213-218`) but consumed nowhere | No | A | D11 |
| **B-G-3** | `stage_locals` non-promotion: intra-stage values (`inputs`, `tool:<id>`, `decision`, `incoming_error`) destroyed at stage end (`:170`), never promoted | No | A | D2/D5 |
| **B-G-4** | `memory_deltas` journal unreachable by any binding source | No | A | D7 |
| **B-G-5** | **Binding provenance absent**: no record of which source/path produced a consumed value (no `binding_resolved` event exists; frozen trace vocabulary lacks binding events) — blocks C8A-06/C8B-12 | No | A | D4/D11 |
| **B-G-6** | Key-dialect bifurcation: bare `stage_<id>` vs `stage:<id>` in one store; no contract tells authors which applies where | No | A | D2/D5 |
| **B-G-7** | Type-flattening points: `canonical_payload` and `_normalize_output` wrap non-mappings as `{"value": ...}`; only the assembly-lowering deep path `stage_<node>.output_payload.text` is a stable authored shape (`assembly_lowering.py:258-262`) | No | A | D2/D5 |
| **C-8b** | Participant/join results stored under attributable, merge-ordered `stage:<id>` / `tool:<target>#<index>` keys with join evidence — **no authoring surface can reference them**; non-merged (failed/refused/late) outputs are dropped, not stored | No | **A** | D5 |
| **MEM-L1** | `memory {}` scena block silently discarded at materialisation (WS-1 L1 finding; EBC-1 rule 1 violation) | Yes (discarded) | A | D7 |
| **GOV-1** | No binding-level value-flow governance: values policed only at tool/memory boundaries; a generic `accumulated_outputs` binding can read internal policy state | n/a | A | D11 |

## 4. Structural facts the design must respect (verified)

1. **Two memory families, two admission contracts** (R-8): Family A execution memory (fixed purpose scopes `short_term/long_term/persona/session`, governance-first per-op, no namespace) vs Family B durable/provider memory (`persona:{id}:{scope}` keying, write pipeline, `MemoryBoundary` as sole execution→durable crossing) [C §1-2].
2. **Namespace verdict (rationale in D7):** namespaces do **not** apply to execution memory in any execution notion (ADR-0112 PF-MEM-002: "Execution Memory contains scopes, not spaces… Private, Execution-Bound, Non-Hierarchical"); they attach exclusively to durable memory via the three-layer Compose Never Conflate model whose L-2 layer is ratified design but **unrealised in code** (providers silently ignore the namespace filter) [C §3-4].
3. **Governance pattern to inherit:** context-carried policy → preflight decision with retained refusal evidence → redaction both directions → event emission [C §5]. No Chord-authored policy surface exists on the bootstrap path today.
4. **Loud-failure precedents to inherit:** C-7a refusal pathway (`runtime.join.aggregate_without_participants`, `runtime_loop.py:1266-1332`), EBC-1A `runtime.stage.invocations_unexecuted` at three sites, empty-scope wait validation `runtime.join.wait_without_participants`.
5. **WS-1 ratified behaviours preserved as-is** (not re-proposed): interpolation serialisation choke point `scena/ast.py:57-97` (EBC-1A — but its silent-success consequence is exactly C-8a and is dispositioned in D4), authored-argument consumption (EBC-1B), provider extraction, entry seeding.
6. **Pinned-surface reality:** every file the runtime binding design would plausibly touch is XM8-pinned except `parallel_coordinator.py`, `memory/boundary.py`, `memory/governance_surface.py`, `memory/capability_runtime.py`, `memory/backends/*`, and `chord/bootstrap/assembly_lowering.py` + `chorais/runtime/hydration.py` (verified by direct manifest read) [C §7; D12].

## 5. Interpretation — the architecture verdict

*(labelled interpretation)* The estate is a **consumers-built, carriers-missing** architecture. The failure mode is not missing capability but **missing naming**: Chord cannot name `accumulated_outputs`, `stage:<id>` join keys, `initial_payload`, or memory scopes, and nothing lowers binding configs, so ten binding sources, a structured predicate evaluator, and governed memory operations sit idle while unresolved `${...}` tokens ride to tools as literal text. Nearly every gap is class **A** — closable without grammar change, because reference markers are string-content regex with arbitrary dotted paths and the runtime consumers already exist. Only expressive predicates (GAP-A7) genuinely require new lexemes. This materially lowers both implementation cost and XM8 freeze cost, and it means silence-preserving behaviour cannot be blamed on grammar limits.

## 6. Downstream consumption

D2 (value/scope model) is built on §3's register and §4's structural facts; D3 compares binding-model options against it; D4/D5 contract the C-8a and C-8b gaps; D6/D7 consume the model for interpolators and memory; D8–D10 specify proof and acceptance; D11–D13 handle risk, preservation and sequencing; D14 recommends.
