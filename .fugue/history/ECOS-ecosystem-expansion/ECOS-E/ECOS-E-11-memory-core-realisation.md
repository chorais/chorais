# ECOS-E:11 — Memory Core Realisation (Boundary + Identity + Replay) (Commission)

Recorded verbatim from authority (figurativelycthulhu), 2026-11-06.

---

ECOS-E:11 Implementation Proposition
Title
ECOS-E:11

Memory Core Realisation

(Boundary + Identity + Replay)

Classification:
Implementation

Authority Scope:
Memory Core Realisation

Successor To:
ECOS-E:8D
ECOS-E:8EA
ECOS-E:9
ECOS-E:10

Purpose:
Convert the ratified Memory Governance
Stack (ADR-0110 → ADR-0114) into
demonstrable runtime capability.

Executive Intent

ECOS-E:11 is the first implementation tranche following completion of the Memory Governance Programme.

The purpose of E:11 is not to implement capability governance, provider trust evaluation, maturity assignment, compliance assessment, or GOV concerns.

The purpose is to realise the architectural foundations required for those concerns to become meaningful.

In particular:

ADR-0110
Boundary

ADR-0111
Identity Carriage

ADR-0113
Lifecycle

ADR-0114
Capabilities


have established governance intent.

E:11 shall implement the runtime machinery necessary to allow:

Persistence

Recovery

Replay

Identity Continuity


to be tested, observed and demonstrated under production-like conditions.

The tranche shall specifically target the principal unresolved result of ECOS-E:10:

Replay-Survivable

Status:
UNMET


and provide sufficient implementation and evidence to allow that conclusion to be re-evaluated.

Primary Question
Can a memory-bearing execution
be persisted, recovered and replayed
while preserving identity continuity,
boundary ownership and lifecycle
guarantees?

Implementation Areas
E11-1 Identity Carriage Realisation

Implement end-to-end identity carriage.

Required concerns:

Execution Identity

Scena Identity

Boundary Identity

Memory Identity

Provider-Carried Identity


Identity must survive:

Write

Read

Persistence

Recovery

Replay


paths.

E11-2 Memory Record Canonicalisation

Implement and stabilise:

Canonical Memory Record


containing:

Identity Fields

Lifecycle Fields

Replay Fields

Boundary Metadata

Persistence Metadata

Provider Metadata


as required by ADR-0110 through ADR-0114.

E11-3 Boundary Persistence Realisation

Implement:

Boundary-Owned Persistence


such that:

Persistence semantics
remain boundary-owned.

Persistence mechanics
remain provider-owned.


E:11 must explicitly demonstrate this ownership separation.

E11-4 Recovery Path Realisation

Implement:

Save

Restore

Recover


flows.

Recovery shall restore:

Identity

Memory Content

Replay Inputs

Lifecycle State


where applicable.

E11-5 Replay Enablement

Implement:

Replay Input Capture

Replay Reconstruction

Replay Validation

Replay Execution


using persisted state.

Replay must demonstrate:

Identity Continuity

Boundary Compliance

Lifecycle Compliance

Special Testing Requirement
Persistent Test Provider

E:11 SHALL create a dedicated test-only provider.

Suggested name:

FilePersistentMemoryProvider


or equivalent.

Characteristics:

Test-only

Located beneath
tests/

Not a production provider

Small

Deterministic

Human-inspectable


Storage form:

File-based

JSON
or equivalent


under temporary test directories.

Purpose

This provider exists specifically to support:

Persistence Testing

Recovery Testing

Replay Testing

Identity Testing

Deterministic Inspection


without requiring:

Redis

Qdrant

SQLite

External Infrastructure


for correctness validation.

Required Capabilities

The test provider must allow:

Write memory

Persist memory

Unload process state

Reload state

Recover records

Replay records


across test boundaries.

Test Design Requirement

At least one test sequence SHALL prove:

Execution A

↓

Persist

↓

Process terminates

↓

Process recreated

↓

Memory restored

↓

Replay executed

↓

Identity continuity verified


using only persisted state.

This becomes the tranche's principal replay-survivability evidence.

Governance Surface Preparation

E:11 SHALL NOT implement GOV.

However E:11 SHALL provide:

Governance-facing metadata

Governance-facing records

Governance-facing identity data

Governance-facing continuity data


required by future GOV work.

Examples:

Identity metadata

Replay metadata

Persistence metadata

Continuity metadata

Lifecycle metadata


These are facts.

They are not governance verdicts.

Explicit Non-Scope

Not authorised:

Capability Trust Engine

Verification Assignment

Compliance Evaluation

Governance Adjudication

Provider Certification

Provider Admission Decisions

Capability Maturity Assignment


These remain future GOV concerns.

Deliverables
Memory Record Model Report

Identity Carriage Realisation Report

Boundary Persistence Report

Recovery Realisation Report

Replay Enablement Report

Boundary Ownership Verification Report

Replay Survivability Assessment

Implementation Findings Report

Acceptance Matrix
Identity
ID-1
Identity carriage implemented

ID-2
Identity preserved on write

ID-3
Identity preserved on persistence

ID-4
Identity preserved on recovery

ID-5
Identity preserved on replay

Persistence
PS-1
Persistence implemented

PS-2
Persistence ownership verified

PS-3
Recovery implemented

PS-4
Recovery verified

PS-5
Persistence tests pass

Replay
RP-1
Replay capture implemented

RP-2
Replay reconstruction implemented

RP-3
Replay execution implemented

RP-4
Replay validation implemented

RP-5
Replay tests pass

Lifecycle
LF-1
ADR-0113 lifecycle realised

LF-2
Lifecycle state persistence verified

LF-3
Lifecycle recovery verified

LF-4
Lifecycle replay verified

LF-5
Lifecycle tests pass

Architecture Protection
AR-1
ADR-0110 preserved

AR-2
ADR-0111 preserved

AR-3
ADR-0113 preserved

AR-4
ADR-0114 preserved

AR-5
No authority violations introduced

Evidence
E11-EVD-1
Source evidence produced

E11-EVD-2
Test evidence produced

E11-EVD-3
Runtime evidence produced

E11-EVD-4
Replay-survivability evidence produced

E11-EVD-5
Evidence package recorded

Validation
VAL-1
End-to-end persistence demonstrated

VAL-2
End-to-end recovery demonstrated

VAL-3
End-to-end replay demonstrated

VAL-4
Replay surviving persisted state demonstrated

VAL-5
Trust-audit reassessment inputs produced

Predicted Trust Audit Impact
Before E:11
Replay-Survivable
UNMET

Identity Inputs
ABSENT

Recovery Evidence
NONE

Persistence Evidence
PARTIAL

Replay Evidence
NONE

Expected After Successful E:11
Replay-Survivable
SATISFIABLE
(where continuity conditions permit)

Identity Inputs
PRESENT

Recovery Evidence
DEMONSTRATED

Persistence Evidence
DEMONSTRATED

Replay Evidence
DEMONSTRATED

Exit Criteria

E:11 shall be considered successful when:

A memory-bearing execution can be:

Persisted

Recovered

Reconstructed

Replayed


while preserving:

Identity Continuity

Boundary Ownership

Lifecycle State


and when replay can be demonstrated using persisted state recovered from the dedicated file-based persistent test provider.

The tranche must leave the programme in a position where the ECOS-E:10 Trust Audit can be rerun and produce materially different conclusions regarding:

Replay-Survivable

Identity Continuity

Recovery Evidence

Persistence Evidence


than the baseline established by ECOS-E:10.
