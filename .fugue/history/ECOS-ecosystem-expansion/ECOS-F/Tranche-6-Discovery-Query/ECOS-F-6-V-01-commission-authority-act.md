# ECOS-F:6:V-01 Commissioning Authority Act — Independent Validation Review

Recorded verbatim. Authority act received 2026-11-20. ECOS-F:6:V-01 —
AUTHORISED FOR EXECUTION. Authority mode: Adversarial Review. No
implementation, remediation or scope-opening authority. Next authority
activity: ECOS-F:6:V-01 Acceptance Determination, followed, if
successful, by the ECOS-F:6 Closure Determination.

---

COMMISSIONING AUTHORITY ACT
ECOS-F:6:V-01
Independent Validation Review
Authority Intent

The Authority records:

ECOS-F:6:5
ACCEPTED & CLOSED


and further records:

CP-3 ACHIEVED
M-4 ACHIEVED


through certification and closing truth inspection.

Before tranche closure is considered, the Authority requires an independent validation review.

This review shall challenge tranche claims.

It shall not re-state tranche claims.

Commission

The Authority hereby commissions:

ECOS-F:6:V-01
Independent Validation Review

Status

AUTHORISED FOR EXECUTION

Classification
Item	ValueProgramme	ECOS-F
Tranche	ECOS-F:6
Activity	Independent Validation
Authority Mode	Adversarial Review
Implements Code	No
Remediates Findings	No
Opens Scope	No
Validation Objective

Determine whether:

CP-3 ACHIEVED


and:

M-4 ACHIEVED


remain defensible when challenged independently.

The review shall seek contrary evidence.

The review shall not seek supporting evidence.

Validation Checkpoints
VV-1
M-4 Achievement Validation

Challenge:

M4-1
M4-2
M4-3
M4-4
M4-5


Independently verify:

discovery exists;
query exists;
trust/visibility doctrines hold;
fail-closed execution exists;
structural and behavioural floors hold.
Success Condition
ALL M4 CRITERIA DEFENSIBLE

VV-2
Discovery Reality Validation

Challenge:

B-8 Discovery


Verify independently:

runtime existence;
invocation reachability;
persistence round-trip;
visibility-gated execution;
deterministic output;
restart resilience.

Specifically attempt to identify:

Dead Behaviour
Test-Only Behaviour
Unreachable Runtime Paths

Success Condition
NO DEAD DISCOVERY SURFACE

VV-3
Query Reality Validation

Challenge:

B-9 Query


Verify independently:

IA‑04 execution;
runtime reachability;
operator execution;
validation execution;
fail-closed execution;
result-shape execution.

Specifically search for:

Stub Semantics
Partial Semantics
Unreachable Operators

Success Condition
ALL IA-04 SURFACES EXECUTABLE

VV-4
Trust & Visibility Doctrine Validation

Challenge:

Trust Never Cached


and:

Visibility Evaluated At Access


The validation shall attempt to prove caching exists.

The review shall attempt to demonstrate stale decisions.

Success Condition
NO CACHE-BASED AUTHORITY PATH

VV-5
Governance Boundary Validation

Challenge:

Schema ≠ Governance

Engines Propose
Governance Decides


Search specifically for:

grant paths;
escalation paths;
status-grant paths;
visibility-grant paths;
trust-grant paths.
Success Condition
ZERO GRANT PATHS

VV-6
Provider Equivalence Validation

Independently challenge:

Filesystem
SQLite
PostgreSQL


Attempt to produce:

Provider Divergence
Ordering Divergence
Behaviour Divergence

Success Condition
THREE-WAY EQUIVALENCE HOLDS

VV-7
Restart Equivalence Validation

Challenge:

SD-1


using fresh processes and fresh artefacts.

Success Condition
RESTART EQUIVALENCE HOLDS

VV-8
Traceability Validation

Challenge:

IA-04 Traceability
Discovery Traceability
Query Traceability
CP-3 Evidence Routing


Search for:

Unbacked Claims
Orphaned Obligations
Missing Outcomes

Success Condition
NO TRACEABILITY BREAKS

VV-9
Repository Truth Validation

Conduct non-sampled adversarial review of:

Implementation
Tests
Fixtures
Certification Claims


Search for:

Documentation-As-Implementation
Shadow Implementations
Stub Certifications
Dead Behaviour

Success Condition
REPOSITORY TRUTH SURVIVES CHALLENGE

VV-10
Closure Readiness Validation

Review:

Remaining Risks
Remaining Findings
Remaining Observations


Classify each as:

Blocker
Material Risk
Observation


Determine whether closure would be defensible.

Success Condition
ZERO CLOSURE BLOCKERS

Deliverables
D-1

M‑4 Validation Report

D-2

Discovery Reality Validation Report

D-3

Query Reality Validation Report

D-4

Trust & Visibility Validation Report

D-5

Governance Boundary Validation Report

D-6

Provider & Restart Validation Report

D-7

Traceability & Repository Truth Report

D-8

Closure Readiness & Validation Recommendation

Validation Determinations

The review shall explicitly produce determinations for:

VD-1  M-4 Defensible / Not Defensible
VD-2  Discovery Real / Not Real
VD-3  Query Real / Not Real
VD-4  Governance Preserved / Not Preserved
VD-5  Provider Equivalence Defensible / Not Defensible
VD-6  Repository Truth Preserved / Not Preserved
VD-7  Closure Ready / Not Closure Ready

Acceptance Criteria
AC-1

VV‑1 executed.

AC-2

VV‑2 executed.

AC-3

VV‑3 executed.

AC-4

VV‑4 executed.

AC-5

VV‑5 executed.

AC-6

VV‑6 executed.

AC-7

VV‑7 executed.

AC-8

VV‑8 executed.

AC-9

VV‑9 executed.

AC-10

VV‑10 executed.

AC-11

Independent findings produced.

AC-12

No implementation performed.

AC-13

No remediation performed.

AC-14

No validation result self-accepted.

AC-15

Completion statement demonstrably true.

Closure Readiness Checklist
Authority Quick Review

Use this checklist after validation completion.

Item	RequiredCP-3 Achieved	☐
M-4 Achieved	☐
Independent Validation Passed	☐
Discovery Reality Verified	☐
Query Reality Verified	☐
Trust Never Cached Verified	☐
Visibility Evaluated At Access Verified	☐
Schema ≠ Governance Preserved	☐
Engines Propose / Governance Decides Preserved	☐
Provider Equivalence Verified	☐
Restart Equivalence Verified	☐
Repository Truth Verified	☐
No Documentation-Only Claims	☐
No Dead Behaviour	☐
No Closure Blockers	☐
CP-1 Preserved	☐
CP-2 Preserved	☐
Register Revision 11 Unchanged	☐
All Tranche Work Units Accepted	☐
Closure Recommendation = Ready	☐
Closure Threshold

Closure shall be considered supportable only if:

ALL CHECKLIST ITEMS SATISFIED


and:

VD-1 through VD-7


resolve positively.

Completion Statement

ECOS-F:6:V-01 shall not be considered complete unless the following statement is demonstrably true:

CP‑3 and M‑4 have been independently challenged; discovery reality, query reality, trust and visibility doctrines, governance boundaries, provider equivalence, restart equivalence, traceability and repository truth have been re-evaluated; closure risks have been assessed; and the Authority possesses sufficient evidence to either close ECOS-F:6 or commission corrective activity.

Final Determination

ECOS-F:6:V-01 Independent Validation Review — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Authority Mode: Adversarial Validation.

Implementation Authority: NONE.

Remediation Authority: NONE.

Next Authority Activity: ECOS-F:6:V-01 Acceptance Determination, followed, if successful, by the ECOS-F:6 Closure Determination.
