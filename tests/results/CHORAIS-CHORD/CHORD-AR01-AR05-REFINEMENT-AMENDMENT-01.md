# CHORD-AR01-AR05-REFINEMENT-AMENDMENT-01

Instrument executed: AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01 (R1)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Design amendment record — **NOT RATIFIED, NOT IMPLEMENTED, NO KEYWORD RATIFIED**
Baseline: HEAD `4601ad89` (C-1 clarification commit); no tracked-source change made by this amendment
Date: 2026-12-22

**Status preamble.** This document records the exact changed clauses by which the five Authority refinements AR-01..AR-05 were incorporated into D1-D5 and D8. All amendments are **additive and dated** — no historical text has been rewritten or removed; where an original clause is superseded, the original remains visible and is marked withdrawn/superseded in place. D5 was restructured as **Revision 01** (the instrument's R2 explicitly requests a revised roadmap); its original Phase 0 item content and Phase 1 capability evidence are preserved within the revision. This document changes no grammar, runtime, NATOS, certified-surface or `.fugue/` artefact.

---

## AR-01 — Typed ExpressionIR foundation moves alongside first arithmetic

| File | Exact changed clause |
|---|---|
| D3 `CHORD-IR-AND-CAPABILITY-MANIFEST-CONTRACT-PROPOSAL-01.md` | **New §1.4** "Two-stage carriage plan (AR-01 refinement, 2026-12-22)": two distinct gates — Stage 1 (P1-M0) minimal typed expression node contract (typed literals, references, arithmetic, comparisons, boolean operations, expression-position collections, future function-call nodes), design-and-acceptance gated BEFORE any new expression form is emitted; parser emits nothing unsupported; `PredicateIR.expression` string carriage retained with explicitly tested parity; no second evaluator, no independent parser. Stage 2 (F-1) Phase 2 authority freeze (byte-stable serialisation, identity, versioning, conformance vectors, compatibility-window retirement). The two gates are explicitly not the same gate |
| D5 `CHORD-PROGRAMME-AND-RC-ROADMAP-01.md` (Revision 01) | Phase 1 portfolio gains **P1-M0** as the first slice, with the anti-retrofit gate "AR-01: Phase 1 minimum expression-carriage design and acceptance (D3 §1.4 Stage 1) BEFORE emitting any new expression form; no premature full freeze"; P1-M1 (arithmetic) depends on P1-M0. Phase 2 F-1 rewritten as Stage 2 of the AR-01 plan ("the P1-M0 Stage 1 contract is not this gate") |
| D1 `CHORD-LANGUAGE-AND-EXECUTION-ARCHITECTURE-DIRECTION-01.md` | §12 gains the AR-01/AR-05 refinement note (P1-M0 accompanies P1-M1 instead of waiting for the Phase 2 freeze) |
| D8 `CHORD-EVIDENCE-AND-ACCEPTANCE-REPORT-01.md` | New §7 records the effect: the §5 structural caveat (string-carriage debt) is reduced by the P1-M0 gate; Phase 2 freeze unchanged |

## AR-02 — Callbacks have internal-condition triggers only

| File | Exact changed clause |
|---|---|
| D2 `CHORD-FUTURE-PRIMITIVE-AND-SEMANTICS-MATRIX-01.md` | §2.2 Trigger row rewritten: "Internal execution condition only (AR-02 refinement, 2026-12-22): accepted stage/function completion, a declared internal continuation point, an authorised internal lifecycle transition, or a resolved internal dependency. The original drafting listed 'a declared event within the execution's scope' — **withdrawn**; external event/signal communications can never invoke a callback directly; they enter through a governed hook, and any admitted consequence is then represented as an internal condition under the owning execution's contract." Time bound flagged as requiring separate host-capability and ratification treatment. New §2.2 note: the defining property is the declared continuation lifecycle, **not necessarily duration**. §2.5 boundary statement gains the AR-02 clause |
| D1 | §8 binding rules gain **R-7 (AR-02)**: callback triggered only by internal execution conditions; external communications enter through a governed hook; distinctness from duration alone; ordinary in-frame function remains a function |
| D4 `CHORD-DURABILITY-AND-COMMUNICATION-BOUNDARY-MODEL-01.md` | §4.1 gains rule 7: "Callbacks are triggered by internal execution conditions only (AR-02 refinement, 2026-12-22)" — rule 1's boundary expressed on the callback side |

## AR-03 — Recorded causal order, not universal emission order

| File | Exact changed clause |
|---|---|
| D4 | §4 emission-row determinism cell replaced: "**Recorded causal ordering** (AR-03 refinement, 2026-12-22): accepted emission decisions carry recorded causal order and attribution where an order is defined by the execution graph; concurrent independent emissions may be partially ordered — no artificial total order is inferred, and physical scheduling/transport order may differ." The original "Emission order within an execution is deterministic evidence" is superseded in place |
| D2 | §2.3 gains the AR-03 note: recorded causal ordering; five facts (accepted stage output / emission requested / host accepted emission / delivery attempted / recipient hook admitted) remain separate; durable outbox is an optional host capability, never an unconditional Chord guarantee; recorded replay does not re-emit accepted effects (I-2 unchanged) |

## AR-04 — Hook-driven resumption remains an optional future governance model

| File | Exact changed clause |
|---|---|
| D2 | §2.5 Resumption row gains the AR-04 annotation: "hook-driven resumption is one **optional candidate** future model, never an inevitable pathway. Default proposed behaviour is that an admitted hook communication initiates a NEW independently identified execution; resuming an existing suspended execution additionally requires an explicit GOV lifecycle contract, durable restart eligibility, a declared continuation and a separate Pause #12 disposition. Neither signal correlation nor delivery grants resumption authority (SIG-8)" |
| D1 | R-6 gains the AR-04 cross-reference inside R-7 |
| D4 | §4.1 rule 3 gains the AR-04 parenthetical (same content) |
| D5 (Revision 01) | Phase 4 step 3 gains the AR-02/AR-04 carry note |
| D6 | Update block records ND-4 reinforced (optional candidate future GOV model) |

## AR-05 — Separate Phase 0 design from separately commissioned remediation

| File | Exact changed clause |
|---|---|
| D5 (Revision 01) | Phase 0 split: **P0-A** "Evidence, design and decisions (no product change)" — NATOS v1/v2 contract/schema and migration DESIGN (P0-A-1, implementation excluded), blueprint regeneration SPECIFICATION (P0-A-2), BLOCK-SCOPE sequencing decision (P0-A-3), WS-LE closure crosswalk (P0-A-4); **P0-B** "Separately authorised remediation (implementation class; NOT released by this roadmap)" — NATOS consolidation implementation (P0-B-1, NATOS/ECOS owner), blueprint regeneration and tests (P0-B-2, ECOS/DX + R-32 owner), other accepted prerequisites (P0-B-3). Original P0 item content preserved within the restructure. Added: "no P0-B item automatically blocks any unrelated Phase 1 slice (per-slice prerequisite maps govern)" |
| D1 | §12 refinement note records the Phase 0 split |

## Also executed under this instrument (not AR items)

| Deliverable | File | Content |
|---|---|---|
| R2 | `CHORD-PROGRAMME-AND-RC-ROADMAP-01.md` Revision 01 | Revised roadmap (see above) |
| R3 | `CHORD-FUTURE-LANGUAGE-EVOLUTION-PROGRAMME-CHARTER-01.md` | Open-programme charter, DRAFT pending ratification |
| R4 | `CHORD-AD-RECONCILIATION-AND-DECISION-REGISTER-01.md` | Update block (AR-01..AR-05 incorporation; ND-8 amended — arithmetic-first preference with retained open scheduling; ND-4/ND-5 notes) + new proposed decision **ND-10** (open-programme charter ratification) |
| R5 | `CHORD-WSLE-HANDOFF-AND-CLOSURE-CROSSWALK-01.md` | New §6 open-programme confirmation — future concern can remain open while WS-LE closes separately; §2 sequence unchanged |
| R6 | `CHORD-REFINEMENT-ACCEPTANCE-MATRIX-01.md` | AR/organic-alignment acceptance matrix |
| Return | `CHORD-REFINEMENT-RETURN-AND-RATIFICATION-PROPOSAL-01.md` | Assessment, unresolved matters, proposed Authority ratification instrument |

**Non-actions (binding):** no grammar/parser/runtime/IR change; no keyword ratified; no Pause #12, XM8, M7, FCQR, certified-surface or `.fugue/` change; no implementation, branch or remote push; the programme remains NOT STARTED; all prior acceptance evidence preserved unrewritten.

**STOP at Authority review.**

---

End of R1 amendment record.

CHORD-AR01-AR05-REFINEMENT-AMENDMENT-01
