# SDK-D1 — CLI Surface Audit

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§5 SA-1) · ADDENDUM-01 (§2 SDK-X reviews, §5 runtime review)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)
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
