# Canonical Shim Boundary and Migration Invariants (X.6.6)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.6
Date: 2026-04-13
Status: Contract

---

## Boundary Invariants

SB-INV-1: shim boundary rules must define prohibited behavior.

SB-INV-2: shim behavior must not bypass governance.

SB-INV-3: shim behavior must not bypass precedence.

SB-INV-4: shim behavior must not bypass security.

SB-INV-5: shim behavior must not bypass provenance.

SB-INV-6: shim behavior must not bypass version compatibility.

---

## Lifecycle Invariants

SB-INV-7: shim lifecycle stage must be canonical enum value.

SB-INV-8: removal stage requires all removal criteria to be met.

SB-INV-9: shim must remain backward compatible before removal stage.

SB-INV-10: shim behavior must remain deterministic under replay.

---

## Migration and Removal Invariants

SB-INV-11: migration plan must define replacement mappings.

SB-INV-12: migration plan must define removal phases.

SB-INV-13: each replacement mapping must include migration and validation steps.

SB-INV-14: removal plan must include rollback strategy.

SB-INV-15: removal plan must include governance checkpoints.

---

## Governance Invariants

SB-INV-16: shim removal requires governance envelope compatibility.

SB-INV-17: shim removal requires admissibility compatibility.

SB-INV-18: shim removal requires provenance compatibility.

SB-INV-19: shim removal requires version compatibility.

SB-INV-20: shim removal requires security compatibility.

SB-INV-21: shim removal requires precedence compatibility.

---

## Timeline Invariants

SB-INV-22: removal timeline must define X.7 partial removal.

SB-INV-23: removal timeline must define X.8 full removal.

SB-INV-24: removal timeline must define X.9 governance tooling validation.

SB-INV-25: timeline and criteria must remain consistent with removal phase sequencing.
