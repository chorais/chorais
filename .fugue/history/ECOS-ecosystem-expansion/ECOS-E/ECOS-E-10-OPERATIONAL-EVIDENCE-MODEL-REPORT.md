# ECOS-E:10 — Operational Evidence Model Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-2 (Operational Evidence Model)

## Problem

The commission requires every recommendation to be supported by at least one
of six evidence classes, with unevidenced assertions explicitly labelled
"Claim". This report defines that evidence model generically so that every
future capability claim, verification promotion and maturity promotion
carries admissible, classified evidence.

## Evidence taxonomy (EVD-1)

The six admissible evidence classes, with what each can prove:

| Class | Proves | Cannot alone prove |
|---|---|---|
| E-S Source Code | What the code does and declares | That it does it under load/deployment |
| E-T Test | Behavioural correctness in harness conditions | Durability, production reachability |
| E-R Runtime | Live behaviour of a running system | Long-horizon survival |
| E-C Configuration | Under what configuration a capability is reachable | That the configuration is exercised |
| E-D Deployment | Survival across restart/deployment boundaries | Operational maturity over time |
| E-O Operational History | Sustained behaviour in operation | — (terminal class) |

Every evidence citation in E:10 reports names its class, e.g.
"[Evidence: E-S — `execution/versioning.py:115` placeholder comment]".

## Evidence quality model (EVD-2)

Two axes: strength (weak → strong) and scope (narrow → wide).

- Strength ordering for durability claims: E-T < E-R < E-D < E-O. A test
  cannot prove durability; it can only prove behaviour at time zero.
  [Claim, supported by E-S: no durability machinery exists in
  `chorais/memory/**` to even express such a test]
- Strength ordering for behavioural claims: E-S < E-T < E-R.
- Scope: an evidence item covers exactly the configuration it was gathered
  under. Redis `persistence:"configurable"` evidence gathered under an
  ephemeral configuration proves nothing about the durable configuration
  (CED-13 condition-gating). [Evidence: E-C — CED-13, delta ledger L82]

## Evidence sufficiency rules (EVD-3)

A claim's class determines its minimum admissible evidence:

- Contract-core (Class A) claims (e.g. `supports_write`): E-S + E-T
  sufficient. Current state: met — the write gate is live
  (`execution/write_pipeline.py:218-225`, sole production consumer of
  `capabilities()`) and exercised by golden tests. [Evidence: E-S + E-T]
- Behavioural (Class B) claims: E-T minimum; E-R for reachability.
- Declarative (Class C) facts (e.g. `persistence:"durable"`,
  `durability_conditions`): E-D minimum, E-O for full trust. Tests are
  inadmissible as primary evidence. This is the model's sharpest rule:
  **no memory provider claim of durability currently meets it.** [Evidence:
  E-S — absence; consistent with E:9 capability matrix]
- Derived (Class D) properties: never claimed; computed from verified
  inputs. Evidence attaches to the inputs.

## Evidence classification (EVD-4)

Every recommendation and finding in ECOS-E:10 deliverables carries an
explicit classification. Where no admissible evidence exists, the
assertion is labelled **[Claim]** and does not gate any maturity
promotion. This satisfies the commission's Required Evidence Standard.

Examples from this tranche:

- "P-6 stubs are placeholder passthroughs" — [Evidence: E-S,
  `execution/versioning.py:113-146`, including the literal comment
  "For now, return scena as-is (placeholder)" at L115].
- "No memory provider is operationally trusted for durability" —
  [Evidence: E-S absence + E:9 capability matrix; E-D/E-O absent].
- "Verification machinery would be cheap to add" — [Claim; no evidence
  gathered; does not gate anything].

## Evidence governance (EVD-5)

- Evidence items are recorded where the claim is made (reports, audits),
  not in a separate registry — no new machinery is authorised.
- Evidence decays: an evolution event (provider or capability change)
  invalidates evidence gathered under the prior identity. The registry-hash
  migration discipline (ADR-0114 Determination 7; `regenerate_core_hashes.py`
  lifting `capabilities_contract` into the registry identity payload)
  is the decay signal. [Evidence: E-S — providers/registry.py:405-427
  projection precedent; E-C — hash regeneration flow]
- Evidence for the AI family's declaration-inertness precedent (CED-19:
  model outside declared `supported_models` accepted end-to-end,
  live-verified in E:6) is admissible as analogous evidence for designing
  memory verification, but is not evidence about memory providers.

## Constraint compliance

No implementation. No new machinery mandated. Evidence model is
consumed by the verification and maturity models and by the trust audit.
