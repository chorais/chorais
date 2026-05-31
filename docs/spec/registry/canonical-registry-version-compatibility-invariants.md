# Canonical Registry Version Compatibility Invariants (X.6.2)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.2
Date: 2026-04-13
Status: Contract

---

## Structural Invariants

V-INV-1: major, minor, patch are non-negative integers.

V-INV-2: schema_version is semantic version formatted.

V-INV-3: compatibility_level is a recognized enum value.

V-INV-4: deprecation_stage is a recognized enum value.

---

## Compatibility Invariants

V-INV-5: major mismatch is incompatible absent explicit override.

V-INV-6: minor mismatch outcome is deterministic under policy and override input.

V-INV-7: patch mismatch outcome is deterministic under policy and override input.

V-INV-8: evaluation output is stable for identical input payloads.

V-INV-9: rejection reasons are canonical and enumerable.

---

## Deprecation Invariants

V-INV-10: stage progression is monotonic (active -> soft -> hard -> removed).

V-INV-11: removed stage is terminal rejection.

V-INV-12: hard deprecation requires explicit override for acceptance.

V-INV-13: soft deprecation emits warning semantics.

---

## Boundary Invariants

V-INV-14: compatibility metadata survives loader/discovery boundaries.

V-INV-15: compatibility metadata survives overlay merges.

V-INV-16: compatibility metadata survives EffectiveIR lowering.

V-INV-17: compatibility decisions remain replay-deterministic.

---

## Governance Invariants

V-INV-18: override requires approver identity and reason.

V-INV-19: override usage is explicitly reflected in evaluation output.

V-INV-20: compatibility rejection remains visible to admissibility/governance checks.

V-INV-21: compatibility checks do not bypass security/provenance constraints.

---

## Migration Invariants

V-INV-22: version-less entries must pass through explicit migration boundary.

V-INV-23: migration output must produce canonical version payload.

V-INV-24: migration semantics must be deterministic.

V-INV-25: migrated entries remain forward-compatible with extension surfaces.
