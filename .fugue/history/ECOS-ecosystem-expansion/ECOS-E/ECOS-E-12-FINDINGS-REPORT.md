# ECOS-E:12 — Findings Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Executive Summary

ECOS-E:12 implemented the capability and governance **surfaces** required
to make memory providers governable, without implementing governance:

- Capability projection against the ADR-0114 four-class taxonomy, from
  `capabilities()` as the single source of truth.
- Expression-only capability conditions (no adjudication).
- Structured continuity and durability descriptors.
- Full provider metadata (identity, kind, version, capabilities,
  conditions, configuration requirements, provenance).
- Governance-facing metadata — facts, not verdicts — including boundary
  record facts.
- Inspection / discovery / catalogue APIs and a read-only, derivative
  registry projection (ADR-0093 compliant).
- The E12-7 Future GOV handoff package.

The Memory subsystem is now **governable in surface terms**: providers can
expose sufficient structured metadata for future Host-owned governance
systems to evaluate them, without embedding governance logic into provider
implementations.

## Implementation Evidence

- E-S `chorais/memory/governance_surface.py` — the E12 module
  (descriptors, projections, catalogue, registry projection).
- E-T `tests/memory/test_governance_surface.py` — **24 tests, all passing**.
- E-T `tests/memory/` full suite — **47 passed** (23 E:11 + 24 E:12; no
  E:11 regression).
- E-T `tests/unit -k memory` — **699 passed** (matches pre-E12 baseline).

## Findings

**INV-E12-1** — Unclassified capability keys exist in honest providers and
are now visibly projected. `FilePersistentMemoryProvider`'s
`continuity_evidence` key falls outside the controlled vocabulary and is
surfaced as `unclassified` with diagnostic `E12-CP-002` rather than dropped.
This is correct behaviour (loud visibility, INV-9-5 discipline) and
indicates the controlled vocabulary may need authority review in future
capability-governance work. Severity: observation.

**INV-E12-2** — Derived-property misadvertisement is now structurally
detectable. A provider declaring `replay_survivable` /
`supports_replay_survivable` or a `replay-survivable` continuity class
produces loud violation diagnostics (`E12-CP-001` / `E12-CT-002`). No
recognised provider currently misadvertises this way; the detection
machinery now exists. Severity: observation (defence-in-depth confirmed).

**INV-E12-3** — Registry-projected adapters split into two classes:
capability-exposing adapters (full projection from `capabilities()`) and
opaque adapters (registry-metadata-only descriptors, stamped
`registry metadata projection`). Both are derivative. This makes the
derivative/authoritative distinction structurally visible. Severity:
observation.

**INV-E12-4** — Governance metadata is provably verdict-free. The
facts-not-verdicts guard (no `verified` / `trusted` / `maturity` /
`compliant` vocabulary) holds over provider, condition, continuity and
boundary record facts, continuing the E:11 discipline. Severity:
confirmation.

**INV-E12-5** — No provider can currently produce deployment or
operational evidence classes (E-D / E-O) through the Memory surface. The
GOV handoff package records this as a sequencing constraint on future
certification work. Severity: observation (routed to Future GOV).

**INV-E12-6** — No E:9/E:10 finding was resolved by E12 (correctly).
INV-9-5..INV-9-12 and the E:10 trust-audit baseline remain open
implementation/governance inputs; E12 added the surfaces through which
they can now be evaluated, and did not alter their dispositions. Severity:
confirmation (scope discipline).

## Scope Discipline

Confirmed by test and inspection:

- No governance engine, trust/verification/maturity assignment, compliance,
  certification or admission logic exists in `governance_surface.py`.
- No condition adjudication exists (expression-only conditions).
- No protocol change, provider-protocol expansion, or ADR change.
- Registry ownership unchanged; projection is read-only and derivative.
- Providers remain context-free throughout.

## Acceptance Matrix

### Capability Projection
- CP-1 Capability projection implemented — ✓ (`project_capabilities`)
- CP-2 Capability metadata structured — ✓ (`CapabilityDescriptor`, `CapabilityProjection`)
- CP-3 Capability version metadata exposed — ✓ (source-versioned `version` field)
- CP-4 Projection tests pass — ✓ (6/6)
- CP-5 Projection documented — ✓ (Capability Projection Report)

### Capability Conditions
- CC-1 Condition model implemented — ✓ (`CapabilityCondition`, `CapabilityConditionKind`)
- CC-2 Condition metadata exposed — ✓ (descriptor conditions + provider conditions)
- CC-3 Durability conditions supported — ✓ (`DurabilityDescriptor` + DURABILITY conditions)
- CC-4 Condition tests pass — ✓ (4/4)
- CC-5 Condition documentation produced — ✓ (Capability Conditions Report)

### Continuity
- CT-1 Continuity descriptors implemented — ✓ (`ContinuityDescriptor`)
- CT-2 Durability descriptors implemented — ✓ (`DurabilityDescriptor`)
- CT-3 Replay-related continuity represented — ✓ (`replay_related` input flag; derived property never declared)
- CT-4 Continuity tests pass — ✓ (4/4)
- CT-5 Continuity documentation produced — ✓ (Continuity Descriptor Report)

### Provider Metadata
- PM-1 Provider descriptors implemented — ✓ (`ProviderDescriptor`)
- PM-2 Provider metadata surfaced — ✓ (`describe_provider` + governance facts)
- PM-3 Provider provenance supported — ✓ (`ProviderProvenance`)
- PM-4 Metadata tests pass — ✓ (6/6)
- PM-5 Provider report produced — ✓ (Provider Metadata Report)

### Governance Surfaces
- GS-1 Governance metadata implemented — ✓ (`GovernanceMetadata`)
- GS-2 Governance metadata exposed — ✓ (`build_governance_metadata`, `GovernanceSurface`)
- GS-3 Inspection surfaces implemented — ✓ (`GovernanceSurface.inspect`, `GovernanceCatalogue`)
- GS-4 Inspection tests pass — ✓ (5/5)
- GS-5 Governance surface report produced — ✓ (Governance Surface Report)

### GOV Integration
- GI-1 Future GOV inputs identified — ✓ (handoff package §1, §5, §6)
- GI-2 Schema requirements identified — ✓ (§2)
- GI-3 Evidence requirements identified — ✓ (§3)
- GI-4 Audit requirements identified — ✓ (§4)
- GI-5 Formal GOV handoff package produced — ✓ (Future GOV Integration Report)

**Total: 35 / 35 acceptance requirements satisfied.**

## Expected Outcome Matrix — Achieved

| Area | Before E:12 | After E:12 (achieved) |
|---|---|---|
| Capabilities | Declared | Inspectable |
| Conditions | Partial | Inspectable |
| Continuity Metadata | Minimal | Structured |
| Provider Metadata | Minimal | Structured |
| Governance Metadata | Minimal | Structured |
| Future GOV Inputs | Undefined | Defined |

## Closure Question

> What information must provider families expose to allow future
> Host-owned governance systems to evaluate them without embedding
> governance logic into provider implementations?

Answer: the structured descriptor/projection surfaces implemented by
`chorais/memory/governance_surface.py` — capability, condition, continuity,
durability, provider and governance metadata, projected read-only from
`capabilities()` and the boundary, and exposed through deterministic
inspection and catalogue APIs.
