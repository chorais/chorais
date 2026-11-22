# ECOS-F Tranche A
# WP-04 Execution Directive
# ADR-0140 Contract Foundation

> **Transcription note.** Recorded verbatim from Authority direction supplied
> in session on 2026-11-18. No wording altered. Directive text follows.

---

## Status

Authorised Work Package

## Authority Basis

Authorised by:

```text
TA-01 D-6

WP-04
ADR-0140 Contract Foundation
```

Following successful completion of:

```text
WP-01
Repository Bootstrap

WP-02
Contract Strategy

WP-03
Go Module Initialisation
```

and informed by:

```text
ADR-0140
Canonical Lattice Object Schema

ACA-09 D-6

WP-02
Contract Strategy Analysis Report
```

---

# Purpose

Produce the first operational implementation of the:

```text
Canonical Contract Register
```

defined by:

```text
ADR-0140 F-4

and

CC-2
```

and establish the implementation foundation for:

```text
Generated Contract Types

Generated Validators

Generated Fixtures

Generated Documentation

Contract Provenance

Regeneration Gate
```

This work package is the first implementation work package that creates
authoritative implementation artefacts.

---

# Background

WP-02 established:

```text
ADR-0140

↓

Canonical Contract Register

↓

Generated Artefacts

↓

Runtime Types
```

as the mandatory contract-authority chain.

WP-04 shall produce the first implementation of that chain.

---

# Scope

## Included

### Canonical Contract Register

Implementation of:

```text
F-A

F-B

F-C

F-D

F-E

F-F
```

contract families.

---

### Contract Definitions

Including:

```text
Field Definitions

Reference Definitions

Cardinality Rules

Enumerations

Type Mappings
```

---

### Generation Framework

Generation of:

```text
Types

Validators

Fixtures

Documentation
```

from the register.

---

### Provenance Framework

Implementation of:

```text
Source Attribution

Owning ADR References

Generation Metadata

Contract Revision Metadata
```

---

### Regeneration Gate

Implementation approach for:

```text
Generate

↓

Diff

↓

Empty Diff

or

Fail Build
```

discipline.

---

## Excluded

WP-04 SHALL NOT implement:

```text
Persistence Providers

Assertion Storage

Discovery

Understanding

Governance Runtime

Collections

Relationships

Federation

Mesh Operation
```

except where required for contract representation.

---

# Objectives

## O-1

Create Canonical Contract Register foundation.

---

## O-2

Define F-A through F-F contract inventory.

---

## O-3

Produce first generated contract artefacts.

---

## O-4

Establish provenance model.

---

## O-5

Establish regeneration discipline.

---

## O-6

Provide complete input package for:

```text
WP-05
Filesystem Provider
```

---

# Required Activities

## A-1 Contract Register Production

Create the initial Canonical Contract Register.

---

## A-2 Inventory Production

Produce all contract inventory classes:

### F-A

```text
Knowledge Artefacts
```

---

### F-B

```text
Relationship Artefacts
```

---

### F-C

```text
Collection Artefacts
```

---

### F-D

```text
Governance Artefacts
```

---

### F-E

```text
Operational Artefacts
```

---

### F-F

```text
ACA-09
Record-Class Artefacts
```

---

## A-3 ADR Mapping

For every contract:

Record:

```text
Owning ADR

Owning Determination

Derivation Source
```

---

## A-4 Type Mapping

Implement ADR-0140 D-3 mappings.

---

## A-5 Reference Mapping

Implement:

```text
IR-1
through
IR-8
```

reference rules.

---

## A-6 Enumeration Mapping

Implement:

```text
ADR-0140 D-6
```

closed-set handling.

---

## A-7 YAML Posture Compliance

Implement:

```text
ADR-0140 D-7
```

requirements.

---

## A-8 Generated Artefacts

Produce:

```text
Go Types

Validators

Documentation

Fixtures
```

## A-8a Positive Fixture Generation

Produce conformant fixtures
for all implemented contract
classes.

---

## A-8b Negative Fixture Generation

Produce generated invalid
fixtures exercising:

Unknown Fields

Missing Required Fields

Cardinality Violations

Reference Violations

Enumeration Violations

Malformed Values

YAML Profile Violations

Version Violations

---

## A-9 Provenance Metadata

Ensure generated outputs contain:

```text
Generation Metadata

Register Revision

ADR References

Generator Identity
```

---

## A-10 Regeneration Gate

Define and implement regeneration workflow.

---

# Deliverables

## D-1

Canonical Contract Register

---

## D-2

Contract Inventory

F-A through F-F

---

## D-3

Type Generation Framework

---

## D-4

Generated Go Contract Types

---

## D-5

Generated Validators

---

## D-6

Generated Fixture Set

## D-6a

Generated Positive Fixture Set

---

## D-6b

Generated Negative Fixture Set

---

## D-7

Generated Documentation

---

## D-8

Provenance Header Framework

---

## D-9

Regeneration Gate Implementation

---

## D-10

WP-05 Handoff Package

---

# Acceptance Criteria

## WP-04-AC1

A Canonical Contract Register exists.

---

## WP-04-AC2

Every contract class:

```text
F-A

F-B

F-C

F-D

F-E

F-F
```

is represented.

---

## WP-04-AC3

Every contract identifies:

```text
Owning ADR

Owning Determination

Derivation Source
```

---

## WP-04-AC4

Reference typing implements:

```text
IR-1
through
IR-8
```

requirements.

---

## WP-04-AC5

Enumerations implement:

```text
ADR-0140 D-6
```

requirements.

---

## WP-04-AC6

Generated Go contract types exist.

---

## WP-04-AC7

Generated validators exist.

---

## WP-04-AC8

Generated fixtures exist.

## WP-04-AC8a

Generated positive fixtures exist
for every implemented contract
class.

---

## WP-04-AC8b

Generated negative fixtures exist
for every implemented contract
class.

---

## WP-04-AC8c

Negative fixtures include
unknown-field violations
required by ADR-0140 Y-5.

---

## WP-04-AC8d

Negative fixtures include
closed-enumeration violations
required by ADR-0140 D-6.

---

## WP-04-AC8e

Negative fixtures include
reference-typing violations
covering IR-1 through IR-8.

---

## WP-04-AC8f

Negative fixtures include
YAML-profile violations
covering prohibited constructs
defined by ADR-0140 D-7.

---

## WP-04-AC8g

Generated validators reject
all negative fixtures.

---

## WP-04-AC8h

Generated validators accept
all positive fixtures.

---

## WP-04-AC9

Generated documentation exists.

---

## WP-04-AC10

All generated artefacts contain provenance metadata.

---

## WP-04-AC11

A regeneration workflow exists.

---

## WP-04-AC12

Generated artefacts can be deleted and recreated solely from:

```text
Canonical Contract Register
```

without information loss.

---

## WP-04-AC13

No hand-authored runtime contract type is required.

---

## WP-04-AC14

CC-2 production obligations are demonstrably satisfied.

---

## WP-04-AC15

CC-3 crosswalk inputs are produced.

---

## WP-04-AC16

CC-4 naming and instrument-form flags remain explicitly tracked.

---

## WP-04-AC17

Repository builds successfully after integration of generated artefacts.

---

## WP-04-AC18

No persistence provider implementation is required to satisfy WP-04.

---

# Success Criteria

## SC-1

The Canonical Contract Register becomes the practical source of
implementation truth.

---

## SC-2

All generated artefacts derive exclusively from the Register.

---

## SC-3

Manual contract drift becomes mechanically detectable.

---

## SC-4

WP-05 can consume generated contract types without contract
reinterpretation.

---

## SC-5

WP-07 and WP-08 can consume generated validators and fixtures without
additional contract work.

---

# Deliverables Checklist

| Deliverable | Required |
|------------|----------|
| Canonical Contract Register | ☐ |
| F-A Inventory | ☐ |
| F-B Inventory | ☐ |
| F-C Inventory | ☐ |
| F-D Inventory | ☐ |
| F-E Inventory | ☐ |
| F-F Inventory | ☐ |
| ADR/Determination Crosswalk | ☐ |
| Type Generation Framework | ☐ |
| Generated Go Types | ☐ |
| Generated Validators | ☐ |
| Generated Fixtures | ☐ |
| Positive Fixtures | ☐ |
| Negative Fixtures | ☐ |
| Validator Acceptance Report | ☐ |
| Generated Documentation | ☐ |
| Provenance Header Model | ☐ |
| Regeneration Workflow | ☐ |
| Build Verification | ☐ |
| WP-05 Handoff Package | ☐ |

---

# Completion Criteria

WP-04 shall be considered complete when:

```text
Canonical Contract Register Exists

Generated Artefacts Exist

Positive Fixtures Created

Negative Fixtures Created

Validators Accept Positive Fixtures

Validators Reject Negative Fixtures

Provenance Exists

Regeneration Gate Exists

Build Succeeds

WP-05 Inputs Exist
```

and the following statement is true:

```text
Generated artefacts may be deleted
and recreated solely from the
Canonical Contract Register
without loss of contract information.
```

---

# Expected Outcome

Successful completion of WP-04 shall establish:

```text
First Operational Contract Foundation

First Generated Lattice Types

First Generated Validators

First Generated Fixtures

First Regeneration Workflow
```

and provide the complete contract baseline required for:

```text
WP-05
Filesystem Persistence Provider
```

implementation.

## End Of Work Package Directive

---

### Negative Fixture Principle

Negative fixtures are not
hand-authored test assets.

Negative fixtures are generated
contract artefacts derived from
the same Canonical Contract
Register as positive fixtures.

A contract cannot be considered
complete until both valid and
invalid representations can be
generated mechanically.
