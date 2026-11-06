# ECOS-E-FC-004 — Provider Configuration Governance

DIRECTIVE ID:
ECOS-E-FC-004

Title:
Provider Configuration Governance

Status:
OPEN

Classification:
Governance
Documentation
Validation Preparation

Authority:
figurativelycthulhu

Consumers:
ECOS-E:8
Provider Documentation
Future Provider Families

Origin:
FC-001
FC-003A
FC-003B

## Context

FC-003 established that provider configuration is now:

Declared

Carried

Validated

Hydrated

Consumed

Observed


for both:

AI Providers

Memory Providers


However validation additionally demonstrated:

Some configuration
is consumed.

Some configuration
is only carried.


Examples were observed where configuration:

Reached the provider

but did not alter
provider behaviour.


The accepted baseline does not currently define:

How consumed
configuration is disclosed.

How unconsumed
configuration is treated.

Whether unknown
configuration should be
accepted, warned, or rejected.

## Purpose

Determine governance expectations for provider configuration consumption.

The purpose is:

Documentation

Governance

Operator Transparency


The purpose is not:

Architecture

Runtime Redesign

Configuration Wiring

Schema Design

## Primary Question
How should provider
configuration consumption
be disclosed and governed
once configuration
consumption exists?

## Consumed Inputs
### Mandatory
FC-001 Findings

FC-003A
Provider Configuration
Consumption Model v1

FC-003B
Validation Review

Provider Object Models

Contract Evolution Ledger

PR-2

CED-21

## Workstream O-1
Consumed Configuration Documentation

Determine whether providers should declare:

Consumed Configuration

Carried Configuration

Required Configuration

Optional Configuration


as provider documentation.

### DQ-O1-1

Determine minimum operator-visible documentation.

Evaluate:

Configuration Key

Required

Optional

Consumed

Ignored

Defaulted

### DQ-O1-2

Determine whether consumed configuration forms part of:

Provider Documentation

Provider Validation Reports

Provider Certification Material

Other Existing Surfaces

### DQ-O1-3

Determine whether documentation obligations should apply equally to:

AI Providers

Memory Providers

Future Provider Families

## Workstream O-2
Unknown Configuration Handling

Determine governance expectations for configuration that is:

Unknown

Unsupported

Unconsumed

### DQ-O2-1

Evaluate possible postures:

Ignore

Warn

Reject


The burden is evidence.

Not preference.

### DQ-O2-2

Determine whether configuration should be:

Consumed

or

Rejected


as a platform expectation.

### DQ-O2-3

Determine ownership of enforcement.

Evaluate:

Admission

Hydration

Provider Runtime

Provider Implementation


without modifying architecture.

## Explicit Non-Decisions

FC-004 does not authorise:

Configuration Architecture

Schema Systems

Secret Channels

Trust Architecture

ADR Modifications

Provider Runtime Changes


Those concerns are already bounded elsewhere.

## Authority Note (recorded with directive)

FC-004 is **governance-only** and **must not reopen FC-001 or FC-003
decisions**. The configuration path is now considered established; FC-004
governs its use.

## Required Outputs
Provider Configuration
Governance Findings

Consumed Configuration
Documentation Recommendation

Unknown Configuration
Handling Recommendation

Provider Documentation
Recommendations

## Success Criteria

The concern is successful when:

The programme can explain:

What configuration
must be documented.

What configuration
must be consumed.

What configuration
may be ignored.

What configuration
must be rejected.


without redesigning the platform.

## Closure Question
How should provider
configuration consumption
be disclosed and governed
after FC-003?


If that question can be answered through governance findings rather than architecture changes, the concern may be considered complete.
