# ECOS-F Tranche A — Open Summary

> Informational and non-authoritative (FM-M1). The authoritative records of
> this tranche remain the session log, DECOR, ADRs, and authority records.

## Purpose

Prove the foundational record path of Lattice: establish the first
production-quality, single-node implementation of the ratified ECOS-F Part 2
architecture — from repository bootstrap through canonical contract
generation (ADR-0140) to a filesystem-persisted, contract-validated,
integration-tested Assertion persistence path.

## Success Criteria

- All eight work packages (WP-01…WP-08) closed with records and passing tests.
- An Assertion created through the WP-06 path conforms to the ADR-0140
  canonical schema, validates under WP-07, persists through the WP-05
  provider, and survives process restart.
- ACA-12 conditions CC-1…CC-5 all addressed (Conditions 1..7 adopted;
  F-4/F-F progressed; G-3 executed or explicitly routed; D2-5 resolved or
  routed; alignment items recorded).
- No excluded surface exists in the repository beyond mechanical
  contract-generation artefacts.
- The tranche record set complete in the ECOS-F history root.

## In Scope

Repository structure and Go module bootstrap; contract strategy and
ADR-0140 contract generation; filesystem persistence provider; the
end-to-end Assertion persistence path; contract validation and integration
tests; Tranche A governance records. Bound technologies (TA-R1): Go,
filesystem persistence provider, single static binary, contract-first
testing, trunk-based serial work packages.

## Out of Scope

Until the assertion persistence path is proven (standing pauses, TA-R3):
Discovery, Understanding, Governance Runtime, Collections, Relationships,
Federation, Mesh, Placement, Recovery, Background Processing. Additionally:
Chorais/Chord integration surfaces; storage engines beyond the filesystem
provider; containerisation/orchestration; any network service surface beyond
local record operations.

## Expected Deliverables

- A structured Lattice repository (WP-01) and Go module (WP-03).
- Canonical contract artefacts generated from ADR-0140 (WP-04), feeding the
  F-4/F-F contract register (CC-2) and the G-3 crosswalk (CC-3).
- A filesystem persistence provider implementing the PSU-002 posture (WP-05).
- The proven end-to-end Assertion persistence path (WP-06).
- Contract validation and doctrine-invariant tests (WP-07).
- Integration test execution on a real filesystem store (WP-08).

## Potential Follow-On Work

Successor ECOS-F implementation tranches building on the proven record
foundation (the excluded surfaces — relationships, understanding,
collections, discovery — are the natural successors, each requiring its own
authorisation). On the ECOS programme side: ECOS-G/H expansion positions and
the ECOS-I dependency remain unaffected by this tranche. Where no successor
charter exists yet, successor areas beyond these are Unknown.

## Executive Summary

ECOS-F Tranche A opens the implementation delivery phase of the ECOS-F
programme: under authority act TA-01 (exercising ACA-07 D-9/D-10), the
programme transitions from completed architecture to implementation. The
tranche builds Lattice — an independent knowledge fabric system, deliberately
separate from Chorais and Chord — as a Go codebase whose first milestone is a
complete, tested path from a canonical contract to a persisted, retrievable,
validated Assertion record. Ten capability areas are deliberately excluded as
standing pauses so the record foundation is proven before anything is built
on top of it.
