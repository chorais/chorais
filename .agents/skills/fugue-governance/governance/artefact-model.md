# Fugue Artefact Model

**Version:** v0.1 (Draft)  
**Classification:** Governance Reference Model

---

# Purpose

The Fugue Artefact Model defines the governance artefacts used throughout the programme and tranche lifecycle.

It establishes:

- artefact ownership
- artefact consumers
- artefact lifecycle
- archive behaviour
- governance responsibilities

The objective is to ensure that every artefact has:

- a single creator
- a defined purpose
- known consumers
- a defined archival destination

No artefact should exist without an owning governance activity.

---

# Governance Layers

Fugue governance operates across three layers:

```text
Programme Governance

    ↓

Tranche Governance

    ↓

Working Session Governance
```

Artefacts belong to one or more layers.

---

# Artefact Classification

## Programme Artefacts

Programme artefacts define why work exists.

They establish:

- programme direction
- programme outcomes
- completion criteria
- inherited obligations
- programme topology

Programme artefacts are created by:

```text
programme-open
```

---

## Tranche Artefacts

Tranche artefacts define what a tranche will execute.

They establish:

- tranche purpose
- tranche scope
- tranche authority
- tranche constraints

Tranche artefacts are created by:

```text
fugue-tranche-open
```

---

## Working State Artefacts

Working state artefacts provide session context.

They establish:

- current position
- current state
- current risks
- current recommendations

Working state artefacts are created by:

```text
fugue-startup
```

---

## Historical Artefacts

Historical artefacts preserve governance truth.

They establish:

- what happened
- why it happened
- what was learned
- what remains

Historical artefacts reside within:

```text
History Root
```

---

# Programme Artefacts

## programme-charter.md

### Purpose

Defines programme identity and purpose.

### Created By

```text
programme-open
```

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-determine
programme-close
```

### Lifecycle

```text
Created:
Programme Open

Active:
Programme Execution

Archived:
Programme Close
```

---

## programme-completion-model.md

### Purpose

Defines programme success.

Contains:

- objective
- outcomes
- acceptance criteria
- completion conditions

### Created By

```text
programme-open
```

### Consumed By

```text
programme-determine
programme-completion-authority
readiness-determine
```

### Lifecycle

```text
Created:
Programme Open

Evaluated:
Programme Determine

Archived:
Programme Close
```

---

## programme-inputs.md

### Purpose

Records inherited programme obligations.

Contains:

- inherited debt
- inherited constraints
- inherited pauses
- inherited successor expectations
- inherited readiness requirements

### Created By

```text
programme-open
```

### Consumed By

```text
fugue-tranche-open
programme-determine
```

### Lifecycle

```text
Snapshot

Immutable after creation
```

---

## programme-debt-register.md

### Purpose

Records programme-owned debt.

Contains:

- accepted debt
- routing decisions
- ownership expectations

### Created By

```text
programme-open
```

### Maintained By

Active programme governance.

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-determine
programme-close
```

---

## programme-map.md

### Purpose

Defines programme topology.

Contains:

- programme identity
- programme state
- expected tranche structure
- successor expectations

### Created By

```text
programme-open
```

### Consumed By

```text
fugue-startup
programme-close
```

---

## programme-summary.md

### Purpose

Human-readable programme definition.

Provides:

- purpose
- expected outcomes
- inherited obligations
- success criteria
- successor direction

### Created By

```text
programme-open
```

### Consumed By

```text
programme participants
programme reviewers
future operators
```

### Lifecycle

```text
Frozen at programme creation
```

---

# Tranche Artefacts

## tranche-map.md

### Purpose

Operational execution topology.

Represents:

- tranche sequence
- tranche status
- current position

### Created By

```text
programme-open
```

### Maintained By

```text
fugue-startup
```

### Consumed By

```text
fugue-startup
fugue-tranche-open
programme-close
```

### Lifecycle

```text
Operational during programme execution

Archived at programme close
```

---

## Tranche Charter

### Purpose

Defines tranche purpose and authority.

### Created By

```text
fugue-tranche-open
```

### Consumed By

```text
execution
reconciliation
ratification
closure
```

---

## Tranche DECOR

### Purpose

Defines tranche governance context.

Contains:

- tranche constraints
- tranche opportunities
- tranche risks
- tranche programme alignment

### Created By

```text
fugue-tranche-open
```

### Consumed By

```text
execution activities
reconciliation
ratification
```

---

# Working State Artefacts

## initial-decor.md

### Purpose

Session execution context.

### Created By

```text
fugue-startup
```

### Consumed By

```text
all subsequent tranche activities
```

---

## startup-report.md

### Purpose

State reconstruction report.

### Created By

```text
fugue-startup
```

### Consumed By

```text
operators
governance activities
```

---

# Determination Artefacts

## Programme Determination

### Purpose

Evaluates programme success.

Answers:

```text
Did the programme achieve
what it set out to achieve?
```

### Created By

```text
programme-determine
```

### Consumed By

```text
programme completion authority
readiness-determine
programme-close
```

---

## Readiness Determination

### Purpose

Evaluates transition readiness.

Answers:

```text
Is the programme ready for
its intended destination?
```

### Created By

```text
readiness-determine
```

### Consumed By

```text
successor programme
transition authority
programme-close
```

---

# Closure Artefacts

## programme-closure-record.md

### Purpose

Records programme retirement.

### Created By

```text
programme-close
```

### Consumed By

```text
history root
future programmes
governance reviews
```

---

## programme-state/

### Purpose

Frozen archive of programme state.

Contains:

```text
programme-charter
programme-completion-model
programme-inputs
programme-debt-register
programme-map
tranche-map
programme-summary
```

### Created By

```text
programme-close
```

### Lifecycle

```text
Permanent historical record
```

---

# Archive Mapping

```text
Programme Open
    ↓
Programme Artefacts

Programme Execution
    ↓
Tranche Artefacts

Programme Determine
    ↓
Determination Artefacts

Programme Close
    ↓
Historical Archive
```

Destination:

```text
History Root/<PROGRAMME_ID>/

programme-state/
programme-history/
```

---

# Ownership Principle

Every artefact must have:

- one creator
- one primary owner
- known consumers
- a defined archive destination

Ownership may be transferred only through a defined governance activity.

Artefacts may be consumed by multiple skills but should not be authored by multiple skills.

---

# Traceability Principle

Every tranche must be traceable to:

```text
Programme Outcome

↓

Tranche Objective

↓

Executed Work

↓

Observed Result
```

Programme governance and tranche governance remain linked through recorded artefacts rather than inference.

---

# Provenance

Derived from:

- Programme Governance Layer Design
- programme-open v0.1
- programme-determine v1.0
- programme-close v0.1
- History Root Canonicalisation
- HITL-3 Programme Determination Findings
