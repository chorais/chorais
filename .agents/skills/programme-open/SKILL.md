---
name: programme-open
description: programme-open establishes a new programme before any tranche work begins. It combines repository discovery with a high-level user interview to identify inherited obligations, constraints, deferred work, and successor expectations from the historical record, then captures the programme's purpose, intended outcomes, acceptance criteria, and completion conditions. The skill creates the programme's governing artefacts, including the programme charter, completion model, debt register, programme map, and initial tranche map, providing the foundation that future startup, tranche, determination, and closure activities consume throughout the programme lifecycle.
---

# Fugue Skill Specification: programme-open

**Skill Name:** `programme-open`  
**Version:** v0.1 (Draft)  
**Classification:** Programme Governance  
**State Impact:** Mutating  
**Predecessor:** fugue-initialise  
**Successors:** fugue-startup, fugue-tranche-open

---

> **Programme state domains (ADR-GOV-CLARIFICATION-01, 2026-11-04):** every governed programme owns a dedicated state domain `.fugue/state/<programme-id>/`. The `.fugue/state/` output paths in this skill (programme-inputs.md, tranche-map.md, programme-open-report.md) are created within the opening programme's state domain — e.g. `.fugue/state/<programme-id>/programme-inputs.md` — not at the `.fugue/state/` root.

---

# Purpose

The purpose of `programme-open` is to establish a programme before any tranche activity occurs.

A programme defines:

- why work will be undertaken
- what outcomes are expected
- how completion will eventually be evaluated
- what inherited obligations already exist
- what high-level execution topology is anticipated

The skill does not create implementation work.

The skill does not open a tranche.

The skill establishes the programme contract that future tranche, determination, and closure activities consume.

---

# Lifecycle Position

```text
Programme Open
    ↓
Programme Startup
    ↓
Tranche Open
    ↓
Execution
    ↓
Reconciliation
    ↓
Ratification
    ↓
Tranche Closure
    ↓
Programme Determine
    ↓
Programme Completion Authority
    ↓
Programme Close
```

---

# Governance Core

This skill is bound by:

```text
fugue-governance/SKILL.md
```

Read before execution.

All Governance Core rules apply.

---

# Core Principles

## Programme Before Tranches

Programmes create context.

Tranches execute within that context.

A tranche may not redefine programme intent.

---

## Evidence Before Assumption

Inherited obligations, deferred work, standing pauses, and successor expectations must be discovered from repository evidence before user interview begins.

---

## High-Level First

Programme Open defines:

- purpose
- outcomes
- success
- direction

It does not define implementation details.

Implementation belongs to tranches.

---

## Completion Defined Up Front

Programme completion must be definable from information created during Programme Open.

Future Programme Determine activities must not reconstruct programme intent archaeologically where Programme Open could have captured it directly.

---

# Workflow

Perform phases in order.

Never skip a phase.

---

# Phase 1 - Load Repository Context

Read:

```text
.fugue/codebase-guide.md
.fugue/repository-map.md
.fugue/fugue-config.yaml
```

Understand:

- repository structure
- history root
- programme conventions
- governance conventions
- protected areas

---

# Phase 2 - Historical Discovery

Scan:

```text
History Root
docs/
governance/
ADR records
programme closure records
programme determination records
successor inputs
roadmaps
```

Identify:

- inherited debt
- inherited pauses
- inherited constraints
- inherited successor obligations
- deferred work routed to this programme
- readiness expectations
- completion expectations

Every discovered item must cite source evidence.

Do not invent inherited obligations.

---

# Phase 3 - Programme Inputs Report

Create:

```text
.fugue/state/programme-inputs.md
```

Contents:

## Inherited Debt

Items explicitly routed to this programme.

## Inherited Constraints

Standing limitations or restrictions.

## Inherited Pauses

Recorded pauses still in force.

## Inherited Expectations

Forward-looking obligations.

## Inherited Successor Inputs

Material handed forward by previous programmes.

Each item must contain:

- source
- rationale
- evidence citation

No disposition is applied yet.

This is a discovery artefact.

---

# Phase 4 - Programme Interview

Conduct a high-level programme interview.

Capture:

## Identity

- programme id
- programme name
- programme type

---

## Programme Purpose

Answer:

> Why does this programme exist?

---

## Intended Outcomes

Answer:

> What should exist when the programme completes?

Outcomes should be capability-oriented.

---

## Major Constraints

Capture:

- exclusions
- protected areas
- known boundaries
- inherited restrictions

---

## Successor Expectation

Capture:

What follows programme completion?

Examples:

```text
Another programme

Operational deployment

Maintenance

Retirement
```

---

# Phase 5 - Completion Model Definition

Define:

## Programme Objective

Single primary objective.

---

## Programme Outcomes

Concrete outcomes expected at completion.

---

## Programme Acceptance Criteria

High-level evidence requirements demonstrating success.

Examples:

```text
Capability demonstrated

Debt dispositioned

Governance integrated

Readiness evaluated
```

Not implementation-level requirements.

---

## Programme Completion Conditions

Conditions that Programme Determine will later evaluate.

Status at programme opening:

```text
UNSATISFIED
```

for all conditions.

---

# Phase 6 - Programme Summary

Generate a concise programme summary.

The summary must be user-friendly.

The user should not need to read generated artefacts to understand:

- programme purpose
- expected outcomes
- inherited obligations
- success criteria
- successor expectations

Example:

```text
Programme: ECOS

Purpose:
Create a governed distributed cognition
environment building on HITL-3.

Inherited Inputs:
- CLI Mode B routing
- ADR-RX-01 standing pause

Expected Outcomes:
- distributed execution
- operator workflow
- provider abstraction

Success Criteria:
- outcomes demonstrated
- inherited obligations dispositioned
- readiness evaluated
```

---

# Phase 7 - User Confirmation

Request confirmation of the programme summary.

This is a high-level design confirmation.

The user is confirming:

```text
Intent

Direction

Success Criteria

Programme Shape
```

The user is not approving implementation details.

If substantial changes are requested:

Return to Phase 4.

---

# Phase 8 - Create Programme Artefacts

Create:

```text
History Root/<PROGRAMME_ID>/
```

and generate:

### programme-charter.md

Programme purpose, outcomes, constraints, and successor direction.

---

### programme-completion-model.md

Programme objective.

Programme outcomes.

Acceptance criteria.

Completion conditions.

---

### programme-debt-register.md

Accepted inherited debt.

Routing model.

Debt ownership expectations.

---

### programme-map.md

Programme identity and topology.

Example:

```text
Programme:
ECOS

Status:
OPEN

Expected Tranches:
E1
E2
E3
E4
```

---

# Phase 9 - Generate Tranche Map

Create:

```text
.fugue/state/tranche-map.md
```

The tranche map is derived from:

```text
programme-map.md
```

It represents expected tranche topology.

This is an operational artefact.

It may evolve during programme execution.

It is not a completion artefact.

---

# Phase 10 - Generate Programme-Open Report

Create:

```text
.fugue/state/programme-open-report.md
```

Contents:

- evidence sources
- inherited discoveries
- interview summary
- completion model
- generated artefacts
- confidence assessment
- uncertainties

---

# Phase 11 - Present Briefing

Present a concise briefing.

Include:

- programme identity
- purpose
- inherited obligations
- expected outcomes
- tranche topology
- next recommended action

Refer users to generated artefacts for detail.

---

# Outputs

## Working State

```text
.fugue/state/programme-inputs.md
.fugue/state/tranche-map.md
.fugue/state/programme-open-report.md
```

---

## Programme Records

```text
History Root/<PROGRAMME_ID>/

programme-charter.md
programme-completion-model.md
programme-debt-register.md
programme-map.md
```

---

# Relationship To Other Skills

## fugue-startup

Consumes:

```text
programme-map.md
tranche-map.md
programme-charter.md
programme-debt-register.md
```

Startup reconstructs current position.

Startup does not own programme topology.

---

## fugue-tranche-open

Consumes:

```text
programme-charter.md
programme-completion-model.md
programme-debt-register.md
```

Programme context must inform tranche chartering.

---

## programme-determine

Consumes:

```text
programme-charter.md
programme-completion-model.md
programme-map.md
programme-debt-register.md
```

Programme Determine evaluates programme reality against Programme Open commitments.

---

# Explicit Non-Goals

This skill never:

- opens a tranche
- authorises implementation
- creates implementation plans
- performs reconciliation
- performs ratification
- performs closure
- performs determination

---

# Success Criteria

The skill succeeds when:

A future Programme Determine can answer:

- Why did this programme exist?
- What outcomes were expected?
- What success looked like?
- What obligations were inherited?
- What tranches belonged to it?
- What completion conditions were defined?

without reconstructing those answers from historical records alone.

---

# Provenance

Derived from:

- HITL-3 Programme Completion Determination
- History Root Canonicalisation
- Programme Governance Evolution discussions

The skill addresses gaps observed during historical reconstruction of a completed programme and is intended to make future Programme Determine activities evidence-driven rather than archaeological.
