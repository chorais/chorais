# Fugue Programme Governance Model

**Version:** v0.1 (Draft)  
**Classification:** Governance Reference Model  
**Purpose:** Define the governance lifecycle, artefacts, ownership model, and programme-to-tranche relationships for Fugue programmes.

---

# Purpose

Programme Governance exists above tranche governance.

A programme defines:

- why work exists
- what outcomes are expected
- how success will be evaluated
- how inherited obligations are managed
- how work is decomposed into tranches

Tranches execute programme intent.

Programmes define programme intent.

---

# Governance Hierarchy

```text
Programme Governance
    ↓
Tranche Governance
    ↓
Execution Governance
```

Programme governance establishes direction.

Tranche governance establishes execution authority.

Execution governance performs work.

---

# Programme Lifecycle

```text
programme-open
    ↓
fugue-startup
    ↓
fugue-tranche-open
    ↓
Execution
    ↓
Reconciliation
    ↓
Ratification
    ↓
Tranche Closure
    ↓
programme-determine
    ↓
readiness-determine
    ↓
Programme Completion Authority
    ↓
programme-close
```

---

# Programme Principles

## Programme Before Tranches

Programmes create context.

Tranches inherit context.

Tranches may refine programme intent.

Tranches may not contradict programme intent.

---

## History Before Planning

Programme formation must consume:

- History Root
- prior programme records
- determination records
- readiness records
- successor inputs
- debt registers
- closure records

before defining a new programme.

---

## Completion Defined Early

Every programme defines:

- objective
- outcomes
- acceptance criteria
- completion conditions

during Programme Open.

Programme Determine evaluates these later.

---

## Historical Record Preservation

Historical governance evidence is a
first-class governance asset.

Programme governance consumes history.

Programme governance preserves history.

---

# Governance Layers

## Layer 1 - Programme Governance

Responsible for:

```text
Programme identity

Programme purpose

Programme outcomes

Programme acceptance criteria

Programme completion conditions

Programme debt ownership

Programme topology

Programme closure
```

Skills:

```text
programme-open

programme-determine

readiness-determine

programme-close
```

---

## Layer 2 - Tranche Governance

Responsible for:

```text
Execution authority

Tranche scope

Tranche constraints

Tranche DECOR

Tranche reconciliation

Tranche ratification

Tranche closure
```

Skills:

```text
fugue-tranche-open

fugue-reconcile

fugue-ratify

fugue-tranche-close
```

---

## Layer 3 - Session Governance

Responsible for:

```text
Current state reconstruction

Current tranche position

Current risks

Current decisions

Working-session context
```

Skills:

```text
fugue-startup
```

---

# Programme Artefact Model

## programme-charter.md

### Purpose

Defines:

- programme identity
- programme purpose
- programme outcomes
- successor expectation

### Owner

```text
programme-open
```

### Consumers

```text
startup

tranche-open

programme-determine

programme-close
```

---

## programme-completion-model.md

### Purpose

Defines:

- programme objective
- acceptance criteria
- completion conditions

### Owner

```text
programme-open
```

### Consumers

```text
programme-determine

readiness-determine

programme-completion-authority
```

---

## programme-inputs.md

### Purpose

Historical inheritance.

Contains:

- inherited debt
- inherited pauses
- inherited constraints
- inherited expectations
- inherited obligations

### Owner

```text
programme-open
```

### Consumers

```text
tranche-open

programme-determine
```

---

## programme-debt-register.md

### Purpose

Programme-owned debt.

Contains accepted obligations.

### Owner

```text
programme-open
```

Maintained throughout the programme.

### Consumers

```text
startup

tranche-open

programme-determine

programme-close
```

---

## programme-map.md

### Purpose

Defines programme topology.

Contains:

```text
Programme identity

Programme status

Expected tranche structure
```

### Owner

```text
programme-open
```

### Consumers

```text
startup

programme-close
```

---

## tranche-map.md

### Purpose

Operational execution view.

Represents current position within a programme.

### Owner

```text
programme-open
```

### Maintained By

```text
startup
```

### Consumers

```text
tranche-open

programme-close
```

---

# Artefact Ownership Matrix

| Artefact | Created By | Maintained By | Archived By |
|-----------|-----------|-----------|-----------|
| programme-charter | programme-open | programme governance | programme-close |
| programme-completion-model | programme-open | programme governance | programme-close |
| programme-inputs | programme-open | immutable | programme-close |
| programme-debt-register | programme-open | programme governance | programme-close |
| programme-map | programme-open | programme governance | programme-close |
| tranche-map | programme-open | startup | programme-close |
| programme-summary | programme-close | archived | programme-close |
| programme-closure-record | programme-close | archived | programme-close |

---

# Programme To Tranche Contract

Programme governance supplies:

```text
Programme Purpose

Programme Outcomes

Completion Criteria

Inherited Constraints

Inherited Obligations

Debt Ownership

Topology
```

Tranche governance supplies:

```text
Execution Plan

Execution Authority

DECOR

Deliverables

Evidence
```

---

## Mandatory Programme Consumption

Where programme governance artefacts exist,
every tranche must consume:

```text
programme-charter.md

programme-completion-model.md

programme-inputs.md

programme-debt-register.md

tranche-map.md
```

before tranche activation.

---

# Startup Contract

Startup consumes programme artefacts.

Startup does not define programme intent.

Startup does not define programme topology.

Startup does not define completion criteria.

When programme artefacts exist:

```text
consume

validate

report
```

When programme artefacts do not exist:

```text
reconstruct
```

under compatibility mode.

---

# Programme Determination Contract

Programme Determine evaluates:

```text
Programme Open Commitments

versus

Programme Reality
```

Outputs:

```text
COMPLETE

COMPLETE_WITH_ROUTED_DEBT

COMPLETE_WITH_UNRESOLVED_DEBT

READY

READY_WITH_CONDITIONS

READY_WITH_ROUTED_ITEMS

NOT_READY

NOT_COMPLETE
```

---

# Readiness Determination Contract

Readiness Determine evaluates:

```text
Programme Outcome

versus

Successor Requirements
```

Questions answered:

```text
Can this programme transition?

Can the successor programme begin?

Can operational adoption occur?
```

---
### Completion Is Not Readiness

Readiness is distinct from completion.

Programme completion and transition readiness are independent assessments.

A programme may:

- be complete and ready
- be complete but not ready
- be incomplete but partially ready

Readiness never implies completion.
Completion never implies readiness.

---


# Programme Closure Contract

Programme Close:

- archives programme artefacts
- preserves tranche topology
- creates closure records
- retires active programme state

Programme Close:

- does not determine completion
- does not evaluate readiness
- does not grant authority

---

# History Root Integration

Programme governance consumes and produces
records within History Root.

Programme records are first-class
governance evidence.

Historical records may influence future
programme formation through:

```text
Programme Inputs

Debt Registers

Successor Inputs

Determination Records

Closure Records
```

---

# Success Criteria

Programme Governance succeeds when:

- programme purpose is known
- inherited obligations are visible
- tranche activity is traceable to programme outcomes
- programme success can be evaluated from evidence
- programme closure preserves history without requiring archaeological reconstruction by future programmes

---

# Provenance

Derived from:

- HITL-3 Programme Completion Determination
- History Root Canonicalisation
- Programme Governance Layer Design
- Programme Open / Determine / Close specifications

This model formalises the governance layer above tranche execution and establishes the contract between programme governance, tranche governance, and historical governance records.
