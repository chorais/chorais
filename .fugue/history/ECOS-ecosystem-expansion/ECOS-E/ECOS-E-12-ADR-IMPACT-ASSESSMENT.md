# ECOS-E:12 — ADR Impact Assessment

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Assessment Question

Does the E12 implementation (capability projection, condition expression,
continuity/durability descriptors, provider metadata, governance surfaces,
registry projection) require any change to the ratified ADR corpus?

## Per-ADR Assessment

| ADR | Subject | Assessment | Rationale |
|---|---|---|---|
| ADR-0093 | Engine Boundary / Host authority | **No Action** | The projection creates no new authority, layer or registry. `MemoryRegistryProjection` is read-only and derivative; `GovernanceCatalogue` stores a snapshot only. Registry ownership is unchanged (E-T `tests/memory/test_governance_surface.py::TestMemoryRegistryProjection::test_projection_over_registry_is_read_only_and_derivative`). |
| ADR-0107 | Memory Layer Separation | **No Action** | No layer boundaries are altered; the projection observes providers only. |
| ADR-0108 | Execution Memory Contract | **No Action** | No execution-memory surface touched; record facts are produced by the boundary, not by execution. |
| ADR-0109 | Provider Memory Contract | **No Action** | No provider protocol change. `project_capabilities()` reads `capabilities()` only; providers remain context-free. |
| ADR-0110 | Memory Boundary | **No Action** | Boundary untouched; `build_governance_metadata()` consumes `MemoryBoundary.governance_facts()` read-only (E-S `chorais/memory/governance_surface.py:968-982`). |
| ADR-0111 | Identity Carriage | **No Action** | Identity facts are surfaced (via record facts) without altering carriage semantics. |
| ADR-0112 | Memory Space Topology | **No Action** | Topology not addressed by E12 scope. |
| ADR-0113 | Lifecycle, Persistence & Recovery | **No Action** | Lifecycle facts surfaced only; no lifecycle semantics implemented or changed. |
| ADR-0114 | Capability Model | **No Action** | The implementation *realises* ADR-0114: capabilities() as single source of truth (Det 2), four-class taxonomy (Det 1), derived properties never provider-advertised (Det 6), source-versioned capabilities (Det 7), loud failure (Det 3). No vocabulary extension, no negotiation change, no versioning change. |

## Determination

**No ADR amendment, clarification, extension or successor ADR is required.**

Rationale:

1. Every E12 output is a *projection or descriptor* — a derivative
   structured view over existing normative surfaces. Nothing in the E12
   implementation redefines memory semantics (C-1), makes providers
   execution-aware (C-2), or expands any protocol.
2. The commission's explicit non-scope prohibits ADR changes without
   separate authority direction; no such need arose.
3. Condition expression was realised without condition adjudication, so no
   governance-authority question is raised against ADR-0093.
4. Where ADR-0114 needed enforcement visibility (derived-property
   misadvertisement, unclassified vocabulary), E12 supplied *diagnostics*,
   not rule changes — consistent with the loud-failure rule already
   ratified in ADR-0114 Determination 3.

## Guidance Recorded for Future GOV

Future governance programmes evaluating capability trust, maturity or
compliance operate *on top of* ADR-0114 as ratified. If a future GOV
programme requires evaluation machinery that exceeds the current
capability model's expression power, that would be raised as a new
authority question — no such requirement is identified by E12.
