---
name: fugue-programme-determine
description: Determine the historical reality, capability outcome, governance outcome, and completion posture of a completed programme.
---

# Purpose

The purpose of `fugue-programme-determine` is to analyse a completed programme as a historical, technical, and governance artefact.

The skill determines:

- what the programme set out to achieve
- how the programme evolved
- what was actually delivered
- what succeeded
- what failed
- what remains
- whether programme objectives were achieved

This skill performs analysis only.

It:

- creates no governance state
- grants no authority
- creates no rulings
- performs no ratification
- performs no closure
- authorises no work

Its function is understanding, not governance.

---

# Lifecycle Position

```text
Programme Open
    ↓
Programme Execute
    ↓
Programme Determine
    ↓
Programme Completion Authority
    ↓
Programme Close
    ↓
Successor Programme
```

`fugue-programme-determine` executes:

- after final tranche closure
- before programme completion authority

---

# Core Principles

## Principle 1 — Reality Over Intent

When evidence conflicts:

```text
Executed State
    >
Planned State

Planned State
    >
Expected State

Expected State
    >
Assumed State
```

The determination must always prefer observed execution over programme intent.

---

## Principle 2 — Historical Truth

The purpose is to answer:

> What happened?

not:

> What should have happened?

---

## Principle 3 — Evidence Over Narrative

All programme narratives must be derived from recorded evidence.

---

## Principle 4 — No Governance Mutation

The determination may not:

- create governance state
- create authority
- create dispositions
- alter dispositions
- alter programme status
- reopen closed work

---

# Required Inputs

The determination must consume the complete available programme corpus.

Minimum evidence categories:

- Programme records
- Tranche records
- Session logs
- Roadmaps
- Successor inputs
- Assessments
- Reconciliations
- Ratifications
- Closures
- Governance records
- State records

The skill must not rely solely upon:

- roadmap records
- governance summaries
- current state files

Historical archives are considered first-class evidence.

---

# Mandatory Questions

## Part 1 — Programme Identity

Determine:

- Original objective
- Objective evolution
- Final objective
- Whether a stable objective existed

### Required Output

- Original Objective
- Evolved Objective
- Final Realised Objective

---

## Part 2 — Capability Evolution

Determine:

- capabilities introduced
- capabilities expanded
- capabilities abandoned
- capabilities retained

### Required Output

```text
Start State

↓

End State

↓

Capability Delta
```

---

## Part 3 — Governance Evolution

Determine:

- governance mechanisms introduced
- governance mechanisms abandoned
- governance mechanisms retained
- governance mechanisms that materially improved outcomes

### Required Output

Governance Evolution Analysis

---

## Part 4 — Successes

Mandatory.

Must include:

- Capability Successes
- Execution Successes
- Governance Successes
- Knowledge Gains
- Architectural Gains

---

## Part 5 — Failures

Mandatory.

Must include:

- Mistakes
- Governance Failures
- Rework
- Drift
- Abandoned Efforts
- Avoidable Complexity

This section may never be omitted.

---

## Part 6 — Technical Truth

Mandatory.

Determine:

- What the system can do
- What the system cannot do
- What remains unproven
- What remains unevidenced

All capability claims must be traceable to evidence.

---

## Part 7 — Programme Debt

Every unresolved item must be classified.

Allowed classifications:

```text
RESOLVED

ROUTED

DEFERRED

ABANDONED

UNKNOWN
```

No open item may remain unclassified.

---

## Part 8 — Lessons Learned

Observation only.

The skill may not redesign methodology.

Determine:

- Patterns that worked
- Patterns that failed
- Patterns never exercised

---

## Part 9 — Recommendations

Recommendations must be evidence-based.

Required headings:

### Future Programme Governance

and

### Successor Programme Readiness

---

# Programme Completion Classification

Exactly one classification must be produced.

Allowed determinations:

```text
COMPLETE

COMPLETE_WITH_ROUTED_DEBT

COMPLETE_WITH_UNRESOLVED_DEBT

NOT_COMPLETE
```

---

## COMPLETE

Criteria:

- objectives achieved
- no unresolved debt
- no unresolved dependencies

---

## COMPLETE_WITH_ROUTED_DEBT

Criteria:

- objectives achieved
- remaining work has named destinations
- remaining work has ownership

---

## COMPLETE_WITH_UNRESOLVED_DEBT

Criteria:

- objectives substantially achieved
- unresolved debt remains
- ownership or destination incomplete

---

## NOT_COMPLETE

Criteria:

- core objectives not achieved
- critical capability absent
- significant programme obligations unmet

---

# Mandatory Outputs

The skill must produce all outputs below.

---

## Output 1 — Programme Narrative

Answer:

> What is the story of this programme?

The narrative must be understandable to someone unfamiliar with programme history.

---

## Output 2 — Capability Delta

Format:

```text
Programme Start

↓

Programme End

↓

Difference
```

---

## Output 3 — Debt Inventory

Grouped by:

```text
Resolved

Routed

Deferred

Abandoned

Unknown
```

---

## Output 4 — Governance Findings

Grouped by:

```text
Worked

Failed

Never Exercised
```

---

## Output 5 — Programme Determination

One of:

```text
COMPLETE

COMPLETE_WITH_ROUTED_DEBT

COMPLETE_WITH_UNRESOLVED_DEBT

NOT_COMPLETE
```

with supporting rationale.

---

# Explicit Non-Goals

The skill must never:

- open a programme
- close a programme
- open a tranche
- close a tranche
- ratify a programme
- ratify a tranche
- create authority
- create work
- mutate governance state
- alter programme records

---

# Success Criteria

The skill is considered successful when an independent reader can answer:

- What was the programme trying to achieve?
- What did the programme become?
- What was delivered?
- What failed?
- What remains?
- Was the programme successful?

without requiring access to the underlying programme corpus.

---

# Provenance

This skill specification is derived from:

- HITL-3 Programme Completion Determination
- Full A→P lineage analysis
- 2026-10-13 programme determination study

The skill was derived from observed programme behaviour and programme evidence.

It was not designed from Fugue v2.4 theory alone.

This skill represents the first programme-level governance skill whose structure was discovered from a complete programme lifecycle rather than prescribed methodology.
