# COMMISSIONING AUTHORITY ACT

## ECOS-F:5:2 Knowledge-Object Family Behaviours

*Recorded verbatim from the Authority. Recorded 2026-11-20.*

---

## Authority Intent

The Authority records:

- ECOS-F OPEN · ACTIVE-TRANCHE

with:

- ECOS-F:5:0 ACCEPTED & CLOSED
- ECOS-F:5:1 ACCEPTED & CLOSED

The Authority further records a clarification arising from the
ECOS-F:5:1 execution and disposition cycle.

The purpose of ECOS-F:5 is:

- Behaviour & Invariants

not:

- Behaviour Modelling

nor:

- Behaviour Specification

alone.

Behaviours accepted under ECOS-F:5 must exist as executable code
artefacts within the implementation estate.

Accordingly, for ECOS-F:5 and all successor behaviour work units:

> Modelled Behaviour ≠ Implemented Behaviour

and

> Specified Behaviour ≠ Implemented Behaviour

unless executable runtime code exists and is verified.

This clarification applies retroactively to evidence expectations for
ECOS-F:5:1 and prospectively to all remaining ECOS-F:5 work units.

## Commission

The Authority hereby commissions:

ECOS-F:5:2
Knowledge-Object Family Behaviours

Status: AUTHORISED FOR EXECUTION

### Classification

| Item | Value |
|---|---|
| Programme | ECOS-F |
| Tranche | ECOS-F:5 |
| Work Unit | ECOS-F:5:2 |
| Type | Behaviour Implementation |
| Scope | B-2, B-3, B-4, B-5 |
| Milestone | M-3 |
| Certification Boundary | CP-2 |

### Purpose

Implement executable runtime behaviours for:

- B-2 Fact-Status Ladder Evaluation
- B-3 Relationship Lifecycle Behaviour
- B-4 Collection Behaviour
- B-5 Lifecycle State Machines

over the realised model.

This work unit shall deliver functioning code.

The objective is not to design these behaviours.

The objective is to implement them as executable runtime artefacts.

## Authority Clarification — Executable Behaviour Requirement

The Authority establishes the following tranche rule:

- EBR-1: A behaviour is not considered implemented merely because an
  ADR exists, a model exists, a design exists, a specification
  exists, a framework exists, or a semantic description exists.
- EBR-2: A behaviour is only considered implemented when executable
  runtime code exists, the runtime code is exercised by tests, and
  behavioural outcomes are evidenced.
- EBR-3: Acceptance shall be based on executable artefacts rather
  than descriptive artefacts. The Authority shall favour repository
  truth over behavioural narrative.

## Scope

### S-1 B-2 Fact-Status Ladder Evaluation

Implement runtime execution of:

- Challenge
- Review
- Promotion
- Demotion

evaluation semantics.

Implementation shall preserve:

> Engines Propose, Governance Decides

No governance outcome may be granted by computation.

Implementation shall exist as executable code.

### S-2 B-3 Relationship Lifecycle Behaviour

Implement runtime execution of:

- relationship creation semantics;
- relationship transition semantics;
- relationship acceptance-state semantics;
- relationship lifecycle behaviours.

Implementation shall exist as executable code.

Behaviour shall be testable independently of governance decisions.

### S-3 B-4 Collection Behaviour

Implement runtime execution of:

- membership evaluation;
- boundary behaviour;
- split semantics;
- merge semantics;
- collection state behaviours.

Implementation shall exist as executable code.

Collection behaviour shall be evidenced through executable outcomes.

### S-4 B-5 Lifecycle State Machines

Implement runtime execution of:

- F-C lifecycle semantics

as executable state machines.

Implementation shall:

- define transitions;
- enforce transition rules;
- reject invalid transitions;
- produce deterministic outcomes.

Implementation shall exist as executable code.

### S-5 Integration With Layer-2 Engine

The family behaviours shall execute through the Layer-2 foundation
established by ECOS-F:5:1.

The work unit shall demonstrate:

- integration;
- execution;
- evidence production;
- behavioural outcomes.

The authority does not accept isolated stubs, placeholders or unused
implementations.

## ECOS-F:5:1 Runtime Verification Addendum

During execution review, ECOS-F:5:2 shall additionally verify that
behaviour surfaces delivered by ECOS-F:5:1 exist as executable code
artefacts and are not solely framework definitions.

The objective is not to reopen ECOS-F:5:1.

The objective is to establish continuity between:

- Invariant Evaluation

and

- Family Behaviour Evaluation

for M-3.

Any discrepancy shall be reported as an observation.

No self-remediation authority exists.

## Design-Input Obligations

The following remain mandatory inputs.

- DI-1 OBS-V-01-A — graph-separation constraints. Acknowledge and
  preserve. Do not reclassify.
- DI-2 OBS-V-01-B — untyped-reference surfaces. Acknowledge and
  preserve. Do not redefine.
- DI-3 OBS-V-01-C — multiplicity posture. Honour accepted
  interpretation.
- DI-4 OBS-V-01-F — indirect generator/store testing observation. If
  internal/contract/gen or internal/store are modified, direct tests
  are mandatory.

## Required Testing

```text
T-1  Positive behaviour execution.
T-2  Negative behaviour execution.
T-3  Invalid transition rejection.
T-4  Fail-closed behavioural paths.
T-5  Fact-status evaluation execution.
T-6  Relationship lifecycle execution.
T-7  Collection-behaviour execution.
T-8  Lifecycle-state-machine execution.
T-9  Behaviour determinism.
T-10 Provider verification where applicable.
T-11 Runtime integration verification with the Layer-2 engine.
T-12 Direct tests for modified generator/store internals where DI-4 applies.
```

## Deliverables

- D-1 Fact-Status Behaviour Implementation Report
- D-2 Relationship Lifecycle Behaviour Report
- D-3 Collection Behaviour Report
- D-4 Lifecycle State Machine Report
- D-5 Behaviour Test & Verification Report
- D-6 Executable Artefact Inventory
- D-7 CP-2 Impact & Evidence Assessment
- D-8 Execution Record & Recommendations

## Acceptance Criteria

```text
Runtime Artefacts
AC-1  Executable runtime code exists for B-2.
AC-2  Executable runtime code exists for B-3.
AC-3  Executable runtime code exists for B-4.
AC-4  Executable runtime code exists for B-5.
AC-5  Repository locations identified.
AC-6  Artefacts compiled and executed successfully.
AC-7  No placeholder-only implementation accepted.
AC-8  No specification-only implementation accepted.

Behaviour Execution
AC-9  Fact-status behaviour executes.
AC-10 Relationship behaviour executes.
AC-11 Collection behaviour executes.
AC-12 Lifecycle-state-machine behaviour executes.
AC-13 Behaviour outputs evidenced.
AC-14 Behaviour traceability demonstrated.

Testing
AC-15 Positive tests implemented and passing.
AC-16 Negative tests implemented and passing.
AC-17 Invalid-transition tests implemented and passing.
AC-18 Determinism demonstrated.
AC-19 Integration tests passing.
AC-20 Direct tests added where DI-4 applies.

Boundaries
AC-21 Register Revision 11 unchanged.
AC-22 Layer-1 unchanged.
AC-23 ADR-0140 boundaries preserved.
AC-24 G-7 posture preserved.
AC-25 No governance authority created.
AC-26 No standing pause impacted.

Certification Preparation
AC-27 CP-2 impacts identified.
AC-28 Evidence obligations identified.
AC-29 Future work-unit destinations identified.

Behaviour Reality Test
AC-30 Every claimed behaviour can be demonstrated through executable runtime evidence.
AC-31 Every claimed behaviour possesses corresponding source code artefacts.
AC-32 Every claimed behaviour possesses corresponding test artefacts.
AC-33 Documentation-only behaviour claims rejected.
AC-34 Repository-truth inspection confirms implementation claims.

Completion
AC-35 Completion statement demonstrably true.
```

## Completion Statement

ECOS-F:5:2 shall not be considered complete unless the following
statement is demonstrably true:

> Fact-status, relationship, collection and lifecycle behaviours exist
> as executable runtime code artefacts integrated with the Layer-2
> semantic engine; behavioural outcomes are produced and evidenced
> under positive, negative and failure-path testing; corresponding
> source code and test artefacts exist within the repository; all
> implementation claims survive repository-truth inspection; Layer-1
> and governance boundaries remain intact; and sufficient evidence
> exists to proceed toward trust and visibility behaviour
> implementation under ECOS-F:5:3.

## Constraints

```text
C-1  Register Revision 11 remains authoritative.
C-2  CP-1 remains the certification floor.
C-3  CP-2 remains the certification target.
C-4  All thirteen standing pauses remain unlifted.
C-5  Schema ≠ Governance remains binding.
C-6  Engines Propose, Governance Decides remains binding.
C-7  Runtime evaluation may inform governance but may not grant governance outcomes.
C-8  Repository truth supersedes behavioural narrative.
```

## Final Determination

ECOS-F:5:2 Knowledge-Object Family Behaviours — COMMISSIONED.

- Status: AUTHORISED FOR EXECUTION.
- Behaviour Modelling Alone: INSUFFICIENT.
- Executable Runtime Code: REQUIRED.
- Behaviour Tests: REQUIRED.
- Repository-Truth Verification: REQUIRED.

Next Authority Activity: ECOS-F:5:2 Disposition Review upon
submission.
