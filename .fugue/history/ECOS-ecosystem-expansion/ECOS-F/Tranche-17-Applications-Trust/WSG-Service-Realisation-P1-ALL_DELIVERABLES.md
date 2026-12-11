# WS-G Service Realisation — Phase 1 All Deliverables (WSG-SR1..SR7)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 — Stewardship Service Realisation Programme, Phase 1 (RegistryHub Service)
> Workstream: T17-W1 WS-G · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Date: 2026-12-10
> Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01) · SP-1..SP-6 ELEVATED TO PROGRAMME GUIDANCE
>
> This package consolidates the seven Phase-1 deliverables of record, concatenated unmodified:
>
> - WSG-SR1 — Registry Service Inventory
> - WSG-SR2 — Registry Command Model
> - WSG-SR3 — Registry Surface Matrix
> - WSG-SR4 — Registry Scaling Analysis
> - WSG-SR5 — Registry Storage Analysis
> - WSG-SR6 — Registry Authority Boundary Analysis
> - WSG-SR7 — RegistryHub Determination Report
>
> Determination of record: RegistryHub defined as the first stewardship service
> implementation pattern — a stateless, read-plane service over the authoritative
> registry estate; governance-coupled writes remain at the steward surface;
> dissemination is one-way and revision-disclosed; the Registry (ADR-0151..0159 +
> accepted estates) remains the authority. Phase 1 is definition-only: no code
> changed, no service implemented, `lrv` untouched, no commits.

---

# WSG-SR1 — Registry Service Inventory

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§13 WSG-SR1; §5 RegistryHub clarification; §6 Phase-1 scope)
> Workstream: T17-W1 WS-G · Programme: ECOS-F:17 · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Companion deliverables: WSG-SR2 (command model) · WSG-SR3 (surface matrix) · WSG-SR4 (scaling) · WSG-SR5 (storage) · WSG-SR6 (authority boundary) · WSG-SR7 (determination).
> Evidence discipline: **Fact** = verified against realised code / accepted doctrine; **Inference** = derived; **Assumption** = declared posture. Confidence HIGH (~88%).

## 1. RegistryHub clarification honoured (commission §5)

**RegistryHub is a local steward of registry functionality, not the Registry.**
The Registry as a whole remains defined by the accepted registry-architecture
chain — ADR-0151 (Identity Model), ADR-0152 (Addressability), ADR-0153
(Resolution Model), ADR-0154 (Resolution Overlay Reconciliation), ADR-0155
(Federation Architecture), ADR-0156 (Discovery Model), ADR-0157 (Trust &
Provenance), ADR-0158 (Family Governance), ADR-0159 (Family Federation) — and
the associated accepted registry estates. RegistryHub is a **Runtime
Realisation** of Registry Capabilities, never a replacement for Registry
Architecture (commission §5; ADR-0153 is layered doctrine, not amended).

## 2. Realised registry capability inventory (Fact)

The registry capability plane already exists as a realised, accepted surface
(ECOS-F:14:1 WS-14-A; `internal/registry`):

| Capability | Realisation of record | Doctrine base |
|---|---|---|
| Governed meaning-plane admission | `registry.New(store)` constructs the registry over the certified repository layer in Registry Mode: RM-1 register-revision conformance (RegisterRevision = 18, sourced never invented), RM-2 declared class membership; a refused operation leaves the estate byte-identical (INV-11-5) | ADR-0147 REG-1; RM-1/RM-2/RM-3/RM-4/RM-5 |
| Enumerate (per class, with tombstone/retired posture) | `RegistryView.Enumerate` — CLI `registry enumerate` · SDK `Registry.Enumerate` | RM-11 posture disclosure |
| Search (class/pattern/state selectors) | `RegistryView.Search` — CLI `registry search` · SDK `Registry.Search` | F14-1-D5 |
| Query (one reference → state, tip, retired-by, tombstone-for, document) | `RegistryView.Query` — CLI `registry query` · SDK `Registry.Query` | ADR-0152 addressability |
| Validate (conditions-never-records; nothing admitted) | `RegistryView.Validate` — CLI `registry validate` · SDK `Registry.Validate` | RM-10 posture of record |
| Reconcile (read-only divergence report) | `RegistryView.Reconcile` — CLI `registry reconcile` · SDK `Registry.Reconcile` | ADR-0154 overlay reconciliation |
| Export (tombstones included; dissemination source) | `RegistryView.Export` — CLI `registry export` · SDK `Registry.Export` | F14-1-D5; F:11 §14 |
| Audit (posture disclosure RM-11) | `RegistryView.Audit` — CLI `registry audit` · SDK `Registry.Audit` | RM-11 |
| Families (five declared families AUTHORITY/IDENTITY/TOPOLOGY/CAPABILITY/ROUTING with mechanically sourced class scopes) | `registry.Families()` / `FamilyClasses` / `FamilyOf` / `Registry.Family(f)` — CLI `registry families [-family F]` · SDK `Families()` / `FamilyClasses()` / `Registry(family)` facade | ADR-0158/0159; REG-6/7/8 (families own nothing, grant nothing, transfer nothing) |
| Family-scoped views | `FamilyRegistry` — scoping constrains classes, never the operation set | REG-6/7 |
| Tip resolution at query | `Query` resolves a reference to its tip without materialising stale documents; read-time resolution against primary truth, registry holds no mutable state (SI-1 single-node posture) | ADR-0153 resolution doctrine |

**Fact:** every registry operation is fail-closed — refusals and non-conformant
reports exit non-zero with a `REGISTRY: FAIL` banner and never synthesise success
(`cmd/lattice/registry.go:3–7`).

## 3. Phase-1 minimum-scope mapping (commission §6)

| Commission scope item | Inventory realization | Status |
|---|---|---|
| Registry Discovery | search/enumerate over declared classes + ADR-0156 discovery doctrine (registry-estate discovery remains doctrine-side; not a Phase-1 write concern) | Realised (read plane) |
| Registry Inspection | query detail + audit posture + enumerate posture lines (ACTIVE/RETIRED/TOMBSTONE) | Realised (read plane) |
| Registry Query | `query` on CLI + SDK | Realised |
| Registry Family Discovery | `families` + family scopes (REG-17 mechanically sourced) | Realised |
| Registry Resolution | **Partially realised**: Query resolves to tip per ADR-0153; a distinct `registry resolve` semantic (single-classification, fail-closed, silent-fallback-eliminated per ADR-0153 RG-1..RG-5 regimes) is *defined* in WSG-SR2 and awaits Phase-1 implementation disposition | Defined, not yet commanded |
| Registry Validation | `validate` (conditions-never-records) | Realised |

## 4. Explicit Phase-1 exclusions (commission §6)

**Not in scope, not inventoried as service responsibilities:** Registry Authority,
Registry Governance, Registry Federation, Registry Trust, Registry Write APIs.
These remain doctrine-side concerns of the ADR-0151..0159 chain and future
gated work (OUTCOME-C service APIs behind AG-4/WS-S). **Fact:** the realised SDK
registry facade is read-only by construction (`TestSDKRegistryReadOnlyByConstruction`),
and registry writes exist only as CLI steward acts (`registry create/update/remove`
through Registry Mode admission).

## 5. Stewardship derivation (commission §2)

**Fact:** every inventoried capability derives from an accepted stewardship
responsibility — RegistryHub stewardship (WSG-D3/D5 of record): Family Review,
Registry Inspection, Registry Administration, Registry Change History (the last
being write/governance-side, hence future). No capability was invented because
technology made it possible; the inventory is a faithful disclosure of accepted
F14-1 capabilities, re-expressed as service duties.

**Inference:** RegistryHub's service boundary is therefore *serving and
stewarding* registry reads, family discovery, validation and resolution —
while the Registry (architecture + estates) remains the authority (AR-5
determination in WSG-SR6).

---

# WSG-SR2 — Registry Command Model

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§7 command model; §13 WSG-SR2)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Determination of record

**The six Phase-1 registry commands are realised through a Hybrid surface: CLI
for operators, SDK for developers, Service API deferred (OUTCOME-C).**

- The registry read plane **already exists** on both surfaces today: CLI
  `lattice registry …` (F14-1-D5) and the SDK registry facade (SDK-P5,
  realised and accepted under SDK-REALISATION-01).
- No new command binary is required: registry commands are subcommands of the
  existing `lattice` binary. **Makefile consequence (standing instruction):**
  adding registry *subcommands* changes nothing in the Makefile `CMDS` list —
  `CMDS` enumerates binaries, and `lattice` is already listed. Any Phase-1
  implementation commission adds `case "list" | "inspect" | "resolve"` under
  `cmd/lattice/registry.go`, not a new `cmd/` directory.
- No Service API is authorised by this commission (§6 explicit exclusions;
  OUTCOME-C behind AG-4/WS-S).

## 2. The six commands — semantics of record

| Command | Determined semantic | Current surface | Surface verdict | Notes |
|---|---|---|---|---|
| `registry list` | Enumerate declared records for one class (or search across classes with pattern/state selectors), disclosing ACTIVE / RETIRED / TOMBSTONE posture per entry | CLI `registry enumerate` + `registry search`; SDK `Enumerate` + `Search` | **Hybrid (CLI + SDK)** — `list` is the operator-facing composition; whether it becomes a new verb or stays as `enumerate`/`search` aliases is an implementation-naming decision under CF-WSG-4 (stewardship naming guidance) | No new capability; deterministic, stateless |
| `registry inspect` | One-record deep view (state, tip, retired-by, tombstone-for, document size/content) composed with estate posture (audit: register revision, registry mode, counts) | CLI `registry query` (record) + `registry audit` (estate); SDK `Query` + `Audit` | **Hybrid** — `inspect` = query-of-record + posture disclosure; presentation-layer composition over existing capabilities | No new capability; RM-11 posture discipline preserved |
| `registry query` | Exact-reference lookup returning state/tip/lineage pointers and (if visible) the document | CLI `registry query`; SDK `Registry.Query` | **Hybrid — already realised both surfaces** | Fail-closed; silent fallback eliminated (ADR-0153 RC-05) |
| `registry resolve` | **New semantic defined by Phase 1:** resolve one registry identity (`{namespace, name, version}` per ADR-0151) through the ADR-0153 canonical regimes (RG-1..RG-5) to a single record reference with a single failure classification — earliest-applicable-layer precedence (ADR-0153 D-6), silent fallback ELIMINATED (RC-05), fail-closed on non-resolution | CLI: **not yet present**; SDK: addressing-level `Session.Resolve` exists, registry-level resolve does not | **CLI + SDK** — the only Phase-1 command requiring *new* surface implementation (a thin, deterministic composition over `Query` tip-resolution + family/class scoping per ADR-0153 D-3) | Requires Authority disposition of this model before implementation (lrv protection doctrine does not apply — this is operational-plane, not reference-runtime behaviour; no `lrv` change contemplated) |
| `registry families` | Disclose the five declared families and their mechanically sourced class scopes (REG-17); `-family F` narrows to one family's scope | CLI `registry families`; SDK `Families()` / `FamilyClasses()` / `Registry(f).Scope()` | **Hybrid — already realised both surfaces** | Scope refusals are typed (F14-1-FAMILY / F14-1-SCOPE) |
| `registry validate` | Validate a document against generated-contract validation + registry conditions; conditions-never-records — nothing is admitted or persisted | CLI `registry validate`; SDK `Registry.Validate` | **Hybrid — already realised both surfaces** | Read-only by definition (RM-10) |

## 3. Command-model rules of record

1. **Fail-closed everywhere.** Every command refuses rather than degrades;
   non-conformant reports exit non-zero; no synthesised success
   (`cmd/lattice/registry.go:3–7` — existing posture, preserved).
2. **Family scoping constrains classes, never the operation set** (REG-6/7) —
   all six commands accept the `-family` flag without semantic change.
3. **Provider selection at capability level** (`-provider filesystem|sqlite|postgres`)
   — command model never exposes driver internals (SDK-C6 heritage).
4. **No new vocabulary.** Command names are operator grammar over declared
   registry operations; class/family/state vocabularies remain registry-driven
   (SDK-C3 heritage; CF-WSG-5 invocation guidance respected).
5. **Write commands remain outside the service model.** `create`/`update`/
   `remove` stay CLI steward acts through Registry Mode admission; they are
   **not** service commands in Phase 1 (commission §6 exclusions; SDK-M1 #7
   facade-bound posture).

## 4. Implementation-posture statement (Fact)

Phase 1 of this commission is definition-only (§3: define boundaries, contracts,
commands, runtime responsibilities, scaling characteristics **before** broader
service implementation occurs). No code was changed by this commission. The
command model above is the Phase-1 specification of record for a subsequent
implementation commission; the only genuinely new work item it defines is the
`registry resolve` surface (a deterministic read-plane composition), with
`list`/`inspect` as naming compositions over realised capabilities.

**Inference:** an implementation commission realising this model would touch
`cmd/lattice/registry.go` (subcommand cases) and `sdk/registry.go` (resolve
facade) only — additive, no runtime-behaviour change to existing operations,
Makefile unchanged (`lattice` already in `CMDS`).

---

# WSG-SR3 — Registry Surface Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§8 boundary review; §13 WSG-SR3)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Classification vocabulary of record (commission §8): Read-Only · Read-Mostly · Read/Write · Administrative · Governed.
> Evidence discipline: Fact = verified; confidence HIGH (~89%).

## 1. Capability classification matrix

Every Phase-1-relevant registry capability, classified before any implementation:

| Capability | Classification | CLI | SDK | Service API | Justification of record |
|---|---|---|---|---|---|
| `list` (enumerate/search) | **Read-Only** | ✓ (`enumerate`, `search`) | ✓ (`Enumerate`, `Search`) | deferred (OUTCOME-C) | deterministic reads against primary truth (SI-1); mutate nothing |
| `inspect` (query + audit posture) | **Read-Only** | ✓ (`query`, `audit`) | ✓ (`Query`, `Audit`) | deferred | RM-11 posture disclosure; conditions-never-records |
| `query` | **Read-Only** | ✓ | ✓ (`Query`) | deferred | tip resolution, no admission effect |
| `resolve` (defined Phase-1 semantic) | **Read-Only** | defined | defined (thin facade) | deferred | single-classification resolution per ADR-0153; fail-closed; no admission effect |
| `families` / family scopes | **Read-Only** | ✓ | ✓ (`Families`, `FamilyClasses`, `Scope`) | deferred | mechanically sourced scopes (REG-17); families own/grant/transfer nothing (REG-6/7) |
| `validate` | **Read-Only** | ✓ | ✓ (`Validate`) | deferred | conditions-never-records (RM-10) — nothing admitted or persisted |
| `reconcile` | **Read-Only** (governance-signal) | ✓ | ✓ (`Reconcile`) | deferred | read-only divergence report; divergence routes to governance attention, not to the service |
| `export` | **Read-Only** (dissemination source) | ✓ | ✓ (`Export`) | deferred | tombstones included; produces dissemination copies, never authority (WSG-SR6 §3) |
| `create` / `update` / `remove` | **Read/Write · Governed** | ✓ (steward acts) | ✗ (facade-bound; OUTCOME-C) | future, gated | Registry Mode admission RM-1/RM-2; retirement never reversed; excluded from Phase-1 service scope (commission §6) |
| Registry Authority | **Administrative · Governed** | — | — | — | doctrine-side (ADR-0152 authority designation); excluded |
| Registry Governance | **Governed** | — | — | — | family governance doctrine (ADR-0158); excluded |
| Registry Federation | **Governed** | — | — | — | ADR-0155/0159; excluded |
| Registry Trust | **Governed** | — | — | — | ADR-0157; WS-S scope (CF-WSS-1/2); excluded |
| Registry Write APIs | **Read/Write · Governed** | — | — | future | commission §6 explicit exclusion; SDK-M1 OUTCOME-C |

**Fact:** the realised SDK facade is read-only by construction
(`TestSDKRegistryReadOnlyByConstruction`); registry writes exist only as CLI
steward acts through Registry Mode admission.

## 2. Boundary verdicts of record

1. **The Phase-1 service is a read-plane service.** All six commissioned commands
   classify Read-Only. The service boundary can therefore be drawn without any
   governance coupling — reads require no coordination (WSG-SR4 SR-1) and no
   admission crossing.
2. **Write capability stays at the steward surface.** `create/update/remove`
   remain CLI governance-adjacent steward acts (admission-gated, Registry Mode).
   They are deliberately not service commands: service-ising them would invite
   the exact failure the commission §15 warns against — a Registry Service that
   silently becomes the Registry.
3. **Governed/Administrative classes are doctrine-side.** Authority, governance,
   federation and trust are owned by the ADR-0151..0159 chain and WS-S; the
   service realises none of them in Phase 1.

## 3. Stewardship-domain alignment (Fact)

The matrix maps one-to-one onto the RegistryHub stewardship surfaces of record
(WSG-D3/D5): Family Review → `families` + family-scoped views; Registry
Inspection → `inspect`/`query`/`list`; Registry Administration → CLI steward
acts (write side, out of Phase-1 scope); Registry Change History → future
(governance/write side). No surface exists without a stewardship responsibility
(commission §2 principle upheld).

---

# WSG-SR4 — Registry Scaling Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§9 scaling assessment SR-1..SR-4; §13 WSG-SR4)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Accepted-baseline rule: findings of WSG-D1 (service independence matrix) and WSG-D2 (storage & dissemination analysis) are authoritative and are not reopened; this document applies them to the RegistryHub service shape.
> Evidence discipline: Fact = verified; Inference = derived from accepted doctrine + realised posture; confidence HIGH (~86%).

## 1. Posture analysis (commission §9)

| Posture | Analysis of record |
|---|---|
| **Single Reader** | Trivially supported on every provider (Fact: filesystem is the CLI default; sqlite and postgres realised providers). A single reader needs no coordination, no cache, no dissemination. |
| **Many Readers** | The natural RegistryHub posture. The registry holds no mutable state and resolves against primary truth at read time (SI-1 single-node posture — `internal/registry/registry.go:60–63`); readers are stateless per operation and coordinate on nothing except the register revision they were built against (RM-1: RegisterRevision = 18, sourced never invented). Read scaling is therefore bounded only by store read concurrency (provider-dependent — WSG-SR5). |
| **Single Writer** | The accepted operational posture. All writes cross Registry Mode admission (RM-1 register-revision conformance, RM-2 declared class membership) at one authoritative boundary (F:10.3 mesh authority principle). Single-writer storage (sqlite) is adequate exactly here (WSG-D2 §1). |
| **Many Writers** | Requires multi-connection storage behind the single authoritative boundary (postgres — WSG-D2 §1 "RegistryHub canonical-definition store") **and** remains governance-gated: concurrency changes the storage shape, never the governance shape (WSG-D2 §2 particular-focus answer). Many-writers is a *storage* evolution, not a *governance* relaxation. |

## 2. SR-1 — Can RegistryHub scale to 10, 20, 50 readers without coordination?

**Yes — by construction, subject only to store read capacity.**

- **Fact:** every read operation resolves against primary repository truth at
  read time; the registry surface holds no mutable state (SI-1). Readers share
  nothing mutable, so no reader coordination exists to perform.
- **Fact:** all readers conform to the same register revision (RM-1), so
  reader-visible meaning is consistent without reader-to-reader communication.
- **Inference:** 10/20/50 readers on postgres are a connection-pool question,
  not a service question; on filesystem the same count is a file-descriptor/
  concurrency question. The service layer itself adds no serialisation point.
- **Caveat (Fact):** sqlite permits concurrent readers but a single writer;
  read fan-in is fine, and Phase 1 is read-plane, so sqlite serves reader scale
  until write concurrency appears (WSG-SR5 AR-2).

## 3. SR-2 — Do write operations require strong governance coupling?

**Yes — and this is accepted architecture, not overhead.**

- **Fact:** every admission crosses RM-1 (register-revision conformance) and
  RM-2 (declared class membership) gates before any admission effect (INV-11-5);
  a refused operation leaves the estate byte-identical.
- **Accepted doctrine (WSG-D2 WSG-Q3):** Tier-1 write planes require strong
  governance coupling; RegistryHub definition fan-in is named among the
  shared-persistence responsibilities (WSG-Q1: canonical definitions consumed
  fabric-wide).
- **Inference:** SR-2 is answered *by the doctrine of record*; the service
  pattern must preserve it — which is exactly why writes stay at the CLI steward
  surface in Phase 1 (WSG-SR3 §2 verdict 2).

## 4. SR-3 — Can registry reads be served from disseminated copies?

**Yes for the read plane — with two binding conditions.**

- **Accepted doctrine (WSG-D1 #6, WSG-D2 WSG-Q4):** canonical definitions are
  stable, cacheable, disseminable; the RegistryHub read plane scales
  horizontally via replication + caches + subscription delivery.
- **Fact:** `registry export` already produces a dissemination payload
  (tombstones included, register-revision-stamped — `RegistryExport` carries
  `RegisterRevision`).
- **Condition 1 — revision disclosure:** every disseminated copy discloses the
  register revision it was taken at; a copy whose revision trails the reader's
  RM-1 requirement is stale by definition and must not silently serve (RC-05
  silent-fallback-eliminated posture, applied to dissemination).
- **Condition 2 — copies never become authority:** WSG-SR6 §3.

## 5. SR-4 — Can caches participate without becoming authority?

**Yes — participation is governed promotion, never silent authority.**

- **Accepted doctrine (WSG-D2 §2, caching row):** caching is local operational
  storage for speed and "does not participate in authoritative knowledge
  governance"; promotion moves a cache into governed participation via placement
  policy — never silently.
- **Inference applied to RegistryHub:** a definition cache participating in a
  service response must (a) disclose its register revision, (b) remain
  subordinate to primary truth on any divergence (fail toward the authoritative
  answer or refuse — never prefer the cache), and (c) never accept a write.
  A cache that satisfied none of these would be a second registry — the
  commission §15 prohibited outcome.

## 6. Scaling verdict of record

| Question | Verdict |
|---|---|
| SR-1 readers without coordination | **Yes** — stateless read plane, register-revision-consistent by construction; bounded by store read capacity |
| SR-2 write governance coupling | **Yes — mandatory** (RM-1/RM-2 admission; accepted doctrine) |
| SR-3 reads from disseminated copies | **Yes, conditionally** — revision-disclosed copies; staleness refuses, never silently serves |
| SR-4 caches without authority | **Yes, conditionally** — governed promotion only; subordinate to primary truth; never a write path |

**Pattern of record for successor services (commission §16):** read plane scales
by stateless resolution + revision-disclosed dissemination; write plane stays
governance-gated at a single authoritative boundary; caches participate only
through disclosed, subordinate, read-only participation.

---

# WSG-SR5 — Registry Storage Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§10 storage assessment; §11 architecture questions AR-1..AR-5; §13 WSG-SR5)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Accepted-baseline rule: WSG-D2 store-class findings are authoritative and applied, not reopened.
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Store-class suitability for registry duties (commission §10)

| Store | Verdict for registry duties | Reasoning of record |
|---|---|---|
| **Filesystem** | **Conditionally Suitable** | **Fact:** realised provider (CLI default); the registry operates over it today. Suitable within the single-operator/single-lattice posture and as a dissemination-payload medium (export packages, exchange copies — WSG-D2 fs row). Unsuitable-shape when concurrent operational writers or networked multi-service fan-in appear: no query engine, no multi-connection concurrency. |
| **SQLite** | **Conditionally Suitable** | **Fact:** realised provider (modernc.org/sqlite, pure-Go, zero-op). Single-writer/many-reader transactional shape matches the Phase-1 read-plane service and the single-authoritative-writer governance posture exactly (WSG-D2 sqlite row: "single-owner natural"). Becomes the wrong shape only where concurrent operational writers or networked multi-service consumption exist (AR-2). |
| **Postgres** | **Suitable** (for multi-service operational deployment) | **Fact:** realised provider (`internal/store/postgres`, documented `docs/providers/postgres.md`); WSG-D2 names Postgres as the natural RegistryHub canonical-definition store — "multi-connection natural — concurrent governed writers behind one authoritative boundary". Networked, concurrent readers/writers, mature operations. |
| **Future store classes** | Assessed as candidates only | WSG-D2 future-classes row; no assumption adopted (WS-G commission §10 non-goal posture, honoured). |

**Fact (gating portability):** Registry Mode gating is realised by the additive
repository layer, not by any raw provider — all three providers declare
`SupportsRegistryMode: false` and RM-1/RM-2 gates are applied by
`internal/registry`'s repository layer (`ECOS-F:11 RM-4` comments in each
provider; `internal/registry/registry.go:68–71`). **Inference:** governance
portability across store classes is therefore structural, and a store migration
changes the engine, never the discipline.

## 2. AR-1 — Can RegistryHub operate on filesystem storage?

**Yes — it does today.** **Fact:** `registryCommand` opens
`invocation.ProviderSpec{Name: "filesystem"}` by default and constructs the
registry over it (`cmd/lattice/registry.go:55–66`); the SDK facade and all 41
acceptance tests exercise the filesystem estate. Suitable within the
single-operator posture and for dissemination payloads; conditionally suitable
only in the senses of §1.

## 3. AR-2 — At what point does SQLite become insufficient?

**Inference of record, from the realised capability model (WSG-D2 sqlite row):**
SQLite becomes insufficient for registry duties when **any** of the following
holds:

1. **Concurrent writers appear** — sqlite admits exactly one writer; two
   steward processes admitting definitions concurrently is past its boundary.
2. **Networked multi-service consumption appears** — the registry is consumed
   by Synthesis/Perspective/Goal/Strategy/Capability resolution across
   services (WSG-D1 #6 fan-in); a networked fan-in needs a networked store.
3. **Write fan-in grows beyond local-operator scale** — the WSG-D2 named
   Postgres trigger: "RegistryHub's definition fan-in".

Until one of those holds, sqlite is not merely workable but the *natural*
single-node shape (single authoritative writer, cheap reads, zero-op).

## 4. AR-3 — Which registry functions strongly prefer Postgres?

**Inference of record:**

- **Concurrent definition writes at operational scale** (single-writer storage
  serialises steward fan-in; postgres does not).
- **Multi-service read fan-in at scale** — networked consumers
  (Synthesis/Perspective/Discovery resolution) rather than single-node CLI/SDK.
- **Reconcile/Audit at operational scale** — estate-wide scans benefit from a
  query engine and concurrent scan capacity.
- **Any future Registry Write API (OUTCOME-C)** — service-scale write surfaces
  imply networked multi-connection storage behind the authoritative boundary.

**Fact:** no registry *function* requires Postgres semantically — the operation
set is provider-portable (§1 gating portability); the preference is operational,
not doctrinal.

## 5. AR-4 — Where should dissemination occur?

**At the exchange/locality boundary, never inside the authoritative store
(accepted doctrine, WSG-D2 §1).** Applied to the registry:

- `registry export` produces the dissemination payload (revision-stamped,
  tombstones included) — the *source side* of dissemination, already realised.
- Disseminated copies live as exchange-mode deliveries (F:11 §14), local
  definition caches (F:12.4 posture — speed only, no governance participation),
  and subscription-delivered copies (F:11 §16) — each disclosing its register
  revision (WSG-SR4 §4 condition 1).
- The authoritative registry estate never *becomes* dissemination.

## 6. AR-5 — What remains authoritative: the Registry or RegistryHub?

**The Registry. RegistryHub is a steward, never the authority.**

- **Doctrine of record (commission §5):** RegistryHub is a Runtime Realisation
  of Registry Capabilities, not a replacement for Registry Architecture; the
  Registry is defined by ADR-0151..0159 and the accepted registry estates.
- **Fact:** the registry surface resolves against primary repository truth at
  read time and holds no mutable state of its own (SI-1) — it *has* nothing to
  be authoritative *about*; it *serves* the authority of the estate.
- Full analysis: WSG-SR6.

## 7. Storage verdict of record

| Question | Verdict |
|---|---|
| Filesystem for registry duties | **Conditionally Suitable** (single-operator posture; dissemination payloads; today's default — operational) |
| SQLite for registry duties | **Conditionally Suitable** (natural single-node shape until concurrent writers / networked fan-in) |
| Postgres for registry duties | **Suitable** (multi-service operational deployments; the WSG-D2 named canonical-definition store) |
| Which store is *required*? | **None** — governance is provider-portable by construction (repository-layer Registry Mode); store choice follows scale posture, per WSG-D2's responsibility-property finding |

---

# WSG-SR6 — Registry Authority Boundary Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§12 dissemination analysis; §13 WSG-SR6; §15 authority observation)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Evidence discipline: Fact = verified; Inference = derived from accepted doctrine; confidence HIGH (~88%).

## 1. The distinction the commission requires kept explicit

**Authority → Dissemination** is a one-directional flow of record. Meaning
originates at the authoritative registry estate; everything downstream —
copies, caches, exports, exchange deliveries — is dissemination and remains
subordinate. Nothing downstream ever flows authority back upstream.

## 2. Store-role classification (commission §12 — classified independently)

| Role | Registry realisation | Authority? | Governing discipline |
|---|---|---|---|
| **Authoritative store** | The accepted registry estate(s), consumed through the repository layer in Registry Mode (RM-1 register-revision conformance at RegisterRevision 18; RM-2 declared classes) | **Yes — the only authority** | ADR-0151..0159 architecture; F:10.3 single authoritative ownership per boundary |
| **Disseminated store** | `registry export` payloads; exchange-mode registry deliveries (F:11 §14); estate mirrors (bounded copies, trust/provenance travelling with them — F:11 §10) | **No** | Copies disclose register revision; staleness refuses, never silently serves (RC-05 posture applied) |
| **Cache** | Local definition caches serving read-plane speed (F:12.4 posture) | **No** | Speed-only; no governance participation; promotion into governed participation only via placement policy — never silently (WSG-D2 §2) |
| **Replica** | Purposeful copies of registry exchange artefacts to replica targets (F:10.5/§10) | **No** | Subordinate; reconcile via primary truth on divergence |
| **Exchange copy** | Registry material crossing a steward boundary under exchange governance | **No** | Governance-first (F:11.2); lineage and trust records carried per entry |

**Fact:** the classes are independent — the same payload bytes can play
different roles in different places, and the role, not the bytes, determines
authority. A copy on postgres is not authoritative *because* it is postgres;
the authoritative store is authoritative because it is the boundary behind the
RM-gated admission path.

## 3. Where RegistryHub sits

**RegistryHub is downstream of authority and upstream of consumption — a
stewardship service plane, never an authority plane.**

- **Fact (serving side):** every read resolves against primary repository truth
  at read time (SI-1); RegistryHub *serves* the authority of the estate and
  holds no competing state.
- **Fact (write side):** definition writes cross Registry Mode admission at the
  authoritative boundary; RegistryHub's stewardship of writes is *gatekeeping*
  (admission wrap), not *authorship*. Registry posture constrains, never
  empowers (RM-5, REG-10): no operation returns or persists an authority grant.
- **Fact (family side):** families own nothing, grant nothing and transfer
  nothing (REG-6/7); family scoping constrains classes, never authority.

## 4. The §15 failure mode, made structurally impossible (inference)

The commission's prohibited outcome — *a Registry Service that silently becomes
the Registry* — is prevented by four structural properties of record:

1. **Statelessness (SI-1):** the service plane holds no mutable registry state;
   there is nothing in it that could *become* an estate.
2. **Single admission boundary (RM-1/RM-2 + F:10.3):** all writes cross one
   governed gate at the authoritative boundary; a service copy that accepted a
   write would be refusing the doctrine, not implementing it.
3. **Revision disclosure everywhere:** every disseminated artefact stamps its
   register revision; a trailing copy is stale by definition and must refuse —
   the silent-fallback elimination of ADR-0153 (RC-05) applied to
   dissemination (WSG-SR4 §4).
4. **Read-only service surface (Phase 1):** the six Phase-1 commands classify
   Read-Only (WSG-SR3); the service literally lacks the capability to
   accumulate authority.

**Residual watch-item of record (honest limitation):** if a future commission
realises Registry Write APIs as service surfaces (OUTCOME-C), properties 1 and 4
lapse *by commission*; at that point the authority boundary must be re-asserted
explicitly — writes remain at the authoritative boundary behind governance
(AG-4/WS-S posture), and this document's §2 table becomes the checklist against
which that future design is audited.

## 5. AR-5 answered

**The Registry remains authoritative.** RegistryHub is:

```
Registry (architecture: ADR-0151..0159 + accepted estates)  =  AUTHORITY
        │  RM-gated admission · read-time resolution
        ▼
RegistryHub (runtime realisation · stewardship service)     =  STEWARD
        │  revision-disclosed dissemination
        ▼
Readers · caches · replicas · exchange copies               =  DISSEMINATION
```

Authority never flows right-to-left. A cache or copy that behaves as if it did
is not a registry participant — it is a second registry, and the programme's
own doctrine (F:10.3; RC-05; RM-5) refuses it.

## 6. Boundary summary for the determination report

| Boundary question | Verdict of record |
|---|---|
| AC-WSG-SR3 — authority boundaries explicit | Yes — §2 role table + §3 steward placement |
| AC-WSG-SR6 — authority vs dissemination split explained | Yes — §1–§4 |
| AC-WSG-SR7 — why RegistryHub exists | Serving/stewarding registry capability to operators, developers and services without coupling consumers to registry implementation (Phase-1 core question, answered in WSG-SR7 §2) |
| AC-WSG-SR8 — how RegistryHub differs from the Registry | §3 + §4: steward vs authority; stateless service plane vs authoritative estate; gatekeeping vs authorship |

---

# WSG-SR7 — RegistryHub Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01 (§13 WSG-SR7; §14 acceptance criteria; §16 authority intent)
> Workstream: T17-W1 WS-G · Programme: ECOS-F:17 · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SERVICE-REALISATION-01-DISPOSITION-01)
> Consolidates: WSG-SR1 (inventory) · WSG-SR2 (command model) · WSG-SR3 (surface matrix) · WSG-SR4 (scaling) · WSG-SR5 (storage) · WSG-SR6 (authority boundary).
> Evidence discipline: Fact = verified; Inference = derived; confidence HIGH (~87%).

## 1. Determination of record

**RegistryHub is definable as the first fully-defined stewardship service
implementation pattern — a stateless, read-plane service over the authoritative
registry estate, with governance-coupled writes remaining at the steward surface
and dissemination flowing one-way with disclosed register revision.**

- Phase-1 scope was definition-only (commission §3); **no code was changed** and
  no service was implemented. The determination defines the pattern a subsequent
  implementation commission realises.
- The registry read plane already exists on CLI and SDK surfaces (Fact); Phase 1
  contributes the *service pattern*, not new capability — except one defined
  new semantic: `registry resolve` (ADR-0153-conformant, fail-closed,
  single-classification).

## 2. The Phase-1 core question answered

**How does an operational runtime consume registry functionality without
coupling itself to registry implementation?**

Through the service pattern of record:

1. **Consume through declared operation surfaces, not implementation.** Consumers
   use the registry operation set (list/inspect/query/resolve/families/validate)
   over the certified provider contract — never registry internals. The gating
   discipline is repository-layer Registry Mode, provider-portable by
   construction (WSG-SR5 §1), so consumers are decoupled from store engine,
   estate layout and admission internals alike.
2. **Consume revision-consistent meaning.** Every read is conformed to
   RegisterRevision 18 (RM-1, sourced never invented); every disseminated copy
   discloses its revision; staleness refuses rather than silently serves
   (RC-05 posture). Consumers couple to *revision-stamped meaning*, not to
   estate state.
3. **Consume through stewardship ownership.** The service surface is the
   RegistryHub stewardship domain's declared duty (Family Review, Registry
   Inspection; WSG-D3/D5), so consumer coupling is to a stewardship
   responsibility, which is precisely the commission §2 principle.

## 3. Acceptance criteria (commission §14)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-WSG-SR1 | Registry capabilities mapped | **SATISFIED** | 10-capability inventory with doctrine bases (WSG-SR1 §2) |
| AC-WSG-SR2 | Command surfaces defined | **SATISFIED** | six-command model with semantics + surface verdicts (WSG-SR2 §2), Makefile posture explicit (WSG-SR2 §1, §4) |
| AC-WSG-SR3 | Authority boundaries explicit | **SATISFIED** | role table + steward placement (WSG-SR6 §2–§3) |
| AC-WSG-SR4 | Scaling characteristics documented | **SATISFIED** | SR-1..SR-4 answered with verdicts (WSG-SR4 §2–§6) |
| AC-WSG-SR5 | Storage suitability documented | **SATISFIED** | fs/sqlite/postgres verdicts + AR-1..AR-3 (WSG-SR5 §1–§4) |
| AC-WSG-SR6 | Authority vs dissemination split explained | **SATISFIED** | one-directional flow + independent role classification (WSG-SR6 §1–§4) |
| AC-WSG-SR7 | Independent reviewer can explain why RegistryHub exists | **SATISFIED** | §2 of this report: consume registry capability without coupling to registry implementation, under stewardship ownership |
| AC-WSG-SR8 | Independent reviewer can explain how RegistryHub differs from the Registry | **SATISFIED** | steward vs authority; stateless service plane vs authoritative estate; gatekeeping vs authorship; four structural preventions of the §15 failure mode (WSG-SR6 §3–§4) |

## 4. Commission questions ledger

| Question | Answer of record | Where |
|---|---|---|
| SR-1 readers without coordination | Yes — stateless read plane, revision-consistent | WSG-SR4 §2 |
| SR-2 write governance coupling | Yes — mandatory (RM-1/RM-2) | WSG-SR4 §3 |
| SR-3 reads from disseminated copies | Yes, conditionally — revision-disclosed | WSG-SR4 §4 |
| SR-4 caches without authority | Yes, conditionally — governed promotion only | WSG-SR4 §5 |
| AR-1 filesystem operation | Yes — operational today (default provider) | WSG-SR5 §2 |
| AR-2 SQLite insufficiency point | Concurrent writers / networked fan-in / definition fan-in growth | WSG-SR5 §3 |
| AR-3 Postgres-preferred functions | Concurrent definition writes; multi-service fan-in; operational-scale reconcile/audit; future write APIs | WSG-SR5 §4 |
| AR-4 dissemination location | Exchange/locality boundary, never the authoritative store | WSG-SR5 §5 |
| AR-5 authority | The Registry (ADR-0151..0159 + estates); RegistryHub is steward | WSG-SR5 §6, WSG-SR6 §5 |
| Command surfaces CLI/SDK/API/Hybrid | Hybrid — CLI + SDK; Service API deferred (OUTCOME-C) | WSG-SR2 §1 |

## 5. The service pattern of record (commission §16 — reference model for successor services)

The RegistryHub pattern, generalised for Pathfinder, Synthesis, Governance,
Iceberg and future service realisation:

```
STEWARDSHIP DOMAIN (responsibility of record — WSG-D3/D5)
   ↓ derives (never invents) the service boundary
SERVICE PLANE
   ├─ read plane: stateless resolution against primary truth (SI-1 posture)
   ├─ write plane: governance-gated at the single authoritative boundary
   │   (steward surface in early phases; service APIs only by later,
   │    explicitly gated commission)
   └─ dissemination: one-way, revision-disclosed, subordinate copies
AUTHORITY remains doctrine + estate; the service never accumulates it
FAILURE posture: fail-closed everywhere; staleness refuses; no silent fallback
STORAGE: chosen per scale posture (responsibility-property, WSG-D2), never
   per convenience; governance portability is structural
COMMANDS: operator grammar (CLI) + developer facade (SDK) + deferred service
   API — hybrid, per maturity, never everything-public
```

**Inference:** the pattern's transferable invariants are (1) stewardship
derivation, (2) stateless read plane, (3) governance-gated write plane,
(4) revision-disclosed one-way dissemination, (5) fail-closed posture, and
(6) hybrid surface maturity. Each successor service must disposition these six
explicitly — they are the proposed standing constraints on Phases 2–6.

## 6. Carry-forward and next steps of record

- **New work item defined:** `registry resolve` (CLI subcommand + SDK facade)
  per ADR-0153 — the only Phase-1 item requiring new implementation; additive;
  no runtime-behaviour change to existing operations; Makefile unchanged
  (`lattice` already in `CMDS`; subcommands are not binaries — standing
  instruction honoured).
- **Naming decisions deferred to implementation under CF-WSG-4:** whether
  `list`/`inspect` land as new verbs or as operator aliases over
  `enumerate`/`search`/`query`/`audit` (WSG-SR2 §2).
- **Phases 2–6 queue:** Pathfinder → Synthesis → Governance → Iceberg →
  Cross-Service Integration Assessment, each consuming the §5 pattern.
- **Standing constraints proposed of record:** SDK-C1..C6 heritage applies to
  any SDK-side service facade; AG-4/WS-S gates all service write APIs and trust
  claims; CF-WSS-1/2 remain WS-S-scope.
- **Not done here (by scope):** no service implementation, no Service API, no
  registry write API, no federation/trust realisation, no `lrv` change, no
  commit, no registry mutation.

## 7. Authority observation echoed

The most important outcome of Phase 1 is clarity, and the clarity achieved is
this: **RegistryHub exists to serve the Registry, and everything about the
defined pattern — statelessness, one-way dissemination, revision disclosure,
governance-gated writes — is arranged so that it can never quietly become the
Registry.** The pattern is ready to be the reference model for the operational
service layer of Lattice.

**Posture:** EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-
SERVICE-REALISATION-01-DISPOSITION-01) · ALL PHASE-1 ACCEPTANCE CRITERIA
SATISFIED · UNCOMMITTED (G-11/G-12). SP-1..SP-6 elevated to programme
guidance by the disposition (§9); Phases 2–6 shall disposition them
explicitly before implementation (disposition §11).

---

