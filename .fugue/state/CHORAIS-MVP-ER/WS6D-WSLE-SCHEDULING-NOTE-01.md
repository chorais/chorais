# WS6D-WSLE-SCHEDULING-NOTE-01 — WS6-D Language-Evolution Workstream (WS-LE) Scheduling Note

**Classification:** Additive Executor scheduling record issued on Authority direction (WS6-D D2 Authority review follow-up). Evidence/scheduling only — **no implementation is authorised by this note**.

**Date:** 2026-12-17
**Baseline verified:** HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe`; XM8 `tests/fixtures/mvp/lockdown_manifest.json` SHA-256 `88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922`, 399 members, X.M.8 LOCKED.

---

## 1. WS-LE Designation and Routing — POST WS-7

- **WS-LE (Language Evolution workstream)** is scheduled as a workstream of tranche **CHORAIS-MVP-ER-01**, sequenced **AFTER WS-7 (Governance, Provenance and Execution Evidence)**.
- WS-7 is NOT OPENED and sits in the tranche's dependency sequence B; WS-LE therefore **inherits the WS-7 schedule**: WS-LE opens only after WS-7 opens and delivers its precondition outputs — most importantly the **error-code taxonomy consolidation** and the **`ON_ERROR` transition-contract assessment** (LANG-D09 implementation preconditions).
- Sequencing: **WS6-D (D2-L1..L5 → D3..D7) → WS6-D closure → WS-7 opens and delivers → WS-LE opens.**
- The formal tranche-map amendment designating WS-LE remains a separate Authority act; this note records the ratified scheduling intent pending that act (expected to ride AUTHORITY-CHORAIS-MVP-ER-01-WS6D-D2-CONSOLIDATED-LANGUAGE-IMPLEMENTATION-AND-PARSER-REGENERATION-COMMISSION-02).

## 2. Deferred Items Scheduled into WS-LE

**All deferred D2 items that are not explicitly excluded are scheduled into WS-LE.** None are dropped.

| Item | WS-LE scope | Preconditions / gates |
|---|---|---|
| Computed indexing `[i]` | **First WS-LE candidate** — in-path expression evaluation reusing the D2 expression evaluator (LANG-D18 assessed feasible) | D2-L3/L4 expression architecture proven; separately authorised (ordinal-index addendum D-3) |
| `define` — published immutable bindings | Immutable wider-scope publication; **frozen-contract gates mandatory** (binding carriage; loop-overwrite prohibition; parallel-execution hazards per LANG-D05) | D2 lexical-scope model + journal record classes proven |
| `for each` — bounded iteration | Finite deterministic iteration with per-iteration evidence surfaces (LANG-D08/D12 iteration record classes); additive EMR record classes batched with `define`'s publication records in one evidence cycle | D2 lexical scope model; `if`/scalar evaluation accepted at D2-L4 |
| `on error` | Handler grammar/runtime **gated on WS-7 outputs** — proceeds only after WS-7 delivers the error-code taxonomy consolidation and verifies existing `ON_ERROR` transition semantics (LANG-D09) | WS-7 precondition package; **standing pause #12 governs until lifted** |
| General arithmetic | WS-LE backlog, lowest priority; if ever authorised, requires the exact-`Decimal` carriage Authority decision (LANG-D19) | Separate Authority act; no MVP necessity |

## 3. Explicitly Excluded — NOT Scheduled into WS-LE

Standing design decisions, not deferred work. Neither is routed to any workstream, tranche or successor:

- **Mutable variables** — permanently excluded. Immutable lexical scoping is the adopted Chord language foundation (expanded D2 commission D-4). Any revisit requires a new Authority act overturning D-4.
- **Unbounded loops** — permanently excluded. Determinism, bounded evidence and replayable iteration require finite iteration; bounded `for each` (§2) is the only sanctioned iteration path.

## 4. Conditional-Evaluation Caveat (Carried into D2-L4 Acceptance and WS-LE)

On Authority direction, the `if`/conditional constructs (D2-L4 and any WS-LE successors) **REQUIRE an evaluation contract that parses and types scalar values across the full Chord typed model**:

- **Types that must parse and be typed:** `integer`, `number` (float), `string`, `null`/nil, `boolean`.
- **Single-scalar conditions:** a condition may be exclusively **one scalar value** (e.g. `if ${decision.reached}`, `if ${item.verified}`) rather than an arithmetic or comparison expression — arithmetic is NOT required for conditional evaluation.
- **Admissibility:** `boolean` is the only directly admissible condition value. A non-boolean scalar (integer, float, string, nil) in condition position fails **explicitly with a typed, machine-readable error** — no implicit truthiness, no coercion (strings do not coerce; nil is not false; `0`/`0.0` are not false).
- **Why the full scalar model must parse:** the evaluator must correctly parse and type all scalar forms even when the condition is not boolean, so the failure classification is typed and explicit rather than a parse/evaluation crash.
- **Binding:** this caveat is a **mandatory D2-L4 acceptance requirement** (scalar-condition positive fixtures plus typed-failure negative fixtures) and carries into WS-LE for all successor conditional constructs.

## 5. Preservation

- No behavioural implementation is authorised by this note: no grammar, parser, AST, IR, runtime, Registry, EMR or XM8 modification.
- Recording is additive only: this note plus session-log and active-tranche appends.
- No pause lifted; no FCQR reassignment; no `.fugue/work/` population; no remote push; WS6-D and WS-6 formal closure remain Authority-reserved.
