# AUTHORITY DRAFT: CHORD FUTURE LANGUAGE REFINEMENTS AND OPEN PROGRAMME DIRECTION

**Instrument:** AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01  
**Authority:** `figurativelycthulhu`  
**Executor for recording and design revision:** Zed  
**Status of this instrument:** DRAFT FOR RECORDING, REVIEW AND SEPARATE AUTHORITY RATIFICATION  
**Intended programme status following ratification:** **OPEN / DESIGNED / RATIFIED / NOT STARTED**  
**Scope:** Architectural refinement, modular Phase 1 plan, ownership and scheduling rules. **No implementation release.**

## 1. Purpose and governing intent

Consolidate the five refinements arising from Authority review of the CHORD future-language D1-D8 corpus and C-1 communication-semantics addendum. Establish an open, ratifiable programme whose implementation is **not commenced** by design approval. The programme is a durable architectural destination and a backlog of independently releasable concerns, **not a single mandatory delivery train**.

The primary reason for not starting is **logistics, scheduling, capacity and alignment with other programmes**, not a conclusion that the computational core is technically infeasible. The evidence supports a bounded Python-first slice. Nevertheless, implementation should occur where its semantic ownership and test environment are strongest, including ECOS, DX, GOV or an RC language workstream, and should not be shoehorned into Chord merely to complete a checklist. No feature should be built prematurely if near-term programme work would immediately force a redesign.

The package being refined includes `CHORD-LANGUAGE-AND-EXECUTION-ARCHITECTURE-DIRECTION-01.md` (D1), `CHORD-FUTURE-PRIMITIVE-AND-SEMANTICS-MATRIX-01.md` (D2), `CHORD-IR-AND-CAPABILITY-MANIFEST-CONTRACT-PROPOSAL-01.md` (D3), `CHORD-DURABILITY-AND-COMMUNICATION-BOUNDARY-MODEL-01.md` (D4), `CHORD-PROGRAMME-AND-RC-ROADMAP-01.md` (D5), `CHORD-AD-RECONCILIATION-AND-DECISION-REGISTER-01.md` (D6), `CHORD-WSLE-HANDOFF-AND-CLOSURE-CROSSWALK-01.md` (D7), `CHORD-EVIDENCE-AND-ACCEPTANCE-REPORT-01.md` (D8), and `CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01.md`. The C-1 provenance resolution and ND-3 terminology acceptance remain intact.

## 2. Five required architectural refinements

### AR-01: Typed ExpressionIR foundation moves alongside first arithmetic work

**Problem.** D5 places the authoritative typed ExpressionIR freeze in Phase 2 after a Phase 1 computational core that itself needs arithmetic, calls and typed collections. This risks expanding Python-specific string carriage and immediately migrating it.

**Refinement.** Before or as part of the first arithmetic implementation, establish the **minimal typed expression node contract** necessary for new computation: literals, references, arithmetic, comparisons, boolean operations, expression-position collections and future function-call nodes. The parser must not emit unsupported operators or features. Existing `PredicateIR.expression` remains supported during an explicitly tested compatibility window. No second evaluator or independent parser is permitted.

**Two distinct gates:** (a) *Phase 1 minimum expression-carriage design and acceptance* before emitting new expression forms; (b) *Phase 2 canonical freeze* of byte-stable serialisation, versioning, identity, backend conformance and eventual compatibility-field retirement. Do not confuse the initial node contract with cross-runtime portability certification.

**Placement:** Chord language/IR work, potentially coordinated with DX compiler tooling. **Release:** Only with an independently commissioned arithmetic slice, not by this direction.

### AR-02: Callbacks have internal-condition triggers only

**Problem.** D2's callback trigger examples include a 'declared event within the execution's scope', which could blur the boundary between external events and internal continuation.

**Refinement.** A callback is an internally owned, statically declared continuation whose trigger is an **internal execution condition**: accepted stage/function completion, dependency satisfaction or authorised internal lifecycle boundary. External `event`/`signal` communications cannot directly invoke a callback. They must enter through a governed `hook`; any admitted consequence is then represented as an internal condition under the owning execution contract. Callback distinctness derives from declared owner, trigger, identity, effects and continuation lifecycle, **not from duration alone**. An ordinary in-frame function remains a function.

**Placement:** Future Chord continuation contract plus Chorais runtime, informed by GOV admission and durable journal maturity. **Release:** Deferred; no keyword/grammar or callback scheduling now.

### AR-03: Recorded causal order, not universal emission order

**Problem.** D4 describes emission order within an execution as deterministic evidence, which could overpromise ordering under parallel scheduling or host delivery.

**Refinement.** Accepted emission decisions carry **recorded causal order** and attribution where an order is defined by the execution graph. Concurrent independent emissions may be partially ordered; no artificial total order is inferred. Host transport/delivery/retention/redelivery/durability remain policy-dependent. Distinguish five facts: accepted stage output; emission requested; host accepted emission; delivery attempted; recipient hook admitted. Durable outbox is an optional host capability, never an unconditional Chord guarantee. Recorded replay does not re-emit accepted effects.

**Placement:** D4/D2 semantic correction now; runtime implementation only with event and durable-evidence contracts. **Release:** Design-only.

### AR-04: Hook-driven resumption remains an optional future governance model

**Problem.** A hook-to-callback resumption path could be mistaken for the inevitable or already-authorised execution model.

**Refinement.** A hook is an external admission boundary defined by **execution ownership**, not physical host. Independent executions in one deployment may communicate. Admission of a communication **does not imply** authority to resume, cancel, mutate or continue an existing execution. Default proposed behaviour may be to admit a new independently identified execution. Resumption of a suspended execution is one candidate future model requiring explicit GOV decision, durable restart eligibility, a declared continuation and Pause #12 disposition. Neither signal correlation nor delivery grants such authority.

**Placement:** GOV successor and runtime resilience programme; Chord hook contract only after the governing lifecycle model is settled. **Release:** Deferred, not mandated by D1-D8.

### AR-05: Separate Phase 0 design from separately commissioned remediation

**Problem.** D5 calls Phase 0 'design work; no product change' while listing NATOS serialiser deduplication/converter reconciliation and blueprint regeneration, which may alter code or ecosystem content.

**Refinement.** Reclassify:
- **P0-A: Evidence, design and decisions:** NATOS v1/v2 contract/schema and migration design; R-32 blueprint regeneration specification; BLOCK-SCOPE P1 sequencing determination; WS-LE closure crosswalk. No product change.
- **P0-B: Optional/separately authorised remediation:** NATOS converter/schema implementation and serializer deduplication; blueprint regeneration and tests; other accepted prerequisites. Each has its own owner, change controls, acceptance and rollback. No automatic release or assumption that all P0-B work blocks every unrelated Phase 1 feature.

**Placement:** NATOS/ECOS owners for envelope work; ECOS/DX and R-32 owner for blueprints; Authority for WS-LE closure. **Release:** Independent commissions only.

## 3. Open programme charter and state machine

**Programme label (proposed):** `CHORD-FUTURE-LANGUAGE-EVOLUTION` (CHORD programme-level future concern). It is not a new tranche of CHORAIS-MVP-ER-01 and must not retroactively enlarge WS-LE.

**States:**
1. **DRAFT** — current refinement and plan under Authority review.
2. **OPEN / DESIGNED / RATIFIED / NOT STARTED** — architecture, reserved semantic direction, modular backlog and scheduling rules accepted; **no code or implementation milestones authorised**.
3. **PARTIALLY ACTIVATED** — one or more specifically commissioned slices active under their owning programmes; the overarching programme remains open and need not itself have a dedicated execution workstream.
4. **ACTIVE** — only if Authority later commissions a dedicated CHORD implementation workstream.
5. **REVIEW / REBASE** — architecture or dependency change prompts explicit amendment, never silent scope drift.
6. **CLOSED / SUPERSEDED** — separate Authority act after accepted outcomes or explicit cancellation.

**Scheduling rule:** Ratification fixes direction, **not start date, staffing, calendar priority, delivery deadline, phase gate or resource allocation**. The reason for holding at NOT STARTED is programme logistics and alignment. This status is neither technical rejection nor AMBER implementation feasibility. No implied 'next milestone must start' obligation.

**Ownership rule:** A language enhancement may be delivered in an RC/Chord workstream, or as an authorised increment inside ECOS, DX or GOV when that programme naturally establishes its semantic requirements and conformance evidence. Implementation ownership does **not** transfer semantic authority: Chord grammar/IR contracts, certified surfaces and cross-programme compatibility still require their own review and Authority acceptance. A programme must not silently introduce Chord keywords as a side effect of implementing infrastructure.

**Dependency rule:** The roadmap is a **dependency graph and option portfolio**, not a rigid serial timetable. An item blocks another only when a specific technical or governance dependency is demonstrated and recorded. Independent slices may proceed in parallel or out of numeric phase order when they preserve invariants. Conversely, a nominally 'ready' slice may remain unscheduled for capacity or better integration evidence.

**Organic-alignment test before every slice:** (1) Is the user/developer need demonstrated? (2) Is the correct owning programme identified? (3) Are dependent ECOS/DX/GOV contracts stable enough to avoid immediate retrofit? (4) Is the semantic surface smaller than alternatives using existing constructs? (5) Can the change be accepted independently with golden/dark/integration tests? (6) Are migration, compatibility and rollback explicit? (7) Is there actual capacity and Authority scheduling approval? Failure of any test means defer or return for design, not shoehorn implementation.

## 4. Phase 1 as independently commissionable implementation slices

The label **Phase 1** identifies the candidate computational capability portfolio, **not a committed delivery block**. All items remain **NOT STARTED**. Proposed ordering below expresses likely dependency, not a mandatory schedule.

| Slice | Candidate capability | Natural owner / integration opportunity | Dependencies and anti-retrofit gate | Independently verifiable outcome |
|---|---|---|---|---|
| **P1-M0** | Minimal typed ExpressionIR design and compatibility harness | Chord compiler + DX diagnostics/tooling | AR-01; preserve PredicateIR string compatibility; no premature full freeze | Golden/dark typed-expression carriage and old semantics parity |
| **P1-M1** | Arithmetic and minimal deterministic string operations | Chord/RC, possibly DX language tooling | P1-M0; define overflow, finite numbers, division and type dispatch; no Python-specific leakage | Arithmetic grammar→IR→evaluator parity; parser-epoch and regression evidence |
| **P1-M2** | Expression-position collections and immutable record values | Chord/RC, DX authoring/diagnostics | P1-M0 and value-type contract; preserve bounded iteration and immutable let/define | Typed literals, access, dark rejection, stable serialization candidates |
| **P1-M3** | Typed functions, lexical scope, static declaration resolution and effect signatures | Chord/RC, informed by ECOS capability interfaces and GOV effects | Stable calls/values; effects mapped to existing stage kinds; no implicit external authority | Pure and effectful call conformance, recursion/termination policy, scope/error evidence |
| **P1-M4** | Named/positional multiple returns, atomic publication, typed errors and propagation | Chord/RC plus GOV/WS-7 successor error-contract ownership | Function contract; WS-7 canonical taxonomy; `on_error` remains final governed disposition | Atomic success tuple, exhaustive typed error handling, provenance and dark cases |
| **P1-M5** | Modules, import/export, separate compilation, immutable structs/interfaces | Chord/RC + DX build/editor tooling, ECOS Registry/export contracts | Symbol identity/version/digest, module resolution and package/deployment distinction; avoid early Registry coupling | Multi-file compilation, public/private checks, dependency cycles, compatibility fixtures |
| **P1-M6** | Integration, migration and developer conformance | DX + Chord/RC, ECOS where blueprints are relevant | Only slices actually implemented; do not demand completion of deferred slices | End-to-end golden/dark/integration, documentation, real blueprint examples, FM-M9 discipline |

**Splitting principle:** P1-M1 arithmetic is a preferred first code slice **if and when activated**, not an instruction to start now. P1-M0 may be designed before activation. Slice numbering is a reference architecture; Authority may commission a smaller vertical increment, reorder independent work, merge naturally coupled items or defer a slice indefinitely with a recorded reason.

**Cross-programme examples:** ECOS may first prove executable capability and NATOS envelope contracts before exported function deployment is language-visible. DX may develop editor diagnostics, module resolution and developer tooling alongside actual module semantics. GOV may define admissible effect and typed-error policy before effectful function syntax is final. Runtime resilience may establish durable continuation evidence before `callback` grammar is considered. None of these examples creates an implementation instruction.

## 5. Programme allocation and gates beyond Phase 1

- **Phase 2 (portable contract freeze):** typed ExpressionIR authority and compatibility retirement; Canonical Scena serialisation and identity C-1/C-2; programme/host manifests and G1 compilation/G2 support/G3 governance admission; NATOS schema; conformance vectors. May be designed in DX/ECOS/GOV as appropriate. No second backend until the relevant contracts are frozen.
- **Phase 3 (Go kernel):** separate backend commission after applicable freeze and NATOS schema; no full Chorais port; no cross-runtime checkpoint migration promise.
- **Phase 4 (durability/communication):** accepted-output persistence, attempt evidence, uncertainty reconciliation and optional communication primitives, separately gated; Pause #12 binding; host policy controls delivery. No event/signal/hook/callback implementation merely because Phase 1 exists.
- **Phase 5 (distributed):** Registry/Sutarti multi-node capability, foreign adapters and possible `mesh`/`across`/`dispatch`/`gather`/`quorum`/`replicate` semantics only when operational experience demonstrates need. `reconcile` remains deferred. Local mesh realisation valid; execution quorum never implies governance decision quorum.

No global 'Phase 0 complete' checkbox automatically unlocks all Phase 1 slices. For each slice, Zed must show its **specific prerequisite map**. NATOS consolidation may block cross-runtime work without necessarily blocking pure local arithmetic; blueprint regeneration may be a prerequisite for ecosystem acceptance without preventing compiler-only design. Any waiver is explicit and evidenced, not assumed.

## 6. Preservation and closure boundaries

- WS-LE remains a distinct workstream. Closure sequence unchanged: (1) Authority acceptance of LE-M5 evidence; (2) mandatory pre-closure full regression and preservation reconciliation against rollback anchor `46c7172a`, separately executed and accepted; (3) separate Authority closure instrument. Future-language ratification is not WS-LE closure evidence and is not a reason to delay otherwise valid closure.
- Preserve Pause #12 and all thirteen standing pauses; no checkpoint/resume or durable-journal implementation under this direction.
- Preserve XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 / LOCKED; M7 and parser pins; FCQR R-31/R-32 OPEN/DEFERRED; no silent repin or status mutation.
- No second evaluator, resolver or scheduler; no new error taxonomy competing with WS-7; no silent governance downgrades; no shared distributed mutable state via ordinary local mutability.
- C-1 remains RESOLVED BY AUTHORITY CLARIFICATION. ND-3 terminology only ACCEPTED: outbound `signal` ≠ execution notices ≠ Lattice Signals. Other AD/ND decisions remain pending specific Authority ratification unless separately acted on.
- No `.fugue/` changes, certified-surface changes, grammar changes, NATOS migrations, implementation or remote push by this draft.

## 7. Requested Zed deliverables for narrow design amendment

1. **R1:** A five-item AR-01..AR-05 amendment to D1-D5 and D8, with exact changed clauses and no historical rewriting.
2. **R2:** A revised D5 roadmap explicitly distinguishing portfolio slices, dependency graph, optional cross-programme placement and NOT STARTED status.
3. **R3:** An open-programme charter and programme-level recording proposal, with status `OPEN / DESIGNED / RATIFIED / NOT STARTED` **only after Authority ratification**.
4. **R4:** Updated D6 AD/ND recommendation register including the arithmetic-first preference and retained open scheduling decision, without pretending recommendations are accepted Authority acts.
5. **R5:** D7 closure crosswalk confirmation, showing future concern can remain open while WS-LE closes separately.
6. **R6:** Acceptance matrix for AR-01..AR-05 and the organic-alignment test, plus conflicts, dependencies and decisions still reserved.

**Acceptance checks:** five refinements accurately reflected; no language keyword ratified by accident; Phase 1 independently commissionable; cross-programme ownership explicit; no premature technical-debt implementation; no artificial blanket Phase-0 dependency; NOT STARTED unequivocal; no schedule/resources committed; WS-LE closure sequence untouched; existing evidence and restrictions preserved.

## 8. Stop and ratification boundary

Zed may record and revise design documents locally under a separate narrow recording instruction. Zed SHALL NOT start Phase 1, create implementation branches or commits, regenerate grammar, modify runtime, alter NATOS/blueprints/certified surfaces, change `.fugue/` or push remotely under this draft. Return amended documents, diff/commit evidence if locally recorded, acceptance findings and a proposed Authority ratification instrument. **STOP for Authority review.**

Ratification, if subsequently granted, means **the direction and programme design are approved and the programme remains NOT STARTED**. No implementation slice is authorised without a separate explicit commission, owner, scope, prerequisites, tests, rollback, capacity allocation and start decision.

**Signed for draft direction:** `figurativelycthulhu`  
**Disposition:** DRAFT / RETURN FOR REVIEW; NO IMPLEMENTATION RELEASE.
