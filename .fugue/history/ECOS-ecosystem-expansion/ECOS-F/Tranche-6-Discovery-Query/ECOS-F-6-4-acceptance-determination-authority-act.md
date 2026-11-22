# AUTHORITY ACT — ECOS-F:6:4 Disposition Review (recorded verbatim 2026-11-20)

AUTHORITY ACT
ECOS-F:6:4 Disposition Review
Acceptance Determination
Authority Intent

The Authority has reviewed the submitted execution package for:

ECOS-F:6:4
Discovery & Query Corpus Expansion
Conformance & CP-3 Preparation


The commissioned purpose of ECOS-F:6:4 was not additional behavioural implementation.

The commissioned purpose was:

Corpus Expansion
Conformance
Traceability
Certification Preparation
Repository Truth


for the already accepted:

B-8 Discovery
B-9 Query


runtime capabilities.

The Authority therefore evaluates the submission against CP‑3 preparation requirements rather than implementation objectives previously discharged by:

ECOS-F:6:2
ECOS-F:6:3

Findings
Finding 6:4-F-1
Discovery Corpus Expansion

The Authority reviews the submitted discovery certification corpus.

The Authority accepts the reported establishment of:

28 Discovery Fixtures


together with:

Positive Coverage
Negative Coverage
Boundary Coverage
Fail-Closed Coverage


and associated index reconciliation.

The Authority finds that discovery behaviour now possesses certification-grade corpus coverage.

Determination

Discovery Corpus Expansion — ACCEPTED

Finding 6:4-F-2
Query Corpus Expansion

The Authority reviews the submitted query certification corpus.

The Authority accepts the reported establishment of:

62 Query Fixtures


covering:

IA-04 Runtime Execution
Operator Semantics
Validation Semantics
Result Shapes
Trust Consumption
Visibility Consumption


The Authority finds that query behaviour now possesses certification-grade corpus coverage.

Determination

Query Corpus Expansion — ACCEPTED

Finding 6:4-F-3
IA-04 Traceability

The Authority reviews the submitted:

IA-04
→ Behaviour
→ Code
→ Test
→ Fixture
→ Outcome
→ CP-3


traceability estate.

The Authority accepts the determination that:

IA-04 §1–§18


are fully allocated and traceable.

The Authority further accepts the explicit treatment of:

§11
§12


through evidenced no-op dispositions and:

§16


through fail‑closed treatment.

Determination

IA-04 Traceability — ACCEPTED

Finding 6:4-F-4
Dark-Path Certification Coverage

The Authority reviews dark-path coverage.

The Authority accepts the reported execution coverage for:

malformed requests;
unsupported operators;
visibility denial;
trust refusal;
unavailable capabilities;
restart inconsistency scenarios;
provider divergence scenarios;
ambiguity handling;
fail‑closed execution.

The Authority finds the commissioned dark-path categories satisfied.

Determination

Dark-Path Coverage — ACCEPTED

Finding 6:4-F-5
Provider Conformance Estate

The Authority reviews the submitted consolidated provider-certification estate.

The Authority accepts the determination that:

Discovery
Query
Enumeration
Ordering
Restart


have been reconciled into a single conformance estate across:

Filesystem
SQLite
PostgreSQL


with no provider excluded.

Determination

Provider Conformance Estate — ACCEPTED

Finding 6:4-F-6
CP-3 Evidence Consolidation

The Authority reviews:

CP3-C1
CP3-C2
CP3-C3
CP3-C4
CP3-C5
CP3-C6
CP3-C7
CP3-C8


evidence positioning.

The Authority accepts the determination that evidence destinations are now explicitly identified and reconciled.

The Authority further accepts that:

CP3-C5


and:

CP3-C8


remain future certification-execution obligations and have not been prematurely discharged.

Determination

CP-3 Evidence Consolidation — ACCEPTED

Finding 6:4-F-7
Repository-Truth Conformance

The Authority reviews repository-truth reconciliation.

The Authority accepts the determination that certification claims remain traceable to:

Executable Code
Executable Tests
Executable Fixtures
Executable Results


The Authority finds no evidence that certification posture relies upon narrative alone.

Determination

Repository-Truth Conformance — ACCEPTED

Finding 6:4-F-8
Verification Battery

The Authority accepts the reported verification posture:

Build PASS
Vet PASS

go test ./...
1293 / 1293 PASS

registergen -verify PASS

behaviourgen -verify PASS

CP-1 PASS


The Authority further accepts the completed SD‑1 restart discharge for:

Filesystem
SQLite
PostgreSQL


including compare-phase equivalence validation.

Determination

Verification Battery — ACCEPTED

Finding 6:4-F-9
Observation Review

The Authority reviews:

OBS-6:4-A
OBS-6:4-B
OBS-6:4-C

OBS-6:4-A

The Authority accepts the determination that the identified legacy test invariant is superseded by stronger certification coverage and does not invalidate tranche evidence.

Disposition: RECORDED

OBS-6:4-B

The Authority accepts the CP3-C3 estate-location reconciliation.

Disposition: ADOPTED

OBS-6:4-C

The Authority accepts the transparency record concerning inert runner fields.

Disposition: RECORDED

The Authority finds no observation rises to blocker severity.

Acceptance Criteria Review

The Authority determines:

AC-1 through AC-36


satisfied.

No acceptance criterion has been identified as unmet.

Determination

AC-1..AC-36 — PASS

Constraint Review

The Authority reviews:

C-1 through C-10


and accepts the determination that:

Register Revision 11 remains unchanged;
Layer‑1 remains unchanged;
no new behavioural scope was invented;
all thirteen standing pauses remain unlifted;
certification preparation remained within scope.
Determination

Constraints C-1..C-10 — HELD

Completion Statement Review

The Authority reviews the commissioned completion statement.

The evidence supports the determination that:

discovery behaviour possesses certification-grade coverage;
query behaviour possesses certification-grade coverage;
IA‑04 traceability is complete;
trust and visibility consumption are evidenced;
provider, ordering and restart equivalence remain demonstrated;
CP‑3 evidence is consolidated;
repository truth is preserved;
CP‑1 and CP‑2 remain preserved.
Determination

Completion Statement — TRUE

Work Unit Disposition

The Authority determines:

ECOS-F:6:4
Discovery & Query Corpus Expansion
Conformance & CP-3 Preparation


is:

ACCEPTED
CLOSED

Authority Assessment

ECOS-F:6 now possesses all major artefacts required prior to certification execution:

Discovery Implementation
Query Implementation
Invocation Infrastructure
Enumeration Infrastructure
Certification Corpus
Traceability Estate
Provider-Conformance Estate
CP-3 Evidence Estate


The Authority finds that the tranche has progressed from:

Discoverable & Queryable


to:

Discoverable & Queryable
+
Certification Ready


in substantive terms.

The certification burden now shifts from implementation and preparation into formal certification execution.

Final Determination

ECOS-F:6:4 — ACCEPTED & CLOSED.

Discovery Corpus Expansion — ACCEPTED.

Query Corpus Expansion — ACCEPTED.

IA‑04 Traceability — ACCEPTED.

Dark-Path Coverage — ACCEPTED.

Provider Conformance Estate — ACCEPTED.

CP-3 Evidence Consolidation — ACCEPTED.

Repository-Truth Conformance — ACCEPTED.

Execution Readiness For ECOS-F:6:5 — VERIFIED.

Programme Position
ECOS-F OPEN · ACTIVE-TRANCHE

Active Tranche:
ECOS-F:6
Discovery & Query

ECOS-F:6:0 ACCEPTED & CLOSED
ECOS-F:6:1 ACCEPTED & CLOSED
ECOS-F:6:2 ACCEPTED & CLOSED
ECOS-F:6:3 ACCEPTED & CLOSED
ECOS-F:6:4 ACCEPTED & CLOSED

Next Authority Activity
ECOS-F:6:5 Commissioning Authority Act

for:

CP-3 Certification
&
Closing Truth Inspection


including:

CP3-C1 through CP3-C8 Execution
Discovery Certification
Query Certification
Provider Certification
Restart Certification
Repository Truth Inspection
M-4 Verification
Closure Readiness Assessment


under certification-only authority, with no implementation or remediation authority granted.
