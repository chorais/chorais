# Fugue Execution Model

Version: 1.1

Purpose:
Defines how authorised work progresses from Work Unit
authorisation through implementation, validation,
evidence generation, and completion.

This document is a reference model.

It is not a governance model.
It does not define authority.
It does not define scope.

Authority comes from the Governance Core.
Scope comes from the Charter, DECOR, and Work Model.

The Execution Model defines how authorised work is executed.

Current consumers:

- Active work sessions
- Work Unit execution
- fugue-reconcile
- future: fugue-verify
- future: fugue-closure

# 1. Execution Principles
### Authorised Work Only

Execution may only proceed under an authorised Work Unit.

No execution may occur based solely upon:
```
Inference

Expectation

Historical behaviour

Unrecorded authority
```

The Work Unit is the execution authority boundary.

---

### Minimum Authorised Blast Radius

Execution proceeds under the principle of minimum authorised blast radius.

Existing accepted behaviour must be preserved unless modification is:
```
Explicitly authorised

Required by the Work Unit

Required to resolve a recorded contradiction

Required to address a recorded future concern
```

Execution should prefer:
```
Retrofit
over
Rewrite

Reuse
over
Duplication

Localised change
over
Wide-surface change
```

unless contrary authority has been granted.

---

### Evidence Over Momentum

Execution momentum never overrides evidence requirements.

A work item may legitimately conclude:
```
Blocked
Deferred
Rejected
```

if evidence does not support safe execution.

Saying "not yet proven" is acceptable.

### Fail Closed

Execution defaults to safe failure.

When uncertainty exists:
```
Pause-and-Ask
```

takes precedence over speculative implementation.

# 2. Execution Lifecycle

Execution states remain minimal.

The lifecycle is:
```
Draft
↓
Authorised
↓
Active
↓
Complete
↓
Reconciled
```

Execution stages are descriptive rather than stateful.

Typical execution progression:
```
Evidence Recovery
↓
Decision Discovery
↓
Authority Resolution
↓
Implementation Planning
↓
Implementation
↓
Validation
↓
Evidence Capture
↓
Completion
```

A work item may pause at any point.

A pause does not change work-unit state.

# 3. Evidence Discipline

Execution claims must be evidence-backed.

Evidence must demonstrate:
```
What was changed
Why it was changed
What effect occurred
What evidence supports the claim
```

Uncited execution claims are invalid.

### Execution Evidence Sessions

Execution may include dedicated evidence sessions.

Evidence sessions exist to:

- recover evidence
- verify citations and locators
- map execution surfaces
- capture validation outputs
- update evidence records
- prepare reconciliation artefacts

Evidence sessions may occur:

- before implementation
- during implementation
- after validation

Evidence sessions are implementation-supporting activities and may legitimately produce no code changes.

Where evidence sessions occur, their outputs must be recorded using the normal evidence discipline of the Work Model.


## Validation Evidence

Validation evidence demonstrates that intended behaviour functions correctly.

Examples:

### Unit Validation

Demonstrates isolated correctness.
```
Function
Module
Class
Contract
```
---

### Golden Validation

Demonstrates accepted behaviour remains accepted.

Known-good inputs continue producing accepted outputs.

---

### Dark Validation

Demonstrates failure paths remain correctly enforced.

Examples:
```
Rejected execution
Governance refusal
Validation failure
Safety boundary enforcement
```

Dark testing validates what must not occur.

---

## Regression Evidence

Regression evidence demonstrates previously accepted behaviour remains valid.

Regression scope must be:
```
Declared
Justified
Recorded
```

The execution model does not mandate a full-suite run.

Projects decide the appropriate regression scope.

Basis-election disclosure: designating primary vs secondary
validation bases, or electing not to re-run an available
cross-check suite, is disclosed with its reasons.

---

## Validation Domains

Projects may additionally employ:
```
Replay Validation
Rollback Validation
Provider Validation
Performance Validation
Governance Validation
Safety Validation
```

Only domains relevant to the work must be executed.

Unused domains require no evidence.

## Behavioural Difference Evidence

Behavioural Difference Evidence demonstrates the observable change created by execution.

It answers:
```
What changed?
How was behaviour different?
Why was the change necessary?
```

Examples:
```
Previously absent, now present
Previously allowed, now rejected
Previously ungoverned, now governed
Previously manual, now automated
```

No-op implementations should be explicitly identified and surfaced.

---

# 4. Validation Gates

Execution must not claim completion before passing applicable validation gates.

The execution model defines the existence of validation gates.

Projects define which gates apply.

Examples:
```
Regression
Rollback
Determinism
Governance
Provider
Safety
Performance
```

Applicable gates must be:
```
Declared
Executed
Evidenced
```

before completion may be claimed.

## Live-Evidence Gating

Environment-gated live evidence uses a declared live-evidence
gate: a reachability probe decides execute or
skip-with-disclosure; property assertions are made on the live
payload; any non-executed skip path is disclosed.
Live-crossing response content is persisted as an artefact when
the evidence grade requires it.

# 5. Pause Conditions

Execution must pause when a boundary is said to be crossed or activated:
|Boundary Type|Activator|
|--------|-----|
|Authority|Required authority is absent.|
|Evidence|Evidence is insufficient to determine correctness.|
|Scope | Execution would exceed authorised scope.|
|Behavioural-Effect| A change produces behavioural effects beyond currently authorised expectations.|
|Contradiction| Authoritative sources disagree.|
|Specification| Requirements cannot be established with sufficient confidence.|
|Safety| Execution may degrade accepted behaviour without sufficient validation.|



When a pause is triggered:
```
Record
Disclose
Seek authority
```

Never silently proceed.


# 6. Session Recording

Session logs are reconstruction artefacts.

Their purpose is to permit a future operator to reconstruct:
```
Why work occurred
What decisions mattered
Why those decisions were taken
What evidence supported them
```

Session logs are not implementation journals.

---

###  Record

Examples:
```
Work Unit creation
Authority decisions
Open Decision resolution
State transitions
Evidence milestones
Constraint triggers
Pause-and-Ask invocations
Reconciliation outcomes
```
---

### Do Not Record

Examples:
```
Every code edit
Every file modification
Routine refactors
Intermediate implementation thoughts
```

unless explicitly required by the Work Unit.

---

### Principle

A competent future operator should be able to understand, for any given tranche and work unit:
```
What happened
Why it happened
What mattered
```

without reading the entire code diff.

# 7. Completion

Completion means more than implementation.

A Work Unit may only move to COMPLETE when:
```
Expected outputs exist
Evidence exists
Validation has passed
Applicable gates have passed
Remaining risks are disclosed
Mutation rules were followed
Future concerns are dispositioned
```

Open decisions are either:

- resolved,
- explicitly deferred,
- or recorded as non-gating.

An unresolved decision may remain open if:

- it does not block expected outputs,
- it does not violate authority boundaries,
- it does not invalidate validation evidence,
- and its status is explicitly recorded.

Gating decisions must be resolved before
completion may be claimed.

### Mutation Discipline

Completion requires confirmation that authorised mutation rules were obeyed.

Examples:
```
No duplication introduced
Existing mechanisms reused where appropriate
Merge-before-create rules followed
Blast radius minimised
Authorised implementation boundaries honoured
```

where required by authority.

### Future Concerns

Execution may identify:
```
Future work
Weaknesses
Enhancements
Potential risks
```

These must be:
```
Resolved
Deferred
Recorded
```

Future concerns must not disappear silently.

Deferred concerns should be recorded in:
```
.fugue/future-concerns.md
```

or the project's authorised successor mechanism.

# 8. Relationship To Reconciliation

Execution does not reconcile itself.

Execution produces:
```
Outputs
Evidence
Validation
Risk disposition
```

Reconciliation consumes those artefacts.

---

### Separation Principle

Execution may declare:
```
COMPLETE
```

Execution must never self-declare:
```
RECONCILED
RATIFIED
CLOSED
```

Those are reconciliation and governance actions.

# 9. Anti-Hallucination Rules

Execution records only:
```
Observed behaviour
Implemented changes
Authorised decisions
Validated outcomes
Recorded evidence
```

Never:
```
Invent successful validation
Invent evidence
Invent authority
Invent completion
Invent reconciliation outcomes
```

Unknown remains valid.

Incomplete remains valid.

Blocked remains valid.

Fabricated completeness is prohibited.


# 10. Capability Assessment Model

A specific work unit may request a capability assessment of the work to date of the tranche - this usually happens just before 
```fugue-reconcile```
and is a REQUIRED input to ```fugue-reconcile``` for any tranche that implements code.

Purpose

Assess capability outcomes arising from executed tranche work.

Capability assessment is an evidence activity.

Capability assessment is not:

- implementation
- design
- reconciliation
- ratification
- closure
- authority creation
- scope creation

Capability assessment discovers.

It does not decide.

Outputs

- capability status
- capability gaps
- capability limitations
- capability unknowns
- successor considerations
- closure-readiness observations

Capability assessment may not:

- authorise new work
- expand tranche scope
- create work units
- create successor tranches
- alter closure criteria
- modify DECOR
- modify authority

All discovered gaps remain evidence until consumed by later governance activities.

---
