# D12 — Interim XM8 Preservation Ledger (Design-Phase Verification and Forward-Looking Cost Table)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D12 (§13)
**Executor:** Zed
**Date:** 2026-12-14
**Status:** Design input + read-only verification — no manifest modification authorised or performed

**Authority relationship.** The authoritative drift ledger is designated **by reference**:
`.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01.md`, established under §6 of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 (recorded at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md`).
This deliverable **does not duplicate its rows and is not a second ledger**; it verifies and cross-checks them,
and adds the WS-3 design-phase pinned-surface exposure and forward-looking cost table.

## 1. Verified

### 1.1 Manifest verification (direct read, read-only)

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Current on-disk SHA-256: `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad` — matches the ledger's
  frozen manifest digest **exactly** (recomputed this session via `shasum -a 256`). The manifest is unmodified.
- Membership: **397 entries** in `files` (verified by parse this session); plus top-level keys `files`,
  `locked_surfaces` (8), `status`, `version`, `rebaseline` — matching investigation C §7's recorded shape.
- `tests/golden/errors/scena_validation_error.chord` remains a non-member; the 397 → 398 membership question stays
  with the consolidated post-WS-3 re-freeze (ledger "Frozen manifest reference").

### 1.2 Row-by-row digest recomputation (read-only; `shasum -a 256`, 2026-12-14)

Every ledger row's **Current digest** value was independently recomputed and compared:

| # | File | Recomputed current SHA-256 | Ledger value | Match |
|---|---|---|---|---|
| 1 | `chorais/runtime/runtime_loop.py` | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` | same | ✅ |
| 2 | `chord/ir/builder.py` | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` | same | ✅ |
| 3 | `chord/parser/ast.py` | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` | same | ✅ |
| 4 | `chord/parser/generated/ChordParser.py` | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` | same | ✅ |
| 5 | `tests/fixtures/mvp/golden_artifact_fingerprints.json` | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` | same | ✅ |
| 6 | `tests/golden/errors/ir_error.chord` | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` | same | ✅ |
| 7 | `tests/golden/errors/ir_error.json` | `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42` | same | ✅ |
| 8 | `tests/golden/errors/validation_error.chord` | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` | same | ✅ |
| 9 | `tests/golden/errors/validation_error.json` | `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386` | same | ✅ |

**Result: all 9 ledger rows verified clean. No new drift since the ledger was written. No unexplained drift found.**

### 1.3 Origin-instrument traceability

Each row's Origin field was traced to a real, recorded instrument in `.fugue/history/` or `.fugue/work/`:

| Row(s) | Origin instrument cited by ledger | Located |
|---|---|---|
| 1–4 | Aggregate-strategy realisation commission (RC-FCP-1A) — `.fugue/work/AUTHORITY-CHORAIS-MVP-ER-01-RC-FCP-1-AGGREGATE-STRATEGY-REALISATION-01/`; C-7a closure disposition §7 — `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-C7A-CLOSURE-DISPOSITION-01.md` | ✅ |
| 5 | Blocker-evidence commission — `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-XM8-BLOCKER-EVIDENCE-COMMISSION-01.md`; transition disposition §4 (three-value re-pin, D5 RE-PIN JUSTIFIED) | ✅ |
| 6, 8 | Fixture-corpus corrective commission (D-REQ-1) — `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-CHORD-FIXTURE-LIMITATIONS-RESOLUTION-01.md` | ✅ |
| 7, 9 | Transition disposition §3 C1/C2 (Option C additive split) — `AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md` | ✅ |

### 1.4 XM8 lockdown corroboration (targeted, read-only, permitted by commission constraints)

`python3 -m pytest tests/mvp/test_xm8_lockdown.py -q` → **9 failed, 3 passed, 394 subtests passed**.
The 9 failing subtests reconcile **one-to-one by exact path** with ledger rows 1–9 (sample failure shows
manifest `7b38ca108c…` vs on-disk `1fb0061643…` for `validation_error.json` — exactly row 9's baseline/current
pair). Zero unexplained failures. This is recorded as path-level corroboration, never as a count-based substitute
(§6.3; see §5 below).

### 1.5 Handoff corrections (paths and pin status verified against reality)

- `chord/scena/ast.py` and `chord/scena/canonical.py` **do not exist**. The real serialisation surfaces are
  `chorais/scena/ast.py` and `chorais/scena/canonical.py`, and **both are PINNED** (verified by direct manifest
  read). The handoff's "[pinned/unpinned]" hedge for the scena serialisation surface resolves to **pinned**.
- `chorais/runtime/hydration.py` exists and is **UNPINNED** — the second loud-serialisation surface (the
  `hydration.py:97-120` silent carriage) is free of lockdown cost.
- All other named surfaces verified as tabulated in §2; every path in §2 was checked against both the manifest
  and the filesystem.

## 2. Interpretation

*(labelled interpretation)* The 9-row interim drift population is stable and fully reconciled: every row has an
extant authority instrument, every recomputed digest equals the ledger's recorded value, and the lockdown suite
fails on exactly those 9 paths. The interim ledger remains a sound evidence base for the WS-3 design phase. The
design-relevant shape of the exposure is unchanged from investigation C §7 / D1 fact 6 — the runtime binding
consumers are almost entirely pinned while the dormant producer surfaces are largely unpinned — with two
corrections to the handoff: the scena AST/canonical serialisation surfaces are pinned (via `chorais/scena/*`), and
`hydration.py` is unpinned. A WS-3 implementation plan can therefore state its exact path-and-digest reconciliation
cost up front (§3), and every prospective modification is labelled PENDING AUTHORITY because WS-3 implementation is
not yet commissioned — no modification may be classified AUTHORISED before an Authority instrument permits it.

## 3. Verified pinned-surface exposure for the WS-3 design surfaces

Membership verified by direct read of `tests/fixtures/mvp/lockdown_manifest.json` (397 entries) this session.
Pinned = listed in the manifest; modification requires the interim ledger discipline.

| Surface | Path (verified) | Pinned? | WS-3 relevance |
|---|---|---|---|
| Binding resolution | `chorais/runtime/stage_executor.py` | PINNED | `_resolve_binding` :1103–1119, memory ops :1223+, argument merge :394–437 |
| Scope sourcing | `chorais/runtime/context_builder.py` | PINNED | §8 memory-scope sourcing :220–251 |
| State containers | `chorais/runtime/runtime_classes.py` | PINNED | `accumulated_outputs` / `memory_deltas` / `stage_locals`; frozen trace vocabulary :29–49 |
| Plan carriage | `chorais/runtime/executable_plan.py` | PINNED | Binding/predicate IR carriage :130–146 |
| Predicate evaluation | `chorais/runtime/predicate_evaluator.py` | PINNED | Structured evaluator :125–234; filter-evaluation-timing consumer |
| Scena serialisation (loud) | `chorais/scena/ast.py` | PINNED | EBC-1A interpolation serialisation choke point :57–97 (corrected path; handoff said `chord/scena/ast.py`) |
| Scena canonical form | `chorais/scena/canonical.py` | PINNED | Canonical transition/condition carriage (corrected path) |
| IR effective builder | `chord/ir/effective_builder.py` | PINNED | Assembly-scope resolution context :249–255, 1585–1631 |
| IR builder | `chord/ir/builder.py` | PINNED (drift row 2) | Interpolation regex/dep diagnostics :2970–3044 |
| Runtime loop | `chorais/runtime/runtime_loop.py` | PINNED (drift row 1) | Join-result storage `stage:<id>` :1069, 1123–1125; C-7a refusal pathway |
| Memory top-level (9) | `chorais/memory/__init__.py`, `adapter.py`, `backend.py`, `memory_runtime.py`, `models.py`, `pipeline.py`, `registry.py`, `runtime.py`, `write_pipeline.py` | all 9 PINNED | Both memory families, write admission, FC-003B declaration config |
| Tool governance hooks | `chorais/runtime/tool_governance.py`, `tool_invoker.py` | both PINNED | Governance refusal decision points |
| Memory adapters (runtime) | `chorais/runtime/memory_adapter.py`, `memory_governance.py` | both PINNED | Family A protocols + per-op enforcer |
| Governance carriage | `chorais/runtime/context.py` | PINNED | `governanceMetadata` carriage |
| Parallel coordinator | `chorais/runtime/parallel_coordinator.py` | UNPINNED | Join/eligibility machinery (C-8b consumer side) |
| Memory boundary | `chorais/memory/boundary.py` | UNPINNED | Sole execution→durable crossing |
| Governance surfaces | `chorais/memory/governance_surface.py` | UNPINNED | Facts-not-verdicts projections |
| Capability runtime | `chorais/memory/capability_runtime.py` | UNPINNED | Capability chain |
| Provider backends | `chorais/memory/backends/*`, `chorais/memory/nodes/*` | UNPINNED | Provider mechanics |
| Binding producer | `chord/bootstrap/assembly_lowering.py` | UNPINNED | Sole `input_bindings` producer site :208 |
| Hydration serialisation | `chorais/runtime/hydration.py` | UNPINNED | Second silent `${...}` surface :97–120 |

## 4. Forward-looking WS-3 proposal cost table (design-only planning aid)

**Classification discipline.** Existing ledger rows retain **AUTHORISED, PENDING CONSOLIDATED RE-FREEZE** (an
Authority instrument already permits them). Every prospective WS-3 implementation change is labelled
**PENDING AUTHORITY** — WS-3 implementation is not yet commissioned, so no future drift may pre-classify itself as
authorised. Each pending change becomes a new ledger row (or extends an existing row) only upon an explicit
Authority instrument, and remains subject to the §6.3 gate reconciliation.

| Design element (source) | Surfaces touched | Pinned? | Expected drift classification |
|---|---|---|---|
| Binding-spec producers at assembly lowering (D4 §2; GAP-A2) | `chord/bootstrap/assembly_lowering.py` | UNPINNED | PENDING AUTHORITY (no XM8 ledger row required; disclosure in implementation evidence) |
| Loud serialisation — scena AST surface (D4 §2; C-8a/GAP-A1) | `chorais/scena/ast.py` | PINNED | PENDING AUTHORITY → new interim ledger row if commissioned |
| Loud serialisation — hydration surface (D4 §2; GAP-A1) | `chorais/runtime/hydration.py` | UNPINNED | PENDING AUTHORITY (no XM8 ledger row required) |
| Resolver loudness — silent outcomes → attributable failures (D4 §2.3/§3) | `chorais/runtime/stage_executor.py` (`:1114`, `_lookup_path`) | PINNED | PENDING AUTHORITY → new interim ledger row if commissioned |
| Binding-provenance events (D4 §4; B-G-5) incl. trace vocabulary extension | `chorais/runtime/runtime_classes.py` :29–49 (frozen vocabulary) + emitting sites in `stage_executor.py` / `runtime_loop.py` | PINNED (all) | PENDING AUTHORITY → new interim ledger row(s) if commissioned; D4 §4 notes the vocabulary is frozen |
| Join-result contract (D5; C-8b reference surface) | `chorais/runtime/runtime_loop.py` (+ possibly `parallel_coordinator.py`) | PINNED (drift row 1) / UNPINNED | Any `runtime_loop.py` change **extends existing drift row 1** under PENDING AUTHORITY; `parallel_coordinator.py` changes carry no XM8 cost |
| Memory wiring (D7; GAP-A9, MEM-L1) | `chorais/memory/runtime.py` (+ `stage_executor.py` dispatch branch, `context_builder.py`) | PINNED (all) | PENDING AUTHORITY → new interim ledger row(s) if commissioned |
| Filter evaluation timing (D6; interpolation filter chains) | `chord/ir/effective_builder.py`, `chord/ir/builder.py`; runtime-side `chorais/runtime/predicate_evaluator.py` if evaluation moves | PINNED (all; `builder.py` is drift row 2) | PENDING AUTHORITY; any `builder.py` change **extends existing drift row 2** |
| Predicate carriage for expressive conditions (D11; GAP-A7) | `executable_plan.py`, `predicate_evaluator.py`, grammar | PINNED (runtime surfaces) | PENDING AUTHORITY → new interim ledger row(s) if commissioned |
| Governance/generic-binding refusal (D11; GOV-1, B-G-1) | `stage_executor.py`, `context.py`, `tool_governance.py` | PINNED | PENDING AUTHORITY → new interim ledger row(s) if commissioned |
| Any new WS-3 module (preferred shape per C §7 proposed action) | new files | n/a (unpinned by construction) | No XM8 cost; manifest membership changes are for the consolidated re-freeze only |

Design guidance carried forward (from C §7): prefer unpinned surfaces where functionally equivalent; enumerate every
pinned file an implementation plan intends to modify with its reconciliation cost stated up front; carry existing
rows 1–2 forward rather than creating parallel drift records.

## 5. WS3-TRANSITION §6 boundaries (verbatim-in-substance)

From AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 §6:

1. **The deferral is not a waiver.** Consolidated re-freeze is deferred until WS-3 completion; the six-entry
   preservation act remains suspended; the interim ledger is an evidence label, not a new canonical XM8 state.
2. **Lockdown tests stay active** throughout WS-3, with the §6.3 gate checklist run at every implementation gate:
   run the XM8 lockdown suite; recompute affected digests; compare failures with the interim ledger; confirm no
   unexplained failures; record the current drift population; preserve the original manifest unchanged.
3. **Expected-failing-count is never a substitute for exact path-and-digest reconciliation.** Every failure is
   reconciled by exact path and exact digest against a ledger row.
4. **Unexplained drift is stop-and-return.** Any mismatch lacking an authoritative source remains a blocking
   integrity failure; the Executor stops and returns to the Authority.
5. **The original manifest is never modified during WS-3.** Its digest must remain
   `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`; membership additions (397 → 398 for
   `scena_validation_error.chord`) belong to the separate consolidated post-WS-3 re-freeze Authority act
   (disposition §9), which has no automatic authority.

## 6. Gate WS3-G10 statement

**WS3-G10:** *Every proposed protected-surface change in the WS-3 design has an interim XM8 treatment.*

Disposition as of this deliverable (design phase): **SATISFIABLE-BY-CONSTRUCTION, PENDING AUTHORITY.** Every design
element in §4 carries an explicit treatment: either (a) it touches an unpinned surface and requires only disclosure
in implementation evidence, or (b) it touches a pinned surface and, if commissioned, will be admitted as a new
interim ledger row (or an extension of existing rows 1–2) — **PENDING AUTHORITY** — under the §6.3 gate discipline,
with the consolidated post-WS-3 re-freeze as destination. No design element lacks a treatment; none may execute
before the Authority commissions WS-3 implementation and names the instrument for each pinned-surface modification.

---

**Closing note.** This document is a design input. It grants no implementation authority, modifies nothing
(manifest, ledger, and all repository files were touched read-only except this file), and commits to nothing.
Its verified finding: **all 9 interim ledger rows verified clean — every recomputed digest matches, zero
unexplained drift.**
