# ECOS-E:13 — Capability Consumption & Runtime Integration (Commission)

Recorded verbatim from authority (figurativelycthulhu), 2026-11-06.

---

DIRECTIVE ID:
ECOS-E:13

Title:
Capability Consumption & Runtime Integration

Status:
COMMISSIONED

Classification:
Implementation

Authority:
figurativelycthulhu

Consumers:
Memory Runtime
Provider Runtime
Future Engine Families

Predecessors:
ECOS-E:9
ECOS-E:10
ECOS-E:11
ECOS-E:12

Origin:
ADR-0093
ADR-0110
ADR-0111
ADR-0113
ADR-0114

Context

The Memory Programme has successfully completed:

ECOS-E:9
Capability Governance

ECOS-E:10
Operational Evidence &
Evolution Governance

ECOS-E:11
Memory Core Realisation

ECOS-E:12
Capability &
Governance Surface
Realisation


The platform now possesses:

Memory Core
✓

Boundary
✓

Identity
✓

Persistence
✓

Replay
✓

Capability Projection
✓

Capability Conditions
✓

Continuity Descriptors
✓

Provider Metadata
✓

Governance Surfaces
✓


Capabilities are now:

Declared

Structured

Inspectable

Recoverable


but they are not yet fully:

Consumable


by runtime systems.

Executive Intent

ECOS-E:13 SHALL realise capability-aware runtime behaviour.

The purpose of this tranche is to move from:

Inspectable Capability


to:

Consumable Capability.


The tranche shall implement how runtime systems:

Discover

Select

Resolve

Consume

Validate


capabilities.

The tranche shall not implement governance, trust adjudication, compliance evaluation or admission decisions.

Primary Question
How does a runtime
safely consume provider
capabilities while
respecting capability
declarations, conditions,
boundary ownership and
provider ownership?

Authority Basis

Normative:

ADR-0093
Engine Boundary
Architecture & Protocol

ADR-0110
Memory Boundary

ADR-0111
Identity Carriage

ADR-0113
Lifecycle

ADR-0114
Capability Model


Consumed:

ECOS-E:10
Verification &
Evidence Models

ECOS-E:11
Memory Core

ECOS-E:12
Capability &
Governance Surfaces


No ADR reopening authorised.

Strategic Objective

Transition the Memory subsystem from:

Capability-Aware


to:

Capability-Driven


runtime behaviour.

Implement the runtime machinery required to make capability declarations operationally meaningful.

Scope
E13-1 Capability Negotiation Realisation

Implement runtime capability negotiation.

Required concerns:

Required

Preferred

Optional


capability strengths.

Implement:

Discover

Match

Resolve

Fallback

Reject


workflow defined by ADR‑0114.

Negotiation must remain:

Loud

Deterministic

Inspectable

E13-2 Capability Selection Realisation

Implement capability-aware provider selection.

Required concerns:

Capability Requirements

Provider Suitability

Capability Matching

Fallback Evaluation


Selection must consume capability metadata produced by E:12.

E13-3 Provider Resolution Realisation

Implement runtime provider resolution using:

Provider Identity

Provider Kind

Capability Requirements

Condition Requirements


while preserving:

ADR-0093

Host owns authority

Boundary owns translation

Provider owns mechanics

E13-4 Capability Consumption Realisation

Implement runtime capability consumption for:

Delete

Vector Search

Filtering

Embeddings

Persistence

Replay Support

Future Capabilities


where provider declarations permit.

Capability absence must remain:

Expressible

Observable

Loud

E13-5 Condition Evaluation Realisation

Implement runtime evaluation of:

Capability Conditions

Continuity Conditions

Durability Conditions

Deployment Conditions

Configuration Conditions


The tranche shall evaluate conditions.

The tranche shall not assign trust.

E13-6 Runtime Integration

Integrate capability consumption into:

Memory Boundary

Provider Selection

Write Flows

Read Flows

Replay Flows

Recovery Flows


where appropriate.

Capability consumption must become a first-class runtime concern.

E13-7 Explicit Failure Model

Implement loud operational handling for:

Unsupported Capability

Unsatisfied Condition

Negotiation Failure

Provider Mismatch

Capability Conflict


Silent degradation is prohibited.

Ambient fallback is prohibited.

Explicit Non-Scope

Not authorised:

Trust Assignment

Verification Governance

Compliance Decisions

Certification

Admissibility Decisions

Provider Approval

Governance Verdicts


Not authorised:

GOV Implementation

GOV Registries

GOV Workflows


Not authorised:

ADR Changes

ADR Extensions

ADR Supersession


without separate authority action.

Required Deliverables
Capability Negotiation Report

Capability Selection Report

Provider Resolution Report

Capability Consumption Report

Condition Evaluation Report

Runtime Integration Report

Explicit Failure Model Report

ADR Impact Assessment

ECOS-E:13 Findings Report

Special Assessment
Replay Capability Validation

Using the Memory Core established in E:11:

Persist

Recover

Replay


flows shall be reassessed under capability-aware runtime selection.

The tranche must demonstrate that capability-aware execution does not invalidate:

Replay

Identity Continuity

Persistence

Recovery


previously established by E:11.

Required Implementation Outputs

Expected runtime surfaces include:

CapabilityNegotiator

CapabilitySelector

ProviderResolver

ConditionEvaluator

CapabilityConsumptionPipeline


or equivalent implementation forms.

Names illustrative only.

Acceptance Matrix
Negotiation
NEG-1
Negotiation implemented

NEG-2
Required capabilities supported

NEG-3
Preferred capabilities supported

NEG-4
Optional capabilities supported

NEG-5
Negotiation tests pass

Selection
SEL-1
Selection implemented

SEL-2
Capability-aware selection implemented

SEL-3
Fallback selection implemented

SEL-4
Selection explanations available

SEL-5
Selection tests pass

Resolution
RES-1
Resolution implemented

RES-2
Provider identity honoured

RES-3
Condition-aware resolution implemented

RES-4
Resolution diagnostics produced

RES-5
Resolution tests pass

Conditions
COND-1
Condition evaluation implemented

COND-2
Configuration conditions evaluated

COND-3
Deployment conditions evaluated

COND-4
Continuity conditions evaluated

COND-5
Condition tests pass

Consumption
CON-1
Capability consumption implemented

CON-2
Capability absence handled

CON-3
Capability mismatch handled

CON-4
Consumption diagnostics produced

CON-5
Consumption tests pass

Failure Model
FAIL-1
Negotiation failures loud

FAIL-2
Condition failures loud

FAIL-3
Capability failures loud

FAIL-4
Diagnostic paths tested

FAIL-5
Silent degradation prevented

Integration
INT-1
Boundary integration complete

INT-2
Provider integration complete

INT-3
Replay integration verified

INT-4
Recovery integration verified

INT-5
End-to-end runtime tests pass

Testing Requirements

The tranche shall include:

Negotiation Tests

Selection Tests

Resolution Tests

Condition Tests

Consumption Tests

Integration Tests

Replay Continuity Tests


Where practical, tests should continue using the deterministic file-based test provider established in E:11 in addition to existing providers.

Predicted Outcome Matrix
Before E:13
Capabilities
Inspectable

Conditions
Inspectable

Provider Metadata
Inspectable

Governance Metadata
Inspectable

After E:13
Capabilities
Consumable

Conditions
Evaluated

Provider Selection
Capability-Aware

Runtime Behaviour
Capability-Aware

Failures
Loud

Diagnostics
Inspectable

Architectural Success Criteria

Successful completion should demonstrate:

Capability Declaration

↓

Capability Projection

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


as a coherent executable chain.

Exit Criteria

ECOS-E:13 is successful when:

A runtime can discover,
select, resolve and
consume capabilities
using only the
capability model,
conditions and metadata
realised by E:12.


and:

Capability-aware runtime
behaviour is demonstrated
through automated tests
and end-to-end execution.


without violating:

ADR-0093

ADR-0110

ADR-0111

ADR-0113

ADR-0114

Closure Question
How does a runtime move
from capability
declarations and metadata
to actual capability-aware
behaviour?

Authority Intent
E:9
Defined capability.

E:10
Defined trust concepts.

E:11
Realised the memory core.

E:12
Made capability
inspectable.

E:13
Shall make capability
consumable.


The outcome of ECOS-E:13 shall be a capability-aware runtime that can safely and explicitly consume provider capabilities while remaining fully aligned with the Memory Governance corpus.
