# ECOS-F:6:0 D-1 — Discovery Inventory Report

Establishment deliverable, produced under the ECOS-F:6:0 Discovery &
Query Establishment commission (S-1). Establishes the authoritative
B-8 inventory only: no implementation performed, no runtime surface
constructed, no provider or persistence contract modified, no Register
or layer-1 change, no governance authority created. Evidence-backed
only. Submitted for the ECOS-F:6:0 Disposition Review; no
self-acceptance occurs.

---

# 1. Basis

| Input | Locator |
|---|---|
| Approved charter, B-8 scope | `ECOS-F-6-charter-revision-package/ECOS-F-6-charter.md` §Discovery Behaviour (B-8); M4-1, M4-3 |
| Query & Discovery contract | `ECOS-F/implementation-architecture/IA-04-query-discovery-contract.md` (§1.2, §2, §3, §16) |
| Realised persistence | `lattice/internal/store` (`Store` interface; fs/sqlite/postgres providers; WP-04 envelope; ET-1/ET-2) |
| Consumed behaviours | `lattice/internal/behaviour` (visibility.go, trust.go); `lattice/internal/semantic` (Engine, CorpusView) |
| Exclusions | Charter E-1..E-12; commission E-1..E-10 |
| Inherited posture | Trust Never Cached; Visibility Evaluated At Access; B-12 non-mutation; Schema ≠ Governance |

Repository truth (2026-11-20, lattice `main` @ 0e618a9): the current
`Store` interface (`internal/store/store.go`) exposes
`Capabilities`/`Persist`/`Retrieve`/`Exists` only — there is no
enumeration operation today. Every runtime surface marked *planned*
below is therefore design-time designation under this establishment
baseline, to be realised only by a separately commissioned
implementation work unit. Nothing in this report constructs code.

# 2. Discovery Behaviour Inventory (B-8)

Every item carries Owner / Runtime Surface / Evidence Destination /
Acceptance Destination per S-1. "Planned" = designated by this
baseline; realisation deferred to serial-commissioned implementation
units.

| ID | Inventory Item | Owner | Runtime Surface | Evidence Destination | Acceptance Destination |
|---|---|---|---|---|---|
| B8-1 | Discovery document model — Discovery = Query (IA-04 §1.2): the shared query-document structure (FROM/USING/WHERE/SORT/LIMIT/AS, §2) with discovery target/cardinality semantics | ECOS-F:6 (B-8) | Planned: shared document model in the query realisation (see D-2, Q9-1); consumed by the discovery pipeline | Behavioural corpus (discovery fixtures, positive/negative/boundary/dark-path) at `tests/fixtures/generated/behaviour/`; unit tests | CP3-C1 (realisation completeness); CP3-C3 (corpus); ECOS-F:6 disposition reviews |
| B8-2 | Discovery pipeline stages — canonical stage chain: FROM search-space resolution → bounded enumeration (Scoped Read-Path Enumeration) → visibility gating → semantic evaluation → canonical ordering → result materialisation (IA-04 §15) | ECOS-F:6 (B-8) | Planned: discovery pipeline over the layer-2 substrate (`internal/semantic` Engine + `internal/behaviour` Runtime consumption) | Stage-by-stage behavioural fixtures + unit tests; traceability matrix | CP3-C1, CP3-C2; M4-1 |
| B8-3 | Discovery record round-trip — discovery records persist through realised persistence (`Store.Persist` validates via `internal/contract/gen`, sole validation authority) and are retrievable (`Store.Retrieve`; absence ET-2, stale-invalid ET-1) | ECOS-F:6 (B-8) | Realised store surface (unmodified); planned discovery-record path | Round-trip fixtures + provider-conformance tests (fresh roots, three providers) | CP3-C6; M4-1 |
| B8-4 | Visibility interaction — visibility-gated discovery: B-7 evaluated at discovery access (`VIS-EVAL-AT-ACCESS`); class-presence/resolution/ambiguity/mesh surfaces (`VIS-CLASS-*`) fail closed; ambiguity treated per VIS-CLASS-AMBIGUITY posture | ECOS-F:6 consuming B-7 (owner of B-7 logic: ECOS-F:5 realisation, `internal/behaviour/visibility.go`) | Planned: discovery gate consuming the realised visibility evaluation | Dark-path/ambiguity/fail-closed fixtures; governance-boundary evidence | CP3-C2, CP3-C7; M4-3, M4-4 |
| B8-5 | Trust posture interaction — computed trust consumed during evaluation context resolution with Trust Never Cached preserved: trust is evaluated at use within each discovery evaluation, never cached across evaluations | ECOS-F:6 consuming B-6 (B-6 logic: ECOS-F:5 realisation, `internal/behaviour/trust.go`) | Planned: evaluation-context consumption (USING, IA-04 §4) | Trust-posture fixtures (no-cache runtime-state verification per ECOS-F:5:3 pattern) | CP3-C2, CP3-C7; M4-3 |
| B8-6 | Semantic evaluation interaction — discovery evaluates realised records through the layer-2 substrate (`internal/semantic` Engine over `CorpusView`) without migrating any governance authority | ECOS-F:6 consuming B-1 substrate (ECOS-F:5 realisation) | Planned: pipeline stage over the realised Engine | Evaluation-outcome fixtures; boundary evidence vs G-7 amendment act | CP3-C2, CP3-C4; M4-1 |
| B8-7 | Canonical ordering — deterministic canonical ordering of discovery results, satisfied within evaluation (not via store indexing, E-4/OP-4) | ECOS-F:6 (B-8) | Planned: ordering stage in evaluation | Determinism fixtures (repeated-execution stability) | CP3-C2, CP3-C5; M4-4 |
| B8-8 | Registry discovery mode — same query-document model against registry-shaped records (IA-04 §16: key/namespace/version/author/category filters; no payload semantics); mesh/federation execution excluded (IA-04 non-goals; IA-09; E-6); `VIS-CLASS-MESH` fail-closed posture preserved | ECOS-F:6 (B-8) | Planned: registry-mode evaluation surface | Registry-mode fixtures (positive/negative); mesh fail-closed dark-path | CP3-C1, CP3-C2 |
| B8-9 | Non-mutation boundary — discovery never mutates persisted state (B-12 preserved): enumeration read-only; discovery-record persistence is the sole write path and only through the realised validated `Persist` | ECOS-F:6 consuming B-12 (ECOS-F:5 realisation) | Planned: read-only pipeline + write only via realised `Persist` | Non-mutation fixtures; governance-boundary evidence | CP3-C7; M4-3 |
| B8-10 | Execution scope — local/single-node discovery only; distributed discovery execution excluded → ECOS-F:9 (E-5; charter E-5) | ECOS-F:6 (B-8), routing only | Not constructed this tranche | Routing record (this item) | ECOS-F:9 successor routing; AC-10/AC-11 posture |

# 3. Certification Obligations Arising

- Every item above feeds CP3-C1 (realisation completeness — no
  behaviour accepted by assumption) and CP3-C3 (corpus, traceability).
- Items B8-4..B8-7, B8-9 additionally feed CP3-C2 (semantic
  correctness), CP3-C4 (layer-boundary integrity), CP3-C7
  (runtime-governance evidence: no grant paths; Trust Never Cached;
  Visibility Evaluated At Access).
- Item B8-3 additionally feeds CP3-C6 (persistence, provider and
  restart stability — three-way provider equivalence and SD-1 restart
  wherever store read semantics change; mandatory, never assumed).
- Item B8-10 is a routing/positioning item: its acceptance is the
  recorded exclusion, verified at CP3-C1 reconciliation.

# 4. Inventory Completeness Statement

All B-8 surfaces identified by the approved charter (§Discovery
Behaviour (B-8); M4-1; M4-3) are inventoried above; no discovery
behaviour remains unitemised; no item lacks an owner, a runtime-surface
designation, an evidence destination and an acceptance destination.
No implementation inference is required by a later work unit beyond
realising the designated surfaces.

End of D-1.
