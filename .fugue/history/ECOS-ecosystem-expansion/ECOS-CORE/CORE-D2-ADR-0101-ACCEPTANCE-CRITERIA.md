# CORE-D2 — ADR-0101 Plugin Substrate: Acceptance Criteria Record (CORE-R5)

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:2:plugin-substrate` (Stratum 1)
ADR: ADR-0101 — Plugin Distribution, Manifest & Identity (ratified 2026-10-27)
Date: 2026-11-04
Ruling basis: CORE-R5 — per-ADR acceptance criteria defined independently of implementation, from the CORE-D1 digest §5 testable-behaviour list

## Purpose

Define what success looks like for the ADR-0101 plugin substrate, how it is measured, and how it is demonstrated — before implementation code is written. Each criterion traces to a digest §5 behaviour and an ADR-0101 section.

## Acceptance criteria

| ID | Criterion (what success looks like) | Source | How measured | How demonstrated |
|---|---|---|---|---|
| AC-0101-1 | A Plugin Identity serialises as `name@version`; the namespace-qualified composed form renders as `namespace.name@version` shaped addressing; two identities differing only in version are unequal | §6.2, §6.3, §7.1 | Unit tests on serialisation, composed addressing, version-sensitive equality | Unit test suite (identity format) |
| AC-0101-2 | A realised Plugin Identity cannot be modified after admission — mutation attempts are rejected/invalid | §6.4 | Unit test attempting attribute mutation on an admitted identity | Unit test suite (immutability) |
| AC-0101-3 | Removing a Plugin's registration leaves the Plugin Identity intact — identity outlives registrations | §6.5 | Unit test: admit, remove registration, assert identity still resolvable/recorded | Unit test suite (persistence) |
| AC-0101-4 | A `name` or `name@latest` reference never reaches execution unresolved — it must resolve to a concrete `name@version` first, or fail loudly | §6.6 | Unit + dark tests: shorthand resolves via lookup; unresolvable shorthand fails loudly (no silent default) | Unit + dark test suites (shorthand) |
| AC-0101-5 | A Registry Object admitted via a Plugin carries the Plugin's version and no independent deployment version; its composed address follows §7.1; stdlib/workspace versioning is unaffected | §6.7, §7, §7.1 | Unit tests on version inheritance and composed address; regression check that non-plugin namespace families are untouched | Unit test suite (inheritance) |
| AC-0101-6 | Runtime-derived metadata cannot override Manifest content; the Manifest is the admission gate | §5.3 | Unit test: conflicting runtime metadata is rejected/ignored in favour of the Manifest | Unit test suite (manifest authority) |
| AC-0101-7 | A Manifest without a namespace declaration fails admission | §11 | Unit + dark tests: missing namespace → admission failure | Unit + dark test suites (namespace admissibility) |
| AC-0101-8 | Admission is atomic: a Distribution whose registration set partially fails leaves the registry unchanged — all registrations enter or none; partial registration is an admission failure | §12.1, §12.2 | Dark test: force one registration in a set to fail; assert zero entries entered and a loud failure is recorded | Dark test suite (atomicity) |
| AC-0101-9 | Admission machinery runs outside RegistryHub; RegistryHub consumes the resulting Registry Objects | §5.5, §12.3 (ADR-0097) | Structural verification: no admission code in `execution/hub.py`; pipeline module standalone; architectural review | Implementation record + structural check |
| AC-0101-10 | Every Plugin-originated Registry Object carries Distribution + Plugin Identity + Plugin Version origin; a code path that drops this is architecturally invalid | §9 | Unit tests: origin stamped on all admitted objects; origin-loss guard raises loudly on a plugin-originated object lacking origin | Unit test suite (provenance preservation) |
| AC-0101-11 | After selection+resolution, Plugin Identity / Plugin Version / Registry Object Identity are immutable frozen execution facts | §8.1 | Unit tests on the frozen-facts record type (frozen dataclass; post-admission mutation rejected) | Unit test suite (freeze boundary) |
| AC-0101-12 | Replay records contain the three identity facts from original execution; re-derivation against a mismatched Plugin Identity is flagged/invalidated | §8.2 | Unit test: replay-fact validation raises on mismatched identity; full replay-machinery wiring validated in Stratum 3 | Unit test suite (replay facts) + Stratum 3 integration evidence |
| AC-0101-13 | A fabricated/fallback registry-object identity remains distinguishable from a resolved one through explicit marking | §13.4 | Unit/golden test: fabricated-source markers recognised; admission pipeline never emits unmarked fabricated identities | Unit test suite (fabrication identifiability) |
| AC-0101-14 | Plugin admission never changes compatibility behaviour (ADR-0006 authoritative); no alias mechanism is introduced | §6.3, §14 | Structural: no compatibility code in the substrate modules; no alias API surface; regression via existing compatibility tests untouched | Implementation record + structural check |

## Validation matrix row (CORE-R3)

| ADR | Unit | Integration | Golden | Dark | Acceptance |
|---|---|---|---|---|---|
| ADR-0101 | Required (AC-0101-1…8, 10…13) | Required (wiring into live registration flows, Stratum 2/3) | Required (identity serialisation determinism, CORE-D6) | Required (AC-0101-4 unresolvable shorthand, AC-0101-7 missing namespace, AC-0101-8 partial failure) | This record |

Status at authoring: IMPLEMENTING. Progression per CORE-R2 is evidence-gated only.