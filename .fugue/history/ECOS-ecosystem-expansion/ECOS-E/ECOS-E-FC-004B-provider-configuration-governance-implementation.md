# ECOS-E-FC-004B — Provider Configuration Governance Implementation (Commission)

DIRECTIVE ID:
ECOS-E-FC-004B

Title:
Provider Configuration
Governance Implementation

Status:
COMMISSIONED

Classification:
Implementation
Documentation
Provider Governance

Authority:
figurativelycthulhu

Consumers:
ECOS-E:8
Future Provider Families
Future Engine Families

Origin:
FC-004

## Context

FC-004 completed governance assessment and established:

Consumed-Or-Disclosed

Reject

Warn

Ignore

Filtered (Reserved)


as the accepted governance outcomes.

The findings now require implementation.

No further governance discovery is authorised.

## Purpose

Implement the governance outcomes of FC-004.

The objective is:

Documentation

Consistency

Provider Guidance

Engine Governance


The objective is not:

Architecture

Runtime Redesign

Schema Systems

Filtered Runtime Enforcement

## Primary Question

Can the FC-004 governance
findings be implemented
consistently across providers
and engines?

## Workstream GI-1
Provider Configuration Documentation

Create:

docs/providers/configuration.md


as the canonical operator reference.

The document shall explain:

Configuration Lifecycle

Admission

Hydration

Consumption

Observation

Governance Postures


and reference the accepted FC-001/003/004 findings.

## Workstream GI-2
Provider Configuration Blueprint

Produce a reusable blueprint for:

AI Providers

Memory Providers

Future Providers

Future Engines


The blueprint becomes the standard authoring template.

Minimum structure:

Provider Identity

Purpose

Configuration Surface

Required Keys

Optional Keys

Consumed Keys

Ignored Keys

Default Values

Behavioural Effects

Admission Rules

Warning Rules

Observation Surfaces

## Workstream GI-3
Machine-Readable Alignment

Validate that documented configuration surfaces align with:

configuration_requirements

configuration_admission


and other machine-readable registry metadata.

Documentation must not diverge from the machine-readable source of truth.

## Workstream GI-4
Engine Admissibility Documentation

Document the distinction between:

Provider Configuration

and

Engine Configuration


including:

Required Values

Optional Values

Admission Checks

Warning Behaviour

Rejection Behaviour


The goal is that operators understand:

What the engine uses

What the provider uses

What is merely carried

## Workstream GI-5
Future Family Template

Produce a reusable onboarding template for:

ECOS Provider Families

ECOS Engine Families


so future work may inherit governance expectations without repeating FC-004.

This template shall become the normative starting point for:

Reference Providers

Reference Engines

Future Family Expansion

## Explicit Exclusions

Not authorised:

Filtered Enforcement

Schema Introduction

Secret Channels

Trust Model Changes

ADR Modifications

Provider Runtime Changes


These remain outside scope.

## Required Deliverables

Provider Configuration
Reference Documentation

Provider Configuration
Blueprint Template

Engine Admissibility
Guidance

Future Family Authoring
Template

Implementation Report

## Success Criteria

The concern is successful when:

A canonical
configuration reference
exists.


and

A reusable provider
template exists.


and

A reusable engine
template exists.


and

The consumed-or-disclosed
governance model is
implemented in documentation.


and

Future provider authors
can implement a new provider
without re-discovering
configuration governance.


and

Future engine authors
can implement admissibility
surfaces without re-discovering
engine governance.

## Closure Question

Can provider and engine
configuration governance
be implemented as reusable,
documented standards for
future ECOS families?

## Authority Intent

FC-001 established
where configuration lives.

FC-003 established
how configuration is consumed.

FC-004 established
how configuration is governed.

FC-004B shall ensure
those findings become
reusable standards
for future providers
and engines.

---

## FC-004B Addendum A1
Configuration Governance Acceptance Matrix

FC-004B-A1

Provider Configuration
Governance Acceptance Matrix

Documentation Validation

| ID | Requirement | Pass Criteria |
|---|---|---|
| DOC-1 | Provider documented | Provider has configuration reference |
| DOC-2 | Required keys documented | All required keys listed |
| DOC-3 | Optional keys documented | All optional keys listed |
| DOC-4 | Consumed keys documented | All consumed keys identified |
| DOC-5 | Ignored keys documented | Ignored behaviour disclosed |
| DOC-6 | Behavioural effect documented | Consumed keys describe runtime impact |
| DOC-7 | Defaults documented | Default values identified |
| DOC-8 | Admission rules documented | Reject/Warn behaviour documented |

Machine Readable Validation

| ID | Requirement | Pass Criteria |
|---|---|---|
| MR-1 | configuration_requirements present | Registry metadata populated |
| MR-2 | configuration_admission present | Admission outcome exposed |
| MR-3 | Required keys represented | Machine-readable |
| MR-4 | Optional keys represented | Machine-readable |
| MR-5 | Admission outcomes observable | Validation evidence exists |

Consumption Validation

| ID | Requirement | Pass Criteria |
|---|---|---|
| CON-1 | Consumed keys demonstrated | Behaviour changes when value changes |
| CON-2 | Admission enforced | Missing required values rejected |
| CON-3 | Warn posture demonstrated | Undeclared values surfaced |
| CON-4 | Provenance visible | Configuration source visible |
| CON-5 | Consumption documented | Documentation equals implementation |

Governance Validation

| ID | Requirement | Pass Criteria |
|---|---|---|
| GOV-1 | Reject posture implemented | Missing required values fail |
| GOV-2 | Warn posture implemented | Unknown values warned |
| GOV-3 | Ignore posture disclosed | Ignored behaviour documented |
| GOV-4 | Consumed-or-disclosed rule satisfied | No silent inertness |
| GOV-5 | Secret values absent from documentation | Redaction verified |

---

## FC-004B Addendum A2
Provider Configuration Blueprint

FC-004B-A2

Provider Configuration
Reference Template

### Provider Identity

```
provider:
  id:
  family:
  version:
```

### Purpose

What this provider does.

Primary runtime role.

Dependencies.

### Configuration Surface

| Key | Required | Consumed | Default | Behavioural Effect |
|---|---|---|---|---|
| example_key | Yes/No | Yes/No | value | explanation |

### Required Keys

```
required:
  - endpoint
  - api_key
```

### Optional Keys

```
optional:
  - temperature
  - top_k
```

### Consumed Keys

```
consumed:
  - endpoint
  - temperature
```


Keys altering provider behaviour.

### Ignored Keys

```
ignored:
  - legacy_mode
```


Document rationale.

### Admission Behaviour

Missing Required:
REJECT

Malformed:
REJECT

Unknown:
WARN

Ignored:
DISCLOSED

### Provenance Surfaces

Requirements

Admission Result

Hydration Result

Consumption Result

### Runtime Effects

| Key | Runtime Effect |
|---|---|
| max_tokens | Alters completion length |
| top_k | Alters retrieval cardinality |

### Validation Evidence

Reference validation report.

Demonstrated consumed keys.

Last validation date.

---

## FC-004B Addendum A3
Engine Configuration Blueprint

This is the bit I think is particularly valuable long-term.

Providers consume configuration.

Engines govern configuration.

The distinction should be explicit.

FC-004B-A3

Engine Configuration
Reference Template

### Engine Identity

```
engine:
  id:
  family:
  version:
```

### Engine Responsibility

Admission

Hydration

Validation

Routing

Execution

Observation

### Admissibility Surface

| Key | Required | Purpose |
|---|---|---|
| endpoint | Yes | Connection target |
| db_path | Yes | Storage location |
| api_key | Optional | Runtime credential |

### Admission Rules

| Rule | Action |
|---|---|
| Missing Required | Reject |
| Malformed Value | Reject |
| Unknown Value | Warn |
| Ignored Value | Disclose |

### Ownership Boundaries

Provider
owns requirements.

Deployment
owns values.

Admission
owns validation.

Runtime
owns execution.


This is now effectively normative following FC-001, FC-003A and FC-003B.

### Observation Surface

Requirement Origin

Value Origin

Admission Outcome

Hydration Outcome

Consumption Outcome

### Enforcement Surface

Reject

Warn

Ignore

Filtered (Reserved)


Filtered must include:

Status:
Reserved

Not Implemented


until future authority action.

---

## Additional FC-004B Acceptance Criterion

I would add one more closure requirement:

FC-004B is not complete
until at least:

One AI Provider

and

One Memory Provider

have been documented
using the canonical
provider template.


and:

At least one engine
surface has been
documented using
the engine template.


That ensures the templates are not merely created, but proven workable before E:8 inherits them.
