---
name: fugue-tranche-open
description: Open a new tranche and perform the inter-tranche → active-tranche transition. Creates authoritative active-tranche state, tranche-level DECOR, and opening records; promotes them into programme-record locations. Also supports read-only rehearsal of tranche-opening preconditions. Use when the user says "open tranche", "activate tranche", "start Batch N", "begin the next tranche", asks to transition from an inter-tranche state into an active tranche, or asks to dry run / rehearse tranche-opening preconditions.
---

# Fugue Tranche Open

**Version: 1.3**

## Purpose

Fugue Tranche Open performs the governed transition from an **inter-tranche
state** into an **active tranche**.

Fugue Initialise teaches the repository.
Fugue Startup reconstructs current state.
Fugue Tranche Open **changes** current state — under authority, with evidence,
and with durable records.

Opening a tranche means:

- Verifying the transition is lawful (predecessor closed, no active tranche,
  entry preconditions dispositioned, authority present).
- Creating authoritative active-tranche working state.
- Creating tranche-level DECOR.
- Creating and promoting authoritative opening records into programme-record
  locations.

Opening a tranche is a **governance operation**. It implements no product work.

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

The following must exist and be recent:

```text
.fugue/state/startup-report.md
.fugue/state/tranche-map.md
```

Startup state is the evidence base for the transition. If it is stale relative
to visible repository activity, re-run `/fugue-startup` first.

3. **Never invent tranche identity.** Tranche names, IDs, parent
   branches/megatranches, formal names, mandates, rulings, and DECOR anchors
   are established only by explicit user statement or explicit documentary
   evidence (charter, ruling, close-out). If absent: ask, or record `Unknown`.

4. **Never open without recorded authority.** Authority is captured as three
   distinct verbatim grants (A1 standing-pause lift(s), A2 opening
   authorisation, A3 per-precondition decisions — see Phase 3). If any
   required grant is absent or ambiguous, ask. Never treat an implied or
   general statement as covering a grant it does not explicitly address.

5. **One active tranche at a time.** If `.fugue/state/active-tranche.md`
   exists with `Status: ACTIVE` for any tranche, STOP and surface a tranche
   contradiction. Never overwrite it.

---

# Governance Core

This skill is bound by the shared Fugue governance core:

```text
~/.agents/skills/fugue-governance/SKILL.md
```

It defines the skill contract, evidence discipline and the evidence
priority ladder, the confidence framework (scale, levels, threshold
behaviour, decoupling rule), anti-hallucination rules, contradiction
handling, uncertainty handling, the record-class model, lifecycle rules,
mutation discipline, and precedence. This skill specialises them for the
inter-tranche → active-tranche transition; where this skill is silent, the
core governs.

**Compatibility mode.** If the core cannot be read: warn the user, continue
under this skill's local rules, and cap every confidence score at 70 (the
HIGH band is unreachable) until the core is restored. Report the gap in the
open briefing.

---

# Rehearsal Mode

Rehearsal Mode executes the verification half of this skill against the live
repository **without any state change**. Use it when the user asks to
"dry run", "rehearse", or "verify tranche-opening preconditions".

Scope:

- Phases 1 and 2 execute in full.
- No artefact is created, modified, or deleted — working state, programme
  records, and directories are untouched.
- Phase 3 and beyond is never entered. The tranche identity used is the
  candidate tranche named by the user, clearly labelled **hypothetical**.
- Results are presented in chat as a verdict table: every check returns
  `PASS / FAIL / UNKNOWN / BLOCKED` with an artefact-path + locator citation
  (section heading or line number).

**Mandatory no-write verification:** conclude every rehearsal by re-listing
`.fugue/state/` (and any target directories) and confirming in the briefing
that no artefacts were created.

Rehearsal verdicts are valid evidence for a later real opening, but they never
substitute for one: authority grants, precondition decisions, and pause lifts
are only ever captured in a real run.

---

# The Record-Class Model

Defined canonically in the Fugue Governance Core (Record-Class Model) and
applying here in full: four record classes — Working State (`.fugue/state/`),
Programme Records (`conversation_history/`, `docs/`), Ratified Records
(protected post-closure), Archived Records (`archive/`, always protected) —
with core authority semantics and one-way, faithful promotion from working
state into programme records.

---

# Lifecycle Rules

Canonical lifecycle rules are defined in the Fugue Governance Core and apply
without exception: tranche-open mutability of programme records; protection
on ratification; always-protected `archive/`; approval-gated
`docs/architecture/`, `docs/design/`, `docs/adr/`; tranche-scoped records
(never modified for other tranches); test-results, fixture,
contract-suffix, and ADR conventions; standing pauses remaining in force
until explicitly lifted by authority.

---

# Startup Workflow

Perform phases in order. Never skip a phase. (In Rehearsal Mode, only Phases
1–2 execute.)

---

# Phase 1 - Load Repository Understanding and Current State

Read:

```text
~/.agents/skills/fugue-governance/SKILL.md   (governance core — binding)
.fugue/codebase-guide.md
.fugue/fugue-config.yaml
.fugue/state/startup-report.md
.fugue/state/tranche-map.md
.fugue/state/active-tranche.md        (if present)
.fugue/state/initial-decor.md         (if present)
```

Establish:

- repository model, protected areas, conventions
- current initiative and current tranche state
- whether an inter-tranche state is evidenced
- whether any tranche is currently active

If `.fugue/state/active-tranche.md` exists with `Status: ACTIVE`:
STOP — tranche contradiction. Surface it and request clarification.

---

# Phase 2 - Verify Transition Preconditions

Verify the transition is lawful. Each check produces
`PASS / FAIL / UNKNOWN / BLOCKED` with evidence cited as
`<artefact path> <locator>` (section heading or line number).

## 2.1 Inter-Tranche State Confirmed

The startup state must show the programme between tranches: the most recent
tranche is closed/ratified and no successor is yet active.

- Evidence: startup-report current-tranche determination; predecessor closure
  artefacts (closure report, ratification ruling, close-out report); tranche
  map showing predecessor `[✓]`.

## 2.2 No Active Tranche

Confirm no `active-tranche.md` exists, or it records a CLOSED/superseded state.

## 2.3 Predecessor Closure Evidence

Locate explicit closure/ratification evidence for the immediate predecessor:

- session-log closure/ratification ruling (e.g. a tech-lead ruling section)
- closure report / close-out report
- ratification entry

If closure evidence is absent or ambiguous: **FAIL** → stop and surface.
Do not open a successor on an unproven predecessor.

## 2.4 Successor Charter Consumption

Consume the highest available charter tier. **Record the provenance tier.**

**Tier 1 — Successor Tranche Charter.** Look for a charter left by the
predecessor (e.g. `<predecessor-dir>/<BRANCH>-<TRANCHE>-SUCCESSOR-TRANCHE-CHARTER.md`).
Extract: mandated scope and working title, entry preconditions, routed DECOR
items and their destinations, standing pauses carried forward.

**Tier 2 — Documentary substitutes.** If no charter exists, consume:
- the predecessor close-out report's tranche-entry precondition section;
- the predecessor DECOR reconciliation routing table;
- closure-ruling scope statements.

**Tier 3 — User-supplied mandate.** If no documentary source exists, the user
must supply mandate, scope, non-goals, and preconditions during the interview.
The promoted opening record then becomes the **charter-of-record** for this
tranche.

Rules:

- The provenance tier is recorded in `active-tranche.md` and the opening
  record (e.g. `Charter provenance: TIER-2 — close-out §5 + F-5 §9`).
- Confidence: Tier 1 +15; Tier 2 +5; Tier 3 adds no score.
- Tier 3 with no documentary preconditions at all: treat all preconditions as
  `UNKNOWN` until dispositioned.
- If Tier 3 was used, the Phase 8 briefing must note the lifecycle gap: the
  predecessor closed without leaving a charter.

## 2.5 Entry Preconditions Disposition

Classify each entry precondition into **exactly one** state:

| State | Meaning | Resolution path |
|---|---|---|
| `MET` | Satisfied; documentary evidence exists | None — cite evidence (`path + locator`) |
| `PENDING-DECISION` | Requires an authority decision not yet recorded | Queued to Phase 3 — resolved by an **A3** grant, verbatim |
| `PAUSED` | Authority explicitly withheld by a standing ruling | Queued to Phase 3 — lift decision required (**A1**/A3) |
| `UNMET` | Evidenced as not satisfied or blocked | Explicit recorded override required (**A3**) |
| `UNKNOWN` | No evidence found either way | User accepts as recorded risk, or supplies evidence (**A3**) |

Rules:

- Never silently convert any non-MET state to `MET`.
- `PENDING-DECISION`, `PAUSED`, `UNMET`, and `UNKNOWN` items are **queued for
  the Phase 3 interview**; they do not instant-stop this phase.
- At the end of Phase 3, re-verify the queue: any item still unresolved
  blocks the opening (see Failure Conditions).
- Every `MET` disposition must cite artefact path + locator.

## 2.6 Standing Pauses Check

List standing pauses inherited from the predecessor. For each:

- Does it name this tranche (or tranche-opening) explicitly?
- Is there recorded evidence it has been lifted?

If a pause names this tranche and no lift evidence exists: the transition is
**BLOCKED pending an explicit A1 lift grant in Phase 3**. If the user cannot
provide it, STOP — no artefacts are created. Lift statements are captured
verbatim and cross-referenced against the source pause (path + locator).

Pauses **not** lifted are restated as carried forward in the opening record.

---

# Phase 3 - Tranche Opening Interview

Ask the user. Do not continue to Phase 4 until all mandatory questions are
answered and the Phase 2.5 queue is fully resolved. Propose defaults derived
from evidence where possible, but never fabricate.

## Mandatory Questions

### Tranche Identity

```text
What tranche is being opened? (name/ID, formal name, parent branch or megatranche)
```

Never inferred from filenames or chat history alone. Confirm explicitly.

### Authority — Three Grants (capture each verbatim)

Governance authority decomposes into three distinct grants. Capture each as a
verbatim statement; a single general statement suffices only if it explicitly
addresses all three.

**A1 — Standing-pause lift(s).** Quote each pause being lifted, its source
(`path + locator`), who lifts it, and when. Pauses not lifted are restated as
carried forward.

**A2 — Opening authorisation.** The go decision for this tranche: who, under
which ruling or decision, and when.

**A3 — Per-precondition decisions.** One verbatim entry per non-MET
precondition from the Phase 2.5 queue: the decision, the evidence supplied,
the override, or the accepted-risk record.

### Precondition Disposition (resolve the Phase 2 queue)

```text
For each queued precondition (PENDING-DECISION / PAUSED / UNMET / UNKNOWN):
record the resolution and the corresponding verbatim A3 statement.
```

### Charter Provenance Confirmation

```text
Confirm the charter tier consumed (TIER-1 / TIER-2 / TIER-3) and the artefacts
it was drawn from.
```

If TIER-3: confirm that the promoted opening record will serve as the
charter-of-record.

### Mandate and Scope

```text
What is the mandate? What is explicitly out of scope (non-goals)?
```

### Governance Rulings Recorded at Activation

```text
Which governance rulings are recorded as binding at activation (R-IDs + content)?
```

Propose ruling IDs following repository convention (e.g. `N-R1`, `N-R2`…) only
after confirming the tranche ID.

### DECOR Anchor and Routed Items

```text
Confirm the DECOR anchor identifier and the DECOR items routed into this
tranche (source, destination, disposition).
```

Propose an anchor following repository convention (e.g.
`DECOR-<branch>.<seq> (<name> Tranche Activation)`), and confirm.

### Inherited Constraints

```text
Which standing pauses, frozen surfaces, or protected constraints carry forward
into this tranche? Include any pauses NOT lifted under A1.
```

### Record Locations and Naming

Confirm (defaults shown, from repository convention):

```text
Programme records:   conversation_history/<BRANCH_NAME>/<TRANCHE_ID>/
Opening session log: <above>/session-log.md
DECOR record:        <above>/DECOR.md
Test results:        tests/results/<BRANCH_NAME>/<TRANCHE_ID>/
```

Note: repository practice shows two session-log naming styles
(`session-log.md` and `<BRANCH>-<TRANCHE>-SESSION-LOG.md`). The default is
`session-log.md`; the interview confirms the choice.

**Session-log placement and anti-bleed rule (binding).** A session log
records exactly one tranche and lives in exactly one place:

- Every session log — canonical or legacy-named — resides **inside its
  owning tranche's directory**:
  `conversation_history/<BRANCH_NAME>/<TRANCHE_ID>/`. Never place a session
  log at branch/megatranche level (e.g.
  `conversation_history/HITL-3/session-log.md`) and never place one inside
  another tranche's directory.
- Normalising a legacy-named log (e.g. `HITL-3-BATCH-L-SESSION-LOG.md` →
  `session-log.md`) is an **in-place rename within the owning tranche's
  directory** (`conversation_history/HITL-3/Batch-L/`). It never creates a
  file at any other level and never moves or copies session-log content
  across tranche boundaries.
- For any tranche other than the one being opened, normalisation is out of
  scope for this skill: closed tranches' records are protected (see Lifecycle
  Rules) and may be renamed only with explicit user approval, as a separate
  user-directed operation.
- A tranche's session log cites other tranches' logs only by
  `path + locator`. Content is never duplicated between tranche directories.
- When targeting an existing tranche directory, use it as found on disk
  (including casing, e.g. `Batch-L`); never create a parallel or
  differently-cased directory.

If the target programme-record directory already exists and contains records:
**STOP** — surface the conflict. Never overwrite existing records.

### Personnel and Mode

```text
Tech lead? Executor? Mode label (e.g. HITL-3 Governance + Grammar + Cognition)?
```

### Protected-Area Expectations

```text
Will this tranche need to modify docs/architecture/, docs/design/, or docs/adr/?
```

If yes: record that explicit approval gates apply when those writes occur.
This skill never performs them.

---

# Phase 4 - Create Authoritative Active-Tranche State

Create:

```text
.fugue/state/active-tranche.md
```

This is the authoritative **working-state** marker of the open tranche
(Priority 1 evidence for all other Fugue skills). Use the template in
*Artefact Templates*. It must include:

- tranche identity, parent branch/megatranche, formal name
- opened date and the three authority grants (A1/A2/A3, verbatim)
- DECOR anchor and charter provenance tier
- predecessor and closure evidence reference (`path + locator`)
- entry-precondition disposition table (five-state taxonomy)
- programme-record locations (records, results)
- standing pauses carried forward (including any NOT lifted under A1)
- transition confidence score

Confidence for the transition is computed per the Confidence Framework below.

---

# Phase 5 - Create Tranche DECOR

Create:

```text
.fugue/state/tranche-decor.md
```

The tranche-level DECOR records the governance frame of the tranche:

- DECOR anchor (ID, title, activation date, authority)
- governance rulings recorded at activation (binding), with R-IDs
- mandate and scope boundaries; non-goals
- DECOR items routed in from the predecessor (source → destination,
  disposition: Adopted / Deferred / Still Open / Rejected)
- inherited constraints and standing pauses (including unlifted pauses)
- exit expectations (what closure/ratification will require)

The DECOR is a **programme-record-grade artefact staged in working state**.
Phase 6 promotes it. Do not mark it authoritative in working state.

---

# Phase 6 - Promote Opening Records into Programme Locations

Create the tranche's programme-record directory and promote the opening
records. This is the authoritative record of the opening.

Create (defaults confirmed in the interview):

```text
conversation_history/<BRANCH_NAME>/<TRANCHE_ID>/
    session-log.md
    DECOR.md
```

**`session-log.md`** — initialised following repository opening practice:

- Header: tranche title, session ID, date of opening, mode, status line
- `## 1. Tranche Identity & DECOR Anchor` — identity table (tranche, formal
  name, tech lead, executor, mode, location, purpose, anchor, charter
  provenance tier, lineage, predecessor batch with closure evidence locator,
  successor batches)
- `## 2. Governance Rulings (recorded at activation, binding)` — ruling table
- `## 3. Entry Preconditions Disposition` — five-state disposition table with
  evidence locators and A3 resolutions
- `## 4. Initial Scope & Non-Goals`
- `## 5. Opening Record` — the verbatim authority grants (A1 pause lifts with
  source locators, A2 opening authorisation, A3 per-precondition decisions),
  the DECOR anchor reference, standing pauses carried forward, and the
  transition confidence score

**`DECOR.md`** — the promoted tranche DECOR (content of Phase 5), marked
`Status: ACTIVE` with the DECOR anchor ID. If TIER-3 charter provenance was
recorded, `session-log.md` serves additionally as the charter-of-record.

Promotion rules:

- Promotion is one-way: working state → programme records. After promotion,
  the programme records are authoritative; the working-state copies are
  staging mirrors.
- Copy content faithfully. Do not embellish, summarise, or "improve" rulings.
- Never touch any other tranche's directory. Session logs are tranche-scoped
  (one tranche, one directory — no bleed); see the Phase 3 placement and
  anti-bleed rule.
- The promoted records are mutable while this tranche is open; they become
  protected when the tranche is ratified and closed.

If the destination directory or files already exist: **STOP** — conflict.

---

# Phase 7 - Update Working State and Generate Open Report

1. **Update `.fugue/state/tranche-map.md`**: mark the new tranche `[>]`
   (active) with the opening date and DECOR anchor; leave all other batch
   states untouched.

2. **Create `.fugue/state/tranche-open-report.md`** containing:

   - Summary of the transition
   - Evidence sources examined (priority-ordered, with locators)
   - Charter provenance tier
   - Preconditions disposition table (five-state) with A3 resolutions
   - Authority grants A1/A2/A3 (verbatim)
   - Contradictions surfaced (or "none detected")
   - Confidence score with reasoning
   - Artefacts created (working state + promoted records)

3. **Create the tranche results directory** if absent:

```text
tests/results/<BRANCH_NAME>/<TRANCHE_ID>/
```

Do not create fixture directories; fixtures belong to work units.

4. Startup artefacts (`startup-report.md`, `initial-decor.md`) are
   session-scoped and are not modified by this skill. The transition is
   recorded only in `active-tranche.md`, `tranche-decor.md`,
   `tranche-map.md`, and the open report.

---

# Phase 8 - Present Open Briefing

Present a concise briefing:

```text
Tranche Opened:        <ID> — <formal name>
Megatranche/Branch:    <name>
Authority:             A1 pause lifts: <summary or "none required">
                       A2 opening authorisation: <who / ruling / date>
                       A3 precondition decisions: <count, summary>
DECOR Anchor:          <ID>
Charter provenance:    TIER-<n> (<source>)  [if TIER-3: charter-of-record note]
Predecessor:           <ID> (closed <date>, evidence locator)
Preconditions:         X MET / Y resolved-by-decision / Z accepted-unknown
Standing Pauses:       <lifted> · <carried forward>
Programme Records:     <paths created>
Confidence:            <score (level)>
Next Step:             <guidance only — never an implementation plan>
```

---

# Artefact Templates

## `.fugue/state/active-tranche.md`

```markdown
# Active Tranche

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Staging artefact — the authoritative programme record of this opening is:
> <records path>/session-log.md

Status: ACTIVE
Tranche: <ID>
Megatranche/Branch: <name>
Formal name: <name>
Opened: <YYYY-MM-DD>
Authority grants:
  A1 pause lifts: <verbatim statements or "none required">
  A2 opening authorisation: <verbatim statement>
  A3 precondition decisions: <verbatim, one per item>
DECOR anchor: <ID>
Charter provenance: TIER-<n> (<source artefacts>)
Predecessor: <ID> — CLOSED <date>; evidence: <path + locator>
Location (programme records): conversation_history/<BRANCH>/<TRANCHE>/
Results location: tests/results/<BRANCH>/<TRANCHE>/

## Entry Preconditions (five-state)

| # | Precondition | State | Evidence / Resolution (A3) |
|---|---|---|---|

## Standing Pauses Carried Forward

- <pause + source locator / "none">

## Transition Confidence

Score: <0-100> (<LEVEL>)
Reason: <evidence-derived>
```

## `.fugue/state/tranche-decor.md`

```markdown
# Tranche DECOR — <ID>

> Working-state staging copy. Authoritative copy promoted to:
> conversation_history/<BRANCH>/<TRANCHE>/DECOR.md

Status: ACTIVE (staged)
DECOR anchor: <ID> (<title>) — activated <date> by <authority>
Charter provenance: TIER-<n>

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|

## Mandate and Scope

<mandate>

### Non-Goals

- <non-goal>

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|

## Inherited Constraints and Standing Pauses

- <constraint / unlifted pause + source locator>

## Exit Expectations

<what closure/ratification will require>
```

## Tranche Map Update

```text
[>] Batch-N      OPENED <date> (DECOR anchor <ID>); records:
                 conversation_history/HITL-3/Batch-N/
```

---

# Confidence Signals (tranche-opening-specific)

Evidence discipline, the evidence priority ladder, citation discipline, the
confidence scale and levels, threshold behaviour, the decoupling rule, and
the uncertainty framework are defined in the Fugue Governance Core and
apply here in full. Tranche-opening confidence signals — start at 0, apply
once per category — on top of the core framework:

**Positive signals:**

- Tier-1 successor charter consumed: +15
- Tier-2 documentary substitute consumed: +5
- Explicit predecessor closure + ratification evidence: +15
- Verbatim authority grants complete (A1 where required, A2, A3 where
  required): +10
- All entry preconditions MET with evidence: +15
- Consistent lineage (charter ↔ predecessor rulings ↔ map): +10
- Startup state agrees with repository signals: +10

**Negative signals:**

- No Tier-1 charter (Tier 2 or Tier 3 provenance): -10
- Missing or ambiguous predecessor closure evidence: -20
- Preconditions UNKNOWN without accepted-risk record: -15
- Authority grants absent or incomplete: -20
- Conflicting lineage or tranche references: -20
- Startup state contradicts repository signals: -15

**Decoupling instantiations.** The core decoupling rule applies with full
force: a HIGH score never licenses an opening past an unlifted standing
pause or an unresolved precondition, and a hard-stop condition is never
waived by score.

---

# Anti-Hallucination Additions

The Governance Core anti-hallucination rules apply in full (never invent
state; Unknown is valid; every conclusion requires evidence; separate facts
from inference). Tranche-opening additions:

5. **Faithful promotion.** Promoted records reproduce staged content exactly.
   No editorialising, no silent additions.
6. **Never invent rulings or R-IDs.** Ruling IDs are confirmed with the user.
7. **Never convert** any non-MET precondition state into `MET`.
8. **Never split or merge authority grants.** A1, A2, and A3 are captured
   separately; a general statement is accepted only if it explicitly covers
   each required grant.

---

# Contradiction Handling

Per the Governance Core: search actively, surface conflicts with the
standard record (`Confidence Impact: -20`, Source A/B with locators), never
attempt automatic resolution, never silently choose a winner.

Tranche-opening specialisations:

- **Programme contradictions** — opening against an inter-tranche state the
  evidence does not support.
- **Tranche contradictions** — an `active-tranche.md` already ACTIVE;
  predecessor closure recorded but closure evidence conflicts; charter names a
  different successor than the user requests.
- **Architectural contradictions** — charter or mandate conflicts with ADRs,
  governance documents, or standing pauses.
- **Historical contradictions** — session logs disagree on predecessor state;
  decision records disagree.

Unresolved tranche contradictions **STOP** the opening.

---

# Uncertainty Handling

Classify every determination per the Governance Core (Known / Inferred /
Unknown). State the classification for: current programme state, predecessor
closure, tranche identity, charter provenance, preconditions, authority,
DECOR routing. Example:

```text
Predecessor closure:  KNOWN
Tranche identity:     KNOWN (user-supplied)
Charter provenance:   TIER-2 (close-out §5 + routing table)
DECOR routing:        INFERRED (from F-5 §9 routing table)
```

---

# Restrictions

Do not:

- Modify source code, tests, or implementation artefacts. Opening is a
  governance operation only.
- Modify `archive/` or any ratified/closed tranche's records.
- Modify `docs/architecture/`, `docs/design/`, or `docs/adr/`.
- Close, ratify, or reconcile tranches.
- Generate reconciliation reports.
- Create or modify records belonging to tranches other than the one opening.
- Rename, relocate, or "normalise" any record of a tranche other than the one
  opening (legacy session-log names included).
- Overwrite an existing `active-tranche.md` or existing programme records.
- Proceed past unlifted standing pauses (without A1), unresolved preconditions
  (without A3), or missing authority (without A2).
- Invent tranche identity, rulings, preconditions, or authority grants.
- Write anything to the repository during Rehearsal Mode.

---

# Validation Checklist

Before completing, verify:

- Fugue initialised and startup state present.
- Inter-tranche state evidenced; no active tranche.
- Predecessor closure evidence located and cited (`path + locator`).
- Charter tier consumed and provenance recorded (TIER-1/2/3).
- All entry preconditions dispositioned (MET / resolved by A3 decision /
  recorded override / accepted-risk record).
- Authority grants A1 (where required), A2, A3 captured verbatim.
- Standing pauses: lifted (A1) or restated as carried forward.
- Tranche identity user-confirmed.
- `active-tranche.md` created with confidence score.
- `tranche-decor.md` created.
- `session-log.md` and `DECOR.md` promoted into programme records.
- `tranche-map.md` updated (`[>]`).
- `tranche-open-report.md` created.
- Results directory created; no other tranche's records touched.
- Open briefing presented.

Rehearsal Mode additionally requires:

- No artefact created, modified, or deleted.
- Final no-write verification performed and reported.

---

# Completion Criteria

This skill is complete when:

1. The programme is in an **active tranche** state, evidenced by
   `.fugue/state/active-tranche.md` and the promoted opening records.
2. The authoritative record of the opening lives in programme-record locations.
3. Working state and programme records are correctly distinguished.
4. Every ruling, precondition disposition, and constraint recorded at
   activation traces to user statement (verbatim grant) or documentary
   evidence (path + locator).
5. A newly started agent reading `.fugue/state/active-tranche.md` and the
   tranche's `session-log.md` knows exactly which tranche is active, under
   what authority (A1/A2/A3), within which constraints.

---

# Failure Conditions

Stop and request clarification if:

- Fugue artefacts or startup state are missing or stale.
- An active tranche already exists.
- Predecessor closure cannot be evidenced.
- Queued preconditions (PENDING-DECISION / PAUSED / UNMET / UNKNOWN) remain
  unresolved at the end of Phase 3.
- A standing pause names this tranche and no A1 lift grant is provided.
- Authority grants (A1 where required, A2, A3 where required) are absent or
  incomplete.
- Tranche identity cannot be established.
- Target programme-record locations already exist.
- Confidence falls below 30.

Never invent repository structure, tranche identity, or authority. Always
prefer explicit confirmation from the user.

---

# Success Definition

After running this skill, a future agent should be able to read:

```text
.fugue/state/active-tranche.md
conversation_history/<BRANCH_NAME>/<TRANCHE_ID>/session-log.md
```

and know:

- which tranche is active, its mandate and scope,
- under whose authority and which rulings it was opened (A1/A2/A3, verbatim),
- which preconditions were met, decided, overridden, or accepted as risks,
- which constraints and standing pauses are inherited or carried forward,
- where its records, results, and DECOR live,

without requiring repository-specific coaching from the user.

---

# Changelog

## v1.3 — Governance core extraction (2026-10-06)

- Bound to `fugue-governance` v1.0: Governance Core section added (with
  compatibility mode — warn if the core is missing; confidence capped at
  70) and the core added to the Phase 1 read list.
- Removed sections now canonical in the core: evidence priority ladder,
  confidence scale/levels/threshold behaviour, generic anti-hallucination
  rules 1–4, the generic conflict-surfacing record, the uncertainty triad,
  and the citation-discipline statement.
- The Record-Class Model and Lifecycle Rules sections replaced by references
  to the core (content single-sourced, unchanged in effect).
- Retained locally: tranche-opening confidence signal tables; anti-
  hallucination additions 5–8; tranche contradiction specialisations
  (unresolved tranche contradictions STOP the opening); uncertainty
  classification targets; all Phases 1–8; the session-log placement and
  anti-bleed rule (v1.2). Behavioural intent unchanged.

## v1.2 — Session-log placement hardening (2026-10-06)

- Tech-lead review of Amendment 8 found a gap: it documented naming variance
  but did not bind renames to tranche-scoped placement, leaving a bleed risk
  if a legacy-named log (e.g. `HITL-3-BATCH-L-SESSION-LOG.md`) were
  normalised.
- Added the binding **session-log placement and anti-bleed rule** (Phase 3):
  every session log lives inside its owning tranche's directory; legacy-name
  normalisation is an in-place rename within that directory, never a move or
  copy across tranche boundaries; nothing at branch/megatranche level; other
  tranches' logs cited by `path + locator`, never duplicated; on-disk
  directory casing respected.
- Phase 6 and Restrictions updated to reference the rule; normalising another
  tranche's records is explicitly out of scope and approval-gated.
- Verified live layout: `conversation_history/HITL-3/` holds only tranche
  directories (no initiative-level strays); `Batch-L/` holds the legacy-named
  log in place — no bleed exists today.

## v1.1 — Validated against live dry run (HITL-3 Batch N candidate, 2026-10-06)

### Dry-run findings

- Rehearsal of Phases 1–2 against the live Chorais repository correctly
  **blocked** the hypothetical Batch-N opening: standing pause "no Batch N"
  in force (session log §39), 1 precondition UNMET, 3 UNKNOWN, no successor
  charter, no authority statement.
- Confidence computed at 30 (LOW) while hard-stop gates fired — exposing that
  threshold bands and lawfulness gates needed explicit decoupling.
- Zero artefacts created; the read-only separability of Phases 1–2 was
  verified by post-run inspection.

### Invalidated assumptions

- **Predecessors do not reliably leave successor charters** (Batch-K did;
  Batch-M did not). → Charter fallback chain introduced: TIER-1 charter →
  TIER-2 documentary substitutes (close-out precondition section + DECOR
  reconciliation routing) → TIER-3 user-supplied mandate (opening record
  becomes charter-of-record). Provenance tier recorded on every artefact.
- **Entry preconditions are not uniformly verify-a-state items.** 3 of 6 were
  decision-shaped, 1 was actively paused. → Five-state taxonomy introduced:
  `MET / PENDING-DECISION / PAUSED / UNMET / UNKNOWN`, each with a distinct
  resolution path.
- **Authority is not a single statement.** → Decomposed into three verbatim
  grants: A1 standing-pause lift(s), A2 opening authorisation, A3
  per-precondition decisions. Unlifted pauses are restated as carried forward.
- **Phase 2 cannot fully disposition decision-shaped preconditions without
  user input.** → Non-MET preconditions now queue to the Phase 3 interview
  instead of instant-stopping; instant stops are reserved for active-tranche
  conflicts, unevidenced predecessor closure, unlifted standing pauses, and
  existing target records.

### Governance refinements

- **Rehearsal Mode** formalised as a first-class mode: read-only Phases 1–2,
  verdict table in chat with `path + locator` citations, mandatory no-write
  verification.
- **Evidence citation discipline**: every conclusion, verdict, and disposition
  must cite `<artefact path> <locator>`.
- **Confidence/lawfulness decoupling** stated explicitly; new negative signal
  "authority grants absent or incomplete (−20)" added so scores honestly
  reflect lawfulness.
- Standing-pause handling refined: `BLOCKED pending A1` instead of a blind
  stop, preserving the no-artefacts guarantee while allowing a single-session
  lawful opening.
- Session-log naming variance documented (two repository styles); default
  `session-log.md` confirmed at interview.

## v1.0 — Initial production release

- Full workflow (Phases 1–8), four-class record model, lifecycle rules,
  authority gate, transition verification, evidence/confidence framework,
  contradiction handling, uncertainty handling, anti-hallucination rules,
  artefact templates, restrictions, validation checklist.