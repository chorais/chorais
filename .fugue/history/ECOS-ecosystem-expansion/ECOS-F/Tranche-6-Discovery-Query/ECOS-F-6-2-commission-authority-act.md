# ECOS-F:6:2 Commissioning Authority Act

*Recorded verbatim from the Authority. Recorded 2026-11-20. Transcription begins below.*

---

COMMISSIONING AUTHORITY ACT
ECOS-F:6:2
Discovery Behaviour Implementation

Authority Intent

The Authority records:

ECOS-F:6
OPEN

with:

ECOS-F:6:0 ACCEPTED & CLOSED
ECOS-F:6:1 ACCEPTED & CLOSED

and further records that the foundational infrastructure for:

Scoped Runtime Invocation Surface

and:

Scoped Read-Path Enumeration

has now been established, accepted and verified.

The Authority therefore authorises the first substantive behaviour implementation activity of ECOS-F:6.

The purpose of this work unit is to realise:

B-8 Discovery

as executable runtime capability.

The Authority explicitly reiterates:

Behaviour
=
Executable Runtime Code
+
Executable Tests
+
Repository-Truth Evidence

Documentation, models, contracts or fixture declarations alone are insufficient.

Commission

The Authority hereby commissions:

ECOS-F:6:2
Discovery Behaviour Implementation

Status

AUTHORISED FOR EXECUTION

Classification

| Item | Value |
|---|---|
| Programme | ECOS-F |
| Tranche | ECOS-F:6 |
| Work Unit | ECOS-F:6:2 |
| Type | Behaviour Implementation |
| Scope | B-8 |
| Milestone | M-4 |
| Certification Boundary | CP-3 |

Purpose

Implement executable runtime discovery behaviour over realised records.

The resulting capability shall support:

Discovery Record Production
Visibility-Gated Discovery
Persistence Round-Trip
Canonical Discovery Ordering
Runtime Invocation

The work unit shall create functioning runtime behaviour.

It shall not merely prepare behaviour.

Scope

S-1
Discovery Record Production

Implement executable production of:

Discovery Records

from realised records.

The implementation shall:

consume realised records;
emit discovery records;
preserve deterministic outcomes;
produce traceable evidence.

Discovery records shall exist as runtime artefacts.

S-2
Discovery Pipeline Execution

Implement the complete discovery execution path.

This shall include:

pipeline entry;
runtime evaluation;
record production;
persistence interactions;
result emission.

The implementation shall be executable through the invocation infrastructure established in ECOS-F:6:1.

S-3
Visibility-Gated Discovery

Implement runtime consumption of:

B-7 Visibility Behaviour

for discovery operations.

The implementation shall preserve:

Visibility Evaluated At Access

Discovery shall never bypass visibility evaluation.

Discovery shall never cache visibility outcomes.

S-4
Discovery Persistence Round-Trip

Implement:

Discovery Record
→ Persistence
→ Retrieval
→ Verification

behaviour.

The round-trip shall operate across:

Filesystem
SQLite
PostgreSQL

and become certification evidence for:

CP3-C1
CP3-C6

S-5
Invocation-Surface Integration

Implement discovery execution through:

INV-1
INV-2

as established by ECOS-F:6:0 and enabled by ECOS-F:6:1.

The implementation shall be reachable through real runtime pathways.

The Authority will not accept:

Dead Behaviour
Test-Only Behaviour
Unreachable Behaviour

S-6
Canonical Discovery Ordering

Implement deterministic discovery ordering over discovery outputs.

The implementation shall utilise the accepted:

Canonical Ordering Foundation

established by ECOS-F:6:1.

The ordering authority shall remain singular.

No provider-specific ordering semantics are permitted.

S-7
Discovery Evidence Generation

Generate the evidence estate necessary for:

CP3-C1
CP3-C2
CP3-C4

including:

execution evidence;
visibility evidence;
ordering evidence;
round-trip evidence.

Explicit Exclusions

E-1  No implementation of B-9 Query.
E-2  No IA-04 execution.
E-3  No indexing capability.
E-4  No pagination capability.
E-5  No search-ranking capability.
E-6  No mutation capability.
E-7  No OP-1 ownership.
E-8  No OP-2 ownership.
E-9  No OP-4 ownership.
E-10 No OP-5 ownership.
E-11 No governance authority.
E-12 No Register Revision 11 modification.

Testing Requirements

Runtime Behaviour
T-1   Discovery record production tests.
T-2   Discovery pipeline execution tests.
T-3   Runtime invocation tests.
T-4   Discovery retrieval tests.

Visibility
T-5   Visibility-gated discovery tests.
T-6   Visibility denial tests.
T-7   Visibility boundary tests.
T-8   No-cache verification tests.

Persistence
T-9   Filesystem round-trip tests.
T-10  SQLite round-trip tests.
T-11  PostgreSQL round-trip tests.
T-12  Cross-provider equivalence tests.

Ordering
T-13  Canonical ordering tests.
T-14  Cross-provider ordering tests.
T-15  Determinism tests.

Regression
T-16  CP‑1 verification.
T-17  CP‑2 verification.
T-18  Enumeration foundation verification.
T-19  Register verification.
T-20  Behaviour corpus verification.

Restart
T-21  Filesystem restart verification.
T-22  SQLite restart verification.
T-23  PostgreSQL restart verification.
T-24  Restart equivalence verification.

Deliverables

D-1  Discovery Behaviour Report
D-2  Discovery Record Report
D-3  Visibility-Gated Discovery Report
D-4  Persistence Round-Trip Report
D-5  Canonical Ordering Report
D-6  Provider & Restart Verification Report
D-7  Test & Certification Evidence Report
D-8  Execution Record & Recommendations

Strong Acceptance Criteria

Behaviour Reality
AC-1  Executable discovery behaviour exists.
AC-2  Discovery records are produced at runtime.
AC-3  Discovery executes through real invocation paths.
AC-4  No dead discovery behaviour exists.
AC-5  No test-only discovery behaviour exists.

Visibility
AC-6  Visibility evaluated at access.
AC-7  Visibility denial honoured.
AC-8  No visibility bypass exists.
AC-9  No visibility caching exists.

Persistence
AC-10  Filesystem round-trip succeeds.
AC-11  SQLite round-trip succeeds.
AC-12  PostgreSQL round-trip succeeds.
AC-13  Cross-provider equivalence demonstrated.

Ordering
AC-14  Canonical ordering enforced.
AC-15  Provider-independent ordering demonstrated.
AC-16  Determinism demonstrated.

Testing
AC-17  All runtime tests implemented and passing.
AC-18  All visibility tests implemented and passing.
AC-19  All persistence tests implemented and passing.
AC-20  All ordering tests implemented and passing.
AC-21  All restart tests implemented and passing.

Preservation
AC-22  CP‑1 remains passing.
AC-23  CP‑2 remains passing.
AC-24  Register Revision 11 unchanged.
AC-25  Layer‑1 unchanged.
AC-26  Enumeration foundation remains valid.
AC-27  All thirteen pauses remain unlifted.

Certification Preparation
AC-28  CP3-C1 evidence produced.
AC-29  CP3-C2 evidence produced.
AC-30  CP3-C4 evidence produced.

Completion
AC-31  Completion statement demonstrably true.

Completion Statement

ECOS-F:6:2 shall not be considered complete unless the following statement is demonstrably true:

Discovery behaviour exists as executable runtime capability integrated with the invocation and enumeration foundations; discovery records are produced, persisted, retrieved and verified across all certified providers; visibility is evaluated at access and never cached; deterministic canonical ordering is preserved across providers; restart and equivalence obligations are satisfied; CP‑1 and CP‑2 remain preserved; no query capability has been prematurely implemented; and sufficient evidence exists to commence ECOS-F:6:3.

Constraints

C-1   Register Revision 11 remains authoritative.
C-2   CP‑1 remains the certification floor.
C-3   CP‑2 remains the behavioural floor.
C-4   CP‑3 remains the certification target.
C-5   All thirteen standing pauses remain unlifted.
C-6   Schema ≠ Governance remains binding.
C-7   Engines Propose, Governance Decides remains binding.
C-8   Trust Never Cached remains binding.
C-9   Visibility Evaluated At Access remains binding.
C-10  Query capability remains out of scope.

Final Determination

ECOS-F:6:2 Discovery Behaviour Implementation — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Primary Scope: B‑8 Discovery.

Query Capability: OUT OF SCOPE.

Visibility-Gated Discovery: MANDATORY.

Provider Equivalence: MANDATORY.

Restart Equivalence: MANDATORY.

CP3-C1 / C2 / C4 Evidence Generation: MANDATORY.

Next Authority Activity: ECOS-F:6:2 Disposition Review upon submission.

---

*End of verbatim transcription.*
