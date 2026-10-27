# ADR-0102 Ratification Record

**Record status:** COMPLETED. The authority ratification act has occurred: **AD-ADR-0102-RATIFICATION-01** (Authority Date 2026-10-27). This record is the permanent authority record of ratification. Operational effects (ADR status flip, §1 disposition record, Filed footer stamp, README indexing, record/checklist completion) were executed 2026-10-27 per the ratification checklist; git commit of the ratification package was executed per act §10 item 7.

**Prepared:** 2026-10-27 (Current Fugue Executor)
**Commission:** ADR-0102 Ratification Package Commission (chat direction; no AD- disposition ID minted — gap recorded per established handling)

---

## Identification

| Field | Value |
|---|---|
| ADR Number | ADR-0102 |
| ADR Title | Capability & Trait Architecture |
| Authority | figurativelycthulhu (Tech Lead) |
| Prepared | 2026-10-27 |
| Ratification Date | 2026-10-27 (AD-ADR-0102-RATIFICATION-01) |
| Status Change | Draft → Ratified (effected by AD-ADR-0102-RATIFICATION-01) |
| ADR File | `docs/adr/ADR-0102-capability-trait-architecture.md` |
| ADR Status at Preparation | Draft (L4; §1: Draft, authority review required, not ratified; 1306 lines) |
| ADR Status at Ratification | Ratified (L4; §1 status block; Filed footer stamp) |
| Depends On | ADR-0006, ADR-0095, ADR-0096, ADR-0097, ADR-0098, ADR-0099, ADR-0100, ADR-0101 |
| Blocks | ADR-0103, ADR-0104, ADR-0105, ADR-0106 |

---

## Inputs Considered

### Commission Record

- `ADR-0102-DRAFTING/00-COMMISSION-RECORD.md` — ADR-0102 commission acceptance; all commissioned inputs verified present; drafting gated per commission §12 (draft was manually added by authority; executor did not draft)

### Authority Discussion Input

- `PLUGIN-ARCHITECTURE-AUTHORITY-DISCUSSION/CAPABILITY-VOCABULARY-AND-DEPENDENCIES-SHARED-UNDERSTANDING-01.md` — Topic 2 Shared Understanding (primary architectural basis; §2 core determination, §3/§4 definitions, §6.2 vocabulary control, §8.1–8.2 unified query model and trait-filter pipeline, §11 dependency-location leaning, §12 no-candidate leaning, §13 capability-version leaning, §15 rejected positions R1–R4, §16 PD-1 all consumed by the ADR)

### Review Trail

- `ADR-0102-DRAFTING/ADR-0102-DRAFT-REVIEW.md` — verdict **PASS WITH AMENDMENTS**; amendment set A-1…A-12 (A-1, A-2, A-8 ratification-material); boundary findings B-1…B-5; missing decisions M-1…M-7; estate conflicts C-1…C-8 (successor-migration class, not blockers)
- `ADR-0102-DRAFTING/ADR-0102-AMENDMENT-REVIEW.md` — verdict **PASS**: all twelve amendments applied and verified at recorded locations; core architecture unchanged; no contradiction against ADR-0006 or ADR-0095–0101; boundaries clean against ADR-0103–0106; no new architectural drift

*Note:* unlike ADR-0101, ADR-0102's cycle had no separately commissioned final-validation review; the amendment review (PASS) serves as the terminal pre-ratification validation. This is recorded for transparency, not as a deficiency.

### Supporting Programme Artefacts

- `PLUGIN-ARCHITECTURE-ADR-PROGRAMME-RECORD-01.md` — ADR programme ordering (0101 → 0102 ∥ 0103 → 0104 → 0105 → 0106)
- ECOS-E Preparatory Evidence Review D1–D7 — code-aware alignment, blast radius, Chord impact, ADR boundaries, sequencing, ECOS-E readiness
- `ADR-0101-RATIFICATION/ADR-0101-RATIFICATION-RECORD.md` — structural precedent for this record
- `AD-ADR-0101-RATIFICATION-01` — predecessor ratification act establishing ADR-0102's ratified foundation

### Consumed Ratified Baseline

- ADR-0006 Registry Version Compatibility Model (compatibility ownership; NR-8/§14 defer)
- ADR-0095 Semantic Resolution Domains (four-domain model; §14A relationship and Decision-4 posture)
- ADR-0096 Deterministic Selection & Identity Freeze (matching precedes selection; §14A)
- ADR-0097 RegistryHub Architectural Role (OQ-1/OQ-2 operate within its role model)
- ADR-0098 Semantic Resolution Participation Model (participation flows through existing machinery)
- ADR-0099 Common Resolution Vocabulary (canonical Capability/Trait definitions #8/#9; vocabulary binding)
- ADR-0100 Architectural Identity Model (A5: no generic Trait→Identity resolution; RA-5)
- ADR-0101 Plugin Distribution, Manifest & Identity (Plugin/Manifest/Identity/Registration consumption; §15)

---

## Ratification Basis

**Capability architecture.** Capabilities are first-class architectural concepts describing functional outcomes ("What can it do?"), implementation-independent (NR-1), originating from Plugin-originated declarations governed by ADR-0101 (NR-4), traceable through the Plugin → Manifest → Capability Declaration → Hydration → Registry Object chain (§7.3, §8), and hydrated without alteration of Capability identity (NR-7, §13). Capability names constitute controlled vocabulary — not uncontrolled free-form strings — with governance mechanics deferred (§7.2; OQ-3/OQ-4).

**Trait architecture.** Traits describe implementation characteristics ("How does it do it?") as a dimension distinct from Capability, Resource, and Identity (NR-2, §5.2, §6, §9). Traits define no identity of any kind (§9.2), may be held in multiples per Registry Object (§9.3), and participate in matching as filters (§11.4) — narrowing candidates by property tests without scoring or ranking, consistent with ADR-0099's Filtering definition.

**Dependency model.** Capability dependencies are the preferred dependency form, expressible without reference to specific implementations and satisfiable by multiple implementations (NR-5, §10.1–10.2). Declaration location (Registry Objects vs Plugin distributions) is recorded unresolved with the Topic 2 leaning towards Registry Objects (§10.4, OQ-7). Satisfaction-outcome ownership — No Candidate, Unsatisfied Dependency, Prerequisite Failure — is explicitly deferred to ADR-0104 (§12).

**Matching model.** Capability Matching produces candidate possibilities and is formally separated from Selection → Resolution → Admission → Execution (NR-6, §11, §12, §17). Matching is the architectural producer of Candidate Sets; Candidate Sets remain governed by ADR-0104. Matching output precedes ADR-0096's ratified deterministic selection stage without modifying it (§14A). No generic Capability Resolver is created (RA-5; ADR-0100 A5 binding).

**Boundary enforcement.** BC-1…BC-4 are binding: Resource observation/federation/freshness exclusively ADR-0103; selection/resolution/admission/scheduling exclusively ADR-0104; trust/integrity/governance consequences exclusively ADR-0105; query syntax/grammar/operators/collection semantics exclusively ADR-0106. The amendment cycle strengthened the boundary set (§5.3 declarative-example rule routing observation to ADR-0103; §11.4 and §3A deferring syntax to ADR-0106; §12 deferring outcomes to ADR-0104). §14A declares the ADR-0095 baseline relationship: ADR-0102 formalises and extends the Capability and Trait domains under ADR-0095 Decision 4's dedicated-ADR clause without merging, renaming, or re-scoping any domain, with ADR-0099 remaining the canonical vocabulary baseline.

**Open items preserved.** PD-1 (dedicated RegistryHub Capability category) is recorded and remains open (§8, OQ-1) — ratification of ADR-0102 does not decide it. ADR-0068 consume-or-supersede is recorded as a successor-work requirement, not performed (§13.3). M-7 (Capability Engine disposition) remains optional and unapplied.

---

## Authority Determination

*(Adopted by AD-ADR-0102-RATIFICATION-01, 2026-10-27.)*

ADR-0102 is adopted as part of the ratified architectural baseline of the Chorais platform.

Upon ratification:

- ADR-0102 status moves from Draft to Ratified.
- ADR-0102 is indexed in `docs/adr/README.md`.
- ADR-0102 becomes binding baseline for its successor ADRs (ADR-0103–ADR-0106) and for future tranches and commissions that consume capability, trait, dependency, matching, or hydration architecture.
- ADR-0102 is consumed, not re-litigated, within successor work.

---

## Ownership

Upon ratification, ADR-0102 owns:

- **Capability** — the Capability concept, its definition as implementation-independent functional outcome, capability vocabulary posture (controlled, core + extensible; governance deferred)
- **Trait** — the Trait concept, its definition as implementation-characteristic description, trait non-identity, trait participation in matching as filter
- **Capability Dependencies** — capability-preferred dependency expression, satisfaction semantics (candidate provision), declaration-location question (OQ-7)
- **Capability Registration** — the Plugin → Manifest → Capability Declaration → Hydration → Registry Object chain; declaration origination and attributability (NR-4)
- **Capability Matching** — requirement → matching → candidate production; the matching/selection separation (NR-6); trait filtering as a matching-stage activity (§11.4)
- **Capability Hydration** — manifest-declared capabilities hydrated to Registry Object metadata without identity alteration (NR-7, §13)

---

## Explicit Non-Ownership

Upon ratification, ADR-0102 does not own:

- **Resources** → ADR-0103 Resource Architecture (BC-1: observation, collection, federation, freshness, evaluation — exclusively ADR-0103; §5.3 routes resource observation there)
- **Selection / Resolution / Admission** (and Scheduling, Candidate Sets, satisfaction outcomes) → ADR-0104 Resolution, Selection, Admission & Candidate Sets (BC-2; §12 outcome deferral)
- **Trust / Integrity** (and governance consequences) → ADR-0105 Provenance, Trust & Integrity (BC-3)
- **Query Surfaces** (Chord grammar, query operators, collection semantics) → ADR-0106 Chord Query Surfaces & Collection Semantics (BC-4; §11.4 syntax deferral)
- **Compatibility** → ADR-0006 Registry Version Compatibility Model (NR-8, §14; ADR-0102 defines no version or compatibility model; OQ-8 defers versioning interaction)

### Separately preserved positions

- **No generic Capability Resolver / Trait→Identity resolver** — ADR-0100 A5 remains binding (RA-5)
- **PD-1** — remains open (OQ-1); ratification does not decide whether Capabilities become a dedicated RegistryHub registry category
- **ADR-0068** — consume-or-supersede requirement recorded (§13.3); disposition itself remains successor work
- **Reserved concerns** — Blueprint, NATOS, Identity Correlation, Identity Retirement remain governed by existing authority dispositions

---

## Successor Relationships

ADR-0102 is the second of six planned ADRs in the Plugin Architecture programme record. Intended successors:

| Order | ADR | Scope | Relationship to ADR-0102 |
|---|---|---|---|
| 1 (predecessor) | ADR-0101 Plugin Distribution, Manifest & Identity | Plugin distribution, manifest, identity | Ratified foundation consumed by ADR-0102 (NR-4, §7.3, §13, §15) |
| 2 (this ADR) | ADR-0102 Capability & Trait Architecture | Capability, Trait, dependencies, matching, hydration | Consumes ADR-0101; Blocks all successors |
| 3a | ADR-0103 Resource Architecture (not yet drafted) | Resources, observation, federation, freshness | Parallel-draftable with ADR-0102; receives BC-1 boundary; consumes §5.3 separation |
| 3b | ADR-0104 Resolution, Selection, Admission & Candidate Sets (not yet drafted) | Selection, resolution, admission, scheduling, candidate sets, outcomes | Primary consumer of ADR-0102's matching output, candidate production, outcome deferral (§12), and OQ-7/OQ-8 resolutions |
| 4 | ADR-0105 Provenance, Trust & Integrity (not yet drafted) | Trust, integrity, governance consequences | Receives BC-3 boundary; capability/trust non-implication (§18) |
| 5 | ADR-0106 Chord Query Surfaces & Collection Semantics (not yet drafted) | Query syntax, operators, collection semantics | Receives BC-4 boundary; owns syntax for capability/trait filtering surfaced by §11.4 |

---

## Ratification Outcome

**RATIFIED — EFFECTIVE 2026-10-27.**

The authority act AD-ADR-0102-RATIFICATION-01 determined:

- ADR-0102 is adopted as part of the architectural baseline of Chorais as **Binding Architecture** for all successor Plugin Architecture work.
- The authority accepts that Capability, Trait, and Resource remain separate architectural dimensions.
- The authority accepts the matching model and its separation from Selection, Resolution, Admission, Scheduling, and Candidate Sets, which remain successor concerns (ADR-0104).
- The authority accepts the amendment package incorporated following the draft review; no ratification blockers remain.
- Architectural ownership and explicit non-ownership are recorded in act §6–§7 and mirror the Ownership / Explicit Non-Ownership sections of this record.
- ADR-0102 shall be consumed, not re-litigated, by ADR-0103–ADR-0106 (act §9).

Post-ratification actions (act §10 items 1–7) were executed 2026-10-27 per the ratification checklist.

---

**Discipline record:** the package was prepared without modifying the ADR, README, or git state (preparation phase). The commission's additional verification requirement was executed — all twelve amendments verified present in the live ADR at recorded locations, zero discrepancies (sweep recorded in `ADR-0102-RATIFICATION-CHECKLIST.md`). Post-ratification effects (status flip, §1 update, Filed stamp, README entry, record/checklist completion, commit) were executed only upon AD-ADR-0102-RATIFICATION-01, which authorised them (act §10).