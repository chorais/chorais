# F18-5-D11 — Preservation, Commits and Governance Recording

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D11 of 12
Status: COMPLETE

## 1. Commits of record (local only — NO remote push, both lanes)

| Lane | Commit | Content |
|---|---|---|
| Lattice | `f6c1663` | Accepted F18-4 product baseline (entry baseline) |
| Lattice | `9d370b0` | F18-5 integration test infrastructure (6 paths, 4,714 insertions, ZERO product-line changes) |
| Lattice | `e41f5ad` | Bounded corrective implementation (authorised): `internal/distregistry/store.go` (+56, only product-line change), `internal/distregistry/duplicate_correction_test.go` (new, 394), `internal/f18integration/registry_integrity_test.go` (+59/−14). Lineage `f6c1663` ← `9d370b0` ← `e41f5ad` |
| Chorais | `0ac39218` | F18-4 review recorded verbatim + F18-5 draft package recorded (not released) |
| Chorais | `62ca9643` | F18-5 final implementation release recorded verbatim; risk register established |
| Chorais | `44d41446` | F18-5 material-conflict STOP return recorded; SEC-013 registered |
| Chorais | `b678213e` | Corrective instrument recorded verbatim |
| Chorais | `5e73ce48` | Corrective recording package: SEC-013 → LOW / MITIGATED / PENDING AUTHORITY ACCEPTANCE; session-log §22; active-tranche dated section; tranche-map `:18-f18-5-corrective-01`; INDEX refresh 493 |
| Chorais | this commit | F18-5 milestone return: D1..D12, preservation, governance recording |

All commits use exact per-path staging (no directory-level adds). No remote push performed on either lane.

## 2. Product-surface preservation

| Surface | Status |
|---|---|
| `internal/identity` (F18-1) | UNTOUCHED |
| `internal/trustfabric` (F18-2) | UNTOUCHED |
| `internal/service` (F18-3) | UNTOUCHED — loopback-only boundary unchanged, never made remotely accessible |
| `internal/mesh` (F18-4) | UNTOUCHED |
| `internal/profile` (CLI/CI-1) | UNTOUCHED |
| `cmd/lattice` (CLI/CI-2) | UNTOUCHED — no command-surface expansion |
| `internal/distregistry` (F18-4) | One authorised bounded correction (`e41f5ad`, store.go `Publish` duplicate handling only); record schema unchanged; `sync.go` unchanged |
| Registry record schema | UNCHANGED (closed 11-field contract preserved) |
| WS-B-3 authority contracts | UNCHANGED |
| Accepted F18-1/F18-2/F18-3 foundations | INTACT |

## 3. Standing governance state

- Thirteen standing pauses: UNLIFTED.
- Standing AB-3 failure (`TestAbsenceGoldenEstate`): CARRIED / NOT WAIVED — AB-3-attributed, baseline iceberg signature preserved.
- TM4-08 (SEC-001) and TM4-10 (SEC-002): MEDIUM / CARRIED.
- CI-platform controls: SPECIFICATION-BOUND / NOT OPERATIONALLY CERTIFIED.
- Three flagged external-provenance `*ALL_DELIVERABLES.md` aggregates: RESERVED FOR SEPARATE ADJUDICATION — untouched and never staged (verified in the untracked set at every commit).
- Historical RED evidence: preserved untouched.
- Pre-existing scratch: preserved untouched (both lanes; untracked paths enumerated at `git status` remain unstaged).
- Protected ADRs, pins and test-result surfaces: unchanged.
- ECOS-G: NOT OPENED / NOT CHARTERED. ECOS-F:18 closure: reserved for separate Authority determination.
- F18-5 accepted product baseline: `f6c1663` with the one authorised bounded correction `e41f5ad`.

## 4. Governance recording completeness

- Five F18-5 instruments recorded verbatim (`62ca9643` binding `0ac39218` texts); corrective instrument recorded verbatim (`b678213e`); no instrument modified after recording.
- Risk register `.fugue/future/risks/LATTICE-F-18-SECURITY.md` maintained throughout (13 risks; no closure; destinations not invented; bidirectional references per ADDENDUM 01 §3; unestablished holding notes updated reciprocally at the corrective recording).
- Historical Fugue records preserved: STOP return and all intermediate recordings untouched (corrections recorded additively).
- Stage checkpoints 5.0–5.6 recorded (D1 §6).

*End of F18-5-D11.*
