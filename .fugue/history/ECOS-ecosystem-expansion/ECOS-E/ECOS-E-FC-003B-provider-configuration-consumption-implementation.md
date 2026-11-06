# ECOS-E-FC-003B — Provider Configuration Consumption Implementation

**DIRECTIVE ID:** ECOS-E-FC-003B

**Title:** Provider Configuration Consumption Implementation

**Status:** COMMISSIONED

**Classification:** Implementation · Validation Preparation

**Authority:** figurativelycthulhu

**Consumers:** ECOS-E:8

**Origin:** ECOS-E-FC-003A

---

## Context

FC-003A established:

Configuration requirements have a declaration home.

Configuration values have carriage paths.

Hydration exists.

Observation exists.

The remaining gaps are:

G-1 — Admission Validation

G-2 — Hydration → Runtime Consumption

The concern is now implementation-scoped.

No architecture discovery remains.

`ECOS-E-FC-003A-PROVIDER-CONFIGURATION-CONSUMPTION-MODEL-V1.md`

## Purpose

Implement the configuration-consumption path identified by FC-003A.

The objective is:

Consumption.

The objective is not:

Architecture Design

Configuration Redesign

Schema Design

Trust Design

## Primary Question

Can provider configuration flow from declaration to provider execution
through the accepted platform structures?

## Consumed Inputs

### Mandatory

FC-001 Findings

FC-003A Directive

Provider Configuration Consumption Model v1

ECOS-E:6

ECOS-E:7

CED-21

PR-1

PR-2

## Authorised Scope

### G-1 — Admission Validation

Implement consumption logic within existing admission structures.

Required capability:

Required Present

Required Missing

Unknown Values

Admission Outcome

using accepted admission seams.

No new admission architecture is authorised.

### G-2 — Hydration Consumption

Implement forwarding of hydrated configuration into provider execution.

Required capability:

Configuration Value

↓

Hydration

↓

Provider Runtime

for:

AI Providers

Memory Providers

using accepted runtime structures.

No new runtime architecture is authorised.

### I-1 — Provenance

Record:

Value Origin

Admission Outcome

Hydration Outcome

without exposing secret values.

The burden is observability.

Not trust redesign.

## Mandatory Validation Targets

At least:

One AI Provider

and

One Memory Provider

must demonstrate:

Requirement

↓

Value

↓

Admission

↓

Hydration

↓

Runtime Consumption

through the implemented pathway.

## Explicit Exclusions

Not authorised:

Typed Configuration Schemas

Secret Channels

Credential Stores

Trust Models

ADR Changes

Manifest Version Changes

Chord Grammar Changes

Scenario Changes

Those concerns remain reserved.

## Required Deliverables

Configuration Consumption Implementation Report

Admission Validation Evidence

Hydration Evidence

Runtime Consumption Evidence

Provenance Evidence

Implementation Diff Review

## Success Criteria

The directive is successful when:

G-1 is closed.

and

G-2 is closed.

and

At least one AI Provider and At least one Memory Provider consume
configuration through the implemented path.

and

No architecture modification was required.

## Closure Question

Can provider configuration flow from declaration to runtime consumption
through the accepted platform structures?

If that question can be answered through implementation and evidence rather
than redesign, the concern may be considered complete.

## Authority Intent

FC-003A established that the configuration gap is a wiring problem.

FC-003B shall close the identified wiring gaps.

Architecture remains fixed.

Evidence remains authoritative.

Implementation is now the burden.