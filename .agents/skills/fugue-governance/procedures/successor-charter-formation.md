# Successor Charter Formation Procedure

Version: 1.0

## Purpose

Produce a draft successor-tranche charter from completed tranche evidence.

This procedure exists to close the successor-charter formation gap identified by the Batch N → Batch O transition.

The objective is to ensure that every tranche closure leaves behind:

- successor inputs
- successor rationale
- successor intent
- successor boundaries

rather than only successor recommendations.

This procedure produces a draft charter.

It does not approve a successor tranche.

It does not authorise opening.

It does not create new authority.

Approval remains a separate human authority decision.

---

# Core Principle

Closure explains:

"What happened?"

Successor charter formation proposes:

"What should happen next?"

These are related but distinct activities.

The successor charter must be derived from evidence.

It must never be speculative.

---

# Trigger

Execute during tranche closure after:

- reconciliation
- ratification
- capability assessment

and after:

- closure-record generation
- successor-input generation

but before final closure verification.

Recommended insertion point:

```text
fugue-tranche-closure

Phase 9
Successor Inputs

↓

Successor Charter Formation

↓

Phase 10
Historical Closure Record
```

---

# Inputs

Required.

## Tranche Inputs

- closure-record.md
- reconciliation-report.md
- ratification-record.md
- capability-assessment.md
- SUCCESSOR_INPUTS.md

## Governance Inputs

- DECOR.md
- session-log.md
- active-tranche.md

## Optional Inputs

- methodology review
- foundations records
- accepted contracts
- roadmap artefacts

---

# Evidence Rules

The charter must be evidence-derived.

Every recommendation must originate from at least one of:

- capability gap
- deferred item
- routed item
- authority decision
- open programme concern
- closure recommendation

The charter may not introduce:

- new programme goals
- unrecorded requirements
- speculative capabilities
- personal preferences

without explicit authority.

---

# Output

Generate:

```text
SUCCESSOR_TRANCHE_CHARTER.md
```

Location:

```text
history root/<BRANCH>/<CURRENT_TRANCHE>/
```

The charter belongs to the predecessor tranche.

It is successor planning evidence.

It is not yet a successor programme record.

---

# Output Status

The generated charter must contain:

```text
Status: DRAFT
```

and:

```text
Authority: NOT APPROVED
```

The charter remains draft material until explicitly approved.

---

# Required Sections

## 1. Charter Status

Record:

- status
- creation source
- originating tranche
- creation date

Example:

```text
Status:
DRAFT

Origin:
Generated from Batch N closure evidence

Authority:
NOT APPROVED
```

---

## 2. Proposed Successor Identity

Provide:

- proposed tranche identifier
- proposed tranche name

If unknown:

```text
TBD BY AUTHORITY
```

must be recorded.

Never invent identities.

---

## 3. Strategic Objective

Answer:

```text
What programme problem
should the successor solve?
```

One paragraph.

Evidence-derived.

No implementation language.

---

## 4. Capability Objective

Answer:

```text
What capability gap
should the successor close?
```

Required.

The capability objective must be traceable to:

- capability assessment
- successor inputs

---

## 5. Evidence Basis

List evidence sources.

Required categories:

- capability findings
- deferred work
- routed work
- authority decisions
- closure findings

Every successor objective must trace to evidence.

---

## 6. Proposed Scope

List:

```text
IN SCOPE
```

items.

Only include items supported by evidence.

---

## 7. Proposed Non-Goals

List:

```text
OUT OF SCOPE
```

items.

Include:

- standing pauses
- excluded streams
- deferred authority domains

where applicable.

---

## 8. Authority Requirements

Identify:

```text
Authority Required

Authority Already Present

Authority Missing
```

The charter must never assume authority.

Unknown authority remains unknown.

---

## 9. Entry Preconditions

Identify:

- technical preconditions
- governance preconditions
- capability preconditions

Classify each:

```text
MET

UNMET

UNKNOWN
```

No automatic conversion is allowed.

---

## 10. Candidate Work Streams

Propose candidate work streams.

These are recommendations only.

They are not approved work units.

Format:

```text
Candidate Stream

Purpose

Evidence Basis
```

---

## 11. Success Criteria

Define:

```text
Strategic Success

Capability Success
```

Success criteria must be measurable.

Success criteria must not assume implementation details.

---

## 12. Deferred Work Consumed

Record which deferred items are intended to be absorbed.

Each item must include:

- source
- rationale
- expected destination

---

## 13. Risks

Record:

- authority risks
- capability risks
- dependency risks
- governance risks

Only evidence-backed risks may be listed.

---

## 14. Recommended DECOR Seed

Provide:

- proposed DECOR anchor
- proposed mandate summary
- proposed routing themes

This section is advisory only.

The opening DECOR remains a separate artefact.

---

# Explicit Prohibitions

The procedure must not:

- approve a successor
- open a successor
- allocate authority
- create commitments
- create mandatory work units
- create implementation plans
- create schedules
- create deadlines
- create architecture decisions

These remain separate authority actions.

---

# Confidence Assessment

A confidence assessment must be included.

Sources:

## Tier 1

Explicit approved successor charter inputs.

## Tier 2

Closure evidence.

## Tier 3

Indirect documentary substitutes.

The confidence assessment must follow existing Fugue confidence discipline.

---

# Approval Model

Possible outcomes:

```text
APPROVED

APPROVED WITH AMENDMENTS

REJECTED

SUPERSEDED
```

Only a human authority may assign one of these states.

The procedure itself always produces:

```text
DRAFT
```

---

# Success Definition

The procedure succeeds when a future tranche opening can answer:

- Why does this tranche exist?
- What capability gap does it address?
- What evidence justifies it?
- What authority is required?
- What does success look like?

without reconstructing the mandate from:

- closure records
- capability assessments
- successor inputs
- roadmap fragments

during tranche opening.

If opening still requires mandate reconstruction, successor-charter formation is incomplete.
