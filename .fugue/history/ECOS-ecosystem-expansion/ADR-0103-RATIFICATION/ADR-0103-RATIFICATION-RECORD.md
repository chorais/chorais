# ADR-0103 Ratification Record

**Record status:** COMPLETED. The authority ratification act has occurred: **AD-ADR-0103-RATIFICATION-01** (Authority Date 2026-10-27). This record is the permanent authority record of ratification. Operational effects (ADR status flip, §1 disposition record, Filed footer stamp, README indexing, record/checklist completion, git commit of the ratification package) were executed 2026-10-27 per the ratification checklist and act §10 items 1–7.

**Prepared:** 2026-10-27 (Current Fugue Executor)
**Commission:** ADR-0103 Ratification Package Commission (chat direction)
**Precedent:** `ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md`, `ADR-0102-RATIFICATION/ADR-0102-RATIFICATION-RECORD.md`

---

## Identification

| Field | Value |
|---|---|
| ADR Number | ADR-0103 |
| ADR Title | Resource Architecture |
| Authority | figurativelycthulhu (Tech Lead) |
| Prepared Date | 2026-10-27 |
| Ratification Date | 2026-10-27 (AD-ADR-0103-RATIFICATION-01) |
| Status Change | Draft → Ratified (effected by AD-ADR-0103-RATIFICATION-01) |
| ADR File | `docs/adr/ADR-0103-resource-architecture.md` |
| ADR Status at Preparation | Draft (header `**Status:** Draft`; §1: Draft, authority review required, not ratified; 1,491 lines after amendment) |
| ADR Status at Ratification | Ratified (L4; §1 status block; Filed footer stamp) |
| Depends On | ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101, ADR-0102 |
| Blocks | ADR-0104, ADR-0105, ADR-0106 |

---

## Inputs Considered

### Commission Record

- `ADR-0103-DRAFTING/00-COMMISSION-RECORD.md` — ADR-0103 commission acceptance; all commissioned inputs verified present; drafting gated per commission §12 (draft was manually supplied by authority; executor did not draft)

### Authority Discussion Input

- `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/RESOURCES-AND-EXPOSURE-SHARED-UNDERSTANDING-01.md` — Topic 3 Shared Understanding (primary architectural basis): §3.1/§3.2 resource definition and breadth (measurable, observable, or externally reachable), §4 RegistryHub category leaning, §5.1 node ownership, §6 Measurement/Availability Surfaces, §7.3 Most Recently Known State, §8 local-JIT/federated-latest-advertised evaluation topology, §11.1/§11.2 resource-sensitive objects and runtime states, §11A resolution trust hooks, §12 exposure ≠ resources, §15 OQs, §16 outcome — consumed by the ADR

### Review Trail

- `ADR-0103-DRAFTING/ADR-0103-DRAFT-REVIEW.md` — verdict **PASS WITH AMENDMENTS**; amendment set A-1…A-13 (A-1, A-2, A-3 ratification-material); missing decisions MD-1…MD-12; estate conflicts §3.1–§3.5 (vocabulary, provenance, posture classes — no redesign required)
- `ADR-0103-DRAFTING/ADR-0103-AMENDMENT-REVIEW.md` — verdict **PASS**: all thirteen amendments applied and verified at recorded locations; core architecture unchanged; no contradiction against the ratified baseline; boundaries clean against ADR-0102/0104/0105/0106 and ADR-0006/0095–0100; structural checks passed (no duplicates, numbering valid, cross-references resolve, OQ-1…OQ-8 coherent)

### Supporting Programme Artefacts

- `PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` — ADR programme ordering (0101 → 0102 → 0103 → 0104 → 0105 → 0106)
- ECOS-E Preparatory Evidence Review D1–D7 — Topic 3 evidence (D2 classification table and key risks; D3 P8–P11 blast radius incl. collector and federation assessments; D4 Chord impact rows incl. declared-block A-class / predicate-query C-class)
- `ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md` and `ADR-0102-RATIFICATION/ADR-0102-RATIFICATION-RECORD.md` — structural precedent for this record
- `AD-ADR-0101-RATIFICATION-01` and `AD-ADR-0102-RATIFICATION-01` — predecessor ratification acts establishing the ratified foundation ADR-0103 consumes

### Consumed Ratified Baseline

- ADR-0006 Registry Version Compatibility Model (compatibility ownership; OQ-1 notes versioning interaction defers to it)
- ADR-0095 Semantic Resolution Domains (four-domain model; §13A relationship and posture)
- ADR-0096 Deterministic Selection & Identity Freeze (filtering precedes selection; §13A, §14.2)
- ADR-0097 RegistryHub Architectural Role (OQ-1 would operate within its role model; §13A)
- ADR-0098 Semantic Resolution Participation Model (participation flows through existing machinery; §13A)
- ADR-0099 Common Resolution Vocabulary (Resource = new vocabulary addition; canonical #8/#9/#10 untouched; §13A)
- ADR-0100 Architectural Identity Model (identity separation: NR-7, RA-3; no resolution mechanism)
- ADR-0101 Plugin Distribution, Manifest & Identity (Plugin/Manifest/Identity/Registration consumed, not redefined; §2)
- ADR-0102 Capability & Trait Architecture (Capability ≠ Trait ≠ Resource triad; §13, §13.1; pre-anchored BC-1/NR-3/§16 routing honoured)

---

## Ratification Basis

**Resource architecture.** Resources are first-class architectural concepts: observed characteristics of execution environments ("What environment exists?"), explicitly distinct from Capability ("What can it do?") and Trait ("How does it do it?") (§5.1–§5.3, §13.1; ADR-0102 P-1 triad honoured). The Topic 3 breadth is adopted: a resource is "a measurable, observable, or externally reachable thing", with external services, endpoints, accounts, and remote systems in scope as observation subjects (§5.4). Resources belong primarily to execution environments and nodes — not to Capabilities, Traits, or Plugin Identity (§6). The declared-resources posture is recorded: Chord/Scena `resources` blocks express declared requirements, not observed Resources, with grammar ownership preserved in ADR-0106 (§8.4).

**Observation architecture.** Observation is normative, not decorative: Resources SHALL originate from observation and SHALL NOT originate from assumption; unobserved state SHALL NOT be represented as observed state (NR-2). Observations SHOULD be source- and time-attributable and carry the observed value (NR-3, §7.2). Observed, Unknown, and Unavailable states are distinct and shall not be collapsed (§7.3). The estate alignment posture is recorded: existing requirement-versus-environment gates (X7CP25/X7CP26) consume unattributed attributes and must migrate to observed Resources with attribution or remain explicitly non-Resource compatibility inputs, with an inventory guardrail for successor work (§12.5).

**Availability architecture.** Availability is distinct from existence ("Resource Exists ≠ Currently Available", §9.1) with illustrative availability states (§9.2). Resources expose Measurement Surfaces and/or Availability Surfaces as explicitly distinguished surface classes (§7.4). Resource availability states are distinct from resource-sensitive Registry Object runtime states (Available/Busy/Paused/Waiting/Backoff/Unavailable), whose management remains deferred (§9.3).

**Federation architecture.** Federation distributes observations; it does not create architectural truth or imply correctness (NR-5, §11.2). Conflicting observations legitimately coexist and are recorded without resolution (§11.3). Federation owns Observation Exchange and Observation Visibility — not Trust, Selection, or Identity (§11.4). The evaluation topology is adopted: local evaluation is Always Just-In-Time; federated evaluation consumes latest advertised observations; federated resource information is Most Recently Known State, never Guaranteed Current State ("fundamental to federated execution") (§11.5). Observation transport integrity is a boundary, not a federation concern: the estate's verification-disabled sync-engine posture SHALL NOT be inherited without explicit ADR-0105 governance (§11.6).

**Resource freshness.** Observations have age; freshness describes recency, not trustworthiness; a stale Resource remains an observation and does not automatically become invalid (§10.1–§10.3). Staleness is an expected property of distributed topologies (§10.3, §11.5).

**Resource filtering.** Resource Filtering narrows candidate possibilities based on Resource observations and answers "Which candidates remain plausible?" (§12.1). It is explicitly not Selection, Resolution, Admission, or Scheduling (§12.3, NR-6, RA-4) and produces reduced candidate possibilities without choosing destinations (§12.4). Candidate-set semantics — unrealised sets, realised sets, rehydration, collection semantics — remain owned by ADR-0104; this ADR does not define candidate sets (§12.1, §12.4). Filtering output is an input to the future resolution pipeline, whose trust/governance/admissibility evaluation remains owned by ADR-0104/ADR-0105 (§14.1).

**Boundary enforcement.** The baseline relationship is explicit (§13A): Resource is a new architectural dimension additional to — not a collapse, renaming, or re-scoping of — the ADR-0095 four-domain model (Capability/Trait/Constraint/Identity); Resource Filtering's narrowing is not the Constraint domain's "narrow and gate" role; ADR-0096 selection is untouched; ADR-0097's role model would host OQ-1 if adopted; ADR-0098 participation machinery is consumed; ADR-0099's canonical definitions #8/#9/#10 remain untouched, with Resource entering as a new vocabulary addition. Identity separation holds (NR-7, RA-3; no ADR-0100 A5 mechanism). Trust separation holds (NR-8). Determinism posture: Resource observations participate only as observed inputs; frozen-selection composition and replay evidence remain ADR-0104-owned with ADR-0096 replay identity (§14.2).

**Open items preserved.** OQ-1 (dedicated RegistryHub Resource category) records the Topic 3 leaning explicitly and defers adoption to successor work within the ADR-0097 role model — ratification of ADR-0103 does not decide it. OQ-2…OQ-8 (freshness thresholds + federation guarantees, taxonomy governance, conflict surfacing, provenance relationship, trust-boundary exposure, observation artefacts, observation authority) remain open with explicit deferrals.

---

## Authority Determination

*(Adopted by AD-ADR-0103-RATIFICATION-01, 2026-10-27.)*

ADR-0103 is adopted as part of the ratified architectural baseline of the Chorais platform.

Upon ratification:

- ADR-0103 status moves from Draft to Ratified.
- ADR-0103 is indexed in `docs/adr/README.md`.
- ADR-0103 becomes binding baseline for its successor ADRs (ADR-0104–ADR-0106) and for future tranches and commissions that consume resource, observation, availability, federation, freshness, or resource-filtering architecture.
- ADR-0103 is consumed, not re-litigated, within successor work.

---

## Ownership

Upon ratification, ADR-0103 owns:

- **Resource** — the Resource concept and its definition as an observed environmental attribute, including the externally-reachable class as observation subjects (§5.1, §5.4) and the declared-vs-observed distinction (§8.4)
- **Resource Observation** — the observation requirement (NR-2), observation sources and attribution (NR-3, §7.2), the Observed/Unknown/Unavailable distinction (§7.3), and the estate alignment posture for resource-like gating (§12.5)
- **Resource Measurement** — Measurement Surfaces as a resource surface class (§7.4); measurement as observation, not guarantee
- **Availability Surfaces** — Availability Surfaces as a resource surface class (§7.4), availability-vs-existence semantics (§9.1), resource availability states (§9.2), and the runtime-state vocabulary guardrail (§9.3)
- **Resource Federation** — observation-based federation (NR-5, §11.1–§11.2), conflicting-observation recording (§11.3), federation ownership of Observation Exchange and Visibility (§11.4), the evaluation topology (§11.5), and the transport-integrity boundary posture (§11.6)
- **Resource Freshness** — age of observations, freshness-vs-trust separation, staleness semantics (§10.1–§10.3)
- **Resource Filtering** — observation-based narrowing of candidate possibilities (§12), the four-way filtering/selection boundary (§12.3, NR-6), and the candidate-language posture (§12.1, §12.4)

---

## Explicit Non-Ownership

Upon ratification, ADR-0103 does not own:

- **Identity** (Plugin, Registry, Capability identity) → ADR-0101 Plugin Distribution, Manifest & Identity and ADR-0100 Architectural Identity Model (NR-7, RA-3; resources do not establish or alter identity; no identity-resolution mechanism introduced)
- **Capability / Trait / Capability Matching** → ADR-0102 Capability & Trait Architecture (§13, §13.1; Capability ≠ Trait ≠ Resource; §13A keeps Capability Matching separate from Resource Filtering)
- **Selection / Resolution / Admission / Scheduling / Candidate Sets** → ADR-0104 Resolution, Selection, Admission & Candidate Sets (§12.3, §14; candidate-set semantics ADR-0104-owned; resolution outcomes and pipeline evaluation ownership deferred)
- **Trust / Integrity** (and governance consequences, transport integrity) → ADR-0105 Provenance, Trust & Integrity (NR-8, §15, §11.6; OQ-6 defers cross-boundary exposure)
- **Query Surfaces** (Chord grammar, query syntax, operators, collection semantics) → ADR-0106 Chord Query Surfaces & Collection Semantics (§16; §8.4 preserves grammar ownership of declared resource blocks; §3A quarantines all examples)
- **Compatibility** → ADR-0006 Registry Version Compatibility Model (OQ-1 notes Registry-Object versioning interaction defers to ADR-0006 ownership)

### Separately preserved positions

- **OQ-1 RegistryHub Resource category** — Topic 3 leaning explicitly recorded; adoption deferred to successor work within the ADR-0097 role model; ratification does not decide it
- **No observation machinery defined** — §17 Negative: observation requirements are introduced for future implementation work; the ADR defines no collectors, schemas, or readers
- **Exposure surfaces are not Resources** — RA-6; REST/CLI/Web/Sutarti interfaces expose Resources but are not themselves Resources
- **Reserved concerns** — Blueprint, NATOS, Identity Correlation, Identity Retirement remain governed by existing authority dispositions

---

## Successor Relationships

ADR-0103 is the third of six planned ADRs in the Plugin Architecture programme record. Intended successors and specific architectural handoffs:

| Order | ADR | Scope | Handoffs from ADR-0103 |
|---|---|---|---|
| 1–2 (predecessors) | ADR-0101 Plugin Distribution, Manifest & Identity; ADR-0102 Capability & Trait Architecture | Plugin/manifest/identity; capability/trait/matching | Ratified foundations consumed by ADR-0103 (§2, §13, §13A) |
| 3 (this ADR) | ADR-0103 Resource Architecture | Resources, observation, measurement, availability, federation, freshness, filtering | Consumes ADR-0101/0102; Blocks all successors |
| 4 | ADR-0104 Resolution, Selection, Admission & Candidate Sets (not yet drafted) | Selection, resolution, admission, scheduling, candidate sets, outcomes | Receives filtering output as pipeline input (§14.1); owns candidate-set semantics ADR-0103 explicitly does not define (§12.1, §12.4); owns frozen-selection composition and replay evidence (§14.2, §13A); owns resolution outcomes; successor destination for resource-sensitive runtime-state management (§9.3) and scheduling interaction (SU OQ-4) |
| 5 | ADR-0105 Provenance, Trust & Integrity (not yet drafted) | Trust, integrity, governance consequences | Owns observation-transport integrity — §11.6 prohibits inheriting integrity-weakening transport postures without its governance; resolves OQ-6 (trust-boundary exposure) and interacts with OQ-8 (observation authority); receives the provenance-relationship question OQ-5 |
| 6 | ADR-0106 Chord Query Surfaces & Collection Semantics (not yet drafted) | Query syntax, operators, collection semantics | Owns grammar for any resource filtering/query surfaces; owns the declared `resources` block grammar (§8.4) and any future wiring of declared requirements against observed Resources; evidence-review D4 classifies resource predicate queries as C-class (new grammar) |

---

## Ratification Outcome

**RATIFIED — EFFECTIVE 2026-10-27.**

The authority act AD-ADR-0103-RATIFICATION-01 determined:

- ADR-0103 is adopted as part of the architectural baseline of Chorais as **Binding Architecture** for all successor Plugin Architecture work.
- The authority accepts that Resource, Capability, Trait, and Identity remain distinct architectural dimensions.
- The authority accepts that Observation is distinct from Assumption.
- The authority accepts that Resource Filtering is distinct from Selection, Resolution, Admission, and Scheduling, and remains an upstream concern.
- The authority accepts the amendment package A-1…A-13; no ratification blockers remain.
- Architectural ownership and explicit non-ownership are recorded in act §6–§7 and mirror the Ownership / Explicit Non-Ownership sections of this record.
- ADR-0103 shall be consumed, not re-litigated, by ADR-0104–ADR-0106 (act §9).

Post-ratification actions (act §10 items 1–7) were executed 2026-10-27 per the ratification checklist.

---

**Discipline record:** the package was prepared without modifying the ADR, README, or git state (preparation phase). The commission's additional verification requirement was executed — all thirteen amendments (A-1…A-13) verified present in the live ADR at recorded line references, zero missing, zero partially applied (sweep recorded in `ADR-0103-RATIFICATION-CHECKLIST.md`). Post-ratification effects (status flip, §1 update, Filed stamp, README entry, record/checklist completion, commit) were executed only upon AD-ADR-0103-RATIFICATION-01, which authorised them (act §10).