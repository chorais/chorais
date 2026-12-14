# WS4-FUTURE-CONCERN-ROUTING-LEDGER

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS4-PARALLELISM-AND-COORDINATION-01
Authority: figurativelycthulhu
Executor: Zed
Classification: Executor routing ledger — disposition §11 deliverable D4 (§6.3 record-creation rules)
Date: 2026-12-13

## 1. Purpose

Record the actual recorded routing of the WS-4 residual-concern population against the
authoritative Fugue conventions, per disposition §6 (Fugue future-concern routing) and
§8 (routing acceptance). Where the proposed routing and the conventions conflict, the
conflict is recorded here and resolved additively — never silently.

## 2. Conventions inspected (disposition §6.1)

| Source | Finding |
|---|---|
| `.fugue/future/fcqr/INDEX.md` | FCQR is the live authoritative future-concern register (OPEN · ACTIVE · AUTHORITATIVE), opened by AD-FCQR-OPEN-01. **Change rule 2: new items enter only by authority act.** Streams A–F cover concerns inherited from the historical programmes ALPHA-DEMO and DEMO-ALIGNMENT, both CLOSED. The register is a derived catalogue — never an authority grant; the underlying record wins on contradiction. |
| `.fugue/future/README.md` + strategic-review corpus | The gov/ecos/dx/rc/post-1.0/unestablished views are the closed Strategic Review evidence corpus (change rule 5: change only via recorded future update). NOT a general intake register — excluded from WS-4 routing. |
| WS-1 precedent (`WS1-RESIDUAL-CONCERNS-REGISTER.md`) | Active-workstream residual concerns live in a work-dir register with destinations noted; FCQR entries are by-reference where routing to successors occurred. |
| `.fugue/programmes/INDEX.md` | Derived discovery state only (R-1..R-6); not a concern register. |

## 3. Conflict finding (recorded, not silently resolved)

**The FCQR charter covers concerns inherited from historical (CLOSED) programmes.
CHORAIS-MVP-ER-01 is OPEN and ACTIVE, and its workstreams retain their own residual
registers.** Strictly applied, the conventions would place all five WS-4 concerns in the
WS-4 register alone, with no FCQR rows.

The acceptance disposition §6.2 nevertheless proposes FCQR destinations for RC-WS4-1,
RC-WS4-4 and RC-WS4-5, and §6.1 directs the Executor to use the existing Fugue
future-concern mechanism. Disposition change rule 2 admits new items **by authority
act** — and the acceptance disposition IS such an act: it explicitly adopts RC-WS4-1/4/5
with named destinations (D-8: "approved for future-concern routing, subject to the
authoritative Fugue conventions").

**Resolution (additive, attributable):** record the three deferred concerns in the FCQR
as a new dated stream — **Stream G — inherited from CHORAIS-MVP-ER-01 (added by
authority act, 2026-12-13)** — each by-reference to
`WS4-RESIDUAL-CONCERNS-REGISTER-01.md` as the underlying record (FCQR contradiction
rule: the underlying record wins). Each row is marked as an authority-act entry from an
ACTIVE programme so the Stream A–F historical-programme framing is not silently
stretched. A dated additive addendum is appended to `FCQR-CURRENT-STATE.md`. No
strategic-review corpus file is touched. No existing row, stream, priority or
disposition log entry is modified.

**RC-WS4-2 and RC-WS4-3 receive NO FCQR row.** The disposition §5 binding prohibition —
"This concern SHALL NOT be silently transferred to a future programme merely to permit
closure" — and their ownership determination (CHORAIS-MVP-ER-01 / WS-4) mean they are
retained by the active workstream as pre-closure gates. Transferring them to FCQR
(successor consumption audience) would misrepresent them as deferred rather than
retained. They remain fully recorded in `WS4-RESIDUAL-CONCERNS-REGISTER-01.md`.

## 4. Recorded routing (the actual paths)

| Concern | Recorded at | Row / section | Treatment |
|---|---|---|---|
| RC-WS4-1 | `.fugue/future/fcqr/INDEX.md` | Stream G row (CER-WS4-1) + underlying record `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` | Future concern — language evolution + ECOS-J consultation |
| RC-WS4-4 | `.fugue/future/fcqr/INDEX.md` | Stream G row (CER-WS4-4) + underlying record | Future concern with explicit R5 gate — CHORAIS-MVP-ER-01 / R5 validation successor |
| RC-WS4-5 | `.fugue/future/fcqr/INDEX.md` | Stream G row (CER-WS4-5) + underlying record | Future concern — Chorais replay/conformance successor |
| RC-WS4-6 | `.fugue/future/fcqr/INDEX.md` | Stream G row + underlying record | Future concern — Chorais language evolution, PRIORITISED (Authority corrective-phase review, 2026-12-13; Level-S timeout authoring gap; NOT a WS-4 closure prerequisite) |
| RC-WS4-2 | `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` | RC-WS4-2 dated closure entry | Retained corrective gate — **CLOSED** by Authority review 2026-12-13 (`WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §2); no FCQR row (never had one) |
| RC-WS4-3 | `WS4-RESIDUAL-CONCERNS-REGISTER-01.md` | RC-WS4-3 dated closure entry | Retained corrective gate — **CLOSED** by Authority review 2026-12-13 (`WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §2); no FCQR row (never had one); Level-S authoring gap separately recorded as RC-WS4-6, not reopened |
| RC-I11-1 | `WS1-RESIDUAL-CONCERNS-REGISTER.md` (untouched) | Existing row | ECOS-J routing preserved (D-9) |
| RC-P4-1 | `WS1-RESIDUAL-CONCERNS-REGISTER.md` (untouched) | Existing row | ECOS-J / bridge-diagnostic routing preserved (D-9) |
| Register current-state addendum | `.fugue/future/fcqr/FCQR-CURRENT-STATE.md` | Dated addendum § | Records Stream G addition and the two retained gates |

FCQR identifiers: the FCQR item-ID convention is stream-scoped (DA-FC-NN, FC-N, R-N…).
The WS-4 concerns already carry authoritative identifiers (RC-WS4-N) adopted by the
Authority; creating a second identifier set would violate §6.3 "preserve an existing
authoritative identifier where one exists". Stream G rows therefore use the RC-WS4-N
identifiers directly, prefixed `CER-` is **not** used. Stream G rows are keyed
`RC-WS4-1`, `RC-WS4-4`, `RC-WS4-5` to keep the authoritative identifier single and
stable.

## 5. Acceptance checklist (disposition §8)

| Requirement | State |
|---|---|
| All five WS-4 residual concerns individually dispositioned | DONE — register §register summary; superseded 2026-12-13: the population is now six concerns with RC-WS4-2/3 CLOSED and RC-WS4-6 added by the Authority's corrective-phase review (see `WS4-AUTHORITY-CORRECTIVE-REVIEW-RECORD-01.md` §4) |
| RC-WS4-2 / RC-WS4-3 visible as pre-closure gates | DONE — register + tranche record + this ledger; **RESOLVED 2026-12-13**: both gates CLOSED by the Authority's corrective-phase review; XM8 preservation gate remains |
| FCQR and programme registers inspected | DONE — §2 |
| No duplicate future concern created | Verified — Stream G rows are by-reference additions keyed to new (WS-4-origin) concerns; no existing row covers them; strategic-review corpus untouched |
| Every deferred concern has an authoritative destination | DONE |
| Every deferred concern has a reconsideration trigger | DONE |
| Every deferred concern has measurable acceptance requirements | DONE |
| RC-I11-1 / RC-P4-1 routing intact | DONE — WS-1 register unmodified |
| No closed programme silently reopened | Verified — Stream G is an authority-act entry from an ACTIVE programme, explicitly dated and attributed; ALPHA-DEMO / DEMO-ALIGNMENT untouched |
| No future-concern record grants implementation authority | Verified — Restrictions field present in every record |
| Register updates attributable and additive | DONE — dated Stream G section + dated FCQR-CURRENT-STATE addendum; no row modified or removed |
| Final routing ledger identifies actual recorded paths | DONE — §4 |

## 6. Executor declaration

- The routing above reflects the conventions as found; the Stream G precedent
  (authority-act entry from an active programme) is flagged here for Authority
  visibility. If the Authority intends a different destination for any Stream G row,
  the correction is a recorded Authority act — this ledger does not foreclose it.
- Every recorded future-concern entry is a catalogue position only: no implementation
  authority is conferred, no concern is resolved by recording, and the underlying
  register (`WS4-RESIDUAL-CONCERNS-REGISTER-01.md`) remains the authoritative record.
