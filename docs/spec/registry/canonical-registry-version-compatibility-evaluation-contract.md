# Canonical Registry Version Compatibility Evaluation Contract (X.6.2)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.2
Date: 2026-04-13
Status: Contract

---

## Purpose

Define deterministic evaluation I/O contract and override/error behavior for registry version compatibility.

---

## Inputs

- required: RegistryVersion
- candidate: RegistryVersion
- deprecation: Optional[RegistryDeprecationMetadata]
- override: Optional[RegistryCompatibilityOverride]

---

## Outputs

CompatibilityEvaluationResult:
- compatible: bool
- rejection_reason: Optional[str]
- warnings: tuple[str, ...]
- override_applied: bool

---

## Evaluation Rules

1. Major mismatch rejects unless override allows major mismatch.
2. Minor mismatch follows candidate compatibility_level unless override permits.
3. Patch mismatch follows candidate compatibility_level unless override permits.
4. Removed stage always rejects.
5. Hard deprecation rejects unless override is present.
6. Soft deprecation emits warning, remains compatible by default.

---

## Canonical Rejection Reasons

- incompatible_major_version
- incompatible_minor_version
- incompatible_patch_version
- deprecation_violation
- removal_violation

---

## Override Contract

Override must include:
- override_id
- approver
- reason

Optional policy knobs:
- allow_major_mismatch
- allow_minor_mismatch
- allow_patch_mismatch

Override use must set override_applied=True in output.

---

## Determinism Requirements

- equal inputs produce equal outputs
- rejection reason is deterministic
- warnings are deterministic
- no non-deterministic side effects

---

## Error Semantics

Invalid input metadata should be represented by typed errors:
- MissingVersionMetadataError
- MalformedVersionMetadataError
- CompatibilityOverrideViolationError
- DeprecationViolationError
- RemovalViolationError

---

## Enforcement Boundaries

This contract defines evaluator behavior but does not implement enforcement in:
- loader/discovery
- runtime registry hub
- governance envelopes
- EffectiveIR/scena lowering

These are implemented in X.6.3-X.6.9.
