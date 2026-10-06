---
name: fugue-startup
description: Reconstruct current programme state, identify active work, generate Initial Decor, and create a startup briefing for a new Fugue session.
---

# Fugue Startup

**Version: 1.1**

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

# Phase 2 - Discover Current Work

Using repository guidance:

Inspect:

```text
conversation_history/
docs/
tests/results/
```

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
State evidence explicitly.

---

# Phase 3 - Programme State Reconstruction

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

# Phase 4 - Generate Tranche Map

Create:

```text
.fugue/state/tranche-map.md
```

Purpose:

Render current programme position.

Example:

```text
HITL-3

[✓] Batch-J
[✓] Batch-K
[>] Batch-L
[ ] Batch-M
```

If a complete map cannot be determined:

Generate the best evidence-based partial view.

State uncertainty explicitly.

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

conversation_history/
docs/design/

The repository lifecycle model determines the authoritative destination.

---

# Current Initiative

Current active initiative.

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
4. A tranche map exists.
5. A new agent can immediately understand:
   - where they are,
   - what is active,
   - what matters,
   - what should happen next.

6. The lifecycle state of the current tranche has been identified.
7. Active programme records have been distinguished from ratified records.
8. Working state has been distinguished from authoritative programme records.

without requiring repository-specific explanation from the user.

---

# Changelog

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
