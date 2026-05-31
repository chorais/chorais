# Canonical Loader/Discovery Security Gate Invariants (X.6.3)

Category: [Specifications](../README.md)
Related: [Governance](../../governance/README.md) | [ADRs](../../adr/README.md)

Version: X.6.3
Date: 2026-04-13
Status: Contract

---

## Structural Invariants

S-INV-1: security metadata schema fields are present and type-valid.

S-INV-2: verification_chain stage values belong to canonical stage enum.

S-INV-3: verification_context is present for all completed gate evaluations.

S-INV-4: verification_timestamp is set when verification_chain is non-empty.

---

## Pipeline Invariants

S-INV-5: gate stage order is fixed and deterministic.

S-INV-6: reject-at-first-failure fail-closed policy applies.

S-INV-7: all accepted entries must pass signature+tamper+provenance+trust+version+governance+precedence+shim stages.

S-INV-8: accepted entries carry complete verification_chain evidence.

---

## Security State Invariants

S-INV-9: signature_status=invalid is rejecting state.

S-INV-10: tamper_status=detected is rejecting state.

S-INV-11: trust_level=untrusted is rejecting unless explicit policy override allows.

S-INV-12: unsigned legacy entries require explicit migration marker and policy allowance.

---

## Boundary Invariants

S-INV-13: security metadata survives loader/discovery boundary.

S-INV-14: security metadata survives overlay merge paths.

S-INV-15: security metadata survives EffectiveIR lowering hand-off.

S-INV-16: security metadata is immutable post-verification.

---

## Governance Invariants

S-INV-17: rejection reasons use canonical vocabulary.

S-INV-18: precedence override cannot bypass prior security rejection.

S-INV-19: shim boundaries cannot bypass prior security rejection.

S-INV-20: gate result is admissibility precondition.

---

## Replay Invariants

S-INV-21: security gate result is deterministic under replay.

S-INV-22: security metadata canonical hash is deterministic.

S-INV-23: verification_chain is replay-equivalent for equal inputs.

S-INV-24: warning emission is deterministic for equal inputs.

S-INV-25: migration boundary outcomes are deterministic for equal inputs.
