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

_None. No programme currently has an active tranche._

---

## OPEN · INTER-TRANCHE

| Programme | Last tranche | Closed | Closure authority (act + locator) | Next-step reference | Dormancy status |
|---|---|---|---|---|---|
| **ECOS** (ECOS-ecosystem-expansion) | **ECOS-CORE** — Plugin Foundation Implementation (Programme Extension); implemented ADR-0101…ADR-0106 (ratified 2026-10-27/28) into an operational, validated plugin substrate (CORE-D1…CORE-D7); all six ADRs **ACCEPTED FOR OPERATIONAL USE** under AD-ECOS-CORE-CLOSE-01 | 2026-11-05 (AD-ECOS-CORE-CLOSE-01; disposition SUCCESSFUL) | AD-ECOS-CORE-CLOSE-01 (CLOSURE AUTHORITY — APPROVED; Programme Authority) — closure record `.fugue/history/ECOS-ecosystem-expansion/ECOS-CORE/closure-authority-record.md` + `closure-record.md`; preserved state `ECOS-CORE/state/`; results `tests/results/ECOS/ECOS-CORE/`; follow-up items outside closure scope: XM8 Lockdown Refresh, HITL-3 Batch M Failures, M5S4A Timeouts, Repository-Wide Operational Debt | Next topology position **ECOS-E** (Provider Expansion: Cognition & Memory) — NOT OPENED; requires its own opening authority act; draft charter `ECOS-D/SUCCESSOR_TRANCHE_CHARTER.md` (DRAFT/NOT APPROVED); successor inputs `ECOS-CORE/SUCCESSOR_INPUTS.md`; inter-tranche reference `.fugue/state/ecos/prior-tranche.md`; official inter-tranche position + planning period recorded under **AD-ECOS-PROGRAMME-STATUS-01** (2026-11-05; act record `.fugue/history/ECOS-ecosystem-expansion/AD-ECOS-PROGRAMME-STATUS-01.md`) — next programme decision concerns Platform Consumption, not Construction | Not dormant; no dormancy marker. ECOS programme state domain `.fugue/state/ecos/` (tranche-map.md, prior-tranche.md, programme-inputs.md, programme-open-report.md, ecos-readiness/) |

---

## OPEN · DORMANT

| Programme | Dormancy act + date | Last decision before dormancy | Authority (act + locator) | Restart-condition reference |
|---|---|---|---|---|
| **ADR-GOV** | ADR-GOV-DORMANCY-01 (2026-11-03) — PROGRAMME-DORMANCY-01; live marker: `.fugue/state/adr-gov/programme-dormancy.md` (promoted copy: `.fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md`) | T4-CLOSURE-01 ENACTED; DG-04 rendered in T4-D4 — ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE | ADR-GOV-DORMANCY-01 Programme Dormancy Authority Act (authorised; Tech Lead, 2026-11-03) — act record: `.fugue/history/governance/ADR-GOV/ADR-GOV-DORMANCY-01.md` | R1 materially new programme-governance evidence vs the T4-D4 evidence position, or R2 authority-directed reopening — see live marker "Restart conditions"; one read there answers reason, last decision, governance position, unresolved populations and restart conditions |

---

## CLOSED · RETIRED

| Programme | Closure decision | Authority (act + locator) | Notes |
|---|---|---|---|
| **HITL-3** | PROGRAMME CLOSED · SUCCESSOR AUTHORISED: ECOS — retired 2026-10-14; completion authority AUTHORISED_COMPLETE_WITH_ROUTED_DEBT | Tech Lead programme-close directive 2026-10-14 — working report: `.fugue/state/programme-close-report.md`; authoritative closure record in the archive (`programme-history/programme-closure-record.md`) | Retired via the existing programme-close path; D-1 precedent — completion-determined programmes retire, they do not become dormant. **Successor ECOS opened 2026-10-15 (see OPEN · INTER-TRANCHE)** |
| **FM-M5** | FM-M5-PROGRAMME-CLOSE-01 (2026-11-03) — determination **COMPLETE**; capability (DORMANT / PROGRAMME-DORMANCY-01 / PROGRAMME-RESTART-01 / two transitions / D-1) and programme registry remain **ADOPTED · APPLIED · VALIDATED BY CONSUMPTION** and active for all consumers | FM-M5-PROGRAMME-CLOSE-01 Programme Closure Act (authorised; Tech Lead, 2026-11-03) — closure record: `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`; determination record: `.fugue/history/governance/FM-M5/FM-M5-EVIDENCE-REVIEW-01.md` | Retired via the programme-close path; D-1 consistent — completion-determined programmes retire, they do not become dormant. Single tranche M5-T1 CLOSED 2026-11-03 (M5-T1-CLOSURE-01). Frozen operational state: `.fugue/history/governance/FM-M5/programme-state/`; retired working domain held in place at `.fugue/state/fm-m5/`. Carry-forwards: CF-01 ADR-GOV (OPEN · DORMANT, ADR-GOV authority), CF-02 global skill promotion (separate authority decision), CF-03 future consumers (programme-specific authority acts) |
| **ADR-SKILLS** | ADR-SKILLS-CLOSE-01 (2026-11-04) — Programme Closure Record, Status: CLOSED; determination **COMPLETE** (PC-1 determination basis: AS-T2-RC1 reconciliation accepted by the Programme Authority; completion-model CC conditions evidenced, AC-1…AC-7 demonstrated by D7). Delivered: eight operational project-local ADR skills (8/8 implemented, 8/8 validated — SC-01…SC-07 PASS), candidate ADR model (`.fugue/work/adr-candidates/`, next number 0109), validation evidence archive (`.fugue/history/governance/ADR-SKILLS/AS-T2/validation/`). Capability disposition: Operational Transfer — Implemented · Validated · Operational · Available For Use; ownership passed to Repository Operational Use | ADR-SKILLS-CLOSE-01 Programme Closure Act (authorised; Programme Authority, 2026-11-04; Closure Basis: AS-T1-CLOSE-01 · AS-T2-CLOSE-01 · AS-T2-RC1) — closure record: `.fugue/history/governance/ADR-SKILLS/programme-history/programme-closure-record.md`; retirement marker: `.fugue/state/adr-skills/programme-retired.md`; close report: `.fugue/state/adr-skills/programme-close-report.md` | Retired via the programme-close path; frozen operational state: `.fugue/history/governance/ADR-SKILLS/programme-state/` (13 artefacts + programme summary); retired working domain held in place at `.fugue/state/adr-skills/`. No successor programme (Operational Transfer); next authorised direction: Return to ECOS. Future items recorded, not owned: FM-M6 project-scope concern (`.fugue/future/`); RC-F4 global `~/.agents/skills/` alignment (separate authority act) |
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

- Programmes tracked: 6 (ADR-GOV, FM-M5, ECOS, HITL-3, Strategic Review Programme, ADR-SKILLS)
- Seeded / verified against state domains: 2026-11-03 (FM-M5-APPLICATION-02)
- Refresh triggers: any act under R-2; any consumer-flagged contradiction (R-4)

## Refresh log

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