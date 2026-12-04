# AUTHORITY-ECOS-F-15-WS-B-2-COMMISSION-ADDENDUM-05
# M-B2-6 Identity & Attribution Acceptance

Authority: ECOS Authority
Parent Workstream: WS-B-2 Identity & Attribution Realisation
Milestone: M-B2-6
Status: ACTIVE ADDENDUM

## 1. Purpose

M-B2-6 is the acceptance milestone for WS-B-2.

Unlike previous milestones, this milestone introduces no new implementation capability.

Its purpose is to prove that all implemented identity, attribution and provenance capabilities operate together as a coherent system.

## 2. Scope

Validate the entirety of:

M-B2-1
Identity Infrastructure

M-B2-2
Attribution Capture

M-B2-3
Runtime Enforcement

M-B2-4
Provider Integration

M-B2-5
Replay Attribution

as a single runtime capability.

## 3. Acceptance Deliverables

WS-B-2-M6-D1

Identity Traceability Report

WS-B-2-M6-D2

Attribution Coverage Report

WS-B-2-M6-D3

Replay Attribution Validation Report

WS-B-2-M6-D4

Provider Provenance Validation Report

WS-B-2-M6-D5

Identity & Attribution Audit Report

WS-B-2-M6-D6

Workstream Closure Assessment

## 4. Verification Checklist

Identity
□ Understanding Event identity exists

□ Engram Candidate identity exists

□ Identity survives persistence

□ Identity survives replay

□ Identity remains immutable

Attribution
□ RequestedBy carried end-to-end

□ ExecutedBy carried end-to-end

□ ReviewedBy carried end-to-end

□ ApprovedBy carried end-to-end

□ ProviderIdentity carried end-to-end

□ DeterminismProfile carried end-to-end

Runtime Enforcement
□ Anonymous execution impossible

□ Ambiguous identity impossible

□ Missing attribution impossible

□ Typed refusals emitted

Provenance
□ Perspective provenance preserved

□ Lens provenance preserved

□ Event provenance preserved

□ Provider provenance preserved

□ Governance provenance preserved

Replay
□ Replay attribution complete

□ Replay identity complete

□ Replay provenance complete

□ Replay deterministic context complete

Promotion Boundary
□ Promotion provenance reconstructable

□ Promotion authority traceable

□ Promotion lineage complete

□ Governance handoff traceable

## 5. Golden-Path Acceptance Tests

RAT-B2-E2E-1
Nominal Understanding Trace
Invocation
→ Event
→ Replay

Verify:

Identity preserved

Attribution preserved

Provenance preserved

RAT-B2-E2E-2
Candidate Trace
Event
→ Candidate
→ Replay

Verify:

Lineage preserved

Identity preserved

Attribution preserved

RAT-B2-E2E-3
Engram Trace
Event
→ Candidate
→ Engram Candidate

Verify:

Identity

Provenance

Provider

Determinism

all preserved.

RAT-B2-E2E-4
Promotion Trace

Verify:

Promotion Request

Promotion Decision

Authority

Lineage

can be reconstructed.

## 6. Dark-Path Tests

RAT-B2-D-1

Identity missing.

Pass:

Execution refused.

RAT-B2-D-2

Attribution missing.

Pass:

Execution refused.

RAT-B2-D-3

Provider missing.

Pass:

Failure explicit.

RAT-B2-D-4

Replay provenance incomplete.

Pass:

Replay refused.

## 7. Failure Tests

RAT-B2-F-1

Replay after corruption.

Pass:

Failure explicit.

RAT-B2-F-2

Provider authority leakage attempt.

Pass:

Refused.

RAT-B2-F-3

Attribution mutation attempt.

Pass:

Refused.

RAT-B2-F-4

Identity reassignment attempt.

Pass:

Refused.

## 8. Workstream Closure Criteria

WS-B-2 may be marked:

COMPLETE · REVIEW-READY

when:

All milestones accepted

All Golden tests pass

All Dark-path tests pass

All Failure tests pass

Verification checklist passes

simultaneously.

## 9. Workstream Acceptance Criteria

AC-B2-1

No anonymous execution path exists.

AC-B2-2

No ambiguous ownership path exists.

AC-B2-3

Provider provenance is replayable.

AC-B2-4

Determinism provenance is replayable.

AC-B2-5

Promotion provenance is reconstructable.

AC-B2-6

Identity and attribution survive replay.

AC-B2-7

Provider identity never becomes authority.

AC-B2-8

All DG-08 obligations are satisfied.

## 10. Authority Acceptance Gate

WS-B-2 may only be marked:

COMPLETE · ACCEPTED

when:

AC-B2-1
through
AC-B2-8

are satisfied and the Authority review confirms:

Identity
=
Realised

Attribution
=
Realised

Replay Provenance
=
Realised

for the Understanding Layer.

## 11. Preservation Package Checklist

When WS-B-2 completes, the preservation package must verify:

□ All M-B2 dispositions filed

□ All milestone evidence filed

□ All replay reports filed

□ All provenance audits filed

□ All propagation records filed

□ session-log updated

□ active-tranche updated

□ tranche-map updated

□ INDEX refreshed

□ Candidate-to-HISTORICAL transitions complete

□ No uncommitted dependency artefacts omitted

The preservation package is incomplete if any accepted milestone remains outside the committed audit chain.

## 12. Authority Intent

M-B2-6 exists to answer a single question:

Can every Understanding artefact
explain who created it,
who executed it,
who approved it,
and how it came to exist?

If the answer is demonstrably:

Yes

through persisted and replayable evidence, then WS-B-2 will be considered complete and ready for preservation.
