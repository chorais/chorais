# D13 — Proposed Implementation Sequence and Commission Boundaries

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-DATA-FLOW-AND-BINDING-REALISATION-01
**Deliverable:** D13 (§13) — the staged implementation path the Authority may commission after ratifying the design
**Executor:** Zed · **Date:** 2026-12-14 · **Status:** Design input — no implementation authority is granted by this document or this commission.

## 0. Sequencing principles

1. **Design first, behaviour second.** Nothing below executes until the Authority ratifies the design package (D1–D14) and the ST-10 root vocabulary.
2. **Prefer unpinned surfaces.** Where a choice exists, the producer/carriage work lands on unpinned files first (`chord/bootstrap/assembly_lowering.py`, `chorais/runtime/hydration.py`, memory `boundary.py`/`capability_runtime.py`); pinned-surface edits are minimised and ledgered per D12.
3. **One gate per stage.** Each stage ends at its WS3-x gate with the D10 §6 checklist; a stage does not open until the previous gate is recorded.
4. **XM8 discipline throughout.** No manifest modification at any stage; every pinned-surface edit extends the interim ledger with an AUTHORITY-AUTHORISED row before the stage gate is recorded (WS3-TRANSITION §6; D12 §boundary).
5. **Stop conditions are inherited** (commission §13 posture + WS3-TRANSITION §13): any requirement for grammar/parser changes beyond the ratified design, coordinator semantic change, unauthorised SP modification, or unexplained drift halts the stage and returns to the Authority.

## 1. Stage 1 — WS3-A: reference resolution (C-8a)

**Scope.** Binding-spec producers at the lowering seam (`assembly_lowering.py` — unpinned); loud disposition of both serialisation surfaces (`chorais/scena/ast.py` — pinned, extends a ledger row; `chorais/runtime/hydration.py` — unpinned); resolver loudness (`stage_executor.py` — pinned): unknown-root/missing-path diagnostics (`binding.reference.*`, D4 §3); reserved-key admission fix (B-G-1 — standing integrity obligation, D11 §2); `inputs.` root + hosted-input channel for the dropped `query` pathway (D11); binding-provenance events including the frozen trace-vocabulary extension (`runtime_classes.py` — pinned, D4 §4).

**Not in scope:** grammar changes (class A throughout); optional-absence syntax unless the Authority decides D4 §6.4 now; escape form unless decided now (diagnostic interim otherwise).

**Gate:** WS3-A (D10 §1 population: C8A-01..10, SP-A1..A4) + D10 §6 checklist.

## 2. Stage 2 — WS3-B: participant and join results (C-8b)

**Scope.** `joins.` root producers deriving eligibility from `join_evidence` (merge machinery untouched — `parallel_coordinator.py` consumed, not modified); participant bare-identity key carriage (D5 §3); failed-join/no-value semantics; downstream `: tool` consumption via existing rows machinery (Alternative 2 posture, D5 §4). Primary pinned exposure: `runtime_loop.py` (extends ledger rows 1–2), `stage_executor.py`.

**Not in scope:** aggregate-body invocation (remains refused; Level-S participant work stays an open concern); `stages.` root unless deferred from Stage 1 — it may land in either stage, sequenced by the implementation commission.

**Gate:** WS3-B (D10 §2 population: C8B-01..12, SP-B1..B5) + D10 §6 checklist.

## 3. Stage 3 — WS3-C: interpolator consumption

**Scope.** Filter evaluation bound to resolution timing on the scena pathway (D6 §2, subject to ratification); loud conversion/failure diagnostics; chain identity in the provenance record. Smallest surface of the four stages; largely rides Stage 1's resolution point.

**Not in scope:** new filters, new chain syntax, `${ref:format}` revival (remains deprecated).

**Gate:** WS3-G5 (D10 §3 population: INT-01..08) + D10 §6 checklist.

## 4. Stage 4 — WS3-D: memory and persistence (targeted)

**Scope.** `memory.<scope>.*` root onto the existing governed binding ops (machinery exists — `stage_executor.py:1223-1349`, `memory_governance.py:61-127`); GAP-A9 disposition per D7 §4 (invocation-form stays loudly refused unless the Authority overrides); MEM-L1 recorded as remediated (D7 §5). MEM-01/02/04–08 in mandatory acceptance.

**Conditional:** MEM-03 (cross-execution) is acceptance-mandatory **only if** SP-X3 is authorised (D8 §3); otherwise it is recorded as blocked-on-Authority, not silently waived.

**Gate:** WS3-G6 (D10 §4 population) + D10 §6 checklist.

## 5. Post-Stage-4 — consolidated preservation

Per WS3-TRANSITION §9: prepare the consolidated XM8 package (all authorised populations with original attribution: aggregate-strategy, C-7a, D-REQ-1, companion JSONs, fingerprints, WS-3 Stage 1–4 pinned edits); full §9.1 checks; then a **separate Authority re-freeze act**. No stage above may execute a re-freeze.

## 6. Phase-2 (separate commission, not part of this sequence)

Declared bindings (D3 Option B layer — class B additive grammar rule), SP-X2/SP-X3 (if not authorised earlier), predicate carriage (GAP-A7), literal-escape/optional-absence syntax if deferred from Stage 1. Each requires its own Authority commission; none may be folded into Stages 1–4.

## 7. Commission boundaries for the implementation commissions

Each stage commission SHALL: incorporate the interim XM8 controls (WS3-TRANSITION §6) verbatim-in-substance; name its permitted surfaces explicitly (pinned vs unpinned, per D12's verified table); bind its acceptance population to the D10 tables (tightening permitted, weakening prohibited); inherit the stop conditions (§0.5); require canonical Chord-source + real subprocess evidence per D10 principles 1–3; and return its own completion recommendation without self-certifying closure.

## 8. Boundary

This sequence is a recommendation scaffold. Stage scope above is indicative; the binding scope of each stage is fixed only by its own commissioning instrument once the Authority ratifies the design package.
