---
name: fugue-reconcile
description: Reconcile an active tranche approaching closure — verify declared work against recorded programme outputs, disposition every DECOR and work item, route deferred items to recorded destinations, and produce a reconciliation report as closure evidence. Read-only rehearsal supported. Never closes or ratifies a tranche, never commits, and never touches other tranches' records. Use when the user says "reconcile tranche", "reconcile Batch", "prepare close-out evidence", "reconciliation dry run", or asks to check a tranche's recorded outputs against its mandate.
---

# Fugue Reconcile

**Version: 1.5**

## Purpose

Fugue Reconcile prepares the evidence half of tranche closure.

Fugue Initialise teaches the repository.
Fugue Startup reconstructs current state.
Fugue Tranche Open changes state lawfully, under authority.
Fugue Reconcile **verifies** that an active tranche's declared work and its
recorded programme outputs tell the same story — before any closure decision
is taken.

Reconciliation means:

- Inventorying what the tranche **declared** it would do (DECOR, mandate,
  rulings, routed items, work units).
- Inventorying what the tranche **recorded** as done (session log, validation
  reports, test results, accepted rulings and contracts).
- Dispositioning every item against a five-state reconcile taxonomy, with
  evidence citations.
- Routing deferred and open items to recorded destinations so that nothing
  silently dies at the tranche boundary.
- Producing a reconciliation report in the tranche's programme records as
  closure evidence.

Reconciliation is a **governance operation**. It implements no product work,
closes nothing, and ratifies nothing.

Position in the chain:

```text
fugue-initialise → fugue-startup → fugue-tranche-open
    → (tranche work) → fugue-reconcile
    → closure / ratification (tech-lead authority — outside the suite)
```

---

# Fundamental Rules

1. If Fugue has not been initialised:

```text
STOP

Run:

/fugue-initialise
```

The following files must exist:

```text
.fugue/codebase-guide.md
.fugue/repository-map.md
.fugue/fugue-config.yaml
```

2. If startup state does not exist:

```text
STOP

Run:

/fugue-startup
```

`.fugue/state/startup-report.md` and `.fugue/state/tranche-map.md` must exist
and be recent. If they are stale relative to visible repository activity,
re-run `/fugue-startup` first.

> **Programme state domains (ADR-GOV-CLARIFICATION-01, 2026-11-04):** every governed programme owns a dedicated state domain `.fugue/state/<programme-id>/`. The `.fugue/state/` paths in this skill resolve within the owning programme's state domain (e.g. `.fugue/state/ecos/tranche-map.md` for ECOS).

3. **Requires an active tranche.** `.fugue/state/active-tranche.md` must
   exist with `Status: ACTIVE`. If no tranche is active, STOP — this skill
   does not open tranches (`fugue-tranche-open` does) and does not close
   them. If the marker shows a different tranche than the user names, surface
   the contradiction and ask.
   A live dormancy marker (`programme-dormancy.md`, `Status: DORMANT`) in
   the programme's state domain is a recognised, expected stop cause
   (FM-M5): the programme has no active tranche because it is dormant —
   report it as such, not as an anomaly. Behaviour is otherwise unchanged:
   this skill never reconciles, opens or closes a dormant programme, and
   generates no dormancy artefacts (DP-4 severed).
   Where `.fugue/programmes/INDEX.md` exists, it may be consulted for
   programme-discovery context (FM-M5-APPLICATION-02). The registry is
   derived discovery state, never authoritative: reconciliation evidence
   and dispositions remain anchored in programme state domains and
   programme records. Reconciliation never writes registry rows (row
   updates belong to the acts that change programme state); if a registry
   row contradicts observed state, report the discrepancy and propose a
   registry refresh — never silently self-heal, never treat the registry
   as evidence over observed state.

4. **Never close, certify, or ratify.** This skill never writes closure,
   certification, or ratification status lines and never records a closure
   ruling. Closure remains a separate tech-lead authority decision; the
   reconciliation report is evidence for it, never a substitute for it.

5. **Reconciliation lifts no pauses.** Standing pauses on implementation work
   are governance operations of authority, not of evidence. Reconcile reads
   and records; it never performs paused work and never treats a pause as
   lifted. Paused work appears in the report as `PAUSED`-evidenced items with
   their ruling citations.

6. **Never invent work or outputs.** Tranche identity, declared items,
   recorded outputs, rulings, and destinations are established only by
   explicit user statement or documentary evidence (`path + locator`). If
   absent: ask, or record `Unknown`.

7. **One tranche's records only.** This skill writes only inside the active
   tranche's own programme-record directory and its own working state. Other
   tranches' records are cited (`path + locator`), never modified, never
   duplicated.

8. **No git operations.** Staging, commits, and pushes are user-performed.
   This skill never runs them. Commit evidence may be *cited* as a supporting
   repository signal (Priority 7), never as primary evidence.

---

# Governance Core

This skill is bound by the shared Fugue governance core:

```text
~/.agents/skills/fugue-governance/SKILL.md
```

It defines the skill contract, evidence discipline and the evidence priority
ladder, the confidence framework (scale, levels, threshold behaviour,
decoupling rule), anti-hallucination rules, contradiction handling, uncertainty
handling, the record-class model, lifecycle rules, mutation discipline, and
precedence. This skill specialises them for closure-evidence reconciliation;
where this skill is silent, the core governs.

**Compatibility mode.** If the core cannot be read: warn the user, continue
under this skill's local rules, and cap every confidence score at 70 (the
HIGH band is unreachable) until the core is restored. Report the gap in the
end-of-run briefing.

---

# Rehearsal Mode

Rehearsal Mode executes the verification half of this skill against the live
repository **without any state change**. Use it when the user asks to
"dry run", "rehearse", or "preview reconciliation".

Scope:

- Phases 1–3 execute in full.
- No artefact is created, modified, or deleted — working state, programme
  records, and directories are untouched.
- Phases 4–7 are never entered; no report is written; the session log is
  never appended.
- Results are presented in chat as a disposition table: every declared item
  returns one of the five reconcile states with an artefact-path + locator
  citation.

**Mandatory no-write verification:** conclude every rehearsal by re-listing
`.fugue/state/` and the tranche's programme-record directory and confirming
in the briefing that no artefacts were created.

Rehearsal verdicts are valid evidence for a later real reconciliation, but
they never substitute for one: disposition decisions on unresolved items are
only ever captured in a real run.

---

# The Record-Class Model and Lifecycle Rules

Defined canonically in the Fugue Governance Core (Record-Class Model;
Lifecycle Rules) and applying here in full: four record classes — Working
State (`.fugue/state/`), Programme Records (`history root/`, `docs/`),
Ratified Records (protected post-closure), Archived Records (`archive/`,
always protected) — with core authority semantics. The reconciliation report
is a programme record of the **active** tranche and is mutable only while that
tranche remains open; it becomes protected on ratification.

---

# Workflow

Perform phases in order. Never skip a phase. (In Rehearsal Mode, only Phases
1–3 execute.)

---

# Phase 1 - Load Context and Confirm the Active Tranche

Read:

```text
~/.agents/skills/fugue-governance/SKILL.md   (governance core — binding)
.fugue/codebase-guide.md
.fugue/fugue-config.yaml
.fugue/state/startup-report.md
.fugue/state/tranche-map.md
.fugue/state/active-tranche.md        (must exist, Status: ACTIVE)
.fugue/state/tranche-decor.md         (if present)
history root/<BRANCH_NAME>/<TRANCHE_ID>/session-log.md
history root/<BRANCH_NAME>/<TRANCHE_ID>/DECOR.md
```

Establish:

- tranche identity, parent branch/megatranche, formal name
- mandate, scope, and non-goals (from DECOR / charter-of-record)
- governance rulings recorded at activation (R-IDs, binding)
- routed DECOR items inherited from predecessors, with dispositions
- entry-precondition dispositions and standing pauses carried forward
- exit expectations recorded in the DECOR (what closure will require)

If `.fugue/state/active-tranche.md` is missing or not `ACTIVE`: STOP.
If the tranche's `session-log.md` or `DECOR.md` are missing from programme
records: record `Unknown` for everything they would evidence, surface the
gap, and ask whether to proceed with a degraded-scope reconciliation.


### Reconciliation Readiness Check

Before reconciliation begins, confirm:

- all charter work units are discoverable
- all referenced work-unit records exist
- all referenced process reports exist
- required programme records exist
- required evidence artefacts exist
- all work units are in a terminal state
  (COMPLETE or previously reconciled)
- reconciliation-report.md does not already exist

Readiness verifies the tranche may be
reconciled.

Readiness does not perform reconciliation.

If readiness fails:

STOP

Produce a readiness summary identifying:

- missing records
- missing evidence
- incomplete work units
- contradictory state

Do not continue into disposition phases.

---

# Phase 2 - Inventory Declared Work

Build the **declared-work inventory** — everything the tranche said it would
do or decided. Sources, in evidence-priority order:

- `DECOR.md`: mandate, scope, non-goals, rulings, routed items with
  dispositions, exit expectations
- `session-log.md`: work-unit authorisations, mid-tranche rulings, adopted
  decision points, mandatory-pause statements
- `.fugue/state/active-tranche.md` and `.fugue/state/tranche-decor.md`
  (working-state mirrors; corroborating)
- charter-of-record, if the tranche was opened under TIER-3 provenance

Inventory rows include: work units and directives; governance rulings;
routed DECOR items; declared deliverables (reports, contracts, fixtures,
results); exit expectations. Every row cites `path + locator`. Never invent
rows; if the inventories disagree (e.g. working-state DECOR differs from the
promoted DECOR), surface a contradiction (Phase 3 rules) instead of merging
them silently.

---

## Phase 2A - Reconcile Work Units

For every work unit in the tranche:

Review:

- charter linkage
- DECOR linkage
- expected outputs
- delivered outputs
- validation evidence
- open decisions
- disposition records
- process report findings

Determine:

### Charter Alignment

Did the work unit satisfy the
charter obligation that justified
its creation?

### DECOR Alignment

Did the work unit satisfy the
DECOR item(s) motivating it?

### Evidence Sufficiency

Does recorded evidence support
the completion claim?

### Open Decision Review

Open decisions are not failures.

Determine whether each open decision is:

- still open
- resolved elsewhere
- deferred appropriately
- obsolete

Record findings for the reconciliation
report.

Do not change work-unit state during
this phase.

---

# Phase 3 - Inventory Recorded Outputs and Disposition

For every declared item, examine the tranche's **recorded outputs**:

- `session-log.md` entries carrying acceptance / closure status lines and
  tech-lead rulings
- validation and close-out reports under `docs/design/**` (status headers,
  Tech-Lead Acceptance sections)
- test results in `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/`
- accepted system contracts (`*-contract.md`) and ADR references
- fixture artefacts in `tests/fixtures/<purpose>/`

Commit evidence (branch, hashes) is a Priority-7 supporting indicator only:
it corroborates, never substitutes.

## Reconcile Disposition Taxonomy

Classify each declared item into **exactly one** state:

| State | Meaning | Resolution path |
|---|---|---|
| `RECORDED` | Declared work has complete recorded outputs, including an acceptance or closure ruling | None — cite evidence (`path + locator`) |
| `PARTIAL-RECORDED` | Some outputs recorded; a remainder is evidenced | Remainder queued to Phase 4 routing |
| `UNRECORDED` | Declared, but no recorded outputs found | Queued to Phase 5 — user dispositions (complete, route, or accept as risk) |
| `UNDECLARED` | Recorded outputs exist that no declared item covers | Queued to Phase 5 — scope-drift review (adopt / descope / escalate) |
| `DEFERRED` | Formally routed out by a recorded ruling | Phase 4 routing table, destination cited |

Rules:

- Never upgrade `UNRECORDED` or `PARTIAL-RECORDED` to `RECORDED` without
  documentary acceptance evidence. Absence of evidence is not acceptance
  (R-D5-1 semantics: no evidence ≠ zero).
- Every disposition cites `path + locator`. Uncited dispositions are invalid.
- `UNDECLARED` items are contradiction candidates (scope drift): surface them
  with the standard conflict record; never silently adopt or drop them.
- Paused items evidenced by standing rulings are recorded with their pause
  citations and are never treated as `UNRECORDED` failures of the tranche.
- Validation work declared without corresponding
  `tests/results/<BRANCH_NAME>/<TRANCHE_ID>/` artefacts is at best
  `PARTIAL-RECORDED`; note the missing results explicitly.

### Work-State Preservation and Retirement Gates (FM-M8)

Adopted 2026-12-15 per the methodology amendment **FM-M8 — Work-State and
Tranche Lifecycle Model** (ratified directive:
`.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`).
Gate consultation only: no reconciliation phase, disposition state or
closure rule is modified.

When reconciliation encounters project working artefacts, retained working
copies, or preservation obligations:

- Historical preservation follows the ten-stage Work-State Preservation
  Pattern of the ratified FM-M8 directive (inventory → classify → verify
  ownership → authorise destination → preserve byte-faithfully → verify
  digests → additive reference mappings → dependency assessment →
  retirement eligibility → retire only under applicable Authority).
- Working-copy retirement is authorised only by its applicable Authority
  instrument, and only after preservation is verified; absence of
  dependencies is not permission to delete.
- Historical records are never rewritten to repair references; reference
  corrections use additive mapping records.
- Cross-programme transfer requires the owning programme's authority;
  unresolved ownership is retained without mutation and returned for
  Authority determination.

### Production-Surface Conformance Gates (FM-M9)

When reconciling declared work against recorded programme outputs,
reconciliation consults the FM-M9 production-conformance classifications
when dispositioning capabilities: passing unit, integration, golden, dark
or mock tests does not independently establish production reachability.

- PC-1 (production conformant) is the default required classification for
  capabilities the tranche promised as delivered; PC-5 (authorised
  downstream dependency) requires an explicit Authority record with a
  successor owner and successor acceptance obligation.
- PC-2, PC-3, PC-4 and PC-6 findings are reported as production-conformance
  gaps with their evidence, ownership and required Authority disposition —
  never silently treated as completed production delivery.
- Reconciliation never recommends exposing restricted, test-only or
  security-governed functionality to satisfy a conformance gate.

Consultation only: this gate adds no phase, taxonomy or closure rule.

---

## Phase 3A - DECOR Intent Assessment

Reconciliation evaluates not only whether
work occurred, but whether the concerns
that motivated the work were addressed.

For every DECOR item:

Determine:

- motivating concern
- intended outcome
- linked work units
- linked evidence

Assess whether the original concern is:

- satisfied
- partially satisfied
- deferred
- superseded
- unresolved

Distinguish carefully between:

Work Performed

and

Concern Resolved

These are not assumed to be equivalent

---

## Phase 3B -  Capability Assessment Consumption

Capability assessment findings must be classified as:

1. Closure-Criterion Relevant
2. Authority Relevant
3. Successor Relevant
4. Observational

Only Closure-Criterion-Relevant findings may affect reconciliation outcomes.
Successor-Relevant findings become routing inputs.
Observational findings do not create scope.

---

# Phase 4 - Route Deferred and Open Items

Build the **routing table** (the successor-facing half of the report):

```text
| Remainder | Evidence (path + locator) | Destination | Basis |
```

Destinations must be established by recorded evidence or user statement, in
this order of preference:

1. A recorded routing decision (e.g. a predecessor or mid-tranche DECOR
   reconciliation table, a closure-report precondition section).
2. A recorded ruling naming the destination (e.g. "routed to a separate ADR
   stream — must not block the successor tranche").
3. A verbatim user statement during Phase 5.

Destination classes observed in repository practice: successor-tranche entry
precondition; separate ADR / architecture stream; tech-lead
retirement/consolidation ruling; future work stream.

Routing records **intent only**. This skill never creates successor-tranche
artefacts, charters, or records — successor consumption is
`fugue-tranche-open`'s Tier-1/Tier-2 charter work at the next opening.

Any deferred item with no evidence-backed destination is recorded with
destination `UNKNOWN` and queued to Phase 5.

---

# Phase 5 - Reconciliation Interview

Conduct only for queued items (`UNRECORDED`, `UNDECLARED`,
`UNKNOWN`-destination, `PARTIAL-RECORDED` remainders). Propose defaults derived
from evidence where possible; never fabricate.

Ask, capturing each decision **verbatim** as a disposition grant:

```text
For each UNRECORDED item: complete it within this tranche, route it
(destination?), or accept it as a recorded risk?

For each UNDECLARED output: adopt it into tranche scope, descope it, or
escalate it to the tech lead?

For each UNKNOWN destination: what is the recorded destination?
```

Each grant records: the item, the decision, who decided (authority), and when.
If the user declines or is unavailable, items remain **open** in the report
— never resolved silently, never defaulted to `RECORDED`.

Confirm the report location (default below) before Phase 6.

---

# Phase 6 - Generate the Reconciliation Report

Create, if the tranche is still `ACTIVE` and the file does not already exist:

```text
history root/<BRANCH_NAME>/<TRANCHE_ID>/reconciliation-report.md
```

If the file already exists: **STOP** — conflict. Never overwrite; surface and
ask.

Contents:

Contents:

- Header
- Reconciliation Readiness Summary
- Charter Assessment
- DECOR Intent Assessment
- Work Unit Reconciliation Summary
- Declared-work Inventory
- Disposition Table
- Routing Table
- UNDECLARED Findings
- Open Decisions
- Observable Risks
- Methodology Observations
- Confidence Assessment
- Evidence Sources Examined
- Reconciliation Verdict

Charter Assessment must answer:

"What did the tranche intend to achieve?"

DECOR Intent Assessment must answer:

"Which motivating concerns were resolved?"

Work Unit Reconciliation Summary must answer:

"Did completed work units achieve
their stated outcomes?"

Methodology Observations may review (Fugue Methodology) FM findings but must not disposition or promote FM entries.

Then append to the tranche's **own** `session-log.md` a dated entry following
that file's established heading convention (e.g. `## §N — Tranche
Reconciliation`): the next free section number, a summary of the disposition
counts, the open items, and the report reference (`path + locator`).
Append-only: never renumber, edit, or reorder prior entries. Session-log
placement and anti-bleed rules apply in full — the entry lives only in this
tranche's directory.

---
# Phase 7 - Closure Readiness Assessment
 
Reconciliation does not perform closure.
 
Reconciliation does not perform capability assessment.
 
Reconciliation must determine whether
sufficient evidence exists for those
activities to occur.
 
Assess whether:
 
- tranche evidence is complete
- reconciliation findings are stable
- deferred items are routed
- ratification may proceed
- capability assessment is required
 
Capability assessment is mandatory when:
 
- tranche objectives involve operational capability
- tranche objectives involve runtime behaviour
- tranche objectives involve production readiness
- tranche objectives involve distributed execution
- tranche objectives involve capability creation rather than artefact creation
 
If capability assessment is required:
 
DO NOT generate capability conclusions.
 
DO NOT infer capability outcomes.
 
Generate a recommendation:
 
BATCH_<TRANCHE>_CAPABILITY_ASSESSMENT.md
 
and identify:
 
- capability areas requiring evaluation
- strategic objectives requiring assessment
- unresolved capability questions
 
Record the recommendation in the
reconciliation report.

---

# Phase 8 - Update Working State and Brief

1. **Append a reconciliation status line** to
   `.fugue/state/active-tranche.md` (append-only; never overwrite existing
   fields):

   ```text
   Reconciliation: <date> — <status> (report: <path + locator>)
   ```

2. **Create `.fugue/state/tranche-reconcile-report.md`** — the working-state
   staging mirror of the reconciliation report (explicitly marked as staging;
   the programme record is authoritative).

3. Leave `tranche-map.md` untouched: the tranche remains `[>]` (active);
   reconciliation changes no tranche state. Startup artefacts
   (`startup-report.md`, `initial-decor.md`) are session-scoped and are not
   modified by this skill.

4. **Present the briefing:**

```text
Tranche Reconciled:    <ID> — <formal name>
Dispositions:          X RECORDED / Y PARTIAL-RECORDED / Z UNRECORDED /
                       W UNDECLARED / V DEFERRED
Routing:               N items routed (destinations); M UNKNOWN destination
Open items:            <count or "none">
Observable risks:      <count or "none">
Closure posture:       Evidence prepared — closure/ratification remains a
                       separate tech-lead decision
Confidence:            <score (level)>
Next Step:             <guidance only — never an implementation plan>
```

---

# Confidence Signals (reconcile-specific)

Evidence discipline, the evidence priority ladder, citation discipline, the
confidence scale and levels, threshold behaviour, the decoupling rule, and
the uncertainty framework are defined in the Fugue Governance Core and apply
here in full. Reconciliation confidence signals — start at 0, apply once per
category — on top of the core framework:

**Positive signals:**

- All declared items `RECORDED` with acceptance rulings: +20
- All deferred items routed to evidence-backed destinations: +10
- Session log, validation reports, and test results mutually consistent: +10
- Working-state mirrors agree with promoted programme records: +5

**Negative signals:**

- `UNRECORDED` declared items without disposition grants: -15
- `UNDECLARED` outputs (scope drift) unresolved: -15
- Declared validation work missing its
  `tests/results/<BRANCH>/<TRANCHE>/` artefacts: -15
- Routing destinations `UNKNOWN`: -10
- Conflicting acceptance rulings between session log and reports: -20

**Decoupling instantiations.** The core decoupling rule applies with full
force: a HIGH confidence never makes a tranche "ready for closure" — closure
readiness is an authority decision, and the score reflects evidence
sufficiency only. A hard-stop condition (unresolved contradiction, missing
active-tranche marker, existing report file) is never waived by score.

---

# Anti-Hallucination Additions

The Governance Core anti-hallucination rules apply in full (never invent
state; Unknown is valid; every conclusion requires evidence; separate facts
from inference; faithful reproduction; never invent identifiers; never
upgrade unsatisfied conditions; never split or merge authority). Reconcile
additions:

- **Never upgrade an absence into acceptance.** No recorded acceptance ruling
  means the item is not `RECORDED`, whatever else exists.
- **Never invent destinations.** Routing destinations come from recorded
  rulings, recorded routing tables, or verbatim user statements — never from
  plausibility.
- **Never declare closure posture as closure.** The report states that
  closure/ratification remains an unmade authority decision.
- **Never fold other tranches' outputs into this report** except as
  citations (`path + locator`).

---

# Contradiction Handling

Per the Governance Core: search actively, surface conflicts with the standard
record (`Confidence Impact: -20`, Source A/B with locators), never attempt
automatic resolution, never silently choose a winner.

Reconcile specialisations:

- **Programme contradictions** — recorded outputs continue appearing after a
  mandatory-pause ruling; reconciliation requested against a programme state
  the evidence does not support.
- **Tranche contradictions** — `active-tranche.md` conflicts with the session
  log (e.g. a closure ruling recorded while the marker says `ACTIVE`);
  acceptance status lines conflict between session log and validation reports.
- **Architectural contradictions** — recorded outputs conflict with rulings
  recorded at activation (R-IDs) or with ADRs.
- **Historical contradictions** — the session log and the reports disagree on
  what was accepted; disposition evidence disagrees between artefacts.

Unresolved tranche contradictions **STOP** the reconciliation report (Phases
4–7 are not entered; findings are presented in chat with citations).

---

# Uncertainty Handling

Classify every determination per the Governance Core (Known / Inferred /
Unknown). State the classification for: tranche identity and active state;
declared-inventory completeness; each per-item disposition; routing
destinations; closure posture. Example:

```text
Tranche identity:      KNOWN (active-tranche.md + session log §1)
Declared inventory:    INFERRED (DECOR + session log; charter-of-record absent)
Item dispositions:     KNOWN (cited per row)
Routing destinations:  MIXED (evidenced / UNKNOWN per row)
Closure posture:       KNOWN (open — authority not yet exercised)
```

---

# Restrictions

Do not:

- Close, certify, ratify, or reconcile-away a tranche; never write closure,
  certification, or ratification status lines.
- Modify source code, tests, or implementation artefacts; reconciliation is a
  governance operation only.
- Perform any git operation (staging, commit, push).
- Modify `archive/`, ratified records, or any other tranche's records.
- Modify `docs/architecture/`, `docs/design/`, or `docs/adr/` — reconcile
  only cites them (approval gates apply to any future modification).
- Create successor-tranche artefacts, charters, or records.
- Lift standing pauses or treat paused work as performed.
- Overwrite an existing `reconciliation-report.md`, `active-tranche.md`
  fields, or prior session-log entries.
- Resolve `UNRECORDED` / `UNDECLARED` / `UNKNOWN`-destination items without
  verbatim disposition grants.
- Write anything to the repository during Rehearsal Mode.

---

# Validation Checklist

Before completing, verify:

- Fugue initialised; startup state present and recent.
- Active tranche evidenced (`active-tranche.md`, `Status: ACTIVE`).
- Declared-work inventory built from DECOR / session log / working-state
  mirrors, every row cited.
- Every declared item dispositioned (five-state taxonomy) with
  `path + locator` evidence.
- DECOR five-section conformance verified (decor-model §3/§9 — FM-M6-T1):
  the tranche DECOR carries explicit Design / Extensions / Constraints /
  Opportunities / Risks sections, every category is dispositioned, and no
  category is absent. For pre-v1.9 legacy-shaped DECORs, record the lens
  mapping (Mandate + Exit Expectations → Design; Routed Items +
  Obligations → Extensions; Constraints + Pauses → Constraints) and flag
  the missing Risks/Opportunities surfaces as an observation for §7
  mutation — not a retrospective rewrite.
- Deferred items routed with evidence-backed destinations; unknowns recorded.
- UNDECLARED outputs surfaced; disposition grants captured verbatim.
- `reconciliation-report.md` created in the tranche's programme records
  (or the run stopped at a legitimate hard stop).
- Session log appended append-only, in-tranche, per its heading convention.
- `active-tranche.md` reconciliation status line appended;
  `tranche-reconcile-report.md` created; `tranche-map.md` untouched.
- Confidence computed with arithmetic shown; briefing presented.

Rehearsal Mode additionally requires:

- No artefact created, modified, or deleted.
- Final no-write verification performed and reported.

---

# Failure Conditions

Stop and request clarification if:

- Fugue artefacts or startup state are missing or stale.
- No active tranche exists, or the marker names a different tranche than the
  user's request.
- The tranche's `session-log.md` or `DECOR.md` are missing and the user does
  not approve a degraded-scope reconciliation.
- A reconciliation report already exists for the tranche.
- Unresolved tranche contradictions remain.
- Confidence falls below 30.

Never invent tranche identity, work, outputs, rulings, or destinations.
Always prefer explicit confirmation from the user.

---

# Success Definition

After running this skill, a future agent — and the tech lead performing the
closure review — should be able to read:

```text
history root/<BRANCH_NAME>/<TRANCHE_ID>/reconciliation-report.md
history root/<BRANCH_NAME>/<TRANCHE_ID>/session-log.md
```

and know:

- what the tranche declared, and what it actually recorded,
- which items are fully evidenced, partial, absent, undeclared, or deferred,
- where every remainder is routed and under what recorded basis,
- which decisions remain open and who must make them,

while knowing with certainty that closure and ratification remain an
unexercised tech-lead authority decision.

---

## Changelog

## v1.5 — Production-surface conformance gates (FM-M9) (2026-12-21)

- New gate subsection "Production-Surface Conformance Gates (FM-M9)":
  reconciliation consults the FM-M9 production-conformance classifications
  (PC-1..PC-6) when dispositioning capabilities; passing tests do not
  independently establish production reachability; PC-2/PC-3/PC-4/PC-6
  findings are reported as gaps with evidence, ownership and required
  Authority disposition; no-automatic-exposure preserved; PC-5 requires an
  explicit Authority record with successor ownership.
- Consultation only: no phase, taxonomy or closure rule is changed.
  Adopted per the ratified FM-M9 methodology instrument and its promotion
  addendum (`.fugue/history/governance/FM-M9/`); prospective only.

## v1.4 — Work-state preservation and retirement gates (FM-M8) (2026-12-15)

- New Phase 3 gate subsection "Work-State Preservation and Retirement
  Gates (FM-M8)": reconciliation consults the ten-stage Work-State
  Preservation Pattern for project working artefacts; working-copy
  retirement requires applicable Authority after verified preservation;
  historical records are never rewritten to repair references (additive
  mapping records only); cross-programme transfer remains owner-gated;
  unresolved ownership is retained without mutation and returned for
  Authority determination.
- Adopted per the ratified FM-M8 directive
  (`.fugue/history/governance/FM-M8/RAT-D2-FM-M8-RATIFIED-DIRECTIVE-01.md`)
  under AUTHORITY-FUGUE-FM-M8-GOVERNANCE-IMPLEMENTATION-01. Gate
  consultation only — no reconciliation phase, disposition taxonomy or
  closure rule is modified.

## v1.3 — DECOR five-section conformance check (FM-M6-T1) (2026-11-19)

- Applied the DECOR Model Conformance methodology tranche FM-M6-T1
  (authority record: `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-AUTHORITY-RECORD.md`).
- Validation Checklist extended: reconciliation now verifies the tranche
  DECOR carries the five sections of `fugue-governance/decor-model.md`
  §3 and that every category is dispositioned (§9 — no category omitted).
- For legacy-shaped DECORs (pre five-section template), the lens mapping
  is recorded and the absent Risks/Opportunities surfaces are flagged as
  observations for §7 mutation — reconciliation never rewrites the DECOR.
- Consistent with fugue-tranche-open v1.9, which generates five-section
  tranche DECORs.

## v1.2 — Programme registry consult (FM-M5-APPLICATION-02) (2026-11-03)

- Documentation alignment only (project-local skill set). Fundamental
  Rules #3 extended: where `.fugue/programmes/INDEX.md` exists it may be
  consulted for programme-discovery context; the registry is derived
  discovery state, never authoritative — reconciliation evidence stays
  anchored in state domains and programme records; reconciliation never
  writes registry rows and proposes (never performs) a refresh on
  contradiction.
- No behavioural modification: reconciliation phases, disposition
  taxonomy, closure discipline and the dormancy STOP cause (v1.1) are
  unchanged.

## v1.1 — Documentation alignment: FM-M5 dormancy (2026-11-03)

- Documentation alignment only (FM-M5-APPLICATION-01, project-local skill
  set). Fundamental Rules #3 amended to record dormancy as a recognised
  expected STOP cause: a dormant programme (DORMANT marker per
  `fugue-governance` v1.6 §9) is a valid reason for reconciliation to
  stop before completion, with no behavioural change to reconciliation
  phases, disposition taxonomy, or closure discipline.
- No behavioural modification. Dormancy recording is not mutation and
  reconciliations still never close, ratify, or transition programmes.

## v1.0 — Initial production release (2026-10-06)

- Designed as the closure-evidence skill of the Fugue suite; binds
  `fugue-governance` v1.0 (with compatibility mode).
- Five-state reconcile disposition taxonomy (`RECORDED / PARTIAL-RECORDED /
  UNRECORDED / UNDECLARED / DEFERRED`), modelled on the tranche-open
  five-state precondition taxonomy validated in the Batch-N dry run
  (`fugue-tranche-open` v1.1 changelog).
- Deferred-item routing generalised from live Batch-M practice (DECOR
  reconciliation routing table, `docs/design/cognition/m5s4f-decor-reconciliation.md`
  §9; close-out entry preconditions, `m5s4f-close-out-report.md` §5).
- Authority model: verbatim disposition grants for unresolved items;
  closure/ratification explicitly out of scope (tech-lead authority).
- Rehearsal Mode (read-only Phases 1–3, mandatory no-write verification),
  append-only session-log discipline, tranche-scoped record placement
  (anti-bleed), no-git rule, and the confidence/lawfulness decoupling rule
  inherited from the governance core and `fugue-tranche-open`.
