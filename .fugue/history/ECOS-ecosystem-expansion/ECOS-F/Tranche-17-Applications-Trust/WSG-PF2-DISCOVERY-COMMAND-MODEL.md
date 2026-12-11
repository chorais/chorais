# WSG-PF2 — Discovery Command Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§5 command surfaces, §10 WSG-PF2) · ADDENDUM-01 (§3 command contracts) · ADDENDUM-02 (§2 behaviour contracts, §3 versioning) · ADDENDUM-03 (§4 queries, §5 filters, §6 grammar, §3 fixtures)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / programme record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%).

## 1. Command contracts of record

ADDENDUM-01 §3 and ADDENDUM-02 §2 define six behaviour contracts. These are service contracts, not
implementation requirements. Status against the realised runtime:

| Command | Purpose | Current surface | Status | Must-answer coverage today |
|---|---|---|---|---|
| `pathfinder discover` | Candidate knowledge relevant to a goal | `lattice discovery` (B-8) · `lattice discover` (DM-1) · SDK `Session.Discover` | **REALISED (class-scope)** — goal input not realised | Why found: per-stage chain trace + persisted discovery record (exercised). |
| `pathfinder traverse` | Move through relationship-connected knowledge | none | **PROPOSED** | gated on relationship traversal (WSG-PF3 §2). |
| `pathfinder explore` | Open-ended exploration of a region | none | **PROPOSED** | gated on traversal + seed semantics. |
| `pathfinder collections` | Collections as discovery boundaries | DM-8 accelerator (class-level) only | **PARTIAL** | class-level narrowing explained (exercised refusal); membership-level gated. |
| `pathfinder relationships` | Navigate relationship structures | none (B-9 can query FA-RELATIONSHIP rows) | **PARTIAL/PROPOSED** | relationship *query* possible via IA-04 WHERE on advertised fields; relationship *explanation* not realised. |
| `pathfinder explain` | Explain a discovery decision | `lattice explain` = address-resolution only; DM-1 chain trace = execution-plan view | **PARTIAL** | decision trace exists for discovery chains (exercised); session-ID-addressable explanation surface proposed. |

**Fact (SDK-M1/SDK-D1 of record):** discovery capabilities are **OUTCOME-B** (public SDK candidate,
realised via the executor seam: `Session.Dispatch(KindDiscovery)` / `Session.Discover`), not
OUTCOME-C service API. SDK-D3 records: "Future multi-consumer discovery service only if discovery
demand becomes cross-team (P5 posture)". No accepted finding reopened.

## 2. Surface classification per command (SP-6 application)

| Command | CLI | SDK | Service API | Determination |
|---|---|---|---|---|
| discover | REALISED | REALISED | deferred (AG-4/WS-S + cross-team gate) | Hybrid, per SP-6 maturity. |
| traverse | proposed | proposed (same executor seam once realised) | deferred | Hybrid by construction. |
| explore | proposed | proposed | deferred | Hybrid. |
| collections | partial (DM-8 flag) | partial (`DiscoverRequest` collection narrowing — `TestSDKDiscoverCollectionNarrowing` passes) | deferred | Hybrid. |
| relationships | proposed | proposed | deferred | Hybrid. |
| explain | partial (chain trace) | partial (Rendered trace) | deferred | Hybrid. |

## 3. Command model determination

Two structural options were evaluated:

- **(a) Subcommand family of the existing `lattice` binary** (`cmd/lattice`): Pathfinder operations
  join the flat dispatch alongside the existing `discovery`/`discover`/`query` surfaces. **No
  Makefile change** — `lattice` is already a `CMDS` entry; the standing instruction that new
  commands be added to the Makefile applies only to new `cmd/` binaries. This matches the
  RegistryHub precedent (registry operations live in `cmd/lattice/registry.go`).
- **(b) New `cmd/pathfinder` binary**: matches the per-service-binary precedent (`cmd/lattice-exchange`,
  `cmd/understanding`) but **requires a Makefile `CMDS` addition**.

**Determination of record:** Option (a) — a `pathfinder` command family inside `cmd/lattice`,
co-located with the already-realised discovery surfaces it would wrap and extend. Rationale: the
Pathfinder stewardship domain shares the discovery runtime seam (B-8/DM-1) with existing `lattice`
subcommands; a separate binary would imply a separate service runtime, which ADDENDUM-01 §10 warns
against (Pathfinder determines *how knowledge is found*, it does not become a second runtime).
Option (b) remains available to a future realisation commission if operator isolation demands it.

**Fact:** the six target command names do not collide with existing `lattice` subcommands except
`discover` (already realised, kept as-is; `pathfinder discover` would be the stewardship-family
alias surface over the same executor).

## 4. Query grammar determination (ADDENDUM-03 §6)

The Authority does not mandate syntax; every query must be representable as **Target · Goal ·
Filters · Scope · Traversal Parameters**. Determination:

| Concept | Realised grammar of record |
|---|---|
| Target | B-8 `scope.classes` (closed, ratified discovery scope set); IA-04 `FROM` classes. |
| Goal | **Not realised.** B-8's request key set is closed (`request`/`scope`/`materialisation`); unknown keys refuse typed (`E-UNKNOWN-FIELD`, exercised). Goal-oriented discovery is a proposed contract extension requiring request-document and capability-advertisement work. |
| Filters | Class scope + DM-8 collection accelerator (realised); IA-04 `WHERE` over register-declared fields (realised; `Fact Status`, `Canonical Confidence` verified in `internal/query/query_test.go` L197). Other dimensions: see §5. |
| Scope | DM-1 `-class` (repeatable) + `-collection` (narrows, never widens — exercised); SDK `DiscoverRequest` equivalents. |
| Traversal parameters | Not realised (no depth/path semantics in code). Proposed: depth bound + relationship filter, fail-closed. |

**Grammar rule of record:** extend the existing closed-key, fail-closed conventions (B-8 request
document, DM-1 flags, IA-04 clauses). No new free-form syntax is introduced; every new filter field
must be capability-advertised or it refuses typed — this is the existing IA-04 §18 discipline
(exercised: `Lifecycle=Draft` refuses because the field is not advertised for the queried class).

## 5. Filter corpus F-1..F-7 realisability (ADDENDUM-03 §5)

| Filter | Status | Basis |
|---|---|---|
| F-1 `collection=governance` | **REALISED (class-level)** / PROPOSED (membership-level) | DM-8 accelerator narrows scope classes, fail-closed (exercised refusal recorded); membership-level constraint gated on traversal/membership query realisation. |
| F-2 `relationship=supports` | **PROPOSED** | No relationship filter dimension exists in B-8 or DM-1. |
| F-3 `status=active` | **REALISED (query plane)** | IA-04 WHERE over register-declared fields; `"Fact Status"` verified in tests. |
| F-4 `origin=registry` | **PROPOSED** | Provenance is a StructuredRecord; B-9 compares scalars only — nested lineage filtering not supported (verified by code inspection; classified honestly rather than assumed). |
| F-5 `confidence-family=...` | **PARTIAL** | `Canonical Confidence` is queryable (test-verified); a family-identity field advertisement is unverified in the register — classified PARTIAL, not REALISED. |
| F-6 `perspective=...` | **PROPOSED** | No perspective filter dimension in discovery/query code; perspective vocabulary exists of record (PC-02; MPV corpora) but is not advertised as a queryable discovery field. |
| F-7 `lens=...` | **PROPOSED** | Lens corpus of record exists (LEN-R corpus; `lens-pathfinder` vocabulary) but no lens filter dimension is realised. |

## 6. Canonical queries Q-1..Q-5 status

| Query | Expectation | Status |
|---|---|---|
| Q-1 `discover goal="governance"` | Governance-relevant items with explanation | **Definition-complete; execution gated** — no goal input exists (Fact). Class-scope discovery over a governance fixture estate is exercisable today and was exercised (WSG-PF-E1). |
| Q-2 `discover goal="authority" collection="governance"` | Results constrained to collection scope | **Partial** — collection *class* narrowing exercised (fail-closed refusal when the accelerator exceeds scope); goal + membership constraint gated. |
| Q-3 `traverse from="assertion-X" depth=2` | Path + traversal reasoning | **Gated** — no traversal exists. |
| Q-4 `relationships target="assertion-X" relationship="contradicts"` | Conflict relationships returned | **Partial** — reachable today only as an IA-04 query over FA-RELATIONSHIP rows; no relationship-explanation surface. |
| Q-5 `explain session="PF-SESSION-ID"` | Rationale reconstructed | **Partial** — DM-1 chain trace renders the decision sequence for a live request (exercised); re-addressable session explanation gated. |

## 7. Fixture corpus encoding determination (ADDENDUM-03 §2-3)

Fixture **meaning** is adopted verbatim (PF-FIX-1 Governance / PF-FIX-2 Climate / PF-FIX-3 Health /
PF-FIX-4 Registry clusters). **Encoding determination of record:** YAML contract-class documents
consistent with the existing fixture pattern (`tests/fixtures/generated/fa-*.yaml`,
`tests/fixtures/discovery/`):

- Assertions as FA-ASSERTION records; relationships as FA-RELATIONSHIP records (Type =
  VocabularyReference — values drawn from the relationship vocabulary available to the contract, see
  WSG-PF3 §4); collections as FA-COLLECTION records with membership entries.
- **Fact (ADR-0125 constraint):** collection member classes are closed to FA-ASSERTION,
  FA-RELATIONSHIP, FA-ENGRAM — Perspectives, Lenses, Vocabulary entries, Understanding Events and
  Collections are never members. Fixture designs respect this.
- Seeding path: `lattice assertion|engram ... import` lifecycle commands plus generated fixtures.
  **Fact:** no `lattice collection create` subcommand exists; collection creation is via import —
  noted as an operator-ergonomics observation, not silently assumed away.

## 8. Versioning rules VR-1..VR-4 status (ADDENDUM-02 §3)

| Rule | Requirement | Available today (Fact) | Gap |
|---|---|---|---|
| VR-1 Discovery Sessions record Discovery Version / Runtime Version / Registry Revision | Registry Revision: **REALISED** — `discovery.RegisterRevision = 18` pinned and enforced (executor fails closed on mismatch); chain trace discloses `revision 18`; SDK `Session.Revision()` discloses estate revision. | Discovery Version and Runtime Version constants **do not exist** in code. |
| VR-2 Traversal Runs record Traversal Version / Relationship Interpretation Version | Nothing exists (no traversal). | Fully gated on traversal realisation. |
| VR-3 Collection Scopes record Collection Version / Scope Version | Envelope `revision` exists per stored document; no collection/scope version identity. | Gap. |
| VR-4 Explanations identify the generating version | Chain trace discloses register revision; no explanation-version identity. | Gap. |

**Determination:** VR compliance is a **realisation requirement of record** (new version identities
must be introduced through the contract/register discipline, not invented ad hoc). The register
revision pin — the only version identity of record — is already disclosed at every realised
discovery surface.

## 9. Compatibility assertion (ADDENDUM-02 §4, ADDENDUM-03 §9)

**Fact:** every realised Pathfinder-adjacent surface operates through the registry seam and the
certified store with pinned register revision; nothing in this package proposes new registry
meaning, rewritten registry meaning, or overridden registry meaning. Relationship *participation*
vocabulary must likewise remain registry/contract-driven (WSG-PF3 §4) — consistent with SDK-C3
(Vocabulary Gate) heritage on any future SDK-side facade.
