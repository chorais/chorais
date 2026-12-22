# CHORD POST-MVP LANGUAGE-ARCHITECTURE AND PORTABILITY ASSESSMENT REPORT 01

Commission: AUTHORITY-CHORAIS-CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-01
Authority: figurativelycthulhu
Executor: Zed (FM-M7 Fugue-Fast)
Programme context: Post-MVP, post-WS-LE, beyond existing RC scope
Classification: Read-only architectural investigation and strategic direction
Implementation authority: NONE
Baseline HEAD: `1a8216b6` (WS-LE BLOCK-SCOPE full-corpus addendum commit; post LE-M1..M4 acceptance, post BLOCK-SCOPE assessment)
Assessment date: 2026-12-22

**Disposition: GREEN / RETURN TO AUTHORITY — assessment complete, no implementation performed, STOPPED before any implementation.**

---

## 0. Executive summary

Chord today is a **declarative orchestration language with a thin expression layer**, not a computational language. It has immutable lexical binding (`let`), single-assignment stage-level publication (`define`), bounded iteration (`for each`), persona-scoped fan-out (`with`), ordinal and computed indexing, boolean-only conditional admissibility, and an authored `: error` stage with normative `on_error` terminal disposition — all delivered through WS6-D and WS-LE (LE-M1..M4) and verified through LE-M5-style production conformance.

What it does **not** have is even the floor of a conventional computational language: there are **no arithmetic operators** (additive in the grammar is structural passthrough — `chord/grammar/Chord.g4:1045`, `chord/parser/ast.py:2481`), no string concatenation, no function-call expressions, no expression-position collection literals, no mutation anywhere, no user-defined types, no modules, no multi-file loading. Computation is delegated entirely to invoked tools, personas and providers.

The architectural finding of this assessment is that **the lower half of the Chord stack is already unusually well prepared for standalone compilation, and the upper half is not**: the canonical persisted Scena is a frozen-dataclass IR serialised to `__ir_type`-tagged JSON (`chorais/scena/canonical.py:54-93`) with a hashing/sealing persistence spine — a natural backend-independent compilation target — while the expression layer is stringly-carried (`PredicateIR.expression: str` evaluated by a Python evaluator), which is the single largest portability gap.

Headline determinations (full reasoning in §11): Chord **should** become independently executable (AD-01), **should** adopt a small conventional computational core (AD-02), **should** formalise the persisted Scena as the compilation authority (AD-06), **should** keep Python as the reference backend (AD-07) with **Go** as the first alternative backend (AD-08), and **should not** put mesh/fabric in the language until the runtime substrate is real (AD-10). The smallest credible path is: minimal computational core through existing Python lowering → frozen Scena contract → Go kernel.

---

## 1. D1: Current Language Baseline

*Verified against production code, grammar, AST, IR, runtime, tests and completed WS-LE evidence (AC-01). All citations are to the live tree at baseline HEAD; paths under `.fugue/` are deliberately not cited.*

### 1.1 Grammar and expression layer

- Expression grammar is a strict boolean/comparison tower: `OrExpr → AndExpr → NotExpr → ComparisonExpr → ExpressionPrimary`, over string/number/boolean/null literals with comparison operators only. **No arithmetic, no string concatenation, no assignment, no function-call expressions** — the grammar states this explicitly: *"No arithmetic operators (additive is structural); no assignment"* (`chord/grammar/Chord.g4:1045`; reinforced at `chord/parser/ast.py:2481` and `chord/conformance/dispositions.py:543`).
- Collection literals (list/map) exist **only in `Value` positions** — invocation arguments, `when` payloads and configuration fields — never in expression or binding positions.
- Indexing is ordinal `[n]` plus computed `[expr]` (LE-M1), fail-closed outside operand positions; there is no slicing.
- Iteration is exclusively bounded `for each` (LE-M3) with an immutable child scope and iteration ceiling.

### 1.2 Binding, scope and state

- `let` is immutable and stage/branch-local. Lexical scope kinds form a **closed set of six**: `programme, scena, stage, branch, iteration, handler` (`chord/ir/types.py:157-165`); nested scopes shadow via `parent_scope_id` (read-only shadowing, never parent mutation). Lexical variables remain strictly disjoint from PPRST Registry symbols and resolve through the single WS-3 resolver.
- `define` is single-assignment **stage-level** publication only: a `define` inside a loop body is rejected (`definition.loop_publication_rejected`, `chord/ir/builder.py:1701-1714`) and inside a conditional branch likewise (`definition.branch_publication_rejected`, `chord/ir/builder.py:4605-4617`).
- **Zero mutability anywhere in the language.**

### 1.3 Accepted WS-LE capability inventory

| Capability | Milestone | Status |
| --- | --- | --- |
| Typed scalar expressions, immutable `let`, conditionals, literal indexing | WS6-D D2 | Accepted, preserved |
| Computed indexing | LE-M1 | Accepted, production-conformant |
| Immutable `define` publication | LE-M2 | Accepted, stage-level only |
| Bounded `for each` | LE-M3 | Accepted, per-invocation governance + per-iteration evidence |
| Persona-scoped `with` | LE-M3 | Accepted, deterministic fan-out |
| Authored `: error` stages (Model A′) | LE-M4 | Accepted, reuses existing ERROR-stage executor |
| Normative `on_error` + failed-but-complete | LE-M4 | Accepted, final governed disposition boundary |

Reserved words: 118 (progression 113→114→117→118). Parser pins `8602cb31` / `ab94d675` / `f1bf628f`; ANTLR 4.13.2. XM8 lockdown 405 files, LOCKED. R-31 and R-32 OPEN/DEFERRED; Pause #12 binding (no recovery/restart/checkpoint machinery).

### 1.4 Absent from the language (verified)

- **Functions**: no parameters, returns, recursion or invocation expressions. Computation is exclusively stage/persona/tool/provider invocation.
- **Modules/multi-file**: `parse_chord_text` takes a single source (`chord/parser/ast.py:2644`). The `imports` keyword is a **persona-composition field**, not file import (`chord/grammar/Chord.g4:1310`, `chord/parser/ast.py:1309`).
- **Language-level typed errors**: the WS-7 taxonomy (`error.*` diagnostics) is runtime-side; `on_error` is stage-level routing; the `error` keyword is a stage anchor only.
- **Structs/objects/records**: nearest constructs are Map literals in Value positions and fixed configuration blocks.
- **User-defined types, annotations, inference**: scalar kinds are derived at parse; stage kinds act as types but are *"never inferred"*.

### 1.5 Runtime and lowering profile

- Lowering (`chord/bootstrap/chord_to_scena.py:294`) is Python: ANTLR4 Python runtime + generated parser, frozen dataclasses, exception-based fail-closed flow, stdlib-registry discovery via stdlib (`_load_stdlib_registry_for_bootstrap`, `chord/bootstrap/chord_to_scena.py:70`), source-order determinism counters.
- Core runtime uses frozen dataclasses + slots value semantics, `ThreadPoolExecutor` per join scope (no asyncio in core — `chorais/runtime/parallel_coordinator.py:42`), stdlib `json` canonicalisation, `importlib` plugin discovery, in-process transports.
- Fan-out/gather/quorum/timeout all exist **single-process** (`quorum_<n>` strategies, `chorais/runtime/parallel_coordinator.py:71-130`); Sutarti transport is an in-memory Protocol (`sutarti/engine/communication/transport.py:8-17`) bridged in-process (`chorais/execution/sutarti_bridge.py`); **no multi-node runtime exists**.
- The journal is **in-memory and execution-scoped** (`accepted_output_journal.py`); durable persistence is RESERVED (S-2). Replay is recorded, zero-call, with no Registry/CSP rediscovery.
- Scale: `chorais/` ≈ 254k LOC, `chord/` ≈ 55k LOC, `sutarti/` ≈ 29k LOC, tests ≈ 456k LOC; XM8 405 files.

---

## 2. D2: Language Gap Matrix

*Classifications: EXISTING / PARTIAL / ABSENT / REQUIRES-INVESTIGATION. Every proposed capability is classified (AC-02) with explicit feasibility dispositions for the commissioned set (AC-03).*

| Capability | Classification | Evidence and feasibility disposition |
| --- | --- | --- |
| **Functions** | ABSENT | No function-call expressions exist; computation is stage/persona/tool invocation only (`Chord.g4:1045`). Feasible as an extension: functions lower to named, deterministic, internally-pure computation units; fits the existing immutable-scope model. **Requires language extension + IR addition; no runtime reconstruction.** |
| **Multiple returns** | ABSENT | Depends on functions. Go-style multiple named returns with atomic publication is compatible with Chord's `define`-style single-assignment publication discipline and is recommended (§4). **Requires language extension.** |
| **Typed errors** | PARTIAL | WS-7 runtime taxonomy (`error.*`) + normative `on_error` exist; failed-but-complete is accepted. But there is no language-level error type, no static checking, no propagation types. Feasible: envelope-style typed errors mapped onto the existing WS-7 taxonomy (not a second taxonomy). **Requires language extension; runtime taxonomy already exists.** |
| **Structs** | ABSENT | Nearest: Map literals in Value positions; fixed config blocks. Feasible: typed records with immutable construction; natural fit with frozen-dataclass runtime value semantics. **Requires language extension + IR addition.** |
| **Objects/classes** | ABSENT | Identity/encapsulation/methods/lifecycle have no analogue. **Assessment: not necessary** — structs + interfaces + modules + functions provide a cleaner computational core (commission §2.A explicitly asks this; see AD-02/D4). |
| **Arrays** | PARTIAL | List literals in Value positions only; ordinal + computed indexing; bounded `for each`. Missing: expression-position literals, slicing, mutation. Feasible incrementally. |
| **Maps** | PARTIAL | Same as arrays: Value-position literals, lookup by key; no expression positions, no insertion/deletion/iteration-mutation. |
| **Collections / comprehensions** | PARTIAL / ABSENT | `for each` only; no transformation operations, no comprehensions. Feasible as library functions once functions exist (Phase 1+). |
| **Types** | PARTIAL | Implicit scalar kinds derived at parse; stage kinds as never-inferred types; no annotations, no user-defined types, no validation surface. Feasible: gradual typing with explicit boundary types (AD-03). |
| **Modules** | ABSENT | `imports` is persona composition, not module import (`Chord.g4:1310`); single-source parsing (`ast.py:2644`). Feasible: the parser/AST/IR pipeline accommodates a module layer (see D3/D4) — no fundamental reconstruction required, but symbol resolution, dependency graphs and separate compilation are new machinery. **Requires language extension + compiler infrastructure.** |
| **Files / multi-file projects** | ABSENT | Single-source parse; no symbol resolution across files, no linking, no executable entry points beyond a single scena. Prerequisite for modules. |
| **State (mutability/persistence)** | PARTIAL | Declaration-before-use within stage scope exists; immutable-only. Zero mutability anywhere; durable journal persistence is RESERVED (S-2) and Pause #12 binding. Mutable state should remain **opt-in and explicit** if adopted at all (AD-11, D7). |

**Cross-cutting note (AC-10):** none of the above extensions, as proposed in D4, invalidates existing scena, cluster or governance semantics — each is additive to the expression/bind layer and reuses the single evaluator/resolver/scheduler architecture. The one structural risk (stringly-carried predicates) is addressed in D3/D6.

---

## 3. D3: Standalone Architecture Options

*Three architectures compared (AC-06); Rust/WASM/native recorded as later options.*

### Option A — Python-hosted status quo (embedded)

Chord remains a hosted DSL inside the Chorais platform; standalone deployment is achieved by packaging the Python stack (wheel + venv), not by language change.

- **Strengths:** zero migration cost; all governance/replay/attribution guarantees preserved by construction; WS-LE conformance evidence remains valid.
- **Limits:** not standalone in any meaningful sense — ~254k LOC `chorais/` + Python interpreter required; deployment friction; no WASM/native path; startup cost per execution.

### Option B — Portable kernel extraction (frozen Scena contract)

Freeze the **persisted Canonical Scena** as the backend-independent compilation target and extract a minimal execution kernel: expression evaluator, transition router, plan executor, journal/recorder, pluggable transports.

- **Evidence of feasibility:** canonical Scena is already frozen-dataclass → `__ir_type`-tagged JSON dicts (`chorais/scena/canonical.py:54-93`) with a hashing/sealing persistence spine (`scena/persistence.py`) — it is *already consumable by any backend that can parse the tagged JSON*. The runtime core already avoids asyncio (stdlib `ThreadPoolExecutor` + futures map naturally onto goroutines) and uses stdlib `json` canonicalisation.
- **The one real gap:** `PredicateIR.expression: str` is evaluated by the Python `expression_evaluator.py`. A native backend needs a **typed expression-evaluator contract** (an AST-carried expression IR or a formally specified expression language). This is the highest-value preparatory work for any backend.
- **Standalone ≠ runtime-independent:** standalone deployment (a kernel + compiled Scena + authorised tools) is achievable without full Chorais; governance and Registry stay platform-side and are reached through NATOS envelopes.

### Option C — Go backend first (native compilation)

Compile the frozen Scena contract to Go: generated parser/lexer via the ANTLR Go target, plan executor over goroutines (1:1 with the `ThreadPoolExecutor` join-scope model), single static binary, WASM via TinyGo as a follow-on.

- **Strengths:** concurrency model maps almost directly onto the existing per-join-scope executor; single-binary deployment solves the standalone problem outright; ANTLR Go target keeps the grammar source of truth; strong determinism tooling.
- **Costs:** re-implementation of the expression evaluator, resolver contract, journal and replay logic in Go; two-runtime conformance burden (golden/dark parity suites must run against both); ~55k LOC `chord/` plus the runtime slice to port, not the full 254k platform.

### Later options (not compared in depth)

- **Rust backend:** stronger guarantees (no GC pauses, exhaustive enums for typed errors, memory safety) but materially higher porting cost and slower iteration; record as alternative to Go, revisit after the kernel boundary is frozen.
- **WASM:** via Option C (TinyGo) or a dedicated Rust/WASM core; appropriate for embedding Chord in browser/edge hosts; depends on the kernel boundary existing first.
- **.NET / native machine code:** no near-term advantage over Go; defer.

### Comparison

| Dimension | A: Python-hosted | B: Portable kernel | C: Go backend |
| --- | --- | --- | --- |
| Effort to standalone | Low (packaging) | Medium (kernel boundary + expression contract) | High (re-implementation + conformance) |
| Determinism risk | None new | Low (contract freeze) | Medium (two-runtime parity) |
| Concurrency fit | Existing | Existing | Excellent (goroutines ↔ join scopes) |
| Deployment outcome | None | Kernel + host | Single native binary (+WASM) |
| Governance preservation | Full | Via NATOS envelopes | Via NATOS envelopes |
| Recommended role | Reference backend (AD-07) | Structural prerequisite | First alternative backend (AD-08) |

**Recommendation:** B then C. Freeze the kernel boundary (B) *before* any second backend (C); attempting C directly would bake Python assumptions into the contract.

---

## 4. D4: Computational Language Proposal

*A minimal, conventional computational core — explicitly **not** a Chord 2.0 redesign. Everything below is a proposal for future ratification; nothing is implemented or assumed supported.*

### 4.1 Minimal viable computational core (essential)

1. **Arithmetic and string operators** on the existing scalar kinds (`+ - * /` with integer/number semantics; string concatenation). This is the single most glaring gap — Chord cannot currently compute `a + b`.
2. **Expression-position collection literals** — list and map literals admissible where expressions are admissible, not only in invocation arguments (`when` payloads and config fields). Enables computed data structures without tool round-trips.
3. **Functions** with parameters, deterministic bodies, explicit returns, and **Go-style multiple named returns** with atomic publication (consistent with the `define` single-assignment discipline). Recursion permitted with an explicit depth bound, mirroring the `for each` iteration-ceiling philosophy.
4. **Statically checked typed errors** — a typed error envelope at language level, **mapped onto the existing WS-7 canonical taxonomy**, not a second taxonomy. Functions declare error types in their signature; propagation is explicit; `on_error` remains the final governed disposition boundary (per LE-M4 normative contract). Future try/catch/finally remains the reserved DX/RC finer-grained lexical protocol.
5. **Structs and interfaces — no classes.** Typed records with immutable construction and field access; interfaces for capability abstraction (personas, tools and functions can share one executable-capability abstraction). Objects/classes are **not recommended** (commission §2.A): identity/encapsulation/methods add lifecycle and aliasing semantics that conflict with Chord's deterministic, evidence-first execution model. Structs + modules + functions + interfaces provide the cleaner core.
6. **Modules** with `import`/`export`, public/private symbols, acyclic dependency graphs, declaration-before-use across files, and a single executable entry point. Separate compilation follows once the Scena contract is frozen (D3-B).
7. **Declaration-before-use and explicit boundary types** as language principles (AD-03): signatures (function params/returns/errors) explicitly typed; internal expressions may be inferred (gradual typing), mirroring how stage kinds are currently explicit but never inferred.

### 4.2 Disciplinary principles (desirable, cheap, high-leverage)

- **Immutability by default; explicit mutation opt-in** if adopted at all — preserves replay integrity and the zero-mutability invariant that makes recorded replay trustworthy (D7).
- **Pascal-inspired declaration discipline** fits Chord's declarative heritage: declarations precede use, explicit lifetimes, no implicit conversions at boundaries.
- **Pure-versus-effectful distinction formalised** (AD-11): stage kinds already form an implicit effect taxonomy — invocation stages (tool/persona/provider) are effects; expression stages are pure. A language-level effect annotation formalises what the runtime already enforces.

### 4.3 Explicitly not assumed supported

None of the syntax implied above exists today. Every item requires grammar, AST, IR and lowering work under a separate Authority commission. No keyword (`function`, `struct`, `module`, `import`, arithmetic operators) is present in the accepted grammar; the accepted reserved-word population remains 118.

---

## 5. D5: Mesh/Fabric Assessment

*Assessed against existing constructs to prevent semantic duplication (AC-07). Standing constraint observed: no mesh/fabric language implementation before ECOS/DX/GOV foundations.*

**The two concepts are distinct abstractions:**

- **mesh** — the *node topology / participant abstraction*: who participates, node identity, capability manifests, addressing. This is Registry/Sutarti territory, not grammar.
- **fabric** — the *cross-node execution substrate*: how computation is dispatched, gathered, quorumed, replicated and reconciled across nodes. This is runtime substrate, not grammar.

**Existing Chord already expresses the required operations single-process** (AC-07 — no semantic duplication): the `parallel` qualifier with fan-out/gather/join, `quorum_<n>` strategies (`chorais/runtime/parallel_coordinator.py:71-130`), barrier/aggregate/wait qualifiers, timeout continue/partial/freeze, and persona-scoped `with` fan-out. Sutarti provides the delegation/participant layer, but its transport is an in-memory Protocol (`sutarti/engine/communication/transport.py:8-17`) bridged in-process (`chorais/execution/sutarti_bridge.py`) — the distributed runtime is **planned but not built** (`.fugue/history/SUTARTI_distributed-runtime/` is an empty placeholder; the CLI launcher itself notes a real scenario would spawn subprocesses).

**What is actually missing for distributed execution is infrastructure, not syntax:** a real transport, node identity/addressing, cross-node quorum replacing in-process `ThreadPoolExecutor` futures, durable cross-node journal, and partial-failure semantics across partitions.

**Assessment: neither mesh nor fabric requires a first-class language construct today.** `parallel`, `with`, quorum strategies and Registry-based capability discovery cover the semantic space; adding keywords now would duplicate runtime concerns in the language before the substrate exists. Revisit only when a demonstrated distributed requirement cannot be expressed (AD-10). A common executable-capability abstraction across functions/modules/personas/scenas/clusters is worth designing when functions are added (D4) — it is an IR-level concept, not a keyword.

---

## 6. D6: NATOS and Backend Portability

*Assessed against existing authoritative contracts, with proposed extensions clearly separated (AC-08).*

### 6.1 Verified existing state (`chorais/natos/`)

- **V1/V2 envelope coexistence:** v1 (`natos_envelope.py:192`, `natos_version "1.0.0"`, 40+ `NatosEnvelopeType` entries, untyped `NatosFragment.data: Dict`) versus v2 (`natos_envelope_v2.py`, `"2.0"`, 9-type enum, `execution_id`/`trace_id`/`engine_id`/`llm_providers`, `MeshMetadata.node_id`). **There is no v1↔v2 bridge**: `envelope_converters.py` converts *other Chorais envelope formats* **into v1** (imports only `natos_envelope`, never `natos_envelope_v2`) — one-way, v1-targeted. Two parallel hardening modules (`hardening.py`, `determinism_hardening.py`) duplicate canonical-serializer logic.
- **Typed args/errors absent as envelopes:** invocation arguments are untyped dicts; error envelopes are deterministic dicts (`ErrorNormalization`) with a `runtime.error` type. Typed argument and error envelopes would be an **extension**, and the natural carrier for the D4 typed-error proposal.
- **Identity/provenance are strong** — this is NATOS' real asset: `ExecutionIdentity` (execution/run/play; `execution_identity.py:24-38`), delegation identity (D-8), canonical hashing (`natos_envelope.py:240-246`; `determinism_hardening.py:87-110`). `execution_identity.from_existing()` (`execution_identity.py:91-107`) anticipates replay/resume but is **unwired**.
- **Checkpoint/rehydration explicitly deferred to runtime** ("no execution-level suspension, checkpoint or rehydration machinery exists in the canonical runtime" — ADR-0162 / FCQR RC-WS3D-1). Consistent with Pause #12.
- **Cross-runtime: none.** Every schema/validator/plugin path is Python-native (`SystemMetadata.python_version`; `importlib` entry-point loading in `execution/admission.py`).
- **Ecosystem interop: no foreign-framework code exists** (no LangGraph/CrewAI/A2A adapters). MCP (Model Context Protocol) is present with bidirectional envelope converters (`runtime/mcp/envelopes.py`). Plugin formalisation is a deferred ECOS-J concern. The plugin architecture is the correct seam for three adapter classes — capability adapters (invoke foreign capabilities), execution adapters (host Chord kernels), subsystem adapters (expose Chorais subsystems) — but none is built.
- **Abyss object store:** v1/v2 reference grammars (`abyss.py:52-90`), in-memory/file backends only ("production Phase 8B.9"), mesh-wide deterministic resolution via `virtual_abyss.py`; streaming events use an untyped free-string `event_type`; versioning-enforcement constraints reference types absent from the enum.

### 6.2 Recommendations (extension proposals, clearly separated from existing contracts)

1. **Formalise NATOS as a language-independent schema first** (JSON Schema or equivalent, normative and versioned) **before any second backend exists.** A Go backend implementing NATOS from prose Python docstrings would drift immediately; the schema is the cross-runtime contract.
2. **Consolidate v1/v2** — one envelope version, one converter path, one hardening module — as a Phase-0 Python-side cleanup (D8). This is not a contract change; it is debt removal within the existing Python runtime.
3. **Typed argument and typed error envelopes as a versioned extension** — carrier for D4's typed errors and for cross-runtime invocation of compiled Chord functions.
4. **Explicitly separate three capabilities that must not be conflated (AC-09):**
   - *Cross-runtime invocation* — a Go kernel invoked via NATOS envelopes: achievable after schema formalisation.
   - *Cross-runtime deterministic replay* — requires canonical serialisation parity (both runtimes produce byte-identical envelopes for identical inputs) plus the expression-evaluator contract; harder.
   - *Cross-runtime checkpoint migration* — **not achievable and not recommended**; checkpoint machinery does not exist (Pause #12), and migration across runtimes would require serialisable typed execution state plus runtime-equivalence guarantees. Record as future-possible, explicitly not near-term.

---

## 7. D7: Restart and Replay Assessment

*Restart, replay and distributed failure guarantees distinguished and evaluated (AC-09). Pause #12 remains binding; no checkpoint implementation is recommended.*

**The stage-kind model is already an implicit effect taxonomy — formalising it is cheap and high-value (AD-11).** Invocation stages (tool/persona/provider/memory-write) are effects; expression stages are pure computation. The runtime already enforces the distinction (governance admission per invocation, journal per effect, replay re-executes nothing external). A language-level effect model would: (a) make function purity declarative when functions arrive (D4), (b) give the compiler a sound basis for what it may guarantee, and (c) preserve the WS-7 contract unchanged.

**Allocation of correctness responsibility:**

| Layer | Can guarantee |
| --- | --- |
| **Compiler/language** | Deterministic evaluation of pure expressions; declaration-before-use; no undeclared effects from pure constructs; stable identities for modules/functions (needed for replay-compatible compilation); atomic publication of multiple returns |
| **Runtime** | Journal integrity; governance admission; zero-call recorded replay; effect recording; canonical serialisation; failure taxonomy |
| **External systems** | Idempotency of re-invoked capabilities; indeterminate outcomes (a provider may answer differently) — **irreducible** |

**The critical distinction is preserved (commission §5):** repeatability is **not** deterministic re-execution of external effects. Chord's existing answer is correct and should be retained: record every effect in the journal at execution time; replay re-executes *nothing* external — zero provider/tool reinvocation, zero Registry/CSP rediscovery — and re-derives deterministic state from the journal. Language discipline strengthens what goes *into* the journal (typed, serialisable, identity-stable), not how replay behaves.

**Restart/checkpoint:** Pause #12 binds — no snapshotting, no checkpoint/resume, no automatic restart, no new runtime lifecycle state. `execution_identity.from_existing()` shows the identity layer anticipates resume, but there is no suspension machinery, the journal is in-memory/execution-scoped, and durable journal persistence is RESERVED (S-2). **Recommendation: do not implement checkpoints now.** If restart is ever commissioned, the prerequisite sequence is: durable journal → typed serialisable execution state → safe checkpoint boundaries at stage/join scope — a separate Authority decision entirely.

---

## 8. D8: Strategic Roadmap

*Phased, with decision gates and dependencies on ECOS/DX/GOV (AC-11). Minimal viable computational core identified (AC-13).*

**Minimal viable computational core (essential vs desirable):** arithmetic + string operators; expression-position collection literals; functions with multiple named returns; typed errors mapped to WS-7; structs + interfaces; modules with import/export; declaration-before-use with explicit boundary types. *Desirable, later:* comprehensions/collection libraries, gradual inference, effect annotations, WASM target, mesh/fabric keywords (only if demonstrated).

| Phase | Content | Dependencies | Decision gate |
| --- | --- | --- | --- |
| **Phase 0 — Consolidation** (Python, no language change) | NATOS v1/v2 consolidation + hardening-module dedup (§6.2-2); blueprint corpus regeneration (R-32 P2, *separate Authority* — 58/58 ecosystem blueprints unparseable, zero evolved-language adoption outside test corpora per BLOCK-SCOPE §16); BLOCK-SCOPE P1 sequencing-default decision disposition | None | Gate 0: NATOS schema-drafting authority; R-32 remediation authority |
| **Phase 1 — Minimal computational core through Python lowering** | Arithmetic, expression-position collections, functions/multiple returns, typed errors (envelope-style, WS-7-mapped), structs+interfaces — all incremental through the existing parser→AST→FileIR→EffectiveIR→Scena pipeline (AC-13); no backend work | ECOS (concern RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY lands first); DX | Gate 1: language-extension commission per feature cluster; reserved-word/grammar-epoch discipline as in LE-M2..M4 |
| **Phase 2 — Contract freeze** | Formalised NATOS schema (§6.2-1); typed arg/error envelopes; **typed expression-evaluator contract** replacing `PredicateIR.expression: str` carriage; kernel-boundary freeze of the persisted Scena contract | Phase 1 (typed errors define envelope needs) | Gate 2: kernel-boundary ratification — nothing may break this contract afterwards without Authority |
| **Phase 3 — Go backend** | ANTLR Go target for the frozen grammar; Scena-contract consumer; goroutine join scopes; golden/dark parity suites against both runtimes; single binary; TinyGo→WASM follow-on | Phase 2 (frozen contract); FM-M9 two-runtime conformance methodology | Gate 3: parity conformance acceptance before any standalone release |
| **Phase 4 — Real distributed substrate** | Real transport, node identity/addressing, cross-node quorum replacing in-process futures, durable journal, partial-failure semantics | ECOS (Sutarti distributed runtime); GOV | Gate 4: distributed governance/attribution model ratified before multi-node execution is authorised |
| **Phase 5 — Mesh/fabric language primitives** | Only if Phase-4 experience demonstrates requirements not expressible via `parallel`/`with`/quorum/Registry | Phase 4 + DX + GOV | Gate 5: demonstrated-need evidence review (per commission §3 standing constraint) |

**Risk register (per phase):** Phase 1 risks grammar-epoch/evolution discipline erosion (mitigated: existing pin/graduation machinery); Phase 2 risks freezing a contract that leaks Python assumptions (mitigated: contract review against the expression-evaluator gap first); Phase 3 risks two-runtime drift (mitigated: parity suites as acceptance, not aspiration); Phases 4-5 risks distributed semantics outrunning governance (mitigated: Gate 4 ordering).

---

## 9. Acceptance Criteria Matrix

| Gate | Requirement | Result | Evidence |
| --- | --- | --- | --- |
| AC-01 | Capabilities verified against production code/grammar/AST/IR/tests/WS-LE evidence | **PASS** | §1 D1 baseline; live-tree citations at HEAD `1a8216b6`; WS-LE acceptance record (LE-M1..M4) |
| AC-02 | Every proposed capability classified existing/partial/absent/investigation | **PASS** | §2 D2 matrix — all 12 commissioned areas classified |
| AC-03 | Explicit feasibility dispositions for functions/returns/errors/structs/objects/arrays/maps/modules | **PASS** | §2 D2 matrix dispositions column |
| AC-04 | Multi-file loading, parsing, dependency resolution, compilation requirements documented | **PASS** | §1.4 (single-source `parse_chord_text` `chord/parser/ast.py:2644`); §4.1-6 modules; §8 Phase 2 |
| AC-05 | Python-specific runtime/lowering assumptions identified | **PASS** | §1.5; §3-B expression-carriage gap; §6.1 Python-native everything |
| AC-06 | ≥3 standalone compilation architectures compared | **PASS** | §3 D3 — A/B/C compared across 6 dimensions + later options |
| AC-07 | Mesh/fabric assessed against existing constructs (no semantic duplication) | **PASS** | §5 D5 — parallel/quorum/with/Registry coverage mapped; infrastructure-not-syntax finding |
| AC-08 | NATOS assessed against existing contracts; extensions separated | **PASS** | §6 D6 — §6.1 verified state vs §6.2 extension proposals |
| AC-09 | Restart/replay/distributed-failure guarantees distinguished | **PASS** | §6.2-4 (invocation ≠ replay ≠ checkpoint migration); §7 D7 responsibility table |
| AC-10 | Proposals do not silently invalidate existing semantics | **PASS** | §2 cross-cutting note; D4 reuse of WS-7 taxonomy and on_error contract; no grammar/runtime change performed |
| AC-11 | Phased roadmap with ECOS/DX/GOV dependencies | **PASS** | §8 D8 phase table + risk register |
| AC-12 | Every recommendation carries evidence/consequences/complexity/unresolved decisions | **PASS** | §11 AD determinations each carry position/evidence/alternatives/risks/confidence/timing |
| AC-13 | Incremental-via-Python-lowering path identified | **PASS** | §8 Phase 1 (whole minimal core through existing pipeline) |
| AC-14 | No implementation/grammar/parser/protected-artefact modification | **PASS** | Read-only assessment; no source, grammar, AST, IR, runtime, NATOS, fixture or XM8 change; scratch-free commit containing only this package |

**14/14 evidenced assessments.**

---

## 10. Architectural Determinations

*Recommendations for future ratification — not decisions delegated to the executor.*

### AD-01: Should Chord become independently executable?

**Position: YES — via a portable kernel, not a full-runtime port.** Standalone means: compiled Scena + minimal kernel + authorised tools, reachable without the full Chorais platform, with governance reached through NATOS envelopes.
*Evidence:* persisted Scena already `__ir_type`-tagged and sealed (`scena/canonical.py`); runtime core is stdlib-only in its concurrency/canonicalisation spine.
*Alternatives:* stay hosted forever (Option A) — forfeits deployment reach; full-platform port — prohibitive (~254k LOC) and unnecessary.
*Risks:* kernel boundary leakage; governance bypass in standalone mode.
*Confidence:* High. *Timing:* decision at Phase-2 gate.

### AD-02: Should Chord adopt a small conventional computational core?

**Position: YES.** Without arithmetic and functions Chord cannot compute at all; the gap is structural, not stylistic.
*Evidence:* `Chord.g4:1045` (no arithmetic); no function-call expressions; computation delegated to tools.
*Alternatives:* stay declarative-only and push all computation into tools — preserves purity but caps the language below "programming language" permanently, and every trivial computation costs a tool round-trip.
*Risks:* core creep into a general-purpose language (mitigated by the minimal-core discipline in D4).
*Confidence:* High. *Timing:* Phase 1, after ECOS block-admissibility concern lands.

### AD-03: Declaration-before-use and explicit typing as language principles?

**Position: YES — declaration-before-use and explicit boundary types; inference permitted at internals (gradual).**
*Evidence:* existing `let`/`define` discipline already imposes declaration-before-use; stage kinds are explicit and never inferred; Pascal-style discipline fits the declarative heritage.
*Alternatives:* full inference — undermines replay-attributable identities and boundary clarity.
*Risks:* verbosity at boundaries (accepted; DX can later add defaults).
*Confidence:* High. *Timing:* Phase 1 (with the core).

### AD-04: Multiple named returns and statically checked typed errors?

**Position: YES to both.** Go-style multiple named returns with atomic publication align with the `define` single-assignment discipline; typed errors should be envelope-style and **mapped onto the WS-7 taxonomy, not a second one**. `on_error` remains the final governed disposition boundary (LE-M4 normative contract); try/catch/finally remains the reserved finer-grained DX/RC protocol.
*Evidence:* WS-7 canonical taxonomy already exists runtime-side; `ErrorNormalization` shows envelope-shaped error records already in NATOS.
*Alternatives:* exceptions — contradict the evidence-first, no-undeclared-effects model; single-return + tuple — weaker than named atomic publication for agent workflows.
*Risks:* two error vocabularies if mapping is lax — the mapping must be normative.
*Confidence:* High. *Timing:* Phase 1 (with functions).

### AD-05: Modules and separate compilation?

**Position: YES.** Required for any non-trivial standalone use; the parser/AST/IR architecture accommodates a module layer without fundamental reconstruction.
*Evidence:* single-source parse today (`ast.py:2644`); `imports` is persona composition, not file import (`Chord.g4:1310`) — the keyword namespace for a true `import` is open; JSON-dict AST carriage already supports cross-file symbol carriage.
*Alternatives:* none credible for standalone use.
*Risks:* dependency-graph/cyclic-import machinery is genuinely new compiler infrastructure; module identity stability is required for replay-compatible compilation.
*Confidence:* Medium-High (feasibility clear; effort non-trivial). *Timing:* Phase 1 tail / Phase 2.

### AD-06: Backend-independent canonical IR as compilation authority?

**Position: YES — the persisted Canonical Scena is the natural candidate and should be formally frozen as the compilation authority.**
*Evidence:* frozen dataclasses → `__ir_type`-tagged JSON (`scena/canonical.py:54-93`); hashing/sealing persistence spine; EffectiveIR carriage already JSON-dict based.
*Gap:* typed expression evaluator to replace `PredicateIR.expression: str` — the single largest portability blocker; must be closed at Phase 2.
*Alternatives:* invent a new IR — wasteful; keep stringly predicates — blocks every native backend.
*Risks:* freezing too early bakes in gaps (mitigated by sequencing: freeze after Phase 1 settles the core).
*Confidence:* High. *Timing:* Phase 2 gate.

### AD-07: Python as reference execution backend?

**Position: YES, retain.** The reference backend carries governance, conformance methodology (FM-M9) and the full test estate (~456k LOC); it is the semantic ground truth against which any Go/Rust/WASM backend is parity-tested.
*Evidence:* FM-M9 production-conformance precedent from LE-M1..M4; existing conformance suite scale.
*Alternatives:* immediate Python retirement — loses the reference; nothing to compare against.
*Risks:* reference/backend divergence (mitigated: parity suites as acceptance gates).
*Confidence:* High. *Timing:* standing decision, reaffirm at Phase 3.

### AD-08: Go or Rust as first alternative backend?

**Position: GO first.**
*Evidence:* ANTLR ships a Go target (grammar stays source of truth); goroutines map 1:1 onto the `ThreadPoolExecutor`-per-join-scope concurrency model (`parallel_coordinator.py:42`); single static binary directly solves standalone deployment; TinyGo offers a WASM follow-on.
*Alternatives:* **Rust** — stronger guarantees (exhaustive enums fit typed errors well, no GC, memory safety) but materially higher porting cost and slower iteration; recorded as the alternative and a legitimate second backend after the kernel boundary matures. **WASM-only** — premature without the kernel contract.
*Risks:* two-runtime conformance burden; Go's garbage collector vs strict determinism expectations (mitigated: determinism is enforced by the contract and journal, not by GC behaviour).
*Confidence:* Medium-High. *Timing:* Phase 3, gated on Phase 2 contract freeze.

### AD-09: NATOS as common cross-runtime execution envelope?

**Position: YES — after consolidation and schema formalisation.** NATOS' identity/provenance layer is genuinely strong and is exactly what cross-runtime governance needs; but today it is split (v1/v2, no bridge, duplicate hardening) and defined only in Python code.
*Evidence:* §6.1.
*Alternatives:* define a new interop protocol — redundant; NATOS exists, is identity-first, and is already the platform's envelope layer.
*Risks:* schema freeze before v1/v2 consolidation ratifies debt; typed-envelope extension must be versioned.
*Confidence:* High (conditional on Phase 0/2 work). *Timing:* Phase 0 (consolidation) → Phase 2 (formalisation).

### AD-10: Mesh/fabric stay runtime capabilities until demonstrated?

**Position: YES.** Keep both out of the language until Phase-4 runtime experience demonstrates requirements `parallel`/`with`/quorum/Registry cannot express (commission §3 standing constraint upheld).
*Evidence:* §5 D5 — full single-process coverage of fan-out/gather/quorum/replicate/reconcile semantics exists; distributed substrate is unbuilt.
*Alternatives:* keywords now — duplicate runtime concerns in grammar before the substrate exists, and would require ECOS/DX/GOV foundations that are not yet established.
*Risks:* none material from deferral; risk of *premature* keywords is semantic duplication.
*Confidence:* High. *Timing:* revisit at Phase-5 gate only.

### AD-11: Distinguish pure computation from effectful operations?

**Position: YES — formalise the existing implicit distinction at language level.** Stage kinds already encode it (invocation stages = effects; expression stages = pure); the runtime already enforces it (per-invocation governance, per-effect journaling, zero-call replay). Formalisation is cheap and unlocks: declarative function purity (D4), sound compiler guarantees (D7), and a principled basis for future checkpoint boundaries.
*Evidence:* WS-LE governance/evidence architecture; §7 responsibility table.
*Alternatives:* no formal model — compiler guarantees stay informal as the language grows.
*Risks:* annotation burden on authors (mitigated: default-by-stage-kind, explicit annotation only for functions).
*Confidence:* High. *Timing:* Phase 1 (with functions) / Phase 2 (with contract freeze).

### AD-12: Smallest credible path from today's Chord to a standalone, portable agent-native language?

**Position:** the four-step sequence, each independently valuable:

1. **Minimal computational core through Python lowering** — arithmetic + expression-position collections + functions/multiple named returns + typed errors (WS-7-mapped) + structs/interfaces + modules (§8 Phase 1). No backend work; everything rides the existing pipeline.
2. **Contract freeze** — formalised NATOS schema + typed expression-evaluator contract + persisted-Scena kernel-boundary ratification (§8 Phase 2).
3. **Go kernel** — ANTLR Go target, goroutine join scopes, parity conformance, single binary (§8 Phase 3).
4. **Distributed substrate, then (only if demonstrated) mesh/fabric language primitives** (§8 Phases 4-5).

*Evidence:* each step consumes only precedents already exercised in WS-LE (grammar epochs, parser pins, FM-M9 conformance, golden/dark/integration populations).
*Risks:* sequencing discipline — the strongest temptation is skipping step 2; doing so would repeat the stringly-carriage debt in a second language.
*Confidence:* High in direction; Medium-High in effort estimates. *Timing:* Phase gates as in §8.

---

## 11. Final Assessment

**Question:** Can Chord evolve from a declarative Chorais orchestration language into a standalone, statically analysable, portable and eventually distributed agent-native programming language, while preserving its existing execution, governance, restart and replay semantics?

**Five separate judgements:**

1. **Technically feasible: YES.** Every required mechanism has a verified precedent in the codebase: a serialisable canonical IR, a single evaluator/resolver/scheduler architecture, deterministic journal/replay, grammar-epoch discipline, and a conformance methodology (FM-M9) proven across four language milestones. The portability blockers are enumerated and bounded — chiefly the stringly-carried expression predicates and the NATOS v1/v2 split.

2. **Architecturally desirable: YES — as an *agent-native* core, not a general-purpose language.** Chord's distinctive strengths (governance-first admission, evidence-per-invocation, recorded replay, immutable state, persona as a first-class execution scope) are precisely what conventional languages lack; evolution should amplify them, and the proposed core (structs/interfaces, no classes; immutability default; effect taxonomy) is chosen to do exactly that.

3. **Compatible with existing implementation: LARGELY YES — extension-in-place.** The expression/bind layer extends without touching the single-evaluator architecture; WS-7 taxonomy, `on_error` and replay contracts are reused, not replaced. The one structural caveat: `PredicateIR.expression: str` carriage means the expression layer must be re-founded on a typed contract before any native backend — a real but bounded work item.

4. **Worth implementing: YES, incrementally.** The minimal computational core (Phase 1) is independently valuable even if no backend work ever follows — it removes the "every trivial computation costs a tool round-trip" ceiling and enables the documentation/examples backlog that is currently EVIDENCE-PENDING to demonstrate real computation.

5. **Appropriate implementation sequence:** per AD-12 — core-through-Python → contract freeze → Go kernel → distributed substrate → (conditionally) mesh/fabric keywords. The sequence is load-bearing: freezing the contract before the core settles, or building a backend before the contract freezes, would each bake in debt.

**Honest counterweights recorded for the Authority:**

- **The gap is real, not cosmetic.** With no arithmetic operators, even "basic computation" is a genuine language addition, not a polish item. Phase 1 is a language-evolution programme of LE-M2..M4 scale per feature cluster.
- **Ecosystem adoption of the existing language is zero.** The BLOCK-SCOPE §16 full-corpus sweep found no evolved-language capability (`let`/`define`/`for each`/`if`/`with`/authored `: error`) in any of 220 non-fixture Chord files, and 58/58 ecosystem blueprints fail the current parser (six unaccepted dialect forms, R-32). Sequencing therefore matters: Phase 0 blueprint regeneration and the Phase-1 core should be judged against whether real users ever author the new core — the corpus evidence argues for sequencing the core *before* investing further in ecosystem content.
- **Distributed execution is aspiration, not implementation.** No multi-node transport exists; Sutarti's bridge is in-process; the distributed-runtime programme record is an empty planned placeholder. Mesh/fabric language work would currently be keywords with no substrate — hence AD-10.
- **The journal is in-memory.** Durable persistence is RESERVED (S-2) and Pause #12 binds; restart/checkpoint capabilities are deliberately out of scope and should remain so.

---

## 12. Recording, placement and disposition

- **Recording placement:** this package is committed under `tests/results/CHORAIS-CHORD/` as a CHORD-level, post-MVP authority record. **No `.fugue/` programme records were touched** — this commission sits outside tranche CHORAIS-MVP-ER-01 and outside the WS-LE workstream; programme-level recording (session log / active-tranche append / XM8 ledger, all unchanged by this assessment) is **referred to the Authority** for direction.
- **Scope conformance:** read-only throughout — no grammar/parser regeneration, no AST/IR/runtime change, no NATOS contract change, no new keywords, no backend work, no fixture or test modification, no XM8/M7 touch, all thirteen standing pauses (incl. Pause #12) respected, FCQR statuses unchanged (R-31/R-32 remain OPEN/DEFERRED and are referenced, not mutated).
- **No remote push.** Local commit only.
- **Return:** GREEN — assessment package returned to Authority figurativelycthulhu for ratification of AD-01..AD-12 and the §11 five judgements.

**STOPPED before any implementation. Awaiting Authority disposition.**

---

End of Assessment Report.

CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-REPORT-01
