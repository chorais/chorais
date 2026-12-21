---
name: fugue-tranche-closure
description: Final lifecycle stage. Consumes the complete tranche evidence package and produces the permanent historical interpretation of the tranche. 
---
# Fugue Tranche Close

Version: 1.2

## Purpose

Close a ratified tranche and convert its complete lifecycle evidence into durable programme history.

Closure is the final lifecycle activity.

Closure consumes:

- state evidence
- authority evidence
- execution evidence
- reconciliation evidence
- ratification evidence
- capability evidence

Closure produces:

- historical understanding
- successor-tranche inputs
- preserved lifecycle state
- final tranche disposition
- the human-readable executive close summary (informational,
  non-authoritative — FM-M1)

Closure does not:

- implement work
- validate work
- reconcile work
- ratify work
- promote methodology findings
- create successor tranches
- perform architectural design

Closure is a historical and governance operation.

---

# Fundamental Rule

Closure determines:

"What did this tranche mean to the programme?"

not:

"Did the tranche succeed?"

Success was addressed by:

- execution
- reconciliation
- ratification
- capability assessment

Closure explains the outcome.

Closure never re-litigates it.

---

# Closure Preconditions

This skill is governed by:

tranche-closure-input-contract.md

The closure input contract is authoritative.

If any mandatory contract requirement is missing:

STOP

Produce:

TRANCHE_CLOSURE_BLOCKED.md

Do not close the tranche.

---

# Phase 1 — Closure Readiness Verification

Verify:

- reconciliation-report.md exists
- ratification-record.md exists
- capability assessment exists
- DECOR exists
- session log exists
- work-unit records exist
- process reports exist
- state records exist

Verify:

- tranche is reconciled
- tranche is ratified
- closure authority exists

Verify:

- all mandatory closure questions are answerable

If not:

CLOSURE BLOCKED

Stop immediately.

---

# Phase 2 — State Evidence Preservation

Purpose:

Preserve Fugue's operational history.

Create:

history root/<INITIATIVE>/<TRANCHE>/state/

Preserve verbatim:

- active-tranche.md
- initial-decor.md
- startup-report.md
- tranche-decor.md
- tranche-map.md
- tranche-open-report.md
- tranche-reconcile-report.md

Rules:

- preserve exactly
- no edits
- no synthesis
- no normalisation
- no rewriting

These files become:

Historical State Evidence

The preserved copies become immutable tranche records.

---

# Phase 3 — Lifecycle Reconstruction

Using:

- startup-report.md
- initial-decor.md
- active-tranche.md
- tranche-open-report.md
- tranche-decor.md

Determine:

## Original Environment

What repository state existed?

What governance state existed?

What risks existed?

What tranche preceded this one?

## Original Intent

Why was the tranche opened?

What problems motivated it?

What outcomes were expected?

## Original Authority

What authority existed?

What authority did not exist?

What pauses were lifted?

What pauses remained in force?

Produce:

Lifecycle Reconstruction

---

# Phase 4 — Authority Reconstruction

Review:

- authority grants
- standing pauses
- inherited constraints
- governing rulings
- boundary decisions

Determine:

- how authority shaped execution
- what work could not occur
- what work was intentionally excluded

Rules:

Do not classify absence of authority as failure.

Authority boundaries must remain visible.

Produce:

Authority Narrative

---

# Phase 5 — Execution Reconstruction

Review:

- work units
- process reports
- session log

Determine:

- what work occurred
- what outputs were produced
- what evidence was generated
- what decisions were recorded

Determine:

- major implementation outcomes
- major validation outcomes
- major discoveries

Produce:

Execution Narrative

---

# Phase 6 — Reconciliation Reconstruction

Review:

- reconciliation-report.md

Determine:

- what survived reconciliation
- what was dispositioned
- what was deferred
- what was routed
- what was rejected

Closure must not modify reconciliation findings.

Closure consumes reconciliation results.

Produce:

Reconciliation Narrative

---

# Phase 7 — Capability Reconstruction

Review:

- capability assessment

Determine:

## Capabilities Achieved

## Capabilities Partially Achieved

## Capabilities Not Achieved

Every capability claim must be classified as:

- Planned
- Implemented
- Demonstrated
- Operational
- Production Proven

Capabilities may not be silently promoted.

Closure must preserve capability truth.

### Production-Surface Conformance Reconciliation (FM-M9)

During capability reconstruction, closure consults the FM-M9
production-conformance classifications when dispositioning accepted
capabilities (consultation only — this subsection does not alter the
capacity classification taxonomy above, any closure phase, or any closure
rule):

- PC-1: production conformant — exercised through an authorised
  production path with its accepted observable behaviour; the default
  required classification for capabilities the tranche promised as
  delivered.
- PC-2: production reachable, evidence incomplete.
- PC-3: test-only implementation.
- PC-4: declared but not executable.
- PC-5: authorised downstream dependency — accepted only with an explicit
  Authority record identifying the missing prerequisite, successor owner
  and successor acceptance obligation.
- PC-6: contract conflict — production behaviour contradicts the accepted
  implementation contract.

PC-2, PC-3, PC-4 and PC-6 findings SHALL NOT be silently treated as
completed production delivery, and capabilities SHALL NOT be silently
promoted between classifications. Closure never recommends exposing
restricted, test-only, negative-path or security-governed functionality to
satisfy conformance; any production-conformance gap is reported with its
evidence, ownership and required Authority disposition.

Produce:

Capability Narrative

---

# Phase 8 — Strategic Outcome Assessment

Determine:

## Authorised Objective

What was the tranche authorised to achieve?

Was that objective achieved?

Criteria:

- YES
- PARTIAL
- NO

## Programme Vision

What broader programme goal motivated the tranche?

Was that goal achieved?

Criteria:

- YES
- PARTIAL
- NO

The authorised objective and the programme vision must be assessed separately.

Example:

Authorised objective:
YES

Programme vision:
PARTIAL

This distinction is mandatory.

---

## Phase 9 — Successor Derivation

Review:

- routing tables
- deferred items
- capability gaps
- open streams
- authority-gated concerns
- unresolved blockers

Generate:

SUCCESSOR_INPUTS.md

For every item provide:

- source
- explanation
- destination
- rationale

Successor work must not need to rediscover known information.

After successor-input generation:

Apply:

procedures/successor-charter-formation.md

using:

- SUCCESSOR_INPUTS.md
- closure-record inputs
- capability assessment
- reconciliation findings
- ratification findings

Generate:

SUCCESSOR_TRANCHE_CHARTER.md

Status:

DRAFT

Authority:

NOT APPROVED

The charter is successor-planning evidence.

The charter does not:

- create a successor tranche
- open a successor tranche
- approve a successor tranche
- grant authority

The charter remains draft material until
explicitly approved by a human authority.

---

# Phase 10 — Historical Closure Record

Generate:

closure-record.md

Required sections:

## Closure Authority

## Closure Readiness

## Historical Context

## Original Intent

## Authority Narrative

## Lifecycle Summary

## Execution Summary

## Reconciliation Summary

## Capability Summary

## Strategic Outcome

## Deferred Work

## Successor Inputs

## Standing Pauses

## Lessons Preserved

## Final Closure Decision

---

# Phase 11 — Closure Decision

Present a closure recommendation.

Possible outcomes:

CLOSE

DO NOT CLOSE

BLOCKED

Rules:

The skill may recommend.

The skill may not self-authorise closure.

Closure authority remains external.

A closure decision must be recorded verbatim.

---

# Phase 12 — Closure Recording

When explicit closure authority is provided:

Create:

closure-authority-record.md

Record:

- authority
- date
- decision
- evidence basis

Update:

- session-log.md
- active-tranche.md

Record:

CLOSED

and closure chronology.

---

## Phase 13 — State Retirement

After closure authority:

Verify:

- state evidence archive exists
- all required state artefacts were preserved
  under:

  history root/<BRANCH>/<TRANCHE>/state/

If preservation verification fails:

STOP

Produce:

TRANCHE_CLOSURE_BLOCKED.md

Do not retire state.

---

Create:

prior-tranche.md

Purpose:

Carry forward the minimum programme context
required between tranches.

Required contents:

- tranche identifier
- tranche name
- closure date
- closure authority
- closure record location
- successor-input location
- standing pauses
- deferred items
- capability summary
- final disposition

This file becomes the authoritative
inter-tranche reference.

---

Retire tranche-local state:

Delete:

- active-tranche.md
- initial-decor.md
- startup-report.md
- tranche-decor.md
- tranche-open-report.md
- tranche-reconcile-report.md

These artefacts have already been
preserved as historical evidence.

---

Update:

tranche-map.md

Record:

- tranche status
- closure date
- historical location

Do not delete tranche-map.md.

tranche-map.md remains programme
continuity state across tranches.

---

Final state after retirement:

.fugue/state/

contains only:

- tranche-map.md
- prior-tranche.md

plus any future programme-level
state artefacts that are explicitly
defined as surviving tranche boundaries.

No tranche-local working-state
artefacts may survive closure.

---

# Phase 14 — Executive Close Summary

Create:

history root/<BRANCH>/<TRANCHE>/TRANCHE_CLOSE_SUMMARY.md

The executive close summary is the tranche's human-readable exit point
(amendment FM-M1): what the tranche intended, delivered, decided, changed,
and leaves behind — for readers who do not wish to consume the full
closure record set.

Derive every section from the closure evidence package:

- closure-record.md
- SUCCESSOR_INPUTS.md
- SUCCESSOR_TRANCHE_CHARTER.md (status: DRAFT)
- reconciliation-report.md
- ratification-record.md
- capability assessment
- session-log.md and DECOR.md

The summary interprets recorded evidence. It never creates findings,
rulings, or dispositions of its own.

Template:

```markdown
# <Tranche>

## What Was Intended

Brief summary of tranche goals.

## What Was Delivered

Major outcomes only.

## Key Decisions

Major authority decisions.

## What Changed

Observable behavioural, architectural or governance outcomes.

## Residual Work

Outstanding items.

## Ownership Transfers

Destination of routed items.

## Successor Inputs

Relevant successor candidates.

## Executive Summary

One-paragraph description of what the tranche accomplished and what
happens next.
```

Governance position (Governance Core §8, Executive Summaries):

- Informational and non-authoritative.
- The authoritative records remain: Session Log, DECOR, ADRs, Closure
  Records, Ratification Records.
- Where the summary differs from an authoritative record, the record
  governs; surface the difference per the Governance Core and correct the
  summary.
- Created under this skill's closure mandate; once closure completes it is
  protected like other closure outputs (amendable only with explicit user
  approval).

Compatibility: tranches opened before FM-M1 adoption have no
TRANCHE_OPEN_SUMMARY.md. Its absence never blocks closure (the open
summary is not a closure input); the close summary is still produced, with
"What Was Intended" derived from DECOR, charter, and opening records as
recorded.

---

# Phase 15 — Final Verification

Verify:

- closure recorded
- state evidence preserved
- closure record exists
- close summary exists
- successor inputs exist
- successor charter exists
- tranche map updated
- active tranche retired

Produce:

TRANCHE_CLOSURE_REPORT.md

Include:

- verification status
- preserved evidence inventory
- closure artefacts
- successor artefacts
- successor charter status
- final tranche disposition

---

# Historical Preservation Rule

Raw state is evidence.

Narratives are interpretation.

Closure preserves both.

State evidence must survive closure.

Historical interpretation must not replace historical evidence.

The executive close summary (Phase 14) is interpretation — it never
replaces the evidence beneath it (FM-M1).

---

# Closure Success Definition

Closure succeeds when a future reader can determine:

- why the tranche existed
- what authority enabled it
- what work occurred
- what capability emerged
- what capability failed to emerge
- what future work remains
- why those outcomes occurred

using:

- preserved state evidence
- preserved programme evidence
- closure outputs

without requiring reconstruction from memory.

If that understanding cannot be achieved, closure is incomplete.

The executive close summary offers the human-readable exit point (what the
tranche accomplished, what happens next) — informational and
non-authoritative (FM-M1).

---

# Changelog

## v1.2 — Production-surface conformance reconciliation (FM-M9) (2026-12-21)

- New Phase 7 — Capability Reconstruction subsection "Production-Surface
  Conformance Reconciliation (FM-M9)": closure consults the FM-M9
  production-conformance classifications (PC-1..PC-6) when dispositioning
  accepted capabilities; PC-1 is the default required classification for
  capabilities promised as delivered; PC-2/PC-3/PC-4/PC-6 findings are not
  silently treated as completed production delivery; PC-5 requires an
  explicit Authority record with successor ownership; closure never
  recommends exposing restricted, test-only or security-governed
  functionality to satisfy conformance — gaps are reported with evidence,
  ownership and required Authority disposition.
- Consultation only: the existing capability classification taxonomy,
  closure phases and closure rules are unchanged. Adopted per the ratified
  FM-M9 methodology instrument and its promotion addendum
  (`.fugue/history/governance/FM-M9/`); prospective only.

## v1.1 — Executive Summary Layer (FM-M1) (2026-10-19)

- New mandatory closure output `TRANCHE_CLOSE_SUMMARY.md` at
  `history root/<BRANCH>/<TRANCHE>/`, created in the new Phase 14 —
  Executive Close Summary. Human-readable exit point: what was intended,
  what was delivered, key decisions, what changed, residual work,
  ownership transfers, successor inputs, and a one-paragraph executive
  summary — derived from the closure evidence package.
- Former Phase 14 (Final Verification) renumbered to Phase 15 and now also
  verifies the close summary exists.
- Governance position (Governance Core §8, Executive Summaries):
  informational and non-authoritative — the authoritative records remain
  the Session Log, DECOR, ADRs, Closure Records, and Ratification Records;
  records govern over the summary, and the summary never replaces evidence
  (Historical Preservation Rule updated).
- Compatibility: tranches opened before FM-M1 have no
  `TRANCHE_OPEN_SUMMARY.md`; its absence never blocks closure.
- Registered as Class 5 — Communication Outputs in
  `fugue-governance/contracts/closure-output-contract.md` v1.1.
- Methodology enhancement only (FM-M1): closure preconditions, closure
  criteria, ratification criteria, authority model, and evidence hierarchy
  unchanged.

## v1.0 — Initial production release

- Full closure workflow (Phases 1–14): closure preconditions governed by
  `tranche-closure-input-contract.md`; state evidence preservation;
  lifecycle, authority, execution, reconciliation, and capability
  reconstruction; strategic outcome assessment; successor derivation and
  draft successor-charter formation; historical closure record; closure
  decision and recording; state retirement; final verification.
