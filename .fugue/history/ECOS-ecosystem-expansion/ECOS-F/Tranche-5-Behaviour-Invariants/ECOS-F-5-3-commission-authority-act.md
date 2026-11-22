# COMMISSIONING AUTHORITY ACT

## ECOS-F:5:3 Trust & Visibility Behaviours

*Recorded verbatim from the Authority. Recorded 2026-11-20.*

---

## Authority Intent

The Authority records:

- ECOS-F OPEN · ACTIVE-TRANCHE

with:

- ECOS-F:5:0 ACCEPTED & CLOSED
- ECOS-F:5:1 ACCEPTED & CLOSED
- ECOS-F:5:2 ACCEPTED & CLOSED

The Authority further records that ECOS-F:5:2 successfully established
a behavioural execution precedent:

> Behaviour = Executable Runtime Code + Executable Tests +
> Repository-Truth Verification

The Authority affirms that this precedent remains binding.

Accordingly:

> Trust Behaviour Modelling ≠ Trust Behaviour Implementation

and

> Visibility Behaviour Modelling ≠ Visibility Behaviour Implementation

unless functioning runtime code exists, executes, is testable and is
evidenced through repository-truth inspection.

This work unit shall therefore produce real behavioural implementation
and not merely:

- ADR interpretation;
- policy documentation;
- behavioural specifications;
- rule catalogues;
- fixture-only verification;
- contract-only verification.

Executable runtime capability is mandatory.

## Commission

The Authority hereby commissions:

ECOS-F:5:3
Trust & Visibility Behaviours

Status: AUTHORISED FOR EXECUTION

| Item | Value |
|---|---|
| Programme | ECOS-F |
| Tranche | ECOS-F:5 |
| Work Unit | ECOS-F:5:3 |
| Scope | B-6, B-7, X-12 |
| Type | Behaviour Implementation |
| Milestone | M-3 |
| Certification Boundary | CP-2 |

## Purpose

Implement executable runtime behaviour for:

- B-6 Trust Evaluation
- B-7 Visibility Evaluation

and the accepted:

- X-12 Estate Policy Pack Consumption Behaviours

within the Layer-2 behavioural execution architecture.

The result shall be:

> Working Behavioural Code

and not merely:

> Behavioural Definitions

## Authority Clarification

### Functional Runtime Requirement

The Authority records a tranche-wide clarification.

For ECOS-F:5:

> A Rule Is Not A Behaviour.
>
> A Behaviour Description Is Not A Behaviour.
>
> A Behaviour Exists Only When Runtime Code Executes It.

Accordingly all implementation claims shall satisfy:

- **FBR-1** — Executable source code exists.
- **FBR-2** — Runtime invocation paths exist.
- **FBR-3** — Behavioural outcomes can be observed.
- **FBR-4** — Tests execute the implementation.
- **FBR-5** — Repository-truth inspection confirms the implementation.

## Scope

### S-1 — B-6 Trust Evaluation

Implement executable runtime trust evaluation behaviour.

Implementation shall support:

- trust assessment;
- trust-context evaluation;
- trust inheritance where authorised;
- trust boundary enforcement;
- fail-closed behaviour.

Implementation must preserve:

> Trust Never Cached

as recorded doctrine.

Implementation shall exist as executable runtime code.

### S-2 — B-7 Visibility Evaluation

Implement executable runtime visibility behaviour.

Implementation shall support:

- visibility evaluation;
- visibility propagation;
- visibility restriction;
- visibility boundary evaluation;
- visibility-access determination.

Implementation must preserve:

> Visibility Evaluated At Access

and:

> No Visibility Path Caching

Implementation shall exist as executable runtime code.

### S-3 — X-12 Estate Policy Pack Consumption

Implement behavioural consumption of:

- Estate Vitality
- Estate Retention
- Estate Decay

policy surfaces as authorised by the X-12 disposition.

Implementation shall:

- consume policy;
- evaluate policy;
- expose behavioural consequences;
- remain within Layer-2 authority boundaries.

Implementation shall exist as executable runtime code.

### S-4 — Layer-2 Behaviour Integration

Trust and visibility behaviour shall integrate with:

- ECOS-F:5:1 Layer-2 Invariant Engine

and:

- ECOS-F:5:2 Family Behaviours

The Authority will not accept:

- dead code;
- isolated implementations;
- disconnected modules;
- unused execution paths.

All behaviour shall execute through actual runtime pathways.

### S-5 — Governance Boundary Preservation

Trust evaluation may:

- Assess
- Recommend
- Propose
- Evaluate

Trust evaluation may not:

- Grant Trust

Visibility behaviour may:

- Assess
- Recommend
- Evaluate

Visibility behaviour may not:

- Grant Visibility

The following remains binding:

> Engines Propose
> Governance Decides

## Mandatory Repository-Truth Review

A repository-truth review shall be executed against:

- B-6
- B-7
- X-12

implementation claims.

The review shall identify:

- source files;
- executable paths;
- invocation paths;
- runtime entry points;
- behavioural tests.

Implementation claims unsupported by code shall fail acceptance.

## Design-Input Obligations

The following remain mandatory.

### DI-1 — OBS-V-01-A

Graph-separation constraints.

- Must be acknowledged.
- Must not be altered.

### DI-2 — OBS-V-01-B

Untyped-reference posture.

- Must be preserved.
- Must not be reclassified.

### DI-3 — OBS-V-01-C

Multiplicity posture.

- Must be honoured.

### DI-4 — OBS-V-01-F

Generator/store test observation.

If `internal/contract/gen` or `internal/store` are modified, direct
tests become mandatory.

## Required Testing

- **T-1** — Trust evaluation execution.
- **T-2** — Trust fail-closed behaviour.
- **T-3** — Trust no-cache verification.
- **T-4** — Visibility evaluation execution.
- **T-5** — Visibility propagation behaviour.
- **T-6** — Visibility-access evaluation.
- **T-7** — Visibility no-cache verification.
- **T-8** — X-12 behavioural execution.
- **T-9** — Positive-path validation.
- **T-10** — Negative-path validation.
- **T-11** — Boundary-condition validation.
- **T-12** — Integration validation.
- **T-13** — Determinism validation.
- **T-14** — Repository-truth verification.
- **T-15** — Direct tests where DI-4 applies.

## Deliverables

- **D-1** — Trust Behaviour Implementation Report
- **D-2** — Visibility Behaviour Implementation Report
- **D-3** — X-12 Behaviour Implementation Report
- **D-4** — Behaviour Integration Report
- **D-5** — Behaviour Test & Verification Report
- **D-6** — Executable Artefact Inventory
- **D-7** — CP-2 Impact & Evidence Assessment
- **D-8** — Execution Record & Recommendations

## Acceptance Criteria

### Executable Artefacts

- **AC-1** — Executable runtime code exists for B-6.
- **AC-2** — Executable runtime code exists for B-7.
- **AC-3** — Executable runtime code exists for X-12 consumption
  behaviour.
- **AC-4** — Runtime entry points identified.
- **AC-5** — Invocation paths identified.
- **AC-6** — Repository artefacts identified and cross-referenced.
- **AC-7** — No specification-only implementation accepted.
- **AC-8** — No test-only implementation accepted.
- **AC-9** — No contract-only implementation accepted.

### Behaviour Execution

- **AC-10** — Trust evaluation executes.
- **AC-11** — Trust fail-closed behaviour executes.
- **AC-12** — Trust no-cache behaviour demonstrated.
- **AC-13** — Visibility evaluation executes.
- **AC-14** — Visibility propagation executes.
- **AC-15** — Visibility-at-access behaviour demonstrated.
- **AC-16** — Visibility-path caching absent.
- **AC-17** — X-12 policy consumption executes.
- **AC-18** — Behaviour outputs evidenced.
- **AC-19** — Runtime traceability demonstrated.

### Testing

- **AC-20** — Positive tests implemented and passing.
- **AC-21** — Negative tests implemented and passing.
- **AC-22** — Failure-path tests passing.
- **AC-23** — Boundary-condition tests passing.
- **AC-24** — Integration tests passing.
- **AC-25** — Determinism demonstrated.
- **AC-26** — Direct tests added when DI-4 applies.

### Boundaries

- **AC-27** — Register Revision 11 unchanged.
- **AC-28** — Layer-1 unchanged.
- **AC-29** — G-7 posture preserved.
- **AC-30** — ADR-0140 boundary preserved.
- **AC-31** — No governance authority created.
- **AC-32** — No standing pause impacted.
- **AC-33** — Trust never cached.
- **AC-34** — Visibility evaluated at access.

### Repository Truth

- **AC-35** — Every behavioural claim maps to executable code.
- **AC-36** — Every behavioural claim maps to executable tests.
- **AC-37** — Every behavioural claim survives repository-truth
  inspection.
- **AC-38** — No narrative-only implementation claims accepted.

### Completion

- **AC-39** — Completion statement demonstrably true.

## Completion Statement

ECOS-F:5:3 shall not be considered complete unless the following
statement is demonstrably true:

> Trust, visibility and X-12 consumption behaviours exist as executable
> runtime implementations integrated with the ECOS-F:5 behavioural
> substrate; behavioural outcomes are produced through live execution
> paths; trust is evaluated without caching; visibility is evaluated at
> access without path caching; X-12 policy consumption executes through
> runtime code; all implementation claims are supported by
> repository-truth evidence; all required testing passes; governance
> authority remains separate from behavioural evaluation; and sufficient
> evidence exists to proceed to ECOS-F:5:4.

## Constraints

- **C-1** — Register Revision 11 remains authoritative.
- **C-2** — CP-1 remains the certification floor.
- **C-3** — CP-2 remains the certification target.
- **C-4** — All thirteen standing pauses remain unlifted.
- **C-5** — Schema ≠ Governance remains binding.
- **C-6** — Engines Propose, Governance Decides remains binding.
- **C-7** — Trust evaluation shall never grant trust.
- **C-8** — Visibility evaluation shall never grant visibility.
- **C-9** — Repository truth supersedes implementation narrative.

## Final Determination

ECOS-F:5:3 Trust & Visibility Behaviours — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

- Executable Runtime Behaviour: REQUIRED.
- Repository-Truth Verification: REQUIRED.
- Trust Never Cached: MANDATORY.
- Visibility Evaluated At Access: MANDATORY.
- X-12 Runtime Consumption: REQUIRED.

Next Authority Activity: ECOS-F:5:3 Disposition Review upon submission.
