# Fugue DECOR Model

Version: 1.0

Purpose:
Defines the Fugue DECOR governance object.

This document is a reference model.
It is not a workflow.
It is not invoked directly.

Skills that create, consume, reconcile, validate, or close DECOR
records load and obey this model.

Current consumers:
- fugue-tranche-open
- fugue-reconcile
- future: fugue-verify
- future: fugue-closure


# 1. Definition
## DECOR

DECOR is the authoritative governance contract for a lifecycle scope.

A DECOR records:
```
Design
Extensions
Constraints
Opportunities
Risks
```

for the scope it governs.

A DECOR answers:
```
What are we trying to do?
What are we allowed to do?
What are we prohibited from doing?
What opportunities exist?
What risks have been recognised?
How will success be evaluated?
```

A DECOR is authoritative while active.

All governed work is interpreted against the active DECOR.

DECOR is declarative.

DECOR records intent,
constraints,
authorised growth,
and recognised risk.

DECOR does not record implementation detail.

---


# 2. DECOR Ownership

Every DECOR belongs to exactly one scope.

Possible scopes include:

```
Project
Branch
Theme
Tranche
```

A given project may determine it's maximum authoritative DECOR scope.

For some projects this may only be 'Tranche' is currently authoritative, should a project bring it's scope up, ther relative artefacts DECOR artefacts must be created and recorded

A DECOR must never belong ambiguously to multiple scopes.

Cross-scope references are citations only.

# 3. DECOR Structure

Each DECOR contains five sections.

### Design

Records intended outcomes.

Examples:
```
Objectives
Success criteria
Planned work streams
Architectural intent
```

### Extensions

Records authorised growth beyond inherited scope.

Examples:
```
New work streams
Additional goals
New implementation areas
```

An extension must identify its source:
```
Inherited
Discovered
Authorised
```
### Constraints

Records binding limitations.

Examples:
```
Standing pauses
Activation boundaries
Architectural restrictions
Governance requirements
Coverage-before-activation
```

Constraints remain in force until explicitly lifted.

### Opportunities

Records recognised but non-mandatory work.

Examples:
```
Future enhancements
Candidate investigations
Potential efficiencies
```

Opportunities are never closure obligations.

### Risks

Records recognised uncertainty.

Examples:
```
Known technical risks
Scope risks
Governance risks
Operational risks
Dependency risks
```

Risks remain visible until explicitly disposed.

#### Opportunity Vs Extension

Opportunity may exist without authority.

Extension exists only after authority.

# 4. DECOR States

A DECOR progresses through the following states.

## Draft

Definition exists.

Not authorised.

No governance force.

## Activated

Authorised for use.

Governance force applies.

Referenced by programme records.

## Active

Currently governs ongoing work.

All work items must reconcile against it.

## Reconciled

Every active DECOR element has received a disposition.

No unresolved item remains.

## Ratified

Reconciliation accepted by authority.

DECOR becomes protected.

## Archived

Historical record.

Immutable.

# 5. DECOR Lifecycle

Draft ↓ Activated ↓ Active ↓ Reconciled ↓ Ratified ↓ Archived

State transitions require evidence.

No state may be skipped.

# 6. DECOR Activation

Activation occurs through an authorised lifecycle transition.

For tranche DECORs:
```
fugue-tranche-open
```

creates the DECOR.

Activation authority is recorded in programme records.

After activation:
```
DECOR becomes authoritative.
```
# 7. DECOR Mutation

An active DECOR may evolve while its scope remains open.

Allowed changes:
```
Additional risks
Additional opportunities
Authorised extensions
Constraint changes authorised by governance
```

Prohibited:
```
Silent changes
Retrospective edits
Constraint removal without authority
History rewriting
```

Every mutation records:
```
What changed
Why
Authority
Evidence
```

# 8. DECOR Reconciliation

Reconciliation evaluates every active DECOR element.

No active element may be ignored.

Each item receives one DECOR disposition.

## DECOR Dispositions

Allowed dispositions:
```
RECORDED
PARTIAL
DEFERRED
REJECTED
SUPERSEDED
```

A reconciliation record must cite evidence.

# 9. DECOR Closure Rule

A DECOR cannot be considered reconciled until:
```
Every Design item has a disposition.

Every Extension has a disposition.

Every Constraint is confirmed, lifted,
or carried forward.

Every Opportunity is adopted,
deferred, or rejected.

Every Risk is accepted,
resolved, deferred, or carried forward.
```

No category may be omitted.

# 10. DECOR Relationship To Work

Work items do not define DECOR.

DECOR governs work items.

Every work item should reference:
```
Design Item
Extension
Constraint
Opportunity
Risk
```

that motivated its existence.

Work produces evidence.

Evidence updates DECOR disposition.

# 11. DECOR Relationship To Authority

Authority may:
```
Activate DECOR
Modify DECOR
Reconcile DECOR
Ratify DECOR
```

Authority does not bypass DECOR.

Authorised changes must still be recorded.

# 12. Anti-Hallucination Rules

DECOR records only:
```
Evidence
Authorised decisions
Declared scope
```

Never:
```
Invent Design items

Invent Constraints

Invent Risks

Invent Authority

Invent Reconciliation outcomes
```

Unknown is valid.

Unrecorded is valid.

Fabricated completeness is prohibited.
