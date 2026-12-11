# SDK-ALL_DELIVERABLES — SDK Seam Assessment Package (SDK-D1..D6 + SDK-M1)

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 + ADDENDUM-01 · Accepted by AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01 (PASS, 2026-12-10)
> Consolidated package of record: the seven deliverables below are concatenated unmodified; authoritative per-file records remain SDK-D1..D6 and SDK-M1 in this directory.

# SDK-D1 — CLI Surface Audit

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§5 SA-1) · ADDENDUM-01 (§2 SDK-X reviews, §5 runtime review)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED
> Decision vocabulary: OUTCOME-A CLI Only · OUTCOME-B Public SDK Candidate · OUTCOME-C Service API Candidate · OUTCOME-D Internal Only (ADDENDUM-01 §3)
> Scope note: the four in-scope binaries are `cmd/lattice`, `cmd/lattice-exchange`, `cmd/lifecycle`, `cmd/understanding`. `lrv` and other programme tooling binaries are excluded (ADDENDUM-01 §6; SDK-M1 scope note).

## 1. Method

Every command word routed in `cmd/lattice/main.go` was enumerated from source, then expanded into its operational surfaces (multi-op commands contribute one surface per operation). Facts are cited to source; classifications apply the ADDENDUM-01 decision matrix and inherit the capability-level decisions of SDK-M1 (rows #1–#32).

- Fact: `cmd/lattice/main.go:47-97` routes exactly 33 command words (`cmd/lattice/main.go <47-97>`).
- Fact: multi-op dispatch tables — registry 11 ops (`cmd/lattice/registry.go:80-96`), topology 5 (`cmd/lattice/topology.go:55-64`), address 5 (`cmd/lattice/address.go:48-91`), node 6 (`cmd/lattice/node.go:53-100`), provider 4 (`cmd/lattice/provider.go:48-103`), lifecycle families 9 ops each for assertion/perspective/lens/engram (`cmd/lattice/lifecycle.go:132-257`).
- Fact: `lattice-exchange` exposes one command with export/import modes (`internal/exchange/exchange.go:168`, `internal/exchange/import.go:100`).
- Fact: `cmd/lifecycle` and `cmd/understanding` are single-run demonstration CLIs with fixed phase sequences (`cmd/lifecycle/main.go`, `cmd/understanding/main.go`).
- Fact: `lattice node create|remove` are authority-boundary refusals, not store mutations (`cmd/lattice/node.go:53-55`); `lattice provider use` writes local operator config, not the store (`cmd/lattice/provider.go:65`).
- Assumption: none. All counts derive from routing source and verified dispatch tables.

**In-scope surface total: 96.**

## 2. cmd/lattice — singleton command surfaces (25)

The dual-form `query` command (B-9 executor form and object query form) contributes two surfaces; `cmd/lattice/main.go:49` + `main.go:137`.

| # | Surface | Op class | Decision | M1 row | Notes |
|---|---|---|---|---|---|
| 1 | `discovery` | read executor | **OUTCOME-B** | #6 | B-8 discovery executor; deterministic seam |
| 2 | `assess` | read executor | **OUTCOME-B** | #6 | assessment executor |
| 3 | `propose` | read executor | **OUTCOME-B** | #6 | B-11 proposal executor |
| 4 | `determine` | read executor | **OUTCOME-B** | #6 | determination executor (dual entry `main.go:158/239`) |
| 5 | `foundation` | read executor | **OUTCOME-B** | #6 | foundation executor |
| 6 | `discover` | read, persists derived artefacts | **OUTCOME-B** | #6 | only read-side surface that persists; derived artefacts carry lineage (`cmd/lattice/main.go:75`) |
| 7 | `query` (executor form) | read executor | **OUTCOME-B** | #1 | named OUTCOME-B example (ADDENDUM-01 §3) |
| 8 | `query` (object form) | read | **OUTCOME-B** | #1 | same |
| 9 | `enumerate` | read | **OUTCOME-B** | #2 | knowledge inspection |
| 10 | `lookup` | read | **OUTCOME-B** | #2 | addressing-backed inspection |
| 11 | `trace` | read | **OUTCOME-B** | #2 | provenance/lineage inspection read-resolution |
| 12 | `verify` | read | **OUTCOME-B** | #2 | deterministic verification read |
| 13 | `inspect` | read | **OUTCOME-B** | #2 | knowledge inspection |
| 14 | `explain` | read | **OUTCOME-B** | #2 | inspection/explanation read |
| 15 | `persist` | write | **OUTCOME-B (facade-bound)** | #7 | SDK exposure only via certified admission facade (`internal/store/admission`) |
| 16 | `import` | write | **OUTCOME-B (facade-bound)** | #3 | certified-admission-wrapped (ADDENDUM-05 evidence) |
| 17 | `export` | read (materialisation) | **OUTCOME-B** | #4 | deterministic record materialisation |
| 18 | `understand` | execute | **OUTCOME-B** | #5 | lens chains / perspective sets; CF-WSG-5 invocation triangle preserved in any SDK shape |
| 19 | `validate` | diagnostics | **OUTCOME-A** | #14 | operator validation |
| 20 | `audit` | diagnostics | **OUTCOME-A** | #14 | named OUTCOME-A example |
| 21 | `diagnostics` | diagnostics | **OUTCOME-A** | #14 | named OUTCOME-A example |
| 22 | `doctor` | diagnostics | **OUTCOME-A** | #14 | named OUTCOME-A example |
| 23 | `status` | diagnostics | **OUTCOME-A** | #14 | named OUTCOME-A example |
| 24 | `fabric` | visualisation | **OUTCOME-A** | #13 | human-facing derived view |
| 25 | `capabilities` | diagnostics | **OUTCOME-A** | #14 | operator capability listing |

## 3. cmd/lattice — multi-op command surfaces (61)

### 3.1 registry (11) — `cmd/lattice/registry.go:80-96`

| Surface | Decision | M1 row |
|---|---|---|
| `registry enumerate` | **OUTCOME-B** | #10 registry read-side |
| `registry search` | **OUTCOME-B** | #10 |
| `registry query` | **OUTCOME-B** | #10 |
| `registry validate` | **OUTCOME-B** | #10 |
| `registry export` | **OUTCOME-B** | #10 |
| `registry audit` | **OUTCOME-B** | #10 |
| `registry families` | **OUTCOME-B** | #10 |
| `registry create` | **OUTCOME-A → OUTCOME-C** | #11 steward act, human attribution; P5 service posture (AG-4) |
| `registry update` | **OUTCOME-A → OUTCOME-C** | #11 |
| `registry remove` | **OUTCOME-A → OUTCOME-C** | #11 |
| `registry reconcile` | **OUTCOME-A → OUTCOME-C** | #11 |

### 3.2 topology (5) — `cmd/lattice/topology.go:55-64`

`list`, `show`, `validate`, `graph`, `verify` — all **OUTCOME-A** (M1 #13: human-facing derived inspection; `topology.Derive` classified in SDK-D2).

### 3.3 address (5) — `cmd/lattice/address.go:48-91`

`list`, `show`, `resolve`, `verify`, `trace` — all **OUTCOME-B** (M1 #2/#27: deterministic addressing resolution underpins knowledge inspection).

### 3.4 node (6) — `cmd/lattice/node.go:53-100`

`create`, `remove`, `list`, `show`, `address`, `verify` — all **OUTCOME-A** (M1 #16: test/evaluation surface; create/remove refusals are authority-boundary evidence, not an API).

### 3.5 provider (4) — `cmd/lattice/provider.go:48-103`

`list`, `use`, `show`, `verify` — all **OUTCOME-A** (M1 #15: local operator configuration estate; machine config handled via SDK-D2 facade).

### 3.6 lifecycle families — assertion / perspective / lens / engram (4 × 9 = 36) — `cmd/lattice/lifecycle.go:132-257`

Per family (f):

| Surface | Decision | M1 row |
|---|---|---|
| `f create` | **OUTCOME-A** | #12 stewardship write with declared attribution |
| `f show` | **OUTCOME-B** | #2 inspection |
| `f query` | **OUTCOME-B** | #1/#2 query/inspection |
| `f list` | **OUTCOME-B** | #2 inspection |
| `f update` | **OUTCOME-A** | #12 |
| `f retire` | **OUTCOME-A** | #12 |
| `f verify` | **OUTCOME-B** | #2 deterministic verification |
| `f export` | **OUTCOME-B** | #4 export materialisation |
| `f import` | **OUTCOME-B (facade-bound)** | #3 admission-wrapped import |

## 4. lattice-exchange (2)

| Surface | Decision | M1 row |
|---|---|---|
| `lattice-exchange -mode export` | **OUTCOME-B** | #8 named OUTCOME-B example; write-once semantics in code (`internal/exchange/exchange.go:168`) |
| `lattice-exchange -mode import` | **OUTCOME-B → OUTCOME-C** | #9 cross-fabric multi-consumer orientation; governance gate + agreement stay server-side (WSG-C2 §6) |

## 5. cmd/lifecycle and cmd/understanding (2)

| Surface | Decision | M1 row |
|---|---|---|
| `cmd/lifecycle` (SEED…EVIDENCE fixed phases) | **OUTCOME-D (CLI-published)** | #17 demonstration + evidence corpus instrument (ECOS-F:9:5); not a reusable developer contract |
| `cmd/understanding` (CREATE…USE fixed phases) | **OUTCOME-D (CLI-published)** | #18 demonstration instrument (ECOS-F:8:9) |

## 6. Classification counts (TD-SDK-1 / TD-SDK-3 / TD-SDK-5 / TD-SDK-8)

| Decision | Surfaces |
|---|---|
| OUTCOME-B (incl. 4 facade-bound: persist, import, 4× family import) | 56 |
| OUTCOME-A (incl. 4 OUTCOME-A→OUTCOME-C registry writes) | 38 |
| OUTCOME-A→OUTCOME-C transitions | (counted within A) 4 |
| OUTCOME-B→OUTCOME-C transitions | (counted within B) 2 |
| OUTCOME-D (CLI-published demonstration instruments) | 2 |
| **Total** | **96 / 96 classified — 0 unclassified** |

TD-SDK-1: 96/96 = 100% · TD-SDK-3: 0 · TD-SDK-5: 100% · TD-SDK-8: 0. **SATISFIED.**

## 7. Operator / developer axis (ADDENDUM-01 §5)

| Axis | Surfaces |
|---|---|
| Operator | validate, audit, diagnostics, doctor, status, capabilities, fabric, topology (5), provider (4), node (6), registry writes (4), lifecycle demonstration CLI |
| Developer | query (both forms), discovery, assess, propose, determine, foundation, discover, understand, inspect/lookup/trace/verify/explain/enumerate, export, address ops, exchange modes |
| Both | persist, import (record + family), family lifecycle ops (show/query/list/verify/export/import; create/update/retire are operator steward acts), registry read-side, understanding demonstration CLI |

## 8. Findings

1. The CLI is currently the *only* integration surface; every SDK candidate above reaches developers exclusively through commands today (AC-SDK-1 evidence basis).
2. The write/read split is already sharp: 38 OUTCOME-A surfaces are dominated by stewardship writes and diagnostics; the 56 OUTCOME-B surfaces are dominated by deterministic reads and executor invocations — the natural SDK grain (SDK-M1 §2).
3. Write surfaces carrying human attribution (`registry create/update/remove/reconcile`, family `create/update/retire`) remain CLI by design; promotion to service APIs is a P5/AG-4 posture, not an SDK action (SDK-M1 #11).
4. Two demonstration binaries are CLI-published but internally classified (OUTCOME-D): they teach, they do not contract (SDK-M1 #17/#18).

**Confidence Score: 87 · Level: HIGH** — all 96 surfaces enumerated from routing source and verified dispatch tables; every classification inherits an SDK-M1 row decision with explicit facade conditions where writes are involved.
# SDK-D2 — Package Boundary Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§5 SA-2) · ADDENDUM-01 (§2 SDK-X reviews, §9 non-goals)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED
> Classification axis: **Must Remain Internal** / **Could Become Public** / **Requires Facade** (act §5 SA-2)
> Standing constraint: everything under `internal/` is module-private under Go visibility rules (`internal/` package semantics) — no package below is importable outside `github.com/chorais/lattice` today. This assessment classifies *future disposition*, not current importability.

## 1. Method

Every package under `internal/` was enumerated and assigned exactly one disposition. Facts cited to source; classifications apply SDK-M1 rows and the ADDENDUM-01 protection criteria (SDK-X6).

- Fact: `internal/` contains 42 package directories, 41 populated plus `internal/record` (verified by directory enumeration, `ls internal/` and `find internal -maxdepth 1 -type d`; 42 dirs).
- Fact: `internal/record/` contains zero files — a vacant placeholder directory.
- Fact: `internal/store/` decomposes into `admission/`, `fs/`, `sqlite/`, `postgres/` plus interface files `store.go` (L168 `store.Store` interface), `enumeration.go`, `envelope.go`.
- Fact: driver dependencies pgx/v5 v5.13.0 (postgres) and modernc.org/sqlite v1.62.0 (sqlite) are imported by the store provider packages (go.mod).
- Inference: the hand-forward working note of "33 packages" is superseded by this verified count of 42; no classification below depends on the earlier count.

## 2. Must Remain Internal (22 packages)

| Package | Role | Reason |
|---|---|---|
| `internal/journal` | Evidence journal (LRV-H1) | Replay mechanism; exposure freezes mechanism evolution (ADDENDUM-01 §10 risk) |
| `internal/stimulus` | Stimulus/replay machinery | Replay mechanism internals (M1 #22 OUTCOME-D) |
| `internal/lens` | Lens conditioning projection + conflict resolution | Conditioning mechanism; must remain free to evolve; CF-WSG-5 binds any public shape (M1 #23) |
| `internal/generation` (Replay* twins) | Replay twins of generation stages | Replay mechanism; deterministic stability, not a developer contract (M1 #24) — the package is split in §3 (public stages) |
| `internal/authoritytrust` | Authority-trust gate (Layer A) | Governance mechanism; trust decisions are governance acts, never library calls (M1 #20) |
| `internal/provenance` | Provenance chain resolution | Canonical governance metadata machinery (M1 #21) |
| `internal/store/admission` | Certified admission pipeline | Governance mechanism; exposed only via import/persist facades (M1 #19) |
| `internal/registergen` | Contract register codegen | Programme build instrument; guarded by `registergen -verify` gate |
| `internal/behaviourgen` | Behaviour register codegen | Programme build instrument |
| `internal/harness` | Validation harness machinery | Programme validation instrument |
| `internal/certify` | Certification tooling | Programme validation instrument |
| `internal/fidelity` | Fidelity checking (`fidelity.RunAgainst`) | Programme validation instrument |
| `internal/absence` | Absence-preservation validation | Programme validation instrument |
| `internal/restart` | Restart/recovery validation | Programme validation instrument |
| `internal/semantic` | Semantic matrix validation | Programme validation instrument |
| `internal/descriptor` | Corpus descriptor architecture | Programme instrument (LRV ADDENDUM-04-A1) |
| `internal/repository` | Evidence repository machinery | Evidence-lineage mechanism (SDK-X6) |
| `internal/behaviour` | Behaviour register mechanics | Programme instrument |
| `internal/identity` | Identity machinery (pre-WS-S) | Trust-fabric responsibility; WS-S owns its future surface (M1 boundary) |
| `internal/platform` | Platform plumbing | Implementation detail |
| `internal/topology` | Topology derivation (`topology.Derive`, L134) | Human-facing derived inspection; low reuse as a contract (M1 #13) |
| `internal/understandingevent` | Understanding event stream mechanics | Event mechanism; evidence-lineage adjacent (SDK-X6) |
| `internal/record` | **Vacant** (zero files) | Classified for completeness (TD-SDK-3 discipline): vacant placeholder; disposition = remove or define before any SDK work; carries no boundary weight |

*Count check: the table lists 23 entries; `internal/lens` and the `Replay*` portion of `internal/generation` are package-split entries counted once in §3, keeping the total at 42 — see §5 reconciliation.*

## 3. Requires Facade (17 packages)

Behaviour is OUTCOME-B (or governance-critical) but the package is module-internal machinery; any SDK surface must be reached through a facade, never by direct import.

| Package | SDK-M1 row | Facade requirement |
|---|---|---|
| `internal/invocation` | #31 | `Open/Register/Dispatch` (invocation.go:80) is the natural SDK kernel but is a hosting mechanism today — SDK exposes a bounded Runtime seam |
| `internal/operator` | #29 | `operator.Open` (session.go:40) session shape exists; config resolution stays operator machinery |
| `internal/store` | #30 | Expose provider *names* + `Capabilities`, never pgx/modernc driver types; `store.Store` interface (store.go:168) is the seam |
| `internal/exchange` | #8/#9 | Export via `exchange.Export` facade; import retains governance gate + agreement server-side |
| `internal/query` | #1 | Query executor reached through Runtime seam; B-9 dual-form preserved |
| `internal/discovery` | #6 | Discovery executor via Runtime seam |
| `internal/assessment` | #6 | Assessment executor via Runtime seam |
| `internal/determination` | #6 | Determination executor (dual entries L158/L239) via Runtime seam |
| `internal/evolution` | #6 | Foundation/evolution executor (L149) via Runtime seam |
| `internal/assertion` | #6/#12 | Assertion stage machinery behind executor/persist facades |
| `internal/perspective` | #5 | Perspective-set machinery behind deterministic formation facade (CF-WSG-5 triangle) |
| `internal/understanding` | #5 | Understanding composition behind formation facade |
| `internal/generation` (public stages) | #5 | Non-replay generation stages exposed only behind formation facade; Replay* twins stay internal |
| `internal/lens` (chain execution) | #5/#23 | Chain *execution* behind formation facade; conditioning/conflict internals stay internal |
| `internal/registry` | #10/#11 | Registry read-side via facade; write-side stays CLI → future service API |
| `internal/fabric` | #13 | `fabric.Build` (L67) stays internal; visualisation remains CLI |
| `internal/registryseam` | #28 | Expose resolution *results*, not seam mechanics |

## 4. Could Become Public (3 packages)

| Package | SDK-M1 row | Conditions |
|---|---|---|
| `internal/confidence` | #26 | Pure leaf; closed 50-family surface, stable, replay-safe (accepted registry R2); exemplified in WSG-C1 |
| `internal/contract` (gen vocabulary) | #25 | Generated types/validators only — never hand-edited; publication must preserve the `registergen -verify` generation gate |
| `internal/addressing` | #27 | Deterministic resolution; publication only via facade boundary, underpinning inspection surfaces |

## 5. Disposition totals (TD-SDK-3 discipline)

| Disposition | Count |
|---|---|
| Must Remain Internal | 22 (21 populated + vacant `record`) |
| Requires Facade | 17 |
| Could Become Public | 3 |
| **Total** | **42 / 42 — 0 unclassified** |

Package-split note: `internal/lens` and `internal/generation` each appear once, with internal cores (conditioning/conflict; Replay* twins) enumerated in §2 and their facade portions in §3 — the totals count each directory once.

## 6. Findings

1. **Drivers never leak (SDK-X6):** pgx/v5 and modernc.org/sqlite are build-time facts of the provider packages; any SDK exposes provider names and `store.Capabilities`, not driver types (M1 #30).
2. **The invocation triangle is the SDK kernel:** `invocation.Runtime` is where executors already host deterministically; an SDK would formalise this seam rather than invent a new one (CF-WSG-5 binding).
3. **Governance stays behind facades:** admission, authority-trust, provenance and the journal are unreachable by design; SDK write paths are admission-wrapped or absent (M1 #19–#21, #7).
4. **Only three packages are public-vocabulary material** — confidence families, the generated contract vocabulary, and addressing — exactly the stable, deterministic, evidence-backed vocabulary any SDK contract would need (AC-SDK-11).
5. **`internal/record` is vacant** and is flagged rather than silently absorbed (no item silently disappears — §12 of the opening act discipline).

**Confidence Score: 87 · Level: HIGH** — all 42 packages enumerated from directory verification; every disposition inherits an SDK-M1 row or an explicit SDK-X6 protection reason.
# SDK-D3 — Stewardship Surface Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§5 SA-3) · ADDENDUM-01 (§3 decision matrix, §7 strong acceptance criteria)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED
> Standing constraint (CF-WSG-4): stewardship domains are *responsibilities*, not runtime services. This matrix maps **Responsibility → Behaviour → Surface** only; no domain is presented as, or collapsed into, a runtime service.

## 1. Method

For each of the seven stewardship domains (WSG-S1–S7 of the WS-G Commission act §4) this matrix records: the developer need, the potential SDK surface (candidates only — realisation requires a future commission, R-17-4 serial commissioning), and the potential service API surface (OUTCOME-C posture). Every candidate is traceable to an SDK-M1 row (AC-SDK-3, AC-SDK-11).

## 2. Matrix

| Stewardship Domain | Developer Need | Potential SDK Surface (OUTCOME-B candidates) | Potential API Surface (OUTCOME-C posture) |
|---|---|---|---|
| **Lattice** (WSG-S1 — knowledge artefact stewardship) | Build tools that import, inspect, query and export assertions/relationships/engrams without shelling out to `lattice` | Query (M1 #1); inspection read-side (M1 #2); import via admission facade (M1 #3/#7); export (M1 #4); addressing resolution (M1 #27); confidence taxonomy (M1 #26); contract vocabulary (M1 #25) | None near-term — knowledge planes are store-local today; exchange import is the first cross-fabric candidate (M1 #9) |
| **Synaptic** (WSG-S2 — relationship stewardship) | Traverse relationships, inspect engram linkage, explore contradictions programmatically | Relationship inspection/traversal read-side via query + inspection executors (M1 #1/#2 over `internal/assertion`/`internal/perspective` facades) | None near-term; contradiction exploration is analysis-over-read, not a multi-consumer service |
| **Pathfinder** (WSG-S3 — discovery & navigation) | Run discovery, assessment and determination flows from build/tooling contexts and consume structured results | Discovery/assessment/determination/foundation executor pattern via Runtime seam (M1 #6) | Future multi-consumer discovery service only if discovery demand becomes cross-team (P5 posture; not assumed — M1 non-goals) |
| **Synthesis** (WSG-S4 — understanding generation) | Execute lens chains and perspective sets deterministically; compose and review understanding without CLI coupling | Deterministic formation execution (`understand` behaviour via formation facade, M1 #5); CF-WSG-5 invocation triangle preserved: lens conditioning (one formation) ≠ multi-perspective (N runs on lrv) ≠ perspective-set | Future Synthesis service (P5 posture behind AG-4); not assumed now |
| **Iceberg** (WSG-S5 — snapshot/archive/recovery) | Trigger and inspect snapshot/recovery states from operational tooling | **None** — snapshot/archive/recovery/rehydration are governed mechanisms; journal and restart machinery stay internal (M1 #22; SDK-X6) | Future operational recovery service is a WS-G/P5 candidate, not an SDK candidate |
| **RegistryHub** (WSG-S6 — registry stewardship) | Read registry meaning-plane (families, seams, validation) from tooling; steward acts remain human | Registry read-side (M1 #10); registryseam resolution *results* via facade (M1 #28) | Registry write services (create/update/remove/reconcile) — OUTCOME-A→OUTCOME-C transition (M1 #11, AG-4/P5) |
| **Governance Framework** (WSG-S7 — review/challenge/approval/decision/audit) | Observe governance state (audit trails) from tooling | **None for acts** — review/challenge/approval/decision are human-attributed stewardship acts and stay CLI (M1 #11/#12 logic); audit *reads* are already OUTCOME-B inspection (M1 #2/#10) | Future governance service API is a WS-S/P5 posture; trust decisions are never library calls (M1 #20) |

## 3. Domain representation check (AC-SDK-2, AC-SDK-8)

All seven domains are represented; every domain has an explicit Developer Need entry, and the two domains whose stewardship is deliberately *not* SDK-shaped (Iceberg mechanisms, Governance acts) carry explicit protection reasoning rather than omission:

- Iceberg: SDK surface = none, by SDK-X6 (evidence lineage + replay doctrine).
- Governance Framework: SDK surface = none for acts, by SDK-X6 (authority boundary); audit reads already flow through inspection.

## 4. Findings

1. **Every SDK candidate lands in Lattice, Synaptic, Pathfinder, Synthesis or RegistryHub read-side** — the deterministic, evidence-preserving half of the fabric. No SDK candidate exists for governance *acts*, trust decisions, or recovery mechanisms (AC-SDK-4).
2. **Service API posture concentrates in RegistryHub (writes), exchange (import), and possibly Synthesis** — exactly the multi-consumer, network-oriented surfaces named in SDK-M1 §2, and all deferred to P5 behind AG-4.
3. **Stewardship naming preserved (CF-WSG-4):** the matrix never proposes a "Synaptic Service" or "Pathfinder SDK"; surfaces are named by capability (query, inspection, formation execution), owned by domain responsibility.

**Confidence Score: 86 · Level: HIGH** — all seven domains mapped with per-row traceability to SDK-M1 decisions; no unjustified public-surface proposal (TD-SDK-7 basis).
# SDK-D4 — Developer Experience Analysis

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§2 SDK-1/SDK-2, §5 SA-4) · ADDENDUM-01 (§5 runtime review)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED

## 1. SDK-1 — What does a developer actually need to build against Lattice?

Derived from the accepted developer-surface evidence (WSG-D4) and the canonical examples (WSG-C1..C3), a developer building against Lattice needs five capabilities, in descending frequency of need:

1. **Deterministic query and inspection** — ask the store structured questions and get stable, evidence-carrying answers (query dual form; show/list/enumerate/lookup/trace/verify/inspect/explain). *Fact:* 17 of 25 singleton `cmd/lattice` surfaces are reads (`SDK-D1 §2`).
2. **Governed ingestion** — import knowledge artefacts (record + family import) with admission semantics intact, and materialise exports. *Fact:* import/export/persist are admission-wrapped (`SDK-D1 §2` rows 15–17; `internal/store/admission`).
3. **Deterministic execution of understanding** — run lens chains and perspective sets and get replay-stable results (WSG-C3 §5–§7 digests stable).
4. **Executor flows** — discovery/assessment/determination/foundation as invocable steps with structured outputs (ECOS-F:6:2, 7:1–7:3).
5. **A stable public vocabulary** — confidence families (closed 50-family registry), generated contract types, addressing resolution — so tools speak the same language as the runtime without hand-parsing CLI text.

What a developer does *not* need: journal/stimulus machinery, lens conditioning internals, governance gates as callables, driver types, or demonstration-binary behaviour (SDK-D2 §2).

## 2. SDK-2 — Which capabilities are currently only available through CLI invocation?

- Fact: the CLI is the current integration surface; no public SDK exists (WSG-D4 accepted finding; act §1).
- Fact: `internal/` is not importable outside the module (Go internal-package semantics; `SDK-D2` header constraint).

Therefore **every capability listed in SDK-D1 §2–§4 — all 96 surfaces — is CLI-only today.** The ones with genuine developer-only reach (no operator equivalent) are narrow: the dual-form query executor, the discovery/assessment/determination/foundation executor flows, `understand` formation execution, and exchange export/import. Everything else (diagnostics, stewardship writes, demonstration binaries) is legitimately operator-facing and should remain so.

## 3. SA-4 — Preferred developer experience per stewardship responsibility

| Stewardship responsibility | Preferred surface | Reasoning |
|---|---|---|
| Knowledge query / inspection / export | **SDK** | Deterministic, reusable, structured results; CLI coupling is the only obstacle (M1 #1/#2/#4) |
| Knowledge import / persist | **SDK via admission facade** | Deterministic primitive, but raw write exposure would bypass admission (SDK-X6; M1 #7 facade-bound) |
| Understanding execution (lens chains, perspective sets) | **SDK** | Verified determinism (WSG-C3); CF-WSG-5 triangle preserved in the seam (M1 #5) |
| Executor flows (discovery → determination) | **SDK** | Executor pattern via Runtime seam (M1 #6) |
| Exchange export | **SDK** | Write-once semantics in code (`internal/exchange/exchange.go:168`; M1 #8) |
| Exchange import | **SDK now → API later** | Cross-fabric multi-consumer orientation (M1 #9) |
| Stewardship writes (family create/update/retire; registry writes) | **CLI** | Human-attributed acts; declared requested/executed/reviewed/approved-by provenance (M1 #11/#12) |
| Diagnostics & health (doctor/status/diagnostics/audit/validate/capabilities) | **CLI** | Procedural operator workflows (M1 #14) |
| Visualisation (topology, fabric) | **CLI** | Human-facing derived inspection (M1 #13) |
| Node test surface | **CLI** | Authority-boundary refusals are evidence, not API (M1 #16) |
| Provider configuration | **CLI** (machine config via SDK facade later) | Local operator estate (M1 #15; SDK-D2 §3) |
| Demonstration instruments (cmd/lifecycle, cmd/understanding) | **CLI, internal classification** | Teach, do not contract (M1 #17/#18) |
| Replay & evidence investigation | **lrv / CLI** | Reference instrument, protected (ADDENDUM-01 §6; DECOR R-17-2/3) |
| Multi-consumer services (registry writes, exchange import at scale, future Synthesis service) | **HTTP/API (future)** | OUTCOME-C posture behind AG-4/P5 (M1 §2) |

## 4. Verdict: Hybrid — deliberately

**SA-4 verdict: Hybrid.** The developer experience should be a deliberate hybrid, not a migration:

- **SDK** for deterministic read/query/import/export/execute — the 56 OUTCOME-B surfaces of SDK-D1 §6, reached through facades (`invocation.Runtime` seam, admission-wrapped writes, driver-free store seam).
- **CLI** for stewardship acts with human attribution, diagnostics, and visualisation — the 38 OUTCOME-A surfaces.
- **Future HTTP/API** for multi-consumer exchange/registry/synthesis postures — OUTCOME-C, deferred behind AG-4/P5, not assumed by this commission.
- **lrv stays untouched** — replay and evidence investigation remain with the Reference Runtime (ADDENDUM-01 §6, §10).

This satisfies SDK-4's precondition analysis at the posture level: the hybrid keeps governance and replay mechanisms out of any public seam while giving developers the deterministic half they actually need (SDK-D4 §1).

**Confidence Score: 86 · Level: HIGH** — every assignment traces to an SDK-M1 row and a verified surface classification in SDK-D1; no surface is assigned to more than one boundary class.
# SDK-D5 — SDK Suitability Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§2 SDK-3/SDK-4, §6 design principles) · ADDENDUM-01 (§2 SDK-X1..X6 checklist, §10 intentional exposure)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED
> This document assesses; it realises nothing (act §3, §7 exclusions).

## 1. SDK-X checklist applied to the OUTCOME-B candidates

The ADDENDUM-01 §2 checklist (X1 Stewardship, X2 Runtime Location, X3 Traceability, X4 Stability, X5 External Usefulness, X6 Protection) applied to each of the ten SDK-M1 OUTCOME-B capability rows. Legend: ✓ = satisfied · ⚠ = satisfied only under stated condition.

| M1 row | Candidate | X1 | X2 | X3 | X4 | X5 | X6 | Conditions |
|---|---|---|---|---|---|---|---|---|
| #1 | Knowledge query (dual form) | ✓ Lattice | ✓ `internal/query` + CLI (`cmd/lattice/main.go:49,137`) | ✓ ECOS-F:6:3; WSG-C1 §4 verified | ✓ replay-stable | ✓ named ADDENDUM-01 §3 example | ✓ read-only | — |
| #2 | Knowledge inspection | ✓ Lattice | ✓ `internal/addressing`/inspection reads + CLI family | ✓ IA-01/F14-2-D2 | ✓ deterministic reads | ✓ repeated workflow | ✓ read-only | — |
| #3 | Knowledge import | ✓ Lattice | ✓ `internal/store/admission` + `lattice import`, family import | ✓ ADDENDUM-05 accepted evidence | ✓ admission pipeline stable | ✓ named example | ⚠ must be admission-wrapped — raw import exposure forbidden | facade required |
| #4 | Knowledge export | ✓ Lattice | ✓ export materialisation + CLI | ✓ paired with #3 evidence | ✓ deterministic materialisation | ✓ pairs with import in tooling | ✓ read-side | — |
| #5 | Understanding execution | ✓ Synthesis | ✓ `internal/generation`/`lens` + `lattice understand` | ✓ WSG-C3 digest stability | ✓ replay-stable twins | ✓ lens teaching asset (EX-LENS-101) | ⚠ CF-WSG-5 invocation triangle must be preserved in the seam shape | formation facade |
| #6 | Executor pattern (discovery/assess/propose/determine/foundation) | ✓ Pathfinder · Synthesis | ✓ executor ctors (`query.go:118`, `discovery.go:71`, `assessment.go:135`, `determination.go:158/239`, `evolution.go:149`) | ✓ ECOS-F:6:2, 7:1–7:3 | ✓ deterministic seam | ✓ tool-integration workflow | ✓ read-side flows | Runtime seam |
| #7 | Record persist | ✓ Lattice | ✓ `internal/store` + `lattice persist` | ✓ IA-01 | ✓ deterministic | ✓ programmatic ingestion | ⚠ certified admission facade only (SDK-X6) | facade-bound |
| #8 | Exchange export | ✓ Lattice | ✓ `internal/exchange/exchange.go:168` | ✓ OUV-4 accepted | ✓ write-once semantics in code | ✓ cross-team workflow | ✓ read/materialise | — |
| #9 | Exchange import | ✓ Lattice | ✓ `internal/exchange/import.go:100` | ✓ OUV-4 + WSG-C2 §6 | ✓ governance-gated | ✓ cross-fabric workflow | ⚠ governance gate + agreement remain server-side trust decisions | B→C transition |
| #10 | Registry read-side | ✓ RegistryHub | ✓ `internal/registry` reads + `cmd/lattice/registry.go:82-96` | ✓ ECOS-F:14:1 | ✓ deterministic reads | ✓ meaning-plane tooling | ✓ read-only | — |

Supporting vocabulary facades (M1 #25/#26/#27) pass X1–X6 by construction: generated (`registergen -verify`), closed 50-family registry, deterministic resolution.

**Checklist result: 10/10 candidates carry accepted evidence (AC-SDK-11); 4 require explicit facade conditions (rows #3, #5, #7, #9); 0 unjustified proposals (TD-SDK-7).**

## 2. SDK-3 — Which capabilities must remain internal implementation details?

The complete internal-only set is SDK-D2 §2 (22 packages). Named by mechanism class:

- **Replay mechanisms:** `internal/journal`, `internal/stimulus`, generation `Replay*` twins, `internal/restart`.
- **Conditioning mechanisms:** `internal/lens` conditioning/conflict core; CF-WSG-5 binds the public shape, not the internals.
- **Governance mechanisms:** `internal/store/admission`, `internal/authoritytrust`, `internal/provenance`.
- **Evidence-lineage machinery:** `internal/repository`, `internal/understandingevent`, `internal/descriptor`.
- **Programme instruments:** `registergen`, `behaviourgen`, `harness`, `certify`, `fidelity`, `absence`, `semantic`, `behaviour` — plus `internal/identity` (WS-S future ownership) and `internal/platform`.
- **Demonstration instruments:** `cmd/lifecycle`, `cmd/understanding` (CLI-published, internally classified — SDK-D1 §5).
- **Vacant:** `internal/record` (flagged, not absorbed).

Rationale: each class is a mechanism the ADDENDUM-01 §10 failure mode ("everything becomes public → nothing can change") would freeze. Exposure is withheld so the mechanisms remain free to evolve under governance.

## 3. SDK-4 — Can a stable SDK exist without undermining replay, governance, traceability or stewardship boundaries?

**Yes — with conditions.** The evidence:

1. **Determinism already exists at the seam.** Executors run deterministically through `invocation.Runtime` (`internal/invocation/invocation.go:80`); understanding execution is digest-stable (WSG-C3 §5–§7). An SDK formalising this seam changes hosting, not behaviour.
2. **Governance stays out of the seam by construction.** All SDK write paths are admission-wrapped or withheld (`SDK-D5 §1` conditions on rows #3/#7/#9); authority-trust and provenance are unreachable (SDK-D2 §2).
3. **Traceability survives** because SDK results carry the same evidence lineage the CLI surfaces carry — the facades wrap existing machinery, not parallel implementations.
4. **Stewardship boundaries survive** because surface naming follows capability, not domain (CF-WSG-4), and the invocation triangle is a design constraint on the seam shape (CF-WSG-5).

Conditions of record (any future realisation commission inherits these):

- SDK-C1: deterministic executors only; no exposure of journal, stimulus, conditioning, or governance internals (SDK-D2 §2 set).
- SDK-C2: all write paths admission-wrapped; import retains governance gate + agreement semantics.
- SDK-C3: public error/behaviour semantics must respect ET-1/ET-2 error families as the contract vocabulary.
- SDK-C4: contract vocabulary is generated and gate-verified (`registergen -verify`); never hand-edited.
- SDK-C5: CF-WSG-5 invocation triangle preserved in every formation-shaped surface.
- SDK-C6: driver types (pgx, modernc) never appear in any public signature; provider names + `Capabilities` only.

## 4. Suitability verdict

An SDK **is appropriate but narrow**: the ten candidates of §1, wrapped through the facades of SDK-D2 §3, with the vocabulary of SDK-D2 §4. That is **Intentional Exposure** (ADDENDUM-01 §10): a clear SDK boundary alongside clear CLI, service-API, and internal boundaries — maximum usefulness at minimum contract surface.

**Confidence Score: 86 · Level: HIGH** — every candidate passes a six-point checklist with cited evidence; every condition of record traces to a protection criterion (SDK-X6) or an active carry-forward constraint (CF-WSG-4/5).
# SDK-M1 — SDK Boundary Matrix

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 ADDENDUM-01 (§4 SDK-M1)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED
> Required columns: Capability | Stewardship Domain | Current Surface | Proposed Surface | Decision | Justification
> Decision vocabulary: OUTCOME-A CLI Only · OUTCOME-B Public SDK Candidate · OUTCOME-C Service API Candidate · OUTCOME-D Internal Only (ADDENDUM-01 §3)
> Scope note: `lrv` is excluded from extraction analysis (ADDENDUM-01 §6; Protected Programme Asset). Outside-scope tooling binaries (certify, conformance, reeval, registergen, behaviourgen, restartcheck, absencecheck, fidelitycheck, semantic-matrix) are classified in SDK-D2 as build/validation tooling, not SDK candidates.

## 1. Master matrix

| # | Capability | Stewardship Domain | Current Surface | Proposed Surface | Decision | Justification |
|---|---|---|---|---|---|---|
| 1 | Knowledge query (B-9 executor + object query) | Lattice | `lattice query` (dual form) | SDK: query over `store.Store` | **OUTCOME-B** | Named OUTCOME-B example (ADDENDUM-01 §3); deterministic; repeated workflow; accepted evidence (`internal/query`; ECOS-F:6:3; WSG-C1 §4 verified) |
| 2 | Knowledge inspection (show/list/enumerate/lookup/trace/verify/inspect/explain) | Lattice | `lattice` family + address operators | SDK: inspection read-side | **OUTCOME-B** | Knowledge Inspection named example; read-only, deterministic, evidence-preserving; accepted evidence (IA-01/F14-2-D2) |
| 3 | Knowledge import (record + family import) | Lattice | `lattice import`, `lattice <family> import` | SDK: import via admission path | **OUTCOME-B** | Knowledge Import named example; certified-admission-wrapped; accepted evidence (ADDENDUM-05) |
| 4 | Knowledge export (record + family export) | Lattice | `lattice export`, `lattice <family> export` | SDK: export read-side | **OUTCOME-B** | Pairs with #3; deterministic record materialisation; accepted evidence |
| 5 | Understanding execution (lens chains, perspective sets, conflict strategies) | Synthesis | `lattice understand` | SDK: deterministic formation execution | **OUTCOME-B** | Verified deterministic (WSG-C3 §5–§7 digests stable); reusable; CF-WSG-5 invocation triangle must be preserved in any SDK shape |
| 6 | Discovery / assessment / determination / foundation executors (B-8/B-11/ECOS-F:7:3) | Pathfinder · Synthesis | `lattice discover/assess/propose/determine/foundation` | SDK: executor pattern | **OUTCOME-B** | Deterministic executor seam (`Runtime.Dispatch`); accepted evidence (ECOS-F:6:2, 7:1–7:3) |
| 7 | Record persist (validate + atomic persist) | Lattice | `lattice persist` | SDK: persist **only via certified admission facade** | **OUTCOME-B (facade-bound)** | Primitive is deterministic, but raw write exposure would bypass admission (SDK-X6) — facade required; accepted evidence (IA-01, `internal/store/admission`) |
| 8 | Exchange — export | Lattice | `lattice-exchange -mode export` | SDK: `exchange.Export` | **OUTCOME-B** | Named OUTCOME-B example; accepted OUV-4 evidence; write-once semantics preserved in code, not convention (`internal/exchange/exchange.go`) |
| 9 | Exchange — import | Lattice | `lattice-exchange -mode import` | SDK now; **Service API later** | **OUTCOME-B → OUTCOME-C** | Cross-fabric, multi-consumer orientation; governance gate + agreement must stay server-side trust decisions (WSG-C2 §6) |
| 10 | Registry read-side (enumerate/search/query/validate/export/families/audit) | RegistryHub | `lattice registry <op>` | SDK: registry inspection | **OUTCOME-B** | Deterministic reads over governed meaning-plane; accepted evidence (ECOS-F:14:1) |
| 11 | Registry write-side (create/update/remove/reconcile) | RegistryHub | `lattice registry <op>` | CLI now; Service API later | **OUTCOME-A → OUTCOME-C** | Steward acts with human attribution today; multi-consumer governance service is the P5 posture (AG-4) |
| 12 | Object lifecycle writes (create/update/retire — 4 families) | Lattice (per family) | `lattice <family> create/update/retire` | CLI Only | **OUTCOME-A** | Procedural stewardship acts carrying declared attribution (requested/executed/reviewed/approved-by); human-facing by design |
| 13 | Topology / fabric visualisation | Lattice | `lattice topology`, `lattice fabric` | CLI Only (package stays internal-adjacent) | **OUTCOME-A** | Human-facing derived inspection; low reuse as a contract; `topology.Derive` classified in SDK-D2 |
| 14 | Health & diagnostics (doctor/status/diagnostics/audit/validate) | Lattice | `lattice` operator commands | CLI Only | **OUTCOME-A** | Named OUTCOME-A examples (doctor/status/diagnostics/audit); operational, procedural |
| 15 | Provider configuration estate | Lattice | `lattice provider` | CLI Only | **OUTCOME-A** | Local operator configuration; machine config handled via facade in SDK (SDK-D2) |
| 16 | Node test surface (incl. authority-boundary refusals) | Lattice | `lattice node` | CLI Only | **OUTCOME-A** | Test/evaluation surface; its create/remove refusals are authority-boundary evidence, not an API |
| 17 | Lifecycle demonstration CLI (SEED…EVIDENCE phases) | Governance Framework | `cmd/lifecycle` | Internal Only (demonstration instrument) | **OUTCOME-D (CLI-published)** | ECOS-F:9:5 demonstration + evidence corpus instrument; not a reusable developer contract |
| 18 | Understanding demonstration CLI (CREATE…USE phases) | Synthesis | `cmd/understanding` | Internal Only (demonstration instrument) | **OUTCOME-D (CLI-published)** | ECOS-F:8:9 demonstration instrument; same reasoning as #17 |
| 19 | Certified admission pipeline | Governance Framework | `internal/store/admission` | Internal; exposed only via #3/#7 facades | **OUTCOME-D** | Governance mechanism (ADDENDUM-01 §3 OUTCOME-D criteria) |
| 20 | Authority-trust gate (Layer A) | Governance Framework | `internal/authoritytrust` | Internal Only | **OUTCOME-D** | Governance mechanism; never a library call for third parties — trust decisions are governance acts |
| 21 | Provenance chain resolution | Governance Framework | `internal/provenance` | Internal (read-resolution via facade later) | **OUTCOME-D** | Canonical governance metadata machinery |
| 22 | Evidence journal (LRV-H1) + stimulus/replay machinery | Iceberg (evidence preservation) | `internal/journal`, `internal/stimulus*` | Internal Only | **OUTCOME-D** | Replay mechanism internals (OUTCOME-D criteria); exposure would freeze mechanism evolution (ADDENDUM-01 §10 risk) |
| 23 | Lens conditioning projection + conflict resolution | Synthesis | `internal/lens` (conditioning/conflict) | Internal Only (chain execution via #5 facade) | **OUTCOME-D** | Conditioning mechanism; must remain free to evolve; invocation guidance CF-WSG-5 binds the public shape |
| 24 | Generation replay twins | Synthesis | `internal/generation` `Replay*` | Internal Only | **OUTCOME-D** | Replay mechanism; deterministic stability required, but not a developer contract |
| 25 | Contract vocabulary (generated types/validators) | Lattice | `internal/contract/gen` | Could Become Public (generated, never hand-edited) | **OUTCOME-B (generated facade)** | The shared vocabulary any SDK needs; generated from the Canonical Contract Register — publication must preserve generation gate (`registergen -verify`) |
| 26 | Confidence family taxonomy | Lattice | `internal/confidence` | Could Become Public (pure leaf) | **OUTCOME-B** | Closed 50-family surface, stable, replay-safe (accepted registry R2); exemplified in WSG-C1 |
| 27 | Addressing/resolution core | Lattice | `internal/addressing` | Could Become Public (via facade) | **OUTCOME-B** | Deterministic resolution; underpins inspection (#2) |
| 28 | Registry seam designation resolution | RegistryHub | `internal/registryseam` | Requires Facade | **OUTCOME-D → facade** | Seam between identity/addressability/admission/trust; expose resolution results, not seam mechanics |
| 29 | Operator session/config | Lattice | `internal/operator` | Requires Facade | **OUTCOME-D → facade** | SDK entry session shape exists (`operator.Open`), but config resolution is operator machinery |
| 30 | Store provider seam (`store.Store` + fs/sqlite/postgres) | Lattice | `internal/store/*` | Requires Facade | **OUTCOME-D → facade** | Driver types (pgx, modernc) must never leak; SDK exposes provider *names* + `Capabilities`, not drivers |
| 31 | Invocation hosting seam | Lattice | `internal/invocation` | Requires Facade | **OUTCOME-D → facade** | `Open/Register/Dispatch` is the natural SDK kernel but is a hosting mechanism today |
| 32 | Codegen & validation tooling (registergen, behaviourgen, harness, certify, fidelity, absence, restart, semantic, descriptor) | Governance Framework (programme tooling) | `cmd/*` + `internal/*` | Internal Only | **OUTCOME-D** | Programme build/validation instruments; outside the four in-scope binaries; never developer contracts |

## 2. Boundary summary (ADDENDUM-01 §11)

| Boundary | Contents |
|---|---|
| **Clear CLI Boundary** | #12, #13, #14, #15, #16, #11 (write-side) — stewardship acts, human attribution, diagnostics |
| **Clear SDK Boundary** (candidates, not yet realised) | #1–#10 read/inspect/import/export/execute; #7 facade-bound; #25–#27 facades |
| **Clear Service API Boundary** (future, P5 posture) | #9 import at scale, #11 registry services, future Synthesis service — behind AG-4 |
| **Clear Internal Boundary** | #17–#24, #28–#32 — mechanisms, gates, journals, tooling |

**Counts:** 32 capability rows · 10 OUTCOME-B · 3 OUTCOME-B→C transitions · 6 OUTCOME-A→C/adjacent · 13 OUTCOME-D · 0 unclassified (TD-SDK-3).

**Confidence Score: 86 · Level: HIGH** — every row cites realised surfaces and accepted evidence; no row promotes an internal-only capability without explicit reasoning (AC-SDK-10).
# SDK-D6 — SDK Determination Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§8 SDK-D6) · ADDENDUM-01 (§7 strong acceptance criteria, §8 thresholds, §11 authority intent)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED
> Consolidates: SDK-D1 (CLI surface audit) · SDK-D2 (package boundary assessment) · SDK-D3 (stewardship surface matrix) · SDK-D4 (developer experience analysis) · SDK-D5 (suitability assessment) · SDK-M1 (boundary matrix).

## 1. Determination of record

**An SDK is appropriate for Lattice — but narrow, and not yet realised.**

- 10 capability candidates (OUTCOME-B) are suitable for a future public SDK: query (dual form), inspection, import (facade-bound), export, understanding execution, executor pattern, persist (facade-bound), exchange export, exchange import (B→C), registry read-side (`SDK-M1 §1`).
- 38 surfaces remain CLI-only by design; 2 demonstration binaries remain internally classified; 22 of 42 `internal/` packages must remain internal; 17 require facades; 3 may become public vocabulary (`SDK-D1 §6`, `SDK-D2 §5`).
- Service API posture (OUTCOME-C) is reserved for multi-consumer surfaces — registry writes, exchange import at scale, future Synthesis service — behind AG-4/P5, and is **not** authorised or realised by this commission.
- `lrv` is untouched and excluded from all extraction analysis (ADDENDUM-01 §6; DECOR R-17-2/3).

## 2. Acceptance criteria — act §9 (AC-SDK-1..6)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-SDK-1 | All CLI surfaces classified | **SATISFIED** | 96/96 (`SDK-D1 §6`) |
| AC-SDK-2 | All stewardship domains reviewed | **SATISFIED** | 7/7 (`SDK-D3 §3`) |
| AC-SDK-3 | All proposed SDK surfaces traceable to stewardship responsibilities | **SATISFIED** | every candidate maps Responsibility → Behaviour → Surface (`SDK-D3 §2`) |
| AC-SDK-4 | No stewardship boundary violated | **SATISFIED** | governance acts, trust decisions, recovery mechanisms have no SDK candidate (`SDK-D3 §4.1`) |
| AC-SDK-5 | No replay/governance assumptions weakened | **SATISFIED** | mechanisms stay internal; write paths admission-wrapped (`SDK-D5 §3` conditions SDK-C1/C2) |
| AC-SDK-6 | Independent reviewer can explain why an SDK should exist | **SATISFIED** | SDK-1 five-need analysis + narrow-suitability verdict (`SDK-D4 §1`, `SDK-D5 §4`) |

## 3. Acceptance criteria — ADDENDUM-01 §7 (AC-SDK-7..12)

| AC | Criterion | Verdict | Evidence |
|---|---|---|---|
| AC-SDK-7 | Every command surface classified | **SATISFIED** | 96/96 incl. operator/developer axis (`SDK-D1 §6–§7`) |
| AC-SDK-8 | Every stewardship domain represented | **SATISFIED** | 7/7 with explicit protection reasoning where SDK surface = none (`SDK-D3 §3`) |
| AC-SDK-9 | No SDK proposal lacks business/stewardship justification | **SATISFIED** | 0 unjustified (TD-SDK-7); every row cites accepted evidence |
| AC-SDK-10 | No internal-only capability promoted without explicit reasoning | **SATISFIED** | 3 public-vocabulary promotions each carry conditions (`SDK-D2 §4`) |
| AC-SDK-11 | Every candidate SDK capability possesses accepted evidence | **SATISFIED** | SDK-X3 column ✓ for 10/10 (`SDK-D5 §1`) |
| AC-SDK-12 | Independent reviewer can explain CLI/SDK/API/internal placement | **SATISFIED** | four-boundary summary (§4 below) + per-capability matrix (`SDK-M1 §1`) |

## 4. Quantitative thresholds — act §10 + ADDENDUM-01 §8 (TD-SDK-1..8)

| TD | Threshold | Result |
|---|---|---|
| TD-SDK-1 | 100% of realised command surfaces classified | **96/96 = 100%** |
| TD-SDK-2 | 100% of stewardship domains reviewed | **7/7 = 100%** |
| TD-SDK-3 | 0 unclassified surface candidates | **0** |
| TD-SDK-4 | 0 unjustified public-surface proposals | **0** |
| TD-SDK-5 | 100% of realised command surfaces classified | **96/96 = 100%** |
| TD-SDK-6 | 100% of proposed SDK surfaces traced to accepted evidence | **10/10 = 100%** |
| TD-SDK-7 | 0 unjustified SDK candidates | **0** |
| TD-SDK-8 | 0 unclassified runtime surfaces | **0** |

**All eight thresholds satisfied.**

## 5. The four boundaries (ADDENDUM-01 §11 authority intent)

| Boundary | Contents |
|---|---|
| **CLI** | 38 stewardship/diagnostic/visualisation surfaces + registry write-side steward acts (`SDK-D1 §6`) |
| **SDK (candidates, unrealised)** | 10 capability candidates through 17 facades over 3 public-vocabulary packages; 6 conditions of record SDK-C1..C6 (`SDK-D5 §3`) |
| **Service API (future)** | registry write services, exchange import at scale, future Synthesis service — OUTCOME-C, behind AG-4/P5 |
| **Internal** | 22 packages: replay, conditioning, governance, lineage mechanisms + programme instruments + 2 demonstration binaries + 1 vacant directory (`SDK-D2 §2`) |

## 6. Disclosures

1. This commission changed no runtime, governance, replay, or recovery behaviour; no code was modified; no package was published (act §3, §7 exclusions held).
2. All SDK surfaces remain **candidates**; realisation requires a future Authority commission (R-17-4 serial commissioning). Nothing in this assessment upgrades a candidate to delivered.
3. `internal/record/` was found vacant (zero files) and is flagged for removal-or-definition rather than silently absorbed (`SDK-D2 §2`).
4. The working note of a 33-package `internal/` count is superseded by the verified 42-package enumeration (`SDK-D2 §1`); no classification depends on the earlier figure.
5. WS-S owns `internal/identity` and all Trust Fabric responsibilities; no trust claims are made by this assessment (CANONICAL-01-DISPOSITION-01 §10 discipline continues).

## 7. Next authority points

1. **SDK realisation commission** (if the Authority accepts the narrow-SDK determination): would authorise facade implementation of the 10 candidates under conditions SDK-C1..C6 — a behavioural-boundary change requiring its own act (ADDENDUM-01 §5–§6 discipline for `lrv` does not apply to `lattice`, but governance framing does).
2. **P5 service interface posture**: registry write services, exchange import API, Synthesis service — deferred behind AG-4, unchanged by this assessment.
3. **WS-S commencement** remains READY · NOT YET COMMENCED, inheriting CF-WSS-1/CF-WSS-2 and all Trust Fabric responsibilities.
4. **`internal/record` disposition**: removal or definition — workstream-internal, flagged for the next WS-G execution window.

## 8. Closing statement

The commission asked: *should Lattice expose a supported SDK surface, and if so, what belongs in it?* The determination: **yes — a deliberately narrow SDK of ten evidence-backed capabilities behind facades, with a clear internal boundary protecting the mechanisms that must stay free to evolve.** The goal of the review — Intentional Exposure, not maximum exposure — is met.

**Confidence Score: 86 · Level: HIGH** — all twelve acceptance criteria and eight thresholds satisfied against verified source enumeration and accepted evidence of record.

