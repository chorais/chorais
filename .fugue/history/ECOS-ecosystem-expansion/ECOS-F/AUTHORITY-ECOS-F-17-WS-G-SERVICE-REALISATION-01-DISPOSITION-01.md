# AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01

Stewardship Service Realisation Programme
Phase‑1 Registry Service

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: DISPOSITION ISSUED

## 1. Disposition

PASS

The Authority accepts:

WSG-SR1
Registry Service Inventory

WSG-SR2
Registry Command Model

WSG-SR3
Registry Surface Matrix

WSG-SR4
Registry Scaling Analysis

WSG-SR5
Registry Storage Analysis

WSG-SR6
Registry Authority Boundary Analysis

WSG-SR7
Registry Determination Report

and determines:

WS-G Service Realisation

Phase‑1

COMPLETE · ACCEPTED.

## 2. Primary Determination

The Authority records:

RegistryHub

is

A Stewardship Service

and not:

The Registry.

The Registry remains defined by:

ADR-0151

ADR-0152

ADR-0153

ADR-0154

ADR-0155

ADR-0156

ADR-0157

ADR-0158

ADR-0159

and the accepted registry estates.

RegistryHub is accepted as:

A Runtime Realisation

of

Registry Capabilities, at a local instance level. In order to allow registry operations at a higher level within a network system or mesh, the definition as per ADRS-151 - 0159 should be implemented as well

## 3. Acceptance Criteria Determination

The Authority records:

AC-WSG-SR1
SATISFIED

AC-WSG-SR2
SATISFIED

AC-WSG-SR3
SATISFIED

AC-WSG-SR4
SATISFIED

AC-WSG-SR5
SATISFIED

AC-WSG-SR6
SATISFIED

AC-WSG-SR7
SATISFIED

AC-WSG-SR8
SATISFIED

and determines all Phase‑1 acceptance criteria satisfied.

## 4. RegistryHub Service Determination

The Authority accepts the service boundary:

Registry Discovery

Registry Inspection

Registry Query

Registry Family Discovery

Registry Resolution

Registry Validation

as the Phase‑1 RegistryHub responsibility set.

The Authority further records:

Registry Authority

Registry Governance

Registry Federation

Registry Trust

Registry Write APIs

remain outside Phase‑1 scope.

## 5. Scaling Determination

The Authority accepts:

Readers
=
Scale Independently

Writers
=
Governance Coupled

as the RegistryHub scaling posture of record.

The accepted findings are:

10 Readers
20 Readers
50 Readers

are fundamentally a storage-capacity concern, not a service-governance concern.

Conversely:

Concurrent Writers

remain governance-gated and located at the authoritative boundary.

## 6. Storage Determination

The Authority accepts:

| Store | Determination |
|---|---|
| Filesystem | Conditionally Suitable |
| SQLite | Conditionally Suitable |
| Postgres | Suitable |
| Future Stores | Candidate Only |

The Authority explicitly rejects:

Postgres Everywhere

as a programme doctrine.

Store selection remains a responsibility-context decision rather than an ideology.

## 7. Dissemination Determination

The Authority records:

Authority

↓

Dissemination

as the governing RegistryHub principle.

The accepted hierarchy is:

Registry
=
Authority

↓

RegistryHub
=
Steward

↓

Dissemination Copies

Caches

Replicas

Exchange Copies

Authority does not flow backwards through that chain.

## 8. Registry Resolve Determination

The Authority records:

registry resolve

as the only materially new Phase‑1 capability requiring future implementation.

The accepted behaviour shall remain:

Single Classification

Fail Closed

No Silent Fallback

consistent with:

ADR-0153.

## 9. Service Pattern Elevation

The Authority elevates the following from Phase‑1 findings into programme guidance for future service realisation workstreams.

SP-1
Stewardship Derivation

Service boundaries derive from stewardship responsibilities.

SP-2
Stateless Read Plane

Reading scales independently whenever possible.

SP-3
Governed Write Plane

Writing remains coupled to governance.

SP-4
Revision-Disclosed Dissemination

Copies must disclose their revision position.

SP-5
Fail-Closed Posture

No silent fallback.

No silent degradation.

SP-6
Hybrid Surface Maturity

CLI

↓

SDK

↓

Service API

as capability maturity increases.

These six service-pattern invariants shall be explicitly reviewed by:

Pathfinder

Synthesis

Governance

Iceberg

during subsequent service-realisation phases.

## 10. Authority Observation

The most important result of Phase‑1 is not RegistryHub itself.

The most important result is that the programme now possesses:

A Reusable Service Pattern.

Future stewardship services no longer need to invent their structure independently.

## 11. Authority Direction

The next natural workstream is:

Phase-2

Pathfinder Service

using the accepted service-pattern invariants established by Phase‑1.

Before implementation, Pathfinder shall explicitly disposition:

SP-1

SP-2

SP-3

SP-4

SP-5

SP-6

and justify any deviation.

## FINAL DETERMINATION

RegistryHub Service Pattern

COMPLETE
ACCEPTED

SERVICE BOUNDARIES DEFINED

AUTHORITY BOUNDARIES DEFINED

SCALING MODEL DEFINED

DISSEMINATION MODEL DEFINED

The programme now possesses its first accepted stewardship-service realisation pattern of record.
