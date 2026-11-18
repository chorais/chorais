# ECOS-E:9 — Authority Disposition

AUTHORITY DISPOSITION

Work Unit:
ECOS-E:9

Title:
Provider Capability
Negotiation & Feature Model

Authority:
figurativelycthulhu

Date:
2026-11-06

Disposition:
CLOSED — SUCCESSFUL

Determination

Authority determines that ECOS-E:9 has satisfied its commissioned mandate.

ECOS-E:9 was commissioned to determine:

Capability Taxonomy

Capability Declaration

Capability Negotiation

Capability Selection

Delete Capability

Continuity Capability

Capability Versioning

within the constraints established by:

ADR-0109
ADR-0110
ADR-0113

Authority accepts the findings and determines that the platform now possesses a coherent capability-governance model for Provider Memory.

Accordingly:

ECOS-E:9

CLOSED — SUCCESSFUL

Acceptance Matrix Review

Authority accepts completion of:

CAP-1 ✓
CAP-2 ✓
CAP-3 ✓
CAP-4 ✓
CAP-5 ✓

PRV-1 ✓
PRV-2 ✓
PRV-3 ✓
PRV-4 ✓
PRV-5 ✓

NEG-1 ✓
NEG-2 ✓
NEG-3 ✓
NEG-4 ✓
NEG-5 ✓

DEL-1 ✓
DEL-2 ✓
DEL-3 ✓
DEL-4 ✓
DEL-5 ✓

ADR-1 ✓
ADR-2 ✓
ADR-3 ✓
ADR-4 ✓
ADR-5 ✓

and all commissioned investigations. ECOS-E-9-FINDINGS-REPORT.md

Capability Model Determination

Authority adopts the four-class capability model.

The capability taxonomy becomes:

Class A
Contract-Core

Class B
Behavioural

Class C
Declarative

Class D
Derived

Authority accepts:

Class A
=
mandatory protocol floor

Class B
=
optional behavioural
capabilities

Class C
=
provider-declared facts

Class D
=
computed properties,
never provider claims

as the governing capability structure. ECOS-E-9-CAPABILITY-TAXONOMY-REPORT.md

Capability Declaration Determination

Authority adopts:

capabilities()

as the single source of truth for provider capability advertisement.

Authority further determines:

Registry

shall maintain a structured projected view of provider capabilities but shall not become an independent declaration source.

Therefore:

Provider

↓

capabilities()

↓

Registry Projection

is the ratified declaration model. ECOS-E-9-CAPABILITY-DECLARATION-REPORT.md

Capability Negotiation Determination

Authority adopts the negotiation lifecycle:

Discover

↓

Match

↓

Resolve

↓

Fallback

↓

Reject

Authority further determines:

Required

Preferred

Optional

as the recognised requirement strengths.

Fallbacks shall be:

Declared

or they shall not exist.

Ambient fallback behaviour is rejected. ECOS-E-9-CAPABILITY-NEGOTIATION-REPORT.md

Provider Selection Determination

Authority accepts:

Name-Primary

Kind-Refined

Capability-Verified

as the provider selection model.

Authority rejects:

Capability-Driven
Provider Discovery

as the primary selection mechanism.

Capabilities influence suitability.

They do not replace explicit provider selection. ECOS-E-9-PROVIDER-SELECTION-REPORT.md

Delete Capability Determination

Authority adopts the E:9 delete capability assessment.

Specifically:

supports_delete

is accepted as:

Class B

Optional Capability

and:

delete

is accepted as:

Optional
Capability-Gated
Protocol Operation

subject to implementation-time authority review.

Authority further determines:

Deletion Meaning

remains:

Boundary-Owned

while:

Deletion Mechanics

may become:

Provider Capability.

Silent delete success is prohibited.

Capability absence must be explicit and fail loudly. ECOS-E-9-DELETE-CAPABILITY-ASSESSMENT.md

Continuity Capability Determination

Authority adopts:

continuity_class

durability_conditions

as valid Class C declarative capability facts.

Authority further determines:

Replay-Survivable

is:

Derived

not

Declared.

Replay-survivability remains the result of:

Identity Carriage

+

Boundary Selection

+

Provider Durability

and shall not be provider-advertised. ECOS-E-9-CONTINUITY-CAPABILITY-ASSESSMENT.md

Capability Versioning Determination

Authority adopts:

Source-Versioned
Capabilities

as the versioning model.

Authority further adopts:

Additive Evolution

Tolerant Readers

Controlled Vocabulary

Loud Failure

as governing rules.

Capability removal is prohibited absent supersession-level authority review.

Identity-affecting capability changes must be treated as deliberate migrations. ECOS-E-9-CAPABILITY-VERSIONING-REPORT.md

Capability Matrix Determination

Authority accepts the definitive capability matrix as the current evidence-backed provider inventory.

Authority accepts the determination that:

No provider
currently supports
the complete capability set.

and therefore confirms:

Capability Absence

must remain

expressible.

Authority further accepts the determination that:

Replay-Survivable

is currently unsupported across all providers because the dependency is boundary-side identity carriage rather than provider capability. ECOS-E-9-CAPABILITY-NEGOTIATION-MATRIX.md

Findings Of Record Accepted

Authority records and accepts:

INV-9-5

Capabilities are currently decorative and maintained through two disconnected systems. ECOS-E-9-FINDINGS-REPORT.md

INV-9-6

Faiss capability misadvertisement. ECOS-E-9-FINDINGS-REPORT.md

INV-9-7

Qdrant durability remains unverified. ECOS-E-9-FINDINGS-REPORT.md

INV-9-8

JSON CRUD capability gaps and wrong-key read hazards. ECOS-E-9-FINDINGS-REPORT.md

INV-9-9

Embedder heterogeneity and score incomparability. ECOS-E-9-FINDINGS-REPORT.md

INV-9-10

Namespace enforcement asymmetry. ECOS-E-9-FINDINGS-REPORT.md

INV-9-11

Fallback machinery absent. ECOS-E-9-FINDINGS-REPORT.md

INV-9-12

Delete absent from the protocol and falsified at runtime through silent no-op behaviour. ECOS-E-9-FINDINGS-REPORT.md

Authority accepts these findings as inventory and evidence refinements rather than architectural contradictions.

ADR Impact Review

Authority accepts the determination that:

ADR-0109

ADR-0110

ADR-0113

require:

No Amendment

and remain compatible with the capability model. ECOS-E-9-ADR-IMPACT-ASSESSMENT.md

ADR-0114 Determination

Authority accepts the recommendation for:

ADR-0114

Memory Provider
Capability Model

Authority determines:

ADR-0114

shall proceed through the established candidate-generation pathway.

Purpose:

Capability Taxonomy

Capability Declaration

Capability Negotiation

Capability Selection

Delete Capability

Continuity Capability

Capability Versioning

as a single unified provider capability model.

Authority further determines:

ADR-0114

shall remain a unified ADR and shall not be fragmented into multiple capability ADRs. ECOS-E-9-ADR-IMPACT-ASSESSMENT.md

Programme Determination

Authority determines that the Memory Programme has now completed:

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

through the completion of ECOS-E:9.

Successor Routing
ADR-0114

Receives:

Entire E:9 capability model.

ECOS-E:10

Receives:

Capability Verification

Operational Evidence

Capability Evolution

Substrate Consumption

Capability Maturity

Provider Evolution

P-6 Disposition

as successor concerns.

Authority determines that ECOS-E:10 remains:

Governance
+
Operational Evidence

and not an implementation tranche.

Closure Question
How should provider
capabilities be defined,
advertised, negotiated
and selected while
preserving provider
context-freedom?

Authority accepts the E:9 answer as complete and sufficient.

Final Disposition
ECOS-E:9

Status:
CLOSED — SUCCESSFUL

and

Capability Governance

ESTABLISHED

and

ADR-0114

AUTHORISED
FOR CANDIDATE
GENERATION

by authority determination.
