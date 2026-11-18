# ECOS-E:10 — Provider Evolution Model Report

Work Unit: ECOS-E:10
Status: Executed — awaiting authority disposition

Origin: E10-4 (Provider Evolution Model)

## Problem

Providers change: backends gain capabilities, declarations are revised,
backends are removed or replaced. ADR-0114 Determination 7 fixes capability
versioning (source-versioned, additive, tolerant readers, loud failure).
This report defines the provider-side evolution process that operates
within those rules.

## Claim addition (EVO-1)

A provider adds a capability claim by extending its `capabilities()`
return — the single source of truth (ADR-0114 Determination 2). Rules:

- Additions must use the controlled vocabulary; new vocabulary names enter
  only through the extensible-registration precedent, not ad-hoc string
  adoption. [Evidence: E-S — `register_extensible_capability` ADR-0102
  matching-engine pattern; E:9 Capability Versioning Report §4]
- A new claim enters the ladder at L1 (Declared) with zero inherited trust.
- The registry projection updates only as a derivative view; projection
  changes never mint capability meaning. [Evidence: E-S —
  providers/registry.py:405-427 projection precedent]

## Claim revision (EVO-1, continued)

Revising a claim's value (e.g. Redis `supports_json_crud` false → true):

- Value changes that widen behaviour are additive evolution: allowed with
  `capabilities_version` stability respected (consumers branching on
  version continue to work; tolerant readers ignore new keys).
- Value changes that narrow or redefine an existing key's meaning are
  identity-affecting: they require a deliberate migration — registry hash
  regeneration (`regenerate_core_hashes.py` lifts `capabilities_contract`
  into the registry identity payload) plus authority visibility, because
  identity-affecting capability changes are deliberate migrations per
  ADR-0114 Determination 7. [Evidence: E-S — hash regeneration flow]
- Every revision re-runs the trust audit for the affected claims; prior
  evidence is decayed (Evidence Model EVD-5).

## Claim removal (EVO-1, continued)

- Removal is **prohibited** absent supersession-level authority review
  (ADR-0114 Determination 7). A provider that loses a capability
  (e.g. a Redis deployment mode dropping TTL) records the loss as a
  misadvertisement risk and loud failure at consumption — never a silent
  key drop.
- [Claim] A removal pathway, if authority ever wants one, would be a
  supersession ADR action; this report does not authorise or design it.

## Provider-level evolution (EVO-3)

Four evolution events and their governance:

| Event | Governance |
|---|---|
| New backend admitted | Admission-time misadvertisement diagnostics (ADR-0114 Det. 2); audit run at L1 baseline; `configuration_requirements` seam consumed for condition facts [Evidence: E-S — configuration_requirements seam live in admission; ecose8a tests L398-446] |
| Existing backend revised | Deliberate migration if identity-affecting; audit re-run; evidence decay |
| Backend removed | Registry identity migration; downstream loud failure; no silent absence |
| Substrate swapped beneath a backend (e.g. SQLite file → different engine) | Substrate Migration Model governs; durability evidence fully invalidated (E-D scope) |

## Authority-review triggers

Authority review is required when an evolution event would:

1. Remove or redefine an existing capability key (supersession-level).
2. Change an identity-affecting declaration (hash migration).
3. Introduce a capability whose meaning crosses the semantics/mechanics
   line (PF-MEM-003) — e.g. a provider advertising lifecycle semantics
   rather than mechanics.
4. Affect a derived property's inputs (Replay-Survivable chain).

Implementation convenience alone is never a trigger justification
(commission constraint; repeated in the ADR Impact Assessment).

## Relationship to prior findings

CED-19 (AI family: declaration inertness live-demonstrated — model outside
declared `supported_models` accepted end-to-end) is the standing warning
this model exists to prevent in the memory family: declarations must be
verified against behaviour, not trusted. [Evidence: E-T/E-R — E:6 harness
`test_selection_does_not_match_capabilities_or_models`]

## Constraint compliance

No protocol change; no capability-model change; evolution rules operate
strictly inside ADR-0114 Determination 7 and the registry-hash discipline.
