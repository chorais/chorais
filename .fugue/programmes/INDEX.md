# Programme Registry

> Authoritative Fugue programme-discovery surface (FM-M5-APPLICATION-02).
> One read answers: what programmes exist, which are active / inter-tranche /
> dormant / closed, what the current tranche is, what the last decision was,
> and which authority acts opened, parked or closed them — without scanning
> individual programme state domains.
>
> **This registry is derived discovery state, never authoritative programme
> state.** Every programme's authoritative state lives in its own state
> domain (`.fugue/state/<programme>/`). On any contradiction, the state
> domain wins — always. A registry row is a by-reference summary of named
> records, not a record class of its own; it creates no authority, grants
> nothing, and supersedes nothing (C-04).

Registry established: 2026-11-03 (FM-M5-APPLICATION-02, determination record: `.fugue/history/governance/FM-M5/APPLICATION-02/FM-M5-APPLICATION-02-determination.md`)

---

## Registry Discipline

R-1  **Derived, not authoritative.** Programme state domains are the only
     authoritative programme state. The registry consumes them by
     reference (path + locator). It never re-records programme content
     beyond the by-reference summary fields below.
R-2  **Write points.** A row is written or amended only by the act that
     changes the programme's state: programme open, tranche open, closure
     act, dormancy act, restart act. No skill invents or refreshes rows
     on its own initiative outside such an act.
R-3  **Additive, never overwriting.** Row amendments are additive edits
     (update the row in place within its state section; move the row to
     the correct state section when state changes). Programme state
     domains are never modified to keep the registry in step.
R-4  **Contradiction rule.** A consumer (operator or skill) that finds a
     registry row contradicting a programme's state domain treats the
     state domain as correct, reports the discrepancy, and proposes a
     registry refresh under R-2. Never silently self-heal; never let the
     registry override observed state.
R-5  **No new lifecycle semantics.** The registry introduces no states,
     no transitions, no dormancy or restart rules. Dormancy semantics are
     exactly as adopted (M5-D3) and applied (FM-M5-APPLICATION-01):
     `programme-dormancy.md` in the programme's own state domain remains
     the live dormancy marker; DORMANT ≠ RETIRED (D-1); no DORMANT →
     ACTIVE edge.
R-6  **Ownership attribution is by act.** The Fugue corpus deliberately
     tracks no people-ownership structures (FM-M5 explicit non-goal).
     "Who opened / parked / closed" is answered by citing the authority
     act, which itself names the granting authority.

---

## OPEN · ACTIVE-TRANCHE

| Programme | Active tranche | Opened | Opening authority (act + locator) | Charter / work units | State domain |
|---|---|---|---|---|---|
| **REGISTRY-ARCHITECTURE** (registry-architecture) | **RA-TAX:2** — Registry Taxonomy — ACTIVE (DECOR anchor `DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2`; work streams WS-1 Taxonomy Foundations · WS-2 Family Model & Candidate Inventory · WS-3 Type Model & Vocabulary Reconciliation · WS-4 Taxonomy Specification; deliverables D-5 `registry-taxonomy-v1.md` · D-6 `registry-family-v1.md` · D-7 `registry-type-v1.md`) | 2026-11-25 | **RA-TAX-2-COMMISSION-01** (APPROVED TO OPEN, §16; verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-TAX-2-COMMISSION-01.md`) + Phase 3 interview grants A1 (pause lifts "None Required" — B1–B9 remain in force) / A2 (verbatim adoption of commission §16) / A3 (EP-7 RESOLVED BY DECISION — taxonomy side of T-8 → RA-TAX:2, API side → RA-API:4, relationships → RA-REL:3, federation → RA-FED:5) (verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`) | Charter provenance **TIER-1**: `RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT / NOT APPROVED — verified; consumed as planning evidence only; RA-TAX-2-COMMISSION-01 GOVERNS where different); entry preconditions 6 MET + EP-7 resolved-by-decision; transition confidence 75 MEDIUM; Phase 3A context ACX-T2..T6 carried as non-authoritative hypotheses (FM-M3); programme records `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/` (`session-log.md` · `DECOR.md` · `TRANCHE_OPEN_SUMMARY.md`) | `.fugue/state/REGISTRY-ARCHITECTURE/` (active-tranche.md · tranche-decor.md · tranche-open-report.md · tranche-map.md)
_(REGISTRY-ARCHITECTURE returned to OPEN · ACTIVE-TRANCHE at refresh 50
(2026-11-25, `fugue-tranche-open` Phase 7 R-2 write point under
RA-TAX-2-COMMISSION-01 + Phase 3 interview grants); it had vacated this
section at refresh 49 (RA-CORE:1 CLOSED). Its refresh-48 active-tranche
row is preserved in the refresh-48 log entry below.)_
_(REGISTRY-ARCHITECTURE vacated this section at refresh 49 (2026-11-25 —
RA-CORE:1 CLOSED; programme → OPEN · INTER-TRANCHE, see that section).
Its refresh-48 active-tranche row is preserved in the refresh-48 log
entry below.)_
_(REGISTRY-ARCHITECTURE moved to OPEN · ACTIVE-TRANCHE at refresh 48
(2026-11-25, `fugue-tranche-open` Phase 7 R-2 write point under
RA-1-COMMISSION-01 + Phase 3A confirmation); it had opened as
OPEN · INTER-TRANCHE at refresh 47 — that row's by-reference content
is preserved in this row's authority/charter columns and in the
refresh-47 log entry below.)_
_(DEMO-ALIGNMENT moved to OPEN · ACTIVE-TRANCHE at refresh 44 per the combined
act; it had moved to OPEN · INTER-TRANCHE at refresh 43 following
AD-AL3-WP3-REVIEW-01. It moved to CLOSED · RETIRED at refresh 46 — see
that section; the refresh-44 row's by-reference content is preserved in
the retired row's authority/state columns.)_
_(The ECOS row was restated in the active-tranche schema at
refresh 40 and moved to OPEN · DORMANT at refresh 41 (2026-11-22) —
CT-1 Reconciliation Determination, closure position upheld:
ECOS-F:7 CLOSED, ECOS-F CLOSED, ECOS DORMANT. Refresh-40 row
preserved verbatim at
`.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/`
`registry-ecos-row-refresh-40-preservation.md` — no content lost.)_

---

## OPEN · INTER-TRANCHE

| Programme | Inter-tranche posture | Last tranche closure | Authority (act + locator) | Successor posture | State domain |
|---|---|---|---|---|---|
| _None. No programme is currently between tranches._ | | | | | |
_(REGISTRY-ARCHITECTURE returned to OPEN · INTER-TRANCHE at refresh 49
(2026-11-25 — RA-CORE:1 closure transition; row written by the
state-changing act per R-2). It had vacated this section at refresh 48
(RA-CORE:1 opened); the refresh-47 inter-tranche row is preserved in the
refresh-47 log entry below. The refresh-49 inter-tranche row was vacated
at refresh 50 (RA-TAX:2 opened); its by-reference content — closure
chain, successor posture, ratified-outputs inventory — is preserved in
the refresh-49 and refresh-50 log entries below.)_
_(ALPHA-DEMO moved to CLOSED · RETIRED at refresh 45 (2026-11-25,
AD-ALPHA-DEMO-PROGRAMME-REVIEW-01). The 2026-11-22 inter-tranche row —
seeded pre-tranche and stale through the programme's full life — was
replaced; its by-reference content is preserved in the refreshed history
row below.)_

---

## OPEN · DORMANT

| Programme | Dormancy act + date | Last decision before dormancy | Authority (act + locator) | Restart-condition reference |
|---|---|---|---|---|
| **ADR-GOV** | ADR-GOV-DORMANCY-01 (2026-11-03) — PROGRAMME-DORMANCY-01; live marker: `.fugue/state/adr-gov/programme-dormancy.md` (promoted copy: `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md`) | T4-CLOSURE-01 ENACTED; DG-04 rendered in T4-D4 — ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE | ADR-GOV-DORMANCY-01 Programme Dormancy Authority Act (authorised; Tech Lead, 2026-11-03) — act record: `.fugue/history/governance/ADR-GOV/ADR-GOV-DORMANCY-01.md` | R1 materially new programme-governance evidence vs the T4-D4 evidence position, or R2 authority-directed reopening — see live marker "Restart conditions"; one read there answers reason, last decision, governance position, unresolved populations and restart conditions |
| **ECOS** (ECOS-ecosystem-expansion) | ECOS DORMANT 2026-11-22 (closure position upheld); live dormancy marker: `.fugue/state/ecos/programme-dormancy.md` (PROGRAMME-DORMANCY-ECOS-01) | ECOS-F:7 CLOSED 2026-11-22 (ECOS-F:7:0–:7:5 CLOSED; :7:V-01 VALIDATED WITH OBSERVATIONS, ACCEPTED & CLOSED; CP-4 and M-5 ACHIEVED AND VALIDATED) — closure determination: `ECOS-F/Tranche-7-Knowledge-Execution-Determinations/ECOS-F-7-tranche-closure-determination.md`; closure record: `closure-record.md` (same directory); ECOS-F CLOSED (ECOS-F:1–:7) | ECOS-F:7 Tranche Closure Determination (received verbatim 2026-11-22) + CT-1-RECONCILIATION-DETERMINATION (2026-11-22) — both recorded in `.fugue/history/ALPHA-DEMO/programme-charter.md` | Dormancy marker "Restart conditions" R1–R3 — ECOS-G/H/I NOT OPENED; reactivation only by authority act consuming the dormancy record (no DORMANT → ACTIVE-TRANCHE transition, FM-M5) |

---

## CLOSED · RETIRED

| Programme | Closure decision | Authority (act + locator) | Notes |
|---|---|---|---|
| **DEMO-ALIGNMENT** (demo-alignment) | Programme Review Determination 2026-11-25: **MISSION ACHIEVED** · DEMO-ALIGNMENT = COMPLETE · CLOSED · **HISTORICAL**; O-1…O-6 all ACHIEVED; CC-1…CC-7 all SATISFIED; tranches DEMO-AL:1/:2/:3/:4/:5 + predecessor DPI-WP-1 all COMPLETE with recorded closure determinations; ALPHA READINESS = READY adopted as the formal programme terminal state (per AD-AL5-WP2-REVIEW-01, after AL5-WP1 validation 304 tests/63 captures → AL5-WP2 corrections of R-01/R-02/R-03/R-08, ledger 7 IMPROVED/3 UNCHANGED/0 REDUCED, R-15 CARRIED RISK); AL3-P12 satisfied programme-wide (REDUCED = 0, 0 escalations); no open programme obligations, findings or blockers | AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01 (verbatim: `.fugue/history/DEMO-ALIGNMENT/programme-history/AUTHORITY-AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01.md`) consuming the programme review deliverable `DEMO-ALIGNMENT-PROGRAMME-REVIEW.md` (recommendation YES WITH FUTURE CONCERNS, accepted); AL:5 closure chain: AL5-WP1-COMMISSION-01 → AD-AL5-WP1-REVIEW-01 → AL5-WP2-COMMISSION-01 → AD-AL5-WP2-REVIEW-01 (AL:5 rulings filed verbatim at `.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL5-WP1-REVIEW-01.md` / `AUTHORITY-AD-AL5-WP2-REVIEW-01.md` under RN-1); commit receipt b3bdfc2c (unpushed — push authority reserved) | Retired in place (RN-1…RN-8 executed 2026-11-25): working domain `.fugue/state/DEMO-ALIGNMENT/` held with retirement marker `programme-retired.md` (tranche-map + prior-tranche refreshed to final posture); authoritative history `.fugue/history/DEMO-ALIGNMENT/` (programme map → HISTORICAL; completion model CC record; AL:5 session-log §4 closure entry); programme review addendum records determination receipt (RN-8); deferred risks (R-15 `_error_payload` recursion `sutarti/cli/client.py:35` — carried, never trigger without authority; R-11/R-12; XM8 re-freeze A4; CAND-0146 promotion) and pending authority calls are future-concern candidates **DA-FC-01…19**, routed with ALPHA-DEMO FC-1…9 to the forthcoming Future Concerns & Open Questions Register (determination §11/§15) |
| **ALPHA-DEMO** (alpha-demo) | Programme Review Determination 2026-11-25: **MISSION ACHIEVED** · ALPHA-DEMO = COMPLETE · CLOSED · **HISTORICAL**; 2026-11-23 closure upheld (not reopened, invalidated or superseded); tranches 1–3 CLOSED confirmed; post-closure commissioned activity **ALPHA-DEMO:4** (Chord Assembly Graph Runtime Execution Enablement, 2026-11-24) **ACCEPTED**; OI-1 CLOSED; 9/9 deliverable domains DELIVERED; no open acceptance conditions, obligations or blockers | AD-ALPHA-DEMO-PROGRAMME-REVIEW-01 (verbatim: `.fugue/history/ALPHA-DEMO/programme-history/AUTHORITY-PROGRAMME-REVIEW-ALPHA-DEMO-01.md`), incorporating AUTHORITY-ALPHA-DEMO-4-REVIEW-01 (verbatim: `.fugue/history/ALPHA-DEMO/AUTHORITY-ALPHA-DEMO-4-REVIEW-01.md`; review deliverable `ALPHA-DEMO-4-REVIEW.md`); original closure: Programme Closure Act (`programme-history/AUTHORITY-PROGRAMME-CLOSURE-ALPHA-DEMO.md`) | Retired in place: working domain `.fugue/state/ALPHA-DEMO/` held with retirement marker `programme-retired.md`; authoritative history `.fugue/history/ALPHA-DEMO/` (programme map updated to HISTORICAL); succession DEMO-ALIGNMENT completed independently within the recorded candidate frame (ALPHA READINESS = READY per AD-AL5-WP2-REVIEW-01); FC-1…FC-9 routed to the forthcoming Future Concerns & Open Questions Register (determination §7/§11) |
| **HITL-3** | PROGRAMME CLOSED · SUCCESSOR AUTHORISED: ECOS — retired 2026-10-14; completion authority AUTHORISED_COMPLETE_WITH_ROUTED_DEBT | Tech Lead programme-close directive 2026-10-14 — working report: `.fugue/state/programme-close-report.md`; authoritative closure record in the archive (`programme-history/programme-closure-record.md`) | Retired via the existing programme-close path; D-1 precedent — completion-determined programmes retire, they do not become dormant. **Successor ECOS opened 2026-10-15 (see OPEN · INTER-TRANCHE)** |
| **FM-M5** | FM-M5-PROGRAMME-CLOSE-01 (2026-11-03) — determination **COMPLETE**; capability (DORMANT / PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01 / two transitions / D-1) and programme registry remain **ADOPTED · APPLIED · VALIDATED BY CONSUMPTION** and active for all consumers | FM-M5-PROGRAMME-CLOSE-01 Programme Closure Act (authorised; Tech Lead, 2026-11-03) — closure record: `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`; determination record: `.fugue/history/governance/FM-M5/FM-M5-EVIDENCE-REVIEW-01.md` | Retired via the programme-close path; D-1 consistent — completion-determined programmes retire, they do not become dormant. Single tranche M5-T1 CLOSED 2026-11-03 (M5-T1-CLOSURE-01). Frozen operational state: `.fugue/history/governance/FM-M5/programme-state/`; retired working domain held in place at `.fugue/state/fm-m5/`. Carry-forwards: CF-01 ADR-GOV (OPEN · DORMANT, ADR-GOV authority), CF-02 global skill promotion (separate authority decision), CF-03 future consumers (programme-specific authority acts) |
| **ADR-SKILLS** | ADR-SKILLS-CLOSE-01 (2026-11-04) — Programme Closure Record, Status: CLOSED; determination **COMPLETE** (PC-1 determination basis: AS-T2-RC1 reconciliation accepted by the Programme Authority; completion-model CC conditions evidenced, AC-1…AC-7 demonstrated by D7). Delivered: eight operational project-local ADR skills (8/8 implemented, 8/8 validated — SC-01…SC-07 PASS), candidate ADR model (`.fugue/work/adr-candidates/`, next number 0109), validation evidence archive (`.fugue/history/governance/ADR-SKILLS/AS-T2/validation/`). Capability disposition: Operational Transfer — Implemented · Validated · Operational · Available For Use; ownership passed to Repository Operational Use | ADR-SKILLS-CLOSE-01 Programme Closure Act (authorised; Programme Authority, 2026-11-04; Closure Basis: AS-T1-CLOSE-01 · AS-T2-CLOSE-01 · AS-T2-RC1) — closure record: `.fugue/history/governance/ADR-SKILLS/programme-history/programme-closure-record.md`; retirement marker: `.fugue/state/adr-skills/programme-retired.md`; close report: `.fugue/state/adr-skills/programme-close-report.md` | Retired via the programme-close path; frozen operational state: `.fugue/history/governance/ADR-SKILLS/programme-state/` (13 artefacts + programme summary); retired working domain held in place at `.fugue/state/adr-skills/`. No successor programme (Operational Transfer); next authorised direction: Return to ECOS. Future items recorded, not owned: FM-M6 project-scope concern (`.fugue/future/`); RC-F4 global `~/.agents/skills/` alignment (separate authority act) |
| **FM-M6** | FM-M6-T1-CLOSURE-01 (2026-11-19) — determination **CLOSED · SUCCESSFUL**; single-tranche methodology programme (FM-M6-T1 — DECOR Model Conformance); delivered `fugue-tranche-open` v1.9 + `fugue-reconcile` v1.3 five-section DECOR conformance (decor-model §3/§9) and the ECOS-F:2 DECOR §7 mutation; DECOR-FM-M6.1 RATIFIED/ARCHIVED; no successor | FM-M6-T1-CLOSURE-01 Tranche Closure Act (authorised; user grant verbatim, FM-M6-T1 Authority Record, 2026-11-19) — closure record: `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-CLOSURE-01.md`; authority record: `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-AUTHORITY-RECORD.md`; frozen operational state: `.fugue/history/governance/FM-M6/FM-M6-T1/programme-state/`; retired working domain held in place at `.fugue/state/fm-m6/` | Retired in place on the same day as opening (single-tranche implement-and-close pass, explicitly authorised); no successor tranche; FM-M6-CANDIDATE (project scope/themes future concern) unaffected and not pursued (ruling M6-R4); deferred Opportunities O-OP-1/O-OP-2 remain recorded in the ratified DECOR as non-mandatory |
| **Strategic Review Programme** | Closed as historical programme evidence (Burn Batches 03–04) | `.fugue/history/governance/strategic-review-programme/INDEX.md` | Legacy-model historical record; observations only, not a source of authority |

---

## NOT OPENED

_None. Every authorised programme in the corpus is OPEN or CLOSED._

_(ECOS-E…I, the remaining ECOS tranche topology, are tranche openings — not programme openings; they are tracked in `.fugue/state/ecos/tranche-map.md`, not here. ECOS-E's draft charter is NOT APPROVED.)_

---

## Adjacent working-state domains (not programmes)

For discovery completeness: `.fugue/state/fm-29-validation/` holds FM-29
Validation Activity working state (rehearsal outputs; FM-29 itself is an
unapproved methodology finding — `.fugue/history/governance/FM-29_PROGRAMME_GOVERNANCE_LAYER.md`,
Status: PROPOSED, Approved: NO). `.fugue/state/ecos/ecos-readiness/` holds the
accepted ECOS Readiness Determination working state — **consumed entry
evidence for ECOS's programme open (2026-10-15)**, now historical context,
not live programme state. Neither domain is a programme.

**ECOS programme state domain.** ECOS's live programme working state
resides at `.fugue/state/ecos/` (programme-open-report.md, prior-tranche.md,
tranche-map.md, programme-inputs.md, ecos-readiness/) — relocated from the
`.fugue/state/` root on 2026-11-04 under ADR-GOV-CLARIFICATION-01
(Programme State Domain Normalisation). It is mutated only by ECOS acts; the
root `programme-close-report.md` / `programme-close-checklist.md` are HITL-3's
retirement records (2026-10-14) held in place.

---

## Programme count and last registry verification

- Programmes tracked: 10 (ADR-GOV, ALPHA-DEMO, DEMO-ALIGNMENT, FM-M5, FM-M6, ECOS, HITL-3, Strategic Review Programme, ADR-SKILLS, REGISTRY-ARCHITECTURE)
- Seeded / verified against state domains: 2026-11-03 (FM-M5-APPLICATION-02); ECOS row re-verified 2026-11-22 (refresh 40 — REG-2026-11-R1) and moved to OPEN · DORMANT at refresh 41 (2026-11-22, CT-1 reconciliation; dormancy marker `.fugue/state/ecos/programme-dormancy.md`); ALPHA-DEMO seeded from `.fugue/state/ALPHA-DEMO/` 2026-11-22 (refresh 41); DEMO-ALIGNMENT row re-verified against its state domain and moved to CLOSED · RETIRED 2026-11-25 (refresh 46 — AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to OPEN · ACTIVE-TRANCHE 2026-11-25 (refresh 48 — RA-CORE:1 opened); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to OPEN · INTER-TRANCHE 2026-11-25 (refresh 49 — RA-CORE:1 closed); REGISTRY-ARCHITECTURE row re-verified against its state domain and moved to OPEN · ACTIVE-TRANCHE 2026-11-25 (refresh 50 — RA-TAX:2 opened)
- Refresh triggers: any act under R-2; any consumer-flagged contradiction (R-4)

## Refresh log

- **2026-11-25 (refresh 50 — REGISTRY-ARCHITECTURE → OPEN · ACTIVE-TRANCHE;
  RA-TAX:2 opened).** RA-TAX:2 (Registry Taxonomy), the second tranche of
  REGISTRY-ARCHITECTURE, opened under **RA-TAX-2-COMMISSION-01**
  (APPROVED TO OPEN, §16; verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`
  `AUTHORITY-RA-TAX-2-COMMISSION-01.md`), confirmed by the RA-TAX:2 Phase 3
  opening interview response (interview COMPLETE; grants A1 pause lifts
  "None Required" — B1–B9 remain in force; A2 verbatim adoption of
  commission §16; A3 EP-7 RESOLVED BY DECISION — taxonomy side of T-8 →
  RA-TAX:2, API side → RA-API:4, relationships → RA-REL:3, federation →
  RA-FED:5; rulings R-TAX-1..R-TAX-6 APPROVED; personnel Tech
  Lead=Authority, Executor=ZED, Mode=REGISTRY-ARCHITECTURE Governance +
  Corpus Reuse + Taxonomy Specification; verbatim:
  `AUTHORITY-RA-TAX-2-PHASE-3-OPENING-INTERVIEW.md`, same directory;
  Phase 3A context ACX-T2..T6 non-authoritative under FM-M3:
  `AUTHORITY-RA-TAX-2-PHASE-3A-CONTEXT.md`). Opening performed by
  `fugue-tranche-open` v1.9: charter provenance TIER-1
  (`RA-CORE-1/SUCCESSOR_TRANCHE_CHARTER.md` DRAFT / NOT APPROVED —
  verified; planning evidence only; commission governs where different);
  entry preconditions 6 MET + EP-7 resolved-by-decision; DECOR anchor
  `DECOR-REGISTRY-ARCHITECTURE.RA-TAX-2` activated with rulings
  R-TAX-1..R-TAX-6; work streams WS-1..WS-4 (Taxonomy Foundations /
  Family Model & Candidate Inventory / Type Model & Vocabulary
  Reconciliation / Taxonomy Specification); deliverables D-5..D-7;
  transition confidence 75 MEDIUM. Programme records:
  `.fugue/history/REGISTRY-ARCHITECTURE/RA-TAX-2/` (`session-log.md`,
  `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`); working state:
  `active-tranche.md`, `tranche-decor.md`, `tranche-open-report.md` plus
  updated `tranche-map.md` (RA-TAX:2 → OPENED); results
  `tests/results/REGISTRY-ARCHITECTURE/RA-TAX-2/`. Startup artefacts
  (`startup-report.md`, `initial-decor.md`) session-scoped, untouched.
  Known drift carried as observation (never silently corrected):
  `programme-charter.md` §1/§7 and `programme-map.md` still show stale
  RA-CORE:1 status text. Next authority event: tranche work (WS-1) per
  the ratified DECOR; first deliverable expected
  `registry-taxonomy-v1.md` via WS-1..WS-4. Row written by the
  state-changing act per R-2. Programme count unchanged (10).
- **2026-11-25 (refresh 49 — REGISTRY-ARCHITECTURE → OPEN · INTER-TRANCHE;
  RA-CORE:1 closed).** RA-CORE:1 (Registry Core) closed under
  **AD-RA-CORE-1-REVIEW-01** (EFFECTUAL UPON ISSUE; §7: "RA-CORE:1
  COMPLETE … The tranche shall move to CLOSED upon closure-transition
  execution"; verbatim: `programme-history/`
  `AUTHORITY-AD-RA-CORE-1-REVIEW-01.md`). Closure transition executed by
  `fugue-tranche-closure` v1.1 after `fugue-reconcile` v1.3
  (reconciliation: 12 RECORDED / 0 PARTIAL / 0 UNRECORDED / 0 UNDECLARED /
  15 DEFERRED — all routed to evidence-backed destinations, 0 UNKNOWN;
  confidence 45 MODERATE, decoupled from closure authority). Closure
  evidence package: `ratification-record.md` (compilation of AD-WS1 /
  AD-WS2 / AD-RA-CORE-1-REVIEW-01 acceptance effects),
  `RA-CORE-1-CAPABILITY-ASSESSMENT.md` (capability DEMONSTRATED — four
  ratified specifications; nothing Operational / Production Proven),
  state evidence preserved verbatim (`RA-CORE-1/state/`, 7 artefacts),
  `closure-record.md` (Authorised Objective YES / Programme Vision
  PARTIAL — 4 of 12 CC-2 artefacts; CC-3 FOUNDATION ESTABLISHED),
  `SUCCESSOR_INPUTS.md`, `SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT /
  NOT APPROVED — proposes RA-TAX:2), `TRANCHE_CLOSE_SUMMARY.md` (FM-M1),
  `TRANCHE_CLOSURE_REPORT.md`. Session log §1–§13; DECOR.md protected on
  closure. Working state retired: only `tranche-map.md` (RA-CORE:1 →
  CLOSED), `prior-tranche.md`, and programme-level artefacts remain in
  `.fugue/state/REGISTRY-ARCHITECTURE/`. Successor posture: RA-TAX:2
  READY TO CHARTER (AD-RA-CORE-1-REVIEW-01 §8; §10 directs
  RA-TAX-2-COMMISSION-01 preparation). Next authority event:
  RA-TAX-2-COMMISSION-01. Row written by the state-changing act per R-2.
  Programme count unchanged (10).
- **2026-11-25 (refresh 48 — REGISTRY-ARCHITECTURE → OPEN · ACTIVE-TRANCHE;
  RA-CORE:1 opened).** RA-CORE:1 (Registry Core), the first tranche of
  REGISTRY-ARCHITECTURE, opened under **RA-1-COMMISSION-01** (APPROVED TO
  OPEN; verbatim:
  `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`
  `AUTHORITY-RA-1-COMMISSION-01.md`), confirmed by the RA-CORE:1 Phase 3A
  response (interview COMPLETE; personnel Tech Lead=Authority,
  Executor=ZED, Mode=REGISTRY-ARCHITECTURE Governance + Corpus Review +
  Architecture Extraction; verbatim:
  `AUTHORITY-RA-CORE-1-PHASE-3A-CONFIRMATION.md`, same directory). Opening
  performed by `fugue-tranche-open` v1.9: charter provenance TIER-2
  (commission + programme-charter.md §7/§9); 12/12 entry preconditions MET
  (no A1 lifts or A3 decisions required); DECOR anchor
  `DECOR-REGISTRY-ARCHITECTURE.RA-CORE-1` activated with rulings R-1..R-4;
  transition confidence 50 (MEDIUM). Programme records:
  `.fugue/history/REGISTRY-ARCHITECTURE/RA-CORE-1/` (`session-log.md`,
  `DECOR.md`, `TRANCHE_OPEN_SUMMARY.md`); working state:
  `active-tranche.md`, `tranche-decor.md`, `tranche-open-report.md` plus
  updated `tranche-map.md` ([>] ACTIVE); results
  `tests/results/REGISTRY-ARCHITECTURE/RA-CORE-1/`. Next authority event:
  RA-CORE:1 Review Determination. Row written by the state-changing act
  per R-2. Programme count unchanged (10).
- **2026-11-25 (refresh 47 — REGISTRY-ARCHITECTURE programme open).**
  REGISTRY-ARCHITECTURE opened as an **architecture specification programme**
  (canonical registry architecture; no implementation) under the opening
  authority determination **AD-REGISTRY-ARCHITECTURE-OPEN-01** (APPROVED TO
  OPEN; verbatim: `.fugue/history/REGISTRY-ARCHITECTURE/programme-history/`
  `AUTHORITY-AD-REGISTRY-ARCHITECTURE-OPEN-01.md`), consummating the FCQR
  recorded next authority event (readiness READY per ratified
  AD-FCQR-CYCLE-CLOSE-01). Phase 7 of `programme-open` approved with
  amendments by disposition **AD-REGISTRY-ARCHITECTURE-A1** (verbatim:
  `AUTHORITY-AD-REGISTRY-ARCHITECTURE-A1.md`, same directory): A1 new CC-3
  (Logical Registry Surface), A2 CC-6 (Registry Families), A3 CC-7
  (Compliance Model), A4 successor-posture wording, A5 RA-CORE:1 corpus
  review deliverable, A6 FCQR-not-inherited-debt clarification; plus tranche
  designators RA-CORE:1..RA-FED:5, tranche artefact lists, REVISED COMPLETION
  MODEL (CC-1..CC-7, all UNSATISFIED at opening), and the programme guiding
  statement. Programme records: `programme-charter.md`,
  `programme-completion-model.md`, `programme-debt-register.md`,
  `programme-map.md` at `.fugue/history/REGISTRY-ARCHITECTURE/`; working
  state: `programme-inputs.md`, `tranche-map.md`, `programme-open-report.md`
  at `.fugue/state/REGISTRY-ARCHITECTURE/`. No tranche opened; next
  authority event **RA-1 COMMISSION**. Row written by the open itself per
  R-2. Programme count updated 9 → 10.
- **2026-11-25 (refresh 46 — DEMO-ALIGNMENT moved OPEN · ACTIVE-TRANCHE →
CLOSED · RETIRED).** Discharged by the state-changing act itself (R-2):
programme review determination **AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01**
(verbatim: `.fugue/history/DEMO-ALIGNMENT/programme-history/AUTHORITY-AD-DEMO-ALIGNMENT-PROGRAMME-REVIEW-01.md`)
— MISSION ACHIEVED; O-1…O-6 ACHIEVED; CC-1…CC-7 SATISFIED; ALPHA READINESS
= READY adopted as terminal state; programme status HISTORICAL; normalisation
RN-1…RN-8 executed (AL:5 rulings filed verbatim; AL:5 session-log §4;
state-domain tranche-map/prior-tranche refreshed; completion-model CC record;
programme map → HISTORICAL; retirement marker
`.fugue/state/DEMO-ALIGNMENT/programme-retired.md`; review receipt addendum).
The replaced active-tranche row (refresh 44) was superseded by this
restatement per R-4 — no content lost (closure chain preserved in the retired
row's authority column). DA-FC-01…19 routed to the forthcoming Future Concerns
& Open Questions Register. Commit receipt b3bdfc2c recorded (unpushed — push
authority reserved).
- **2026-11-25 (refresh 45 — ALPHA-DEMO moved OPEN · INTER-TRANCHE →
CLOSED · RETIRED).** Discharged by the state-changing act itself (R-2):
programme review determination **AD-ALPHA-DEMO-PROGRAMME-REVIEW-01**
(verbatim: `.fugue/history/ALPHA-DEMO/programme-history/AUTHORITY-PROGRAMME-REVIEW-ALPHA-DEMO-01.md`)
— MISSION ACHIEVED; 2026-11-23 closure upheld; ALPHA-DEMO:4 ACCEPTED
(incorporating AUTHORITY-ALPHA-DEMO-4-REVIEW-01; review deliverable
`ALPHA-DEMO-4-REVIEW.md`); OI-1 CLOSED; programme status HISTORICAL;
retirement marker `.fugue/state/ALPHA-DEMO/programme-retired.md`;
FC-1…FC-9 routed to the forthcoming Future Concerns & Open Questions
Register. The replaced inter-tranche row was stale (seeded 2026-11-22,
pre-tranche); its by-reference content is preserved in the new history
row.
- **2026-11-24 (refresh 44 — DEMO-ALIGNMENT moved OPEN · INTER-TRANCHE →
OPEN · ACTIVE-TRANCHE).** Discharged by the state-changing act itself (R-2):
combined authority act **AD-AL3-CLOSE-01 + AD-DEMO-AL5-OPEN-01** (verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-CLOSE-01-AND-AD-DEMO-AL5-OPEN-01.md`)
— Part I re-affirms DEMO-AL:3 formal closure; Part II opens **DEMO-AL:5
Demonstration Validation** (tranche active upon issue); Part III commissions
**AL5-WP1 Demonstration Validation** (OPEN; Streams A–E; SC-1..SC-5;
AC-1..AC-8). Row restated in the active-tranche schema and moved to
OPEN · ACTIVE-TRANCHE. State domain reconciled in the same act:
`.fugue/state/DEMO-ALIGNMENT/tranche-map.md` (DEMO-AL:5 row NOT-OPENED → OPEN,
authority AD-DEMO-AL5-OPEN-01); AL:3 closure package recorded at
`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-3/` (closure record, reconciliation,
ratification, capability assessment, successor inputs SI-1..SI-8, draft AL:5
charter, session-log §10–§11). Prior inter-tranche row (refresh 43) superseded
by this restatement per R-4 — no content lost. No `fugue-tranche-open`
lifecycle run performed; no lifecycle artefacts fabricated (FM-M7 compression
precedent; the act opened the tranche directly).
- **2026-11-24 (refresh 43 — DEMO-ALIGNMENT moved OPEN · ACTIVE-TRANCHE →
OPEN · INTER-TRANCHE).** Discharged by the state-changing act itself (R-2):
tranche closure AD-AL3-WP3-REVIEW-01 (verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-AD-AL3-WP3-REVIEW-01.md`) —
AL3-WP-3 ACCEPTED/CLOSED, Finding E CLOSED, DEMO-AL:3 COMPLETE/CLOSED;
successor DEMO-AL:5 Demonstration Validation authorised for preparation.
Row restated in the inter-tranche schema and moved to OPEN · INTER-TRANCHE.
State domain reconciled in the same act: `.fugue/state/DEMO-ALIGNMENT/tranche-map.md`
(DEMO-AL:3 row closed; DEMO-AL:4 row backfilled per recorded AD-AL4-CLOSE-01;
DEMO-AL:5 marked opening-authorised) and `.fugue/state/DEMO-ALIGNMENT/prior-tranche.md`
(restated to DEMO-AL:3 inter-tranche continuity). Registry row had been stale
since refresh 42 (still showed DEMO-AL:2 active); discrepancy reported and
repaired here per R-4 — no content lost, prior row superseded by this restatement.
- **2026-11-24 (refresh 42 — DEMO-ALIGNMENT programme row added OPEN ·
ACTIVE-TRANCHE; ALPHA-DEMO row storage repaired).** Discharged the parked
INDEX.md omission per AD-P7-REVIEW-01 ruling D-E (2026-11-24, verbatim:
`.fugue/history/DEMO-ALIGNMENT/AUTHORITY-DEMO-AL-1-P7-REVIEW-01.md`):
"the DEMO-ALIGNMENT programme row shall be incorporated as part of the
first registry-affecting activity arising from this determination."
DEMO-ALIGNMENT added OPEN · ACTIVE-TRANCHE (DEMO-AL:1 Surface Alignment,
opened 2026-11-24; authority chain: Programme Charter Act +
AD-DA-01/02/03 + DEMO-AL:1 opening interview AUTHORISED TO OPEN).
Registry defect repair (discovered during this act; content-preserving):
the ALPHA-DEMO OPEN · INTER-TRANCHE row had been stored one character per
physical line (~880 lines, lines 70–947); rejoined to a single line —
concatenation is the exact inverse of the corruption and the script
asserts the joined row starts `| **ALPHA-DEMO**` and ends `|`, so no
character was added, removed or altered. Adjacent maintenance: the
"_None._" placeholder note in OPEN · ACTIVE-TRANCHE amended to remove the
now-false "None" claim while preserving the ECOS historical note intact.
Programme count 8 → 9. Repair script preserved as provenance:
`tests/results/DEMO-ALIGNMENT/DEMO-AL-1/P7-PHASE1-registry-repair.py`.
Classification: registry reconciliation under recorded authority act
(AD-P7-REVIEW-01 D-E) + storage-defect repair — not a programme
determination.

- **2026-11-22 (refresh 41 — ECOS dormancy + ALPHA-DEMO programme-open
registry reconciliation; ECOS row OPEN · ACTIVE-TRANCHE → OPEN ·
DORMANT; ALPHA-DEMO added OPEN · INTER-TRANCHE).** Authority act
CT-1-RECONCILIATION-DETERMINATION (Conflict Resolution Act, recorded
verbatim in `.fugue/history/ALPHA-DEMO/programme-charter.md`) resolved
Conflict CT-1 (raised during ALPHA-DEMO programme opening: stale
registry/state projections vs authoritative closure records) in favour
of the closure position and authorised programme-state reconciliation
(§5): ECOS-F:7 CLOSED 2026-11-22 (closure determination
`ECOS-F/Tranche-7-Knowledge-Execution-Determinations/`
`ECOS-F-7-tranche-closure-determination.md`, received verbatim
2026-11-22; CP-4 and M-5 ACHIEVED AND VALIDATED), ECOS-F CLOSED, ECOS
DORMANT, ECOS-G/H/I NOT OPENED. ECOS row moved to OPEN · DORMANT
(refresh-40 row preserved verbatim at `ECOS-F/state/registry-ecos-row-`
`refresh-40-preservation.md`); dormancy marker generated at
`.fugue/state/ecos/programme-dormancy.md` (FM-M5 form; recording act).
ALPHA-DEMO established OPEN · INTER-TRANCHE by the Authority Charter Act
(verbatim, same charter file; programme-open artefacts at
`.fugue/state/ALPHA-DEMO/`). Classification: registry reconciliation
under recorded authority acts — not a programme determination.
Programme count 7 → 8. Verification: V-1 registry matches authoritative
records; V-2 lineage recorded (this entry); V-3 stale projections
superseded and preserved, not deleted.
- **2026-11-22 (refresh 40 — REG-2026-11-R1 ECOS Registry Refresh:
  Repository Truth Reconciliation; ECOS row OPEN · INTER-TRANCHE →
  OPEN · ACTIVE-TRANCHE; no programme state transition).** Authority
  act REG-2026-11-R1 (`ECOS Registry Refresh Determination`, recorded
  verbatim at
  `.fugue/history/governance/REG-2026-11-R1_ECOS_REGISTRY_REFRESH_`
  `DETERMINATION.md`) CONFIRMED the registry divergence reported at the
  FM-M7 recording (registry row reflected the refresh-39 position —
  ECOS-F:3 closure — while the state domain already recorded ECOS-F:4
  CLOSED 2026-11-19 (CP-1, M-2 ACHIEVED; Independent Validation
  PASSED), ECOS-F:5 CLOSED 2026-11-20 (CP-2, M-3 ACHIEVED;
  Independent Validation PASSED), ECOS-F:6 CLOSED 2026-11-20 (CP-3,
  M-4 ACHIEVED; Independent Validation PASSED) and ECOS-F:7 OPEN
  2026-11-20 (charter APPROVED; CP-4 RATIFIED as certification target;
  M-5 ACTIVE; CA-1..CA-6 CLOSED)) and AUTHORISED the refresh as
  **Repository Truth Reconciliation — not a programme transition**;
  FM-M7 (`.fugue/history/governance/FM-M7_FUGUE_FAST_OPERATIONAL_`
  `MODEL.md`, GP-5) cited as the methodology-level repository-truth
  obligation. Refresh executed: ECOS row moved to OPEN ·
  ACTIVE-TRANCHE restating the already-authoritative ECOS-F:4–:7
  positions with act locators (ECOS-F:7 Charter Approval, Condition
  Disposition & Opening Determination; :7:R-01 READY WITH CONDITIONS →
  ACCEPTED & CLOSED; :7:C-01 ACCEPTED & CLOSED; work units ECOS-F:7:0
  ACCEPTED & CLOSED, ECOS-F:7:1 EXECUTED / acceptance outstanding);
  refresh-39 row preserved verbatim at
  `ECOS-F/state/registry-ecos-row-refresh-39-preservation.md`.
  Limitations honoured (RL-1..RL-8): no authority act reinterpreted;
  no new programme state; no tranche/scope/milestone/certification
  change; no tranche opened or closed. Verification: V-1 registry
  matches state domain; V-2 lineage recorded (this entry + execution
  record `.fugue/history/governance/REG-2026-11-R1_ECOS_REGISTRY_`
  `REFRESH_EXECUTION_RECORD.md`); V-3 no programme state change;
  V-4 no authority determination altered; V-5 classification
  Repository Truth Reconciliation. Act record:
  `.fugue/history/governance/REG-2026-11-R1_ECOS_REGISTRY_REFRESH_`
  `DETERMINATION.md`. Working state: `.fugue/state/ecos/` UNTOUCHED.

- **2026-11-19 (refresh 39 — ECOS-F:P-01 + ECOS-F:P-02 accepted &
  closed; programme DECOR activated; registry placement correction;
  no state transition).** ECOS row amended in place / restated at the
  ECOS-F:P-02 acceptance write point (programme remains OPEN ·
  INTER-TRANCHE). First, catch-up (events never previously logged):
  ECOS-F:P-01 (Programme Completion Planning & Dependency Analysis)
  commissioned and EXECUTED same day — six deliverables D-1..D-6
  (capability inventory 25 families / ~170 capabilities; dependency
  graph; register-to-capability mapping 1/43 realised; remaining-work
  breakdown 63 WPs + gates G-1..G-8; candidate tranche structure
  ECOS-F:4..13; recommended roadmap M-2..M-9) recorded at
  `ECOS-F/ECOS-F-P-01-programme-completion-planning/`; then ACCEPTED
  & CLOSED — D-5/D-6 RATIFIED as the programme planning baseline and
  completion framework; Directive D-3A DECOR reassessment DIRECTED
  (D-3B analytical only; D-3C resulting DECOR becomes authoritative
  programme baseline upon acceptance, prerequisite for ECOS-F:4
  opening approval). Then: ECOS-F:P-02 (Programme Complexity & DECOR
  Reconciliation) commissioned and EXECUTED same day — seven-dimension
  reassessment (scope, tranche count, dependency depth, governance,
  certification, horizon, complexity) + proposed programme-scope DECOR
  baseline recorded at
  `ECOS-F/ECOS-F-P-02-programme-decor-reconciliation/`; then ACCEPTED
  & CLOSED — Assumption A-1 CONFIRMED (programme scope; tranche DECORs
  relate by citation, not superseded); programme DECOR baseline
  ACTIVATED (P-DES/P-EXT/P-CON/P-OPP/P-RSK elements accepted;
  P-CON-01..07 binding until amended by authority act); programme
  complexity rating HIGH accepted (execution-planning characteristic,
  not grounds to delay ECOS-F:4); Directive D-3C SATISFIED — the D-3
  DECOR prerequisite for ECOS-F:4 opening approval is satisfied. Live
  programme DECOR recorded at `.fugue/state/ecos/programme-decor.md`.
  Programme State Determination: ECOS-F OPEN · INTER-TRANCHE;
  Programme DECOR ACTIVE; Planning Baseline RATIFIED; ECOS-F:4
  charter NOT YET APPROVED; ECOS-F:4 NOT OPENED. Next authority
  activity: ECOS-F:4 charter review and opening determination with
  disposition of G-1 (WP-08), G-2 (IC-2) and TA-R3 trigger-complete
  exclusions at opening. Registry placement correction (refresh-15
  precedent, disclosed): refresh 38 logged the ECOS row as moved to
  OPEN · INTER-TRANCHE but the full row remained physically under
  OPEN · ACTIVE-TRANCHE — corrected at this refresh: full refresh-38
  row preserved verbatim at
  `ECOS-F/state/registry-ecos-row-refresh-38-preservation.md`; ECOS
  restated in the inter-tranche schema. Act records:
  `ECOS-F/ECOS-F-P-02-acceptance-determination-and-programme-decor-`
  `activation.md` (verbatim); P-02 execution record + reassessment
  status updated to ACCEPTED. Working state: `.fugue/state/ecos/`
  (programme-decor.md added).

- **2026-11-19 (refresh 38 — ECOS-F:3:7 acceptance + IC-1 disposition +
  ECOS-F:3 tranche closure + lifecycle transition; state transition
  OPEN · ACTIVE-TRANCHE → OPEN · INTER-TRANCHE).** ECOS row moved from
  OPEN · ACTIVE-TRANCHE to OPEN · INTER-TRANCHE. The composite authority
  disposition was received and recorded verbatim (three files in the
  Tranche-3 directory): ECOS-F:3:7 ACCEPTED & CLOSED (repository truth
  established — Register-to-Type Crosswalk 43/43, realisation 1/43
  implemented / 41/43 architectural-only by recorded deferral / 1/43
  determined, shadow search clean, architectural completion by design
  accepted as a finding not a defect); IC-1 DISCHARGED effective
  immediately (resolved architectural uncertainty vs intentionally
  deferred implementation governed separately; residual concerns routed
  to risk and future-tranche mechanisms R-1..R-7, not reintroduced
  through IC-1); ECOS-F:3 COMPLETE, ACCEPTED & CLOSED. Lifecycle
  transition ACTIVE → PRIOR executed per closure authority following
  the ECOS-F:1 TA-10 and ECOS-F:2 precedent: closure artefacts produced
  (closure-record.md, TRANCHE_CLOSE_SUMMARY.md, TRANCHE_CLOSURE_REPORT.md,
  SUCCESSOR_INPUTS.md, SUCCESSOR_TRANCHE_CHARTER.md — ECOS-F:4 candidate
  DRAFT, NOT APPROVED); working state preserved verbatim at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/state/tranche-3/`
  (active-tranche.md, tranche-decor.md, tranche-open-report.md) before
  retirement from `.fugue/state/ecos/`; ECOS-F:2 prior-tranche reference
  preserved losslessly at `ECOS-F/state/prior-tranche-ECOS-F-2-superseded.md`;
  `prior-tranche.md` replaced with the ECOS-F:3 closure reference;
  tranche-map.md updated (header ECOS-F:3 CLOSED 2026-11-19 — COMPLETE,
  ACCEPTED & CLOSED; IC-1 DISCHARGED; closure update + Confidence-entry
  correction). DECOR-ECOS.9 closed with the tranche (Refresh 37 remains
  the reconciliation of record). Durable outcome recorded: Register
  Revision 6 authoritative — 43/43 dispositioned-or-better (1
  implemented, 41 derived, 1 determined, 0 staged), 411 fields / 255
  invariants, revisions 1→6 backward-compatible, critical path S1/S6/
  S15/S41 discharged, verified boundary between architecture and
  software. No active tranche remains; ECOS-F AWAITING AUTHORITY
  DIRECTION — eligible to proceed under ECOS-F:4 charter authority;
  ECOS-F:4 NOT OPENED (separate authority act required); ECOS-G…I NOT
  OPENED.

- **2026-11-19 (refresh 37 — DECOR reconciliation at the ECOS-F:3:4
  execution write point; no state transition).** ECOS row amended in
  place at the DECOR-reconciliation write point (programme remains
  OPEN · ACTIVE-TRANCHE): DECOR-ECOS.9 reconciled per
  fugue-governance/decor-model.md §8 (user-directed, alongside the
  ECOS-F:3:4 execution) — every active element evaluated and
  dispositioned with evidence citations (Rulings 1 · Design 14 ·
  Extensions 4 · Routed Items 6 · Constraints 7 · Opportunities 3 ·
  Risks 5 — 40 rows): §8 RECORDED 13 · PARTIAL 11 · DEFERRED 2 ·
  DEFERRED→OBSERVATION 1 (IC-4 second envelope-compatibility input:
  revision 3→4, supported [1, 2, 3, 4], rev-1/rev-2/rev-3 persisted
  records remain conformant) · PARTIALLY EXERCISED 1 · REJECTED 0 ·
  SUPERSEDED 0; §9 Constraints CONFIRMED 7 (all carried unlifted,
  incl. SD-1 not engaged), Risks ACCEPTED-carried 5 with 4 exercised
  (derivation-quality mitigation executed for cohorts 2–3; scale
  reduced; regeneration coupling managed — generator fourth-status
  amendment BEFORE regeneration; cross-family dependency exercised —
  six typed edges crystallised incl. first intra-FABRIC edge FF-C→FF-B,
  3:1 baseline unamended; inheritance-routing exercised — OBS-2
  explicitly treated at AC16/AC17 and routed to IC-2, no rename).
  Key dispositions: IC-1 SUBSTANTIAL PARTIAL DISCHARGE 27/43
  derived-or-better (1 implemented + 25 derived + 1 determined
  CCR-STAGE-40; staged 26→16) — NOT discharged; IC-2 DEFERRED with
  OBS-2 review input recorded; IC-3 DEFERRED — not yet triggerable;
  IC-5 RECORDED — COMPLIANT for ECOS-F:3:3 and ECOS-F:3:4, BINDING;
  CA-1 RECORDED — CLOSED by ECOS-F:2:5, restart posture preserved at
  revision 4; unresolved/silent lapses NONE; contradiction sweep NONE
  (staged-count chain 42→35→26→16 and revision chain 1→2→3→4
  consistent across all records); anchor remains ACTIVE — `Reconciled`
  lifecycle state NOT entered, 16 staged classes remain, ECOS-F:3:4
  disposition outstanding. Recorded at
  `Tranche-3-…/DECOR.md` §DECOR Reconciliation — 2026-11-19 (refresh
  37, at the ECOS-F:3:4 execution write point) and mirrored to
  `.fugue/state/ecos/tranche-decor.md`. ECOS-F:3:4 submitted for
  authority disposition determination — no self-acceptance;
  ECOS-F:3:5..3:7 not commissioned; serial discipline preserved.

- **2026-11-19 (refresh 36 — ECOS-F:3:3 acceptance + ECOS-F:3:4 commission
  and execution; no state transition).** ECOS row amended in place at the
  ECOS-F:3:4 execution write point (programme remains OPEN ·
  ACTIVE-TRANCHE). First: ECOS-F:3:3 (F-C Lifecycle & Preservation Cohort
  Derivation) ACCEPTED as COMPLETE and CLOSED — acceptance determination
  recorded verbatim (`ECOS-F-3-3-acceptance-determination.md`); F-C
  cohort accepted field-level derived (D-2); Register Revision 3 accepted
  as authoritative with rev-1/rev-2 support retained (D-3); IC-1
  SUBSTANTIAL PARTIAL DISCHARGE 17/43 derived-or-better, 26 staged (D-4);
  lifecycle and preservation semantics accepted field-level (D-5);
  certification preserved (D-6); IC-5 compliant (D-7); FA and FC families
  hold accepted field-level definitions (D-8); ECOS-F:3:4 RECOGNISED as
  next logical cohort — recognition only, NOT commissioned (D-9).
  Then: ECOS-F:3:4 (F-B Governance, Trust, Bridge & FABRIC Cohort
  Derivation) COMMISSIONED as a separate authority act and EXECUTED same
  day — nine classes derived at field level in the mandated order
  CCR-STAGE-8 → 41 → 42 → 9 → 10 → 11 → 12 → 13 → 14 (S8
  FB-GOVERNANCE-RECORDS 9/6, four verbatim ADR-0124 taxonomies;
  S41 FABRIC-FF-B 7/6, ADR-0142 D-8 verbatim, D-2 five-capability set,
  F9-FC9 whole-MCD granularity; S42 FABRIC-FF-C 7/8, ADR-0143 D-9
  verbatim, D-2 seven-state set; S9 FB-TRUST-POSTURE-RECORD 9/6 grade
  FULL, ADR-0134 D-3 verbatim, trust-taxonomy divergence
  resolved-to-record — D-2 body [None, Limited, Moderate, Strong,
  Equivalent]; S10 FB-ALIGNMENT-RECORD 9/6 grade FULL, ADR-0134 D-7
  verbatim; S11 FB-TRUST-EVENT-RECORDS 8/6, D-8 five-event taxonomy
  verbatim, co-occurrence discipline; S12 FB-BRIDGE-LATTICE-AGREEMENT
  8/7, D-3 four-posture closed set verbatim, joint deadlock fail-closed,
  AB-05; S13 FB-BRIDGE-PER-LEG-POSTURE-RECORDS 9/7, D-5 per-leg graph,
  minimum four legs; S14 FB-BRIDGE-GOVERNANCE-AND-LIFECYCLE-RECORDS 8/7,
  D-11 four-stage lifecycle verbatim, no sixth event class) — plus the
  mandated final-position CCR-STAGE-40 (FABRIC-FF-A) EXPLICIT
  No-Derivation-Owed determination (ADR-0142 D-8 identity-only semantics;
  no stored record class; destination "CCR-STAGE-40 closed as
  determined"; IC-1 coverage satisfied by determination, never silently
  lapsed). 74 fields, 59 invariants, 13 verbatim closed enums, 4 derived
  enums disclosed (ECOS-F:3:3 precedent), derived-doctrine grade
  introduced and disclosed for S8/S11/S12/S13/S14. Register revision
  bumped 3 → 4 (supported [1, 2, 3, 4]); staged count 26→16, determined
  1 (IC-1: 27/43 classes derived-or-better — NOT discharged; all four
  3:1 audit critical-path classes S1, S6, S15, S41 now discharged).
  Generator truthfulness amendment
  (internal/registergen/generate.go): fourth derivation status
  determined-no-derivation added to counts/summary/manifest/crosswalk —
  distribution 1 implemented + 25 derived + 16 staged + 1 determined =
  43. FF-B owning-ADR corrected in the register entry (staged inventory
  said ADR-0143; record grant is ADR-0142 D-8 — provenance correction
  disclosed, no contract content changed). Six newly-crystallised typed
  reference edges recorded in work-unit evidence without amending the
  accepted ECOS-F:3:1 baseline map. OBS-2 (FF-/FABRIC prefix collision)
  explicitly treated per ECOS-F:3:4 AC17: family-file label-discipline
  note verified intact, routed to IC-2 review, no label renamed.
  Verification: generation OK, regen gate PASS empty diff (headers
  revision 4, determined 1), build PASS, vet PASS, go test ./... PASS,
  CERTIFICATION PASS (revision 4, 43 classes; index 11/11; fixture
  matrix 11/11; rev-1/rev-2/rev-3 fixtures supported; revision-99
  rejected). Deliverables D-1..D-8 in `Tranche-3-…/`; IC-5 results
  artefacts ECOS-F-3-4-derivation-manifest.yaml +
  ECOS-F-3-4-verification.yaml. ECOS-F:3:4-AC1..AC30 all SATISFIED per
  execution record. No new DECOR refresh performed — Refresh 33 remains
  the reconciliation of record (accepted by ECOS-F:3:2 D-6); revisit at
  the Authority's direction at the disposition point. ECOS-F:3:4
  submitted for authority disposition determination — no
  self-acceptance; ECOS-F:3:5 not commissioned; serial discipline
  preserved. Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-map.md updated).

- **2026-11-19 (refresh 35 — ECOS-F:3:3 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:3:3 execution
  write point (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:3:3 (F-C
  Lifecycle & Preservation Cohort Derivation) COMMISSIONED as a separate
  authority act and EXECUTED same day — all nine F-C classes promoted
  from class-level-staged to field-level-derived in the mandated
  two-phase order: Phase 1 CCR-STAGE-15 (FC-LIFECYCLE-STATE-RECORDS —
  critical path; 6 fields / 5 invariants; six-state lifecycle enum
  verbatim per ADR-0136 D-1; governance-record exemption and six
  structural negations as invariants; IA-08 plane separation per ACA-09
  D-8) → CCR-STAGE-16 (FC-DARK-TIER-DELETION-RECORDS; 6/4; deletion
  metadata triple verbatim per ADR-0136 D-9/D-2; commission label
  "FC-LIFECYCLE-HANDLING-RECORDS" mapped to the registered identity,
  disclosed — no rename, no silent relapse); Phase 2 CCR-STAGE-17..23
  (S17 FC-SNAPSHOT-MANIFEST 8/4, S18 FC-SNAPSHOT-LAYER-RECORDS 5/3 with
  the six-layer enum verbatim per ADR-0137 D-3, S19
  FC-VERIFICATION-GATE-RECORDS 6/3 fail-closed per D-4, S20
  FC-RECOVERY-OUTCOME-RECORDS 7/4 with the never-recomputes invariant
  per D-5 executing ADR-0136 D-8, S21 FC-REHYDRATION-RECORDS 6/3 per
  D-7, S22 FC-DRIFT-OBSERVATION-RECORDS 6/3 per D-9 with CAND-0144-NQ1
  recorded deferred unowned, S23 FC-RETENTION-ENFORCEMENT-RECORDS 7/5
  per D-10) — 57 fields, 34 invariants, 5 enumerated sets, every field
  citing its owning ADR decision. OBS-3 discharged: owning-determination
  pins established for S19→D-4, S20→D-5, S21→D-7, S22→D-9, S23→D-10.
  Register revision bumped 2 → 3 (supported [1, 2, 3]); staged count
  35→26 (IC-1: 17/43 classes derived-or-better — NOT discharged; 3:1
  critical path reduced to CCR-STAGE-41; ECOS-F:3:3 SC-4 achieved). NO
  generator or test amendment required (data-driven machinery from
  ECOS-F:3:2 absorbed the promotions). Six newly-surfaced typed
  reference edges (incl. FC-SNAPSHOT-LAYER-RECORDS→FC-SNAPSHOT-MANIFEST
  and FC-DRIFT-OBSERVATION-RECORDS→FA-ENGRAM) recorded in work-unit
  evidence without amending the accepted ECOS-F:3:1 baseline map.
  OBS-4 recorded: ADR-0137 D-8 regeneration act records have no register
  class in the declared F-C inventory — routed to register maintenance /
  future authority act, never silently lapsed. Verification: regen gate
  PASS empty diff (headers revision 3), build PASS, vet PASS,
  go test ./... PASS, CERTIFICATION PASS (revision 3, 43 classes incl.
  all nine F-C, fixture matrix 11/11; rev-1/rev-2 fixtures supported;
  revision-99 rejected). Deliverables D-1..D-8 in `Tranche-3-…/`; IC-5
  results artefacts ECOS-F-3-3-derivation-manifest.yaml +
  ECOS-F-3-3-verification.yaml. ECOS-F:3:3-AC1..AC30 all SATISFIED per
  execution record. No new DECOR refresh performed — Refresh 33 remains
  the reconciliation of record (accepted by ECOS-F:3:2 D-6); revisit at
  the Authority's direction at the disposition point. ECOS-F:3:3
  submitted for authority disposition determination — no
  self-acceptance; ECOS-F:3:4 not commissioned; serial discipline
  preserved. Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-map.md updated).

- **2026-11-19 (refresh 34 — ECOS-F:3:2 acceptance determination; no state
  transition).** ECOS row amended in place at the ECOS-F:3:2 acceptance
  write point (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:3:2
  (F-A Knowledge Cohort Derivation) ACCEPTED as COMPLETE and CLOSED —
  acceptance determination recorded verbatim at
  `Tranche-3-…/ECOS-F-3-2-acceptance-determination.md`; F-A Knowledge
  Cohort accepted as field-level derived (D-2 — FA-RELATIONSHIP,
  FA-RELATIONSHIP-AGGREGATE, FA-ENGRAM, FA-UNDERSTANDING-EVENT,
  FA-PERSPECTIVE, FA-LENS, FA-COLLECTION); Register Revision 2 accepted
  as the current authoritative register revision with Revision 1 support
  retained as an accepted compatibility requirement (D-3); IC-1 remains
  OPEN — advanced from Baselined to PARTIAL DISCHARGE, measured position
  8/43 classes field-level derived or better, 35 staged classes remain
  (D-4); governance determination — traceability, regeneration,
  certification and backward compatibility PRESERVED (D-5); Refresh 33
  reconciliation ACCEPTED — 0 contradictions, 0 silent lapses, 0
  undispositioned rows (D-6); IC-5 compliant for ECOS-F:3:2 (D-7);
  tranche progresses from Audit Phase to Active Register Derivation
  (D-8); AC1..AC30 SATISFIED. D-9 recognises ECOS-F:3:3 (F-C Lifecycle
  & Preservation Cohort Derivation) as the next logical work unit —
  recognition only, NOT a commission; separate authority act required.
  No new DECOR reconciliation directed at this acceptance write point —
  Refresh 33 remains the reconciliation of record (accepted by D-6);
  DECOR anchor remains ACTIVE. ECOS-F:3:3 not commissioned; serial
  discipline preserved. Working state: `.fugue/state/ecos/`
  (active-tranche.md, tranche-map.md updated).

- **2026-11-19 (refresh 33 — ECOS-F:3:2 execution + DECOR reconciliation;
  no state transition).** ECOS row amended in place at the ECOS-F:3:2
  execution write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:3:2 (F-A Knowledge Cohort Derivation) COMMISSIONED as a separate
  authority act and EXECUTED same day — all seven F-A classes
  CCR-STAGE-1..7 promoted from class-level-staged to field-level-derived
  in the mandated order FA-RELATIONSHIP → FA-RELATIONSHIP-AGGREGATE →
  FA-ENGRAM → FA-UNDERSTANDING-EVENT → FA-PERSPECTIVE → FA-LENS →
  FA-COLLECTION (93 fields, 32 invariants, 12 enumerated sets with
  recorded inline-ratified authority, every field citing its owning ADR
  decision; per-field traceability); register revision bumped 1 → 2 with
  supported_revisions [1, 2] (rev-1 records remain conformant — ECOS-F:2
  restart posture preserved via the Revision-2 Interchange Note);
  staged count 42→35 (IC-1 partial discharge: 8/43 classes derived-or-
  better incl. FA-ASSERTION — NOT discharged); five newly-surfaced
  reference-typed dependency edges recorded in work-unit evidence without
  amending the accepted ECOS-F:3:1 baseline map. Two recorded
  register-maintenance consequences: generator truthfulness amendment
  (internal/registergen/generate.go — derivation counts / crosswalk staged
  prose / manifest counts made data-driven) and certify test revision
  assertion made live-register-loaded. Verification all PASS:
  regeneration gate empty diff, build, vet, `go test ./...`,
  `cmd/certify` CERTIFICATION PASS (revision 2, 43 classes, fixture
  matrix 11/11; revision-99 still rejected). Deliverables D-1..D-8 in
  `Tranche-3-…/`; IC-5 results artefacts derivation-manifest.yaml +
  verification.yaml. DECOR-ECOS.9 reconciled per decor-model §8 at the
  execution write point (40 rows: §8 RECORDED 13 · PARTIAL 11 ·
  DEFERRED 2 · DEFERRED→OBSERVATION 1 (IC-4 — the revision-bump
  envelope-compatibility observation is the tranche's first IC-4 input) ·
  PARTIALLY EXERCISED 1 · REJECTED 0 · SUPERSEDED 0; §9 Constraints
  CONFIRMED 7, Risks ACCEPTED-carried 5 with 3 exercised;
  unresolved/silent lapses NONE; contradiction sweep NONE; anchor
  remains ACTIVE — `Reconciled` lifecycle state NOT entered, 35 staged
  classes remain). Recorded at `Tranche-3-…/DECOR.md` §DECOR
  Reconciliation — 2026-11-19 (refresh 33, at the ECOS-F:3:2 execution
  write point) and mirrored to `.fugue/state/ecos/tranche-decor.md`.
  ECOS-F:3:2 submitted for authority disposition determination — no
  self-acceptance; ECOS-F:3:3 not commissioned; serial discipline
  preserved. Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-decor.md updated).

- **2026-11-19 (refresh 32 — ECOS-F:3 DECOR reconciliation; no state
  transition).** ECOS row amended in place at the DECOR-reconciliation
  write point (programme remains OPEN · ACTIVE-TRANCHE): DECOR-ECOS.9
  reconciled per fugue-governance/decor-model.md §8 at the ECOS-F:3:1
  acceptance write point — every active element evaluated and
  dispositioned with evidence citations (Rulings 1 · Design 14 ·
  Extensions 4 · Routed Items 6 · Constraints 7 · Opportunities 3 ·
  Risks 5 — 40 rows): §8 RECORDED 16 · PARTIAL 6 · DEFERRED 6 ·
  REJECTED 0 · SUPERSEDED 0; §9 Constraints CONFIRMED 7, Risks
  ACCEPTED-carried 5; unresolved/silent lapses NONE; contradiction
  sweep NONE. Key dispositions: IC-1 PARTIAL (BASELINED, not discharged —
  acceptance D-4); IC-2/IC-3/IC-4 DEFERRED pending derivation review
  (OBS-2/OBS-4 inputs recorded); IC-5 RECORDED compliant + binding;
  CA-1 RECORDED closed in ECOS-F:2:5; all 7 constraints confirmed
  carried; all 5 risks accepted-carried (scale and cross-family
  partially mitigated by the accepted baseline); Dependency Mapping
  stream RECORDED delivered (D1–D12 accepted, D-3). DECOR anchor
  remains ACTIVE — lifecycle `Reconciled` state NOT entered
  (mid-tranche; scope open). Reconciliation recorded in the tranche
  DECOR record (`Tranche-3-…/DECOR.md` §DECOR Reconciliation —
  2026-11-19) and mirrored to `.fugue/state/ecos/tranche-decor.md`.
  Working state: `.fugue/state/ecos/` (active-tranche.md updated).

- **2026-11-19 (refresh 31 — ECOS-F:3:1 acceptance determination; no state
  transition).** ECOS row amended in place under the ECOS-F:3:1
  acceptance write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:3:1 (Register Audit & Derivation Baseline) ACCEPTED as
  COMPLETE and closed (D-1, acceptance determination recorded verbatim
  at `Tranche-3-…/ECOS-F-3-1-acceptance-determination.md`); audit
  baseline ACCEPTED as the authoritative record of the staged register
  surface (D-2 — register size/status, readiness classes, dependency
  structure, critical path, high-risk areas now established facts);
  dependency model + derivation sequence ACCEPTED as the tranche
  planning baseline (D-3 — future commissions may amend execution
  batching but shall not silently disregard recorded dependency
  relationships); IC-1 BASELINED, NOT discharged — transformed from
  Inherited Obligation into Measured Derivation Programme with
  complete disposition coverage for all 42 staged refs (D-4);
  governance determination recorded (D-5 — no unauthorised
  derivation/contract amendment/implementation); IC-5 compliance
  recorded successful (D-6); tranche READY FOR DERIVATION ACTIVITY
  (D-7 — readiness ≠ commencement authority); ECOS-F:3:2 (F-A
  Knowledge Cohort Derivation) RECOGNISED as next logical cohort,
  NOT commissioned (D-8). AC1..AC30 SATISFIED; SC1..SC5 SATISFIED.
  Working state: `.fugue/state/ecos/` (active-tranche.md,
  tranche-map.md updated).

- **2026-11-19 (refresh 30 — ECOS-F:3:1 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:3:1 write point
  (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:3:1 (Register Audit
  & Derivation Baseline) commissioned (verbatim record) and EXECUTED
  same day as a read-only audit of the lattice repository — no
  derivation, no contract amendment (envelope exception not exercised:
  none required), no lattice mutation (regen gate PASS empty diff,
  build PASS, vet PASS, `go test ./...` PASS). Headline: register
  revision 1 carries 43 classes across 7 family files — FA-ASSERTION
  field-level implemented (generation active) and CCR-STAGE-1..42
  class-level staged in exact 1:1 correspondence (crosswalk-
  corroborated). Readiness: 34 Ready For Derivation; 7 Requires
  Clarification (family F-F CCR-STAGE-33..39 — derivation sources cite
  architecture records IA-07/IA-08/IA-09 rather than named ratified
  responsibility tables, register rule D2-1; blocker + destination
  recorded); 1 Already Satisfied no-derivation-owed (FABRIC-FF-A /
  CCR-STAGE-40 — no stored record class; explicit determination
  required for IC-1 discharge); 0 blocked; 0 superseded. Twelve
  evidence-cited dependencies mapped (no cycles; critical path
  CCR-STAGE-1/-6/-15/-41); 8-cohort derivation order; PROPOSED
  (non-authoritative) six-unit catalogue ECOS-F:3:2..ECOS-F:3:7
  covering 42/42 staging refs; IC-1 transformed into a measurable plan
  (34 derivations + 7 clarifications→derivations + 1 explicit
  no-derivation determination). Deliverables D-1..D-8 recorded under
  `Tranche-3-Register-Completion-Knowledge-Model-Derivation/` incl. 3
  IC-5 results artefacts (register-inventory.yaml, verification.yaml,
  audit-manifest.yaml); execution record accounts ECOS-F:3:1-AC1..AC30
  all MET. Observations routed: FA-ASSERTION residual CAND deferrals
  (outside IC-1); FF-/FABRIC prefix label collision (→ IC-2);
  determination-level pinning (→ record at derivation time); IC-2/IC-3
  review items not yet triggerable (no naming / C-R7 / OC-5
  observations surfaced at audit). ECOS-F:3:1 submitted for authority
  disposition determination; ECOS-F:3:2 commissioning requires a
  separate authority act. Working state:
  `.fugue/state/ecos/` (active-tranche.md, tranche-map.md updated).

- **2026-11-19 (refresh 29 — ECOS-F:3 tranche opening; state transition
  OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE).** ECOS row moved from
  OPEN · INTER-TRANCHE back to OPEN · ACTIVE-TRANCHE. Tranche
  **ECOS-F:3 — Register Completion & Knowledge Model Derivation**
  OPENED under `fugue-tranche-open` v1.9 (DECOR anchor **DECOR-ECOS.9**,
  assigned per repository convention) following the ECOS-F:2 closure
  chain (closure determination + M-01 ACHIEVED + reconciliation 8/8)
  and the ECOS-F Post-Closure Strategic Assessment. Both authority acts
  received in one grant and recorded verbatim: the **ECOS-F:3 Tranche
  Opening Determination** (Status OPEN; mandate — convert CCR-STAGE-1..42
  from class-level placeholders into field-level derivations; discharge
  IC-1; boundary — Knowledge Platform only, no Knowledge Corpus) and the
  **ECOS-F:3 Charter** (classification Contract-Capable · Model-Defining
  · Non-Implementation; Exit Condition IC-1 Closed / CCR-STAGE-1..42
  Derived / Knowledge Model Complete) at
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-3-Register-Completion-Knowledge-Model-Derivation/`
  (opening determination + charter + session-log.md + DECOR.md +
  TRANCHE_OPEN_SUMMARY.md; results dir under IC-5 discipline). Charter
  provenance **TIER-3** — charter-of-record `ECOS-F-3-charter.md`
  recorded verbatim in the act, no planning-deferral gap. Preconditions
  **8/8 MET** (A1 none required, A2 verbatim, A3 none required).
  Rulings: none recorded at activation — none invented. Inheritance:
  IC-1..IC-5 accepted for review and routing (IC-1 discharge target;
  IC-5 BINDING; CA-1 not inherited — closed by ECOS-F:2:5); standing
  pauses carried unlifted incl. SD-1. ECOS-F:3:1 (Register Audit &
  Derivation Baseline) defined, NOT commissioned — separate authority
  required. Transition confidence 50 (MEDIUM). Working state:
  `.fugue/state/ecos/` (active-tranche.md, tranche-decor.md,
  tranche-open-report.md, tranche-map.md updated).

- **2026-11-19 (refresh 28 — ECOS-F:2:M-01 milestone acceptance +
  ECOS-F:2 tranche closure + lifecycle transition; state transition
  OPEN · ACTIVE-TRANCHE → OPEN · INTER-TRANCHE).** ECOS row moved from
  OPEN · ACTIVE-TRANCHE to OPEN · INTER-TRANCHE. Both authority acts
  received and recorded verbatim: milestone ECOS-F:2:M-01 (Persistence
  Portability Milestone) ACCEPTED as ACHIEVED (D-1/D-2 — Persistence
  Portability ACHIEVED, Provider Validation ACHIEVED, Cross-Provider
  Equivalence CERTIFIED, Restart Behaviour CERTIFIED; complete
  milestone chain executed, no element inferred); ECOS-F:2 determined
  **CLOSED — SUCCESSFUL** (closure D-1; D-3 Status CLOSED / Outcome
  SUCCESSFUL / M-01 ACHIEVED). D-6 post-closure strategic assessment
  produced at programme level (`ECOS-F/ECOS-F-post-closure-strategic-`
  `assessment.md` — topics A..D; recommendations only, opens nothing;
  Knowledge Platform vs Knowledge Corpus distinguished). Lifecycle
  transition ACTIVE → PRIOR executed per closure D-2 following the
  ECOS-F:1 TA-10 precedent: final dated block appended to
  active-tranche.md; working state preserved verbatim at
  `…/ECOS-F/state/tranche-2/` (active-tranche.md, tranche-decor.md,
  tranche-open-report.md); ECOS-F:1's prior-tranche reference preserved
  losslessly at `ECOS-F/state/prior-tranche-ECOS-F-1-superseded.md`;
  prior-tranche.md replaced with the ECOS-F:2 closure reference;
  active-tranche.md, tranche-decor.md and tranche-open-report.md
  retired from `.fugue/state/ecos/` after preservation; tranche-map
  updated (header status, ECOS-F:2 sub-entry closure update, confidence
  bullet → CLOSED KNOWN). Programme posture: AWAITING AUTHORITY
  DIRECTION — no active tranche; ECOS-F:3+ NOT OPENED; ECOS-G…I NOT
  OPENED. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/`
  (ECOS-F-2-M-01-persistence-portability-milestone-acceptance.md,
  ECOS-F-2-tranche-closure-determination.md);
  `…/ECOS-F/ECOS-F-post-closure-strategic-assessment.md`.
- **2026-11-19 (refresh 27 — ECOS-F:2 reconciliation review commission
  + execution; no state transition).** ECOS row amended in place under
  the reconciliation write point (programme remains OPEN ·
  ACTIVE-TRANCHE): reconciliation review commissioned (verbatim record)
  and EXECUTED as a governance review — machine-measured corroboration
  re-run at reconciliation (regeneration gate PASS empty diff, Register
  revision 1, certify CERTIFICATION PASS 11/11, build/vet PASS, test
  suite exit 0 with postgres skipping per SD-1); reconciliation report
  produced (declared-work inventory 8 of 8 RECORDED — 0 UNRECORDED,
  0 UNDECLARED; objective achieved; inheritance correct; closure
  readiness evidenced SC-1..SC-9 9/9; capability boundaries respected,
  no synthetic completion; confidence 40 HIGH); milestone ECOS-F:2:M-01
  acceptance RECOMMENDED (O-5) and tranche closure DETERMINATION
  RECOMMENDED once M-01 accepted (O-6) — both remain authority acts;
  no successor opened. No implementation activity performed. No
  transition; no other rows touched. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/`
  (ECOS-F-2-reconciliation-review-commission.md,
  ECOS-F-2-reconciliation-report.md).
- **2026-11-19 (refresh 26 — ECOS-F:2:6 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:6
  disposition write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:6 ACCEPTED as COMPLETE and closed (D-1); inheritance
  disposition register ACCEPTED (D-2 — every inherited obligation has
  Status/Destination/Rationale, nothing silently lapses); closure
  readiness ACCEPTED (D-3) — ECOS-F:2 READY FOR RECONCILIATION REVIEW;
  record integrity ACCEPTED (D-4); governance completeness recorded
  (D-5 — implementation/disposition/inheritance/record coverage
  established); scope boundary reminder (D-6 — IA-1..IA-10 +
  filesystem/sqlite/postgres implemented and certified, OP-1..OP-16
  remain recorded as absent/deferred and shall not be represented as
  implemented capability); reconciliation review may commence (D-7 —
  readiness determination, not commencement authority). Work-unit
  sequence ECOS-F:2:1..2:6 fully executed and dispositioned; next steps
  are the reconciliation review then closure authority. No
  implementation activity performed. No transition; no other rows
  touched. Act record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-6-inheritance-disposition-records-closure-readiness-disposition.md`.
- **2026-11-19 (refresh 25 — ECOS-F:2:6 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:6
  commission/execution write point (R-2; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:6 (Inheritance Disposition & Records
  Closure-Readiness) commissioned (verbatim record) and EXECUTED as a
  governance activity — IC-1..IC-4 explicitly routed onward per charter
  §9 with recorded destinations (nothing silently lapses); IC-5 verified
  compliant across the tranche; CA-1 confirmed CLOSED; deliverables
  D-1..D-8 produced (inheritance disposition register, open items
  register, closure readiness assessment — charter SC-1..SC-9 9/9
  SATISFIED, verdict CLOSURE-READY; record integrity assessment — 0
  unrecorded, 0 undeclared; successor preparation review — no selection,
  no opening; closure recommendation; reconciliation package; inventory
  artefact). Verification: regeneration gate PASS (empty diff),
  build/vet PASS, cmd/certify CERTIFICATION PASS. Zero contract changes
  (E2-R3); zero provider modifications (E2-R4); no successor tranche
  opened (AC24). Execution record 25/25 AC MET. ECOS-F:2:6 NOT closed —
  awaits authority disposition; remaining steps are authority acts only
  (2:6 disposition → reconciliation review → milestone ECOS-F:2:M-01
  acceptance → closure determination). No implementation activity
  performed. No transition; no other rows touched. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/`
  (commission, execution record, D-1..D-7, results/).
- **2026-11-19 (refresh 24 — ECOS-F:2:5 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:5
  disposition write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:5 ACCEPTED as COMPLETE and closed (D-1); CA-1 CLOSED (D-2 —
  Demonstrated·Measured·Certified; final inherited capability inference
  from ECOS-F:1 removed); restart validation ACCEPTED (D-3);
  cross-provider restart equivalence CERTIFIED (D-4); architecture
  CERTIFIED·CHARACTERISED·BOUNDED·RESTART-VALIDATED (D-6);
  E2-R1..R4 COMPLIANT; IC-1..IC-4 unchanged (D-11); IC-5 compliant
  (D-12); ECOS-F:2:6 READY FOR COMMISSIONING (D-14 — readiness ≠
  commission; separate commission required). No implementation activity
  performed under this act. No transition; no other rows touched. Act
  record:
  `.fugue/history/ECOS-ecosystem-expansion/ECOS-F/Tranche-2-Persistence-Portability-Provider-Validation/ECOS-F-2-5-ca-1-restart-re-read-validation-disposition.md`.
- **2026-11-19 (refresh 23 — ECOS-F:2:5 commission + execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:5
  commission/execution write point (R-2; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:5 (CA-1 Restart / Re-Read Validation)
  commissioned (verbatim record) and EXECUTED — restart validation
  instrument delivered as new certification code only (`internal/restart`
  two-phase persist/verify model with manifest handoff +
  `cmd/restartcheck` CLI, one process per phase — Terminate Process
  honoured as execution fact, AC25; zero provider modifications, AC14/
  E2-R4; zero contract changes, E2-R3). Certifying runs per provider as
  separate OS processes: after-restart positive re-read complete (exists,
  byte-identical, SHA-256 agreement, contract validity all true);
  negative re-attempts 10/10 ET-1 for the generated index rule
  identities; absent probe ET-2 never success-shaped; duplicate probe
  ET-1 — PASS ×3 (filesystem, sqlite, postgres); cross-provider restart
  equivalence 3/3 pairs AGREE (D-5,
  `ECOS-F-2-5-cross-provider-restart-equivalence.yaml`). Build/vet/test
  PASS (postgres suite live per SD-1, server stopped after evidence
  capture); regeneration gate PASS; `cmd/certify` PASS.
  Deliverables: restart-validation-specification.md (D-1),
  ca-1-closure-recommendation.md (D-6 — closure requested at
  disposition). Execution record 26/26 AC MET
  (`ECOS-F-2-5-ca-1-restart-re-read-validation-execution-record.md`).
  ECOS-F:2:5 NOT closed — awaits authority disposition; ECOS-F:2:6
  (Inheritance Disposition & Records Closure-Readiness) NOT commissioned
  (E2-R2). No transition; no other rows touched. Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/` (commission
  record, execution record, results/, session-log.md).
- **2026-11-19 (refresh 22 — ECOS-F:2:4 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:4
  disposition write point (programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:4 (Cross-Provider Certification & Equivalence Report)
  ACCEPTED as COMPLETE and closed (D-1); tranche-wide cross-provider
  certification outcome accepted — certified provider set filesystem,
  sqlite, postgres (D-2); equivalence for all three pairs certified for
  the generated fixture corpus (D-3 — cross-provider equivalence is no
  longer an assertion, it is certified evidence); persistence
  architecture progressed from Architectural Claim to Certified
  Multi-Provider Capability for the implemented provider set (D-4 —
  limited to implemented providers, implemented interface actions,
  certified corpus; no implication for unimplemented capabilities);
  capability inventory accepted as the authoritative statement of
  implemented persistence capabilities (D-5, IA-1..IA-10); outstanding
  capability register accepted as the authoritative statement of
  absent/deferred/out-of-scope capabilities (D-6, OP-1..OP-16
  explicitly bounded and non-implied); architecture recorded CERTIFIED
  · CHARACTERISED · BOUNDED (D-7); E2-R1..E2-R4 confirmed compliant
  (D-8..D-11); IC-1..IC-4 unchanged (D-12); IC-5 compliance recorded
  successful (D-13); ECOS-F:2:5 (CA-1 Restart / Re-Read Validation)
  determined READY FOR COMMISSIONING (D-14 — readiness ≠ commission;
  separate commission required). No implementation activity performed
  under this act. Disposition record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-4-cross-provider-certification-equivalence-report-disposition.md`.
- **2026-11-19 (refresh 21 — ECOS-F:2:4 commission + execution; no state
  transition).** ECOS row amended in place under the ECOS-F:2:4 write
  point (programme remains OPEN · ACTIVE-TRANCHE): ECOS-F:2:4 (Cross-
  Provider Certification & Equivalence Report) commissioned (verbatim
  record) and EXECUTED as a certification and evidence exercise — fresh
  full-corpus conformance runs for all three certified providers 11/11
  PASS; pairwise equivalence machine-measured across all three pairs
  (filesystem ↔ sqlite via `ECOS-F-2-4-equivalence-filesystem-sqlite.yaml`;
  filesystem ↔ postgres and sqlite ↔ postgres via
  `ECOS-F-2-4-equivalence-cross-report.yaml`) — agree: true corpus-wide
  (verdict, error class, rule identity), 0 divergences, byte-identity
  holding for the persisted positive record on every provider; E2-R1
  COMPLIANT at tranche scope; `cmd/certify` PASS (regeneration gate +
  ECOS-F:1 framework intact; taxonomy probe filesystem-mechanism-specific
  by design, per-provider corpus agreement via the conformance harness);
  consolidated reports D-1/D-2 captured as derived evidence with
  derived_from pointers to the machine artefacts (IC-5 discipline);
  docs D-3 persistence-capability-inventory.md (IA-1..IA-10), D-4
  persistence-architecture-assessment.md, D-5 outstanding-persistence-
  capabilities.md (OP-1..OP-16, commission classifications verbatim),
  D-6 `docs/providers/ECOS-F-2-5-HANDOFF.md` (CA-1 restart/re-read
  handoff); build/vet/test PASS (postgres suite live against a real
  server started per SD-1 and stopped after evidence capture); zero
  contract artefact changes (E2-R3); zero provider/framework code changes
  (AC19, E2-R4). Execution record 20/20 AC MET
  (`ECOS-F-2-4-cross-provider-certification-equivalence-report-execution-
  record.md`). ECOS-F:2:4 NOT closed — awaits authority disposition;
  ECOS-F:2:5 (CA-1) READY but NOT commissioned (E2-R2). Act records:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/` (commission
  record, execution record, results/, session-log.md).
- **2026-11-19 (refresh 20 — ECOS-F:2:3 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:3
  disposition act (R-2 write point; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:3 (PostgreSQL Persistence Provider)
  ACCEPTED as COMPLETE and closed (D-1); PostgreSQL provider accepted
  as a certified persistence provider for the scope validated by
  ECOS-F:2 (D-2); second portability proof recorded as achieved —
  Filesystem ↔ PostgreSQL AND SQLite ↔ PostgreSQL equivalence
  demonstrated (D-3); persistence strategy progressed from
  Architectural Claim to Demonstrated Multi-Provider Capability (D-4),
  full tranche portability remaining subject to ECOS-F:2:4; E2-R1..
  E2-R4 confirmed compliant on execution evidence (D-5..D-8); testing
  posture accepted sufficient with no omitted strata (D-9); PostgreSQL
  test environment shut down per D-10 (execution infrastructure, not
  authoritative programme state); D-11 standing regression and
  certification directive established — the PostgreSQL server shall be
  started and made available whenever PostgreSQL-backed verification is
  required; IC-1..IC-4 unchanged (D-12); IC-5 compliance recorded
  successful (D-13); ECOS-F:2:4 (Cross-Provider Certification &
  Equivalence Report) determined READY FOR COMMISSIONING (D-14) —
  readiness is not commencement authority; a separate commission
  remains required. Complete certified provider set established
  (filesystem, sqlite, postgres). Disposition record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-3-postgresql-persistence-provider-disposition.md`.
- **2026-11-19 (refresh 19 — ECOS-F:2:3 execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:3 execution
  write point (R-2; programme remains OPEN · ACTIVE-TRANCHE):
  ECOS-F:2:3 (PostgreSQL Persistence Provider) EXECUTED following
  separate commission (incl. Technical Environment Note — provider-
  owned, reproducible, disposable, non-authoritative test databases);
  implementation `internal/store/postgres` (pgx v5.13.0, schema v1
  BYTEA, no wall-clock columns) plus provider-owned certification
  database lifecycle (Provision/ProvisionEphemeral/DropDatabase);
  execution record 30/30 AC MET (T-1..T-6 all implemented, 17 tests
  executed live against a real PostgreSQL 15 server); second
  portability proof — CROSS-PROVIDER EQUIVALENCE postgres vs
  filesystem,sqlite PASS corpus-wide (filesystem ↔ postgres AND
  sqlite ↔ postgres both agree: true in verdict, error class and rule
  identity per E2-R1); CrossProviderReport multi-baseline primitive and
  multi-baseline -against CLI extension delivered; IC-5 results
  artefacts captured (postgres conformance + cross-provider equivalence
  + certification reports); provider docs `docs/providers/postgres.md`
  and ECOS-F:2:4 handoff supplied. ECOS-F:2:3 awaiting authority
  disposition; ECOS-F:2:4 (Cross-Provider Certification & Equivalence
  Report) NOT commissioned — awaits separate authority (E2-R2).
  Evidence: `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-3-postgresql-persistence-provider-execution-record.md`;
  commission `…/ECOS-F-2-3-postgresql-persistence-provider-commission.md`.
- **2026-11-19 (refresh 18 — ECOS-F:2:2 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:2
  disposition act (R-2 write point; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:2 (SQLite Persistence Provider) ACCEPTED as
  COMPLETE and closed (D-1); SQLite provider accepted as a certified
  persistence provider for the scope validated by ECOS-F:2 (D-2); first
  portability proof recorded as achieved — Filesystem ↔ SQLite
  equivalence demonstrated (D-3, explicitly limited to that pair, not
  yet full tranche portability objectives); E2-R1..E2-R4 confirmed
  compliant on execution evidence (D-4..D-7); testing posture accepted
  as sufficient with no omitted strata (D-8); IC-1..IC-4 unchanged
  (D-9); IC-5 compliance recorded successful (D-10); ECOS-F:2:3
  (PostgreSQL Persistence Provider) determined READY FOR COMMISSIONING
  (D-11) — readiness is not commencement authority; a separate
  commission remains required. Disposition record:
  `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-2-sqlite-persistence-provider-disposition.md`.
- **2026-11-19 (refresh 17 — ECOS-F:2:2 execution; no state
  transition).** ECOS row amended in place at the ECOS-F:2:2
  commission/execution write point (R-2; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:2 (SQLite Persistence Provider) EXECUTED
  under separate commission incl. Addendum A (test strata T-1..T-6,
  AC21..AC28) — SQLite provider implemented
  (`internal/store/sqlite`, modernc.org/sqlite pure-Go, schema v1),
  full corpus 11/11 PASS through the conformance harness, first
  portability proof achieved: EQUIVALENCE filesystem vs sqlite PASS
  corpus-wide (agree: true — verdict, error class and rule identity
  per E2-R1), build/vet/test + regeneration gate PASS, IC-5 results
  artefacts captured (conformance, equivalence, certification),
  provider documentation (`docs/providers/sqlite.md`) and ECOS-F:2:3
  handoff package supplied; execution record 28/28 AC MET
  (`ECOS-F-2-2-sqlite-persistence-provider-execution-record.md`);
  E2-R3 honoured (zero contract changes), E2-R4 honoured (PostgreSQL
  not implemented, no stubs). ECOS-F:2:3 NOT commissioned — awaits
  separate authority direction (E2-R2). No transition; no other rows
  touched. Act records: `…/Tranche-2-Persistence-Portability-Provider-
  Validation/ECOS-F-2-2-sqlite-persistence-provider-commission.md`,
  `…-execution-record.md`, `session-log.md`.
- **2026-11-19 (refresh 16 — ECOS-F:2:1 disposition; no state
  transition).** ECOS row amended in place under the ECOS-F:2:1
  disposition act (R-2 write point; programme remains OPEN ·
  ACTIVE-TRANCHE): ECOS-F:2:1 (Provider Conformance Harness &
  Equivalence Specification) ACCEPTED as COMPLETE and closed;
  equivalence specification accepted as the tranche provider-
  certification baseline; filesystem provider accepted as certified
  tranche baseline (D-7); E2-R1..E2-R4 re-confirmed active rulings;
  IC-1..IC-4 unchanged; IC-5 compliance recorded successful; ECOS-F:2:2
  (SQLite) determined READY FOR COMMISSIONING (D-10) — readiness is
  not a commission; a separate commission remains required. Disposition
  record: `…/Tranche-2-Persistence-Portability-Provider-Validation/
  ECOS-F-2-1-provider-conformance-harness-equivalence-specification-
  disposition.md`.
- **2026-11-19 (refresh 15 — ECOS catch-up + ECOS-F:2:1 commission/execution
  write point; executes the refresh pending since refresh 14).** ECOS
  transitioned OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche
  **ECOS-F:2** (Persistence Portability & Provider Validation) opened under
  **TA-11** (Successor Tranche Opening Authority Determination, 2026-11-19;
  predecessor ECOS-F:1 closed-with-conditions · successful via TA-09/TA-09A/
  TA-10). Charter-of-record **ECOS-F-2-charter.md** assembled the same day
  under the ECOS-F:2:0 Planning & Charter Assembly Commission (work units
  ECOS-F:2:1..2:6 serial; milestone ECOS-F:2:M-01; rulings E2-R1..E2-R4
  proposed; inheritance §9; opening readiness READY FOR IMPLEMENTATION
  COMMISSIONING). Rulings E2-R1..E2-R4 **CONFIRMED** at the ECOS-F:2:1
  commission (2026-11-19). ECOS-F:2:1 (Provider Conformance Harness &
  Equivalence Specification) then **executed**: provider-neutral conformance
  harness (`internal/harness` — RunCorpus/Agree per E2-R1), equivalence
  specification (E2-R1 formalised), certification framework provider-
  parameterised (`certify.Config.ProviderOpen`), filesystem baseline certified
  through the harness (11/11 PASS — 1 accepted, 10 rejected, all ET-1 with
  correct rule identities), IC-5 results artefacts captured from first
  execution, SQLite handoff package supplied; build/vet/test + regeneration
  gate all PASS; zero contract changes (E2-R3). Execution record 20/20 AC
  MET (`ECOS-F-2-1-execution-record.md`). ECOS-F:2:2 (SQLite) NOT
  commissioned — awaits separate authority (E2-R2). Timing note (R-4
  remediation): the TA-11 open and ECOS-F:2:0 charter events predate this
  entry; refresh 14 flagged the stale row and deferred to an ECOS write
  point — this commission/execution act is that write point; the row is
  corrected here rather than self-healed. Act records: `…/Tranche-2-
  Persistence-Portability-Provider-Validation/` (TA-11 record, ECOS-F-2-0
  commission record, charter, opening readiness, ECOS-F-2-1 commission
  record, ECOS-F-2-1 execution record, session-log.md).
- **2026-11-19 (refresh 14 — FM-M6 programme open + close, single
  authority pass).** The **FM-M6** methodology programme (DECOR Model
  Conformance) was opened and closed on 2026-11-19 under one verbatim
  user authority grant (FM-M6-T1 Authority Record): a single tranche
  FM-M6-T1 executing a full implement-and-close pass — `fugue-tranche-open`
  v1.9 (five-section tranche DECORs per `fugue-governance/decor-model.md`
  §3/§9; decor-model now loaded per §1), `fugue-reconcile` v1.3
  (five-section conformance check), and the ECOS-F:2 DECOR five-lens §7
  mutation (Risks R-1..R-5 from charter §12; Opportunities OP-1/OP-2 —
  governance-shape change only; no ECOS-F:2 work unit commissioned;
  E2-R1..E2-R4 remain PROPOSED). Row written at this R-2 point;
  placed directly in CLOSED · RETIRED as open and close occurred within
  the same act. ECOS row unchanged by this refresh. Observation recorded
  under R-4: the ECOS row's last logged refresh (13) predates the
  ECOS-F:2 tranche open and charter events of 2026-11-19 — refresh
  pending an ECOS write point, not self-healed. Act records:
  `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-AUTHORITY-RECORD.md`,
  `FM-M6-T1-CLOSURE-01.md`.
- **2026-11-05 (refresh 13 — AD-ECOS-PROGRAMME-STATUS-01, programme status
  recorded; no transition).** ECOS status act **AD-ECOS-PROGRAMME-STATUS-01**
  (PROGRAMME STATUS AUTHORITY; Decision RECORDED) confirmed the official
  programme state **OPEN · INTER-TRANCHE** with no active tranche and no open
  execution authority — registry row unchanged in semantics (R-2: acts that
  record without transition are still logged). The act re-records: ECOS-CORE
  and ECOS-HELLO CLOSED · SUCCESSFUL; ADR-0101…ADR-0106 ACCEPTED FOR
  OPERATIONAL USE (the accepted ECOS platform baseline); the ECOS-HELLO
  fixture as protected canonical reference assets (future consumer-behaviour
  platform changes shall be evaluated against it); programme lessons learned;
  GAP-01…GAP-08 as intentional non-blocking carry-forwards (no grounds to
  reopen ECOS-CORE); external matters (XM8 Lockdown Refresh, HITL-3 Batch M
  Failures, M5S4A Timeouts, Repository-Wide Operational Debt) subject to
  separate authority action; standing constraints (XM8 Freeze Discipline,
  AD-ECOS-D-5-CS-01, DP-7, O-R10, Protected-Area Rules, ADR-RX-01) unchanged.
  Platform Construction concluded successfully; ECOS enters an intentional
  planning period — next decision concerns Platform Consumption. ECOS-E
  remains NOT OPENED; any successor tranche requires its own authority review
  and opening act. Act record:
  `.fugue/history/ECOS-ecosystem-expansion/AD-ECOS-PROGRAMME-STATUS-01.md`.
- **2026-11-05 (refresh 12 — ECOS-CORE tranche close + ECOS-HELLO close).**
  ECOS transitioned OPEN · ACTIVE-TRANCHE → **OPEN · INTER-TRANCHE**: tranche
  **ECOS-CORE** CLOSED under **AD-ECOS-CORE-CLOSE-01** (CLOSURE AUTHORITY —
  APPROVED; disposition SUCCESSFUL). Authority reviewed CORE-D1/D2/D6/D7,
  determined ADR-0101…ADR-0106 VALIDATED with all evidence requirements
  satisfied and the platform operationally ready, accepted all six ADRs for
  operational use (Compliance Register: VALIDATED → ACCEPTED FOR OPERATIONAL
  USE), and closed the tranche. Follow-up items outside closure scope:
  XM8 Lockdown Refresh, HITL-3 Batch M Failures, M5S4A Timeouts,
  Repository-Wide Operational Debt. Procedural deviation recorded: closure
  executed directly on the authority act without standalone
  reconciliation/ratification records. Working state preserved at
  `ECOS-CORE/state/` and retired; `prior-tranche.md` now records ECOS-CORE.
  Same day, the **ECOS-HELLO** consumer-validation programme closed under
  **AD-ECOS-HELLO-CLOSE-01** (SUCCESSFUL): fixture `tests/ecos_hello/`
  designated Canonical Consumer Validation / Canonical Plugin Example /
  Canonical Scena Example / Canonical Replay Fixture and a protected
  regression asset; all 8 gaps NON-BLOCKING, routed to DX / ECOS-E /
  Platform follow-up. ECOS-E remains NOT OPENED. Row moved by the closure
  acts per R-2.

- **2026-11-04 (refresh 11 — ECOS-CORE tranche open).** ECOS transitioned
  OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche **ECOS-CORE**
  (Plugin Foundation Implementation, Programme Extension) opened under
  fugue-tranche-open v1.8 (DECOR-ECOS.5; 2026-11-04; TIER-3 charter
  provenance — opening record is the charter-of-record). Implements the
  ratified plugin-architecture corpus ADR-0101…ADR-0106 (AD-ADR-010X-
  RATIFICATION-01, 2026-10-27/28) into an operational, validated plugin
  substrate (CORE-D1…CORE-D7) under an evidence-gated per-ADR status model
  (CORE-R1…CORE-R7 binding at activation). Position fixed by verbatim A3
  topology amendment: "Replace: ECOS-D ↓ ECOS-E with: ECOS-D ↓ ECOS-CORE ↓
  ECOS-E" — ECOS-E remains NOT OPENED (first consumer). Predecessor ECOS-D
  CLOSED 2026-10-22 verified; standing pauses carried unlifted (ADR-RX-01,
  XM8 discipline census 78F, certified-surface authority requirement, DP-7,
  O-R10). Transition confidence 60 (MEDIUM). Row moved by the opening act
  itself per R-2. Open report: `.fugue/state/ecos/tranche-open-report.md`;
  opening records: `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/`.

- **2026-11-04 (refresh 10 — ADR-GOV-CLARIFICATION-01).** Repository
  governance clarification (Programme State Domain Normalisation) executed:
  ECOS-owned working state relocated from the `.fugue/state/` root into the
  programme state domain `.fugue/state/ecos/` (programme-open-report.md,
  prior-tranche.md, tranche-map.md, programme-inputs.md, ecos-readiness/).
  No lifecycle, authority or tranche semantics changed; no programme state
  transition occurred (ECOS remains OPEN · INTER-TRANCHE). ECOS row and
  adjacent-domains section updated; live references in
  `.fugue/project-roadmap.md` and
  `docs/design/resolution/ecos-resolution-alignment-guide.md` updated;
  Programme State Domain Rule recorded in `.fugue/FUGUE_ARCHITECTURE_V1.md`
  §3.1. Clarification record:
  `.fugue/history/governance/ADR-GOV-CLARIFICATION-01-programme-state-domain-normalisation.md`.
  Historical records and retired domains (`adr-skills/`, `fm-m5/`,
  `fm-29-validation/`, `adr-gov/`) left as-written; legacy locators resolve
  via the mapping table in the clarification record.

- **2026-11-04 (refresh 9 — ADR-SKILLS-CLOSE-01).** ADR-SKILLS transitioned
  OPEN · INTER-TRANCHE → **CLOSED · RETIRED**: programme closed under
  ADR-SKILLS-CLOSE-01 (Programme Authority, 2026-11-04; Closure Basis:
  AS-T1-CLOSE-01 · AS-T2-CLOSE-01 · AS-T2-RC1), determination **COMPLETE**.
  Tranche history: AS-T1 CLOSED (AS-T1-CLOSE-01); AS-T2 CLOSED (AS-T2-CLOSE-01).
  Programme-close execution verified no blockers (PC-1 by documented
  substitution: AS-T2-RC1 accepted as the determination basis; PC-2 the closure
  act itself; PC-3 no active tranche; PC-4 Operational Transfer), froze
  programme state (`.fugue/history/governance/ADR-SKILLS/programme-state/`,
  13 artefacts + programme summary), promoted the closure record
  (`…/programme-history/programme-closure-record.md`), retired the working
  domain in place (`.fugue/state/adr-skills/programme-retired.md`) and generated
  the programme-local close report (`.fugue/state/adr-skills/programme-close-report.md`;
  the root close-report paths remain HITL-3's held-in-place retirement records).
  Capability disposition: Operational Transfer — the eight `adr-*` skills,
  candidate surface and validation evidence archive remain operational repository
  assets. Debt: NONE. Verified unchanged: ADR-GOV (OPEN · DORMANT), FM-M5,
  `docs/adr/` (highest ADR-0106), ECOS, registry semantics. No successor
  programme; next authorised direction: Return to ECOS. Row moved by the closure
  act itself per R-2.

- **2026-11-04 (refresh 8 — AS-T2-CLOSE-01).** ADR-SKILLS transitioned
  OPEN · ACTIVE-TRANCHE → **OPEN · INTER-TRANCHE**: tranche AS-T2 (ADR Capability
  Suite Implementation) CLOSED 2026-11-04 under AS-T2-CLOSE-01, approved by the
  Programme Authority following AS-T2-RC1 (reconciliation: D1–D7 all COMPLETE,
  8/8 capabilities implemented, SC-01…SC-07 validation PASS, boundaries held,
  pipeline readiness YES; DETERMINATION = CLOSE AS-T2, accepted). Closure actions
  CA-1…CA-6 executed: state marker CLOSED; validation evidence archive created
  (`.fugue/history/governance/ADR-SKILLS/AS-T2/validation/` — CAND-0107/CAND-0108
  moved from `.fugue/work/adr-candidates/`, classified validation evidence, not
  pending disposition, not eligible for promotion without separate authority
  action); candidate area reset to README-only with next candidate number 0109;
  `docs/adr/` unchanged (highest ADR-0106); ADR-GOV unchanged at OPEN · DORMANT;
  FM-M5 consumed not modified; FM-M6 remains a future concern. No successor
  tranche opened; any future ADR-SKILLS activity requires a separate authority
  act. Next authorised direction: Return to ECOS. Row moved by the closure act
  itself per R-2. Closure record:
  `.fugue/history/governance/ADR-SKILLS/AS-T2/AS-T2-CLOSE-01-closure-record.md`.

- **2026-11-04 (refresh 7 — AS-T2 tranche open).** ADR-SKILLS transitioned
  OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche AS-T2 (ADR Capability
  Suite Implementation) opened under the authorised AS-T2 Opening Commission
  (programme authority, 2026-11-04; DECOR-ADR-SKILLS.T2) — implements the ratified
  AS-T1 baseline (D1–D5 as amended): repository bootstrap, eight project-local
  skills, candidate model, validation execution. Advisory-only/authority-external
  (AC-06); ADR-GOV verified unchanged at OPEN · DORMANT during opening (T2-R2);
  FM-M5 consumed not modified (T2-R3); FM-M6 remains a future concern (T2-R4);
  ECOS not reopened (T2-R5). Row moved by the opening act itself per R-2.
  Open report: `.fugue/state/adr-skills/tranche-open-report.md`; opening records:
  `.fugue/history/governance/ADR-SKILLS/AS-T2/`.
- **2026-11-04 (refresh 6 — AS-T1-CLOSE-01).** ADR-SKILLS transitioned
  OPEN · ACTIVE-TRANCHE → **OPEN · INTER-TRANCHE**: tranche AS-T1 (ADR Capability
  Suite Design & Specification) CLOSED 2026-11-04 under AS-T1-CLOSE-01, approved
  by the Programme Authority following AS-T1-RC1 reconciliation (all seven
  deliverables complete; 21 ratification items dispositioned — ED-1…ED-6,
  RV-1…RV-3, DA-1…DA-6, DN-1…DN-6 — zero rejections; AS-T2 readiness YES;
  D4 RATIFIED AS AMENDED — Model B, project-owned candidates, mandatory
  provenance; DN-6 ECOS mapping informational only). FM-M6 (Project Scope
  Formalisation) recorded as a future concern:
  `.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`. ADR-GOV
  verified unchanged at OPEN · DORMANT during closure. Row moved by the closure
  act itself per R-2. Closure record:
  `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md`.
- **2026-11-04 (refresh 5 — AS-T1 tranche open).** ADR-SKILLS transitioned
  OPEN · INTER-TRANCHE → **OPEN · ACTIVE-TRANCHE**: tranche AS-T1 (ADR Capability
  Suite Design & Specification) opened under the authorised AS-T1 Opening
  Commission (programme authority, 2026-11-04; DECOR-ADR-SKILLS.T1). Design-only
  tranche — no implementation, no ADRs created, no AS-T2 opened. ADR-GOV verified
  unchanged at OPEN · DORMANT during opening (R1). Row moved by the opening act
  itself per R-2. Open report: `.fugue/state/adr-skills/tranche-open-report.md`;
  opening records: `.fugue/history/governance/ADR-SKILLS/AS-T1/`.
- **2026-11-03 (refresh 1, authority-directed).** ECOS corrected from "NOT
  OPENED" to **OPEN · INTER-TRANCHE**. The seed row had been mis-derived
  from the readiness decision record alone (R-4 applies: the state domain
  wins). Verified fresh: ECOS programme-open executed 2026-10-15
  (`.fugue/state/programme-open-report.md`); tranches ECOS-A…ECOS-D CLOSED,
  ECOS-E…I NOT OPENED (`.fugue/state/tranche-map.md`); no active-tranche
  marker at root; inter-tranche reference `.fugue/state/prior-tranche.md`
  (ECOS-D, closed 2026-10-22 under AD-ECOS-D-CLOSE-REVIEW-01). Root-level
  working state reclassified as ECOS's live programme state (see adjacent
  domains note). Correction addendum: APPLICATION-02 assessment §8.
- **2026-11-04 (refresh 4 — ADR-SKILLS programme open).** ADR-SKILLS (ADR
  Capability Suite Design and Implementation) opened as a **standalone**
  Capability Creation Programme under the authorised ADR-SKILLS-01 commission
  plus the authority's Reading-1 directive: the commission header
  `Programme: ADR-GOV` is lineage/authority provenance, not ownership; ADR-SKILLS
  is not a sub-programme or tranche of ADR-GOV. ADR-GOV remains OPEN · DORMANT
  (no PROGRAMME-RESTART-01 issued; no ADR-GOV-T5 opened); FM-M5 capability
  consumed as dependency. State domain `.fugue/state/adr-skills/`; history
  `.fugue/history/governance/ADR-SKILLS/`. Row written by the open itself per
  R-2. Programme count updated 5 → 6.
- **2026-11-03 (refresh 3 — FM-M5-PROGRAMME-CLOSE-01).** FM-M5 transitioned
  OPEN · INTER-TRANCHE → **CLOSED · RETIRED** by the Programme Closure Act
  FM-M5-PROGRAMME-CLOSE-01 (determination COMPLETE; completion authority
  Tech Lead, 2026-11-03). D-1 consistent: a completion-determined programme
  retires, it does not become dormant. Closure record:
  `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`;
  frozen operational state:
  `.fugue/history/governance/FM-M5/programme-state/`; retired working domain
  held in place at `.fugue/state/fm-m5/`. The adopted dormancy capability and
  the registry capability remain ADOPTED · APPLIED · VALIDATED BY CONSUMPTION
  and are unaffected by FM-M5's closure. Row written by the closure act
  itself per R-2.
- **2026-11-03 (refresh 2 — ADR-GOV-DORMANCY-01).** ADR-GOV transitioned
  OPEN · INTER-TRANCHE → **OPEN · DORMANT** by the dormancy authority act
  ADR-GOV-DORMANCY-01 (C1–C4 and D-1 verified with locators before the
  transition). Live marker: `.fugue/state/adr-gov/programme-dormancy.md`;
  promoted copy: `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md`.
  All ADR-GOV populations preserved unchanged by reference. Row written by
  the dormancy act itself per R-2.