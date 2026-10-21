# Evidence Session Bundle Procedure

Version: 1.0

Status: Adopted procedure — PROVISIONAL, pending additional
operational use (Promotion Application Authority Review, 2026-10-12)

Origin: FM-7 (Batch N methodology findings)

## Purpose

Standardise the minimum evidence-handling activities required during execution.

This procedure exists because several recurring evidence-management actions were repeatedly performed during Batch N and were responsible for detecting:

- locator drift
- invalid references
- stale assumptions
- unsupported claims
- record omissions

The procedure does not create new evidence.

The procedure ensures evidence remains trustworthy.

---

# Fundamental Rule

Evidence before conclusion.

Every conclusion must be traceable to evidence.

Every cited artefact must be verified before use.

No claim may rely solely on:

- memory
- handoff summaries
- derived references
- assumed repository structure

without verification.

---

# Trigger

Execute whenever tranche execution depends upon repository evidence.

Typical examples:

- work units
- validation activities
- reconciliation preparation
- capability assessment preparation
- contract review
- governance review

The procedure is not required for routine administrative updates.

---

# Bundle Overview

The Evidence Session Bundle consists of four activities:

1. Source Verification
2. Evidence Capture
3. Record Synchronisation
4. Evidence Closure

The bundle may be performed in a single session.

---

# Activity 1 — Source Verification

Before relying on any artefact:

Verify:

- artefact exists
- referenced section exists
- locator resolves correctly
- content matches expectation

Do not trust:

- handoff references
- generated references
- remembered references

without verification.

---

# Verification Classification

Record one classification.

## VERIFIED

Artefact and locator confirmed.

## VERIFIED WITH VARIANCE

Artefact exists.

Locator or content differed from expectation.

Variance must be recorded.

## FAILED

Artefact or locator could not be confirmed.

Use prohibited until resolved.

---

# Activity 2 — Evidence Capture

Record:

- artefact path
- locator
- evidence summary
- evidence purpose

Capture only evidence actually used.

Avoid speculative collections.

---

# Activity 3 — Record Synchronisation

Review tranche records affected by the session.

Typical examples:

- work unit record
- execution record
- mutation log
- session log

Verify they remain internally consistent.

The objective is not duplication.

The objective is preventing contradictory records.

---

# Activity 4 — Evidence Closure

Determine:

## Evidence Accepted

Evidence remains valid.

## Evidence Rejected

Evidence disproven.

## Evidence Deferred

Evidence unresolved.

Deferred evidence must remain visible.

---

# Required Evidence Questions

The bundle should answer:

## What evidence was used?

## What conclusions depended on it?

## Were all artefacts verified?

## Were any variances discovered?

## Were any unsupported assumptions removed?

---

# Variance Recording

The following must be recorded when discovered:

- incorrect locator
- stale locator
- missing artefact
- contradictory artefact
- unsupported claim
- repository drift

Recording a variance is not a failure.

Hidden variance is a failure.

---

# Explicit Prohibitions

The bundle must not:

- create authority
- create rulings
- create approvals
- substitute evidence with summaries
- silently repair evidence references

Variances must remain visible.

---

# Outputs

No dedicated artefact is required.

Evidence Session Bundle execution is recorded through normal tranche records.

Evidence Session Bundle may be referenced within:

- work units
- session logs
- reconciliation records
- capability assessments

when relevant.

---

# Success Definition

The procedure succeeds when:

- all evidence used was verified
- conclusions trace to evidence
- variances remain visible
- unsupported assumptions are removed
- repository records remain internally consistent

The procedure fails when conclusions survive despite evidence remaining unverified.
