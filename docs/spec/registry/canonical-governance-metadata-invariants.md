# Canonical Governance Metadata Invariants (X.6.5)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.5
Date: 2026-04-13
Status: Contract

---

## Structural Invariants

GM-INV-1: all canonical metadata pillars must be present.

GM-INV-2: lifecycle creation_timestamp <= update_timestamp.

GM-INV-3: risk_class and impact_class must be canonical enum values.

GM-INV-4: trust_boundary must be canonical enum value.

GM-INV-5: schema_version must be semantic version format.

---

## Awareness Invariants

GM-INV-6: metadata must be provenance_aware.

GM-INV-7: metadata must be version_aware.

GM-INV-8: metadata must be security_aware.

GM-INV-9: metadata must be precedence_aware.

---

## Consistency Invariants

GM-INV-10: extensions must not shadow canonical pillar names.

GM-INV-11: metadata must be deterministic under replay.

GM-INV-12: metadata canonical hash must be deterministic.

GM-INV-13: metadata canonical serialization must be deterministic.

---

## Boundary Invariants

GM-INV-14: metadata must be preserved across overlays.

GM-INV-15: metadata must be preserved across loader/discovery boundaries.

GM-INV-16: metadata must be preserved across runtime hub boundaries.

GM-INV-17: metadata must be preserved across EffectiveIR lowering.

GM-INV-18: metadata must be preserved across scena construction.

---

## Governance-Semantic Invariants

GM-INV-19: metadata validity is admissibility precondition.

GM-INV-20: metadata cannot bypass security gate outcomes.

GM-INV-21: metadata cannot bypass precedence outcomes.

GM-INV-22: metadata compatibility fields cannot bypass version compatibility outcomes.

---

## Lifecycle and Migration Invariants

GM-INV-23: metadata must not be mutated after load/admission.

GM-INV-24: legacy metadata paths require explicit migration boundary.

GM-INV-25: migrated metadata must produce canonical deterministic representation.
