# CHORD-LANGUAGE-AND-EXECUTION-ARCHITECTURE-DIRECTION-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D1)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Draft architecture direction for Authority ratification — **NOT RATIFIED, NOT IMPLEMENTED**
Baseline: HEAD `38945003` (assessment report commit) atop verified baseline `1a8216b6`; no repository drift beyond the added untracked `Language-evolution-discussion-transcript.md` (see D8 §1)
Date: 2026-12-22

**Status preamble.** Everything in this document is a *proposal to formalise* (commission §2.5). Existing ratified instruments (WS-LE LE-M1..M4 acceptances, XM8 lockdown, M7 pins, Pause #12, R-31/R-32 FCQR statuses) remain binding and are nowhere superseded. Exploratory syntax from the transcript is never treated as current grammar (verified inventory in D2 §1 and D8 §3).

---

## 1. Language identity

**Proposed identity (reconciling all three sources):**

> Chord is a portable, statically analysable, governed, durable, event-capable agent-native programming language with a deliberately small computational core and first-class scena/persona/cluster execution.

> **[AMENDED 2026-12-22 — Authority wording adjustment adopted]** Per the Authority review recorded in `AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-REFINEMENT-REVIEW-ACCEPTANCE-01.md` (§4), the following wording is adopted as the refined identity formulation, replacing the word "durable" with "designed for deterministic durable execution" in developer-facing descriptions:
>
> Chord is a portable, statically analysable, governed, event-capable, agent-native programming language designed for deterministic durable execution.
>
> The original sentence above is preserved verbatim as the proposal under which this direction was written; it is not deleted. The adjustment distinguishes (a) the language's **intended guarantees**, from (b) the **existing recorded-replay implementation** (in-memory journal, WS-7 accepted-output contracts) and (c) the **future durable journal and restart substrate** (Phase 4, gated by Pause #12). It avoids implying that current capability already includes durable restart, and does not imply that Pause #12 has been lifted — the durable substrate remains unimplemented and its pause remains binding.

- *Transcript support:* "Chord could evolve from a declarative agent-orchestration language into a distributed, agent-native programming language" (L2403-2415); final philosophy "Chord becomes the language for expressing computation and agentic behaviour. Chorais becomes a runtime and ecosystem for executing, coordinating and governing that behaviour" (L2818-2834); "A Chord programme should be able to start as a local computation, grow into an agentic application, and eventually participate in a distributed mesh without requiring a fundamentally different programming language" (L2832). The transcript's open question "Do we want Chord to be a language that belongs to Chorais, or a language for agentic computation for which Chorais is the reference implementation?" (L2384-2388) is resolved here as the **latter** — this direction formalises the instinct recorded at L2390.
- *Assessment-report support:* AD-01 (independent executability via portable kernel), AD-06 (persisted Canonical Scena as backend-independent compilation authority), AD-07/AD-08 (Python reference, Go first alternative).
- *Commission §3.1:* adopted as stated — portable kernel over full Chorais port; Python reference; Go gated-first; Rust/.NET/WASM/native future candidates, **not simultaneous deliverables**.

**Chorais' role:** reference managed execution environment, not the sole future host. Governance (GOV) remains the authority for admission everywhere; a standalone kernel executes under the same declared capability and governance contracts (D3, D4).

## 2. Non-goals (first increments — binding on all roadmap phases)

Drawn from transcript L2707-2746 (the transcript's own resistance list), commission §3.2, and the assessment report's struct+interfaces recommendation:

1. **No classes or inheritance.** Structs (immutable records), interfaces, modules and functions form the computational core. The transcript independently reaches the same position ("Classes and inheritance: Not initially", L2741).
2. **No general-purpose threads.** Concurrency remains the runtime's execution semantics (`parallel`, join scopes, quorum strategies) — "Native threads: No, use execution semantics" (L2742).
3. **No direct networking primitives.** Communication is expressed as `event`/`signal`/`hook` semantics carried by the runtime; sockets/HTTP are never language-level ("Direct networking primitives: Not initially", L2743).
4. **No manual memory management.**
5. **No silent mutability.** `let mut` is NOT introduced silently — versioned/mutable state is a separate assessment against the immutable `let`/`define` contracts (§6.3 below; commission §3.2).
6. **No distributed shared mutation.** "I would not allow ordinary let mut to imply shared distributed mutable state. That should require a separate, explicit contract." (transcript L3199-3201; commission §3.2).
7. **No new error taxonomy competing with WS-7.** Language-level typed errors map onto the WS-7 canonical taxonomy (commission §4 AD-04 posture).
8. **No checkpoint/restart implementation.** Pause #12 binding; durability design only (§7; commission §3.4).
9. **No second evaluator, resolver or scheduler; no transport protocol invention** ("Avoid inventing unnecessary transport protocols", transcript L1137; NATOS is not transport — D8 §5).

## 3. Current evidence base (summary — full citations in D8)

| Fact | Status | Source |
| --- | --- | --- |
| No arithmetic/comparison-only expressions; no function-call expressions | VERIFIED | `chord/grammar/Chord.g4:1045`, `chord/parser/ast.py:2481` |
| Immutable `let`, stage-level `define`, closed scope kinds, zero mutability | VERIFIED | `chord/ir/types.py:157-165`, `chord/ir/builder.py:1701/4605` |
| Bounded `for each`, persona `with`, authored `: error`, `on_error` | VERIFIED (WS-LE LE-M1..M4 accepted) | WS-LE acceptance records |
| Single evaluator/resolver/scheduler; canonical `__ir_type`-tagged Scena | VERIFIED | `chorais/scena/canonical.py:54-93` |
| Stringly-carried predicates (`PredicateIR.expression: str`) | VERIFIED — largest portability gap | assessment report §3-B |
| NATOS v1/v2 coexistence, no v1↔v2 bridge (one-way →v1 converters) | VERIFIED | `chorais/natos/natos_envelope.py:192`, `envelope_converters.py` |
| Journal in-memory, execution-scoped; durable persistence RESERVED (S-2) | VERIFIED | `accepted_output_journal.py` |
| No multi-node transport (Sutarti bridge in-process) | VERIFIED | `sutarti/engine/communication/transport.py:8-17` |
| No checkpoint/restart machinery | VERIFIED — Pause #12 | ADR-0162 / RC-WS3D-1 |
| 58/58 ecosystem blueprints unparseable; zero evolved-language adoption outside test corpora | VERIFIED (R-32) | BLOCK-SCOPE §16 |
| Transcript's "numeric types and comparisons / conditionals and loops / let mut" as WS-LE foundations | **DRIFT — not accurate as built** | transcript L2878-2885 vs repo facts |

## 4. Semantic domains of the proposed language

Four domains, each with its own contract; the load-bearing discipline is that **they never collapse into one another**:

1. **Computation** — deterministic evaluation over typed values. Pure expressions and `pure function`s. Compiler-guaranteeable (D4 responsibility table).
2. **Effects** — declared, governed interactions with capabilities (tools, personas, providers, memory, authority). Runtime-enforced: governance admission per effect, journal per effect.
3. **Durable execution memory** — accepted outputs as immutable execution facts (§7). The boundary between computation/effects and memory is where restart/replay correctness lives.
4. **Communication** — outbound `event`/`signal` and inbound `hook` (§8). The boundary between an execution and the world outside it.

The transcript arrives at the same partition from the state side: immutable computational state / mutable execution state / external-effect state (L2916-2962) and the mutation taxonomy local/persistent/shared/external (L3187-3201). The commission's four domains and the transcript's state classes are two views of one model; D4 reconciles them.

## 5. Contracts carried by the language

| Contract | Content | Primary evidence |
| --- | --- | --- |
| Effect contract | Every effectful construct declares its effect class (`pure`, `invoke`, `memory`, `knowledge`, `network`, `authority`) | transcript effect table L2576-2582; signatures L3043-3129 |
| Error contract | Separate statically checked `throws` channel; typed errors mapped to WS-7; exhaustive handling; no implicit generic conversion | transcript L3362-3367, L3444-3452, L3528-3530, L3711-3722; WS-7 taxonomy |
| Return contract | Multiple positional/named returns; atomic successful publication; partial results are a declared capability, never an accident | transcript L3283-3341, L3569-3597 |
| Admission contract | Programme capability manifest vs host capability manifest; three admission gates (D3 §5); "a manifest is a statement of requirements, never a grant of permission" | commission §3.5; transcript backend-manifest sketch L3953-3986, "Discovery does not confer execution authority" L599, L1805-1811 |
| Durability contract | Accepted-output invariants; replay/restart separation; uncertainty handled as first-class outcome (D4) | commission §3.4; transcript L2984-3001, L3480-3500, L3532-3567 |
| Communication contract | event/signal outbound; hook inbound; no synchronous self-callback; correlation ≠ authority; host policy owns delivery semantics (D4 §4) | commission §3.3 |
| Identity contract | Capability / participant / runtime / endpoint / deployment / execution identities never collapse | transcript L1001-1010, L2616-2624 |
| Portability contract | Behaviour defined by Chord, not the backend ("Portable semantics" principle, transcript L3206-3212); canonical Scena as compilation authority (AD-06) | assessment report AD-06; transcript L2159-2165 |

## 6. Computational core (near-term)

### 6.1 Adopted core (order per D5 sequencing)

1. Arithmetic and string operators on typed scalars (the single most material gap — verified absent, `Chord.g4:1045`).
2. Expression-position collection literals (list/map admissible where expressions are).
3. Functions: typed parameters, declared effects, returns — with the transcript's `pure function` / `effects invoke` signature style as the design reference (L3054-3067), never as existing grammar.
4. Modules with `import`/`export`, public/private, acyclic dependency graphs, declaration-before-use across files.
5. Multiple named/positional returns with atomic publication (transcript L3315-3325, L3569-3597).
6. Typed errors on a separate channel, WS-7-mapped, exhaustive handling, `?`-style propagation with contract compatibility (transcript L3511-3530 — design reference only).
7. Immutable records (structs) and interfaces.
8. Declaration-before-use **refined per transcript L3223-3245**: the essential guarantee is *"Every reference must resolve unambiguously to a declared symbol before execution"* — declaration-before-execution, not reproduction of Pascal's exact source ordering.

### 6.2 Controlled internal inference

Explicit boundary types (signatures: parameters, returns, errors); internal expression types may be inferred (gradual). Stage kinds remain explicit and never inferred (existing precedent). Boundary type declarations are what the capability manifest and NATOS envelopes consume (D3).

### 6.3 Mutability posture (explicitly deferred, not silently introduced)

The transcript proposes `let mut` for explicitly mutable locals (L2933-2947, L3178-3182) and classifies mutation into local/persistent/shared/external (L3187-3201). This direction **assesses but does not adopt** `let mut`:

- Existing contracts: `let` immutable, `define` single-assignment stage-level publication; zero mutability is load-bearing for recorded-replay trust.
- A future `let mut` (if ever ratified) would be: local-scoped, explicit, observable at execution boundaries, and **never** implying persistent/shared/external mutation (transcript L3168-3170, L3199-3201).
- Versioned state and durable mutable state require separate authority assessment against the accepted-output model (D4 §6) — recorded as an open decision (D6, ND-6).

## 7. Durable execution memory (design formalisation — no implementation)

**Proposed invariant (formalising commission §3.4, supported by transcript material):**

- **I-1:** Accepted outputs are immutable durable execution facts. Once accepted (WS-7 accepted-output contract), an accepted output is reusable on restart and is never re-derived by re-executing the external effect that produced it.
- **I-2:** Recorded replay does not reinvoke accepted external effects. Zero provider/tool reinvocation, zero Registry/CSP rediscovery (existing WS-7/WS-LE contract, unchanged).
- **I-3:** Restart/resume executes only eligible outstanding work; accepted outputs are consumed as inputs, not recomputed.
- **I-4:** Recorded replay, restart/resume, new execution and external delivery are four distinct lifecycle operations with four distinct identity/evidence regimes (D4 §2).
- **I-5:** No accepted output is not proof that an external effect never happened. Absence of journal evidence leaves the outcome **indeterminate**, requiring invocation identity + intent evidence + idempotency or outcome reconciliation — the transcript's four restart possibilities and `OutcomeUnknown(execution_id)` variant (L3480-3500, L3532-3567) are the design reference; "Chord must not blindly repeat the operation" (L3560-3567).
- **I-6:** Memory providers and Abyss are storage abstractions subject to canonical acceptance/integrity semantics; they never redefine what acceptance means (assessment report §6.1 — Abyss in-memory/file backends, v1/v2 ref grammars).
- **I-7:** Local lexical state, versioned (mutable) state and durable accepted outputs are three different things with three different evidence regimes (D4 §6).
- **I-8 (binding):** Pause #12 remains binding. **No checkpoint/restart implementation is authorised by this direction.** The transcript's `checkpoint` keyword (L3019-3029) and compiler-generated checkpoints (L3032-3041) are recorded as future design inputs requiring a separate Authority instrument that would also have to address Pause #12 explicitly.

## 8. Internal continuation versus external communication (formalisation)

The commission's five concepts, formalised as a coherent boundary model (full matrix in D2; boundary model in D4):

| Concept | Direction | Boundary relationship | Core rule |
| --- | --- | --- | --- |
| `function` | internal | none — ordinary call within an execution | typed reusable computation with declared effects |
| `callback` | internal continuation | stays within its owning execution's lifecycle | statically declared continuation: owner / trigger / lifetime / identity / effect; exists because its **durable lifecycle** (may outlive the code path that declared it, resumable at a declared continuation point) is unlike an ordinary call |
| `event` | outbound | crosses boundary outward, response not expected | occurrence announcement; never synchronously calls back into its originating execution |
| `signal` | outbound | crosses boundary outward, response expected (asynchronously) | intent/request; any response arrives as external input through a hook — never synchronously |
| `hook` | inbound | the only external→execution admission boundary | admits only communications originating outside the owning execution boundary; governance-gated; correlation is not authority |

**Binding rules (from commission §3.3, formalised):**

- R-1: Events and signals shall not synchronously call back into their originating execution.
- R-2: Hooks shall only admit communications originating outside their owning execution boundary.
- R-3: Correlation (execution id, trace id, reply-to) is **not** authority and never implies implicit continuation.
- R-4: Delivery, ordering, retention, redelivery and event durability are **host policy**, not unconditional language guarantees (host-controlled event durability — D3 §5 manifest field `durability`).
- R-5: Once external input is admitted into durable execution, accepted decisions and outputs must be attributable and replayable (I-1 applies from the admission point onward).
- R-6: Resumption of a suspended execution by externally received signals, if ever authorised, occurs **only** through a governance-admitted hook delivery that maps to a declared callback continuation point; the host records admission evidence; resumption is a governance decision expressed through the hook, never a language-level side effect of the signal. (Design position; requires future GOV/ECOS ratification — D6, ND-4.)
- R-7 (AR-02 refinement, 2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01): A callback is triggered only by an **internal execution condition** — accepted stage/function completion, dependency satisfaction, or an authorised internal lifecycle boundary. External `event`/`signal` communications can never invoke a callback directly; they enter through a governed `hook`, and any consequence reaching internal continuation is an admitted internal condition under the owning execution's contract. Callback distinctness derives from declared owner, trigger, identity, effects and continuation lifecycle — **not from duration alone**; an ordinary in-frame function remains a function. Hook-driven resumption (R-6) is one optional candidate future model, not an inevitable pathway (AR-04).

### 8.1 The "signals" collision — resolved (AC-01/AC-04 obligation)

Three distinct things have been called "signals"; they must not share one semantic channel:

1. **Execution signals (transcript L3631-3652):** non-fatal execution information — warnings, degraded-provider observations, retry observations. A third outcome channel alongside Values and Errors: "Signals would not be ordinary return values. They could participate in execution traces and observability." Explicitly "kept distinct from Lattice's domain-level Signals" (L3652).
2. **External-control `signal` (commission §3.3):** an outbound asynchronous intent/request language primitive — this is **not in the transcript**; it is Authority-side design to formalise here.
3. **Lattice domain-level Signals:** knowledge-domain constructs with their own authority model.

**Resolution proposed:**

- The language keyword `signal` (if ratified) denotes **only** sense 2 — the outbound intent/request primitive.
- Sense 1 is renamed in all future design language to **execution notices**: a runtime/observability construct (trace/provenance side-channel), never a keyword, never control flow, never the error channel. The transcript's own table (Values/Errors/Signals) becomes Values/Errors/Notices.
- Sense 3 remains Lattice-internal with independent knowledge authority ("A Graphiti fact should not automatically become an authoritative Lattice assertion", L1709; Lattice retains independent knowledge authority — commission §3.6).
- Neither notices nor `signal` ever share a channel with the error channel (transcript's separate-`throws` decision, L3711-3722) or with events (sense 2 is request-shaped; `event` is announcement-shaped).

## 9. Capability-aware lowering and admission (summary — full proposal in D3 §5)

Two manifests, three gates, one principle:

- **Programme capability manifest** — statically derived from the IR at compile time, versioned: internal callbacks, event emissions, signal routing, hook subscriptions, effect classes, schemas, storage/durability requirements, placement, runtime-version requirements, required services, governance obligations.
- **Host/backend capability manifest** — separately advertised by each runtime/backend (design reference: transcript sketch L3968-3986 — "A runtime should never silently approximate unsupported Chord semantics").
- **Three distinct admission gates:** (1) compilation validation (manifest consistent with IR; mandatory-unsupported fails closed); (2) host support negotiation (requirements ⊆ advertised capabilities; optional capabilities require explicit declared fallback); (3) independent governance admission (GOV authorises; the manifest never grants permission).
- Dynamic recipients/effects remain within conservative declared bounds (declared capability classes / schema families, not open-ended identities).

## 10. Distributed semantics and interoperability (summary — full matrix in D2 §3)

The transcript's own analysis is adopted with its own de-scoping intact:

- **Hybrid design (transcript Option C, L451-459):** `mesh` as an execution context; composable qualifiers (`across`, `placement`, `quorum`) where existing constructs permit; genuinely new operations only for semantics existing constructs cannot express — the transcript names `dispatch` and `gather` as the strongest new-candidate pair.
- **Load-bearing separations preserved:** execution quorum ≠ decision quorum/arbitration ("A completion quorum must never silently become a governance quorum", L340; P4 "Execution coordination is not governance", L605-607); gather ≠ consensus ("Gathering means collecting. Consensus means deciding.", L279-287); five replication variants (execution/result/memory/Registry/knowledge) never implied by one statement (L357-364); `reconcile` deferred until authority/consistency contracts exist (L415-417); snapshot membership by default, elastic future (L529-535); **P5 local execution remains a valid mesh realisation** (L609-611).
- **The transcript's parking decision stands:** "No new mesh language primitives or implementation programme are warranted at this stage" (L1055-1069). This direction designs **static distributed capability contracts** (manifest fields, identity distinctions, D3 §5) now; language primitives remain Phase-5-gated (AD-10 retained).
- **Layering (transcript L4013-4043, L3929-3934, L933-955):** Registry discovers/selects; Sutarti transports/routes; NATOS carries versioned execution envelopes; Chord IR defines semantics; Chorais/kernel executes; GOV authorises; Lattice retains independent knowledge authority. **NATOS is not transport.** Sutarti is not the Registry.
- **Common executable-capability abstraction:** assessed and supported as a *design* direction (persona / cluster / exported function-module / Chord programme / remote runtime / foreign execution adapter), with the transcript's own cautions intact: ordinary internal functions stay ordinary — only explicitly exported capabilities become Registry-eligible (L2674-2682); start with a narrow executable-capability interface (trap A, L1779-1811); adapters declare weaker guarantees (trap B); adapters never bypass governance (trap C).
- **Accurate gap statements (no overclaim):** no v1/v2 bridge exists; no multi-node execution exists; the transcript's "That's already distributed execution" claim (L698-705) is **not supported** by the current implementation (in-memory Sutarti transport) and is recorded as a contradiction in D8 §4.

## 11. Portability and execution architecture (summary)

- Canonical Scena (`__ir_type`-tagged, sealed) is the proposed backend-independent compilation authority (AD-06, conditional): the one structural prerequisite is a **typed expression IR** replacing stringly-carried predicates — the single highest-value preparatory work item (D3 §2).
- Compilation architecture follows the transcript's direction-change: Chord source → Parser → Semantic analysis → **Canonical IR** → Backend; never independent per-backend lowerers from the AST (L2159-2165).
- Backend capability manifests prevent silent semantic approximation (transcript L3984-3986).
- Python remains the reference backend and semantic ground truth (AD-07); Go is the first alternative, gated on the frozen contract (AD-08); "we could commit to [independent executability] without immediately undertaking [native compilation]" (L2392-2394).
- Conformance vectors (golden/dark/integration parity suites across backends) are the acceptance mechanism — precedent: FM-M9 production conformance across LE-M1..M4.

## 12. Implementation sequencing (summary — full plan in D5)

Phase 0 consolidation (no language change) → Phase 1 Python-first minimal computational slice (the **RC entry candidate**) → Phase 2 contract freeze (typed expression IR, serialisation/identity, NATOS schema) → Phase 3 Go kernel → Phase 4 durability substrate + communication primitives → Phase 5 distributed substrate, mesh qualifiers only if demonstrated. Decision gates between every phase; nothing in this document releases a phase.

*AR-01/AR-05 refinement (2026-12-22, refinement instrument AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01):* Phase 0 is split into **P0-A** (evidence, design and decisions — no product change) and **P0-B** (separately commissioned remediation — NATOS consolidation, blueprint regeneration), removing the false no-product-change classification; Phase 1 is an **independently commissionable slice portfolio** (P1-M0..P1-M6) rather than one delivery block, with the minimal typed ExpressionIR design (**P1-M0**) accompanying first arithmetic (**P1-M1**) instead of waiting for the Phase 2 freeze. Revised roadmap: D5 Revision 01. The programme remains NOT STARTED; ratification fixes direction, not scheduling.

## 13. What this direction does NOT do

- It does not ratify any keyword, grammar change, or semantics change.
- It does not implement, prototype, or regenerate anything.
- It does not close WS-LE (D7 states the closure dependencies).
- It does not release Pause #12, alter XM8/M7, mutate FCQR statuses, or supersede any prior instrument.
- It does not treat transcript syntax as grammar, or the commission's §3 directions as implemented semantics.

**STOP at Authority review.**

---

End of D1.

CHORD-LANGUAGE-AND-EXECUTION-ARCHITECTURE-DIRECTION-01
