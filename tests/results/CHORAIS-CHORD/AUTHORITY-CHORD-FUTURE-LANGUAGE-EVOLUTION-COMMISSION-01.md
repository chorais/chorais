# AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01

**Instrument:** AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01
**Status:** COMMISSIONED FOR DESIGN AND EVIDENCE RETURN; NOT RATIFIED FOR IMPLEMENTATION
**Authority:** figurativelycthulhu
**Executor:** Zed
**Programme placement:** CHORD programme-level future concern; RC candidate, outside CHORAIS-MVP-ER-01 and WS-LE implementation scope
**Disposition:** Local preparation, assessment, recording and return to Authority. No remote push.

---

## 1. Commission and intent

Zed is commissioned to create a consolidated, evidence-grounded **CHORD-LANGUAGE-AND-EXECUTION-ARCHITECTURE-DIRECTION-01** and supporting decision/implementation-gate package. Reconcile the existing post-MVP language architecture and portability report, the complete `Language-evolution-discussion-transcript.md`, and the Authority's subsequent discussion of deterministic durable execution memory, function/callback separation, events/signals/hooks, host-controlled event durability, static capability extraction and host admissibility.

The goal is a viable, feasible, implementable near-term direction, with a bounded RC entry path, while preserving the longer-term agent-native, portable and distributed language vision. This commission authorises **architecture, inventory, feasibility analysis, documentation and proposed ratification**, not grammar, runtime, checkpoint, transport, governance or certified-surface implementation.

## 2. Binding source material and evidence hierarchy

1. `CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-REPORT-01.md`, including D1-D8, AC-01..AC-14, AD-01..AD-12 and five §11 judgements; local report commit `38945003`, baseline `1a8216b6` as reported. Independently verify repository facts against current HEAD and record any drift.
2. `AUTHORITY-CHORAIS-CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-01.md`.
3. `Language-evolution-discussion-transcript.md` in full, including its changes of direction and explicit correction that **DX means Developer Experience**, not distributed execution.
4. Current WS-LE closure and preservation evidence, WS-7 accepted-output/replay contracts, WS6-C/WS6-D identity, attribution, cluster and decision contracts, current EffectiveIR/Canonical Scena, NATOS v1/v2 and Registry/Sutarti implementation.
5. The Authority design directions recorded in §3 below. Treat these as **proposals to formalise**, not as proof of implemented semantics.

Do not treat exploratory syntax in the transcript as current grammar or already-ratified language design. Distinguish confirmed source facts, existing Authority restrictions, candidate architectural decisions, and implementation proposals. Do not silently supersede prior Authority instruments.

## 3. Architectural direction to reconcile

### 3.1 Language identity

Chord is proposed as a **portable, statically analysable, governed, durable, event-capable agent-native programming language** with a deliberately small computational core and first-class scena/persona/cluster execution. Chorais is the reference managed execution environment, not necessarily the sole future host. A portable kernel is preferred over a full Chorais runtime port. Python remains reference backend; Go is the first preferred alternative subject to a frozen conformance contract; Rust/.NET/WASM/native remain future candidates, not simultaneous deliverables.

### 3.2 Computational core

Assess arithmetic and typed expression semantics; immutable bindings; collections; declaration-before-use via static symbol resolution; explicit boundary types with controlled internal inference; functions; modules/imports/exports; immutable records/interfaces; multiple named and positional returns; atomic successful return publication; typed errors with explicit propagation and WS-7 mapping; pure/effectful declarations. Avoid classes/inheritance, general-purpose threads, direct networking and manual memory management in the first increment. Do not silently introduce `let mut` or distributed shared mutation: assess versioned state separately against existing immutable `let`/`define` contracts.

### 3.3 Internal continuation versus external communication

Evaluate distinct candidate language concepts/keywords:

- `function`: typed reusable computation, with declared effects.
- `callback`: statically declared internal continuation, owner/trigger/lifetime/identity/effect contract, distinct from an ordinary function when its durable lifecycle warrants this.
- `event`: outbound occurrence announcement.
- `signal`: outbound asynchronous intent/request.
- `hook`: externally triggered inbound admission boundary.

Events and signals shall not synchronously call back into their originating execution. Hooks shall only admit communications originating outside their owning execution boundary. Correlation is not authority or implicit continuation. Delivery, ordering, retention, redelivery and event durability are host policy, not unconditional language guarantees. Once external input is admitted into durable execution, accepted decisions and outputs must be attributable and replayable. Clarify how externally received signals may, if ever, request resumption of a suspended execution without bypassing governance. Resolve the transcript's earlier use of "signals" for nonfatal diagnostics versus the newer external-control signal proposal: these must not accidentally share one ambiguous semantic channel.

### 3.4 Durable execution memory

Define proposed invariant: accepted outputs are immutable durable execution facts, reusable on restart; recorded replay does not reinvoke accepted external effects; restart executes only eligible outstanding work. Explicitly separate recorded replay, restart/resume, new execution and external delivery. Distinguish no accepted output from proof that an external effect never happened; require invocation identity, intent evidence, idempotency or outcome reconciliation. Treat memory providers and Abyss as storage abstractions subject to canonical acceptance/integrity semantics, not authorities that redefine acceptance. Preserve Pause #12 and the current in-memory journal limitation: **no checkpoint/restart implementation is authorised here**. Examine how local state, versioned state and durable accepted outputs differ.

### 3.5 Capability-aware lowering and admission

Specify a versioned, statically derived **programme capability manifest** and separately advertised **host/backend capability manifest**. Cover internal callbacks, event emission, signal routing, hook subscriptions, effect classes, schemas, storage/durability, placement, runtime versions, required services and governance obligations. Define compilation validation, host support negotiation and independent governance admission as distinct gates. Mandatory unsupported capabilities fail closed; optional capabilities require explicit fallback. Dynamic recipients/effects must remain within conservative declared bounds. A manifest is a statement of requirements, never a grant of permission.

### 3.6 Distributed semantics and interoperability

Assess the transcript's seven candidate primitives individually: `mesh`, `across`, `dispatch`, `gather`, `quorum`, `replicate`, `reconcile`. Prefer the transcript's hybrid design: mesh context and composable qualifiers where justified, new operations only for genuinely distinct semantics. Keep execution quorum separate from decision quorum and arbitration; distinguish result, execution, memory, Registry and knowledge replication; defer state reconciliation until authority/consistency contracts exist. Prefer attributable membership snapshots by default; elastic membership is future scope. Preserve local execution as a valid mesh realisation unless physical/failure-domain separation is explicitly required.

Assess a common executable-capability abstraction spanning persona, cluster, exported function/module, Chord programme, remote runtime and foreign execution adapter, without making every local function Registry-visible. Distinguish capability, participant, runtime, endpoint, deployment and invocation identities. Registry discovers/selects, Sutarti transports/routes, NATOS carries versioned execution envelopes, Chord IR defines semantics, Chorais/kernel executes, GOV authorises, and Lattice retains independent knowledge authority. NATOS is not transport. Do not claim a current v1/v2 bridge or multi-node execution; identify the actual schema and migration gap. Foreign adapters must disclose weaker replay/cancellation/identity guarantees and must not bypass governance.

## 4. Explicit reconciliation with Zed AD-01..AD-12

Prepare an individual disposition table for every determination: ACCEPT, ACCEPT WITH CONDITIONS, DEFER or REJECT, with evidence, consequences and Authority decision needed. Starting posture for review:

- AD-01 independent execution: accept direction via portable kernel.
- AD-02 small computational core: accept.
- AD-03 declaration-before-use and explicit boundary types: accept.
- AD-04 named multiple returns and typed errors: accept direction; map onto WS-7, not a competing error taxonomy.
- AD-05 modules/separate compilation: accept direction.
- AD-06 backend-independent Canonical Scena: conditional on typed expression IR and frozen serialisation/identity semantics; inspect `PredicateIR.expression` string carriage.
- AD-07 Python reference backend: retain.
- AD-08 Go first alternative: preferred, gated, not immediate implementation.
- AD-09 NATOS common envelope: conditional on v1/v2 reconciliation and schema formalisation.
- AD-10 Mesh/Fabric runtime-first: retain for implementation, while designing static distributed capability contracts now.
- AD-11 pure/effectful distinction: accept; align existing stage-kind taxonomy.
- AD-12 core-through-Python, freeze, Go kernel, substrate: accept with early architecture and capability gates.

Address reported findings explicitly: absence of arithmetic; string-carried predicates; NATOS v1/v2 no bridge (one-way converter to v1); 58/58 unparseable blueprints and zero adoption evidence; in-memory journal; unbuilt multi-node transport; existing Pause #12. Revalidate these before making implementation claims.

## 5. Required deliverables

**D1 — Architecture direction:** `CHORD-LANGUAGE-AND-EXECUTION-ARCHITECTURE-DIRECTION-01.md`, covering identity, non-goals, current evidence, semantic domains, contracts, portability, admission, durability, interoperability and implementation sequencing.

**D2 — Primitive and semantics matrix:** existing versus proposed syntax; each of `function`, `callback`, `event`, `signal`, `hook`, `mesh`, `across`, `dispatch`, `gather`, `quorum`, `replicate`, `reconcile`; owner, trigger, effect, identity, admission, replay, failure and host requirements; distinguish reserved semantics from executable grammar.

**D3 — IR and manifest contract proposal:** typed expression IR, canonical Scena authority, module/function identity, effect system, programme/host capability manifests, error/result channels, deterministic serialisation and conformance vectors. Provide illustrative schema only, not a production schema change.

**D4 — Durability and communication boundary model:** accepted-output lifecycle, replay versus restart, callback continuation, host event policies, emission/delivery/admission distinctions, uncertainty/reconciliation and storage-provider abstraction. Include a failure-mode matrix.

**D5 — Programme and RC roadmap:** phase-gated minimal implementation plan, with prerequisites, estimated blast radius, test obligations, rollback and acceptance evidence. Separate RC design work, RC candidate code work and post-RC distributed runtime work. Include NATOS/blueprint consolidation dependencies and a minimal Python-first computational slice. Do not imply all candidate features are RC deliverables.

**D6 — Decision register:** AD-01..AD-12 reconciliation plus newly proposed decisions, alternatives, rationale, deferred matters and explicit Authority ratification requests.

**D7 — WS-LE handoff and closure crosswalk:** map the future concern to existing WS-LE accepted scope, outstanding preservation/closure tasks, dependency references, and programme-level recording location. State exactly what must be complete before WS-LE can be declared closed; do not declare closure merely because this document exists.

**D8 — Evidence and acceptance report:** source locations, code/grammar/schema references, tests and evidence gaps; independently check the proposed plan against current repo. Include an honest feasibility verdict for RC entry, not an assumed GREEN.

## 6. Acceptance gates

- AC-01 All three source bodies explicitly reconciled, with contradictions surfaced.
- AC-02 AD-01..AD-12 individually dispositioned.
- AC-03 All twelve candidate primitive names evaluated without claiming implementation.
- AC-04 Internal callback versus external hook boundary unambiguous.
- AC-05 Host event nondeterminism separated from accepted execution durability.
- AC-06 Recorded replay, restart and uncertain external effects clearly distinguished.
- AC-07 Capability manifests and three admission gates defined.
- AC-08 Pure/effectful and typed-error semantics map to existing runtime evidence.
- AC-09 Canonical IR portability gaps and backend conformance obligations explicit.
- AC-10 NATOS v1/v2, Registry/Sutarti and foreign adapter boundaries accurate.
- AC-11 Mesh quorum/decision authority and replication variants remain separate.
- AC-12 RC first slice is bounded, testable and does not require multi-node infrastructure.
- AC-13 WS-LE closure dependencies and future concern recording separated.
- AC-14 All reserved pauses, certified surfaces and governance restrictions preserved.
- AC-15 Deliverables include evidence, exclusions, open decisions and honest feasibility judgment.
- AC-16 No implementation or ratification is inferred from design acceptance.

## 7. Execution restrictions and reporting

- First inventory current HEAD, governing records, accepted WS-LE surfaces and existing test baselines. Record actual commit and working-tree state; preserve pre-existing scratch.
- This is **design/evidence only**: no grammar regeneration, runtime changes, checkpoint work, Registry/Sutarti transport changes, NATOS schema migration, manifest repins or certified-surface edits.
- No second evaluator/resolver/scheduler; no silent semantics degradation; no new error taxonomy competing with WS-7; no weakening of governance, identity, provenance or replay.
- Do not modify `.fugue/` or active tranche records without separate Authority direction. Record the concern at the appropriate CHORD programme level, with cross-references rather than retroactive scope changes.
- Work locally; no remote push. If documentation recording requires a local commit, report exact files, diff, commit and baseline, and preserve all unrelated scratch.
- Return a concise evidence-based GREEN / AMBER / RED assessment per gate, unresolved issues, precise decisions requiring Authority ratification, and a recommended separate first RC implementation commission.
- **STOP at Authority review.** Do not implement any phase, ratify your own proposals, close WS-LE or release a new workstream.

## 8. Authority disposition

The future language concern is authorised for **consolidated architecture assessment and draft direction only**. Ratification of the direction, AD-01..AD-12, any new language keywords, phase-gate release, RC scope allocation and WS-LE closure remain separate Authority decisions.

**Signed:** `figurativelycthulhu`
**For:** CHORD programme-level architectural direction
**Executor:** Zed
**Return required:** D1-D8, AC-01..AC-16, decision register, local recording evidence and explicit STOP.

---

End of Authority Instrument.

AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01
