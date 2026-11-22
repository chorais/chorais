# COMMISSIONING AUTHORITY ACT
# ECOS-F:4:0 Pipeline Extension & Regeneration Hardening
# Work Unit Commission

## Authority Intent

ECOS-F:4 Domain Model Realisation is OPEN and operating under the approved tranche charter. The Authority has completed all prerequisite governance activities, including:

- Programme Definition Ratification.
- Programme DECOR Activation.
- Charter Approval.
- Opening Determination.
- IC-2 Closure.
- Opening-Gate Disposal.

The Authority now commissions the first execution work unit of ECOS-F:4. This work unit exists to reduce tranche-scale implementation risk before any cohort realisation activity is authorised and to establish the generation, validation and regeneration foundations required by ECOS-F:4:1 through ECOS-F:4:6.

## Commission

The Authority hereby commissions:

```text
ECOS-F:4:0
Pipeline Extension & Regeneration Hardening
```

## Status

AUTHORISED FOR EXECUTION

## Classification

| Item | Value |
|------|-------|
| Tranche | ECOS-F:4 |
| Work Unit | ECOS-F:4:0 |
| Type | Foundation / Hardening |
| Position | Mandatory First Unit |
| Execution Model | Generator Extension & Validation |
| Realisation Activity | NO |
| New Domain Classes Generated | PROHIBITED |
| Milestone Contribution | M-2 Foundation |
| Certification Relationship | CP-1 Prerequisite |

## Purpose

The purpose of ECOS-F:4:0 is to extend the existing FA-ASSERTION-only generation pipeline into a generalised multi-class generation pipeline while preserving:

- regeneration determinism;
- existing certification posture;
- revision-envelope integrity;
- provider independence;
- repository truth.

The work unit shall prepare the pipeline for later cohort execution but shall not itself perform domain-model realisation.

## Scope

### Included

**Generator Architecture**

- Extension of classRegistry beyond FA-ASSERTION-only operation.
- Multi-class generation infrastructure.
- Generalised generation orchestration.
- Generator execution-path hardening.

**Revision Envelope**

- Explicit support for revisions [1..6].
- Out-of-envelope rejection behaviour.
- Revision-awareness validation.

**Typed References**

- Typed-reference generation support.
- Typed-target resolution infrastructure.
- Validation of reference-generation pathways.

**Enumeration Infrastructure**

- Verbatim closed enumeration support.
- Derived enumeration support.
- Recorded-not-enumerated posture support.
- Preservation of open-surface enumeration behaviour.

**FABRIC Controls**

- FABRIC-FF-A explicit no-generation guard.
- Verification that determined-no-derivation classes cannot accidentally generate.
- Qualified-label discipline incorporation.

**Identifier Infrastructure**

- Name-to-identifier derivation review.
- Parenthetical sanitisation behaviour.
- FABRIC-family identifier generation support.

**Regeneration Hardening**

- Deterministic generation verification.
- Empty-diff generation verification.
- Repeat-run corroboration.

**Validation Infrastructure**

- Crosswalk generation support.
- Manifest support.
- Validation-path hardening.

### Excluded

ECOS-F:4:0 SHALL NOT:

- Generate any new ECOS-F:4 domain classes.
- Realise any cohort surface.
- Expand the conformance corpus.
- Modify accepted register content.
- Modify accepted derivation evidence.
- Implement runtime semantics.
- Implement behaviour execution.
- Implement discovery functionality.
- Implement understanding functionality.
- Modify certified provider behaviour.
- Lift any standing pause.

Any activity outside these boundaries requires separate authority.

## Required Activities

- **A-1** Extend generation infrastructure beyond the current FA-ASSERTION-only execution path.
- **A-2** Implement revision-envelope validation and rejection pathways.
- **A-3** Implement typed-reference generation capability.
- **A-4** Implement enumeration-posture handling.
- **A-5** Implement FABRIC generation controls including FF-A exclusion enforcement.
- **A-6** Implement parenthetical sanitisation for identifier derivation.
- **A-7** Demonstrate deterministic regeneration behaviour.
- **A-8** Execute gate batteries against the existing realised population only.

## Deliverables

- **D-1** Pipeline Extension & Architecture Report.
- **D-2** Revision Envelope Validation Report.
- **D-3** Typed Reference Generation Report.
- **D-4** Enumeration Posture Handling Report.
- **D-5** FABRIC Generation Guard Report.
- **D-6** Regeneration Determinism Report.
- **D-7** Evidence Pack.
- **D-8** Execution Record.

## Strong Acceptance Criteria

### Generator Extension

- **AC-1** The generation pipeline supports class registration beyond FA-ASSERTION.
- **AC-2** Generator architecture is demonstrably multi-class capable.
- **AC-3** Existing FA-ASSERTION generation behaviour is preserved.
- **AC-4** No regression is introduced into existing generation outputs.

### Revision Envelope

- **AC-5** Revisions 1 through 6 are accepted and processed correctly.
- **AC-6** Out-of-envelope revisions are rejected.
- **AC-7** Rejection behaviour is evidenced.

### Typed References

- **AC-8** Typed-reference generation infrastructure is implemented.
- **AC-9** Typed-target resolution pathways are validated.
- **AC-10** No unresolved typed-reference pathway remains.

### Enumeration Postures

- **AC-11** Closed enumerations are supported.
- **AC-12** Derived enumerations are supported.
- **AC-13** Recorded-not-enumerated surfaces are supported.
- **AC-14** No fabricated enumeration is introduced.

### FABRIC Controls

- **AC-15** Qualified-label discipline is implemented.
- **AC-16** FABRIC-family generation pathways are validated.
- **AC-17** FABRIC-FF-A cannot generate through any generation path.
- **AC-18** FABRIC-FF-A exclusion is evidenced through tests.

### Identifier Generation

- **AC-19** Parenthetical sanitisation is implemented.
- **AC-20** Identifier derivation remains deterministic.
- **AC-21** FABRIC naming surfaces generate valid identifiers.

### Regeneration Hardening

- **AC-22** Generation is repeatable.
- **AC-23** Repeat execution produces byte-identical outputs.
- **AC-24** Empty-diff regeneration is demonstrated.
- **AC-25** No regeneration drift remains.

### Validation & Gates

- **AC-26** Build PASS.
- **AC-27** Vet PASS.
- **AC-28** Test PASS.
- **AC-29** Certification PASS.
- **AC-30** Crosswalk generation remains valid.
- **AC-31** Manifest generation remains valid.

### Governance

- **AC-32** No new domain class is generated.
- **AC-33** No cohort realisation occurs.
- **AC-34** No register mutation occurs.
- **AC-35** No accepted derivation evidence is modified.
- **AC-36** No standing pause is lifted.
- **AC-37** IC-5 results-capture discipline is maintained.
- **AC-38** All observations have explicit disposition or destination.
- **AC-39** The completion statement is demonstrably true.

## Completion Statement

ECOS-F:4:0 shall not be accepted unless the following statement is demonstrably true:

```text
The ECOS-F generation pipeline has been extended from a
single-class implementation into a revision-aware,
deterministic, multi-class-capable generation system
supporting typed references, enumeration postures,
qualified FABRIC naming discipline and FF-A exclusion
enforcement, while preserving the existing certified
posture and without generating any new domain-model
classes.
```

## Authority Constraints

- Serial commissioning remains in force.
- No downstream work unit may begin before ECOS-F:4:0 acceptance.
- ECOS-F:4:1 through ECOS-F:4:6 remain uncommissioned.
- All thirteen standing pauses remain unlifted.
- SD-1 obligations remain unchanged.
- M-2 and CP-1 remain tranche-level targets.

## Expected Outcome

Successful completion of ECOS-F:4:0 retires the principal technical uncertainty associated with multi-class generation and establishes the hardened execution path required for family-cohort realisation activities beginning with ECOS-F:4:1.

## Final Determination

```text
ECOS-F:4:0 Pipeline Extension & Regeneration Hardening — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Next Authority Activity: Acceptance Review and Disposition of
ECOS-F:4:0 upon submission of execution evidence.
```

## End Of Commissioning Authority Act
