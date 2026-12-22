# CLE SLICE REGISTER — CHORD-LANGUAGE-EXTENSIONS

**Artefact:** CLE-O5 — per-slice owner/dependency/scheduling register for the open-programme portfolio.
**Tranche:** `CHORD-LANGUAGE-EXTENSIONS` (key `CLE`) — OPEN / DESIGN RECORDED / RATIFICATION PENDING / **NOT STARTED**. **[2026-12-22: tranche renamed from opening-time spelling `EXTERNSIONS` by AUTHORITY-CLE-TRANCHE-RENAME-EXTERNSIONS-TO-EXTENSIONS-01; posture subsequently superseded to OPEN / DESIGNED / RATIFIED / NOT STARTED.]**
**Register basis:** the slice inventory, owners, dependency gates and verifiable outcomes mirror the D5 REVISION 01 portfolio (`CHORD-PROGRAMME-AND-RC-ROADMAP-01.md`, as amended by AR-01..AR-05 at `1e14e5c3`). Every slice in this register is **NOT STARTED**. This register creates no activation, no scheduling, no resource allocation and no milestone release. Slice numbering is a reference architecture expressing likely dependency, not a mandatory schedule; the Authority may commission a smaller vertical increment, reorder independent work, merge naturally coupled items, or defer a slice indefinitely with a recorded reason.

## Standing rule — organic-alignment test

Before **every** slice is commissioned, all seven questions must pass (charter §3; D5 REV 01): (1) demonstrated user/developer need; (2) correct owning programme identified; (3) dependent ECOS/DX/GOV contracts stable enough to avoid immediate retrofit; (4) semantic surface smaller than alternatives using existing constructs; (5) independent golden/dark/integration acceptance possible; (6) explicit migration, compatibility and rollback; (7) actual capacity and Authority scheduling approval. Failure of any question means defer or return for design — never shoehorn implementation.

## Phase 0 — A: evidence, design and decisions (no product change)

| Slice | Candidate capability | Natural owner / integration | Dependency gate | Independently verifiable outcome | Status |
|---|---|---|---|---|---|
| P0-A-1 | NATOS v1/v2 contract/schema and migration **design** | NATOS/ECOS owners | None blocking design | NATOS reconciliation design with migration requirements recorded; no schema/code change | **NOT STARTED** |
| P0-A-2 | Blueprint regeneration **specification** (R-32) | ECOS/DX + R-32 owner | R-32 sequencing decisions | Regeneration specification accepted; no blueprint content change | **NOT STARTED** |
| P0-A-3 | BLOCK-SCOPE P1 sequencing determination | Chord programme level / Authority advice | Per-slice prerequisite maps | Sequencing determination recorded as dependency-graph evidence | **NOT STARTED** |
| P0-A-4 | WS-LE closure crosswalk | WS-LE / MVP-ER records; Authority for closure | WS-LE three-step closure sequence | Crosswalk confirmed (D7 §6); future concern independent of WS-LE closure | **NOT STARTED** (crosswalk document exists at REV 01; the closure sequence itself remains separate) |

## Phase 0 — B: separately authorised remediation (implementation class; each has its own owner, change controls, acceptance and rollback; no automatic release; no P0-B item automatically blocks any unrelated Phase 1 slice)

| Slice | Candidate capability | Natural owner / integration | Dependency gate | Independently verifiable outcome | Status |
|---|---|---|---|---|---|
| P0-B-1 | NATOS converter/schema consolidation implementation and serialiser deduplication | NATOS/ECOS owners | Separate commission; P0-A-1 design; compatibility preservation | Consolidation accepted with regression evidence and rollback | **NOT STARTED** |
| P0-B-2 | Blueprint regeneration and tests | ECOS/DX + R-32 owner | Separate commission; P0-A-2 spec; R-32 disposition | Regenerated blueprints accepted with ecosystem compatibility evidence | **NOT STARTED** |
| P0-B-3 | Other accepted prerequisites, case-by-case | Per owning programme | Separate commission each | Per-item acceptance and rollback | **NOT STARTED** |

## Phase 1 — independently commissionable implementation-slice portfolio

| Slice | Candidate capability | Natural owner / integration | Dependency / anti-retrofit gate | Independently verifiable outcome | Status |
|---|---|---|---|---|---|
| P1-M0 | Minimal typed ExpressionIR design and compatibility harness (AR-01 Stage 1: typed literals, references, arithmetic, comparisons, boolean operations, expression-position collections, future function-call nodes; parser emits nothing unsupported; PredicateIR string carriage retained in explicitly tested parity; no second evaluator/parser) | Chord compiler + DX diagnostics/tooling | AR-01 design-and-acceptance gate BEFORE any new expression form is emitted; compatibility window explicitly tested | Golden/dark typed-expression carriage and old-semantics parity evidence | **NOT STARTED** |
| P1-M1 | Arithmetic and minimal deterministic string operations | Chord/RC, possibly DX language tooling | P1-M0; overflow/finite-number/division/type-dispatch semantics defined; no Python-specific leakage | Arithmetic grammar→IR→evaluator parity; parser-epoch and regression evidence | **NOT STARTED** (preferred first code slice **if and when activated** — not an instruction to start) |
| P1-M2 | Expression-position collections and immutable record values | Chord/RC; DX authoring/diagnostics | P1-M0 and value-type contract; bounded iteration preserved; immutable `let`/`define` untouched (`let mut` remains deferred) | Typed literals, access, dark rejection, stable-serialization candidates | **NOT STARTED** |
| P1-M3 | Typed functions, lexical scope, static declaration resolution and effect signatures | Chord/RC; informed by ECOS capability interfaces and GOV effects | Stable calls/values; effects mapped to existing stage kinds; no implicit external authority; recursion/termination policy settled | Pure and effectful call conformance; scope/error evidence | **NOT STARTED** |
| P1-M4 | Named/positional multiple returns, atomic successful-return publication, typed errors and explicit propagation | Chord/RC plus GOV/WS-7 successor error-contract ownership | Function contract (P1-M3); WS-7 canonical taxonomy binding; `on_error` remains final governed disposition | Atomic success tuple, exhaustive typed-error handling, provenance and dark cases | **NOT STARTED** |
| P1-M5 | Modules, import/export, separate compilation, immutable structs/interfaces | Chord/RC + DX build/editor tooling; ECOS Registry/export contracts | Symbol identity/version/digest; module resolution; package/deployment distinction; avoid early Registry coupling | Multi-file compilation, public/private checks, dependency-cycle handling, compatibility fixtures | **NOT STARTED** |
| P1-M6 | Integration, migration and developer conformance | DX + Chord/RC; ECOS where blueprints are relevant | Only slices actually implemented; no demand on deferred slices | End-to-end golden/dark/integration, documentation, real blueprint examples, FM-M9 discipline | **NOT STARTED** |

**Splitting principle:** P1-M0 may be designed before activation; P1-M1 arithmetic is a preferred first code slice only if separately activated. Dependency: P1-M0 gates P1-M1; P1-M2+ build on P1-M0; P1-M4 requires P1-M3; P1-M6 integrates whatever is actually delivered. No global 'Phase 0 complete' checkbox unlocks Phase 1; each slice shows its specific prerequisite map (NATOS consolidation may block cross-runtime work without blocking pure local arithmetic; blueprint regeneration may gate ecosystem acceptance without preventing compiler-only design). Any waiver is explicit and evidenced.

## Phases 2–5 (direction-level; all design-only until separately commissioned)

| Phase | Candidate scope | Key gates | Status |
|---|---|---|---|
| Phase 2 | Portable contract freeze: typed ExpressionIR authority (AR-01 Stage 2 — byte-stable serialisation, versioning, identity, backend conformance, compatibility-field retirement); Canonical Scena serialisation/identity; programme and host capability manifests with G1 compilation / G2 host-support / G3 governance-admission gates (required/optional/conditional/fallback-capability distinction to be settled in the manifest freeze); NATOS schema; conformance vectors | Freeze only after Phase 1 carriage exists; no second backend before the relevant contracts freeze | **NOT STARTED** |
| Phase 3 | Go kernel as first alternative backend | Separate backend commission after applicable freeze + NATOS schema; no full Chorais port; **no cross-runtime checkpoint-migration promise** | **NOT STARTED** |
| Phase 4 | Durability and communication: accepted-output persistence, attempt evidence, uncertainty reconciliation (U-1..U-4, H-1..H-10), optional communication primitives (event/signal/hook/callback semantics per C-1 contracts EV/SIG/HOOK/CB) | **Pause #12 BINDING**; host policy controls delivery/retention; durable outbox = optional host capability; recorded replay never re-emits accepted effects; no implementation merely because Phase 1 exists | **NOT STARTED** |
| Phase 5 | Distributed: Registry/Sutarti multi-node capability, foreign adapters, candidate `mesh`/`across`/`dispatch`/`gather`/`quorum`/`replicate` semantics (`reconcile` remains deferred) | Only when operational experience demonstrates need; local mesh realisation valid; execution quorum never implies governance decision quorum; primitives are architectural candidates, not reserved grammar keywords | **NOT STARTED** |

## Register attestation

- Every slice and phase in this register is **NOT STARTED**. There is no implied activation, no "next milestone must start" obligation, and no schedule, staffing, capacity allocation or deadline committed anywhere in this register.
- Ratification of the direction fixes architecture and the portfolio, not start dates or releases; every slice requires its own explicit commission with owner, scope, prerequisites, tests, rollback, capacity allocation and start decision, passing the seven-question organic-alignment test.
- Implementation may occur under CLE/RC, ECOS, DX or GOV where semantic ownership is strongest, linked back to this tranche without duplication; implementation ownership never transfers Chord semantic authority.

## Standing requirements (language-evolution obligations — future, NOT STARTED; each activated only by its own commission) — 2026-12-22

| ID | Standing obligation | Trigger | Initial debt / routing | Status |
|---|---|---|---|---|
| CLE-SR-01 | **Renovate stale Chord files as the language evolves:** ecosystem Chord content must be kept in conformance with the evolved language — wherever a language-evolution slice renders existing ecosystem `.chord` files non-conformant or stale, a renovation commission (or a recorded explicit deferral with reason) must accompany that slice's acceptance, so ecosystem drift is never silently accumulated. | Every future language-evolution slice's acceptance (P1-M0..P1-M6, Phases 2-5), and the separately commissioned initial remediation | **Initial debt: ALL 58 `ecosystem/blueprints/` scaffolding templates fail parse under the current grammar (six unaccepted dialect forms) — R-32 GRAMMAR INCONSISTENCY + DOCUMENTATION GAP (WS-LE block-scope full-corpus addendum, 2026-12-22); routed through P0-A-2 (regeneration specification) and P0-B-2 (regeneration implementation, ECOS/DX + R-32 owner), each separately commissioned per AR-05** | **NOT STARTED** (standing obligation only; no activation, no scheduling, no release) |
