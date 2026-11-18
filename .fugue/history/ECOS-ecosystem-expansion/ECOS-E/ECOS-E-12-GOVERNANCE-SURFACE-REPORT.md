# ECOS-E:12 — Governance Surface Report

**Work Unit:** ECOS-E:12
**Date:** 2026-11-06
**Status:** Executed — awaiting authority disposition

## Scope

E12-5 Governance Surface Realisation. Governance-facing metadata surfaces
for memory providers, capability projections and boundary records —
consumable by future governance systems, implementing no governance.

## Implementation

Module: `chorais/memory/governance_surface.py`

- `GovernanceMetadata` — the governance-facing facts object:
  `subject_provider_id`, `capability_facts`, `condition_facts`,
  `continuity_facts`, `record_facts`, `produced_at`, and the standing note
  that this surface performs no adjudication (E-S
  `chorais/memory/governance_surface.py:877`).
- `build_governance_metadata()` — the builder; combines descriptor facts
  and, when a `MemoryBoundary` plus canonical records are supplied, boundary
  record facts via `MemoryBoundary.governance_facts()` (E-S `:947`;
  E-S `chorais/memory/boundary.py:1178`).
- `GovernanceSurface` — the inspection API over one descriptor plus
  optional metadata; `inspect()` produces a deterministic machine-readable
  view (E-S `:1003`, `inspect` at `:1013`).

## Determinations

1. **Facts, not verdicts.** `GovernanceMetadata` output is guarded by test:
   the serialised metadata contains none of the vocabulary `verified`,
   `trusted`, `maturity`, `compliant` (E-T
   `tests/memory/test_governance_surface.py::
   TestGovernanceMetadata::test_governance_metadata_is_facts_not_verdicts`).
   This continues the ECOS-E:11 governance-surface discipline and the
   ECOS-E:10 determination that ECOS-E does not own governance decisions.

2. **Boundary record facts integrated.** When boundary and records are
   supplied, `record_facts` carries identity, lifecycle, replay-input and
   persistence observations produced by the boundary itself — replay,
   persistence and boundary records are surfaced without the surface
   interpreting them (E-T
   `...::test_governance_metadata_is_facts_not_verdicts` asserts
   `record_facts["record_count"] == 1` over a promote→persist→recover flow).

3. **Requiring records without a boundary fails loudly.** `records=`
   without `boundary=` raises `GovernanceSurfaceError` — record facts can
   only be produced by the boundary (E-T
   `...::test_record_facts_require_boundary`; E-S `:968-971`).

4. **Inspection is deterministic.** Repeated `inspect()` calls produce
   identical output with stable key order (E-T
   `...::TestProviderMetadataPersistence::test_descriptor_inspection_view_is_deterministic`).

5. **Metadata is serialisable and recoverable.** `GovernanceMetadata`
   round-trips through `to_dict()` / `from_dict()` with equality (E-T
   `...::test_governance_metadata_round_trip`).

## Evidence

- E-S `chorais/memory/governance_surface.py:877-1055` (metadata + surface).
- E-T `tests/memory/test_governance_surface.py` — 3 governance metadata tests + 2 inspection tests, all passing.
- E-R `MemoryBoundary.governance_facts()` exercised through a live
  promote→persist→recover flow in the test suite.

## Acceptance Mapping

- GS-1 Governance metadata implemented — `GovernanceMetadata`.
- GS-2 Governance metadata exposed — `build_governance_metadata()` + `GovernanceSurface`.
- GS-3 Inspection surfaces implemented — `GovernanceSurface.inspect()`, `GovernanceCatalogue`.
- GS-4 Inspection tests pass — 5/5.
- GS-5 Governance surface report produced — this report.
