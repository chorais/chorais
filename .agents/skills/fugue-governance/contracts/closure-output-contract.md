# Closure Output Contract

Version: 1.1

> **v1.1 (2026-10-19):** Added Class 5 — Communication Outputs
> (`TRANCHE_CLOSE_SUMMARY.md`) per methodology amendment FM-M1 — Executive
> Summary Layer. Substantive closure criteria are unchanged; the close
> summary is an additional mandatory output, informational and
> non-authoritative.

## Purpose

This contract defines the mandatory outputs of tranche closure.

Closure is the final lifecycle activity.

Its purpose is to:

- preserve history
- preserve evidence
- preserve state evolution
- preserve capability outcomes
- preserve successor context

Closure outputs become part of the permanent programme record.

All required outputs must exist before a tranche may be considered fully closed.

---

# Fundamental Rule

Closure produces records.

Closure does not produce authority.

Closure artefacts may:

- recommend
- summarise
- interpret
- preserve

Closure artefacts may not:

- authorise
- ratify
- reconcile
- approve successors

Authority remains external.

---

# Output Classes

Closure outputs exist in five classes:

```text
Historical Outputs

State Preservation Outputs

Successor Outputs

Verification Outputs

Communication Outputs
```

All classes are mandatory.

---

# Class 1 — Historical Outputs

These outputs explain what the tranche meant.

## Required Artefact

```text
closure-record.md
```

### Purpose

Historical reconstruction.

### Minimum Contents

- closure authority
- lifecycle narrative
- authority narrative
- execution summary
- reconciliation summary
- capability summary
- strategic outcome
- deferred work
- successor summary
- final disposition

### Status

Required.

Missing:

```text
CLOSURE INCOMPLETE
```

---

# Class 2 — State Preservation Outputs

These outputs preserve operational history.

Raw state is evidence.

Raw state must survive closure.

---

## Required Directory

```text
state/
```

Location:

```text
history root/<BRANCH>/<TRANCHE>/state/
```

---

## Required Preserved Artefacts

```text
active-tranche.md

initial-decor.md

startup-report.md

tranche-decor.md

tranche-map.md

tranche-open-report.md

tranche-reconcile-report.md
```

---

## Preservation Rules

Files must be:

```text
Verbatim

Unmodified

Uninterpreted
```

Rules:

- no rewriting
- no normalisation
- no summarisation
- no content edits

State evidence remains authoritative.

---

# Class 3 — Successor Outputs

These outputs support future tranche formation.

---

## Required Artefact

```text
SUCCESSOR_INPUTS.md
```

### Purpose

Carry forward:

- deferred work
- routed work
- capability gaps
- authority-gated concerns
- known blockers

### Status

Required.

---

## Required Artefact

```text
SUCCESSOR_TRANCHE_CHARTER.md
```

### Purpose

Provide a draft successor mandate.

Created using:

- closure evidence
- capability findings
- successor inputs

This artefact exists to prevent future tranche openings from reconstructing mandate from historical records.

---

### Required Status

Every generated charter must contain:

```text
Status:
DRAFT

Authority:
NOT APPROVED
```

---

### Required Contents

- proposed successor identity
- strategic objective
- capability objective
- scope
- non-goals
- authority requirements
- entry preconditions
- candidate work streams
- success criteria
- risks
- recommended DECOR seed

---

### Approval Rule

The charter:

```text
does not create a tranche

does not authorise a tranche

does not approve a tranche
```

A separate authority decision is mandatory.

---

# Class 4 — Verification Outputs

These outputs verify closure completion.

---

## Required Artefact

```text
TRANCHE_CLOSURE_REPORT.md
```

### Purpose

Closure verification record.

### Required Contents

- closure readiness verification
- preserved evidence inventory
- generated artefacts inventory
- successor artefacts inventory
- verification outcomes
- final disposition

---

### Verification Requirements

Must verify:

```text
closure-record exists
state evidence preserved
successor inputs exist
successor charter exists
close summary exists
active tranche retired
tranche map updated
```

---

# Class 5 — Communication Outputs

These outputs communicate closure to readers who do not wish to consume
the full closure record set.

---

## Required Artefact

```text
TRANCHE_CLOSE_SUMMARY.md
```

Location:

```text
history root/<BRANCH>/<TRANCHE>/TRANCHE_CLOSE_SUMMARY.md
```

### Purpose

Human-readable executive summary of the tranche: what was intended, what
was delivered, key decisions, what changed, what remains, where routed
items went, what successors inherit, and a one-paragraph executive
summary.

### Minimum Contents

- What Was Intended
- What Was Delivered
- Key Decisions
- What Changed
- Residual Work
- Ownership Transfers
- Successor Inputs
- Executive Summary

### Status

Required.

Missing:

```text
CLOSURE INCOMPLETE
```

### Governance Position

Informational and non-authoritative (Governance Core §8, Executive
Summaries — FM-M1).

The authoritative records remain: Session Log, DECOR, ADRs, Closure
Records, Ratification Records.

The summary is derived from the closure evidence package. It never creates
findings, rulings, or dispositions of its own. Where it differs from an
authoritative record, the record governs; surface the difference and
correct the summary.

### Compatibility

Tranches opened before FM-M1 adoption have no `TRANCHE_OPEN_SUMMARY.md`.
Its absence never blocks closure (the open summary is not a closure
input); the close summary is still required, with "What Was Intended"
derived from DECOR, charter, and opening records as recorded.

---

# State Retirement Outputs

Closure must update:

```text
active-tranche.md

tranche-map.md
```

These are not preserved outputs.

These are active-state outputs.

---

## Required Active Tranche Updates

Status:

```text
CLOSED
```

Record:

- closure date
- closure authority
- closure-record location

---

## Required Tranche Map Updates

Replace:

```text
ACTIVE
```

marker.

Record:

```text
CLOSED
```

state.

Historical chronology must remain visible.

---

# Output Integrity Rules

Every output must be:

```text
Traceable

Auditable

Evidence-backed
```

Every recommendation must cite an originating evidence source.

---

# Prohibited Closure Outputs

Closure must never generate:

```text
implementation plans

project schedules

roadmaps

authority grants

successor approvals

mandatory work units

architecture decisions
```

These belong to later authority processes.

---

# Missing Output Behaviour

If any required output is missing:

```text
Closure Status:

INCOMPLETE
```

must be recorded.

The tranche may not claim fully completed closure.

---

# Capability assessment consumption

Capability assessment outputs contribute to:

- SUCCESSOR_INPUTS.md
- SUCCESSOR_TRANCHE_CHARTER.md

Capability assessment findings do not create
mandatory successor work.

Successor incorporation requires
reconciliation and closure routing.

---


# Closure Success Definition

Closure succeeds when:

1. Historical understanding is preserved.

2. Working-state evolution is preserved.

3. Capability outcomes are preserved.

4. Successor context is preserved.

5. Closure verification is recorded.

6. Future tranche opening can proceed using:

   - SUCCESSOR_INPUTS.md
   - SUCCESSOR_TRANCHE_CHARTER.md

without reconstructing tranche intent from historical artefacts.

If successor intent must be reconstructed from closure records, capability reports, roadmap documents, or session logs, the closure output contract is not satisfied.
