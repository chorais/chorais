# AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01

# SDK Foundation Realisation

**Authority:** ECOS Authority
**Act ID:** AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01
**Programme:** ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
**Workstream:** T17-W1 (WS-G)
**Status:** COMMISSIONED
**Classification:** SDK Foundation Realisation

---

## 1. Purpose

The Authority records:

SDK-SEAM-01

COMPLETE · ACCEPTED

and accepts the determination:

A Public SDK

is

Appropriate

but

Narrow.

The purpose of this commission is to realise:

The Approved SDK Boundary

without weakening:

Governance

Replay

Recovery

Traceability

Evidence Lineage

Stewardship Boundaries

## 2. Scope

The commission is restricted to the accepted:

OUTCOME-B

capabilities.

The commission shall not realise:

OUTCOME-C

service APIs.

Those remain future work and are gated by:

AG-4

WS-S Trust Posture

Future Authority Act.

## 3. Approved Candidate Surface

Realisation scope:

Knowledge Query

Knowledge Inspection

Knowledge Import

Knowledge Export

Understanding Execution

Executor Pattern

Record Persist

Exchange Export

Exchange Import

Registry Read

and no others.

## 4. SDK Release Gates

The following are mandatory release gates.

No SDK surface may be accepted until all applicable gates are satisfied.

SDK-C1
Deterministic Runtime Gate

The SDK shall expose:

Deterministic Executors

Deterministic Queries

Deterministic Inspection

only.

The SDK shall not expose:

Journal Internals

Replay Internals

Stimulus Internals

SDK-C2
Governance Gate

All SDK write paths must remain:

Admission Wrapped

AuthorityTrust Compatible

Governance Preserving

The SDK may not bypass:

Admission

AuthorityTrust

Provenance

mechanisms.

SDK-C3
Vocabulary Gate

All externally visible SDK vocabulary must be:

Registry Driven

Generated

Verifiable

and must never be:

Hand Maintained

outside governance.

SDK-C4
Contract Gate

SDK request and response structures must derive from:

Approved Contract Classes

Approved Vocabulary

Approved Registry Definitions

where appropriate.

SDK-C5
Conditioning Gate

The SDK shall preserve:

Perspective Conditioning

Multi-Perspective Conditioning

Lens Conditioning

Lens Composition

Lens Ordering

without silently altering behaviour.

SDK-C6
Storage Provider Gate

The SDK shall expose:

Provider Capabilities

Provider Selection

but never:

Driver Types

Driver APIs

Database Internals

Examples:

filesystem

sqlite

postgres

capability level only.

## 5. SDK Realisation Phases

SDK-P1
Runtime Facade Layer

Create:

Stable Runtime Facade

over:

Invocation Runtime

Query

Inspection

Understanding

Exchange

without exposing internal packages.

SDK-P2
Knowledge Plane SDK

Realise:

Query

Inspect

Enumerate

Lookup

Trace

Explain

as SDK calls.

SDK-P3
Governed Write SDK

Realise:

Import

Persist

Export

through admission-preserving facades.

SDK-P4
Understanding SDK

Realise:

Understand

Perspective Sets

Lens Chains

Executor Patterns

through stable contracts.

SDK-P5
Registry Read SDK

Realise:

Registry Inspection

Registry Query

Registry Family Discovery

read-only.

## 6. Explicit Exclusions

The SDK shall not expose:

internal/journal

internal/stimulus

internal/repository

internal/authoritytrust

internal/provenance

internal/store/admission

internal/harness

internal/certify

internal/fidelity

internal/restart

except through approved facades.

## 7. Deliverables

SDK-R1
Runtime Facade Design

SDK-R2
SDK Capability Map

SDK-R3
Facade Implementation

SDK-R4
SDK Traceability Matrix

SDK-R5
SDK Replay Validation

SDK-R6
SDK Determination Report

## 8. Acceptance Criteria

AC-SDK-R1
Every SDK surface traces to an approved OUTCOME-B capability.

AC-SDK-R2
All six SDK release gates satisfied.

AC-SDK-R3
Replay behaviour preserved.

AC-SDK-R4
Governance behaviour preserved.

AC-SDK-R5
Conditioning behaviour preserved.

AC-SDK-R6
Stewardship ownership preserved.

AC-SDK-R7
No internal-only mechanism exposed directly.

AC-SDK-R8
Independent developer can use SDK capabilities without shelling out to CLI.

AC-SDK-R9
SDK examples remain traceable to canonical examples.

AC-SDK-R10
No accepted runtime behaviour diverges between:

CLI

SDK

surfaces.

## 9. Quantitative Thresholds

TD-SDK-R1
100%

of approved capability surfaces realised.

TD-SDK-R2
100%

of SDK surfaces traced to accepted evidence.

TD-SDK-R3
0

governance bypasses.

TD-SDK-R4
0

replay divergences.

TD-SDK-R5
0

lineage losses.

TD-SDK-R6
0

direct exposure of protected internal mechanisms.

## 10. Relationship To Canonical Examples

The SDK shall be validated against:

EX-CONF

EX-EXCH

EX-LENS-101

and future developers must be able to reproduce those workflows without relying on shell commands.

## 11. Architecture Protection

This commission is not authorised to:

Modify lrv Behaviour

Alter Replay Doctrine

Alter Recovery Doctrine

Alter Governance Doctrine

Alter Evidence Lineage Doctrine

Any such change requires explicit Authority disposition under the protected-runtime policy.

## 12. Authority Observation

The question is no longer:

Should an SDK exist?

That question has been answered.

The question is:

Can an SDK exist

without exposing

the mechanisms that make
the platform trustworthy?

## 13. Authority Intent

The intended outcome is:

Developer Usability

without

Architectural Leakage.

A successful SDK realisation will create:

A Stable Developer Surface

while preserving

Governance

Replay

Recovery

Traceability

Evidence Lineage

as protected concerns.

---

## EXPECTED OUTCOME

SDK FOUNDATION

REALISED

TRACEABLE

GOVERNED

REPLAY-SAFE

ready to become the primary developer-facing integration surface for the operational runtime.

---

# AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01

# ADDENDUM-01

# Rollback, Recovery, Acceptance Testing & Milestone Control

**Authority:** ECOS Authority
**Parent Act:** AUTHORITY-ECOS-F-17-WS-G-SDK-REALISATION-01
**Status:** ACTIVE ADDENDUM
**Classification:** Delivery Governance & Release Control

---

## 1. Purpose

The Authority records that SDK realisation is the first Tranche‑17 activity that may introduce:

Public Developer Surfaces

Stable Runtime Facades

Long-Term Integration Contracts

Accordingly:

Rollback

Recovery

Acceptance

Milestone Progression

must be explicitly governed.

## 2. Release Philosophy

The Authority records:

SDK Realisation

is not:

Feature Exposure.

It is:

Contract Creation.

Every released SDK surface becomes part of the platform's long-term expectations.

## 3. Rollback Gates

Rollback is required when any of the following occur.

RG-1
Governance Divergence

SDK behaviour differs from:

CLI Behaviour

Replay Behaviour

Accepted Runtime Behaviour

for identical inputs.

RG-2
Conditioning Divergence

SDK execution produces different:

Perspective

Lens

Confidence

Understanding

results than accepted runtime execution.

RG-3
Traceability Loss

Any SDK operation loses:

Lineage

Provenance

Replay

Governance Attribution

RG-4
Stewardship Boundary Loss

SDK surface exposes:

Governance Mechanisms

Trust Mechanisms

Replay Internals

Conditioning Internals

directly.

RG-5
Contract Instability

Public SDK signatures change within a phase after acceptance.

## 4. Recovery Protocol

If a rollback gate is triggered:

RP-SDK-1
Freeze current SDK branch.

RP-SDK-2
Capture:

SDK Surface

Expected Behaviour

Observed Behaviour

Governance State

Replay State

RP-SDK-3
Classify:

Boundary Failure

Behaviour Failure

Traceability Failure

Contract Failure

RP-SDK-4
Restore:

Last Accepted SDK State

before continuation.

RP-SDK-5
Record recovery in:

SDK Recovery Ledger

before any reimplementation begins.

## 5. Acceptance Testing Matrix

Every SDK surface shall pass:

AT-1
Functional Test

CLI Result

=

SDK Result

AT-2
Replay Test

Replay Behaviour
unchanged.

AT-3
Governance Test

Governance preserved.

AT-4
Conditioning Test

Perspective

Lens

Multi-Perspective

all preserved.

AT-5
Traceability Test

RTM

CEM

Crosswalk

remain valid.

AT-6
Stewardship Test

Stewardship ownership
unchanged.

## 6. SDK Acceptance Suite

Every candidate SDK capability must pass:

| Capability | Functional | Replay | Governance | Conditioning | Traceability |
|---|---|---|---|---|---|
| Query | ✓ | ✓ | ✓ | ✓ | ✓ |
| Inspection | ✓ | ✓ | ✓ | ✓ | ✓ |
| Import | ✓ | ✓ | ✓ | ✓ | ✓ |
| Export | ✓ | ✓ | ✓ | ✓ | ✓ |
| Understand | ✓ | ✓ | ✓ | ✓ | ✓ |
| Executors | ✓ | ✓ | ✓ | ✓ | ✓ |
| Persist | ✓ | ✓ | ✓ | ✓ | ✓ |
| Exchange Export | ✓ | ✓ | ✓ | ✓ | ✓ |
| Exchange Import | ✓ | ✓ | ✓ | ✓ | ✓ |
| Registry Read | ✓ | ✓ | ✓ | ✓ | ✓ |

All checks mandatory.

## 7. Phase Milestones

SDK-P1
Runtime Facade Layer

Completion criteria:

Facade design complete

Runtime seams documented

No runtime behaviour changes

Boundary review passed

Required deliverable:

SDK-R1

Disposition:

P1 READY

SDK-P2
Knowledge Plane SDK

Completion criteria:

Query

Inspection

Enumeration

Lookup

Explain

Trace

implemented and acceptance-tested.

Required deliverables:

SDK-R2

SDK-R4

Disposition:

P2 READY

SDK-P3
Governed Write SDK

Completion criteria:

Import

Persist

Export

all admission-wrapped and replay-safe.

Required deliverable:

SDK-R3

Disposition:

P3 READY

SDK-P4
Understanding SDK

Completion criteria:

Understanding

Perspective Sets

Lens Chains

Executors

available through SDK.

Must pass:

PC-02 equivalence

RL-2 equivalence

MPV equivalence

Disposition:

P4 READY

SDK-P5
Registry Read SDK

Completion criteria:

Registry Inspection

Registry Query

Registry Discovery

available through SDK.

Disposition:

P5 READY

## 8. Release Gates

No SDK release recommendation may occur until:

P1 READY

P2 READY

P3 READY

P4 READY

P5 READY

all hold simultaneously.

## 9. Strong Acceptance Criteria

AC-SDK-R11
CLI behaviour preserved.

AC-SDK-R12
Replay behaviour preserved.

AC-SDK-R13
Governance behaviour preserved.

AC-SDK-R14
Perspective conditioning preserved.

AC-SDK-R15
Lens conditioning preserved.

AC-SDK-R16
Multi-perspective conditioning preserved.

AC-SDK-R17
Stewardship boundaries preserved.

AC-SDK-R18
No internal mechanism leakage.

## 10. Quantitative Thresholds

TD-SDK-R7
100%

acceptance-suite coverage.

TD-SDK-R8
100%

CLI ↔ SDK equivalence.

TD-SDK-R9
0

replay divergences.

TD-SDK-R10
0

governance divergences.

TD-SDK-R11
0

conditioning divergences.

TD-SDK-R12
0

unclassified rollback events.

## 11. Authority Observation

The largest risk is not:

Building The SDK.

The largest risk is:

Accidentally Creating
A Second Runtime.

The SDK must remain:

A Surface

over

The Runtime.

not a competing implementation.

## 12. Authority Intent

A successful SDK programme will allow:

Developers

Operators

Automation

Future Services

to use Lattice directly while preserving:

Replay

Governance

Recovery

Traceability

Evidence Lineage

Stewardship.

The release gates exist specifically to ensure usability gains do not come at the expense of correctness, explainability or governance.
