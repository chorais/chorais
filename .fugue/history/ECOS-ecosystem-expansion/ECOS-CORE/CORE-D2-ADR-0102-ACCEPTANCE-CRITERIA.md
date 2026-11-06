# CORE-D2 — ADR-0102 Capability & Trait Architecture: Acceptance Criteria Record (CORE-R5)

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:3:capability-trait-architecture` (Stratum 2)
ADR: ADR-0102 — Capability & Trait Architecture (ratified 2026-10-27, AD-ADR-0102-RATIFICATION-01)
Date: 2026-11-04
Ruling basis: CORE-R5 — per-ADR acceptance criteria defined independently of implementation, from the CORE-D1 digest §5 testable-behaviour list

## Purpose

Define what success looks like for the ADR-0102 capability and trait architecture, how it is measured, and how it is demonstrated — before implementation code is written. Each criterion traces to a digest §5 behaviour and an ADR-0102 section. Per CORE-R5/CORE-R2, IMPLEMENTED status requires these criteria met with evidence; VALIDATED additionally requires unit+integration+golden+dark coverage (CORE-R3).

## Acceptance criteria

| ID | Criterion (what success looks like) | Source | How measured | How demonstrated |
|---|---|---|---|---|
| AC-0102-1 | A capability declaration referencing a specific implementation (e.g. a capability named `qdrant`) is invalid; capabilities express functional outcomes only, never implementation names | §5.1, §7.1, NR-1 | Unit + dark tests: implementation-named capability declaration rejected loudly | Unit + dark test suites (NR-1) |
| AC-0102-2 | A trait never changes capability identity; a trait alone cannot satisfy a capability requirement | §5.2, §9, NR-2 | Unit tests: trait attach leaves capability identity verbatim; requirement check fails on trait-only candidate | Unit test suite (NR-2) |
| AC-0102-3 | Every capability declaration is attributable to an identifiable source (Plugin/Distribution chain per ADR-0101); unattributed declarations are rejected | §7.3, §13, NR-4 | Unit + dark tests: declaration without source attribution fails admissibility | Unit + dark test suites (NR-4 provenance) |
| AC-0102-4 | A manifest with capability declaration fields hydrates capabilities onto the resulting Registry Objects; the declaration chain Plugin→Manifest→Declaration→Hydration→Registry Object metadata is traceable end-to-end | §7.3, §8, §13, §13.1–13.2 | Unit tests: hydrate a manifest carrying declarations; assert capabilities present in Registry Object metadata and traceable to plugin origin | Unit test suite (declaration surface + hydration) |
| AC-0102-5 | Hydration preserves capability identity verbatim; no capability appears in Registry Object metadata that was not declared at manifest level (no implicit capabilities) | §13.1–13.2, NR-7 | Unit + dark tests: metadata capability set equals declared set; implicit capability injection attempt fails or is absent | Unit + dark test suites (NR-7) |
| AC-0102-6 | Capability names outside the core+extensible controlled vocabulary are rejected; capability names are never free-form strings | §7.2 | Unit + dark tests: free-form name rejected; core-vocabulary name and registered extensible name accepted | Unit + dark test suites (controlled vocabulary) |
| AC-0102-7 | Given a capability requirement, matching returns candidate possibilities only; matching never mutates selection/resolution/admission state and never executes anything (no selection, resolution, admission, ordering, or scheduling in matching output) | §11.1–11.3, NR-6, BC-2 | Unit tests: matching output structure contains no selection/decision fields; structural check: no state mutation or execution calls in matching module | Unit test suite (NR-6 boundary) + structural check |
| AC-0102-8 | A dependency expressed as a capability is satisfied by any one of multiple providers of that capability; substituting an implementation does not change dependent artefacts | §10.1–10.3, NR-5 | Unit tests: two providers of the same capability each satisfy the requirement independently | Unit test suite (NR-5) |
| AC-0102-9 | With a trait filter applied, candidates are narrowed by property tests only; no scores or ranking are produced; candidates outside the trait filter are removed; remaining order is unchanged | §9.1, §11.4 | Unit tests: filtering preserves input order, removes non-conforming candidates, emits no scores | Unit test suite (trait filtering) |
| AC-0102-10 | Pipeline separation: `Requirement→Matching→Candidate Production` terminates before `Selection→Resolution→Admission→Execution`; no selection logic leaks into matching | §11.3 | Structural verification + unit test asserting matching terminates at candidate possibilities | Implementation record + structural check |
| AC-0102-11 | Capability matching does not consult or modify ADR-0006 compatibility semantics; capability identity is version-free — no capability version model is created | §14, NR-8, OQ-8 | Structural check: no compatibility calls in capability modules; unit test: capability names carry no version component in identity semantics | Implementation record + structural check |
| AC-0102-12 | Matching a capability does not mint or resolve any identity; capability is not plugin identity; no Trait→Identity resolution path exists | §14A, §7.1, RA-5/RA-6/RA-7 | Structural check + unit tests: no identity creation in matching/hydration paths; capability distinct from plugin identity | Implementation record + structural check |
| AC-0102-13 | Implementation touching capability enforcement produces the recorded §13.3 inventory with per-surface dispositions, including the five named estate surfaces and the explicit ADR-0068 disposition recorded before any new capability register/catalogue | §13.3 Consumption Principle | Process-level: inventory + disposition records exist in the ECOS-CORE history dir before/with implementation | `CORE-D2-ADR-0068-DISPOSITION.md` + §13.3 surface-disposition record |
| AC-0102-14 | Resource evaluation does not enter capability evaluation (BC-1); no query/chord syntax ships under this ADR's surfaces (BC-4); no trust scoring appears in matching output (BC-3) | §14A, §16, §17A | Structural checks: no resource/trust machinery in capability modules; no query-language surface | Implementation record + structural check |

## Validation matrix row (CORE-R3)

| ADR | Unit | Integration | Golden | Dark | Acceptance |
|---|---|---|---|---|---|
| ADR-0102 | Required (AC-0102-1…9, 11…12) | Required (hydration into live registration flows; matching against registry objects, Stratum 3 wiring) | Required (capability vocabulary + matching determinism, CORE-D6) | Required (AC-0102-1 implementation-named capability, AC-0102-3 unattributed declaration, AC-0102-5 implicit capability, AC-0102-6 free-form name) | This record |

Status at authoring: IMPLEMENTING. Progression per CORE-R2 is evidence-gated only.