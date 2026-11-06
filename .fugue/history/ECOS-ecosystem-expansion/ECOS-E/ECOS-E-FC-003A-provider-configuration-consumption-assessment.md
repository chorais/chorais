# ECOS-E-FC-003A — Provider Configuration Consumption Assessment

**DIRECTIVE ID:** ECOS-E-FC-003A

**Title:** Provider Configuration Consumption Assessment

**Status:** OPEN

**Classification:** Assessment · Consumption · Validation Preparation

**Authority:** figurativelycthulhu

**Consumers:** FC-003B · ECOS-E:8

**Origin:** FC-001 · ECOS-E:6 · ECOS-E:7

---

## Context

ECOS-E:6 and ECOS-E:7 independently identified the same pressure family:

Declarations exist.

Values exist.

Consumption is incomplete.

ECOS-E:6 demonstrated:

Provider configuration is carried through:

Environment Variables

Runtime Arguments

Registration Paths

while FC-001 demonstrated:

Chord already carries provider configuration values.

and ECOS-E:7 confirmed the same declaration-consumption pattern exists within
the Memory Provider family.

No architecture failure has been demonstrated.

No representation failure has been demonstrated.

The remaining question is:

Can provider configuration be consumed end-to-end using the accepted baseline?

## Purpose

Determine whether provider-declared configuration requirements can be:

Declared

Carried

Validated

Hydrated

Consumed

Observed

through the accepted platform.

The objective is assessment.

The objective is not implementation.

## Primary Question

Can provider-declared configuration requirements flow from declaration to
provider execution without architectural modification?

## Consumed Inputs

### Mandatory

ECOS-E-FC-001

ECOS-E:6 Reference AI Provider Validation Report

ECOS-E:7 Memory Provider Engine Assessment Report

AI Provider Object Model v1

Memory Provider Object Model v1

Contract Evolution Delta Ledger

CED-21

PR-1

PR-2

All findings remain authoritative.

## Assessment Scope

The assessment shall evaluate:

Provider Manifest

Chord

Admission

Hydration

Runtime Consumption

Observation

for both:

AI Providers

Memory Providers

## Mandatory Discovery Questions

### DQ-CA-1 — Provider Requirements

Determine:

Where provider configuration requirements can be declared.

Evaluate:

Manifest Fields

Declaration Content

Metadata Surfaces

Existing ADR-0101 Declaration Structures

The burden is discovery.

Not creation.

### DQ-CA-2 — Configuration Value Carriage

Determine:

How configuration values move through the system.

Evaluate:

Chord

Scenario

Runtime Arguments

Environment Variables

Registration Surfaces

Determine what is:

Current Reality

Potential Baseline Path

### DQ-CA-3 — Admission Validation

Determine whether the accepted platform contains a natural home for:

Configuration Validation

Admissibility Checks

Requirement Matching

Specific burden:

Can admission determine:

Required Values Present

Required Values Missing

Invalid Values

Unknown Values

using accepted structures?

### DQ-CA-4 — Hydration Consumption

Determine how admitted configuration becomes:

Provider Runtime State

Evaluate:

AI Providers

Memory Providers

individually.

Specific concern:

Is hydration already present but unwired?

Or absent entirely?

### DQ-CA-5 — Configuration Provenance

Determine whether the platform can observe:

Requirement Origin

Value Origin

Admission Outcome

Hydration Outcome

without exposing secret material.

### DQ-CA-6 — Cross-Family Applicability

Determine whether a single pattern applies to:

AI Providers

Memory Providers

or whether family-specific configuration paths are required.

The burden is evidence.

Not standardisation.

## Required End-to-End Trace

At least one complete trace shall be constructed.

Minimum example:

Provider Requirement

↓

Configuration Value

↓

Admission Evaluation

↓

Hydration

↓

Runtime Provider

↓

Observation

The trace may be simulated.

No implementation work is required.

The burden is proving the path exists.

## Mandatory Output Model

Produce:

Provider Configuration Consumption Model v1

describing:

Requirements

Values

Admission

Hydration

Consumption

Observation

and their ownership boundaries.

## Success Criteria

The concern is successful when:

A complete configuration consumption path has been identified or falsified.

and

The ownership model for:

Requirements

Values

Admission

Runtime

is evidenced.

and

A recommendation exists for whether implementation work is justified.

## Closure Question

Can provider configuration be consumed end-to-end using the accepted baseline,
or is additional baseline machinery required?

If that question can be answered through assessment rather than
implementation, the concern may be considered complete.

## Expected Successor

ECOS-E-FC-003B

Provider Configuration Consumption Implementation

## Authority Intent

FC-001 established where configuration should live.

ECOS-E:6 demonstrated real configuration usage.

ECOS-E:7 demonstrated the same consumption gap within the Memory family.

FC-003A shall determine whether the gap is:

Wiring

or

Missing baseline capability.

The objective is evidence.

Implementation authority is explicitly withheld.