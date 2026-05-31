# Canonical Precedence and Overlay Invariants (X.6.4)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.4
Date: 2026-04-13
Status: Contract

---

## Structural Invariants

PO-INV-1: precedence layer order matches canonical hierarchy.

PO-INV-2: precedence contract is marked deterministic.

PO-INV-3: precedence output is immutable after resolution.

PO-INV-4: schema_version is semantic version formatted.

---

## Overlay Invariants

PO-INV-5: overlay target ids are explicit and non-empty.

PO-INV-6: overlay conflicts are explicit for duplicate target ids.

PO-INV-7: overlays preserve provenance context.

PO-INV-8: overlays preserve security context.

PO-INV-9: overlays preserve version context.

PO-INV-10: overlays preserve governance context.

---

## Override Invariants

PO-INV-11: explicit overrides require approver.

PO-INV-12: override must be security validated.

PO-INV-13: override must be compatibility validated.

PO-INV-14: override must be provenance attributed.

PO-INV-15: override must be governance validated.

---

## Governance and Security Invariants

PO-INV-16: precedence cannot elevate candidates failing security gate.

PO-INV-17: precedence cannot bypass governance rejection.

PO-INV-18: precedence is provenance-aware.

PO-INV-19: precedence is version-aware.

PO-INV-20: precedence is security-aware.

---

## Replay and Boundary Invariants

PO-INV-21: precedence outcomes are deterministic under replay.

PO-INV-22: overlay/override canonical hashes are deterministic.

PO-INV-23: precedence semantics survive loader/discovery boundaries.

PO-INV-24: precedence semantics survive EffectiveIR lowering boundaries.

PO-INV-25: legacy precedence migration boundaries are explicit and auditable.
