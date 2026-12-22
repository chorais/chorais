# CHORD-FUTURE-LANGUAGE-EVOLUTION-PROGRAMME-CHARTER-01

Charter for: the CHORD programme-level future language concern (instrument §3, R3)
Source instrument: AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Status: **DRAFT — becomes OPEN / DESIGNED / RATIFIED / NOT STARTED only upon separate Authority ratification**
Baseline: HEAD `4601ad89`
Date: 2026-12-22

---

## 1. Programme identity

- **Label:** `CHORD-FUTURE-LANGUAGE-EVOLUTION`.
- **Placement:** CHORD programme-level future concern, recorded at `tests/results/CHORAIS-CHORD/`. It is **not** a tranche of CHORAIS-MVP-ER-01 and must not retroactively enlarge WS-LE. Whether the concern also becomes a tracked `.fugue/future/fcqr/` register entry remains reserved to the Authority (D7 §4 adjacency; ND-10 deferred matter).
- **Scope of the ratified direction:** the D1-D8 corpus as amended by AR-01..AR-05 (`CHORD-AR01-AR05-REFINEMENT-AMENDMENT-01.md`), the C-1 communication-semantics addendum, and the revised D5 Revision 01 portfolio. Reserved semantics are reserved **semantics**, not grammar: no keyword is ratified by charter ratification (ND-2 boundary).

## 2. State machine

| # | State | Meaning |
|---|---|---|
| 1 | **DRAFT** | Current refinement and plan under Authority review — **this charter's status now** |
| 2 | **OPEN / DESIGNED / RATIFIED / NOT STARTED** | Architecture, reserved semantic direction, modular backlog and scheduling rules accepted; **no code or implementation milestones authorised** |
| 3 | **PARTIALLY ACTIVATED** | One or more specifically commissioned slices active under their owning programmes; the overarching programme remains open and need not itself have a dedicated execution workstream |
| 4 | **ACTIVE** | Only if the Authority later commissions a dedicated CHORD implementation workstream |
| 5 | **REVIEW / REBASE** | Architecture or dependency change prompts explicit amendment — never silent scope drift |
| 6 | **CLOSED / SUPERSEDED** | Separate Authority act after accepted outcomes or explicit cancellation |

Transitions between states are Authority acts (or instrumented amendments in state 5), never executor inferences.

## 3. Standing rules

### 3.1 Scheduling rule

Ratification fixes **direction, not start date, staffing, calendar priority, delivery deadline, phase gate or resource allocation**. The reason for holding at NOT STARTED is programme logistics, scheduling, capacity and alignment with other programmes — it is neither technical rejection nor an AMBER implementation-feasibility finding. No implied "next milestone must start" obligation exists.

### 3.2 Ownership rule

A language enhancement may be delivered in an RC/Chord workstream, or as an authorised increment inside ECOS, DX or GOV when that programme naturally establishes its semantic requirements and conformance evidence. **Implementation ownership does not transfer semantic authority:** Chord grammar/IR contracts, certified surfaces and cross-programme compatibility always require their own review and Authority acceptance. A programme must not silently introduce Chord keywords as a side effect of implementing infrastructure.

### 3.3 Dependency rule

The roadmap (D5 Revision 01) is a **dependency graph and option portfolio**, not a rigid serial timetable. An item blocks another only when a specific technical or governance dependency is demonstrated and recorded. Independent slices may proceed in parallel or out of numeric phase order when they preserve invariants; a nominally ready slice may remain unscheduled for capacity or better integration evidence. There is no global "Phase 0 complete" unlock — every slice carries its own prerequisite map, and waivers are explicit and evidenced, never assumed.

### 3.4 Organic-alignment test (before every slice)

1. Is the user/developer need demonstrated?
2. Is the correct owning programme identified?
3. Are dependent ECOS/DX/GOV contracts stable enough to avoid immediate retrofit?
4. Is the semantic surface smaller than alternatives using existing constructs?
5. Can the change be accepted independently with golden/dark/integration tests?
6. Are migration, compatibility and rollback explicit?
7. Is there actual capacity and Authority scheduling approval?

Failure of any question means defer or return for design — not shoehorn implementation.

## 4. Slice portfolio (summary — authoritative form in D5 Revision 01)

P1-M0 minimal typed ExpressionIR design (AR-01 gate) → P1-M1 arithmetic/strings (preferred first code slice IF activated) → P1-M2 collections/records → P1-M3 functions/scope/effects → P1-M4 multiple returns/typed errors → P1-M5 modules/structs → P1-M6 integration/conformance. All NOT STARTED. Beyond Phase 1: Phase 2 contract freeze (F-1..F-5), Phase 3 Go kernel (gated), Phase 4 durability + communication (Pause #12 binding; hook-driven resumption an optional candidate GOV model per AR-04), Phase 5 distributed (only if demonstrated; `reconcile` deferred).

## 5. Preservation boundaries (inherited verbatim from the source instrument §6)

WS-LE closure sequence unchanged (LE-M5 acceptance → mandatory pre-closure preservation reconciliation against anchor `46c7172a` → separate closure determination); Pause #12 and all thirteen standing pauses binding; XM8 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`/405/LOCKED; M7 and parser pins; FCQR R-31/R-32 OPEN/DEFERRED; no second evaluator/resolver/scheduler; no competing error taxonomy; no `.fugue/`, certified-surface, grammar or NATOS changes under this charter; C-1 resolved; ND-3 terminology accepted; no remote push.

## 6. Recording

This charter is recorded at the CHORD programme level alongside the corpus it charters. On ratification, the Authority (or a narrow recording direction to Zed) should update the status line to OPEN / DESIGNED / RATIFIED / NOT STARTED and may direct programme-level recording placement. The charter proposes no schedule and allocates no resources.

**STOP at Authority review.**

---

End of Charter.

CHORD-FUTURE-LANGUAGE-EVOLUTION-PROGRAMME-CHARTER-01

---

## RATIFICATION RECORD (dated additive annotation, 2026-12-22 — no historical rewriting)

Per §6 above, the ratification status line is hereby updated by the ratified instrument itself:

- **Ratifying instrument:** AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-RATIFICATION-01, recorded
  verbatim at `.fugue/history/CLE/programme-history/AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-RATIFICATION-01.md`.
- **Charter status: RATIFIED.** Programme state ratified as **OPEN / DESIGNED / RATIFIED /
  NOT STARTED** (ratification §4). ND-10 RATIFIED (§7) — the open-programme charter and
  implementation-gated state are accepted as recorded in this charter (DRAFT status above is
  superseded as to status only; the charter text is the ratified design).
- **Ratified language identity (§5):** "Chord is a portable, statically analysable, governed,
  event-capable, agent-native programming language designed for deterministic durable
  execution."
- **Implementation NOT STARTED (binding):** ratification establishes architectural authority
  only; no start date, delivery schedule, resource allocation or milestone release is
  established (§4, §9); every slice requires a separate commission per §9; no blanket Phase-0
  completion requirement on technically independent slices without an evidenced dependency.
- **Recording placement:** the programme is recorded as the Fugue tranche
  `CHORD-LANGUAGE-EXTERNSIONS` (key `CLE`) in `.fugue/state/cle/` and
  `.fugue/history/CLE/CHORD-LANGUAGE-EXTERNSIONS/` (per AUTHORITY-CLE-FUGUE-TRANCHE-OPENING-ADDENDUM-01
  and ratified by the ratification instrument). The .fugue/ placement question flagged during
  the refinement commission is resolved by that recorded placement.
- **WS-LE closure remains separate** (§10): LE-M5 acceptance → pre-closure preservation vs
  `46c7172a` → separate Authority closure determination; ratification neither closes nor delays
  WS-LE.
- **Restrictions preserved unchanged** (§11): Pause #12 + thirteen standing pauses; XM8/X.M.8
  405/LOCKED (authoritative digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`);
  M7/parser pins; reserved-word pin 118; FCQR statuses; C-1 RESOLVED; ND-3 ACCEPTED; WS-7
  guarantees; single evaluator/resolver/scheduler; no unauthorised surface changes; no remote
  push.
