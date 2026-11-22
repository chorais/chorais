# ECOS-F:2
# ECOS-F:2:5
# CA-1 Restart / Re-Read Validation Commission

## Status

Commissioned Work Unit

## Authority Basis

Commissioned under:

```text
ECOS-F:2 Charter

§6 Work Unit Catalogue

ECOS-F:2:5
CA-1 Restart / Re-Read Validation
```

following successful completion and acceptance of:

```text
ECOS-F:2:1
Provider Conformance Harness &
Equivalence Specification

ECOS-F:2:2
SQLite Persistence Provider

ECOS-F:2:3
PostgreSQL Persistence Provider

ECOS-F:2:4
Cross-Provider Certification &
Equivalence Report
```

and under the confirmed tranche rulings:

```text
E2-R1
Provider Equivalence Standard

E2-R2
Serial Discipline

E2-R3
Contract Freeze

E2-R4
Scope Boundary
```

---

# Purpose

Resolve:

```text
CA-1
Restart / Re-Read Validation
```

which entered ECOS-F:2 as an inherited capability-assessment item from ECOS-F:1.

This work unit exists to transform:

```text
Restart Behaviour
```

from:

```text
Mechanism-Inferred Capability
```

into:

```text
Demonstrated And Certified Capability
```

through execution against the certified provider set.

---

# Background

ECOS-F:1 demonstrated:

```text
Persist

↓

Retrieve

↓

Validate
```

but restart behaviour was inferred from implementation structure rather than explicitly demonstrated.

ECOS-F:2 established:

```text
Certified Filesystem Provider

Certified SQLite Provider

Certified PostgreSQL Provider

Certified Equivalence Standard

Certified Cross-Provider Behaviour
```

and is now in a position to verify restart and re-read behaviour directly.

---

# Scope

## Included

### Restart Validation

Verification that records remain retrievable following complete process restart.

---

### Re-Read Validation

Verification that records remain valid when re-read after restart.

---

### Cross-Provider Validation

Execution of restart validation across:

```text
Filesystem

SQLite

PostgreSQL
```

providers.

---

### Provider Lifecycle Validation

Verification that provider open/close/re-open cycles preserve certified behaviour.

---

### Certification Evidence

Generation of results artefacts demonstrating restart behaviour.

---

## Excluded

This work unit SHALL NOT:

```text
Modify Contracts

Modify Providers

Expand Register Classes

Implement New Store Actions

Amend Envelopes

Implement Discovery

Implement Relationships

Implement Collections

Implement Governance Runtime

Implement Mesh

Implement Federation
```

---

# Capability Under Assessment

## CA-1

### Restart / Re-Read Validation

Current Status:

```text
Mechanism-Inferred
```

Target Status:

```text
Demonstrated

Certified

Closed
```

---

# Defined Validation Chain

The following sequence shall be demonstrated on every certified provider.

```text
Generate Fixture

↓

Persist

↓

Close Provider

↓

Terminate Process

↓

Reopen Provider

↓

Retrieve

↓

Validate

↓

Compare
```

---

# Cross-Provider Validation Matrix

Restart validation shall be executed against:

### P-1

```text
Filesystem
```

---

### P-2

```text
SQLite
```

---

### P-3

```text
PostgreSQL
```

---

# Required Activities

## A-1

Review ECOS-F:2:4 certification outputs.

---

## A-2

Define restart-validation test corpus.

---

## A-3

Persist records through each certified provider.

---

## A-4

Close provider surfaces cleanly.

---

## A-5

Restart execution processes.

---

## A-6

Re-open provider surfaces.

---

## A-7

Retrieve previously persisted records.

---

## A-8

Revalidate retrieved records.

---

## A-9

Verify byte-identity preservation.

---

## A-10

Produce certification evidence and closure recommendations.

---

# Deliverables

## D-1

Restart Validation Specification

---

## D-2

Filesystem Restart Validation Report

---

## D-3

SQLite Restart Validation Report

---

## D-4

PostgreSQL Restart Validation Report

---

## D-5

Cross-Provider Restart Equivalence Report

---

## D-6

CA-1 Closure Recommendation

---

## D-7

Dedicated Results Artefacts

---

# Testing Requirements

The following testing strata remain mandatory.

### T-1

```text
Unit Tests
```

---

### T-2

```text
Integration Tests
```

---

### T-3

```text
Golden Tests
```

where deterministic outputs exist.

---

### T-4

### Dark Tests

covering corruption and restart-failure scenarios.

---

### T-5

```text
Conformance Tests
```

through the accepted harness.

---

### T-6

```text
Equivalence Tests
```

across the certified provider set.

---

# Acceptance Criteria

## ECOS-F:2:5-AC1

Restart validation is executed against the filesystem provider.

---

## ECOS-F:2:5-AC2

Restart validation is executed against the SQLite provider.

---

## ECOS-F:2:5-AC3

Restart validation is executed against the PostgreSQL provider.

---

## ECOS-F:2:5-AC4

Previously persisted records are retrieved successfully after restart.

---

## ECOS-F:2:5-AC5

Retrieved records remain contract-valid after restart.

---

## ECOS-F:2:5-AC6

Positive fixtures continue to pass after restart.

---

## ECOS-F:2:5-AC7

Negative fixtures continue to fail for their expected rule identities after restart.

---

## ECOS-F:2:5-AC8

ET-1 classifications remain unchanged after restart.

---

## ECOS-F:2:5-AC9

ET-2 classifications remain unchanged after restart.

---

## ECOS-F:2:5-AC10

Rule identities remain unchanged after restart.

---

## ECOS-F:2:5-AC11

Byte identity is preserved for persisted and retrieved records.

---

## ECOS-F:2:5-AC12

Provider open/close/re-open cycles do not alter certified behaviour.

---

## ECOS-F:2:5-AC13

Cross-provider restart equivalence is demonstrated.

---

## ECOS-F:2:5-AC14

No provider modifications are required to achieve restart validation.

---

## ECOS-F:2:5-AC15

The regeneration gate remains passing.

---

## ECOS-F:2:5-AC16

No contract drift is introduced.

---

## ECOS-F:2:5-AC17

Dedicated results artefacts exist and satisfy IC-5.

---

## ECOS-F:2:5-AC18

Build verification passes.

---

## ECOS-F:2:5-AC19

Vet verification passes.

---

## ECOS-F:2:5-AC20

Test verification passes.

---

## ECOS-F:2:5-AC21

Unit-test coverage exists for restart paths.

---

## ECOS-F:2:5-AC22

Integration tests exercise real provider restart behaviour.

---

## ECOS-F:2:5-AC23

Dark-test coverage exists for restart-failure scenarios.

---

## ECOS-F:2:5-AC24

Cross-provider equivalence remains certified following restart validation.

---

## ECOS-F:2:5-AC25

CA-1 is supported by direct evidence rather than inference.

---

## ECOS-F:2:5-AC26

A closure recommendation for CA-1 is produced.

---

# Success Criteria

## SC-1

CA-1 is no longer inferred.

---

## SC-2

Restart behaviour is demonstrated.

---

## SC-3

Restart behaviour is certified.

---

## SC-4

Certified providers remain equivalent after restart.

---

## SC-5

The persistence architecture retains certified behaviour across process lifecycle boundaries.

---

## SC-6

CA-1 may be formally closed.

---

# Deliverables Checklist

| Deliverable | Required |
|------------|----------|
| Restart Validation Specification | ☐ |
| Filesystem Restart Report | ☐ |
| SQLite Restart Report | ☐ |
| PostgreSQL Restart Report | ☐ |
| Cross-Provider Restart Report | ☐ |
| CA-1 Closure Recommendation | ☐ |
| Results Artefacts | ☐ |
| Build Verification | ☐ |
| Vet Verification | ☐ |
| Test Verification | ☐ |
| Execution Record | ☐ |

---

# Completion Condition

ECOS-F:2:5 shall be considered complete when:

```text
Restart Validation Complete

Cross-Provider Agreement Maintained

CA-1 Supported By Evidence

Results Captured

Verification Passes
```

and the following statement is demonstrably true:

```text
Persisted records remain
retrievable, valid and
equivalent across certified
providers following complete
provider shutdown and
process restart.
```

---

# Expected Outcome

Successful execution of ECOS-F:2:5 shall close CA-1, eliminate the final inferred capability remaining from ECOS-F:1, and complete lifecycle validation of the certified persistence architecture.

## End Of Commission
