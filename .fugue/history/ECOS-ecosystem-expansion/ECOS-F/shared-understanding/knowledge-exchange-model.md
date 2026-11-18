# ECOS-F Shared Understanding

## F:11 - Knowledge Exchange Model

### Version 1

**Status:** Discovery Draft

**Purpose:** Establish a shared conceptual understanding of Knowledge Exchange, Federation, Trust, Provenance Preservation, Governance Alignment and the movement of Knowledge Artefacts between independent Lattice Fabrics.

---

# 1. Scope

This interview focuses on:

```text
Independent Lattices

Knowledge Exchange

Knowledge Federation

Subscriptions

Sharing

Trust

Governance Alignment

Cross-Lattice Discovery

Cross-Lattice Understanding

Cross-Lattice Collections

Cross-Lattice Engrams
```

The purpose of this document is not to define internal node-to-node exchange within a single Lattice.

That responsibility belongs to:

```text
F:10 Distributed Fabric Model
```

This interview concerns:

```text
Lattice-to-Lattice
```

interaction.

---

# 2. Foundational Principle

Knowledge Exchange occurs between independent Knowledge Fabrics.

Knowledge Exchange is governed before it is connected.

Federation is primarily a governance concern.

Federation is secondarily a networking concern.

---

## Principle

The question is not:

```text
Can Lattice A connect to Lattice B?
```

The question is:

```text
Should Lattice A be permitted
to interact with Lattice B?
```

---

# 3. Lattice Boundary Models

## F:11.1

Multiple Lattices may exist within the wider ecosystem.

Mesh boundaries and Lattice boundaries are independent concerns.

---

# Model 1 - Intra-Mesh Multi-Lattice

A single mesh contains multiple Lattices.

---

## Example

```text
Shared Mesh

Shared RegistryHub

Shared Governance

        │

 ┌──────┴──────┐

Lattice A   Lattice B
```

---

## Characteristics

```text
Shared Infrastructure

Shared Governance

Shared RegistryHub

Shared Identity Model
```

with:

```text
Separate Knowledge Strata
```

---

## Purpose

Examples:

```text
Security Separation

Operational Separation

Research Segregation

Regulatory Isolation

Organisational Division
```

---

## Principle

Multiple Knowledge Fabrics may coexist inside a single mesh.

---

# Model 2 - Multi-Surface Multi-Lattice

Multiple Lattices expose independent surfaces.

---

## Example

```text
Shared Mesh

Shared RegistryHub

Shared Governance

        │

 ┌──────┴──────┐

finance.company.net

research.company.net
```

---

## Characteristics

```text
Separate APIs

Separate Endpoints

Separate Client Access
```

while maintaining:

```text
Shared Infrastructure
```

if desired.

---

## Purpose

Provide stronger operational separation while retaining shared ecosystem capabilities.

---

# Model 3 - Inter-Mesh Federation

Independent ecosystem deployments interact.

---

## Example

```text
Organisation A

        ↔

Organisation B
```

---

or

```text
Personal Lattice

        ↔

Enterprise Lattice
```

---

## Characteristics

```text
Separate Meshes

Separate Governance

Separate RegistryHub

Separate Identities

Separate Operators
```

---

## Principle

Inter-Mesh Federation represents the strongest form of lattice separation.

---

## F:11.1 Finding

Multiple Lattices may coexist within a single mesh or across multiple meshes.

Lattice boundaries, mesh boundaries and governance boundaries are independent concerns.

---

# 4. Governance First Exchange

## F:11.2

Knowledge Exchange is controlled by governance.

Topology alone never grants access.

---

## Principle

Access is determined through:

```text
Governance

Trust

Authorisation

Classification

Policy Alignment
```

before any knowledge exchange occurs.

---

## Exchange Rule

The existence of connectivity does not imply:

```text
Visibility

Subscription

Discovery

Exchange

Federation
```

rights.

---

## Governance Alignment

Knowledge exchange requires compatible governance postures.

---

### Example

```text
Lattice A

Classification:
    Internal

        ↓

Lattice B

Classification:
    Public Only
```

may prohibit exchange.

---

## Principle

Governance alignment determines knowledge exchange eligibility.

---

## F:11.2 Finding

Knowledge exchange is governed before it is connected.

Governance alignment is a prerequisite for federation, subscription and exchange.

---

# 5. Exchangeable Artefacts

## F:11.3

Knowledge exchange occurs through artefacts.

---

## Candidate Artefacts

```text
Assertions

Relationships

Engrams

Collections
```

---

## Exchange Principle

Knowledge artefacts remain independently addressable.

Exchange should preserve artefact identity wherever practical.

---

## F:11.3 Finding

Assertions, Relationships, Engrams and Collections are first-class exchangeable artefacts within the Knowledge Fabric.

---

# 6. Collection Exchange

## F:11.4

Collections may be exchanged independently from their contents.

---

## Principle

Collection visibility does not imply artefact visibility.

---

## Example

```text
Collection Visible

        ↓

Contains Assertions

        ↓

Assertions Restricted
```

---

## Result

A Collection may be visible while:

```text
Assertions

Relationships

Engrams
```

remain inaccessible.

---

## Candidate Operations

```text
Expose Collection

Subscribe Collection

Mirror Collection

Federate Collection
```

---

## F:11.4 Finding

Collection visibility and artefact visibility are independent governance decisions.

---

# 7. Engram Exchange

## F:11.5

Engrams may participate in knowledge exchange.

---

## Principle

Engrams represent Understanding.

Understanding may be shared.

---

## Example

```text
Organisation A

Travel Engram

        ↓

Organisation B
```

---

## Candidate Operations

```text
Export

Import

Subscribe

Mirror

Review
```

---

## Governance Principle

Imported Engrams remain subject to:

```text
Trust

Governance

Review

Re-Evaluation
```

within the receiving lattice.

---

## F:11.5 Finding

Engrams are exchangeable knowledge artefacts and remain subject to local governance and trust evaluation after import.

---

# 8. Discovery Across Boundaries

## F:11.6

Discovery may cross lattice boundaries.

---

## Principle

Cross-Lattice Discovery is permitted only where governance allows.

---

## Example

```text
Discovery

        ↓

Lattice A

        ↓

Lattice B
```

---

## Requirements

```text
Authorisation

Trust

Visibility

Federation Agreement
```

---

## F:11.6 Finding

Cross-Lattice Discovery is a governance-controlled capability rather than a networking capability.

---

# 9. Understanding Across Boundaries

## F:11.7

Understanding may consume imported knowledge.

---

## Principle

Understanding should not create runtime dependencies upon remote knowledge fabrics.

---

## Known-As-At-Creation Principle

Imported knowledge becomes:

```text
Known-As-At-Creation Knowledge
```

within the receiving lattice.

---

## Rules

Engrams should not maintain:

```text
Remote Assertion References

Remote Relationship References

Remote Engram References
```

as runtime dependencies.

---

## Benefits

```text
Resilience

Offline Operation

Governance Simplicity

GDPR Compliance

Reduced Coupling
```

---

## F:11.7 Finding

Cross-Lattice Understanding should consume imported knowledge rather than maintain runtime dependencies upon remote knowledge fabrics.

---

# 10. Trust And Provenance

## F:11.8

Trust survives exchange through provenance preservation.

---

## Principle

Knowledge exchange must preserve provenance.

---

## Candidate Elements

```text
Originating Lattice

Originating Mesh

Originating Author

Confidence

Evidence

Governance Metadata

Lineage
```

---

## Exchange Rule

Imported artefacts extend provenance.

Imported artefacts do not replace provenance.

---

## F:11.8 Finding

Knowledge exchange preserves and extends provenance rather than replacing provenance.

---

# 11. Cross-Organisational Exchange

## F:11.9

Cross-organisational exchange requires additional governance controls.

---

## Candidate Constraints

```text
Data Protection

Privacy

GDPR

Classification

Contractual Restrictions

Jurisdiction
```

---

## Principle

Cross-organisational federation is an explicit governance decision.

---

## Default Position

Cross-organisational exchange should be denied unless explicitly permitted.

---

## F:11.9 Finding

Cross-organisational knowledge exchange is a governance-controlled activity requiring explicit policy alignment.

---

# 12. Exchange Re-Evaluation

## F:11.10

Imported knowledge participates in Mesh Re-Evaluation.

---

## Principle

Knowledge exchange expands understanding.

Knowledge exchange does not bypass validation.

---

## Candidate Outcomes

```text
Accepted

Enriched

Contradictory

Governance Review

Understanding Review
```

---

## F:11.10 Finding

Imported knowledge participates in local knowledge re-evaluation and may influence confidence, relationships, governance and understanding without bypassing existing fabric controls.

---

# 13. F:11 Core Principles

## F:11.11 Finding

Multiple Lattices may exist within a single mesh or across multiple meshes.

---

## F:11.12 Finding

Knowledge exchange is governed before it is connected.

---

## F:11.13 Finding

Federation is primarily a governance activity rather than a networking activity.

---

## F:11.14 Finding

Collection visibility does not imply artefact visibility.

---

## F:11.15 Finding

Cross-Lattice Understanding should use imported knowledge snapshots rather than remote runtime dependencies.

---

## F:11.16 Finding

Knowledge exchange preserves provenance, lineage and governance context wherever possible.

---

## F:11.17 Finding

Imported knowledge remains subject to local governance, trust evaluation and re-evaluation processes.

---

## F:11.18 Finding

Cross-organisational federation requires explicit governance alignment and should not be assumed by the existence of connectivity.


# 14. Exchange Modes

## F:11.11

Knowledge Exchange supports multiple exchange modes.

Each mode establishes a different relationship between participating lattices.

Exchange modes are governed by:

```text
Trust

Governance

Authorisation

Federation Agreements
```

rather than connectivity alone.

---

# Import

## Purpose

Create an independent local copy of knowledge.

---

## Behaviour

```text
Source Lattice

        ↓

Export

        ↓

Import

        ↓

Destination Lattice
```

---

## Characteristics

```text
Knowledge Copied

Independent Lifecycle

Independent Re-Evaluation

Independent Governance
```

---

## Principle

After import the destination lattice owns its local copy.

Subsequent changes are independent unless additional exchange occurs.

---

# Shared Reference

## Purpose

Provide visibility without duplication.

---

## Behaviour

```text
Knowledge

        ↓

Reference

        ↓

Destination Visibility
```

---

## Characteristics

```text
Knowledge Not Copied

Remote Resolution

Revocable

Governed
```

---

## Principle

Shared references do not imply ongoing availability.

References remain subject to source governance.

---

# Subscription

## Purpose

Provide awareness of knowledge changes.

---

## Behaviour

```text
Event Raised

        ↓

Subscriber Notified

        ↓

Optional Retrieval
```

---

## Principle

Subscription provides awareness.

Subscription does not necessarily provide knowledge.

---

## Trust-Sensitive Delivery

Low Trust:

```text
Event Only
```

Example:

```text
Artefact Updated
```

---

Medium Trust:

```text
Event
+
Metadata
```

---

High Trust:

```text
Event
+
Artefact
```

---

# Mirror

## Purpose

Maintain aligned knowledge estates.

---

## Characteristics

```text
High Trust

Strong Governance Alignment

Operational Replication
```

---

## Typical Uses

```text
Disaster Recovery

Regional Deployment

Operational Replica

Continuity
```

---

## Principle

Mirror is a survivability capability rather than a sharing capability.

---

# Federation

## Purpose

Establish trusted cooperation between independent lattices.

---

## Characteristics

```text
Discovery

Subscriptions

References

Imports
```

subject to governance agreement.

---

## Principle

Federation establishes governed cooperation.

Federation does not automatically grant visibility.

---

## F:11.19 Finding

Exchange modes are governance-driven and trust-driven rather than connectivity-driven.

---

## F:11.20 Finding

Subscription provides awareness.

Import provides independence.

Shared references provide governed visibility.

Mirror provides survivability.

Federation provides trusted service cooperation.

--- 

# 15. Governance Alignment

## F:11.12

Governance alignment determines the permitted exchange relationship between lattices.

---

# Governance Alignment Levels

## Level 0 - No Trust

```text
No Exchange

No Federation

No Discovery

No Subscription
```

---

## Level 1 - Governance Equivalence

Participating lattices adopt the same governance posture.

---

## Characteristics

```text
Highest Trust

Strongest Guarantees

Reduced Translation
```

---

## Principle

Agreement Through Equivalence.

---

## Level 2 - Governance Mapping

Independent governance models are connected through explicit mappings.

---

## Example

```text
Confidential

        ↔

Internal
```

through agreed governance translation.

---

## Principle

Agreement Through Mapping.

---

## Level 3 - Governance Negotiation

Participating lattices negotiate capabilities.

---

## Example

Source:

```text
Import

Subscription
```

Destination:

```text
Subscription
```

Result:

```text
Subscription
```

---

## Principle

Agreement Through Intersection.

---

# Bridge Lattice Pattern

## Purpose

Provide a dedicated governance boundary for knowledge exchange.

---

## Example

```text
Organisation A

Lattice X

        ↓

Exchange

        ↓

Bridge Lattice Z

        ↑

Exchange

Organisation B

Lattice Y
```

---

## Characteristics

```text
Shared Governance Posture

Explicit Exchange Policies

Controlled Visibility

Independent Primary Lattices
```

---

## Principle

Primary organisational lattices remain autonomous.

Knowledge intended for exchange is published into the Bridge Lattice.

---

## Benefits

```text
Governance Clarity

Strong Auditability

Reduced Coupling

GDPR Alignment

Controlled Knowledge Sharing
```

---

## F:11.21 Finding

Governance alignment may be achieved through equivalence, mapping or negotiation.

---

## F:11.22 Finding

Bridge Lattices provide the preferred pattern for cross-organisational federation and knowledge exchange.

---

## F:11.23 Finding

Knowledge exchange rights are determined by governance alignment rather than topology.

---

# 16. Subscription Semantics

## F:11.13

Subscriptions provide continuing awareness of change.

---

# Subscription Model

Subscriptions establish awareness relationships.

---

## Artefact Subscriptions

Examples:

```text
Assertion

Relationship

Engram

Collection
```

subscriptions.

---

## Collection Subscriptions

Example:

```text
Research Collection

        ↓

Subscription
```

Future Collection activity becomes visible according to governance rules.

---

## Event Types

Examples:

```text
Created

Updated

Retired

Governance Changed

Confidence Changed
```

---

# Delivery Levels

## Event Only

Example:

```text
Artefact Updated
```

---

## Event Plus Metadata

Example:

```text
Artefact Updated

Confidence Changed

Classification Changed
```

---

## Event Plus Artefact

The artefact itself is delivered.

---

## Principle

Delivery level is determined by trust and governance posture.

---

# Pull Model

Subscriptions may require:

```text
Receive Event

        ↓

Request Artefact

        ↓

Governance Validation

        ↓

Delivery
```

---

## Principle

Subscription does not bypass authorisation.

---

# Subscription Lifecycle

Subscriptions may be:

```text
Created

Suspended

Resumed

Terminated
```

---

## Principle

Subscriptions remain governed relationships throughout their lifecycle.

---

## F:11.24 Finding

Subscriptions establish continuing awareness relationships without implying ownership or visibility.

---

## F:11.25 Finding

Subscription events may expose differing levels of information according to governance and trust posture.

---

## F:11.26 Finding

Subscription awareness and artefact visibility are independent concerns.

Receiving an event does not imply the right to retrieve the associated artefact.


---

# 17. Provenance Extension

## F:11.14

Knowledge exchange preserves provenance while respecting governance and regulatory boundaries.

---

## Provenance Principle

Imported knowledge must preserve sufficient provenance to:

```text
Establish Trust

Support Audit

Support Governance

Support Re-Evaluation
```

---

## Provenance Minimisation Principle

Imported knowledge should not automatically inherit the complete provenance estate of the source lattice.

---

## Candidate Imported Provenance

```text
Source Lattice

Source Organisation

Confidence

Accepted Status

Governance Classification

Import Timestamp
```

---

## Candidate Restricted Provenance

Examples:

```text
Internal Discussions

Private Governance Decisions

Sensitive Evidence

Protected Sources

Commercial Information
```

may remain within the originating lattice.

---

## Principle

Provenance is governed.

Not all provenance is exchangeable.

---

## Provenance Extension

Imported artefacts extend provenance.

Example:

```text
Created In Lattice A

        ↓

Imported To Lattice B

        ↓

Re-Evaluated In Lattice B
```

Both histories remain visible.

---

## F:11.27 Finding

Knowledge exchange preserves provenance but may intentionally minimise provenance detail to satisfy governance, privacy and regulatory requirements.

---

## F:11.28 Finding

Imported knowledge extends provenance chains rather than replacing them.


---
# 18. Exchange Trust Model

## F:11.15

Trust determines which exchange modes are permitted between lattices.

---

## Trust Levels

```text
None

Limited

Moderate

Strong

Equivalent
```

---

## Trust Influence

Trust may influence:

```text
Subscription Detail

Reference Visibility

Import Rights

Discovery Rights

Federation Rights

Mirror Rights
```

---

## Principle

Trust extends capability.

Governance constrains capability.

---

## F:11.29 Finding

Trust and governance jointly determine the effective exchange relationship between participating lattices.

---


# 19. Federation And Exchange Agreements

## F:11.16

Knowledge Exchange occurs through explicit agreements.

---

# Agreement Types

```text
Federation Agreement

Subscription Agreement

Mirror Agreement

Bridge Lattice Agreement
```

---

# Agreement Contents

Examples:

```text
Allowed Artefacts

Permitted Exchange Modes

Trust Level

Governance Mapping

Retention Rules

Audit Requirements

Termination Rules
```

---

# Breach Behaviour

When an agreement is violated:

```text
Visibility Revocation

Subscription Suspension

Federation Suspension

Governance Escalation

Audit Investigation
```

may occur.

---

# Principle

Knowledge exchange remains revocable.

---

# Agreement Termination

Termination may require:

```text
Subscription Removal

Reference Revocation

Future Exchange Prevention

Governance Review
```

---

## Principle

Agreement termination does not automatically remove previously imported knowledge.

Imported knowledge remains subject to local governance policies.

---

## F:11.30 Finding

Knowledge exchange requires explicit agreements defining permitted artefacts, exchange modes, governance obligations and trust expectations.

---

## F:11.31 Finding

Exchange agreements are revocable and remain subject to ongoing governance validation.

---

## F:11.32 Finding

Termination of knowledge exchange affects future exchange rights but does not automatically invalidate previously imported knowledge.

---

# Open Questions Register

## F11-OQ1 - Governance Model Interoperability

Governance alignment has been established through:

```text
Equivalence

Mapping

Negotiation
```

The formal representation of governance mappings remains undefined.

Examples:

```text
Classification Mappings

Trust Mappings

Role Mappings

Policy Mappings
```

Current Status:

Open

---

## F11-OQ2 - Provenance Exchange Boundaries

Knowledge exchange may preserve only a subset of available provenance.

The precise rules determining:

```text
Mandatory Provenance

Optional Provenance

Restricted Provenance

Private Provenance
```

remain undefined.

Current Status:

Open

---

## F11-OQ3 - Shared Reference Lifecycle

Shared References have been established as a first-class exchange mode.

The long-term behaviour of:

```text
Reference Expiry

Reference Revocation

Reference Redirection

Reference Migration
```

requires further definition.

Current Status:

Open

---

## F11-OQ4 - Subscription Scale Characteristics

Subscription behaviour has been established conceptually.

Operational characteristics for:

```text
Millions Of Subscribers

Millions Of Events

Cross-Mesh Subscriptions

Event Retention
```

remain undefined.

Current Status:

Open

---

## F11-OQ5 - Exchange Event Taxonomy

Subscription events have been identified.

The complete event taxonomy remains undefined.

Examples:

```text
Created

Updated

Retired

Governance Changed

Confidence Changed

Relationship Changed

Collection Changed
```

Current Status:

Open

---

## F11-OQ6 - Bridge Lattice Ownership

Bridge Lattices have been established as the preferred cross-organisational exchange pattern.

The recommended ownership model remains unresolved.

Examples:

```text
Owned By Organisation A

Owned By Organisation B

Jointly Managed

Neutral Third Party
```

Current Status:

Open

---

## F11-OQ7 - Imported Engram Freshness

Imported Engrams are treated as:

```text
Known-As-At-Creation
```

knowledge artefacts.

The mechanism by which imported Engrams communicate freshness or staleness remains undefined.

Current Status:

Open

---

## F11-OQ8 - Trust Scoring

Trust levels have been identified.

The mechanism used to establish:

```text
Trust

Confidence In Trust

Trust Evolution
```

requires future investigation.

Current Status:

Open

---


# Future Concerns Register

## F11-FC1

Cross-Industry Knowledge Networks

Future deployments may support:

```text
Research Networks

Healthcare Networks

Academic Networks

Government Networks

Industry Sharing Networks
```

connected through Bridge Lattices.

Deferred.

---

## F11-FC2

Bridge Lattice Automation

Future Bridge Lattices may support:

```text
Automatic Governance Review

Automated Publication Rules

Automated Exchange Approval

Automated Subscription Management
```

Deferred.

---

## F11-FC3

Knowledge Marketplaces

Future ecosystems may support governed publication of:

```text
Collections

Assertions

Engrams

Knowledge Products
```

through exchange domains.

Deferred.

---

## F11-FC4

Federated Discovery Networks

Cross-lattice discovery may evolve into:

```text
Discovery Federations

Knowledge Federations

Industry Discovery Networks
```

spanning multiple independent organisations.

Deferred.

---

## F11-FC5

Cross-Lattice Understanding

Current guidance favours:

```text
Imported Knowledge

Known-As-At-Creation Snapshots
```

rather than runtime dependencies.

Future models for:

```text
Federated Reasoning

Federated Understanding

Distributed Cognition
```

require further investigation.

Deferred.

---

## F11-FC6

Federated Governance Standards

Inter-organisational exchange may eventually require:

```text
Governance Standards

Trust Frameworks

Exchange Standards

Classification Standards
```

analogous to internet protocols for knowledge exchange.

Deferred.

---

## F11-FC7

Knowledge Treaty Model

Bridge Lattices suggest the possibility of explicit:

```text
Knowledge Treaties

Sharing Agreements

Exchange Contracts

Federation Charters
```

between participating organisations.

Deferred.

---

## F11-FC8

Exchange Analytics

Future support for:

```text
Exchange Auditing

Knowledge Flow Analysis

Subscription Metrics

Federation Analytics

Bridge Lattice Reporting
```

remains undefined.

Deferred.

---

## F11-FC9

Multi-Lattice Organisation Topologies

Current models include:

```text
Intra-Mesh Multi-Lattice

Multi-Surface Multi-Lattice

Inter-Mesh Federation
```

Future organisational patterns may introduce additional topology models.

Deferred.

---

## F11-FC10

Selective Knowledge Packaging

Future exchange may support curated exchange packages composed of:

```text
Assertions

Relationships

Engrams

Collections

Governance Metadata

Provenance
```

as governed exchange units.

Deferred.

---

## F11-FC11

Service Federation

Current F:11 primarily models knowledge exchange.

Future investigation may explore federation of:

```text
Discovery Services

Understanding Services

Mesh Re-Evaluation Services

Knowledge Stewardship Services
```

between independent lattices.

Deferred.

---

## F11-FC12

RegistryHub Federation

RegistryHub is emerging as a shared ecosystem capability.

Future support for:

```text
Registry Synchronisation

Registry Federation

Registry Exchange

Cross-Lattice Registry Governance
```

requires further investigation.

Deferred pending:

```text
F:12 Operational Model

ADR Consolidation
```
