# AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 — Pathfinder Service Realisation (Phase-2) — ALL DELIVERABLES

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 · ADDENDUM-01 (Phase Plan, Evidence Requirements, Exit Criteria & Pathfinder Command Contracts) · ADDENDUM-02 (Validation Corpus, Command Contracts, Versioning & Failure Semantics) · ADDENDUM-03 (Validation Fixtures, Query Grammar & Error Contract) · ADDENDUM-04 (Query Plans, Filter Composition, Expected Results & Developer Diagnostics)
> Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Acts of record: commission + four addenda filed verbatim at `ECOS-F/AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02{,-ADDENDUM-01,-ADDENDUM-02,-ADDENDUM-03,-ADDENDUM-04}.md`.

## Realisation summary

Phase-2 tested whether the accepted RegistryHub Stewardship Service Pattern (SP-1..SP-6) generalises
beyond the registry domain. Determination of record: **the pattern is REUSABLE and TRANSFERABLE —
SP-1..SP-6 dispositioned ACCEPTED with zero deviations** (WSG-PF6). The Pathfinder stewardship
boundary is explicit and distinct from RegistryHub, Synthesis and Governance (WSG-PF1). Discovery
beneath Pathfinder is real, exercised and governed: B-8 executor, DM-1 six-stage governed chain with
monotonic narrowing and full chain-trace replay artefacts, SDK CLI-parity, cross-provider
byte-determinism (filesystem/SQLite/PostgreSQL corpus), fail-closed refusals, and a no-result
contract honoured as valid completion. Discovery Influence and Relationship Influence are classified
of record as **NOT ESTABLISHED** — SR-2 maintained, no silent promotion (WSG-PF5); CF-LRV2-1/2
remain ACTIVE, destinationed to Pathfinder realisation via the PF-DI/PF-RI differentials. A
nine-item realisation-gap register (WSG-PF7 §2) defines the mandatory scope of a future Pathfinder
Realisation Commission. Recommended posture: Phase-2 definition/assessment COMPLETE; full
COMPLETE · ACCEPTED attaches upon realisation, mirroring the Phase-1 `registry resolve` precedent.

## Deliverables of record

| ID | Deliverable | File |
|---|---|---|
| WSG-PF1 | Pathfinder Service Inventory | `WSG-PF1-PATHFINDER-SERVICE-INVENTORY.md` |
| WSG-PF2 | Discovery Command Model | `WSG-PF2-DISCOVERY-COMMAND-MODEL.md` |
| WSG-PF3 | Traversal & Topology Analysis | `WSG-PF3-TRAVERSAL-AND-TOPOLOGY-ANALYSIS.md` |
| WSG-PF4 | Pathfinder Scaling Analysis | `WSG-PF4-PATHFINDER-SCALING-ANALYSIS.md` |
| WSG-PF5 | Discovery Influence Review | `WSG-PF5-DISCOVERY-INFLUENCE-REVIEW.md` |
| WSG-PF6 | Stewardship Pattern Assessment | `WSG-PF6-STEWARDSHIP-PATTERN-ASSESSMENT.md` |
| WSG-PF7 | Pathfinder Determination Report | `WSG-PF7-PATHFINDER-DETERMINATION-REPORT.md` |
| PF-E1..E3 | Discovery / Traversal / Failure Evidence Matrices | `WSG-PF-E1-3-EVIDENCE-MATRICES.md` |


---

# WSG-PF1 — Pathfinder Service Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§3 stewardship definition, §4 responsibilities, §10 WSG-PF1) · ADDENDUM-01 (§2 PF-P1 responsibility mapping)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / programme record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~88%).

## 1. Stewardship boundary of record

Per commission §3, Pathfinder is responsible for:

- **Discovery** — identifying candidate knowledge relevant to a goal.
- **Navigation** — orientation within the knowledge fabric.
- **Traversal** — movement through relationship-connected knowledge.
- **Path Finding** — producing explainable paths through that structure.
- **Collection Exploration** — using collections as discovery boundaries.
- **Knowledge Location** — resolving where knowledge lives and how it was found.

Per commission §3, Pathfinder is **not** responsible for:

- **Understanding Formation** — owned by Synthesis (WSG-S4).
- **Governance Decisions** — owned by the Governance Framework (WSG-S7).
- **Registry Stewardship** — owned by RegistryHub (WSG-S6) and, above it, the Registry authority estate (ADR-0151..0159).

**Fact (naming model of record):** "Pathfinder finds knowledge… does not create knowledge"
(`AUTHORITY-ECOS-F-16-GOVERNANCE-REALIGNMENT-01-ADDENDUM-02.md`, §5). No Pathfinder surface may
create, modify or interpret meaning; it may only locate, order, constrain and explain.

## 2. Distinctness determinations (AC-WSG-PF8/9/10 groundwork)

| Against | Distinction of record | Evidence |
|---|---|---|
| RegistryHub | RegistryHub stewards **meaning lookup** (registry families, resolution, validation); Pathfinder stewards **knowledge discovery** (candidates, traversal, explanation). RegistryHub resolves *what a thing is*; Pathfinder finds *what exists and why it was found*. | Phase-1 determination of record; commission §13. |
| Synthesis | Synthesis forms understanding (perspective conditioning, lens execution, composition); Pathfinder supplies candidates to that formation but never forms it. The designation handoff (DM-1 stage 5) is the boundary: Pathfinder renders provenance, Synthesis consumes. | WSG-D1 row 3; DM-1 chain stage `DESIGNATION-HANDOFF` (exercised, WSG-PF3 §1). |
| Governance | Governance decides (review/challenge/approval); Pathfinder consults governance (authority consultation per scope class, B-7 visibility) and reports denials content-free, but never decides. | Exercised chain trace: `authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)`. |

## 3. Responsibility realisation inventory

Six minimum responsibilities (commission §4) against the realised runtime:

| # | Responsibility | Status | Realised surface (Fact) |
|---|---|---|---|
| R1 | Discovery Sessions | **REALISED (structural)** | `lattice discovery` — B-8 executor (`internal/discovery`, dispatch `cmd/lattice/main.go` L129); persisted FD-DISCOVERY-RESULT-RECORDS with request identity, SHA-256, ordering digest, round-trip verification. `lattice discover` — DM-1 chain (`internal/addressing/chain.go`) with session identity default `discover-<UTC timestamp>`. SDK: `Session.Discover` (`sdk/executors.go` L144), byte-identical rendered trace. |
| R2 | Path Traversal | **NOT REALISED — proposed** | No traversal walk exists in `cmd/`, `internal/`, or `sdk/` (verified absence; traversal exists today only as lens vocabulary, e.g. `lens-pathfinder` terms in `cmd/lrv/main.go:1642`). Model of record defined in WSG-PF3 §2. |
| R3 | Collection Traversal | **PARTIAL** | Class-level: DM-8 collection accelerator narrows scope classes, fail-closed (exercised refusal recorded in WSG-PF3 §6). Membership-level constraint (records *inside* Collection Y): not realised. Collection behaviour B-4 (membership/parent/split/merge) is realised internally; no `lattice collection` lifecycle subcommand exists (verified absence). |
| R4 | Relationship Traversal | **NOT REALISED — proposed** | FA-RELATIONSHIP contract and acceptance ladder are realised (`internal/contract/gen/latticecontracts_gen.go` L1072-1082; `internal/behaviour/relationship.go`); the aggregate carries Incoming/Outgoing Relationship References, but no code walks them. |
| R5 | Discovery Queries | **REALISED (class-scope)** | B-8 request document (`request` / `scope.classes` / `materialisation` — closed key set, fail-closed); DM-1 flags (`-class` repeatable, `-collection` accelerator, `-id`); B-9 IA-04 query (`lattice query`) with register-declared WHERE fields. Goal-oriented discovery and filter dimensions beyond class scope: proposed (WSG-PF2 §4-5). |
| R6 | Discovery Explanations | **PARTIAL** | DM-1 `ChainTrace.Render()` renders a full per-stage execution-plan trace (exercised; WSG-PF3 §8); SDK `DiscoverResult.Rendered` is byte-identical. `lattice explain` exists but is an **address-resolution** explanation (`operatorAddressCommand`, `cmd/lattice/main.go` L77), not a discovery explanation. A dedicated discovery-explanation surface (Q-5 `pathfinder explain`): proposed. |

**Alignment with WSG-D3 status of record:** Discovery REALISED · Navigation PARTIAL · Path Analysis
PROPOSED · Collection Traversal PROPOSED — consistent with the inventory above; no accepted finding
reopened.

## 4. Existing surface inventory (facts)

- **CLI (`cmd/lattice`):** `discovery` (B-8 executor dispatch), `discover` (DM-1 chain operator), `query` (B-9 IA-04), `explain` (address resolution only).
- **SDK (`sdk/`):** `Session.Discover` (mirrors CLI; `DefaultDiscoveryScope` = FA-ASSERTION, FA-COLLECTION, FA-ENGRAM, FA-RELATIONSHIP), `Session.Dispatch`/`Session.Query` (raw B-8/B-9), `Session.Explain` (resolution trace).
- **Internal:** `internal/discovery` (B-8), `internal/addressing` (DM-1 chain, monotonic-narrowing property), `internal/query` (IA-04), `internal/behaviour` (B-4 collection, B-3 relationship), `internal/registryseam` (authority consultation, `RegisterRevision = 18`).
- **Corpus:** `internal/discovery/corpus_test.go` — ECOS-F:6:4 conformance gate over `tests/fixtures/discovery/` (28 fixtures), executed through the real B-8 executor on filesystem, SQLite and PostgreSQL with byte-determinism and non-mutation checks. **Fact:** all three suites pass at session time (`go test -count=1 ./internal/discovery/ ./internal/query/ ./sdk/` → ok).

## 5. Boundary assertion

**Fact:** no identifier named `pathfinder` exists in lattice code (only the lens-vocabulary string
`lens-pathfinder`, which is vocabulary data, not a surface). Pathfinder is therefore a **service
definition of record** in this package; every realised surface cited above already exists under its
stewardship responsibility, and every proposed surface is named in WSG-PF2 without inventing
stewardship.

**Assumption:** relationship-type vocabulary beyond the strategy vocabulary (`Supports`,
`Contradicts`) and lens vocabulary (`supports, contradicts, corroborates, challenges, derived-from`)
is not ratified as a closed register enum; WSG-PF3 §4 treats participation vocabulary as a
realisation requirement, not an assumption of record.

---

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

---

# WSG-PF3 — Traversal & Topology Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§8 knowledge topology questions PF-1..PF-5, §10 WSG-PF3) · ADDENDUM-02 (§8 failure semantics, §9 no-result) · ADDENDUM-03 (§7 error contract PF-E100..109, §8 no-result contract) · ADDENDUM-04 (§2 execution plan)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / programme record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~88%). All quoted CLI outputs below were executed this session against a throwaway filesystem estate (`/tmp/pf-exercise`); no repository file was modified.

## 1. PF-1 — What constitutes a discovery path? (REALISED)

A discovery path is the **DM-1 discovery chain**: six fixed stages with a checked monotonic-narrowing
property — `enumerated ≥ governed ≥ collected ≥ discovered ≥ designated ≥ resolved`
(`internal/addressing/chain.go`).

**Fact (exercised this session):** `lattice discover -provider filesystem -location estate -class FA-ASSERTION`
on an empty estate renders the full path and completes:

```
DISCOVERY CHAIN — request discover-20261210T231859.520496000
  scope: FA-ASSERTION
  STAGE GOVERNANCE-FILTER — in 0, out 0 — authority consultation per scope class plus pre-discovery B-7 visibility evaluation
    authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)
  STAGE COLLECTION-FILTER — in 0, out 0 — declared class subset narrowing the governed candidate set (DM-8 accelerator)
  STAGE DISCOVERY — in 0, out 0 — delegation to the real B-8 discovery executor over the effective scope
    discovery record FD-DISCOVERY-RESULT-RECORDS/discover-20261210T231859.520496000
  STAGE RANKED-CANDIDATES — in 0, out 0 — canonical result set (Result References + ordering digest)
  STAGE DESIGNATION-HANDOFF — in 0, out 0 — candidate provenance rendered into designated canonical object addresses
  STAGE REFERENCE-RESOLUTION — in 0, out 0 — designated addresses resolved (authority, lookup, revalidation, B-7)
  NARROWING: enumerated 0 > governed 0 > collected 0 > discovered 0 > designated 0 > resolved 0 (monotonic true)
  DISCOVER: DONE (DM-1 chain executed and its discovery record persisted)
```

Path evidence of record = the persisted discovery record (`FD-DISCOVERY-RESULT-RECORDS/<request>`,
record SHA-256, ordering digest, round-trip verification) plus the rendered chain trace.

## 2. PF-2 — What constitutes a traversal? (PROPOSED — not realised)

**Fact:** no relationship graph walk exists in `cmd/`, `internal/` or `sdk/` (verified absence; the
only graph-like walks are the collection-parent cycle walk and the fidelity integrity walk — neither
is relationship-semantic traversal). Traversal exists today only as lens vocabulary
(`lens-pathfinder` terms; `lens-synaptic`/`lens-relationship` vocabulary listing
`supports, contradicts, corroborates, challenges, derived-from`).

**Traversal model of record (definition):** a traversal is a **depth-bounded walk over
FA-RELATIONSHIP participants**, using the aggregate Incoming/Outgoing Relationship References
(`FA-RELATIONSHIP-AGGREGATE`, contract L1096-1103), where each hop is admissible only if:

1. both participant endpoints resolve and pass the B-7 visibility gate;
2. the relationship's Acceptance State and the traversal's relationship filter admit the hop;
3. the relationship Type participates in traversal per the participation vocabulary (§4);
4. the depth bound has not been reached — exhaustion produces a **valid completed traversal** (a
   dead end, §3), never a silent truncation.

Every hop must be explainable ("why did traversal continue?") and replayable. Traversal writes
nothing; traversal runs are Tier-3 (regenerable) consistent with WSG-D1 row 3.

## 3. PF-3 — What constitutes a dead end?

A dead end is a traversal state in which **no admissible outgoing hop exists within the declared
constraints** (depth exhausted, filter admits nothing, or no participating relationships). A dead
end is a **valid completion** (ADDENDUM-02 §9; ADDENDUM-04 NR-3: "Traversal Completed · No Further
Paths · Explanation") — not a failure. The no-result contract below (§7) carries the same doctrine
and is already exercised on the discovery plane.

## 4. PF-4 — What relationship types participate in traversal?

**Fact:** FA-RELATIONSHIP `Type` is a **VocabularyReference** — not a closed enum in the register
(`internal/contract/gen/latticecontracts_gen.go` L1072-1082). Type vocabularies present in code:

- Understanding-strategy vocabulary: `RelationshipTypes: []string{"Supports", "Contradicts"}`
  (`cmd/lattice/understand.go` L229, `cmd/lrv/main.go` L1159).
- Lens vocabulary (lowercase, vocabulary data only): `supports, contradicts, corroborates,
  challenges, derived-from` (`cmd/lrv/main.go` L1646-1647).
- The ADDENDUM-01 §3 output classes name five classes: Supports · Contradicts · Corroborates ·
  Derives · Challenges.

**Determination of record:** the traversal participation set **must be registry/contract-driven** —
never invented by Pathfinder (ADDENDUM-02 §4; ADDENDUM-03 §9; SDK-C3 Vocabulary Gate heritage).
Because no closed participation enum is ratified in the register, the exact participation vocabulary
is a **realisation requirement of record** (contract/register work), not something this assessment
may assume. Title-case `Corroborates`/`Derives`/`Challenges` do not occur in Go code today (Fact);
alignment between the ADDENDUM-01 output classes and the ratified vocabulary is part of that
requirement.

## 5. PF-5 — How should collections influence traversal?

- **Class-level (REALISED):** the DM-8 accelerator narrows the *scope classes* of the chain — "the
  accelerator narrows, never widens". Exercised refusal when violated:
  `DISCOVER: FAIL (chain): chain: collection filter class GOVERNANCE is outside the requested scope; the accelerator narrows, never widens (DM-8)` (exit 1).
- **Membership-level (PROPOSED):** collection membership is B-4 behaviour (`Manual`, `Rule Derived`,
  `Query Derived`, `Hybrid`; member classes closed to FA-ASSERTION/FA-RELATIONSHIP/FA-ENGRAM per
  ADR-0125). Membership-constrained traversal (walk only members of Collection Y) is proposed and
  gated on traversal realisation; it must fail closed on unknown collections (PF-E100).

## 6. Error contract PF-E100..E109 mapping (ADDENDUM-03 §7)

Silent failure is prohibited — and the runtime's existing discipline already refuses silently in no
case. Mapping of record:

| Code | Meaning | Existing mechanism | Status |
|---|---|---|---|
| PF-E100 Unknown Collection | structured failure | DM-8 narrowing refusal (class-level, exercised); membership-level gated | **REALISED (class-level)** |
| PF-E101 Unknown Relationship | structured failure | no relationship surface yet | PROPOSED |
| PF-E102 Unknown Assertion | structured failure | resolution path: `NOT FOUND` terminal in `Session.Explain` / `NODE: FAIL (show) — node %q does not exist... (DT-6)` | REALISED (resolution plane) |
| PF-E103 Traversal Failure | typed error, context preserved | gated on traversal | PROPOSED |
| PF-E104 Invalid Filter | typed error + filter explanation | **EXERCISED**: `ET-1 query [E-UNKNOWN-FIELD] (NonexistentField): field NonexistentField is outside the IA-04 §18 capability advertisement...` (exit 1); also `Lifecycle=Draft` unadvertised-field refusal | REALISED |
| PF-E105 Invalid Query | typed error + query explanation | **EXERCISED**: `ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key): request key bogus_key is outside the closed B-8 request key set (IA-04 query documents belong to B-9, ECOS-F:6:3)` (exit 1) | REALISED |
| PF-E106 Unsupported Query Combination | typed error | closed-key-set refusals generalise; combination-level codes proposed | PARTIAL |
| PF-E107 Scope Violation | typed error + scope explanation | **EXERCISED**: out-of-scope discovery request → content-free denial record persisted, `denial: true` + `denial_reason: request scope contains classes outside the ratified discovery scope set (ECOS-F:6 Scoped Read-Path Enumeration); no content evaluated...` | REALISED |
| PF-E108 Governance Refusal | typed error + governance record | B-7 visibility gate + authority consultation (regime RG-1); content-free denial records | REALISED (discovery plane) |
| PF-E109 Replay Failure | typed error + replay context | replay classification exists at exchange level (`ReplayReference`); discovery-level replay-failure classification proposed | PARTIAL |

**Classification discipline (Fact):** failures classify through the typed store error mechanism —
`store.Error` classes ET-1 (structural, governed refusal, no estate effect) and ET-2 (honest
degradation), sentinels and classifiers `IsET1`/`IsET2`, with CLI banners such as
`LATTICE: FAIL (dispatch discovery)` / `DISCOVER: FAIL (chain)`. Dedicated PF-E10x codes would be a
naming/classification layer over this existing discipline — a realisation detail, not a new
mechanism.

## 7. No-result contract (ADDENDUM-03 §8) — EXERCISED

**Fact (exercised this session, NR-1 zero matches):** in-scope discovery over an empty estate
completes successfully:

```
LATTICE: discovery
kind: discovery
request: pf-nr1-zero
record_ref: FD-DISCOVERY-RESULT-RECORDS/pf-nr1-zero
record_sha256: 399d76c5...
round_trip_verified: true
enumerated: 0 ... results: 0
ordering_digest: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855
exit=0
```

Zero results is a valid completion with persisted, digest-verified, replayable evidence — Search
Completed · No Matching Results · Explanation (the outcome is fully deterministic and the empty-set
ordering digest is the SHA-256 of the empty input). **Fact (query plane):** `from: [FA-ASSERTION]`
over the empty estate returns `count: 0`, `results: []`, exit 0. NR-2 (valid collection, no matches)
is exercisable at class level; NR-3 (traversal dead end) is gated on traversal realisation.

## 8. Execution plan requirement (ADDENDUM-04 §2) — REALISED for discovery

**Fact:** the DM-1 `ChainTrace.Render()` already emits the EP-1..EP-4 structure for every chain
request: request context (goal/scope equivalent: scope classes, accelerator), candidate set with
per-stage in/out counts (`STAGE ... — in N, out M`), traversal/filter decisions (governance
admission, DM-8 retention, per-stage authority consultation), and final output (result references,
ordering digest, narrowing invariant). The SDK `DiscoverResult.Rendered` trace is byte-identical.

This satisfies the plan-as-explanation-layer doctrine for the realised discovery plane: the plan is
a view over the executed chain, not a replay replacement — the replayable artefact of record remains
the persisted discovery record + digest. Traversal-level plan views (EP-3 path accepted/rejected/
truncated) are gated on traversal realisation.

**Compatibility note (Fact):** the discovery corpus seeds pin register revision 13 while the
executor pins 18 — a known corpus/executor tension recorded here as an observation for the
determination report (re-derivation event posture), not silently resolved.

---

# WSG-PF4 — Pathfinder Scaling Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§9 scaling questions, §10 WSG-PF4) · ADDENDUM-01 (§2 PF-P3) · ADDENDUM-01 SP-2 posture
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). Accepted WSG-D1/WSG-D2 findings are treated as authoritative and are not reopened.

## 1. Posture of record (accepted, not reopened)

**Fact (WSG-D1 row 3, accepted):** Pathfinder is the *cleanest independent scaling* candidate in the
stewardship family — very high read intensity, low write intensity (session/candidate writes only),
Tier-3/Tier-4 state (discovery results are optional-persistence and regenerable per F:12 §4 Tier 3),
**independently scalable** (discovery placement is node-capability driven, F:10 §12), and **low
dependency risk** (Pathfinder depends on Lattice/Synaptic/Synthesis reads; nothing depends on
Pathfinder for integrity).

**Fact (WSG-D2, accepted):** dissemination occurs at the exchange/locality boundary, never in the
authoritative store; read-heavy services scale independently via replication + caches + subscription
delivery; Pathfinder is capability-placed and stateless-friendly; discovery caches and hydrated
collections/perspectives are disseminated store classes.

## 2. Scaling questions answered

| Question | Determination | Evidence |
|---|---|---|
| Many Readers | **Scale independently — no coordination.** Discovery is a deterministic read over the estate; identical inputs produce byte-identical outcomes cross-provider. | Corpus conformance: `internal/discovery/corpus_test.go` executes the real B-8 executor on filesystem, SQLite and PostgreSQL with byte-determinism and non-mutation checks (Fact; all green at session time). SP-2 satisfied. |
| Many Traversals | **Scale independently, bounded.** Traversals are read-only walks over immutable relationship records; Tier-3 regenerable; parallel traversals require no mutual exclusion. Depth bounds (WSG-PF3 §2) keep per-traversal cost bounded. | Inference from realised store semantics (immutable certified records) + proposed traversal model. Gated on traversal realisation. |
| Long Traversals | **Require depth/constraint bounds as a stewardship rule, not a performance hope.** Unbounded walks are refused by design: depth is a required parameter of the traversal contract of record. | Definition of record (WSG-PF3 §2 condition 4). |
| Cross-Collection Traversals | **Class-level: realised and stateless. Membership-level: gated.** DM-8 accelerator narrowing is fail-closed (exercised); membership walking must resolve collection membership through B-4 and refuse unknown collections (PF-E100). | Exercised DM-8 refusal; B-4 membership behaviour (Fact). |
| Cross-Service Traversals | **Permitted only through revision-disclosed dissemination.** A Pathfinder node consuming a disseminated copy must disclose its revision position (SP-4); the authority consultation already pins and discloses register revision (`mode class, revision 18, regime RG-1` — exercised trace). Stale copies refuse, never silently serve — the RegistryHub SR-3 posture carries over. | Exercised chain trace; SP-4; Phase-1 determination of record. |

## 3. Constraint assessment (commission §9)

| Constraint class | Finding |
|---|---|
| Governance | **Consultation per scope class is mandatory** (realised: GOVERNANCE-FILTER stage consults authority per class, B-7 visibility pre-evaluation). Scaling readers does not scale governance load per-read beyond class-level consultations, which are registry-seam lookups. Write-path governance coupling is not applicable — Pathfinder writes only its own Tier-3 result records through the certified, admission-wrapped store. |
| Storage | **All three realised providers already serve discovery** (corpus test on filesystem/SQLite/Postgres). Store choice remains a responsibility-context decision (Phase-1 doctrine; Postgres Everywhere explicitly rejected). Discovery result records are Tier-3: droppable, regenerable. |
| Latency | Bounded enumeration in canonical class order with monotonic narrowing; the chain's narrowing invariant gives an upper bound on work per stage. Long traversals bounded by depth (§2). No unbounded scans exist in the realised plane. |
| Stewardship | The naming model bounds ambition: Pathfinder finds, never creates — no scaling path can turn discovery load into meaning mutation. |

## 4. Scaling posture of record

Mirroring the accepted RegistryHub posture (SERVICE-REALISATION-01-DISPOSITION-01 §5):

- **Readers = Scale Independently** — stateless read plane, register-revision-consistent by
  construction; discovery results Tier-3/regenerable; caches permissible as disseminated,
  revision-disclosed copies that never become authority.
- **Session/candidate writes = Governance Coupled** — discovery record persistence flows through
  the certified store (admission-wrapped); designation handoff renders provenance for downstream
  governance consumption; Pathfinder performs no ungoverned writes.

**Fact (SP-2 evidence, exercised):** `lattice discover` and `lattice discovery` over an empty estate
complete with zero mutations beyond the Tier-3 discovery record; `round_trip_verified: true`;
ordering digest stable (`e3b0c442...` empty-set digest).

**Assumption:** quantitative latency/throughput characterisation is out of scope for this
definition-phase assessment; no benchmark was executed. The scaling determinations above are
architectural, consistent with WSG-D1/WSG-D2, and do not reopen accepted findings.

---

# WSG-PF5 — Discovery Influence Review

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§7 Discovery Plane Assessment, §10 WSG-PF5) · ADDENDUM-01 (§6 PF-I1/PF-I2) · ADDENDUM-02 (§6 PF-DI1/DI2, §7 PF-RI1/RI2)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). Accepted LRV2 findings are treated as authoritative and are not reopened; this review resolves their destination, not their verdicts.

## 1. Lineage of record — the SR-2 findings

**Fact (accepted record):** the findings this review addresses originate in the LRV2 Coverage
Enrichment programme, disposition `AUTHORITY-ECOS-F-16-LRV2-COVERAGE-ENRICHMENT-02-DISPOSITION-01`
(and its ADDENDUM-01). The accepted finding was, verbatim in substance:

> The Lens Pattern exists, but only twice.

The two instances identified were:

| Instance | Structure | Execution | Influence |
|---|---|---|---|
| Discovery / Pathfinder Runtime | ✓ | ✓ Executed | **Uncertain** |
| Relationship Behaviour | ✓ | ✓ Executed | **Uncertain** |

**Fact (accepted register):** both were recorded in the LRV2 register of record
(`.fugue/work/tranche-candidates/ECOS-F-16/LRV2/SA-D3-structurally-only-capability-register.md`)
with the pattern **Structure ✓ / Execution ✓ / Influence ?**, citing source evidence:

- **SA-D3 SO-1:** "discovery is proven to *execute*, not proven to *influence understanding*".
- **SA-D3 SO-2:** "relationships are recorded and carried, influence-on-formation unproven".

**Fact (accepted constraint):** the disposition explicitly recorded that these findings
**"shall not be silently promoted to SR-1"** — i.e. no influence claim may be accepted without
differential evidence.

**Fact (routing superseded):** the Tranche-17 DECOR routed CF-LRV2-1 (Discovery Influence
Differential) and CF-LRV2-2 (Relationship Influence Differential) to future LRV2 work. This
commission (SERVICE-REALISATION-02, ADDENDUM-01 §6, ADDENDUM-02 §6–7) explicitly supersedes that
routing for these two items: they are now **first-class Pathfinder acceptance gates** (PF-I1,
PF-I2), resolution destinationed to Pathfinder realisation.

**Terminology note (Fact):** "SR-2" is used in the accepted records with two distinct senses — the
RegistryHub scaling question 2 and the LRV2 capability register classification. Throughout this
deliverable, **SR-2 means the LRV2 classification**: *Structurally realised, operationally
executed, influence uncertain*. The surrounding PF-I1/PF-I2 wording of the commission proves this
sense is intended.

## 2. PF-I1 — Discovery Influence classification

Commission question (ADDENDUM-01 §6): *Does discovery merely locate knowledge, or does discovery
influence understanding?*

### 2.1 Structural evidence — PRESENT

**Fact:** discovery is structurally coupled into the downstream understanding formation path:

- **B-8 discovery executor** (`internal/discovery`) with a closed request key set
  (`request` / `scope.classes` / `materialisation`) — exercised this session.
- **DM-1 discovery chain** (`internal/addressing/chain.go`): six stages — GOVERNANCE-FILTER →
  COLLECTION-FILTER → DISCOVERY → RANKED-CANDIDATES → **DESIGNATION-HANDOFF** →
  REFERENCE-RESOLUTION — with checked monotonic narrowing. The DESIGNATION-HANDOFF stage is the
  structural seam through which discovery output feeds candidate designation downstream: discovery
  output is not a terminal artefact, it is an input to formation.
- **SDK `Session.Discover`** (`sdk/executors.go`) with byte-identical `Rendered` trace and CLI/SDK
  parity tests passing (`TestSDKDiscoverCLIParity`, `TestSDKDiscoverCollectionNarrowing`).

**Inference:** structurally, discovery *can* influence understanding — the handoff seam exists and
the chain contract guarantees that what reaches designation has passed governance and collection
filtering. The pipeline is wired for influence.

### 2.2 Operational evidence — PRESENT

**Fact:** discovery is proven to execute, deterministically, at operational grade:

- `internal/discovery/corpus_test.go`: 28 fixtures, B-8 executed on filesystem, SQLite and
  PostgreSQL, byte-determinism and non-mutation checks — all green at session time.
- Session exercise against a throwaway estate (`/tmp/pf-exercise`): zero-result discovery returned
  a persisted, round-trip-verified record with empty-set ordering digest; DM-1 chain trace captured
  in full (WSG-PF3 §1).

### 2.3 Demonstrated influence — **NOT ESTABLISHED**

**Fact:** no accepted evidence demonstrates that *enabling* discovery changes *outcomes* of
understanding formation relative to *disabling* it. The accepted LRV2 register records exactly
this: SO-1 — execution proven, influence-on-formation unproven. No test, exercise or accepted
record in the programme compares understanding quality, candidate formation or governance
visibility with discovery enabled versus disabled.

**Determination (PF-I1):**

| Evidence class | Status |
|---|---|
| Structural | **PRESENT** |
| Operational | **PRESENT** |
| Demonstrated Influence | **NOT ESTABLISHED** |

**Verdict: SR-2 maintained.** Discovery remains *executed but influence-unproven*. It is not
promoted to SR-1, and it is not demoted: the structural and operational legs are real.

## 3. PF-I2 — Relationship Influence classification

Commission question (ADDENDUM-01 §6): *Do relationships merely connect knowledge, or do
relationships shape understanding?*

### 3.1 Structural evidence — PRESENT

**Fact:** relationships are structurally first-class:

- **FA-RELATIONSHIP** contract class with `Type` as a `VocabularyReference` (not a closed enum) —
  `internal/contract/gen/latticecontracts_gen.go` L1072–1082.
- Relationship aggregate carries **Incoming/Outgoing Relationship References**.
- **Relationship acceptance ladder** exists in `internal/behaviour/relationship.go`.
- **Strategy vocabulary** realised in understanding: `{"Supports","Contradicts"}`
  (`cmd/lattice/understand.go` L229); **lens vocabulary** realised in the reference runtime:
  `{supports, contradicts, corroborates, challenges, derived-from}` (`cmd/lrv/main.go` L1646).

**Fact (vocabulary asymmetry):** `Corroborates`, `Derives`, `Challenges` (title-case) are absent
from Go code vocabularies; `derived-from` appears only as lens vocabulary. The participation
vocabulary for traversal is therefore **not yet ratified as a closed set** — recorded as a
realisation requirement (WSG-PF3 §4), never to be invented by Pathfinder.

**Inference:** structurally, relationships *can* shape understanding — the understanding strategy
vocabulary consumes relationship types as inputs to reasoning, and the acceptance ladder gates what
relationships may participate.

### 3.2 Operational evidence — PRESENT

**Fact:** relationship records are created, certified, queried and carried through the operational
runtime (FA-RELATIONSHIP is in the SDK `DefaultDiscoveryScope`; relationship records round-trip
through all three storage providers per corpus behaviour).

### 3.3 Demonstrated influence — **NOT ESTABLISHED**

**Fact:** no accepted evidence demonstrates that *relationship-aware* formation produces
*different* understanding than *relationship-blind* formation. SO-2 records exactly this: recorded
and carried, influence-on-formation unproven. No differential scenario exists in the accepted
evidence base.

**Determination (PF-I2):**

| Evidence class | Status |
|---|---|
| Structural | **PRESENT** |
| Operational | **PRESENT** |
| Demonstrated Influence | **NOT ESTABLISHED** |

**Verdict: SR-2 maintained.** Relationship behaviour remains *executed but influence-unproven*.

## 4. Differential scenarios — definitions of record

The commission (ADDENDUM-02 §6–7) requires the differential scenarios to be defined now and
executed at realisation. They are defined here as acceptance gates.

### 4.1 PF-DI1 / PF-DI2 — Discovery Influence Differential (resolves CF-LRV2-1)

| Scenario | Configuration |
|---|---|
| **PF-DI1** — Discovery Disabled | Identical formation workload with discovery contribution suppressed; formation proceeds from non-discovered inputs. |
| **PF-DI2** — Discovery Enabled | Identical formation workload with the DM-1 discovery chain feeding the designation handoff. |

**Comparison dimensions (per commission):**

| Dimension | Question |
|---|---|
| Understanding Quality | Does the formed understanding differ in accepted-quality terms? |
| Candidate Formation | Do the candidate sets entering designation differ? |
| Governance Visibility | Does governance see, and can it audit, what discovery contributed? |

**Executability requirement (Fact + Inference):** PF-DI1/DI2 cannot be executed against the
current realised surface set. The B-8 request key set is closed (`request`/`scope.classes`/
`materialisation`) — there is **no goal input, no text search, no filter dimensions** with which to
construct a meaningful differential workload, and no suppression switch is defined anywhere in the
runtime. Goal-oriented discovery and the filter dimensions (F-1..F-7) must be realised first.
**Inference:** the differential requires realisation of the Pathfinder command model of record
(WSG-PF2) before it can produce evidence.

### 4.2 PF-RI1 / PF-RI2 — Relationship Influence Differential (resolves CF-LRV2-2)

| Scenario | Configuration |
|---|---|
| **PF-RI1** — Relationship Blind | Formation/traversal workload executed with relationship knowledge excluded. |
| **PF-RI2** — Relationship Aware | Identical workload executed with relationship knowledge participating (traversal, strategy vocabulary, lens vocabulary). |

**Comparison dimensions (per commission):**

| Dimension | Question |
|---|---|
| Discovery | Do discovery results differ? |
| Traversal | Do traversal paths and dead-ends differ? |
| Understanding | Does the formed understanding differ? |

**Executability requirement (Fact + Inference):** PF-RI1/RI2 cannot be executed against current
surfaces either: **no traversal mechanism exists** in the operational runtime (only collection-
parent cycle walking and the fidelity walk; traversal exists as lens vocabulary only — WSG-PF3
§2), and no relationship-blind execution mode is defined. Relationship traversal must be realised
first; the blind-mode comparison must then be constructed as a governed scenario, not a code hack.

## 5. Non-promotion clause

**Determination of record (binding on this deliverable and all downstream work):**

1. **No influence verdict is fabricated.** PF-I1 and PF-I2 are classified exactly as the accepted
   LRV2 record classified them: Structure ✓ / Execution ✓ / Influence ?. Nothing in this review
   promotes either finding to SR-1, in keeping with the accepted prohibition on silent promotion.
2. **The differential is the acceptance gate.** CF-LRV2-1 and CF-LRV2-2 remain **ACTIVE** carry-
   forward items. Their resolution destination is hereby recorded as **Pathfinder realisation**:
   they may only close when PF-DI1/DI2 and PF-RI1/RI2 have been executed and their comparison
   dimensions assessed under governance.
3. **Pathfinder realisation inherits both items as mandatory exit gates**, alongside the command
   realisation register of WSG-PF7. A Pathfinder determination of COMPLETE · ACCEPTED at
   realisation time requires these differentials executed or explicitly re-destinationed by
   Authority act.
4. **Absence of influence evidence is itself recorded evidence.** The exercised zero-result and
   refusal behaviours (WSG-PF3 §6) demonstrate that discovery already explains its *presence* and
   *absence*; what remains unproven is its *effect*.

## 6. Summary of record

| Item | Structural | Operational | Demonstrated Influence | Verdict |
|---|---|---|---|---|
| PF-I1 Discovery Influence | PRESENT | PRESENT | **NOT ESTABLISHED** | SR-2 maintained |
| PF-I2 Relationship Influence | PRESENT | PRESENT | **NOT ESTABLISHED** | SR-2 maintained |

| Carry-forward | Status | Destination |
|---|---|---|
| CF-LRV2-1 Discovery Influence Differential | ACTIVE | Pathfinder realisation (PF-DI1/DI2) |
| CF-LRV2-2 Relationship Influence Differential | ACTIVE | Pathfinder realisation (PF-RI1/RI2) |

**Posture:** Determination complete at definition level. Execution of the differential scenarios
is a realisation-phase acceptance gate, not a gap in this review: this review was commissioned to
*classify* influence, and the classification of record is that influence is not yet established —
with the exact scenarios that would establish it now defined, gated and destinationed.

---

# WSG-PF6 — Stewardship Pattern Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§6 Application Of Service Pattern, §10 WSG-PF6) · ADDENDUM-01 (§2 PF-P1) · SERVICE-REALISATION-01-DISPOSITION-01 (§9 SP-1..SP-6)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). The six service-pattern invariants (SP-1..SP-6) are programme guidance elevated by Phase-1 disposition; each is dispositioned here exactly as the commission requires: **Accepted / Modified / Rejected**, with evidence and any deviation justification.

## 1. Scope of assessment

**Fact (accepted record):** the Phase-1 disposition
(`AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01` §9) elevated six service-pattern
invariants into programme guidance and directed that Pathfinder "shall explicitly disposition
SP-1..SP-6 and justify any deviation" before implementation. This deliverable performs that
disposition.

**Fact:** Pathfinder's stewardship responsibility of record (WSG-S3, accepted): Discovery,
Navigation, Path Analysis, Collection Traversal. The inventory (WSG-PF1) maps this to the realised
and proposed surface set; the pattern assessment below is performed against that mapping.

## 2. SP-1 — Stewardship Derivation

> Service boundaries derive from stewardship responsibilities.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact (WSG-S3, accepted):** Pathfinder's boundary derives from the stewardship domain
  *Pathfinder Stewardship* (Discovery / Navigation / Path Analysis / Collection Traversal) — not
  from a technical decomposition. The Phase-2 commission (§3) restates this: responsible for
  discovery, navigation, traversal, path finding, collection exploration, knowledge location; **and
  not** understanding formation (Synthesis), governance decisions (Governance), registry
  stewardship (RegistryHub).
- **Fact:** the naming model of record assigns every realised and proposed command to a stewardship
  owner before any surface decision (WSG-PF2 §2): `discover` → Pathfinder; `traverse`/`explore`/
  `collections`/`relationships`/`explain` → Pathfinder; `query`/`understand` remain Lattice/
  Synthesis-owned and are not absorbed into Pathfinder.
- **Fact:** the distinction determinations demanded by the commission (AC-WSG-PF8/9/10) are
  dischargeable precisely because the boundary derives from stewardship: Pathfinder ≠ Synthesis
  (locates vs forms), Pathfinder ≠ RegistryHub (finds vs serves meaning), Pathfinder ≠ Governance
  (explains its own decisions vs decides).

**Deviation justification:** none required — no deviation exists.

## 3. SP-2 — Stateless Read Plane

> Reading scales independently whenever possible.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact (exercised):** discovery over identical inputs produces **byte-identical outcomes across
  filesystem, SQLite and PostgreSQL** — `internal/discovery/corpus_test.go` (28 fixtures,
  byte-determinism + non-mutation checks, all green at session time). A read plane that is
  byte-deterministic cross-provider is stateless by construction.
- **Fact (WSG-D1 row 3, accepted, not reopened):** Pathfinder is independently scalable, very high
  read / low write, Tier-3 state — the "cleanest independent scaling" candidate in the family.
- **Fact (exercised):** zero-result discovery persists a regenerable Tier-3 record (round-trip
  verified, empty-set ordering digest) — reads never mutate the authoritative estate.
- **Fact (WSG-D2, accepted):** Pathfinder is capability-placed and stateless-friendly; discovery
  results are Tier-3/regenerable and belong to the disseminated store classes, not the
  authoritative store.
- **Inference:** session records are the only Pathfinder-authored state, and they are optional-
  persistence evidence artefacts — the read plane itself carries no authority.

**Deviation justification:** none required.

## 4. SP-3 — Governed Write Plane

> Writing remains coupled to governance.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact:** all Pathfinder session persistence flows through the certified, admission-wrapped
  store: the exercised zero-result discovery persisted its record with `round_trip_verified: true`
  through the same certified write path as every other record class. No Pathfinder surface writes
  outside admission.
- **Fact:** Pathfinder **never creates knowledge**. Discovery records what was found and why;
  assertions, relationships and engrams enter the estate only through governed import/persist
  surfaces owned by Lattice/Registry stewardship (SDK governed-write boundary, accepted).
- **Fact (exercised):** the DM-1 chain's first stage is GOVERNANCE-FILTER and its class resolution
  consults the registry seam with pinned register revision (`mode class, revision 18, regime RG-1`
  — exercised trace, WSG-PF3 §1) — reads are themselves governance-mediated.
- **Fact (exercised):** scope violations produce content-free denial records (`denial: true` +
  `denial_reason`), not silent passes — the write of evidence about refusal is itself governed.
- **Fact:** the proposed traversal model (WSG-PF3 §2) is read-only over immutable certified
  relationship records; admissibility condition 1 requires resolution through B-7 and condition 2
  requires acceptance state — traversal cannot surface unaccepted knowledge.

**Deviation justification:** none required.

## 5. SP-4 — Revision-Disclosed Dissemination

> Copies must disclose their revision position.

**Disposition: ACCEPTED. One flagged partial, at session granularity — not a deviation.**

**Evidence:**

- **Fact (exercised):** the discovery chain trace discloses its register revision in the authority
  consultation: `authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)`.
- **Fact:** `discovery.RegisterRevision = 18` is **pinned and enforced** (also registryseam/query/
  assessment); chain traces, audit surfaces and `Session.Revision()` all disclose it; envelope
  revisions are disclosed per document.
- **Fact (WSG-PF4):** cross-service traversal posture of record — a Pathfinder node consuming a
  disseminated copy must disclose its revision position; stale copies refuse, never silently serve.

**Flagged partial (Fact + Inference):** the runtime discloses *register* revision everywhere, but
there are **no discovery/traversal/runtime version identity constants** (VR-1..4 of ADDENDUM-02
§3). Session-level version identities (Discovery Version, Runtime Version, Registry Revision as a
recorded triple; Traversal Version; Collection/Scope Version; explanation-attributable versions)
are therefore **partially compliant today**: revision position is disclosed, version identities are
a realisation requirement. This is recorded in the realisation-gap register (WSG-PF7) as
**VR-1..4: partial — version identities required**.

**Deviation justification:** none — SP-4 as stated (copies disclose revision position) is
satisfied; VR completeness is an additive realisation requirement, not a pattern deviation.

## 6. SP-5 — Fail-Closed Posture

> No silent fallback. No silent degradation.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence (all exercised this session, exact outputs in WSG-PF3 §6):**

| Behaviour | Exercised outcome |
|---|---|
| Scope violation (PF-E107 class) | Content-free denial record, `denial: true` + `denial_reason` quoting the ratified scope set (ECOS-F:6 Scoped Read-Path Enumeration); exit 0 with explicit refusal record. |
| Invalid request (PF-E105) | `ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key)`; exit 1. |
| Unknown class | Registry-seam refusal: `FA-UNICORN ... is not a register class`; exit 1. |
| DM-8 accelerator narrowing violated (PF-E100 class-level) | `collection filter class GOVERNANCE is outside the requested scope; the accelerator narrows, never widens (DM-8)`; exit 1. |
| Query filter outside capability advertisement (PF-E104) | `ET-1 query [E-UNKNOWN-FIELD] (NonexistentField)`; exit 1 — including unadvertised *valid* fields (`Lifecycle=Draft` refuses identically). |
| Zero results (PF-NR contract) | **Valid completion**, not failure: exit 0, persisted explainable record, empty-set digest. |

**Fact:** the failure taxonomy mapping (WSG-PF3 §6) shows the realised posture is fail-closed at
every exercised boundary; the *no-result* contract is the deliberate, principled exception —
"nothing found" is an explainable completion, never silently converted into a failure or into
fallback results.

**Deviation justification:** none required.

## 7. SP-6 — Hybrid Surface Maturity

> CLI ↓ SDK ↓ Service API as capability maturity increases.

**Disposition: ACCEPTED. Zero deviation.**

**Evidence:**

- **Fact:** discovery is realised at **both** the CLI surface (`lattice discovery` via B-8;
  `lattice discover` via DM-1 chain) **and** the SDK (`Session.Discover`) with CLI↔SDK parity
  tests passing (`TestSDKDiscoverCLIParity`, `TestSDKDiscoverCollectionNarrowing`) — exactly the
  CLI→SDK maturity step the invariant prescribes.
- **Fact (accepted, not reopened):** SDK-M1 #6 / SDK-D1 classify discovery as **OUTCOME-B** via the
  executor seam; realised under SDK-R2. SDK-D3 places a multi-consumer discovery *service* at
  future posture: "only if discovery demand becomes cross-team (P5 posture)".
- **Fact:** no Pathfinder Service API is proposed by this programme; the service-API step remains
  gated by SDK-D3 posture and AG-4 / WS-S trust posture, consistent with the SDK-SEAM disposition
  boundary model (CLI ↓ SDK ↓ Service API ↓ Internal).
- **Inference:** the maturity ladder is not a mandate to build every step immediately — it is a
  sequencing rule. Pathfinder currently sits at CLI+SDK for discovery, CLI-only-or-proposed for the
  remaining commands (traverse/explore/collections/relationships/explain — realisation register,
  WSG-PF7), which is the correct position on the ladder for their maturity.

**Deviation justification:** none required.

## 8. Disposition summary

| Invariant | Disposition | Deviations | Evidence anchors |
|---|---|---|---|
| SP-1 Stewardship Derivation | **ACCEPTED** | None | WSG-S3; WSG-PF1/2; boundary determinations |
| SP-2 Stateless Read Plane | **ACCEPTED** | None | Cross-provider byte-determinism (corpus tests); WSG-D1 row 3; exercised zero-result persistence |
| SP-3 Governed Write Plane | **ACCEPTED** | None | Certified admission-wrapped persistence (exercised); Pathfinder never creates knowledge; governed reads |
| SP-4 Revision-Disclosed Dissemination | **ACCEPTED** | None (VR partial flagged as realisation requirement) | RegisterRevision 18 pinned + disclosed (exercised trace); VR-1..4 gap registered |
| SP-5 Fail-Closed Posture | **ACCEPTED** | None | Six exercised refusal/zero-result behaviours; no-result contract |
| SP-6 Hybrid Surface Maturity | **ACCEPTED** | None | CLI+SDK parity realised for discovery; Service API correctly deferred per SDK-D3/AG-4 |

## 9. Pattern reusability finding

**Determination:** the RegistryHub service pattern **transfers**. All six invariants disposition
ACCEPTED with zero deviations against a stewardship domain (discovery) that is materially different
from the registry domain (meaning stewardship) — different state profile, different write posture,
different consumer class. The one flagged partial (VR session-level version identities) is an
additive realisation requirement, not a pattern failure; it is shared with RegistryHub's own VR
posture and is registered for realisation.

**Inference:** the pattern's reusability is now evidenced by *two* dispositions (RegistryHub,
Pathfinder). Phases 3–5 (Synthesis, Governance, Iceberg) should expect the same disposition
mechanics: inventory → SP disposition against exercised evidence → gap register.

**Posture:** SP-1..SP-6 formally dispositioned — 6/6 ACCEPTED, zero deviations, one flagged
realisation requirement (VR-1..4) carried in the WSG-PF7 gap register. AC-WSG-PF4 is satisfied at
this deliverable.

---

# WSG-PF7 — Pathfinder Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (§10 WSG-PF7; ADDENDUM-01 §2 PF-P5; ADDENDUM-02 §11 Exit Criteria)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). This report aggregates WSG-PF1..PF6 and WSG-PF-E1..E3 and recommends a disposition posture to the Authority.

## 1. Determination

**Determination of record:** the accepted **Stewardship Service Pattern (SP-1..SP-6) is
REUSABLE and TRANSFERABLE** beyond RegistryHub.

- All six invariants are dispositioned **ACCEPTED with zero deviations** for Pathfinder
  (WSG-PF6 §8) — against a stewardship domain materially unlike the registry domain in state
  profile, write posture and consumer class.
- The Pathfinder stewardship boundary is **explicit**: Pathfinder stewards Discovery, Navigation,
  Path Analysis and Collection Traversal (WSG-S3 of record) and is distinct from RegistryHub
  (finds knowledge vs serves meaning), from Synthesis (locates vs forms understanding) and from
  Governance (explains its own decisions vs decides) — AC-WSG-PF8/9/10 dischargeable from the
  inventory of record (WSG-PF1).
- The discovery capability beneath Pathfinder is **real, exercised and governed**: B-8 executor,
  DM-1 six-stage governed chain with monotonic narrowing and full chain-trace replay artefacts,
  SDK parity, cross-provider byte-determinism, fail-closed refusals, and a no-result contract
  honoured as valid completion.

**Inference:** Pathfinder as a *service definition and pattern validation* is complete at
definition/assessment level. What does not yet exist is the Pathfinder *command realisation*
beyond discovery — and the commission's own structure anticipated this, defining Phase-2 as the
test of pattern reusability rather than a realisation commission.

## 2. Realisation-gap register

Every gap is classified: **DEFINITION-COMPLETE** (behaviour of record is fully specified; execution
awaits a realisation commission) or **REQUIRES-REALISATION** (mechanism itself must be built).

| # | Gap | Classification | Definition of record | Notes |
|---|---|---|---|---|
| G-1 | `pathfinder traverse` / `pathfinder explore` / `pathfinder collections` / `pathfinder relationships` / `pathfinder explain` command surfaces | REQUIRES-REALISATION | WSG-PF2 §3–5 (command model of record); traversal model WSG-PF3 §2 (depth-bounded FA-RELATIONSHIP walk, 4 admissibility conditions, dead end = valid completion) | Command family belongs inside `cmd/lattice` per WSG-PF2 §3 option (a) — no Makefile change required; a new `cmd/` binary would require one |
| G-2 | Relationship traversal mechanism | REQUIRES-REALISATION | WSG-PF3 §2 — walk over aggregate Incoming/Outgoing Relationship References; read-only over immutable certified records | No traversal walk exists in the runtime today (only collection-parent cycle walk + fidelity walk) |
| G-3 | Relationship participation vocabulary | REQUIRES-REALISATION | WSG-PF3 §4 — must be registry/contract-driven, **never invented** | `FA-RELATIONSHIP.Type` is a VocabularyReference, not a closed enum; code vocabularies are partial (`Supports/Contradicts` strategy; lens vocabulary lowercase) — title-case Corroborates/Derives/Challenges absent from Go code |
| G-4 | Goal-oriented discovery + filter dimensions (F-1..F-7) | REQUIRES-REALISATION | WSG-PF2 §6 filter model; ADDENDUM-03 §5–6 | B-8 request key set is closed (`request`/`scope.classes`/`materialisation`) — no goal input, no text search, no filter dimensions today |
| G-5 | Membership-level collection constraints | REQUIRES-REALISATION | WSG-PF2 §7; ADR-0125 member-class constraint respected | DM-8 collection filter is class-level ("narrows, never widens" — exercised); B-4 membership behaviour exists |
| G-6 | VR-1..4 session-level version identities | REQUIRES-REALISATION (partial) | Register revision disclosed everywhere (`RegisterRevision = 18` pinned + enforced; chain trace, audits, `Session.Revision()`) | Discovery/Traversal/Runtime version identity constants do not exist; SP-4 accepted with this flagged partial |
| G-7 | Dedicated PF-E10x typed codes | REQUIRES-REALISATION (naming layer) | WSG-PF3 §6 mapping — codes are a naming layer over realised ET-1/ET-2 classes | E104/E105/E107/E108 exercised; E100 at class level; E106/E109 partial; E101/E102/E103 gated on G-1/G-2 |
| G-8 | Session-addressable explanation (`explain session=…`) | REQUIRES-REALISATION | WSG-PF2 §5; chain trace is the realised explanation substrate | DM-1 `ChainTrace.Render()` already satisfies the ADDENDUM-04 execution-plan requirement (per-stage in/out counts, decisions, digest) — the explanation layer exists for discovery; session addressing remains |
| G-9 | PF-DI1/DI2 + PF-RI1/RI2 differential execution | REQUIRES-REALISATION | WSG-PF5 §4 — scenarios defined, comparison dimensions fixed | Cannot execute against current surfaces: requires G-4 (goal/filters) and G-2 (traversal); CF-LRV2-1/2 remain ACTIVE, destinationed here |

**Fact:** no gap reopens an accepted finding. G-1..G-9 are additive realisation requirements under
the accepted service pattern; none modifies runtime, governance, replay or recovery doctrine.

## 3. Acceptance criteria assessment — AC-WSG-PF1..28

Statuses: **SATISFIED (EXERCISED)** — satisfied with executed evidence; **SATISFIED (DEFINITION)**
— satisfied at definition level with exercised substrate where it exists; **PARTIALLY SATISFIED —
GATED** — existing-surface portions exercised, remaining portions gated on realisation register.

| AC | Criterion | Status | Anchor |
|---|---|---|---|
| AC-WSG-PF1 | Pathfinder responsibilities defined | **SATISFIED (DEFINITION)** | WSG-PF1; WSG-S3 of record |
| AC-WSG-PF2 | Discovery surfaces defined | **SATISFIED (EXERCISED)** | WSG-PF2; exercised CLI/SDK discovery |
| AC-WSG-PF3 | Traversal model defined | **SATISFIED (DEFINITION)** | WSG-PF3 §2; G-2 |
| AC-WSG-PF4 | SP-1..SP-6 formally dispositioned | **SATISFIED (EXERCISED)** | WSG-PF6 — 6/6 ACCEPTED, zero deviations |
| AC-WSG-PF5 | Discovery Influence reviewed | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I1 — Influence NOT ESTABLISHED, SR-2 maintained |
| AC-WSG-PF6 | Relationship Influence reviewed | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I2 — Influence NOT ESTABLISHED, SR-2 maintained |
| AC-WSG-PF7 | Scaling model documented | **SATISFIED (EXERCISED)** | WSG-PF4 — readers scale independently (byte-determinism exercised) |
| AC-WSG-PF8 | Independent reviewer can explain why Pathfinder exists | **SATISFIED (DEFINITION)** | WSG-PF1 §stewardship derivation |
| AC-WSG-PF9 | Independent reviewer can explain Pathfinder ≠ Synthesis | **SATISFIED (DEFINITION)** | WSG-PF1 — locates vs forms |
| AC-WSG-PF10 | Independent reviewer can explain Pathfinder ≠ RegistryHub | **SATISFIED (DEFINITION)** | WSG-PF1 — finds vs serves meaning |
| AC-WSG-PF11 | Every discovery decision explainable | **PARTIALLY SATISFIED — GATED** | Chain trace exercised for discovery (WSG-PF3 §1); explanation command G-8 |
| AC-WSG-PF12 | Every traversal replayable | **PARTIALLY SATISFIED — GATED** | G-1/G-2; no traversal exists yet |
| AC-WSG-PF13 | Every discovery result attributable | **PARTIALLY SATISFIED — GATED** | Result records persisted + digested (exercised); attribution at command level gated |
| AC-WSG-PF14 | Relationship influence explicitly classified | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I2 |
| AC-WSG-PF15 | Discovery influence explicitly classified | **SATISFIED (DEFINITION)** | WSG-PF5 PF-I1 |
| AC-WSG-PF16 | Independent reviewer can reconstruct a discovery path | **PARTIALLY SATISFIED — GATED** | DM-1 chain trace reconstructable today (exercised); traversal paths gated |
| AC-WSG-PF17 | Canonical fixture corpus exercised | **PARTIALLY SATISFIED — GATED** | Fixture encoding of record (WSG-PF2 §7); B-8 corpus (28 fixtures) exercised; PF-FIX-1..4 gating on G-4/G-5 |
| AC-WSG-PF18 | Canonical query corpus exercised | **PARTIALLY SATISFIED — GATED** | Q-1..Q-5 gated on G-1/G-4; query-plane analogues exercised |
| AC-WSG-PF19 | Canonical filter corpus exercised | **PARTIALLY SATISFIED — GATED** | F-1..F-7 gated on G-4; capability-advertisement refusals exercised (PF-E104) |
| AC-WSG-PF20 | Error contract exercised | **PARTIALLY SATISFIED — GATED** | E104/E105/E107/E108 + E100-class exercised (WSG-PF-E1..3 PF-E3); E101/E102/E103/E106/E109 gated (G-7) |
| AC-WSG-PF21 | No-result contract exercised | **SATISFIED (EXERCISED, discovery + query planes)** | pf-nr1-zero record, exit 0, empty-set digest; query zero-result; traversal NR-3 gated |
| AC-WSG-PF22 | Reviewer explains success/failure/nothing-found from evidence alone | **PARTIALLY SATISFIED — GATED** | Failure + nothing-found explainable today (exercised); traversal-plane cases gated |
| AC-WSG-PF23 | Execution plan visible | **SATISFIED (EXERCISED, discovery plane)** | DM-1 `ChainTrace.Render()` = execution plan of record (WSG-PF3 §1) |
| AC-WSG-PF24 | Candidate-set reduction visible | **SATISFIED (EXERCISED, discovery plane)** | Chain trace per-stage counts; monotonic narrowing enforced |
| AC-WSG-PF25 | Filter interactions visible | **PARTIALLY SATISFIED — GATED** | Class-scope interactions exercised; F-1..F-7 composition gated (G-4) |
| AC-WSG-PF26 | No-result outcomes explainable | **SATISFIED (EXERCISED, discovery + query planes)** | Zero-result record with explanation + digest; traversal dead-end gated |
| AC-WSG-PF27 | Error outcomes explainable | **SATISFIED (EXERCISED, realised surfaces)** | Every exercised refusal names its doctrine and remedy (PF-E3) |
| AC-WSG-PF28 | Developer reconstructs why a result appeared/did not appear | **PARTIALLY SATISFIED — GATED** | Discovery plane satisfied (chain trace); traversal/filter planes gated |

**Summary:** 12 SATISFIED fully, 16 PARTIALLY SATISFIED with exercised substrate and named gating
items — no criterion failed, no criterion unassessed.

## 4. Quantitative thresholds assessment — TD-WSG-PF1..10

| TD | Threshold | Assessment |
|---|---|---|
| TD-WSG-PF1 | 100% of Pathfinder responsibilities mapped | **SATISFIED** — WSG-PF1 (realised + proposed, all stewardship-owned) |
| TD-WSG-PF2 | 100% of SP-1..SP-6 dispositioned | **SATISFIED** — WSG-PF6, 6/6 ACCEPTED |
| TD-WSG-PF3 | 100% of carry-forward discovery findings reviewed | **SATISFIED** — CF-LRV2-1/2 reviewed and classified (WSG-PF5), destinationed to realisation |
| TD-WSG-PF4 | 0 unclassified discovery surfaces | **SATISFIED** — every surface classified realised/proposed/gated (WSG-PF2, PF-E1) |
| TD-WSG-PF5 | 0 unexplained Pathfinder responsibilities | **SATISFIED** — every responsibility carries a stewardship derivation |
| TD-WSG-PF6 | 100% of discovery outcomes explained | **SATISFIED at exercised surfaces; GATED at realisation surfaces** — all exercised discovery outcomes produced explanations; full coverage requires G-1/G-4 |
| TD-WSG-PF7 | 100% of traversals replayable | **GATED** — no traversal exists; replay model of record (WSG-PF3 §2); cannot be assessed without G-2 |
| TD-WSG-PF8 | 100% of discovery influence claims evidenced | **SATISFIED** — exactly one influence claim of record: NOT ESTABLISHED (WSG-PF5), evidenced by the accepted LRV2 record; no unevidenced claim exists |
| TD-WSG-PF9 | 100% of relationship influence claims evidenced | **SATISFIED** — same posture as TD-WSG-PF8 (WSG-PF5) |
| TD-WSG-PF10 | 0 unexplained traversal outcomes | **GATED** — traversal outcomes do not exist yet; definition guarantees explanation (WSG-PF3 §2) |

## 5. Exit-criteria posture (ADDENDUM-02 §11)

| Exit requirement | Posture |
|---|---|
| All commands defined | **MET** — command model of record (WSG-PF2); realisation gated (G-1) |
| All scenarios executed | **NOT MET — GATED** — PF-CS/PF-DI/PF-RI require realisation (G-1..G-4, G-9) |
| Discovery Influence classified | **MET** — PF-I1: NOT ESTABLISHED (WSG-PF5) |
| Relationship Influence classified | **MET** — PF-I2: NOT ESTABLISHED (WSG-PF5) |
| Versioning rules verified | **PARTIAL** — register revision verified everywhere; VR-1..4 session identities gated (G-6) |
| Compatibility rules verified | **MET at assessment level** — no Pathfinder operation invents registry meaning; vocabulary derivation constrained (WSG-PF3 §4) |
| Failure behaviour verified | **MET for realised surfaces** (exercised); traversal-plane failures gated |
| No-result behaviour verified | **MET for realised planes** (exercised); traversal dead-end gated |
| AC-WSG-PF1..16 | Assessed — §3 |
| AC-WSG-PF17..28 (addenda) | Assessed — §3 |
| TD-WSG-PF1..10 | Assessed — §4 |

## 6. Recommended disposition posture

**Recommendation to Authority:** Phase-2 is recommended as **definition/assessment COMPLETE**, on
the precedent of Phase-1 (RegistryHub), where the disposition accepted the service pattern and
definition while deferring the one materially new capability (`registry resolve`) to a future
realisation. The Phase-2 analogue is larger but structurally identical:

1. **ACCEPT** the deliverables WSG-PF1..PF7 and PF-E1..E3 and the determinations herein:
   pattern REUSABLE/TRANSFERABLE (SP-1..6, zero deviations); stewardship boundary explicit;
   influence classifications of record (PF-I1/PF-I2: NOT ESTABLISHED — SR-2 maintained, no silent
   promotion); scaling posture of record (readers scale independently; writes governance-coupled).
2. **REGISTER** the realisation-gap register (§2, G-1..G-9) as the mandatory scope of a **Pathfinder
   Realisation Commission**, with CF-LRV2-1/2 differential execution (G-9) as its headline
   acceptance gate — the first opportunity in the programme to move the two oldest SR-2 findings to
   evidenced verdicts.
3. **CONFIRM** that COMPLETE · ACCEPTED for Phase-2 as a whole (per ADDENDUM-02 §11) attaches upon
   realisation, exactly as `registry resolve` attached to Phase-1 acceptance as a future
   implementation item.

**Observation of record (Fact):** the discovery corpus seeds pin register revision 13 while the
executor enforces revision 18. Recorded as a tension in WSG-PF1; no runtime behaviour diverged
(corpus tests green); flagged for the realisation commission to align fixture revisions explicitly
rather than silently.

## 7. Authority observation invited

The programme asked (ADDENDUM-01 §11) whether the RegistryHub pattern is genuinely reusable or
merely registry-specific. The evidenced answer is: **reusable** — two domains, one pattern, zero
deviations. The second question the programme posed (ADDENDUM-01 §13) — whether discovery and
relationship behaviour should remain *structurally exercised* or become *operationally proven* —
is now formally gated behind the Pathfinder Realisation Commission, with the differential scenarios
defined and waiting. The pattern is proven; the influence question is the remaining frontier.

---

# WSG-PF-E1..E3 — Pathfinder Evidence Matrices

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-02 (ADDENDUM-01 §5 PF-E1/PF-E2; ADDENDUM-02 §10 PF-E1..E3)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — COMPLETE · AWAITING AUTHORITY DISPOSITION
> Evidence discipline: **Fact** = verified in code / executed command / test run / accepted record; **Inference** = derived; **Assumption** = unverified posture. Overall confidence: HIGH (~87%). Rows marked **EXERCISED** were executed at session time against a throwaway estate (`/tmp/pf-exercise`, binary `/tmp/pf-lattice`) with no repository modification; rows marked **GATED** await Pathfinder realisation. Every failure observed was captured verbatim in WSG-PF3 §6; that capture is the failure evidence of record.

## PF-E1 — Discovery Evidence Matrix

Per ADDENDUM-01 §5 / ADDENDUM-02 §10: *Scenario × Discovery ID × Replay × Outcome* — extended with
Lineage per ADDENDUM-01 §4 (Discovery / Traversal / Lineage / Replay evidence classes).

| # | Scenario / Command | Realised surface | Discovery Evidence | Replay Evidence | Lineage Evidence | Outcome | Status |
|---|---|---|---|---|---|---|---|
| E1-1 | `lattice discovery` (B-8) — provider-scoped discovery | CLI, realised | Session record persisted; rendered trace | `Rendered` byte-identical trace; record `round_trip_verified: true` | Chain/trace digest; register revision disclosed | Deterministic result set over scoped classes | **EXERCISED** |
| E1-2 | `lattice discover` (DM-1 chain) — 6-stage governed discovery | CLI, realised | Full chain trace (WSG-PF3 §1): per-stage in/out counts, decisions, digest; `authority consulted: class FA-ASSERTION (mode class, revision 18, regime RG-1)` | Chain trace is the replay artefact; monotonic narrowing checked per stage | Register revision 18 pinned + disclosed per stage | Governed, narrowing-verified discovery | **EXERCISED** |
| E1-3 | SDK `Session.Discover` — executor-seam discovery | SDK, realised | `DiscoverResult` with `Rendered` trace | Byte-identical to CLI (`TestSDKDiscoverCLIParity` passes) | Same chain lineage as E1-2 | Parity-guaranteed discovery | **EXERCISED** |
| E1-4 | Collection-narrowed discovery (DM-8 accelerator) | CLI/SDK, realised | Chain trace with COLLECTION-FILTER stage counts | Chain trace | Register revision + accelerator decision disclosed | Scope-narrowed result set | **EXERCISED** |
| E1-5 | Zero-result discovery (PF-NR1 contract) | CLI, realised | Persisted record `FD-DISCOVERY-RESULT-RECORDS/pf-nr1-zero`; `record_sha256: 399d76c5…`; `results: 0`; `ordering_digest: e3b0c442…` (empty set) | Record round-trip verified; exit 0 | Digest lineage of empty result set | **Valid completion** — Search Completed, No Matching Results, explainable | **EXERCISED** |
| E1-6 | B-8 corpus conformance — 28 fixtures | Tests, realised | Per-fixture determinism evidence | Byte-determinism across runs | Fixture-pinned revision (13) vs executor (18) — tension recorded as observation (WSG-PF7 §4) | Deterministic cross-provider behaviour | **EXERCISED** (filesystem / SQLite / PostgreSQL, all green) |
| E1-7 | Goal-oriented discovery (`discover goal=…`, Q-1) | Not realised | — | — | — | Gated on realisation (no goal input in closed B-8 key set) | **GATED** |
| E1-8 | Collection-constrained discovery with membership filtering (`collection=governance`, Q-2) | Partially realised (class-level only) | Class-level exercised (E1-4) | Class-level exercised | — | Membership-level constraint gated on realisation | **GATED (membership level)** |
| E1-9 | Family/perspective/lens/confidence-filtered discovery (F-1..F-7 composition) | Not realised for discovery | Query-plane analogue exercised (see E1-10) | — | — | Gated on filter-dimension realisation | **GATED** |
| E1-10 | `lattice query` governed read (analogue) | CLI, realised | `from: [FA-ASSERTION]` → `count: 0`, `results: []`, exit 0 (valid completion) | Verified-field refusals are typed and replayable | Capability advertisement (IA-04 §18) governs accepted fields | Fail-closed governed query | **EXERCISED** |

## PF-E2 — Traversal Evidence Matrix

Per ADDENDUM-01 §5: *Traversal × Reason × Replay × Classification*. **Fact:** no traversal
mechanism exists in the operational runtime (only the collection-parent cycle walk and the
fidelity walk; traversal exists as lens vocabulary only — WSG-PF3 §2). All traversal rows are
therefore **GATED**; the DM-1 chain is recorded as the realised *path-evidence analogue*.

| # | Traversal | Reason (why this traversal class) | Replay | Classification | Status |
|---|---|---|---|---|---|
| E2-1 | Depth-bounded relationship traversal (`traverse from=… depth=…`, Q-3) | Core PF command contract | Gated — traversal trace must be a replay artefact per WSG-PF3 §2 conditions | Gated | **GATED** |
| E2-2 | Relationship-type traversal (`relationships target=… relationship=…`, Q-4) | Relationship stewardship command | Gated | Gated — participation vocabulary must be registry/contract-driven, never invented (WSG-PF3 §4) | **GATED** |
| E2-3 | Open exploration (`explore seed=…`, Q-5/PF-CS5) | Exploratory discovery contract | Gated | Gated | **GATED** |
| E2-4 | Collection traversal (`collections`, PF-CS3) | Collection-scoped discovery contract | Gated — class-level analogue exercised (E1-4) | Gated at membership level | **GATED (class analogue EXERCISED)** |
| E2-5 | Traversal dead end (NR-3: depth=5, no further paths) | Valid completion, not failure | Gated — must complete with explanation, replayable | Valid completion | **GATED** |
| E2-6 | DM-1 chain as path-evidence analogue | Realised per-stage path evidence with decisions and digests | Chain trace replayable | Realised analogue of traversal explanation | **EXERCISED** |

**Lineage note (Fact):** every GATED traversal row inherits the SP-5 fail-closed posture and the
SP-3 read-only constraint by contract of record (WSG-PF3 §2): traversal walks immutable certified
relationship records, refuses unknown relationships/collections (PF-E100/E101), and treats dead
ends as valid completions. The acceptance conditions are already of record; only execution remains.

## PF-E3 — Failure Evidence Matrix

Per ADDENDUM-02 §10: *Failure × Classification × Replay × Resolution*. All rows below were
**exercised** and captured verbatim (WSG-PF3 §6). Failure classification maps the commission's
PF-E10x codes onto the realised `store.Error` ET-1/ET-2 classes — the PF-E10x codes are a **naming
layer** of record, not a new mechanism (WSG-PF3 §6).

| # | Failure exercised | Commission code | Classification observed | Replay | Resolution |
|---|---|---|---|---|---|
| E3-1 | Content-free denial on scope violation | PF-E107 Scope Violation | Denial record: `denial: true` + `denial_reason: request scope contains classes outside the ratified discovery scope set (ECOS-F:6 Scoped Read-Path Enumeration); no content evaluated…` | Denial record persisted + round-trip verified | Request narrowed or resubmitted with ratified classes |
| E3-2 | Unknown request key | PF-E105 Invalid Query | `LATTICE: FAIL (dispatch discovery): ET-1 discovery-request [E-UNKNOWN-FIELD] (bogus_key): request key bogus_key is outside the closed B-8 request key set (IA-04 query documents belong to B-9, ECOS-F:6:3)` — exit 1 | Typed refusal, deterministic | Remove unknown key; closed key set is `request`/`scope.classes`/`materialisation` |
| E3-3 | Unknown register class | PF-E100 (class-level) | `DISCOVER: FAIL (chain): chain: authority consultation for FA-UNICORN: registry seam: invalid-target (E-UNKNOWN-FIELD): FA-UNICORN: FROM target FA-UNICORN is not a register class` — exit 1 | Typed refusal, deterministic | Use a registered class; registry seam is authoritative |
| E3-4 | DM-8 accelerator widening attempt | PF-E107 (accelerator form) | `DISCOVER: FAIL (chain): chain: collection filter class GOVERNANCE is outside the requested scope; the accelerator narrows, never widens (DM-8)` — exit 1 | Typed refusal, deterministic | Request the class in scope first; accelerator only narrows |
| E3-5 | Query field outside capability advertisement | PF-E104 Invalid Filter | `ET-1 query [E-UNKNOWN-FIELD] (NonexistentField): field … outside the IA-04 §18 capability advertisement` — exit 1; identical refusal for unadvertised valid field `Lifecycle=Draft` | Typed refusal, deterministic | Use advertised fields (e.g. `"Fact Status"`, `"Canonical Confidence"` — verified exercised) |
| E3-6 | Bare `lattice discover` without provider/location | Operational misuse | `provider root must not be empty` — exit 1 | Typed refusal | Supply `-provider filesystem -location <dir>` |
| E3-7 | Non-mapping query document | PF-E105 (query-plane) | `query root must be a mapping` — exit 1 | Typed refusal | Supply IA-04 mapping shape (`from:` / `where:`) |
| E3-8 | Zero-result query | PF-NR contract (query-plane) | `count: 0`, `results: []`, exit 0 — **valid completion** | Replayable, deterministic | No resolution required; explained absence |

**Fact:** no silent failure was observed in any exercised path. Every refusal classified, named its
governing doctrine (ET-1/ET-2, DM-8, IA-04, ECOS-F:6 scope set) and remained replayable.

**Gap note (Fact):** dedicated typed codes for PF-E101 (Unknown Relationship), PF-E102 (Unknown
Assertion at resolution plane), PF-E103 (Traversal Failure), PF-E106 (Unsupported Combination) and
PF-E109 (Replay Failure) require traversal/import realisation or dedicated naming-layer realisation
— registered in WSG-PF7 §3. PF-E108 (Governance Refusal) is realised today as the content-free
denial form (E3-1).
