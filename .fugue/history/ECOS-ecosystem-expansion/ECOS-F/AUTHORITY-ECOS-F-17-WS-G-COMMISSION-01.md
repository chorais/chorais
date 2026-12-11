AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01
Applications, Runtime Surfaces & Stewardship Service Realisation

Authority: ECOS Authority
Act ID: AUTHORITY-ECOS-F-17-WS-G-COMMISSION-01
Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations
Workstream: T17-W1 (WS-G)
Status: COMMISSIONED
Classification: Proof Of Usability

1. Purpose

The Authority records:

Lattice Realised
(Tranche-15)

↓

Understanding Operationalised
(Tranche-16)


The purpose of WS‑G is:

Proof Of Usability.


The primary question is:

Can users,
operators,
developers
and applications

use the realised system?


without requiring knowledge of:

RTM

CEM

Verification Packs

Validation Harnesses


to achieve useful outcomes.

2. Foundational Inputs

WS‑G shall treat as authoritative:

Tranche-15 Foundations

WS-F Service Fabric

LRV2 Accepted Findings

Service Stewardship Model

Distributed Fabric Model

Operational Model

Knowledge Exchange Model


and shall not reopen any accepted architectural findings.

3. Core Principle

WS‑G shall realise:

Stewardship Services


rather than:

Arbitrary Applications.


The service model remains authoritative.

Operational surfaces exist because stewardship capabilities exist.

They do not exist merely because an API or UI can be created.

4. Minimum Stewardship Surfaces

Every stewardship domain shall define:

Operator Surface

Developer Surface

Service Surface


unless explicitly justified otherwise.

WSG-S1
Lattice Stewardship

Minimum surfaces:

Knowledge Artefact Import

Knowledge Artefact Export

Knowledge Artefact Inspection

Knowledge Artefact Query

Knowledge Artefact Lifecycle

Where Knowledge artefacts are assertions/relationships/engrams at the base storage level.

WSG-S2
Synaptic Stewardship

Minimum surfaces:

Relationship Inspection

Relationship Traversal

Contradiction Exploration

Relationship Stewardship

WSG-S3
Pathfinder Stewardship

Minimum surfaces:

Discovery

Navigation

Path Analysis

Collection Traversal

WSG-S4
Synthesis Stewardship

Minimum surfaces:

Understanding Generation

Perspective Execution

Lens Execution

Composition Review

WSG-S5
Iceberg Stewardship

Minimum surfaces:

Snapshot

Archive

Recovery

Rehydration

WSG-S6
RegistryHub Stewardship

Minimum surfaces:

Family Review

Registry Inspection

Registry Administration

Registry Change History

WSG-S7
Governance Framework

Minimum surfaces:

Review

Challenge

Approval

Decision

Audit

5. Operational Surface Classes

WS‑G may realise:

CLI

API

Service Interface

Developer SDK

Operator Surface

Administrative Surface


as appropriate.

6. Multi-Service Responsibility Analysis

The Authority requires explicit evaluation of service scaling and independence.

Question:

Which services may scale independently
without affecting understanding integrity?

7. Service Independence Matrix

Produce:

WSG-D1

Service Independence Matrix

Required columns:

Service	Read Heavy	Write Heavy	Stateful	Independently Scalable	Dependency Risk

8. Initial Architectural Assessment Areas

The review shall explicitly evaluate:

IA-1

Discovery Services

IA-2

Knowledge Services

IA-3

Exchange Services

IA-4

Governance Services

IA-5

Recovery Services

IA-6

Registry Services

IA-7

Understanding Services

9. Storage & Dissemination Review

The Authority requires a dedicated assessment of:

Filesystem

SQLite

Postgres

Future Store Classes


against the stewardship fabric.

The question is:

Do some services naturally require
multi-connection storage?

Do some services naturally tolerate
single-owner storage?

Where does dissemination occur?

10. Explicit Non-Goals

The review shall not assume:

Postgres Everywhere

One Storage Model

One Runtime Topology

One Scaling Pattern


without evidence.

11. Dissemination Model Review

The Authority records a distinction between:

Replication

Caching

Mirroring

Dissemination

Knowledge Transfer


and requires them to be analysed independently.

Particular focus:

Can read-heavy services
scale independently

while write-heavy stewardship
remains governed?

12. Storage Questions

Answer:

WSG-Q1
Which services require
shared persistence?

WSG-Q2
Which services can operate
from disseminated copies?

WSG-Q3
Which services require
strong governance coupling?

WSG-Q4
Which services naturally
scale horizontally?

WSG-Q5
Which services should never
be treated as stateless?

13. Acceptance Criteria
AC-WSG-1

Every stewardship service mapped.

AC-WSG-2

Every stewardship service owns at least one operational surface.

AC-WSG-3

Operator workflows defined.

AC-WSG-4

Developer workflows defined.

AC-WSG-5

Service boundaries justified.

AC-WSG-6

No service exists solely because of technical decomposition.

AC-WSG-7

Storage responsibilities identified.

AC-WSG-8

Dissemination responsibilities identified.

AC-WSG-9

Independent scaling characteristics documented.

AC-WSG-10

Independent reviewer can explain why each stewardship service exists.

14. Deliverables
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

WSG-D6

Usage & Workflow Assessment

WSG-D7

WS-G Determination Report

15. Authority Observation

The most important WS‑G question is not:

What commands should exist?


The most important question is:

What stewardship responsibility
is being exercised?


and only then:

What surface is required?

16. Authority Intent

The intended result is not simply:

A CLI

An API

A UI


The intended result is:

A usable Knowledge Fabric


where:

Understanding

Governance

Replay

Recovery

Traceability


are available to real users through operational surfaces while preserving the stewardship model already accepted by the programme.
