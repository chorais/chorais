# ECOS-E:13 — Authority Disposition (Capability Consumption & Runtime Integration)

Recorded verbatim from authority (figurativelycthulhu), 2026-11-06.

---

ECOS-E:13 Authority Disposition
AUTHORITY DISPOSITION

Work Unit:
ECOS-E:13

Title:
Capability Consumption & Runtime Integration

Authority:
figurativelycthulhu

Date:
2026-11-06

Disposition:
CLOSED — SUCCESSFUL

Determination

Authority determines that ECOS-E:13 has satisfied its commissioned mandate.

ECOS-E:13 was commissioned to realise:

Capability Negotiation

Capability Selection

Provider Resolution

Capability Consumption

Condition Evaluation

Capability-Aware Runtime Behaviour

Explicit Failure Handling


using only the capability model, condition model and governance-facing metadata previously established by ECOS-E:9 through ECOS-E:12. ECOS-E-13-capability-consumption-runtime-integration.md

Authority further determines that ECOS-E:13 has successfully completed the transition from:

Inspectable Capability


to:

Consumable Capability.


Accordingly:

ECOS-E:13

CLOSED — SUCCESSFUL

Acceptance Matrix Review

Authority accepts completion of:

NEG-1 ✓
NEG-2 ✓
NEG-3 ✓
NEG-4 ✓
NEG-5 ✓

SEL-1 ✓
SEL-2 ✓
SEL-3 ✓
SEL-4 ✓
SEL-5 ✓

RES-1 ✓
RES-2 ✓
RES-3 ✓
RES-4 ✓
RES-5 ✓

COND-1 ✓
COND-2 ✓
COND-3 ✓
COND-4 ✓
COND-5 ✓

CON-1 ✓
CON-2 ✓
CON-3 ✓
CON-4 ✓
CON-5 ✓

FAIL-1 ✓
FAIL-2 ✓
FAIL-3 ✓
FAIL-4 ✓
FAIL-5 ✓

INT-1 ✓
INT-2 ✓
INT-3 ✓
INT-4 ✓
INT-5 ✓


Authority records:

35 / 35

Acceptance Requirements

Satisfied


per the executed tranche findings and deliverables.

Capability Negotiation Determination

Authority accepts implementation of:

CapabilityNegotiator


and associated runtime negotiation machinery.

Authority determines that ADR‑0114 negotiation lifecycle:

Discover

Match

Resolve

Fallback

Reject


has been realised as an executable runtime concern without modification or extension of the ratified model. ECOS-E-13-CAPABILITY-NEGOTIATION-REPORT.md

Authority further determines:

Declared Fallbacks

valid.

Ambient Fallbacks

invalid.


and accepts the implementation principle:

Fallbacks are declared
or they do not exist.


as realised behaviour.

Capability Selection Determination

Authority accepts implementation of:

CapabilitySelector


and the ratified selection model:

Name-Primary

Kind-Refined

Capability-Verified


Authority determines that capability selection remains:

Identity-aware

Capability-aware

Deterministic


while explicitly rejecting:

Capability-Driven Discovery.


Selection remains snapshot-based and auditable. ECOS-E-13-CAPABILITY-SELECTION-REPORT.md

Provider Resolution Determination

Authority accepts implementation of:

ProviderResolver


Authority determines that resolution honours:

Provider Identity

Provider Kind

Capability Requirements

Condition Requirements


while continuing to preserve ADR‑0093 ownership boundaries. ECOS-E-13-PROVIDER-RESOLUTION-REPORT.md

Authority further determines:

Provider Conditions

are surfaced

not adjudicated.


This remains consistent with:

Facts

not

Verdicts.


and preserves the separation between ECOS-E ownership and GOV ownership.

Capability Consumption Determination

Authority accepts implementation of:

CapabilityConsumptionPipeline


Authority records successful runtime consumption of:

Write

Embedding

Retrieval

Filtering

Delete

Vector Search

Future Capabilities


subject to declared provider capabilities. ECOS-E-13-CAPABILITY-CONSUMPTION-REPORT.md

Authority accepts the tranche closure of two long-standing hazards:

INV-9-10

Silent Filter Discard


and:

INV-9-12

Silent Delete Success


through explicit capability gating and loud failure behaviour.

Failure Model Determination

Authority accepts the implementation principle:

Silent Degradation

PROHIBITED


and further accepts:

Unsupported Capability

Unsatisfied Condition

Negotiation Failure

Provider Mismatch

Capability Conflict


as loud operational concerns.

Authority determines that ECOS-E:13 has successfully implemented failure behaviour consistent with:

ADR-0114

ADR-0093

ECOS-E:10


principles.

Capability-Aware Runtime Determination

Authority determines that ECOS-E:13 has successfully realised the chain:

Capability Declaration

↓

Capability Projection

↓

Capability Negotiation

↓

Capability Selection

↓

Provider Resolution

↓

Condition Evaluation

↓

Capability Consumption

↓

Runtime Behaviour


which was the principal commission objective. ECOS-E-13-capability-consumption-runtime-integration.md

Authority accepts this chain as established.

Replay Capability Validation Determination

Authority specifically reviews the special assessment commissioned by E:13.

Authority records that:

Persist

↓

Terminate

↓

Recreate

↓

Recover

↓

Replay

↓

Identity Continuity


remains demonstrably valid under capability-aware runtime behaviour.

Authority determines:

ECOS-E:11 outcomes

preserved.


Capability-aware execution did not invalidate:

Replay

Identity Continuity

Persistence

Recovery


previously established by ECOS-E:11.

Accordingly:

Replay-Survivability

remains demonstrable.

ADR Conformance Review

Authority accepts the ADR impact assessment determination:

ADR-0093
No Action

ADR-0107
No Action

ADR-0108
No Action

ADR-0109
No Action

ADR-0110
No Action

ADR-0111
No Action

ADR-0112
No Action

ADR-0113
No Action

ADR-0114
No Action


Authority finds no need for:

ADR Amendment

ADR Extension

Successor ADR


as a consequence of ECOS-E:13 execution.

Findings Accepted

Authority accepts the tranche findings including:

INV-E13-1
through
INV-E13-7


as implementation findings of record.

Authority specifically records:

INV-E13-7


concerning the mismatch between:

MemoryRegistry.register_*

runtime acceptance


and:

MemoryAdapter

type-level acceptance


as an implementation-sweep concern.

Authority determines:

No runtime defect observed.

No architectural deviation observed.

Future implementation
alignment desirable.


The finding is accepted and routed forward as implementation inventory.

Programme Determination

Authority determines that ECOS-E has now completed:

E:9
Capability Governance
✓

E:10
Trust / Evidence /
Evolution Governance
✓

E:11
Memory Core Realisation
✓

E:12
Governance Surface
Realisation
✓

E:13
Capability Consumption &
Runtime Integration
✓


Authority further records:

Memory Governance
Programme
✓ Complete

Memory Core
✓ Established

Memory Governance Surface
✓ Established

Memory Providers
✓ Governance-Ready

Capability-Aware Runtime
✓ Established

Successor Routing

Authority determines that future GOV concerns:

GC-01
through
GC-07


are separately registered within the GOV future-concern domain and are no longer dependent on ECOS-E successor tranches.

Authority further determines that:

ECOS-E owns
implementation.

GOV owns
future governance
evaluation concerns.


This separation remains unchanged.

Closure Question

How does a runtime move
from capability
declarations and metadata
to capability-aware
behaviour?


Authority accepts the ECOS-E:13 answer as:

Through explicit
negotiation,
selection,
resolution,
condition evaluation
and capability-gated
consumption.


Implemented, tested and demonstrated.

Final Disposition

ECOS-E:13

Status:
CLOSED — SUCCESSFUL


and:

Capability Consumption

ESTABLISHED


and:

Capability-Aware Runtime

ESTABLISHED


and:

Memory Capability Model

OPERATIONALLY REALISED


by authority determination.
