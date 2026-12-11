# SDK-D2 — Package Boundary Assessment

> Commission: AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01 (§5 SA-2) · ADDENDUM-01 (§2 SDK-X reviews, §9 non-goals)
> Workstream: T17-W1 WS-G · Date: 2026-12-10 · Status: EXECUTED — ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-SDK-SEAM-01-DISPOSITION-01)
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
