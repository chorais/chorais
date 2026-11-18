# ECOS-E:15 — Programme Verification, Test Cohesion & Operational Readiness Assessment (Commission)

Recorded verbatim from authority (figurativelycthulhu), 2026-11-06.

---

DIRECTIVE ID:
ECOS-E:15

Title:
Programme Verification, Test Cohesion &
Operational Readiness Assessment

Status:
COMMISSIONED

Classification:
Verification
Validation
Evidence

Authority:
figurativelycthulhu

Consumers:
ECOS-E Programme
Future GOV Programme
Future Operational Readiness Reviews

Predecessors:
ECOS-E:9
ECOS-E:10
ECOS-E:11
ECOS-E:12
ECOS-E:13
ECOS-E:14

Origin:
ADR-0093
ADR-0110
ADR-0111
ADR-0113
ADR-0114

ECOS-E-A1
Governance Handoff &
Final Validation Posture

Context

The Memory Programme has completed:

Capability Governance
✓

Trust, Evidence &
Evolution Governance
✓

Memory Core Realisation
✓

Capability &
Governance Surface
Realisation
✓

Capability Consumption &
Runtime Integration
✓

Trust Audit Remediation &
Provider Alignment
✓


The platform now possesses:

Memory Core
✓

Replay Capability
✓

Identity Continuity
✓

Capability Runtime
✓

Governance Surfaces
✓

Provider Alignment
✓

Trust Audit Refresh
✓


No known architectural discovery remains.

No ADR amendments are pending.

No candidate ADRs exist.

Future governance concerns have been transferred to:

GC-01 ... GC-07


within:

.fugue/future/gov/


and are outside ECOS-E ownership.

Executive Intent

ECOS-E:15 SHALL be the final validation tranche of the ECOS-E programme.

The tranche exists to answer:

Did the programme
successfully produce a
cohesive, reliable and
verifiable Memory System?


This tranche is not an implementation programme.

This tranche is not a governance programme.

This tranche is a:

Verification

Validation

Evidence

Confidence


programme.

Primary Question
Do the architecture,
implementation,
runtime behaviour,
evidence model and
test corpus converge
into a coherent,
trustworthy system?

Strategic Objective

Transition from:

Implemented System


to:

Verified System


within ECOS-E ownership.

This is not GOV verification.

This is implementation verification.

Scope
E15-1 Unit Test Cohesion Assessment

Review the entire ECOS-E unit test corpus.

Assess:

Coverage

Fragility

Duplication

Isolation

Determinism

Maintainability


Identify:

Brittle Tests

Non-deterministic Tests

Redundant Tests

Conflicting Assertions

Dead Tests
E15-2 Integration Verification Sweep

Re-execute and evaluate integration coverage across:

Boundary

Identity

Persistence

Recovery

Replay

Capability Runtime

Provider Resolution


Confirm expected behaviour remains consistent under integration conditions.
E15-3 Golden Test Verification

Review all ECOS-E golden tests.

Determine:

Still Valid

Outdated

Redundant

Weakly Asserted


Evaluate whether golden outputs continue to represent intended system behaviour.
E15-4 Dark Test Verification

Review all dark tests.

Determine:

Relevant

Exercised

Detecting Real Failure Modes


Confirm dark tests remain aligned with implemented runtime behaviour.
E15-5 Replay & Recovery Verification

Re-run:

Persist

Recover

Replay

Identity Continuity


paths across representative providers.

Confirm E:11 conclusions continue to hold.
E15-6 Capability Runtime Verification

Reassess:

Negotiation

Selection

Resolution

Condition Evaluation

Consumption


under runtime conditions.

Confirm E:13 conclusions remain valid.
E15-7 CLI & Harness Validation

Where feasible:

CLI Paths

Harness Paths

End-to-End Flows

Automation Entry Points


shall be exercised.

Determine:

Operational

Partially Operational

Untested


for each path.
E15-8 Evidence Quality Assessment

Review evidence generated across:

E:10

E:11

E:12

E:13

E:14


for:

Consistency

Traceability

Testability

Repeatability
E15-9 Programme Cohesion Assessment

Assess the complete chain:

ADR

↓

Capability Model

↓

Governance Surface

↓

Runtime Behaviour

↓

Trust Audit

↓

Provider Alignment


Determine whether the implemented system remains aligned with the governing corpus.

Explicit Non-Scope

Not authorised:

New Features

New Providers

New Capabilities

New Architecture

New Governance Models

New ADRs

ADR Amendments

GOV Execution

GC-01..GC-07 Execution


Not authorised:

Feature Expansion

Scope Expansion


without separate authority action.

Required Deliverables
Unit Test Cohesion Report

Integration Verification Report

Golden Test Assessment Report

Dark Test Assessment Report

Replay & Recovery Verification Report

Capability Runtime Verification Report

CLI & Harness Validation Report

Evidence Quality Assessment Report

Programme Cohesion Report

ADR Impact Assessment

ECOS-E:15 Findings Report

Operational Readiness Assessment

Verification Matrix
Unit Tests
ID	Verification RequirementUT-1	Memory unit suite executes
UT-2	Existing baseline preserved
UT-3	Test fragility assessed
UT-4	Redundant tests identified
UT-5	Unit verification report produced
Integration
ID	Verification RequirementINT-1	Boundary integration verified
INT-2	Identity integration verified
INT-3	Persistence integration verified
INT-4	Capability-runtime integration verified
INT-5	Integration report produced
Golden
ID	Verification RequirementGLD-1	Golden tests executed
GLD-2	Golden outputs reviewed
GLD-3	Obsolete goldens identified
GLD-4	Assertion quality reviewed
GLD-5	Golden assessment produced
Dark
ID	Verification RequirementDRK-1	Dark tests executed
DRK-2	Failure scenarios reviewed
DRK-3	Dark-path relevance reviewed
DRK-4	Detection effectiveness assessed
DRK-5	Dark assessment produced
Replay
ID	Verification RequirementRP-1	Persistence verified
RP-2	Recovery verified
RP-3	Replay verified
RP-4	Identity continuity verified
RP-5	Replay assessment produced
Runtime
ID	Verification RequirementRT-1	Negotiation verified
RT-2	Selection verified
RT-3	Resolution verified
RT-4	Consumption verified
RT-5	Runtime assessment produced
Harness
ID	Verification RequirementHR-1	CLI paths assessed
HR-2	Harness paths assessed
HR-3	Operational gaps identified
HR-4	Entry-point validation produced
HR-5	Harness report produced
Cohesion
ID	Verification RequirementCOH-1	ADR alignment reviewed
COH-2	Runtime alignment reviewed
COH-3	Evidence alignment reviewed
COH-4	Cross-tranche consistency reviewed
COH-5	Cohesion report produced
Scoring Method
Category Scores

Each category receives:

0
Absent

1
Failed

2
Weak

3
Acceptable

4
Strong

5
Exemplary


for each requirement.

Weighted Category Scores
Category	WeightUnit Tests	15%
Integration Tests	20%
Golden Tests	10%
Dark Tests	10%
Replay & Recovery	15%
Capability Runtime	15%
CLI/Harness	5%
Programme Cohesion	10%

Total:

100%

Programme Readiness Scale
90–100
Operationally Ready


Evidence quality and implementation cohesion support programme closure.

75–89
Ready With Findings


Minor issues remain but programme objectives achieved.

60–74
Partially Ready


Material findings remain outstanding.

Below 60
Not Ready


Further remediation required.

Expected Outcome Matrix
Before E:15
Architecture
Realised

Implementation
Realised

Capability Runtime
Realised

Provider Alignment
Realised

After E:15
Architecture
Verified

Implementation
Verified

Evidence
Verified

Testing
Assessed

Readiness
Determined

Programme
Closable

Exit Criteria

ECOS-E:15 is successful when:

The entire Memory
Programme can be
evaluated through
repeatable evidence,
repeatable testing and
repeatable runtime
verification.


and:

A defensible readiness
assessment can be made
for the completed ECOS-E
programme.

Closure Question
Can the completed
Memory Programme
be considered a
cohesive, verified and
operationally-ready
implementation of the
Memory Governance
Corpus?

Authority Intent
E:10
Defined trust.

E:11
Realised the core.

E:12
Realised governance
surfaces.

E:13
Realised capability
consumption.

E:14
Aligned reality with
declarations.

E:15
Shall determine whether
the entire programme
is verified, cohesive
and operationally ready.


The intended outcome of ECOS-E:15 is a final evidence-backed readiness assessment of the complete ECOS-E programme and a recommendation regarding programme closure.
