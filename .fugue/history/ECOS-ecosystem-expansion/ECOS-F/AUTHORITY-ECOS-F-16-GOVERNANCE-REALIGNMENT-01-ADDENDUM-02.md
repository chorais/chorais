AUTHORITY-ECOS-F-16-GOVERNANCE-REALIGNMENT-01
ADDENDUM-02
Stewardship-Service Realisation & Operational Surface Alignment

Authority: ECOS Authority
Parent Act: AUTHORITY-ECOS-F-16-GOVERNANCE-REALIGNMENT-01
Status: ACTIVE ADDENDUM

1. Purpose

The Authority records that the original:

WS-G


charter correctly established ownership of:

Applications

Runtime Surfaces

Operator Tooling

Developer Tooling

Service APIs


However, subsequent review of the accepted:

Shared Understanding Corpus

Service Stewardship Model

Distributed Fabric Model

Operational Model


clarifies the intended architectural direction.

WS‑G is not merely an application workstream.

WS‑G is the operational realisation of the stewardship services already defined within the Knowledge Fabric.

2. Authoritative Service Model

The following stewardship services remain the authoritative conceptual decomposition:

Lattice
Knowledge Stewardship

Synaptic
Relationship Stewardship

Pathfinder
Discovery Stewardship

Synthesis
Understanding Stewardship

Iceberg
Preservation Stewardship

RegistryHub
Registry Stewardship

Governance Framework
Governance Stewardship


These boundaries remain authoritative. service-nomenclature-and-stewardship-model.md

3. Operational Surface Clarification

WS‑G shall realise operational surfaces for stewardship services.

The primary unit of design is therefore:

Stewardship Capability


rather than:

Application Screen

Service Endpoint

CLI Command


alone.

Operational surfaces exist because stewardship capabilities exist.

4. Stewardship → Surface Mapping

Minimum mapping:

Stewardship Service	Example Operational Surfaces
Lattice	Assertion import, lifecycle operations, provenance inspection, collection operations
Synaptic	Relationship exploration, contradiction review, traversal analysis, relationship stewardship
Pathfinder	Discovery sessions, navigation workflows, traversal tooling
Synthesis	Perspective execution, understanding generation, reasoning workflows
Iceberg	Snapshot, archive, recovery, rehydration tooling
RegistryHub	Registry inspection, registration, definition management
Governance Framework	Review, challenge, approval, decision and policy administration

These are examples only and not an exhaustive inventory.

5. LRV2 Relationship

The Authority records:

LRV2


continues to validate:

Operational Behaviour

Persistence

Evolution

Exchange

Recovery

Governance


inside the service fabric.

LRV2 does not own the long-term operational surfaces themselves.

Those belong to:

WS-G.

6. WS-S Relationship

The Authority further records:

WS-S


remains responsible for:

Identity

Authentication

Authorisation

RBAC

Trust

Secrets

Keys

Encryption

Federated Trust


and related controls.

WS‑G may expose operational surfaces that consume security services.

WS‑G shall not redefine security policy.

7. Service Independence Requirement

The accepted distributed-fabric direction requires:

Logical Unity

Physical Distribution.


distributed-fabric-model.md

Operational surfaces must therefore support:

Independent Deployment

Independent Scaling

Independent Lifecycle Management


for stewardship services.

The runtime is not required to scale uniformly.

For example:

Discovery

Understanding

Governance

Recovery

Knowledge Exchange


may all have different scale profiles.

8. Future WS-G Acceptance Criteria Additions
AC-WSG-1

Every operational surface maps to a stewardship responsibility.

AC-WSG-2

No operational surface exists without a governing stewardship owner.

AC-WSG-3

Every stewardship service possesses at least one operator-facing surface where applicable.

AC-WSG-4

Every stewardship service possesses at least one developer-facing surface where applicable.

AC-WSG-5

Every operational surface is traceable through:

Stewardship Service

↓

Capability

↓

Implementation

↓

Evidence

AC-WSG-6

Operational surfaces preserve lineage, governance and replay.

9. Traceability Requirement

Future WS‑G deliverables shall be incorporated into:

RTM

CEM

Operational Realisation Crosswalk


and must explicitly reference:

Shared Understanding

Platform Decisions

Implementation Architecture

WS-F Models


where appropriate.

10. Architectural Determination

The Authority records that:

The Knowledge Fabric


is not evolving toward:

One Application.


It is evolving toward:

One Logical Fabric

Many Stewarded Services

Many Operational Surfaces.


The stewardship model remains the primary organising principle.

11. Authority Observation

LRV proved:

Understanding Exists.


WS‑F proved:

Understanding Can Be Distributed.


LRV2 is proving:

Understanding Can Live.


WS‑G is expected to prove:

Understanding Can Be Used.


through the stewardship services already defined within the accepted Knowledge Fabric architecture.

12. Authority Intent

Future users, operators and developers should interact with:

Lattice

Synaptic

Pathfinder

Synthesis

Iceberg

RegistryHub

Governance


as meaningful stewardship capabilities rather than a collection of unrelated technical endpoints.

WS‑G therefore exists to realise the operational expression of the stewardship architecture already accepted by the programme.
