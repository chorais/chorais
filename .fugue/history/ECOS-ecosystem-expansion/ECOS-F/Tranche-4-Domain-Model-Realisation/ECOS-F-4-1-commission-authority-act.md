# COMMISSIONING AUTHORITY ACT
# ECOS-F:4:1 FA Cohort Realisation
# Work Unit Commission

## Authority Intent

ECOS-F:4 Domain Model Realisation is OPEN.

ECOS-F:4:0 Pipeline Extension & Regeneration Hardening has been accepted and closed, establishing:

- revision-aware generation;
- multi-class-capable pipeline infrastructure;
- typed-reference support;
- enumeration-posture support;
- qualified FABRIC naming discipline;
- deterministic regeneration behaviour;
- FF-A generation exclusion controls.

The Authority therefore commissions the first cohort realisation unit of ECOS-F:4. This work unit transitions the programme from pipeline preparation to executable model realisation and serves as the first proof that the accepted Register Revision 6 derivations can be transformed into certified executable artefacts through the hardened generation system.

## Commission

The Authority hereby commissions:

```text
ECOS-F:4:1
FA Cohort Realisation
```

Status: AUTHORISED FOR EXECUTION

| Item | Value |
|---|---|
| Tranche | ECOS-F:4 |
| Work Unit | ECOS-F:4:1 |
| Cohort | FA |
| Type | Domain Realisation |
| Position | First Realisation Cohort |
| Dependency | ECOS-F:4:0 Accepted |
| Certification Relationship | CP-1 Contribution |
| Milestone Relationship | M-2 Contribution |

## Purpose

To realise the remaining FA cohort classes as executable artefacts using the hardened generation pipeline established by ECOS-F:4:0 and to prove the end-to-end realisation path for the first family within the Register Revision 6 population.

This work unit constitutes the first direct execution of the Domain Model Realisation charter.

## Scope

### Included

#### FA Cohort Realisation

Realisation of all remaining FA family classes not already represented by FA-ASSERTION.

#### Generated Surfaces

- executable Go types;
- contract structures;
- field mappings;
- validator surfaces;
- invariant surfaces;
- fixture surfaces;
- test surfaces;
- crosswalk entries;
- manifest entries.

#### Register Fidelity

- preservation of registered field definitions;
- preservation of registered invariant definitions;
- preservation of typed-reference posture;
- preservation of revision-envelope behaviour.

#### Certification Activities

- regeneration validation;
- deterministic regeneration verification;
- build verification;
- vet verification;
- test execution;
- certification execution.

#### Repository Truth Activities

- register-to-type mapping verification;
- executable-artifact verification;
- shadow-implementation search;
- conformance evidence generation.

### Excluded

ECOS-F:4:1 SHALL NOT:

- realise FC classes;
- realise FB classes;
- realise FABRIC classes;
- realise FD or FE classes;
- realise FF classes;
- expand provider capabilities;
- implement runtime semantics;
- implement behavioural execution;
- modify Register Revision 6 content;
- alter approved derivation evidence;
- alter IC-2 determinations;
- modify CP-1 acceptance boundaries;
- lift any standing pause.

## Required Activities

- A-1: Generate executable artefacts for all remaining FA-family classes.
- A-2: Generate and verify field mappings.
- A-3: Generate and verify invariant mappings.
- A-4: Generate fixture populations.
- A-5: Generate and execute test populations.
- A-6: Update crosswalk and manifest evidence.
- A-7: Execute regeneration verification.
- A-8: Execute certification gates.
- A-9: Produce complete repository-truth evidence.

## Deliverables

- D-1: FA Cohort Realisation Report.
- D-2: Generated Artefact Inventory.
- D-3: Register-to-Type Crosswalk Update.
- D-4: Fixture & Test Evidence Report.
- D-5: Regeneration Verification Report.
- D-6: Certification Report.
- D-7: Repository Truth Report.
- D-8: Execution Record.

## Evidence Matrix

| Evidence ID | Required Evidence | Acceptance Target |
|---|---|---|
| E-1 | Generated type inventory | All commissioned FA classes evidenced |
| E-2 | Register-to-type mapping | Every realised class linked to executable location |
| E-3 | Field fidelity review | Registered fields present without omission |
| E-4 | Invariant fidelity review | Registered invariants present without omission |
| E-5 | Fixture inventory | Fixtures generated for realised classes |
| E-6 | Test inventory | Test surfaces generated and executable |
| E-7 | Build output | PASS |
| E-8 | Vet output | PASS |
| E-9 | Test output | PASS |
| E-10 | Certification output | PASS |
| E-11 | Regeneration verification | Empty diff |
| E-12 | Repeat-run corroboration | Byte-identical output |
| E-13 | Manifest review | Updated and synchronized |
| E-14 | Crosswalk review | Updated and synchronized |
| E-15 | Repository-truth inspection | Complete and non-sampled |
| E-16 | Shadow implementation search | Clean |
| E-17 | Observation register | Every observation dispositioned |
| E-18 | Governance review | No scope violations |

## Strong Acceptance Criteria

### Realisation Completeness

- AC-1: Every commissioned FA class possesses executable generated artefacts.
- AC-2: No commissioned FA class remains unrealised.
- AC-3: No partially realised FA implementation remains.
- AC-4: Every realised class appears in the register-to-type crosswalk.
- AC-5: Every realised class appears in manifest outputs where applicable.

### Field Fidelity

- AC-6: All registered FA fields are represented.
- AC-7: No registered FA field is omitted.
- AC-8: No field is fabricated beyond the accepted register.
- AC-9: Field mappings are evidenced.

### Invariant Fidelity

- AC-10: All registered FA invariants are represented.
- AC-11: No registered FA invariant is omitted.
- AC-12: No unratified invariant is introduced.
- AC-13: Invariant mappings are evidenced.

### Generated Surface Quality

- AC-14: Generated artefacts compile successfully.
- AC-15: Generated artefacts pass validation.
- AC-16: Generated artefacts are traceable to register sources.
- AC-17: Fixture surfaces are generated and evidenced.
- AC-18: Test surfaces are generated and evidenced.
- AC-19: Generated outputs remain deterministic.

### Regeneration Integrity

- AC-20: Regeneration verification PASS.
- AC-21: Regeneration produces empty diff.
- AC-22: Repeat-run corroboration proves byte-identical output.
- AC-23: No regeneration drift exists.

### Certification

- AC-24: Build PASS.
- AC-25: Vet PASS.
- AC-26: Test PASS.
- AC-27: Certification PASS.
- AC-28: Crosswalk verification PASS.
- AC-29: Manifest verification PASS.

### Repository Truth

- AC-30: Repository-truth inspection is complete.
- AC-31: Inspection is non-sampled.
- AC-32: Documentation is not counted as implementation.
- AC-33: No architectural substitution occurs.
- AC-34: Shadow-implementation search is clean.

### Governance

- AC-35: No non-FA cohort is realised.
- AC-36: No register mutation occurs.
- AC-37: No accepted derivation evidence is altered.
- AC-38: IC-5 discipline is maintained.
- AC-39: All observations receive explicit disposition or destination.
- AC-40: No standing pause is lifted.
- AC-41: The completion statement is demonstrably true.

## Completion Statement

ECOS-F:4:1 shall not be accepted unless the following statement is demonstrably true:

> Every commissioned FA cohort class has been realised as executable, traceable, certified and regenerable software artefacts preserving the accepted Register Revision 6 field and invariant definitions, with complete repository-truth evidence, no register mutation, no scope violation and no regression of certified programme posture.

## Authority Constraints

- ECOS-F:4:2 remains uncommissioned.
- ECOS-F:4:3 remains uncommissioned.
- ECOS-F:4:4 remains uncommissioned.
- ECOS-F:4:5 remains uncommissioned.
- ECOS-F:4:6 remains uncommissioned.
- CP-1 remains the tranche closure boundary.
- M-2 remains the tranche milestone.
- All standing pauses remain unlifted.
- Serial commissioning remains mandatory.

## Expected Outcome

Successful completion of ECOS-F:4:1 establishes the first realised family cohort within ECOS-F:4, validates the hardened generation path created by ECOS-F:4:0 under real cohort conditions, materially advances progress toward M-2, and provides the model for subsequent cohort realisation work units.

## Final Determination

ECOS-F:4:1 FA Cohort Realisation — COMMISSIONED.

Status: AUTHORISED FOR EXECUTION.

Authorised Deliverables: D-1 through D-8.

Acceptance Boundary: AC-1 through AC-41 plus Evidence Matrix E-1 through E-18.

Next Authority Activity: ECOS-F:4:1 Acceptance Review upon submission of execution evidence.
