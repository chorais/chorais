# ADR-0045: Registry Test Coverage Requirements

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Coverage expectations are currently implicit and inconsistently scoped across registry-related subsystems.

## Decision

Define canonical matrix-level minimum coverage surfaces and thresholds:
- loader >= 90%
- discovery >= 90%
- runtime_registry_hub >= 90%
- governance_metadata >= 90%
- effective_ir_lowering >= 85%
- scena_construction >= 85%

Coverage values are contract minima for X.6.7 matrix compliance.

## Consequences

Positive:
- explicit subsystem coverage expectations
- better CI and readiness signaling for X.7/X.8
- reduced ambiguity for enforcement ticket gating

Tradeoffs:
- thresholds may need revisiting as scope expands
- requires consistent mapping from tests to surfaces
