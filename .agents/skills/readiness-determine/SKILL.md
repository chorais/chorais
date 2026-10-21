---
name: readiness-determine
description: evaluates whether a completed programme is ready to transition to its next intended state, such as a successor programme, operational deployment, promotion, or retirement. Unlike programme-determine, which assesses whether the programme achieved its objectives, readiness-determine assesses the suitability of moving forward by examining delivered capabilities, remaining debt, governance posture, inherited obligations, transition risks, and successor expectations. It produces an evidence-based readiness assessment and readiness status, but performs no authority act itself; its role is to inform a subsequent readiness or transition decision by recorded authority. It consumes the project roadmap (a Governance Core §8 Project Artefact) as optional, non-authoritative positioning context and surfaces roadmap divergences to authority without resolving them.
---

Fugue Skill Specification: readiness-determine

Skill Name: readiness-determine
 Version: v0.2
 Classification: Programme Governance
 State Impact: Read-Only
 Predecessors: programme-determine
 Successor: Completion Authority / Transition Authority

# Governance Core

This skill is bound by:

```text
fugue-governance/SKILL.md
```

Read before execution.

All Governance Core rules apply, including the Project Artefact rules
(§8): the project roadmap is positioning, never authority; Programme
Records take precedence over Project Artefacts; roadmap contradictions
are surfaced in the §5 format and never silently resolved.

# Purpose

The purpose of readiness-determine is to determine whether a completed programme is ready to transition into its intended successor state.

The skill evaluates:

Current State
vs
Target State


and reports:
- readiness
- gaps
- blockers
- risks
- evidence

This skill creates no authority.
This skill performs no transition.
This skill grants no approval.

It provides decision support to authority.

# Core Principle
## Readiness Is Not Completion

A programme may be:

COMPLETE


and simultaneously:

NOT READY


for its intended successor.

Completion and readiness are independent assessments.

# Target-State Model

The assessment always evaluates a declared target state.

Examples:

- ECOS Entry
- Production Adoption
- Operational Deployment
- Promotion
- Maintenance Transfer
- Repository Retirement


The target state must be explicitly identified before assessment begins.

## Roadmap Positioning Context

When a project roadmap exists (a Project Artefact, Governance Core §8),
its positioning of the target state — Current Strategic Understanding,
Programme Sequence, Programme Identities, Programme Boundaries, Strategic
Assumptions, Known Uncertainties — may be read as contextual expectations
only.

Positioning is not the declared target state. The declared target state
continues to originate from authority, the user, and programme materials.

Labelling rules:

- Every roadmap-derived item entering the Target-State Model, the gap
  register, or the authority brief is labelled `positioning-derived` and
  cited (`path + locator`).
- Positioning-derived items never become entry criteria or readiness
  conditions without confirmation at a charter or authority stage.
- Where positioning and programme records disagree, programme records
  take precedence (Governance Core §8) and the disagreement is surfaced
  in the §5 contradiction format.

# Inputs
## Programme Determination

Consume:

programme-determine output


including:

- Determination Result
- Programme Debt
- Outstanding Risks
- Capability Truth
- Governance Findings

## Programme Open Artefacts

Consume:
- programme-charter
- programme-completion-model
- programme-debt-register
- programme-map

## Target-State Definition

Consume:
- Target state
- Target expectations
- Target acceptance criteria


Examples:

- ECOS Entry Criteria
- Production Entry Criteria
- Readiness Conditions

## Project Roadmap (Optional Contextual Input)

Consume when present. Absence is not an error and never blocks
assessment; consumption is best-effort and absence-tolerant.

Resolution order:

1. the project-roadmap path defined by `.fugue/fugue-config.yaml`
2. `.fugue/project-roadmap.md`

The roadmap is a Project Artefact (Governance Core §8): positioning
only, never operational state. Open/closed programme status, current
tranche state, and current execution state must be resolved from
Programme Records, Working State, or Ratified Records — never from the
roadmap.

# Readiness Workflow

## Phase 1 – Load Current State

Determine:

- Current Programme Status
- Current Capability State
- Current Governance State
- Current Debt State


Use only recorded evidence.

## Phase 2 – Define Target State

Identify:

- Target State
- Target Capabilities
- Target Governance Expectations
- Target Debt Expectations
- Target Constraints


Create:
Target-State Model

Where the project roadmap exists, its positioning of the target state
(see Roadmap Positioning Context) may inform Target Capabilities, Target
Governance Expectations, and Target Constraints — every roadmap-derived
item labelled `positioning-derived` and cited (`path + locator`).

## Phase 3 – Project Roadmap Consultation

When the project roadmap exists, review it against the declared target
state. Consult:

- Current Strategic Understanding
- Programme Sequence
- Programme Identities
- Programme Boundaries
- Strategic Assumptions
- Known Uncertainties
- any recorded roadmap divergence records

Purpose: identify roadmap assumptions, uncertainties, and divergences
relevant to the target programme.

Classify every consultation finding into exactly one category:

```text
SUPPORTS TARGET STATE
REQUIRES CLARIFICATION
CONTRADICTS TARGET STATE
REQUIRES AUTHORITY DECISION
```

Unresolved programme-sequence questions, programme-boundary questions,
identity conflicts, and strategic contradictions that readiness analysis
cannot resolve from recorded evidence are classified
REQUIRES AUTHORITY DECISION and routed in Phase 7.

The consultation surfaces; it never resolves. It never amends the
roadmap. Contradictions between the roadmap and programme records are
recorded in the Governance Core §5 contradiction format.

If the roadmap is absent, record "no project roadmap consulted" and
continue; absence is not an error.

## Phase 4 – State Comparison

Compare:

Current State
↓
Target State


Classify each target requirement:

- SATISFIED
- PARTIALLY SATISFIED
- UNSATISFIED
- UNKNOWN

## Phase 5 – Readiness Gaps

Generate:

- Capability Gaps
- Governance Gaps
- Debt Gaps
- Evidence Gaps

Each gap must include:

- Requirement
- Current State
- Gap
- Recommended Owner

## Phase 6 – Readiness Risk Assessment

Identify:

- Transition Risks
- Operational Risks
- Governance Risks
- Unknowns

Do not create speculative risks.

Only record evidence-backed risks.

## Phase 7 – Authority Support Assessment

This phase exists solely to support authority.

Determine:

- What authority would need to accept
- What authority would need to waive
- What authority would need to defer


Examples:

- Routed Debt
- Known Constraints
- Outstanding Gaps
- Recorded Drift
- Roadmap Divergences (Phase 3, REQUIRES AUTHORITY DECISION)
- Roadmap Sequence, Boundary, or Identity Questions

The assessment never grants acceptance.

It identifies what authority would be asked to accept.

Roadmap consultation findings classified REQUIRES AUTHORITY DECISION are
routed into the authority brief under Authority Decisions Required. The
skill surfaces these issues; it may not resolve them.

# Readiness Classifications

Exactly one classification must be produced.

## READY
All target-state conditions satisfied.
No material blockers identified.

## READY_WITH_ACCEPTED_GAPS
Target state achievable if authority explicitly accepts identified gaps.
All gaps are known and documented.

## CONDITIONALLY_READY
Defined conditions remain outstanding.
Transition may proceed only if conditions are subsequently satisfied.

## NOT_READY
Material blockers exist.
Transition cannot be justified from evidence.

# Outputs


## readiness-determination.md

Contains:
- Target State
- Current State
- Gap Analysis
- Risk Assessment
- Readiness Classification
- Roadmap Consultation Result (positioning-derived; empty if no roadmap)

## readiness-gap-register.md

Contains:
- Requirement
- Current State
- Gap
- Owner
- Disposition

Roadmap-derived requirements are labelled `positioning-derived`.

## readiness-authority-brief.md

Human-readable briefing.

Contains:
- Readiness Result
- Critical Gaps
- Authority Decisions Required
- Roadmap Divergences Requiring Authority Decision
- Recommended Next Step

# Explicit Non-Goals

This skill never:

- determine programme completion
- grant readiness approval
- authorise transition
- open a successor programme
- close a programme
- create authority decisions
- amend the project roadmap
- perform roadmap reconciliation
- update roadmap status
- mutate any Project Artefact

# Relationship to Other Programme Skills

project-roadmap (Project Artefact, Governance Core §8)
    optional contextual input; consulted in Phase 3;
    positioning-derived only; never mutated

programme-open
    defines intended outcomes

↓

programme-determine
    assesses what happened

↓

readiness-determine
    assesses whether outcomes are
    sufficient for the intended target

↓

authority
    decides whether transition occurs

↓

programme-close
    archives the result

# Success Criteria

The skill succeeds when authority can answer:

Are we ready to enter the target state?
If not, why not?
If yes, what are we accepting?
without independently reconstructing the programme history.

It also succeeds when authority can answer:

Which roadmap assumptions, uncertainties, and divergences
touch the target state?

and receives them surfaced and routed — never resolved.

---

# Changelog

## v0.2 — Project Artefact (project-roadmap) integration (2026-10-15)

Implements Phase 3 of `PROJECT-ROADMAP-INTEGRATION-PROPOSAL.md`
(findings R4-a, R4-b) under Governance Core v1.1.

- Added the Governance Core binding section.
- Added the project roadmap as an optional, absence-tolerant contextual
  input (config-defined path first, `.fugue/project-roadmap.md`
  fallback).
- Added Roadmap Positioning Context rules: positioning-derived
  labelling, citation, and the no-upgrade-without-charter-confirmation
  rule.
- Added Phase 3 — Project Roadmap Consultation with the four finding
  categories (Supports / Requires clarification / Contradicts / Requires
  authority decision); later phases renumbered (4–7).
- Routed unresolved roadmap divergences into the authority brief under
  Authority Decisions Required; outputs updated accordingly.
- Added explicit roadmap non-goals: no amendment, no reconciliation, no
  status updates, no mutation of any Project Artefact.

First changelog entry; v0.1 (Draft) predates it.
