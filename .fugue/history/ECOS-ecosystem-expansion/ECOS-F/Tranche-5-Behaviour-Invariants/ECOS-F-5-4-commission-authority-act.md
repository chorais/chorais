# COMMISSIONING AUTHORITY ACT

## ECOS-F:5:4 Behaviour Corpus Expansion & Conformance

*Recorded verbatim from the Authority. Recorded 2026-11-20.*

---

## Authority Intent

The Authority records:

- ECOS-F OPEN · ACTIVE-TRANCHE

with:

- ECOS-F:5:0 ACCEPTED & CLOSED
- ECOS-F:5:1 ACCEPTED & CLOSED
- ECOS-F:5:2 ACCEPTED & CLOSED
- ECOS-F:5:3 ACCEPTED & CLOSED

The Authority further records that ECOS-F:5 now possesses executable
runtime implementations for:

- Layer-2 Invariant Evaluation
- Fact-Status Behaviour
- Relationship Behaviour
- Collection Behaviour
- Lifecycle Behaviour
- Trust Behaviour
- Visibility Behaviour
- X-12 Consumption Behaviour

The purpose of ECOS-F:5:4 is not the creation of additional behavioural
scope.

The purpose is to construct the conformance, evidence, verification and
certification estate required to prove that implemented behaviour is
correct, complete, deterministic and certifiable under:

> CP-2

This work unit shall therefore focus upon:

- Evidence
- Coverage
- Certification Readiness
- Repository Truth

rather than behavioural invention.

## Commission

The Authority hereby commissions:

ECOS-F:5:4
Behaviour Corpus Expansion & Conformance

Status: AUTHORISED FOR EXECUTION

### Classification

| Item | Value |
| --- | --- |
| Programme | ECOS-F |
| Tranche | ECOS-F:5 |
| Work Unit | ECOS-F:5:4 |
| Type | Conformance & Certification Preparation |
| Scope | CP-2 Preparation |
| Milestone | M-3 |
| Certification Boundary | CP-2 |

## Purpose

Construct the behavioural certification corpus required for CP-2 and
establish confidence that all implemented behavioural capabilities are:

- Executable
- Traceable
- Deterministic
- Certifiable
- Repository-True

This work unit shall prove behaviour.

It shall not merely describe behaviour.

## Scope

### S-1 Behavioural Fixture Expansion

Extend the behavioural corpus to provide certification-grade coverage
for:

- B-1 Layer-2 Invariant Evaluation
- B-2 Fact-Status Behaviour
- B-3 Relationship Behaviour
- B-4 Collection Behaviour
- B-5 Lifecycle Behaviour
- B-6 Trust Behaviour
- B-7 Visibility Behaviour
- B-12 Non-Mutation Boundary
- X-12 Consumption Behaviour

The resulting fixture estate shall be suitable for CP-2 execution.

### S-2 Positive Conformance Corpus

Establish positive-path certification fixtures demonstrating:

- valid execution;
- expected outcomes;
- successful transitions;
- valid evaluations;
- valid propagation;
- expected behavioural responses.

Every implemented capability shall possess positive fixtures.

### S-3 Negative Conformance Corpus

Establish negative-path certification fixtures demonstrating:

- invalid inputs;
- invalid state transitions;
- invalid evaluations;
- invalid relationship operations;
- invalid collection operations;
- invalid trust outcomes;
- invalid visibility outcomes.

Failures shall be explicit and verified.

### S-4 Dark Path Corpus

Develop dark-path certification fixtures covering:

- fail-closed behaviour;
- ambiguity handling;
- ghost references;
- boundary conditions;
- policy absence;
- unreachable-state protection;
- defensive behaviour branches.

Dark-path execution shall be evidenced.

### S-5 Behaviour Coverage Analysis

Produce traceability proving:

> Rule → Runtime Code → Test → Fixture → Expected Outcome

for every certified behaviour surface.

No behavioural rule shall remain unaccounted for.

### S-6 Determinism Verification

Demonstrate deterministic behaviour under repeated execution.

The behavioural corpus shall establish:

- Result Stability
- Evidence Stability
- Fixture Stability
- Generation Stability

where applicable.

### S-7 CP-2 Evidence Preparation

Populate evidence obligations for:

- CP-2 C-1
- CP-2 C-2
- CP-2 C-3
- CP-2 C-4
- CP-2 C-5
- CP-2 C-6
- CP-2 C-7
- CP-2 C-8

and identify remaining gaps if any exist.

## Repository Truth Requirement

The Authority reiterates:

> Behaviour = Code + Tests + Evidence

The corpus must validate executable artefacts.

The corpus shall not certify documentation.

The corpus shall not certify ADRs.

The corpus shall certify executable runtime behaviour.

## Coverage Doctrine

The Authority establishes:

- **CD-1** — Every implemented behaviour requires positive coverage,
  negative coverage and boundary coverage.
- **CD-2** — Where fail-closed behaviour exists it must be explicitly
  tested.
- **CD-3** — Where ambiguity exists it must be explicitly tested.
- **CD-4** — Where a behaviour claims a defensive branch the branch
  must either be executable and tested, or be proven layer-shielded and
  documented.
- **CD-5** — Coverage percentages alone are not certification evidence.
  Repository-truth traceability is required.

## Required Testing

### Unit

- **T-1** Unit-test expansion.
- **T-2** Rule-level verification.
- **T-3** Boundary-condition verification.
- **T-4** Negative-path verification.

### Behaviour

- **T-5** Behavioural-fixture verification.
- **T-6** Dark-path verification.
- **T-7** Fail-closed verification.
- **T-8** Determinism verification.

### Integration

- **T-9** Layer-2 engine integration.
- **T-10** Behaviour integration.
- **T-11** Cross-behaviour interaction verification.
- **T-12** Trust and visibility interaction verification.
- **T-13** X-12 behavioural integration verification.

### Certification

- **T-14** CP-1 floor re-verification.
- **T-15** Behaviour corpus integrity verification.
- **T-16** Index verification.
- **T-17** Fixture-orphan detection.
- **T-18** Repository-truth verification.

### Regression

- **T-19** Regression-suite execution.
- **T-20** Historical behavioural regression verification.

### Generator / Store

- **T-21** Direct generator tests where DI-4 applies.
- **T-22** Direct store tests where DI-4 applies.

## Deliverables

- **D-1** Behaviour Corpus Expansion Report
- **D-2** Positive & Negative Conformance Report
- **D-3** Dark-Path Coverage Report
- **D-4** Coverage & Traceability Matrix
- **D-5** Determinism & Regression Report
- **D-6** CP-2 Evidence Readiness Assessment
- **D-7** Repository Truth Certification Report
- **D-8** Execution Record & Recommendations

## Strong Acceptance Criteria

### Corpus Completeness

- **AC-1** Every chartered behaviour represented.
- **AC-2** Every implemented runtime capability represented.
- **AC-3** No behavioural surface omitted.
- **AC-4** No orphan fixtures exist.
- **AC-5** Fixture index validated.

### Coverage

- **AC-6** Positive coverage exists for every behaviour.
- **AC-7** Negative coverage exists for every behaviour.
- **AC-8** Boundary coverage exists for every behaviour.
- **AC-9** Dark-path coverage exists where applicable.
- **AC-10** Fail-closed behaviour tested where applicable.
- **AC-11** Ambiguity handling tested where applicable.
- **AC-12** Layer-shielded branches identified and evidenced.

### Traceability

- **AC-13** Rule → Code traceability complete.
- **AC-14** Code → Test traceability complete.
- **AC-15** Test → Fixture traceability complete.
- **AC-16** Fixture → Expected Outcome traceability complete.
- **AC-17** No certification rule untraced.

### Runtime Reality

- **AC-18** All certified behaviours correspond to executable code.
- **AC-19** All certified behaviours correspond to executable tests.
- **AC-20** No documentation-only certification claim exists.
- **AC-21** Repository-truth inspection confirms all implementation
  claims.

### Unit Testing

- **AC-22** Unit suite expanded where required.
- **AC-23** Rule-level assertions present.
- **AC-24** Boundary assertions present.
- **AC-25** Negative assertions present.

### Integration Testing

- **AC-26** Layer-2 integration verified.
- **AC-27** Cross-behaviour interactions verified.
- **AC-28** Trust/visibility integrations verified.
- **AC-29** X-12 integrations verified.

### Regression Testing

- **AC-30** Regression suite passes.
- **AC-31** Previous tranche capabilities remain intact.
- **AC-32** CP-1 certification floor remains intact.

### Determinism

- **AC-33** Behaviour outcomes deterministic.
- **AC-34** Corpus generation deterministic.
- **AC-35** Certification evidence deterministic.

### Certification Readiness

- **AC-36** CP-2 C-1 evidence identified.
- **AC-37** CP-2 C-2 evidence identified.
- **AC-38** CP-2 C-3 evidence identified.
- **AC-39** CP-2 C-4 evidence identified.
- **AC-40** CP-2 C-5 evidence identified.
- **AC-41** CP-2 C-6 evidence identified.
- **AC-42** CP-2 C-7 evidence identified.
- **AC-43** CP-2 C-8 evidence identified.
- **AC-44** Remaining certification gaps documented or none exist.

### Governance & Boundaries

- **AC-45** Register Revision 11 unchanged.
- **AC-46** Layer-1 unchanged.
- **AC-47** ADR-0140 boundaries preserved.
- **AC-48** G-7 posture preserved.
- **AC-49** No governance authority created.
- **AC-50** All thirteen pauses remain unlifted.

### Completion

- **AC-51** Completion statement demonstrably true.

## Completion Statement

ECOS-F:5:4 shall not be considered complete unless the following
statement is demonstrably true:

> Every implemented behavioural capability possesses positive, negative,
> boundary and applicable dark-path certification coverage; complete
> traceability exists from behavioural rule to executable code, test,
> fixture and expected outcome; repository-truth inspection confirms
> implementation claims; deterministic behaviour and regression
> stability have been demonstrated; CP-1 remains preserved; CP-2
> evidence obligations are populated and traceable; and the Authority
> possesses sufficient evidence to commence ECOS-F:5:5 CP-2
> Certification & Closing Truth Inspection.

## Constraints

- **C-1** Register Revision 11 remains authoritative.
- **C-2** CP-1 remains the certification floor.
- **C-3** CP-2 remains the certification target.
- **C-4** All thirteen standing pauses remain unlifted.
- **C-5** Schema ≠ Governance remains binding.
- **C-6** Engines Propose, Governance Decides remains binding.
- **C-7** Repository truth supersedes behavioural narrative.
- **C-8** Coverage claims without executable evidence are not accepted.

## Final Determination

ECOS-F:5:4 Behaviour Corpus Expansion & Conformance — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

- Certification-Grade Evidence: REQUIRED.
- Positive, Negative, Boundary and Dark-Path Coverage: REQUIRED.
- Traceability Rule → Code → Test → Fixture → Outcome: REQUIRED.
- Repository-Truth Certification: REQUIRED.
- CP-2 Readiness Evidence: REQUIRED.

Next Authority Activity: ECOS-F:5:4 Disposition Review upon submission.
