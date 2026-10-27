# D1 — Executive Summary
## ECOS-E Preparatory Evidence Review — Plugin Architecture Authority Discussion Review

Status: executor evidence review — non-binding input to authority.
Evidence discipline: Observed / Inferred / Recommended; locators verified 2026-10-23 unless marked inherited.

---

## 1. Verdict in One Paragraph

The six Shared Understanding proposals are **architecturally coherent with the ratified ECOS baseline** and, critically, the Chord/runtime estate already contains the load-bearing surfaces for most of the architecture: declarative Scena resources, persona capability requirements, `with`/`with all` fan-out, `> parallel`/`> aggregate`/`> deterministic` qualifiers, a `plugins` namespace family, and internal frozen candidate tuples inside provider selection. What does **not** exist is the substrate layer itself: plugin manifests and distribution identity, capability/trait/resource registry categories, a matching engine, node-resource observation, candidate sets as a first-class runtime type, query surfaces, plugin-origin provenance, and integrity-event machinery. The highest-leverage finding is negative: several enforcement seams (`required_tool_capabilities`, `ProviderCapabilityEnvelope`) are **wired but unfed** (ECOS-D CA-1/CA-2), so capability machinery can be introduced without fighting existing behaviour.

## 2. Headline Alignment Findings

| Topic | Headline | Classification summary |
|---|---|---|
| T1 Plugin Identity | Distribution and namespace plumbing exist; **identity does not**. Version is hardcoded `"1.0.0"` at discovery and fabricated `(1,0,0)` at FB-3 fallback. | Manifest: Does Not Exist · `plugins` namespace family: Exists · version-is-identity: Does Not Exist · atomic deployment: Does Not Exist · hydration: Partially (lossy at boundary adapter) · aliases: Partially (selection layer only) |
| T2 Capability & Dependency Vocabulary | Enforcement without authoring. Grammar `REQUIRES` surfaces exist (B-class extension path); capability/trait registry categories, matching engine and unified query language Do Not Exist. ADR-0068 (Proposed) is the docs-layer predecessor. | Persona capability requirements grammar: Exists · capability/trait categories: Does Not Exist · matching: Does Not Exist · capability-class dependency semantics: Does Not Exist |
| T3 Resources & Exposure | The **only fully-existing declarative surface**: `scenaResourcesBlock` in grammar. Resource category, measurement/availability surfaces, observation federation, freshness: Do Not Exist. Exposure-as-consent Does Not Exist; exposure mechanisms (web/CLI/Sutarti) exist. | Declarative resources block: Exists · resource registry category: Does Not Exist · node observation: Does Not Exist · resolution trust hooks: Partially |
| T4 Provenance, Trust & Integrity | Provenance and integrity machinery Exists and is strong (RegistryProvenance, ed25519 signatures, envelope hashes, XM8 byte identity, AF-6 replay equality). **Plugin-origin provenance Does Not Exist** and is actively dropped at the boundary adapter. Integrity events, change tolerances, replay-under-current-trust: Do Not Exist. | Provenance/integrity machinery: Exists · plugin-origin provenance: Does Not Exist · provenance levels: Partially · integrity events: Does Not Exist · trust in federation plane: Exists |
| T5 Pipeline | Discovery, selection, resolution, admission, scheduling all Exist as stages — but **matching is not a distinct stage** and selection precedence is implicit (lexicographic default). Candidate-progression exists for providers, not registry candidates. Determinism-begins-at-selection is already Observed-aligned (ADR-0096 + `selection_phase="lexicographic"`). | Most stages: Exists · matching stage: Does Not Exist · policy precedence: Partially · registry-candidate progression: Does Not Exist |
| T6 Candidate Sets | The pivotal finding: candidate sets exist **as internal frozen tuples** (`provider_selection` candidates/registry_candidates/annotation_candidates), and the Chord fan-out/aggregate/determinism grammar already exists — but no first-class runtime type, no lifecycle, no query representation. | Internal structure: Partially Exists · first-class type + APIs: Does Not Exist · query surfaces: Does Not Exist · grammar surfaces for traversal: Exists |

## 3. Candidate Set Finding (commission §4 — full assessment in D2 Part II)

- **Runtime**: Partially Exists. The frozen `provider_selection` mapping (orchestration_surface.py L8967–8973) is functionally a realised candidate set with deterministic selection already applied. A first-class type with Unrealised/Realised-empty/Realised lifecycle and Realise/Refresh/Count/Select/Iterate/Aggregate APIs is new, but the existing frozen-mapping pattern is its natural template.
- **Persistence**: Adjacent machinery exists (replay schema versioning, debugger checkpoint capture with digests). Unrealised persistence = persisting the **query definition** (which does not yet exist as a runtime object); realised persistence = snapshotting the frozen mapping (near-existing pattern). No candidate persistence exists today.
- **Lowering**: Candidate sets sit **between matching and selection, pre-lowering**; lowering consumes the frozen selection, not the set. Lowering is currently placeholder-stage (`_lower_scena_v1/v2` return input as-is), so candidate-set interaction can be designed cheaply now. Empty-match → lowering failure ("Prerequisites Unsatisfied") has no current analogue — failure classes live in admissibility/stasis today.
- **Chord**: `with all`, `> parallel` (with timeout CONTINUE/PARTIAL/FREEZE + strategy), `> aggregate`, `> deterministic` cover All()-style traversal, aggregation and deterministic ordering (AllInOrder maps to `> deterministic` + a named strategy — B-class). **No new grammar is required for the core candidate-set model.** C-class grammar is confined to query surfaces (operators, find/map/filter/query).

## 4. Chord Impact Distribution (D4)

- **A (Runtime Only)** — the majority of the plugin substrate: manifests, capability/dependency/resource declaration artefacts, candidate-set-backed `with all` traversal, aggregate, exposure consents.
- **B (Existing Chord Extension)** — persona `requires` capability-class semantics, AllInOrder strategy naming, uses/with-based filtering.
- **C (New Grammar)** — genuinely confined to query surfaces: predicate operators (`>=`, `hasCmd(...)`), find/map/filter/query constructs, candidate-set literals.
- This distribution **validates the authority preference order** (runtime-only → extension → new syntax) for the core architecture and supports scheduling the query-surface ADR last.

## 5. ADR Boundary Proposal (D5)

Six-ADR set, ordered so identity is established first (it is the referent for everything else):

1. **ADR-A** Plugin Distribution, Manifest & Identity (resolves OQ-1: executor leaning = dedicated ADR, not an ADR-0100 category amendment)
2. **ADR-B** Capability & Trait Architecture (parallel-safe with ADR-C; guards ADR-0100 A5 no-resolver)
3. **ADR-C** Resource Architecture (node-owned, observation-federated; exposure explicitly excluded)
4. **ADR-D** Resolution–Selection–Admission Pipeline & Candidate Set Runtime Model (extends ratified ADR-0095/0096)
5. **ADR-E** Provenance, Trust & Integrity Surfaces (integration ADR; coupled to P-4 timing)
6. **ADR-F** Chord Query Surfaces & Collection Semantics (last; consumes stabilised runtime models)

## 6. ECOS-E Readiness Verdict (D7)

- **Formally unblocked**: ECOS-E dependencies (ECOS-D) are closed/ratified; no opening blocker exists.
- **Chartered mission can proceed**: Provider Expansion: Cognition & Memory is implementable against the ratified ADR-0095–0100 baseline now. P-6 versioning stubs are consumable (placeholder-quality; `chorais.natos.*` import seam flagged for reserved-domain sensitivity).
- **Principal risk**: ECOS-E…H provider expansion **without** the Plugin Architecture ADR risks baking in duplicate capability/registry mechanisms — the ADR-0001 founding anti-pattern precedent. Capability-vocabulary unification is a prerequisite for provider capability authoring.
- **Executor recommendation**: open ECOS-E and commission the ADR track **in parallel**; hold provider capability-authoring scope until ADR-B positions are set. Final posture is authority's.

## 7. Highest-Radius Items (from D3)

1. Selection policy precedence lattice — High across runtime/governance/replay (determinism depends on stable precedence).
2. Version-is-identity + name@version freeze — High across registry/runtime/persistence/replay; touches FB-3, discovery hardcoding, INV-1 uniqueness, boundary-adapter marker drop.
3. Candidate Set first-class type + query surfaces — High runtime; persistence/replay schema implications; XM8 byte-identity relevant if persisted sets enter certified surfaces.
4. Matching as a distinct pipeline stage — High runtime refactor of orchestration profile construction.
5. Trust classifier input extension — High trust-model change, Medium elsewhere.

## 8. What This Review Does Not Do

No ADR drafted. No architecture designed. No code changed. No capability promoted. No ECOS-E tranche opened. All outputs are evidence and impact assessment for authority decision.