# ADR COMMISSION
# ADR-ADDR-01-COMMISSION-01

**Programme:** REGISTRY-ARCHITECTURE

**Phase:** Architecture Adoption

**ADR:** ADR-ADDR-01

**Title:** Registry Addressability Model

**Status:** APPROVED TO COMMENCE

---

# 1. Authority Basis

This commission is issued under:

```text
ADR-0151

Registry Identity Model
```

```text
AD-ADR-ID-01-SUBMISSION-01
```

```text
AD-PRR-01-01
```

```text
ARM-01
```

---

# 2. Purpose

The purpose of ADR-ADDR-01 is to define:

```text
Addressability

Locatability

Reference Rendering
```

for Registry Architecture.

ADR-ADDR-01 is the authoritative successor to the
addressability and locator concerns routed from:

```text
ED-30

IA-09

RR-04

RR-05
```

and:

```text
ID-OBS-01
```

---

# 3. Binding Inputs

## Identity Doctrine

```text
ADR-0151
```

Specifically:

```text
Identity

=

namespace/name@version
```

This identity model SHALL NOT be reopened
by ADR-ADDR-01.

---

## Architecture Doctrine

```text
TM-1

TY-8

RL-M

AD-1

INV-4

DIS-6

DIS-8

FED-4

CON-2
```

---

## Residual Sources

```text
ED-30

Registry Identity
Addressability
Resolution Semantics
```

```text
RR-04

URI Expansion
```

```text
RR-05

Identifier / Locator /
Discovery Expression
```

```text
IA-09

Locator Schema Residue
```

```text
ID-OBS-01
```

---

# 4. Governing Question

The governing question is:

```text
How is registry identity
made addressable and
discoverable?
```

---

# 5. Mandatory Questions

## AQ-1

Identifier vs Locator

What distinguishes:

```text
Identity
```

from:

```text
Locator
```

?

---

## AQ-2

Locator Model

What constitutes a registry locator?

---

## AQ-3

Discovery Expressions

How are addressability and discovery related?

How are they distinct?

---

## AQ-4

Reference Rendering

Evaluate:

```text
namespace/name@version

category:name@version

category:namespace/name@version
```

and any alternative forms supported by evidence.

---

## AQ-5

Federated Addressability

How do locators behave across:

```text
Visibility

Discovery

Resolution
```

boundaries?

---

## AQ-6

Implementation Neutrality

Can addressability survive:

```text
Python

Go

Different Storage Models

Federated Topologies
```

?

---

# 6. Explicit Evaluation

The ADR SHALL explicitly evaluate:

```text
ID-OBS-01

Classified Identity Rendering
```

Question:

```text
Should canonical
registry-reference rendering be:

category:namespace/name@version
```

while identity remains:

```text
namespace/name@version
```

?

---

This question SHALL receive an
explicit determination.

---

# 7. Required Discovery Outputs

## D-ADDR-1

```text
adr-addr-01-discovery.md


Including:

Locator Evidence Matrix

Addressability Doctrine Summary

ED-30 Residual Review

ID-OBS-01 Assessment
```

---

## D-ADDR-2

```text
adr-addr-01-analysis.md


Including:

Reference Form Analysis

Locator Model Analysis

Federated Addressability Analysis
```

---

## D-ADDR-3

```text
adr-addr-01-draft.md
```

---

# 8. ADR Constraints

The ADR SHALL NOT:

```text
Redefine Identity
```

The ADR SHALL NOT:

```text
Define Transport Protocols
```

The ADR SHALL NOT:

```text
Authorise Implementation
```

The ADR SHALL remain consistent with:

```text
ADR-0151

CON-2

FED-4

TR-LAYER-1
```

---

# 9. Acceptance Criteria

## AC-ADDR-1

Identifier / Locator boundary defined.

---

## AC-ADDR-2

Addressability model defined.

---

## AC-ADDR-3

Discovery relationship defined.

---

## AC-ADDR-4

Canonical rendering determined.

---

## AC-ADDR-5

Federated addressability defined.

---

## AC-ADDR-6

ED-30 residuals addressed or explicitly routed.

---

## AC-ADDR-7

ID-OBS-01 dispositioned.

---

## AC-ADDR-8

Cross-language neutrality preserved.

---

# 10. Authority Direction

The Authority determines:

```text
ADR-ADDR-01

COMMENCED
```

The Authority further determines that:

```text
Identity Has Been Ratified.

Addressability Remains Open.
```

The central question of the ADR is therefore:

```text
How are registry identities,
locators, discovery expressions
and resolution contexts related?
```

and not:

```text
What is a registry identity?
```

---

**ADR STATUS:** ACTIVE

**PRIMARY QUESTION:** How is registry identity
made addressable?

---

# ADDENDA

## ADDENDUM A

### URI Resolution Semantics

ADR-ADDR-01 SHALL explicitly
define URI resolution semantics.

The ADR shall determine:

```text
How URI authority is interpreted.

How URI context is established.

How URI resolution proceeds.

How URI resolution scope is
constrained.
```

The ADR shall distinguish:

```text
Identity

Locator

Resolution Context
```

and define the relationship
between them.

---

## ADDENDUM B

### Locator Failure Modes

ADR-ADDR-01 SHALL define a locator
failure model.

The ADR shall evaluate at minimum:

```text
Unknown Scheme

Unknown Authority

Unknown Namespace

Unknown Node

Unknown Resource

Version Not Found

Resolution Ambiguity

Authority Boundary Violation

Visibility Failure
```

The resulting model shall remain
consistent with:

```text
FR-CAN-1

OC-01B
```

---

## ADDENDUM C

### Local Addressability

ADR-ADDR-01 SHALL determine how
locators operate inside a single
authority domain.

Illustrative examples:

```text
persona://core/Researcher@1.0
```

```text
capability://workspace/Search@2.1
```

These examples are informative
only and do not constitute
adopted grammar.

---

## ADDENDUM D

### Mesh Addressability

ADR-ADDR-01 SHALL determine how
addressability operates across
federation boundaries.

Illustrative examples:

```text
persona://node_id/core/Researcher@1.0
```

```text
capability://node_id/workspace/Search@2.1
```

The ADR shall explicitly evaluate:

```text
Node Addressing

Authority Addressing

Domain Addressing
```

Questions include:

```text
Is node identity architectural?

Is node identity locational?

Is domain identity sufficient?

Should nodes appear in canonical
locator forms?
```

The ADR shall evaluate these
questions against:

```text
FED-1

FED-4
```

---

## ADDENDUM E

### Namespace Model

ADR-ADDR-01 SHALL determine:

```text
Namespace Meaning

Namespace Ownership

Namespace Delegation

Namespace Hierarchy
```

The ADR shall evaluate whether
namespaces support:

```text
Single-Level Structures

Hierarchical Structures

Delegated Structures
```

Illustrative forms:

```text
workspace
```

```text
org.finance
```

```text
myorg/finance
```

```text
myorg.finance.payroll
```

No syntax is pre-selected.

---

## ADDENDUM F

### Sub-Lattice Addressability

ADR-ADDR-01 SHALL determine how
addressability behaves across
nested and federated lattices.

Illustrative examples:

```text
lens://myorg-lattice/finance-lattice/account
```

```text
persona://research-lattice/core/Researcher@1.0
```

Questions include:

```text
Does lattice identity participate
in locator construction?

Does lattice identity form part
of authority context?

What relationship exists between:

Lattice

Domain

Namespace

Authority
```

?

The ADR shall evaluate these
questions against:

```text
FED-4

DIS-5
```

---

## ADDENDUM G

### Addressability Layers

ADR-ADDR-01 SHALL explicitly
evaluate locator-layering.

Candidate layers include:

```text
Identity

namespace/name@version
```

```text
Classified Reference

category:namespace/name@version
```

```text
Locator

scheme://authority/path
```

```text
Discovery Expression

query/filter form
```

The ADR shall determine:

```text
Which layers are architectural.

Which layers are renderings.

Which layers are locators.

Which layers are discovery
constructs.
```

ID-OBS-01 SHALL be evaluated
within this analysis.

---

## ADDENDUM H

### Additional Acceptance Criteria

The following criteria are added
to ADR-ADDR-01.

#### AC-ADDR-9

URI resolution semantics defined.

#### AC-ADDR-10

Locator failure model defined.

#### AC-ADDR-11

Namespace model defined.

#### AC-ADDR-12

Local and mesh locator models
defined.

#### AC-ADDR-13

Sub-lattice addressability
defined.

#### AC-ADDR-14

Addressability layering model
determined.

---

**NEXT AUTHORITY EVENT:** ADR-ADDR-01 Submission Review

---
END OF COMMISSION
