# Canonical Precedence and Overlay Interfaces (X.6.4)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.4
Date: 2026-04-13
Status: Contract

---

## Purpose

Define interface contracts for deterministic precedence and overlay semantics.

---

## Interface Set

PrecedenceEvaluator
- evaluate_precedence(rule, candidates) -> (accepted, reason, winner)

OverlayApplicator
- apply_overlay(base, overlay) -> (accepted, reason, merged)

OverrideValidator
- validate_override(override) -> (accepted, reason)

ConflictDetector
- detect_conflict(overlays, overrides) -> (conflict, reason)

GovernanceAwarePrecedenceEvaluator
- evaluate_with_governance(rule, candidate) -> (accepted, reason)

ProvenanceAwarePrecedenceEvaluator
- evaluate_with_provenance(rule, candidate) -> (accepted, reason)

VersionAwarePrecedenceEvaluator
- evaluate_with_version(rule, candidate) -> (accepted, reason)

SecurityAwarePrecedenceEvaluator
- evaluate_with_security(rule, candidate) -> (accepted, reason)

---

## Contract Notes

- X.6.4 defines interfaces and contracts only.
- Enforcement logic is implemented in X.6.5-X.6.9.
- Interface outcomes must remain deterministic and replay-compatible.

---

## Error Families

- precedence_conflict
- overlay_conflict
- override_conflict
- governance_override_violation
- provenance_override_violation
- security_override_violation
- compatibility_override_violation
