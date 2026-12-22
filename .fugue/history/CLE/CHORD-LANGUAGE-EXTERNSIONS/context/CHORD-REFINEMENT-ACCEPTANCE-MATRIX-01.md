# CHORD-REFINEMENT-ACCEPTANCE-MATRIX-01

Instrument executed: AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01 (R6)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Acceptance matrix — **NOT RATIFIED; recommendations for Authority review**
Baseline: HEAD `4601ad89`
Date: 2026-12-22

---

## 1. Refinement acceptance matrix (AR-01..AR-05)

| Refinement | Instrument requirement | Where incorporated | Acceptance check | Verdict | Evidence |
|---|---|---|---|---|---|
| **AR-01** Typed ExpressionIR foundation alongside first arithmetic | Minimal typed expression node contract before/as part of first arithmetic; parser emits nothing unsupported; `PredicateIR.expression` compatibility window; two distinct gates (Phase 1 design gate ≠ Phase 2 canonical freeze) | D3 §1.4 (two-stage plan); D5 Rev 01 P1-M0 slice + P1-M1 dependency + F-1 rewrite; D1 §12 note; D8 §7 | Stage 1/Stage 2 separation explicit; P1-M0 gated BEFORE new expression emission; no premature freeze claim; no second evaluator/parser permitted | **GREEN** | D3 §1.4 table; D5 Rev 01 slice table; exact clauses in the R1 amendment record |
| **AR-02** Callbacks: internal-condition triggers only | Trigger = internal execution condition; external event/signal never invoke a callback directly; enter through governed hook; distinctness from duration alone; in-frame function remains a function | D2 §2.2 trigger row rewritten (original "declared event within the execution's scope" **withdrawn** in place); D2 §2.2 note + §2.5 clause; D1 §8 R-7; D4 §4.1 rule 7 | No remaining clause allows an external event/signal to trigger a callback directly; ND-5 refined accordingly | **GREEN** | D2 §2.2/§2.5; D1 R-7; D4 rule 7 |
| **AR-03** Recorded causal order, not universal emission order | Accepted emission decisions carry recorded causal order where the execution graph defines an order; concurrent emissions partially ordered; no artificial total order; five facts distinguished; durable outbox optional host capability; replay does not re-emit | D4 §4 emission-row determinism cell replaced; D2 §2.3 note | Universal deterministic-emission-order claim no longer appears; five-fact distinction already present from C-1 addendum retained; I-2 unchanged | **GREEN** | D4 §4 table; D2 §2.3 |
| **AR-04** Hook-driven resumption explicitly optional and GOV-dependent | Admission ≠ authority to resume/cancel/mutate/continue; default = new independently identified execution; resumption requires explicit GOV decision + durable restart eligibility + declared continuation + Pause #12 disposition; correlation/delivery grant no authority | D2 §2.5 Resumption row annotation; D4 §4.1 rule 3 parenthetical; D1 R-6/R-7 cross-ref; D5 Rev 01 Phase 4 note; D6 ND-4 note | Resumption no longer reads as an inevitable pathway; SIG-8 cross-referenced | **GREEN** | D2 §2.5; D4 rule 3; D6 update block |
| **AR-05** Separate Phase 0 design from remediation | P0-A evidence/design/decisions (no product change); P0-B separately authorised remediation with own owner/change controls/acceptance/rollback; no automatic release; no blanket P0-B block on unrelated Phase 1 slices | D5 Rev 01 Phase 0 restructure (P0-A-1..4, P0-B-1..3); instrument §5 per-slice prerequisite maps | Original false "no product change" classification removed; implementation items explicitly NOT released by the roadmap; per-slice dependency maps present | **GREEN** | D5 Rev 01 Phase 0; dependency graph |

**Instrument acceptance checks (§7):**

| Check | Verdict | Evidence |
|---|---|---|
| Five refinements accurately reflected | **GREEN** | Matrix above; exact clauses in `CHORD-AR01-AR05-REFINEMENT-AMENDMENT-01.md` |
| No language keyword ratified by accident | **GREEN** | Every amended document retains its NOT RATIFIED preamble; charter §1 explicit that reserved semantics ≠ grammar; D2 ratification boundary untouched |
| Phase 1 independently commissionable | **GREEN** | D5 Rev 01 portfolio table with per-slice owner/dependency/verifiable-outcome columns; splitting principle |
| Cross-programme ownership explicit | **GREEN** | Charter §3.2; D5 Rev 01 owner column + cross-programme examples as non-instructions |
| No premature technical-debt implementation | **GREEN** | AR-01 P1-M0 gate; AR-05 P0-B separate authorisation |
| No artificial blanket Phase-0 dependency | **GREEN** | D5 Rev 01: "no P0-B item automatically blocks any unrelated Phase 1 slice"; dashed conditional arrows in the dependency graph |
| NOT STARTED unequivocal | **GREEN** | D5 Rev 01 preamble/status line; charter §2 state 2 → 3 transition is an Authority act |
| No schedule/resources committed | **GREEN** | Charter §3.1 scheduling rule; D5 Rev 01 decision gate |
| WS-LE closure sequence untouched | **GREEN** | D7 §2 verbatim; new §6 confirms separation only |
| Existing evidence and restrictions preserved | **GREEN** | All amendments dated/additive; no historical rewriting; §3 below |

## 2. Organic-alignment test — application record

The test is a **standing gate applied before every future slice commission**, not a one-time check. At this point no slice is commissioned, so the record is: the test is embedded in the charter (§3.4) and cross-referenced from D5 Rev 01. Pre-applying it to the two most likely first commissions, for orientation only (no commission is proposed by this document):

| Question | P1-M0/P1-M1 (typed carriage + arithmetic) | P0-B-1/P0-B-2 (NATOS impl / blueprint regen) |
|---|---|---|
| Need demonstrated | Yes — arithmetic absence (`Chord.g4:1045`) is the recorded most-basic gap; typed carriage is AR-01's anti-debt gate | Yes — 58/58 unparseable blueprints; duplicated serialisers (R-32/ND-9 evidence) |
| Correct owner | Chord/RC (+ DX tooling for P1-M0) | NATOS/ECOS owners; ECOS/DX + R-32 owner |
| Dependent contracts stable | P1-M0 itself stabilises the contract its dependants need | P0-A designs must be ratified first |
| Smaller surface than alternatives | Yes — bounded expression node set | n/a (remediation, not language surface) |
| Independently acceptable | Yes — golden/dark parity per slice | Yes — per commission |
| Migration/compat/rollback explicit | Yes — compatibility window + grammar-epoch pins | Per commission |
| Capacity + Authority scheduling | **Open — this is the retained Authority decision** | **Open — separate commissions** |

Both fail question 7 today by design: nothing is scheduled. That is the correct state, not a gap.

## 3. Conflicts, dependencies and decisions still reserved

| # | Matter | Status |
|---|---|---|
| 1 | Programme ratification itself (direction + charter + revised roadmap) | **Reserved to Authority** — this amendment records, it does not ratify |
| 2 | ND-10 (charter ratification) and all AD/ND dispositions as amended | Executor recommendations; separate ratification acts |
| 3 | Scheduling/start of any slice (incl. arithmetic P1-M1 preference) | **Open Authority decision** — ratification fixes direction, not timing |
| 4 | WS-LE closure (LE-M5 acceptance → pre-closure preservation → closure determination) | Unchanged three-step sequence; nothing in this amendment advances it |
| 5 | `.fugue/` register placement for the future concern | Reserved to Authority (D7 §4 adjacency) |
| 6 | Pause #12 disposition (checkpoint/restart) | Separate Authority act; hook-driven resumption depends on it (AR-04 chain) |
| 7 | R-31/R-32 FCQR statuses | Unchanged; R-32 commissions are separate (ND-9) |
| 8 | XM8/M7/parser pins and all thirteen standing pauses | Unchanged, binding |
| 9 | Implementation of any slice under any owning programme | Requires separate explicit commission with owner, scope, prerequisites, tests, rollback, capacity, start decision |

**One recorded non-conflict note:** the Authority's consolidated review (§2) suggested describing Chord as *designed for* durable execution rather than *durable* in developer-facing descriptions of current capability. That wording qualification does not appear among the five commissioned AR refinements, so it has not been applied to D1 §1; it is surfaced here for the ratification instrument to adopt or decline.

**STOP at Authority review.**

---

End of R6 acceptance matrix.

CHORD-REFINEMENT-ACCEPTANCE-MATRIX-01
