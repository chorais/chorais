# Charter Evaluation Procedure

Version: 1.0

## Purpose

Convert an opened tranche from:

- authority-approved

to:

- execution-ready

by validating and confirming the tranche charter.

This procedure exists to close the charter-evaluation gap identified during the
Batch N → Batch O transition.

Opening authority permits the tranche to exist.

Charter evaluation determines what the tranche will actually do.

These are separate activities.

---

# Fundamental Rule

Opening a tranche does not imply that:

- closure criteria are final
- work streams are final
- work ordering is final
- deferred-item disposition is final

These must be explicitly evaluated and confirmed.

Charter evaluation performs that confirmation.

---

# Trigger

Execute:

After:

- tranche opening

Before:

- first implementation work unit

Recommended timing:

First working session after opening.

---

# Inputs

Required.

## Authority Inputs

- opening authority (A1/A2/A3)

## Tranche Inputs

- DECOR.md
- session-log.md
- active-tranche.md

## Charter Inputs

- SUCCESSOR_TRANCHE_CHARTER.md (if present)

## Successor Inputs

- SUCCESSOR_INPUTS.md

## Additional Inputs

- capability assessments
- closure records
- approved roadmap artefacts

when relevant

---

# Objectives

The procedure must establish:

1. Strategic objective
2. Capability objective
3. Scope boundaries
4. Non-goals
5. Work-stream ordering
6. Closure criteria
7. Deferred-item disposition
8. Authority-boundary confirmation

---

# Required Questions

## Strategic Objective

What programme problem exists?

What is the tranche intended to achieve?

Must be recorded verbatim.

---

## Capability Objective

What capability gap is being addressed?

How will the tranche demonstrate capability improvement?

Must be evidence-backed.

---

## Scope Evaluation

Identify:

### In Scope

Items the tranche intends to address.

### Out of Scope

Items explicitly excluded.

Every exclusion must remain visible.

---

## Authority Review

Review:

- standing pauses
- lifted pauses
- inherited constraints
- authority-gated work

Determine whether:

- existing authority is sufficient
- additional authority will be required

Authority may not be silently expanded.

---

## Deferred Item Disposition

Review all deferred items inherited during opening.

For each item:

Record one disposition:

```text
ADOPT

DEFER

REJECT

OUT OF SCOPE
```

A disposition is required.

No inherited item may remain unreviewed.

---

## Candidate Work Stream Review

Review all proposed work streams.

For each stream:

```text
APPROVED

AMENDED

REJECTED
```

Record rationale.

Work streams become recommendations only after review.

They are not automatically adopted.

---

## Closure Criteria Review

Every closure criterion must be reviewed.

For each criterion:

```text
VERBATIM CONFIRMED

AMENDED

REJECTED
```

Rules:

No criterion may remain:

```text
TBD
```

after charter evaluation completes.

No criterion may remain:

```text
Not Yet Confirmed
```

after charter evaluation completes.

---

# Required Outputs

## Charter Evaluation Record

Create:

```text
CHARTER_EVALUATION.md
```

Location:

```text
history root/<BRANCH>/<TRANCHE>/
```

---

# Required Sections

## Evaluation Authority

Who performed the evaluation?

Under what authority?

---

## Strategic Objective

Final confirmed wording.

---

## Capability Objective

Final confirmed wording.

---

## Scope

Confirmed:

- in scope
- out of scope

---

## Authority Boundaries

Confirmed inherited constraints.

Confirmed active pauses.

Confirmed lifted pauses.

---

## Deferred Item Dispositions

One row per inherited item.

---

## Work Streams

Approved ordering.

Approved candidates.

Rejected candidates.

---

## Closure Criteria

Confirmed criteria list.

Every criterion classified as:

- confirmed
- amended

No unresolved entries permitted.

---

## Risks

Record newly identified risks.

---

## Evaluation Outcome

One of:

```text
EXECUTION READY

READY WITH RECORDED RISKS

NOT READY
```

---

# Explicit Prohibitions

This procedure must not:

- implement work
- modify source code
- create work units
- approve architecture
- reconcile a tranche
- ratify a tranche
- close a tranche

It only clarifies charter intent.

---

# Success Definition

The procedure succeeds when:

- tranche objectives are explicit
- capability objectives
