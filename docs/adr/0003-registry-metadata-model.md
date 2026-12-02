# ADR-0003: Registry Metadata Model — 7 Governance Pillars

Category: [ADRs](README.md)
Related: [Specifications](../spec/README.md) | [Governance](../governance/README.md)

> **Convergence pointer (AUTHORITY-ADR-CONVERGENCE-01, hygiene item H-3):** Registry architecture doctrine has been consolidated into [ADR-0147 — Registry Architecture and Canonical Meaning](ADR-0147-registry-architecture-and-canonical-meaning.md) (CONV-03). This record is preserved unchanged as a legacy source; where readings differ, ADR-0147 governs (ratified by AUTHORITY-ADR-CONVERGENCE-REVIEW-01, AD-CONV-6, 2026-12-02).

**Date**: 2026-04-13  
**Status**: Proposed  
**Context**: X.6.0 — Canonical Registry Contract  
**Related**: ADR-0002

---

## Decision

**Adopt 7 governance metadata pillars as the canonical governance model for all registry entries.**

Every entry must include:

1. **Identity**: principal_id, identity_kind, scope
2. **Governance**: risk_class, impact_class, explainability, auditability, compliance_tags
3. **Behavioral**: is_deterministic, is_idempotent, has_side_effects, execution_timeout_ms
4. **Lifecycle**: created_at, updated_at, deprecated_at, retired_at, maintenance_level
5. **Forensics**: execution_count, last_executed_at, failure_count, error_rate
6. **Ethics**: bias_assessment, fairness_certified, transparency_level, audit_organization
7. **Compatibility** (extension): compatibility_policy with version rules

## Rationale

- **Coverage**: 7 pillars collectively cover all aspects of adapter governance (who, what, how, when, performance, ethics, versions)
- **Non-Redundant**: Each pillar addresses distinct concerns; no overlap
- **Enterprise-Grade**: Aligns with enterprise governance frameworks (risk, compliance, audits, ethics)
- **Extensible**: Additional pillars can be added in extensions dict without breaking contract

## Consequences

- **Clarity**: Governance requirements are explicit, not implicit
- **Auditability**: Complete audit trail of governance decisions
- **Compliance**: Can enforce compliance checks against metadata
- **Complexity**: Metadata is large; requires documentation and tooling

## Validation

All 25 invariants including metadata pillar consistency (INV-9, INV-12, etc.) are validated at load time.
