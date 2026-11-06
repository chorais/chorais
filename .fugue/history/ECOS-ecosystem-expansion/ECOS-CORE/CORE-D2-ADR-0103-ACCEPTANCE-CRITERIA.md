# CORE-D2 — ADR-0103 Resource Architecture: Acceptance Criteria Record (CORE-R5)

Tranche: ECOS-CORE
Work unit: `ECOS-CORE:4:resource-architecture` (Stratum 2)
ADR: ADR-0103 — Resource Architecture, Observation, Freshness & Federation (ratified)
Date: 2026-11-04
Ruling basis: CORE-R5 — per-ADR acceptance criteria defined independently of implementation, from the CORE-D1 digest §5 testable-behaviour list

## Purpose

Define what success looks like for the ADR-0103 resource architecture, how it is measured, and how it is demonstrated — before implementation code is written. Each criterion traces to a digest §5 behaviour and an ADR-0103 section. Resource is a new dimension additional to the four ratified ADR-0095 domains (§13A) — never a collapse into Capability, Trait, Constraint, or Identity.

## Acceptance criteria

| ID | Criterion (what success looks like) | Source | How measured | How demonstrated |
|---|---|---|---|---|
| AC-0103-1 | A Resource value without an underlying observation cannot be represented as Observed; assumed state is rejected or surfaces as Unknown — never Observed | §5.1, §7.2, NR-2 | Unit + dark tests: unattributed value cannot enter the Observed state; assumed state rejected or marked Unknown | Unit + dark test suites (NR-2) |
| AC-0103-2 | Observed, Unknown, and Unavailable are representable distinctly and never collapsed; unobserved surfaces as Unknown (not a default value); observed-as-unreachable surfaces as Unavailable (not Unknown) | §7.3, §9.2 | Unit tests: three states distinct in representation; each maps to its correct state | Unit test suite (state non-collapse) |
| AC-0103-3 | Every Resource is representable as a measurable observation; observations carry source, time, and value attribution where a source is available (SHOULD for source; measurability is a SHALL) | §7.2, NR-3 | Unit tests: observation record model carries source/time/value fields; measurable-only enforcement | Unit test suite (NR-3 attribution) |
| AC-0103-4 | Measurement Surfaces (measurable data) and Availability Surfaces (reachability/availability facts) are distinguishable in the representation and never merged | §7.4 | Unit tests: surface-class distinction enforced; a measurement surface cannot double as an availability surface | Unit test suite (surface classes) |
| AC-0103-5 | Each observation carries an age; freshness evaluation is supported for every Resource; a stale observation remains retrievable and is marked stale rather than deleted or auto-invalidated | §10, NR-4, §10.3 | Unit tests: age tracked; staleness recorded as a status, not an error; stale values retrievable | Unit test suite (NR-4 freshness) |
| AC-0103-6 | Locally evaluated resources are Just-In-Time (Current); federated resources reflect the latest advertised observation (Recent / Most Recently Known State); no code path presents federated data as Guaranteed Current State | §11.5 | Golden tests: freshness labels per evaluation path | Golden test suite (topology freshness) |
| AC-0103-7 | Federation distributes observations without minting architectural truth; conflicting observations (Node A=X, Node B=Y) are simultaneously recordable; no automatic conflict resolution occurs | §11.3, NR-5, RA-5, OQ-8 | Unit tests: two conflicting observations both retained; no resolution performed | Unit test suite (observation non-collapse) |
| AC-0103-8 | A resource filter (e.g. `>= 24GB`) excludes non-conforming candidates but never selects, orders, or schedules; output is reduced candidate possibilities only — an input to ADR-0104, never a resolution outcome | §12.1–12.4, NR-6 | Unit tests: filtering excludes non-conforming candidates, preserves order, produces no selection/execution decisions | Unit test suite (filtering boundary) |
| AC-0103-9 | Resource observation/filtering cannot mutate Plugin Identity, Registry Identity, or Capability Identity | §4A NR-7, §2, §6 | Unit tests: identity objects verbatim after observation/filtering operations | Unit test suite (identity separation) |
| AC-0103-10 | Resource data carries no trust/integrity/governance-consequence semantics; no trust scoring derives from observations | §15, NR-8 | Structural check: no trust machinery in resource modules | Implementation record + structural check |
| AC-0103-11 | Observation federation transport does not silently reuse integrity-weakening postures (e.g. the estate's `verify_signatures=False` sync-engine posture); any such posture requires an explicit ADR-0105 governance record | §11.6, NR-8 | Unit/integration test: transport configuration check raises unless posture is explicitly governed | Unit test suite (transport integrity guardrail) |
| AC-0103-12 | The declared `resources` Chord/Scena grammar block is not read as observed Resources; the declared/observed distinction is preserved in any wiring; grammar changes remain with ADR-0106 | §8.4 | Structural check: no runtime consumption of the declared grammar block in resource modules | Implementation record + structural check |
| AC-0103-13 | Environment attributes feeding X7CP25/X7CP26-style gates either carry observation source+time attribution (NR-2/NR-3-conformant Resources) or are explicitly typed as non-Resource compatibility inputs; no unattributed attribute silently becomes a Resource | §12.5 | Unit tests on the resource/compatibility seam; evaluator unchanged this stratum (consumed by reference) | Unit test suite (estate migration posture) |
| AC-0103-14 | Implementation produces the inventory of existing environment-attribute/resource-like estate surfaces before extension — process-level acceptance criterion (completed in Stratum 0) | §12.5 guardrail | Process-level: inventory recorded in `CORE-D2-ESTATE-INVENTORY-VERIFICATION.md` | Stratum 0 verification record |
| AC-0103-15 | A new resource category can be added without modifying core architectural concepts (open/closed) | §8.3 | Unit test: register a new category via the extensible mechanism; core concepts untouched | Unit test suite (extensibility) |

## Validation matrix row (CORE-R3)

| ADR | Unit | Integration | Golden | Dark | Acceptance |
|---|---|---|---|---|---|
| ADR-0103 | Required (AC-0103-1…5, 7…9, 13, 15) | Required (federation exchange wiring; observation transport posture check) | Required (AC-0103-6 freshness labels per evaluation path, CORE-D6) | Required (AC-0103-1 unattributed-as-observed rejection; unobserved-collapsed rejection; AC-0103-11 ungoverned transport posture) | This record |

Status at authoring: IMPLEMENTING. Progression per CORE-R2 is evidence-gated only.