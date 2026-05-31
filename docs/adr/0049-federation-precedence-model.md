# ADR-0049: Federation Precedence Model

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

Status: Accepted
Date: 2026-04-13

## Context

Multi-source registry composition requires deterministic precedence semantics tied to trust, provenance, security, and compatibility awareness.

## Decision

Define a canonical multi-source precedence policy with explicit hierarchy, override semantics, overlay semantics, and awareness requirements.

## Consequences

Positive:
- deterministic source ordering and conflict handling baseline
- preserves local precedence authority under federation

Tradeoffs:
- precedence policy tuning may be needed as source diversity grows
