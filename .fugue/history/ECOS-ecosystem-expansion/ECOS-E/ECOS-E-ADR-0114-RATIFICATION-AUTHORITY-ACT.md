# ECOS-E — ADR-0114 Ratification Authority Act

AUTHORITY ACT

Type:
ADR Ratification

Authority:
figurativelycthulhu

Date:
2026-11-06

Scope:
Memory Provider
Capability Governance

Disposition:
RATIFIED

## Verbatim act

Context

The Memory Programme has completed the following governance sequence:

APS-MEM-001

↓

FC-006

↓

ADR-0107
ADR-0108
ADR-0109
ADR-0110
ADR-0111

↓

ECOS-E:8C

↓

ADR-0112

↓

ECOS-E:8D

↓

ADR-0113

↓

ECOS-E:8E
ECOS-E:8EA

↓

ECOS-E:9

↓

CAND-0114

Authority has reviewed:

CAND-0114

Memory Provider
Capability Model

and finds the candidate aligned with:

ADR-0109

ADR-0110

ADR-0113

PF-MEM-003

PF-MEM-004

PF-MEM-005

while preserving all previously ratified programme decisions. CAND-0114-memory-provider-capability-model.md

ADR-0114 Ratification
Memory Provider Capability Model

Authority ratifies:

ADR-0114

Memory Provider
Capability Model

Status becomes:

ACTIVE

The capability model established through ECOS-E:9 is now incorporated into the ADR corpus as normative programme authority. CAND-0114-memory-provider-capability-model.md

Determination 1
Capability Taxonomy

Authority adopts the four-class capability model:

Class A
Contract-Core

Class B
Behavioural

Class C
Declarative

Class D
Derived

Authority further determines:

Class A
defines the mandatory
provider floor.

Class B
defines optional
provider behaviours.

Class C
defines provider
self-described facts.

Class D
defines computed
properties and
derived capabilities.

Derived properties shall not be provider-advertised capabilities. CAND-0114-memory-provider-capability-model.md

Determination 2
Capability Declaration Model

Authority adopts:

Provider

↓

capabilities()

↓

Registry Projection

as the governing declaration model.

Authority determines:

capabilities()

is the:

Single Source
of Truth

for capability advertisement.

Registry projections exist only as structured views.

Registry projections shall never become an independent declaration source.

Capability projection is therefore:

Derivative

not

Authoritative.

Authority accepts controlled-vocabulary governance and admission-time misadvertisement diagnostics as part of the declaration model. CAND-0114-memory-provider-capability-model.md

Determination 3
Capability Negotiation

Authority adopts the capability negotiation lifecycle:

Discover

↓

Match

↓

Resolve

↓

Fallback

↓

Reject

Authority further adopts:

Required

Preferred

Optional

as recognised negotiation strengths.

Authority determines:

Fallbacks shall be
declared or they
shall not exist.

Ambient fallback behaviour is prohibited.

Silent degradation is prohibited.

Capability mismatch shall fail loudly. CAND-0114-memory-provider-capability-model.md

Determination 4
Provider Selection

Authority adopts:

Name-Primary

Kind-Refined

Capability-Verified

as the provider selection model.

Authority rejects:

Capability-Driven
Provider Discovery

as the primary resolution strategy.

Capabilities influence:

Suitability

Verification

Fallback

but do not replace explicit provider identity. CAND-0114-memory-provider-capability-model.md

Determination 5
Delete Capability

Authority ratifies:

supports_delete

as:

Class B
Optional Capability

Authority further ratifies:

delete

as:

Optional
Capability-Gated
Protocol Operation

subject to implementation-time authority review.

Authority confirms:

Deletion Meaning
=
Boundary-Owned

Deletion Mechanics
=
Potential Provider
Capability

and reaffirms:

Silent delete success
is prohibited.

Capability absence shall be explicit and observable. CAND-0114-memory-provider-capability-model.md

Determination 6
Continuity Capability Model

Authority adopts:

continuity_class

durability_conditions

as:

Class C
Declarative Facts

Authority further determines:

Replay-Survivable

is:

Derived

not

Declared.

Replay-survivability remains the outcome of:

Identity Carriage

+

Boundary Selection

+

Provider Durability

and shall not be provider-advertised.

This preserves:

ADR-0110

ADR-0111

ADR-0113

without amendment. CAND-0114-memory-provider-capability-model.md

Determination 7
Capability Versioning

Authority adopts:

Source-Versioned
Capabilities

as the governing versioning model.

Authority further adopts:

Additive Evolution

Tolerant Readers

Controlled Vocabulary

Loud Failure

as normative rules.

Authority determines:

Capability Removal

is prohibited absent:

Supersession-Level
Authority Review.

Identity-affecting capability changes shall be treated as deliberate migrations. CAND-0114-memory-provider-capability-model.md

Capability Governance Determination

Authority determines:

Capability Governance

ESTABLISHED

for Provider Memory.

The Memory Governance Stack now consists of:

ADR-0107
Layer Separation

ADR-0108
Execution Memory

ADR-0109
Provider Memory

ADR-0110
Memory Boundary

ADR-0111
Identity Carriage

ADR-0112
Topology

ADR-0113
Lifecycle

ADR-0114
Capabilities

Together these ADRs form the normative governance baseline for the Memory Programme.

Findings Confirmation

Authority confirms acceptance of:

INV-9-5
through
INV-9-12

as evidence and inventory refinements.

These findings do not require architectural amendment and remain routed to implementation and operational-governance concerns as previously directed. ECOS-E-9-FINDINGS-REPORT.md

Programme Determination

Authority determines the Memory Programme has successfully completed:

Architecture
✓

Topology
✓

Lifecycle
✓

Boundary Ownership
✓

Implementation Planning
✓

Capability Governance
✓

The governance foundation of the programme is considered substantially complete.

Successor Routing
ECOS-E:10

Authority determines:

ECOS-E:10

shall proceed as:

Governance
+
Operational Evidence
+
Provider Evolution

and not as an implementation tranche.

ECOS-E:10 receives:

Capability Verification

Operational Evidence

Capability Maturity

Capability Evolution

Provider Evolution

Substrate Consumption

P-6 Disposition

as successor concerns.

E:11+

Authority records the planning assumption:

E:11+

Implementation Sweep

unless ECOS-E:10 uncovers a material governance deficiency requiring additional architectural investigation.

No implementation authority is granted by this act.

Final Disposition
ADR-0114

RATIFIED

Status:

ACTIVE

Capability Governance

ACTIVE

Memory Governance Stack

COMPLETE

for the purposes of ECOS-E:10 commissioning and operational-governance assessment.

AUTHORITY ACT COMPLETE
