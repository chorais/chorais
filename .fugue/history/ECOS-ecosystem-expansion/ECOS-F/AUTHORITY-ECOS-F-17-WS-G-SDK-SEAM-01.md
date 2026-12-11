# AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01

# SDK Boundary, Runtime Surface & Developer Integration Assessment

**Authority:** ECOS Authority
**Act ID:** AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01
**Programme:** ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
**Workstream:** T17-W1 (WS-G)
**Status:** COMMISSIONED
**Classification:** Developer Experience & Runtime Surface Boundary Review

---

## 1. Purpose

The Authority records the accepted finding from:

WSG-D4
Developer Surface Inventory


that:

The CLI is the current integration surface.

A public SDK does not yet exist.


and that:

internal/


continues to provide module-private implementation surfaces rather than a supported external developer interface.

This commission exists to determine:

Should Lattice expose
a supported SDK surface?

If so,

what belongs in it?

What must remain internal?

## 2. Core Questions
SDK-1
What does a developer
actually need
to build against Lattice?

SDK-2
Which capabilities
are currently only available
through CLI invocation?

SDK-3
Which capabilities
must remain internal implementation details?

SDK-4
Can a stable SDK exist
without undermining replay,
governance,
traceability
or stewardship boundaries?

## 3. Explicit Boundary

This commission shall not create:

A Public SDK


and shall not modify:

Runtime Behaviour

Governance Behaviour

Replay Behaviour

Recovery Behaviour


The purpose is:

Assessment

Classification

Boundary Definition.

## 4. Inputs Of Record

Treat as authoritative:

WSG-D1
Service Independence Matrix

WSG-D2
Storage & Dissemination Analysis

WSG-D3
Operator Surface Inventory

WSG-D4
Developer Surface Inventory

WSG-D5
Stewardship Service Realisation Plan

WSG-C1
EX-CONF

WSG-C2
EX-EXCH

WSG-C3
EX-LENS-101


together with:

RTM

CEM

Build-Realisation

lrv Protection Addendum

## 5. Mandatory Analysis Areas
SA-1
CLI Surface Audit

Classify every:

cmd/lattice

cmd/lattice-exchange

cmd/lifecycle

cmd/understanding


surface as:

SDK Candidate

CLI Only

Internal Only

SA-2
Package Boundary Audit

Review:

internal/


and determine:

Must Remain Internal

Could Become Public

Requires Facade

SA-3
Stewardship Surface Audit

For every stewardship domain:

Lattice

Synaptic

Pathfinder

Synthesis

Iceberg

RegistryHub

Governance


identify:

Developer Need

Potential SDK Surface

Potential API Surface

SA-4
Runtime Surface Audit

Determine whether the preferred developer experience is:

CLI

SDK

HTTP/API

Hybrid


per stewardship responsibility.

## 6. SDK Design Principles

Any future SDK must preserve:

Governance

Replay

Recovery

Traceability

Evidence Lineage

Stewardship Ownership


and must not expose:

Implementation Internals


as public contracts.

## 7. Exclusions

This commission shall not:

Publish SDK Packages

Create Public APIs

Refactor internal packages

Modify runtime behaviour


Those remain future work.

## 8. Deliverables
SDK-D1

CLI Surface Audit

SDK-D2

Package Boundary Assessment

SDK-D3

Stewardship Surface Matrix

SDK-D4

Developer Experience Analysis

SDK-D5

SDK Suitability Assessment

SDK-D6

SDK Determination Report

## 9. Acceptance Criteria
AC-SDK-1

All CLI surfaces classified.

AC-SDK-2

All stewardship domains reviewed.

AC-SDK-3

All proposed SDK surfaces traceable to stewardship responsibilities.

AC-SDK-4

No stewardship boundary violated.

AC-SDK-5

No replay/governance assumptions weakened.

AC-SDK-6

Independent reviewer can explain:

Why an SDK should exist

or

Why it should not.

## 10. Quantitative Thresholds
TD-SDK-1
100%


of realised command surfaces classified.

TD-SDK-2
100%


of stewardship domains reviewed.

TD-SDK-3
0


unclassified surface candidates.

TD-SDK-4
0


unjustified public-surface proposals.

## 11. Authority Observation

The current platform successfully supports:

Operator Usage

Developer Experimentation

Operational Validation


through command instruments.

The unresolved question is whether:

Developer Integration


should continue through commands or evolve into a supported SDK surface.

## 12. Authority Intent

The purpose is not to decide:

How to implement an SDK.


The purpose is to determine:

Whether an SDK is appropriate,

What it should expose,

What it must never expose,

How it fits within
the stewardship model.


Only after that determination should any public developer surface be realised.

---

# AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01

# ADDENDUM-01

# SDK Boundary Audit Checklist & Decision Matrix

**Authority:** ECOS Authority
**Parent Act:** AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01
**Status:** ACTIVE ADDENDUM
**Classification:** Developer Surface Evaluation

---

## 1. Purpose

The Authority records that the SDK review is not a request to:

Create An SDK.


It is a request to determine:

What should become an SDK?

What should remain a CLI?

What should remain internal?

What should become a service API?


The purpose of this addendum is to provide:

Audit Criteria

Decision Criteria

Boundary Tests

Acceptance Criteria


for that determination.

## 2. SDK Audit Checklist

Every candidate capability shall pass through all of the following reviews.

SDK-X1
Stewardship Review
□ Stewardship domain identified

□ Stewardship responsibility identified

□ Stewardship owner identified

□ Governance owner identified

SDK-X2
Runtime Location Review
□ Runtime implementation located

□ CLI implementation located

□ Service implementation located

□ Contract implementation located

SDK-X3
Traceability Review
□ RTM reference exists

□ CEM reference exists

□ Acceptance act exists

□ Operational evidence exists

SDK-X4
Stability Review
□ Behaviour stable

□ Replay behaviour stable

□ Governance behaviour stable

□ Recovery behaviour stable

SDK-X5
External Usefulness Review
□ External developer value exists

□ Repeated workflow exists

□ Public semantics understandable

□ Usability justification recorded

SDK-X6
Protection Review
□ No evidence lineage violation

□ No governance leakage

□ No replay doctrine violation

□ No authority boundary violation

## 3. SDK Decision Matrix

Every evaluated capability shall be assigned exactly one outcome.

OUTCOME-A
CLI Surface Only

Criteria:

Operational

Human-facing

Procedural

Low reusability


Examples:

doctor

status

diagnostics

audit


Typical result:

Remain CLI.

OUTCOME-B
Public SDK Candidate

Criteria:

Reusable

Deterministic

Stable

Stewardship-owned

Developer-facing


Examples may include:

Knowledge Query

Knowledge Inspection

Knowledge Import

Exchange Operations


when maturity supports them.

Typical result:

Candidate Public SDK.

OUTCOME-C
Service API Candidate

Criteria:

Multi-consumer

Network-oriented

Operational

Stewardship-scoped


Typical result:

Future Service Interface.

OUTCOME-D
Internal Only

Criteria:

Implementation Detail

Replay Mechanism

Governance Mechanism

Conditioning Mechanism


Typical result:

Remain Internal.

## 4. Required Matrix

Produce:

SDK-M1

SDK Boundary Matrix

Required columns:

Capability	Stewardship Domain	Current Surface	Proposed Surface	Decision	Justification

## 5. Additional Runtime Review

For every item in:

cmd/lattice

cmd/lattice-exchange

cmd/lifecycle

cmd/understanding


determine whether the surface is:

Operator

Developer

Both


and whether it belongs in:

CLI

SDK

API


or a combination.

## 6. Protection Of lrv

The Authority reiterates:

lrv


is excluded from SDK extraction analysis.

It is:

Reference Runtime

Protected Programme Asset


and shall remain:

Separate

Canonical

Authority-Controlled


except through explicit Authority acts.

## 7. Strong Acceptance Criteria
AC-SDK-7

Every command surface classified.

AC-SDK-8

Every stewardship domain represented.

AC-SDK-9

No SDK proposal lacks a business or stewardship justification.

AC-SDK-10

No internal-only capability promoted without explicit reasoning.

AC-SDK-11

Every candidate SDK capability possesses accepted evidence.

AC-SDK-12

Independent reviewer can explain why a capability belongs in CLI, SDK, API or internal-only.

## 8. Quantitative Thresholds
TD-SDK-5
100%


of realised command surfaces classified.

TD-SDK-6
100%


of proposed SDK surfaces traced to accepted evidence.

TD-SDK-7
0


unjustified SDK candidates.

TD-SDK-8
0


unclassified runtime surfaces.

## 9. Non-Goals

The SDK review shall not:

Publish APIs

Publish SDK packages

Refactor internal packages

Create service interfaces


Those are future implementation activities.

The purpose is:

Classification

Governance

Boundary Definition.

## 10. Authority Observation

The most common failure mode in platform programmes is:

Everything becomes public.


followed by:

Nothing can change.


This review exists specifically to prevent that outcome.

The goal is not maximum exposure.

The goal is:

Intentional Exposure.

## 11. Authority Intent

A successful SDK review should leave the programme with:

A Clear CLI Boundary

A Clear SDK Boundary

A Clear Service API Boundary

A Clear Internal Boundary


while preserving:

Governance

Replay

Recovery

Traceability

Evidence Lineage

Stewardship.


Only then should any future SDK or service-interface realisation be authorised.
