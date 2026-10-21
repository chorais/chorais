# Artefact Responsibility Model

**Version:** v0.1 (Draft)  
**Classification:** Fugue Governance Reference Model

---

# Purpose

The Artefact Responsibility Model defines ownership, stewardship, consumption, and lifecycle responsibilities for governance artefacts created by Fugue skills.

Each artefact must have:

- a single creator
- a defined steward
- known consumers
- a defined lifecycle

The model prevents responsibility duplication between Programme, Startup, Tranche, Determination, and Closure activities.

---

# Governance Principles

## Single Creator

Every artefact has exactly one authoritative creator.

Multiple skills may consume or validate an artefact.

Only the owning skill defines its structure and intent.

---

## Stewardship Differs From Creation

Creation and maintenance may be different responsibilities.

Example:

```text
programme-open
    creates tranche-map

fugue-startup
    maintains and validates tranche-map
```

---

## Programme Before Tranche

Programme artefacts define context.

Tranche artefacts operate within that context.

Programme artefacts may constrain tranche execution.

Tranche artefacts may not redefine programme intent.

---

## Historical Preservation

Programme and tranche artefacts remain valuable after execution.

Closure activities archive artefacts rather than replacing them.

---

# Programme-Level Artefacts

## programme-charter.md

### Purpose

Defines:

- programme identity
- purpose
- intended outcomes
- scope boundaries
- successor expectations

### Created By

```text
programme-open
```

### Steward

```text
programme governance lifecycle
```

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-determine
programme-close
```

### Archived By

```text
programme-close
```

---

## programme-completion-model.md

### Purpose

Defines:

- programme objective
- programme outcomes
- acceptance criteria
- completion conditions

### Created By

```text
programme-open
```

### Steward

```text
programme governance lifecycle
```

### Consumed By

```text
fugue-tranche-open
programme-determine
readiness-determine
programme-close
```

### Archived By

```text
programme-close
```

---

## programme-inputs.md

### Purpose

Records inherited:

- debt
- constraints
- pauses
- expectations
- successor inputs

Discovered from History Root.

### Created By

```text
programme-open
```

### Steward

```text
immutable record
```

### Consumed By

```text
fugue-tranche-open
programme-determine
readiness-determine
```

### Archived By

```text
programme-close
```

---

## programme-debt-register.md

### Purpose

Records programme-owned debt.

Contains:

- accepted debt
- debt ownership
- routing expectations

### Created By

```text
programme-open
```

### Steward

```text
programme execution
```

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-determine
readiness-determine
programme-close
```

### Archived By

```text
programme-close
```

---

## programme-map.md

### Purpose

Defines:

- programme identity
- lifecycle state
- expected tranche topology

Example:

```text
Programme:
ECOS

Expected Tranches:
E1
E2
E3
E4
```

### Created By

```text
programme-open
```

### Steward

```text
programme governance lifecycle
```

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-close
```

### Archived By

```text
programme-close
```

---

## programme-summary.md

### Purpose

Human-readable programme summary.

Provides:

- purpose
- outcomes
- inherited obligations
- success criteria

### Created By

```text
programme-open
```

### Steward

```text
immutable snapshot
```

### Consumed By

```text
users
programme-determine
programme-close
```

### Archived By

```text
programme-close
```

---

# Startup Artefacts

## initial-decor.md

### Purpose

Current working-session context.

Contains:

- programme context
- current tranche
- open decisions
- active risks
- execution guidance

### Created By

```text
fugue-startup
```

### Steward

```text
startup lifecycle
```

### Consumed By

```text
fugue-tranche-open
execution activities
```

---

## startup-report.md

### Purpose

Evidence-backed reconstruction of current state.

### Created By

```text
fugue-startup
```

### Consumed By

```text
users
subsequent governance activities
```

---

# Shared Operational Artefacts

## tranche-map.md

### Purpose

Operational execution view of programme progress.

Examples:

```text
[✓] E1
[✓] E2
[>] E3
[ ] E4
```

### Created By

```text
programme-open
```

### Steward

```text
fugue-startup
```

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-close
```

### Archived By

```text
programme-close
```

---

# Tranche Artefacts

## tranche-charter.md

### Purpose

Defines tranche mandate.

### Created By

```text
fugue-tranche-open
```

### Consumed By

```text
execution
reconciliation
ratification
tranche-close
```

---

## decor.md

### Purpose

Defines tranche:

- decisions
- constraints
- opportunities
- risks

Including programme inheritance where applicable.

### Created By

```text
fugue-tranche-open
```

### Consumed By

```text
execution
reconciliation
ratification
```

---

## successor-inputs.md

### Purpose

Carries tranche findings forward.

### Created By

```text
tranche-close
```

### Consumed By

```text
future tranches
programme-determine
programme-open (future programmes)
```

---

# Programme Determination Artefacts

## programme-determination.md

### Purpose

Evaluates programme reality against programme commitments.

Answers:

```text
Did the programme succeed?
```

### Created By

```text
programme-determine
```

### Consumed By

```text
completion authority
readiness-determine
programme-close
```

### Archived By

```text
programme-close
```

---

# Readiness Artefacts

## readiness-determination.md

### Purpose

Evaluates transition readiness.

Answers:

```text
What should happen next?
```

Examples:

```text
Ready for ECOS

Ready for Production

Not Yet Ready
```

### Created By

```text
readiness-determine
```

### Consumed By

```text
authority activities
programme-close
successor programmes
```

### Archived By

```text
programme-close
```

---

# Closure Artefacts

## programme-closure-record.md

### Purpose

Records official programme retirement.

### Created By

```text
programme-close
```

### Consumed By

```text
future programmes
historical analysis
```

---

## programme-state/

### Purpose

Frozen archive of active programme artefacts.

### Created By

```text
programme-close
```

### Contains

```text
programme-charter
programme-completion-model
programme-inputs
programme-debt-register
programme-map
tranche-map
programme-summary
```

---

# Ownership Summary

| Artefact | Creator | Steward | Primary Consumers |
|-----------|----------|----------|-------------------|
| programme-charter | programme-open | Programme | startup, tranche-open |
| programme-completion-model | programme-open | Programme | determine, readiness |
| programme-inputs | programme-open | Immutable | tranche-open |
| programme-debt-register | programme-open | Programme | startup, determine |
| programme-map | programme-open | Programme | startup |
| programme-summary | programme-open | Immutable | users |
| tranche-map | programme-open | startup | tranche-open |
| initial-decor | startup | startup | tranche-open |
| startup-report | startup | startup | users |
| tranche-charter | tranche-open | tranche | execution |
| decor | tranche-open | tranche | execution |
| successor-inputs | tranche-close | immutable | future work |
| programme-determination | programme-determine | immutable | authority |
| readiness-determination | readiness-determine | immutable | authority |
| programme-closure-record | programme-close | immutable | history |

---

# Provenance

Derived from:

- Programme Governance Layer Design
- HITL-3 Programme Completion Determination
- History Root Canonicalisation
- Programme Open / Determine / Close Lifecycle Design

This model defines artefact ownership and consumption boundaries across the Programme, Startup, Tranche, Determination, Readiness, and Closure governance layers.
