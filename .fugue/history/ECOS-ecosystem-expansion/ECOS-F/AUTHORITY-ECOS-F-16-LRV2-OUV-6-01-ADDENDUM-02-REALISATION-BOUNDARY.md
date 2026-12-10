AUTHORITY-ECOS-F-16-LRV2-OUV-6-01
ADDENDUM-02
Realisation Boundary Note

Authority: ECOS Authority
Parent Scenario: OUV‑6 Governed Runtime Behaviour
Status: ACTIVE ADDENDUM

1. Purpose

The Authority records that the distinction between:

Implementation Evidence


and:

Operational Evidence


is now a first-class concern of LRV2.

The purpose of this note is to prevent future ambiguity concerning:

What was implemented

What was exercised

What was proven


during Tranche-16.

2. Realisation Boundary

The Authority records:

WS-F

↓

Implementation Evidence

↓

LRV2

↓

Operational Evidence


as the governing validation sequence for Tranche‑16.

3. Exchange Fabric Determination

The Authority records that:

internal/exchange/*


cmd/lattice-exchange/*


were realised as implementation work during:

WS-F.


The Model‑1 Exchange Fabric therefore exists as:

Accepted Implementation Evidence.


before any OUV scenario executes.

4. OUV-1 Through OUV-6 Determination

The Authority records that:

OUV-1

OUV-2

OUV-3

OUV-4

OUV-5

OUV-6


are operational validation activities and are not implementation activities.

No capability is considered operationally validated merely because it is implemented.

5. Traceability Requirement

Every accepted OUV capability shall trace through:

WS-F Design

↓

Implementation

↓

Operational Scenario

↓

Evidence

↓

Disposition


without omission.

This satisfies:

AC-LRV2-21

AC-LRV2-22

6. OUV-6 Reporting Requirement

Every OUV‑6 evidence package shall contain:

RB-1

Realisation Boundary Section


Required content:

Capability

WS-F Source

Implementation Location

Operational Scenario

Evidence Path

RB-2

Implementation Separation Statement


Required declaration:

No Go implementation was created
or modified during the OUV execution sequence.


or:

Implementation changed
before operational execution.


with explanation.

7. Authority Observation

An operational success is meaningful only when it can be shown to arise from:

Previously accepted implementation


rather than:

Mid-scenario modification.


This distinction is therefore part of the operational evidence chain.

8. Authority Intent

Future reviewers must be able to answer:

Was the capability implemented?

Was the capability exercised?

Was the capability proven?


independently.

The Realisation Boundary exists to preserve that separation.
