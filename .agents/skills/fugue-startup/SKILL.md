---
name: fugue-startup
description: Reconstruct current programme state, identify active work, generate Initial Decor, and create a startup briefing for a new Fugue session.
---

# Fugue Startup

**Version: 1.3**

> **Programme state domains (ADR-GOV-CLARIFICATION-01, 2026-11-04):** every governed programme owns a dedicated state domain `.fugue/state/<programme-id>/` (e.g. ECOS → `.fugue/state/ecos/`). `.fugue/state/` paths in this skill resolve within the owning programme's state domain. Root-level state remains only for non-programme artefacts held in place (retired-programme domains, HITL-3 retirement records, FM-29 validation workspace).

## Purpose

Fugue Startup reconstructs working context for a newly started agent session.

Fugue Initialise teaches the repository.

Fugue Startup teaches the current state.

Startup determines:

- What initiative is active
- What tranche is active
- What decisions are open
- What work remains
- What risks exist

and produces Initial Decor.

---
## Programme Awareness

Where programme governance artefacts exist, Fugue Startup consumes them as authoritative
programme context.

Startup does not define programme intent, programme topology, programme completion criteria, or programme ownership.

Those responsibilities belong to
programme-open.

Startup reconstructs current execution position within a programme and generates
working-session context for the active tranche.

When programme artefacts do not exist, Startup falls back to evidence-based reconstruction from the history root.

---

# Governance Core

This skill is bound by the shared Fugue governance core:

```text
~/.agents/skills/fugue-governance/SKILL.md
```

Read it before Phase 1. It defines the skill contract, evidence discipline
and the evidence priority ladder, the confidence framework (scale, levels,
threshold behaviour, decoupling rule), anti-hallucination rules,
contradiction handling, uncertainty handling, record-class model, lifecycle
rules, mutation discipline, and precedence. This skill specialises them for
programme-state reconstruction; where this skill is silent, the core
governs.

**Compatibility mode.** If the core cannot be read: warn the user, continue
under this skill's local rules, and cap every confidence score at 70 (the
HIGH band is unreachable) until the core is restored. Report the gap in the
startup briefing.

---

# Fundamental Rule

If Fugue has not been initialised:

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

If any are missing:

Stop.

Do not attempt startup.

---

# Startup Workflow

Perform phases in order.

Never skip a phase.

---

# Phase 1 - Load Repository Understanding

Read:

```text
.fugue/codebase-guide.md
.fugue/repository-map.md
.fugue/fugue-config.yaml
```

Understand:

- repository model
- implementation roots
- architecture hierarchy
- history hierarchy
- validation hierarchy
- protected areas
- repository conventions

These artefacts are authoritative.


### Record Lifecycle Understanding

Load repository lifecycle rules from:

.fugue/fugue-config.yaml

and

.fugue/codebase-guide.md

Understand:

- draft state locations
- active tranche record locations
- ratified record locations
- archived record locations

Do not assume that programme records are immutable.

Record mutability depends on lifecycle state.

---

# Phase 2 - Discover Programme Context and Current Work

Using repository guidance:

Inspect:

```text
history root/
docs/
tests/results/
```

Where present, also inspect:

- programme-charter.md
- programme-map.md
- programme-completion-model.md
- programme-debt-register.md
- tranche-map.md

These artefacts are authoritative programme context.

Prefer programme-open artefacts over historical reconstruction when both exist and do not conflict.

### Programme Registry Consult (FM-M5-APPLICATION-02)

Where `.fugue/programmes/INDEX.md` exists, read it first for programme
discovery: which programmes exist and which are ACTIVE, INTER-TRANCHE,
DORMANT or CLOSED, with current-tranche, last-decision and authority-attribution
summaries — one read, without scanning individual programme state domains.

- The registry is **derived discovery state, never authoritative**. After
  consulting it, resolve per-programme detail from the programme's own
  state domain and records exactly as below — the registry narrows where
  to look; it never substitutes for looking.
- On any contradiction between a registry row and a programme's state
  domain, the state domain is correct: report the discrepancy and propose
  a registry refresh. Never silently self-heal; never treat the registry
  as evidence against observed state.
- The registry is read-only for startup: startup reports from it and
  never writes rows. Row updates happen only through the acts that change
  programme state (open, tranche open, closure, dormancy, restart).
- If the registry is absent, proceed exactly as before — its absence is
  never an error and never blocks discovery.

Identify:

- active initiatives
- active branches
- active tranches
- tranche lifecycle state
- recent batches
- recent session logs
- recent decision logs

Do not assume chronology.

Derive conclusions from evidence.

Determine whether work is:
  PLANNED
  ACTIVE
  PAUSED
  RECONCILIATION
  RATIFIED
  ARCHIVED
  INTER-TRANCHE
  DORMANT (programme-level — see Programme Dormancy Check below)
State evidence explicitly.

### Programme Dormancy Check (FM-M5)

Check the programme's state domain for a live dormancy marker:

```text
<programme state domain>/programme-dormancy.md   (Status: DORMANT)
```

If present, the programme is OPEN · DORMANT. Report the dormant state
directly from the record — reason for dormancy, last tranche and last
decision, unresolved populations (counts and identifiers), and restart
conditions. The record is the answer; no replay of programme history is
required.

Do not treat a dormant programme as work-ready. Do not propose opening a
tranche. Restart requires an authority act consuming the dormancy record;
after a restart act the programme stands at OPEN · INTER-TRANCHE and the
existing opening machinery applies unchanged. There is no
DORMANT → ACTIVE-TRANCHE path.

If no dormancy marker exists, the programme is not dormant — never infer
dormancy from prose in closed markers, closure acts or history. Fall back
to the normal state-resolution evidence path.

A live DORMANT marker coexisting with contradicting live state (for
example an active-tranche.md with Status: ACTIVE) is a state contradiction:
surface it and stop, per the governance core's contradiction handling.

---

# Phase 3 - Programme State Validation and Reconstruction

If programme governance artefacts exist, Startup validates the current repository
state against them.

If programme governance artefacts do not exist, Startup reconstructs programme
state from repository evidence.

Reconstruction is a compatibility mode, not the preferred operating mode.

Determine:

## Current Initiative

Identify:

```text
Most recently active programme
```

Examples:

```text
HITL-3
SUTARTI
CIET
CEIT
```

Provide evidence.

---

## Current Tranche

Determine:

```text
Current tranche

or

Most recently active tranche
```

Provide reasoning.

---
### Tranche Lifecycle State

Determine:
The lifecycle status of the identified tranche.

Examples:
ACTIVE
PAUSED
RECONCILIATION
RATIFIED
INTER-TRANCHE

Provide evidence.
Do not infer closure without supporting artefacts.
Do not infer activation without supporting artefacts.

---

## Current Batch

Where applicable:

```text
Current Batch
```

Examples:

```text
Batch-K
Batch-M
```

---

## Open Decisions

Identify:

- unresolved decisions
- proposed architecture work
- deferred items
- open questions

Summarise.

---

## Recent Accomplishments

Identify:

- recently completed work
- closed tranches
- completed batches

Summarise.

---

## Risks

Identify:

- known blockers
- known governance concerns
- known architectural concerns

Summarise.

Do not invent risks.

Only report observable risks.

---

Validate:

.fugue/state/tranche-map.md

against:

- programme-map.md
- current tranche state
- recent tranche activity

Purpose:

Confirm that tranche topology and
programme position remain consistent.

If a tranche map already exists:

- validate it
- update status if required
- report inconsistencies

If no tranche map exists:

- generate an evidence-based tranche map
- explicitly report that Startup is
  operating in compatibility mode

Never fabricate tranche state.

---

# Phase 5 - Generate Initial Decor

Create:

```text
.fugue/state/initial-decor.md
```

Initial Decor must contain:

# Repository

Repository name.


### State Promotion Notice

Initial Decor generated under:

.fugue/state/initial-decor.md

is a working-state artefact.

It is not automatically the authoritative programme record.

When repository conventions require it, tranche-specific copies must be promoted into the appropriate programme-record locations.

Examples:

history root/
docs/design/

The repository lifecycle model determines the authoritative destination.

---

# Current Initiative

Current active initiative.

---

## Programme Context

Where available, summarise:

- programme purpose
- programme outcomes
- completion model
- inherited constraints
- inherited obligations

from programme governance artefacts.

---

# Current Tranche

Current tranche.

---

# Architectural Priorities

Loaded from Fugue configuration.

---

# Governance Priorities

Loaded from Fugue configuration.

---

# Open Decisions

Current unresolved decisions.

---

# Active Risks

Current known risks.

---

# Execution Rules

At minimum:

- Read architecture before implementation.
- Respect protected areas.
- Preserve tranche boundaries.
- Do not invent requirements.
- Do not modify archives.
- Session outputs belong to the active tranche.

---

# Working Recommendations

Suggested next actions for the current session.

These should be guidance only.

Never generate implementation plans automatically.

---

# Phase 6 - Generate Startup Report

Create:

```text
.fugue/state/startup-report.md
```

Contents:

## Summary

Current understanding.

## Evidence Sources

Documents examined.

## Current Initiative

Determination and rationale.

## Current Tranche

Determination and rationale.

## Open Decisions

Summary.

## Risks

Summary.

## Confidence

High / Medium / Low.

Explain uncertainties.

Startup does not create or redefine:

- programme objectives
- programme topology
- programme completion criteria

Those responsibilities belong to
programme-open.

---

# Phase 7 - Present Startup Briefing

Present a concise briefing to the user.

Include:

```text
Current Initiative

Current Tranche

Latest Activity

Open Decisions

Known Risks

Recommended Next Action
```

Do not overwhelm the user.

Refer to generated artefacts for detail.

---

# Restrictions

Do not:

- Modify source code.
- Modify architectural documents.
- Modify archived content.
- Close tranches.
- Create tranches.
- Generate reconciliation reports.

Do not:

- Modify archived records.
- Modify ratified records.
- Modify protected architectural artefacts.

Modification of active tranche records is permitted only when:

- repository lifecycle rules allow it, and
- the tranche remains open.

Consult lifecycle guidance from fugue-config.yaml before making any assumptions about mutability.

Startup is a state reconstruction operation only.

---
# Confidence Signals (startup-specific)

The Fugue Governance Core supplies evidence discipline, the evidence
priority ladder, the confidence scale and levels, threshold behaviour, the
decoupling rule, the anti-hallucination rules, contradiction handling,
uncertainty handling, and the governance rule. Startup applies its own
confidence signal tables — once per category — on top of the core
framework.

## Positive Signals

Explicit active tranche:
+20

Reconciliation exists:
+15

Recent session log:
+10

Recent decision record:
+10

Multiple corroborating sources:
+10

Consistent chronology:
+10

## Negative Signals

Missing tranche state:
-10

Missing reconciliation:
-10

Missing session logs:
-10

Conflicting tranche references:
-20

Conflicting initiative references:
-20

Conflicting chronology:
-15

No recent activity:
-15

Multiple equally-plausible interpretations:
-20

## Startup Instantiations

- **Below 30**: stop programme-state reconstruction — do not recommend
  actions and do not identify an active tranche; request user
  clarification.

---

# Success Criteria

Startup is successful when:

1. Repository understanding has been loaded.
2. Current programme state has been reconstructed.
3. Initial Decor has been generated.
4. A tranche map exists or has been validated.
5. Programme governance artefacts have been consumed where present.
6. Current tranche position within the programme has been established.
7. A new agent can immediately understand:
   - where they are,
   - what is active,
   - what matters,
   - what should happen next.

8. The lifecycle state of the current tranche has been identified.
9. Active programme records have been distinguished from ratified records.
10. Working state has been distinguished from authoritative programme records.

without requiring repository-specific explanation from the user.

---

## Changelog

## v1.3 — Programme registry consult (FM-M5-APPLICATION-02) (2026-11-03)

- New Phase 2 "Programme Registry Consult": where
  `.fugue/programmes/INDEX.md` exists, read it first for programme
  discovery (which programmes exist; which are ACTIVE / INTER-TRANCHE /
  DORMANT / CLOSED) — one read instead of scanning state domains.
- Registry is derived discovery state, never authoritative: per-programme
  detail is still resolved from state domains and records; on contradiction
  the state domain wins and a refresh is proposed, never self-healed.
- Startup is read-only against the registry — it never writes rows.
- Registry absence changes nothing: discovery proceeds exactly as before.
- Dormancy detection (v1.2) unchanged; the registry complements, never
  replaces, the `programme-dormancy.md` marker.

## v1.2 — Programme dormancy detection (FM-M5) (2026-11-03)

- Applied the FM-M5 lifecycle capability to state resolution (M5-D4 G-2;
  application under FM-M5-APPLICATION-01, project-local skill set).
- New Phase 2 "Programme Dormancy Check": on finding a live
  `programme-dormancy.md` (Status: DORMANT) in the programme's state
  domain, report the dormant state with reason, last tranche/decision,
  unresolved populations and restart conditions — directly from the
  record, no replay; never treat the programme as work-ready; never
  propose opening (AC-4).
- Absence fallback recorded: no marker means not dormant; dormancy is
  never inferred from prose. DORMANT added to the Phase 2 state list.
- No DORMANT → ACTIVE path asserted anywhere (AC-1); no dormancy
  artefacts generated (AC-2 — out of this skill's mandate entirely);
  behavioural changes otherwise none.

## v1.1 — Governance core extraction (2026-10-06)

- Bound to the shared Fugue governance core (`fugue-governance` v1.0); added
  the Governance Core section with compatibility mode (warn if the core is
  missing; confidence capped at 70).
- Removed sections now canonical in the core: evidence priority ordering,
  confidence scoring scale/levels/threshold behaviour, anti-hallucination
  rules, contradiction detection, conflict surfacing, uncertainty handling,
  and the governance rule.
- Retained locally: startup confidence signal tables (with the below-30
  instantiation), Restrictions, Success Criteria, and all startup phases.
  Behavioural intent preserved.

## v1.0 — Initial release
