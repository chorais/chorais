# ECOS-E:10 — Capability Maturity Model Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-3 (Capability Maturity Model)

## Problem

The platform needs a shared vocabulary for how far a capability claim has
progressed, with promotion rules that prevent vocabulary drift (the
ECOS-E:6/ECOS-E:7 "Implemented + Demonstrated → Operational Evidence"
postures) from becoming folklore. This report fixes the ladder and its gates.

## Maturity ladder (MAT-1)

```
L1 Declared       — the claim exists in capabilities() output
L2 Implemented    — source code exists that realises the claim
L3 Demonstrated   — automated test evidence exercises the behaviour
L4 Verified       — deployment/operational evidence proves the claimed scope
L5 Operational    — sustained operational history under the claimed scope
```

Side states: **Misadvertised** (declaration contradicts behaviour —
terminal regression, see below), **Unsupported** (claim absent),
**Unverifiable** (cannot currently progress; admissible evidence class
does not exist for the claim).

Vocabulary continuity: the ECOS-E opening tranche map already used
"Implemented + Demonstrated" as substrate posture and "Operational
Evidence" as the target state (original E:10 charter title). This ladder
formalises that in-use vocabulary rather than replacing it. [Evidence:
E-S — ECOS-E tranche map and E:10 commission origin text]

## Promotion rules (MAT-2)

- L1 → L2 requires source evidence (E-S) of realising code — not
  declaration-only. The Faiss `index:"faiss-compatible"` claim fails this:
  no faiss import exists; the backend is in-process dicts (E:9 INV-9-6).
  [Evidence: E-S — backend source]
- L2 → L3 requires a passing automated test exercising the capability
  (E-T). Declaration-pinning tests (e.g.
  `tests/unit/test_ecose8a_reference_memory_providers.py:592-603`) do NOT
  promote past L2 on their own — they pin the declaration, not the
  behaviour. [Evidence: E-T — A6 assertions]
- L3 → L4 requires E-D or E-R evidence under the declared condition scope
  (V-Du/V-C classes). Condition scope is mandatory: CED-13 condition-gating
  (Redis ephemeral → durable by configuration) means durability evidence is
  scope-bound. [Evidence: E-C — delta ledger L82]
- L4 → L5 requires sustained E-O operational history. No programme-defined
  duration is imposed here; the gate is that the claim survives in
  operation without misadvertisement findings.
- Derived (Class D) properties do not sit on the ladder. Replay-Survivable
  is computed from inputs; its trust is the minimum trust of its inputs
  (identity carriage, boundary selection, provider durability).

## Regression rules (MAT-3)

- Any misadvertisement finding regresses the claim to Misadvertised
  immediately; it may not be re-promoted until the declaration or the
  behaviour is corrected and the promotion rules are re-run from the
  corrected rung.
- Registry identity changes (hash regeneration — identity-affecting
  capability changes are deliberate migrations per ADR-0114 Determination 7)
  reset evidence decay: claims return to L3 at best pending re-verification
  under the new identity. [Evidence: E-S — regenerate_core_hashes.py flow;
  providers/registry.py:405-427 projection precedent]
- Provider evolution events (add/revise/remove) re-run the audit; silent
  continuation of prior maturity is prohibited (loud failure, ADR-0114
  Determination 3).

## Evidence gates (MAT-4)

| Transition | Minimum evidence |
|---|---|
| L1→L2 | E-S |
| L2→L3 | E-T |
| L3→L4 | E-D (or E-R for reachability claims) under declared conditions |
| L4→L5 | E-O sustained |

Claims without their gate evidence remain at their rung; no time-based
promotion exists. Unevidenced assertions are Claims and never promote.

## Maturity governance (MAT-5)

- The trust audit (Capability Trust Audit) is the instrument that assigns
  rungs; it is re-run per evolution event and per verification pass.
- Maturity is governance metadata, not a provider-declared fact: providers
  may not advertise their maturity (that would be a Class C claim about a
  Class C claim — prohibited as self-attestation).
- The ladder applies to capability claims, not to providers as wholes; a
  provider's posture is the profile of its claims' rungs (this is what the
  original "Implemented + Demonstrated" substrate posture meant).

## Constraint compliance

No ADR change. No implementation. The ladder consumes ADR-0114 classes;
it does not extend the capability vocabulary or the protocol.
