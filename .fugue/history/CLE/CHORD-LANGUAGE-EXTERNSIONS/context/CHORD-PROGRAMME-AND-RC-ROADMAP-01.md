# CHORD-PROGRAMME-AND-RC-ROADMAP-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D5)
Refinement instrument: AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01 (R2)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Phase-gated roadmap for Authority ratification — **NOT RATIFIED, NOT IMPLEMENTED, NOT STARTED**
Baseline: HEAD `38945003` (original) — **Revision 01** per the 2026-12-22 refinement instrument (AR-01, AR-05, R2)
Date: 2026-12-22

**Status preamble.** This roadmap sequences *proposals*, nothing more. No phase, slice or milestone is authorised by this document; each requires a separate commission with its own gates. **Revision 01 changes (marked below, no historical rewriting):** (1) Phase 0 is split into **P0-A** (evidence, design, decisions — no product change) and **P0-B** (separately commissioned remediation — AR-05), removing the original false "no product change" classification; (2) Phase 1 is reframed from one delivery block into an **independently commissionable slice portfolio** P1-M0..P1-M6 (instrument §4), with the minimal typed ExpressionIR design (P1-M0) gated ahead of first arithmetic (P1-M1) — AR-01; (3) the dependency graph and work classes are restated as a portfolio with per-slice prerequisite maps and **no artificial blanket Phase-0 unlock**; (4) the roadmap is explicitly **NOT STARTED**: ratification fixes direction, not start date, staffing, calendar priority, delivery deadline, phase gate or resource allocation (instrument §3 scheduling rule). Original Phase 0 item content and Phase 1 capability evidence are preserved.

Roadmap shape per the assessment report's D8 (Phase 0-5) and the transcript's sequencing intent (core first, distributed substrate beneath, "start local → agentic → distributed without a different language", L2818-2834).

---

## Phase 0 — Consolidation (split per AR-05)

### P0-A — Evidence, design and decisions (no product change)

**Objective:** prepare the contracts and decisions every later slice stands on. Records/contracts only.

| Item | Content | Dependency status |
|---|---|---|
| P0-A-1 | **NATOS v1/v2 contract/schema and migration DESIGN** — assess the duplicated serialiser logic (`hardening.py` / `determinism_hardening.py`), draft the formalised envelope schema covering both v1 (`natos_envelope.py:192`, "1.0.0") and v2 (`natos_envelope_v2.py`, "2.0", 9-type enum); specify the converter/bridge requirements for the one-way v2→v1-only converter situation (`envelope_converters.py` imports only `natos_envelope` — **no bridge**). Design only — implementation is P0-B-1 | Prerequisite for AD-09 and Phase 3 |
| P0-A-2 | **Blueprint regeneration specification** (R-32 P2; 58/58 ecosystem blueprints unparseable, zero evolved-language adoption in 220 non-fixture files) — specify scope, tests, rollback; **requires separate Authority ratification before any P0-B execution**; restores an honest ecosystem baseline before new language content lands | R-32 ratification |
| P0-A-3 | **BLOCK-SCOPE P1 sequencing decision** — the goto/implicit-next sequencing-default successor decision from R-32 (P1) | R-32 ratification |
| P0-A-4 | **WS-LE closure crosswalk maintenance** — LE-M5 evidence acceptance, the mandatory pre-closure preservation commission, Authority closure decision (D7 crosswalk §2 sequence unchanged) | Reserved to Authority |

**Blast radius:** records/contracts only. **Test obligations:** none new. **Rollback:** n/a (no product change). **Acceptance evidence:** consolidated schema drafts, closure records. **Decision gate:** Authority ratifies P0-A items individually.

### P0-B — Separately authorised remediation (implementation class; NOT released by this roadmap)

**Objective:** execute the remediation that P0-A specifies — each as its own commission with its own owner, change controls, acceptance evidence and rollback. **Nothing here is authorised by this document**, and **no P0-B item automatically blocks any unrelated Phase 1 slice** (per-slice prerequisite maps govern; instrument §5).

| Item | Content | Owner | Release condition |
|---|---|---|---|
| P0-B-1 | **NATOS consolidation implementation** — serialiser deduplication, converter/schema implementation, regression testing, compatibility preservation | NATOS/ECOS owners | Separate commission ratifying the P0-A-1 design |
| P0-B-2 | **Blueprint regeneration and tests** (R-32 P2) | ECOS/DX and R-32 owner | Separate commission per the ratified P0-A-2 specification |
| P0-B-3 | **Other accepted prerequisites** as individually ratified | Per commission | Case by case |

**Blast radius:** per commission. **Test obligations:** per commission (compatibility preservation mandatory). **Rollback:** per commission. **Decision gate:** separate Authority acts — never bundled into a language commission (D6 ND-9).

---

## Phase 1 — Python-first computational capability portfolio (THE RC entry candidate; NOT STARTED)

**Objective:** the smallest credible increments that make Chord computationally useful while proving the whole pipeline discipline end-to-end. **The label Phase 1 identifies a capability portfolio, not a committed delivery block** (instrument §4). The portfolio is the recommended **first RC implementation commission** territory (D8 §6, as revised below) — but every slice requires its own explicit commission, owner, scope, prerequisites, tests, rollback, capacity allocation and start decision. **Proposed ordering expresses likely dependency, not a mandatory schedule.**

| Slice | Candidate capability | Natural owner / integration opportunity | Dependencies and anti-retrofit gate | Independently verifiable outcome |
|---|---|---|---|---|
| **P1-M0** | Minimal typed ExpressionIR design and compatibility harness | Chord compiler + DX diagnostics/tooling | **AR-01**: Phase 1 minimum expression-carriage design and acceptance (D3 §1.4 Stage 1) BEFORE emitting any new expression form; preserve `PredicateIR.expression` string compatibility with explicitly tested parity; **no premature full freeze** (that is Phase 2 F-1) | Golden/dark typed-expression carriage and old-semantics parity |
| **P1-M1** | Arithmetic and minimal deterministic string operations | Chord/RC, possibly DX language tooling | P1-M0; define overflow, finite numbers, division and type dispatch; no Python-specific leakage; today arithmetic is absent (`Chord.g4:1045`, `ast.py:2481`) — the most basic gap | Arithmetic grammar→IR→evaluator parity; parser-epoch and regression evidence |
| **P1-M2** | Expression-position collections and immutable record values | Chord/RC, DX authoring/diagnostics | P1-M0 and value-type contract; preserve bounded iteration and immutable let/define; arrays/maps were classified PARTIAL in the gap matrix | Typed literals, access, dark rejection, stable serialisation candidates |
| **P1-M3** | Typed functions, lexical scope, static declaration resolution and effect signatures | Chord/RC, informed by ECOS capability interfaces and GOV effects | Stable calls/values; effects mapped to existing stage kinds per D3 §4; no implicit external authority; "Functions compute. Scenas orchestrate." (transcript L2460-2490); declaration-before-execution (transcript L3223-3245) | Pure and effectful call conformance, recursion/termination policy, scope/error evidence |
| **P1-M4** | Named/positional multiple returns, atomic publication, typed errors and propagation | Chord/RC plus GOV/WS-7 successor error-contract ownership | Function contract; **WS-7 canonical taxonomy mapping mandatory** (D3 §8); `on_error` remains the final governed disposition (LE-M4); separate `throws` channel (transcript L3362-3367); atomic publication mirrors `define` discipline (LE-M2) | Atomic success tuple, exhaustive typed error handling, provenance and dark cases |
| **P1-M5** | Modules, import/export, separate compilation, immutable structs/interfaces | Chord/RC + DX build/editor tooling, ECOS Registry/export contracts | Symbol identity/version/digest (D3 §3), module resolution and package/deployment distinction; imports stay distinct from persona-composition (`ast.py:1309`); avoid early Registry coupling; no classes/inheritance (transcript L2741) | Multi-file compilation, public/private checks, dependency cycles, compatibility fixtures |
| **P1-M6** | Integration, migration and developer conformance | DX + Chord/RC, ECOS where blueprints are relevant | **Only slices actually implemented** — never demand completion of deferred slices | End-to-end golden/dark/integration, documentation, real blueprint examples, FM-M9 discipline |

**Splitting principle:** P1-M1 arithmetic is the Authority's preferred first code slice **if and when activated** (D6 ND-8, amended by the refinement instrument) — not an instruction to start now. P1-M0 may be designed before activation. Slice numbering is a reference architecture; the Authority may commission a smaller vertical increment, reorder independent work, merge naturally coupled items, or defer a slice indefinitely with a recorded reason. Cross-programme placement examples (ECOS proves capability/NATOS envelope contracts before exported-function visibility; DX builds editor diagnostics alongside module semantics; GOV defines admissible effect/typed-error policy before effectful function syntax; runtime resilience establishes durable continuation evidence before any `callback` grammar) are **integration opportunities, not implementation instructions**.

**Portfolio-level blast radius (unchanged from the original Phase 1 estimate, applied per slice):**

- Grammar: expression rules + function/module/struct/interface productions as each slice requires; parser regeneration under the existing epoch/pin discipline (`reconcile_grammar.py` guards; three-source reconciliation as performed in LE-M1..M4).
- Reserved-word growth: bounded — arithmetic adds none; function/module/struct/interface/throws add a small fixed set; graduation requires the established fixture/acceptance process.
- AST, FileIR/EffectiveIR node kinds, lowering, evaluator slice — **no second evaluator**; the existing single evaluator gains node kinds.
- Predicate carriage: per AR-01/D3 §1.4 — typed ExpressionIR nodes emitted for the new expression space only after P1-M0 acceptance; `PredicateIR.expression` string field retained in the compatibility window (D3 §1.2 rule 4) until the Phase 2 freeze.
- Scale estimate per slice: comparable to a single LE-M1..M4 milestone (each touched grammar→AST→IR→lowering→evaluator→tests through the full pipeline).

**Test obligations (per slice):** FM-M9 discipline as executed in LE-M1..M4 and LE-M5: golden/dark/integration fixture populations per capability, fixture-corpus module in the canonical corpus, documentation-matrix mapping (EVIDENCE-PENDING until separately accepted), full-unit sweep once per milestone with every failure attributed (LE-M5 policy), XM8 drift attribution zero unexplained.

**Rollback:** grammar-epoch pins + pre-M1-style preservation anchor before first implementation commit; XM8 re-freeze only per the established graduation process (never silently).

**Acceptance evidence:** per-slice acceptance instruments in the LE-M1..M4 pattern; entry gates verified not inferred.

**Decision gate:** **Authority commissions each slice individually.** The original sequencing question is resolved as a recommendation: arithmetic (P1-M1) as a standalone preliminary milestone after P1-M0 (ND-8 amended); the **scheduling/start decision remains open** — ratification of this roadmap does not schedule anything.

### Explicitly NOT in Phase 1 (unchanged)

`let mut`/versioned state; callbacks/events/signals/hooks; checkpoint/restart; mesh/fabric/distributed anything; NATOS changes beyond P0-A drafting; second backend; `try/catch/finally` (DX/RC successor, reserved per LE-M4).

---

## Phase 2 — Contract freeze (design + acceptance; minimal code)

**Objective:** freeze the portability contracts before any second backend exists.

| Item | Content |
|---|---|
| F-1 | **Typed ExpressionIR authority freeze** — Stage 2 of the AR-01 two-stage plan (D3 §1.4): byte-stable serialisation, stable identity, schema versioning, cross-backend conformance, compatibility-window retirement (by separate authority act); **replaces string predicate carriage as authoritative only after this freeze** — the P1-M0 Stage 1 contract is not this gate |
| F-2 | **Canonical Scena serialisation + identity freeze** — conditions C-1/C-2 of D3 §2; byte-stable golden vectors |
| F-3 | **Capability manifests ratified** — programme + host manifest schemas (D3 §5-§6); three admission gates as separate, ordered, independent gates (D3 §7); required/optional/conditional/fallback capability classification to be settled here (Authority review §9) |
| F-4 | **NATOS schema formalisation completed** (from P0-A-1/P0-B-1) — precondition for AD-09 and the Go kernel |
| F-5 | **Conformance-vector methodology ratified** — golden/dark/serialisation/replay parity per backend (D3 §9.2) |

**Prerequisites:** the Phase 1 slices that each F-item depends on — **per-item prerequisite maps, not a blanket "Phase 1 complete"** (instrument §5). **Blast radius:** serialisation layers + validator additions; manifest infrastructure new code (no certified-surface change without separate authority). **Test obligations:** byte-stability golden vectors; conformance-vector dry run against the Python reference backend. **Rollback:** versioned schemas; window-based cutover. **Decision gate:** this freeze is AD-06/AD-08/AD-09's enabling condition — nothing in Phase 3 starts without it.

---

## Phase 3 — Go kernel (first alternative backend)

**Objective:** prove the frozen contracts by consuming them. Go per AD-08 (preferred, gated, not immediate); Rust/.NET/WASM/native remain future candidates, not simultaneous deliverables.

- ANTLR Go target / canonical-IR-driven codegen per the assessment's architecture comparison (Option B over C; "avoid per-backend lowerers from AST" — transcript L2159-2165; "I would not assume the existing Chord IR is ready" L2196 — Phase 2 exists because of that sentence).
- Scope: computational core + execution of the frozen IR; **not** the Chorais platform (portable kernel, not a Chorais port — D1 identity).
- Conformance via the Phase 2 vectors; conformance failure is a Phase 3 blocker, never a silent approximation (transcript L3968-3986).
- **Prerequisites:** applicable Phase 2 freeze; NATOS schema (F-4). **Decision gate:** separate commission; cross-runtime checkpoint migration explicitly NOT in scope (transcript L3892-3927).

---

## Phase 4 — Durability substrate + communication primitives

**Objective:** make invariants I-1..I-8 real; then, only after durable journal exists, introduce communication.

Sequence is strict:

1. **Durable journal (S-2 promotion)** — requires separate Authority + Pause #12 disposition. Until this lands, restart/resume cannot exist (D4 §1 gap column).
2. **Attempt evidence + reconciliation** (D4 §3, §5) — built with the substrate, not after.
3. **Then** `event`/`signal`/`hook` (and `callback` if ratified) — communication primitives land **after** durable execution, because emission/delivery/admission semantics (D4 §4) presuppose journalled admission. Introducing them before the substrate would create a second class of unreplayable behaviour. *(AR-02/AR-04 refinements carry into this phase: callback triggers are internal execution conditions only; hook-driven resumption is an optional candidate future model requiring explicit GOV decision, durable restart eligibility, a declared continuation and a separate Pause #12 disposition — never an assumed pathway.)*
4. **Checkpoint/resume** remains prohibited until a separate Pause #12 disposition explicitly authorises it — even in Phase 4.

**Prerequisites:** Phase 2; separate durability commission; GOV direction on hook admission and resumption (ND-4). **Decision gate:** Pause #12 disposition is a distinct Authority act, never bundled.

---

## Phase 5 — Distributed substrate (only if demonstrated)

**Objective:** real multi-node execution — which does not exist today (in-process Sutarti bridge `chorais/execution/sutarti_bridge.py`; in-memory transport `sutarti/engine/communication/transport.py:8-17`; unbuilt multi-node transport; no current v1/v2 bridge).

- Mesh-as-context + composable qualifiers per the transcript's hybrid Option C (L419-459); `dispatch`/`gather` strongest new candidates (L459); `reconcile` deferred by the transcript itself ("worth designing now, but not necessarily implementing", L415-417).
- Quorum discipline preserved: execution quorum never silently becomes governance/decision quorum (transcript L306-316, L340); replication variants stay separate (five types, L357-364); snapshot membership default (L529-535); local execution remains a valid mesh realisation (P5, L609-611).
- Capability abstraction across persona/cluster/function/programme/remote-runtime/foreign-adapter per D3/D6 layering (Registry discovers/selects; Sutarti transports/routes; NATOS carries envelopes; Chord IR defines semantics; Chorais/kernel executes; GOV authorises; Lattice independent — L4013-4043).
- Foreign adapters only under the three-trap cautions (transcript L1779-1811) and with disclosed weaker guarantees.

**Prerequisites:** applicable Phase 2-4 freezes; demonstrated requirement (AD-10: runtime-first until explicit language requirements are demonstrated). **Decision gate:** separate programme-level commission.

---

## Work-class separation (commission requirement, revised for the portfolio)

| Class | Phases/slices | Character |
|---|---|---|
| **RC design work** | P0-A contracts, F-1..F-5 drafting, GOV/DX successor scoping, P1-M0 design | Documents, schemas, ratification requests |
| **RC candidate code work** | Commissioned Phase 1 slices only (P1-M1 preferred first) | The minimal Python-first computational increments — the only implementation recommended for first RC commissions |
| **Post-RC distributed runtime work** | Phases 3-5 + durability substrate | Requires contracts frozen (P2), durable journal (P4), multi-node transport (P5) — none exist today |

---

## Dependency summary (revised — portfolio, not serial train)

```mermaid
graph TD
    P0A[P0-A Evidence/design/decisions<br/>NATOS schema design / blueprint spec R-32 / sequencing P1 / WS-LE crosswalk] --> P1M0[P1-M0 Minimal typed ExpressionIR design<br/>AR-01 gate]
    P0A -.-> P0B[P0-B Separately commissioned remediation<br/>NATOS impl / blueprint regen — no blanket unlock]
    P1M0 --> P1M1[P1-M1 Arithmetic + strings<br/>preferred first slice IF activated]
    P1M0 --> P1M2[P1-M2 Collections + records]
    P1M1 --> P1M3[P1-M3 Functions + scope + effects]
    P1M3 --> P1M4[P1-M4 Named returns + typed errors]
    P1M3 --> P1M5[P1-M5 Modules + structs/interfaces]
    P1M4 --> P2[Phase 2 Contract freeze<br/>F-1 ExpressionIR authority / F-2 Scena serialisation+identity / F-3 manifests / F-4 NATOS schema / F-5 conformance vectors]
    P1M5 --> P2
    P2 --> P3[Phase 3 Go kernel]
    P2 --> P4[Phase 4 Durability substrate<br/>S-2 + attempt evidence + reconciliation<br/>THEN event/signal/hook/callback]
    P3 --> P5[Phase 5 Distributed substrate<br/>mesh context + qualifiers, only if demonstrated]
    P4 --> P5
    P4 --> G12[Pause 12 disposition<br/>separate Authority act]
    G12 -.-> P4
    P0B -.-> F4[F-4 NATOS schema]
    P0B -.-> P1M6[P1-M6 Integration/conformance<br/>ecosystem blueprint relevance]
```

Every arrow into a phase/slice is a decision gate requiring separate Authority ratification; dashed arrows are conditional per-slice prerequisite maps, not blanket dependencies. **No phase is released by this document, and ratification of it does not start anything.**

**STOP at Authority review.**

---

End of D5 (Revision 01).

CHORD-PROGRAMME-AND-RC-ROADMAP-01
