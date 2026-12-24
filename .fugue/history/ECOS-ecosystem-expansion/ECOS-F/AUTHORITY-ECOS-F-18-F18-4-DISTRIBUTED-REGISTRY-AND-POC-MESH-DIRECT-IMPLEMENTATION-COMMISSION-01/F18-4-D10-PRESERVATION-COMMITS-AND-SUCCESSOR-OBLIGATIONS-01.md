# F18-4-D10 — Preservation, Commits and Successor Obligations

**Instrument:** AUTHORITY-ECOS-F-18-F18-4-DISTRIBUTED-REGISTRY-AND-POC-MESH-DIRECT-IMPLEMENTATION-COMMISSION-01 (ISSUED / BINDING / OPERATIVE)
**Stage:** F18-4.6
**Executor:** Zed (FM-M7 Fugue-Fast) · **Authority:** figurativelycthulhu · **Date:** 2026-12-24

## 1. Commits of record

| Lane | Commit | Content |
|---|---|---|
| lattice (product) | `f6c1663` | F18-4 implementation: `internal/distregistry/` (record.go, store.go, sync.go, distregistry_test.go) + `internal/mesh/` (node.go, transport.go, authority.go, client.go, mesh_test.go, authority_failure_test.go) — 10 paths, 4,225 insertions, exact per-path staging (never a directory add) |
| chorais (governance) | *(this evidence commit)* | D1 + D1 ADR-0151..0159 addendum + D2..D11 + implementation checklist |

**Recording chain:** chorais `9d733203` (F18-4.0 checkpoint, instruments recorded verbatim + D1) ← `d1cf1943` ← `542d1bcc` (F18-3 evidence) ← `5ebd1e5` (F18-3 implementation, lattice).

## 2. Preservation conditions (REGRESS4-06, CK-53/54)

| Condition | Status |
|---|---|
| Thirteen standing pauses | **UNLIFTED** — none touched |
| Protected surfaces (ADRs, pins, `internal/registry`, `internal/registryseam`, `internal/iceberg`, `internal/identity`, `internal/trustfabric`, `internal/service`, `internal/operator`, `internal/addressing`, `internal/profile`) | **UNCHANGED** — zero modifications; F18-4 added two new packages only |
| WS-B-3 authority contracts | **UNCHANGED** — governance evaluated locally, refusal precedence preserved |
| Pre-existing scratch (lattice 29 untracked entries; chorais scratch incl. 3 flagged `*ALL_DELIVERABLES.md` aggregates) | **PRESERVED UNTOUCHED** — never staged |
| Historical F18-2 RED evidence, F18-3 return and matrix-count addendum | **PRESERVED UNREWRITTEN** |
| Remote push | **NONE** — all commits local only |
| External-provenance aggregates | Remains reserved for separate Authority adjudication; untouched by this milestone |

## 3. Exact per-path staging evidence

lattice `f6c1663` staged the 10 implementation paths individually:

```
internal/distregistry/distregistry_test.go   internal/mesh/authority_failure_test.go
internal/distregistry/record.go              internal/mesh/client.go
internal/distregistry/store.go               internal/mesh/mesh_test.go
internal/distregistry/sync.go                internal/mesh/node.go
                                             internal/mesh/transport.go
internal/mesh/authority.go
```

10 files changed, 4225 insertions(+). No scratch, no aggregate, no protected path staged.

## 4. Successor obligation ledger (CK-56)

Carried into successor work under existing governance constraints:

| # | Obligation | Destination |
|---|---|---|
| S1 | Standing `TestAbsenceGoldenEstate` failure (AB-3 exclusion-plane) remains carried, unwaived | Programme-level carried condition |
| S2 | Standing AB-3 excluded-plane attribution unchanged | Programme-level carried condition |
| S3 | Two pre-existing gofmt deviations of record (`latticecontracts_gen.go`, `harness.go`) remain attributed | Programme-level carried condition |
| S4 | CI-platform controls remain specification-bound prerequisites to future CI adoption | CI adoption gate |
| S5 | Three flagged external-provenance `*ALL_DELIVERABLES.md` aggregates reserved for separate Authority adjudication | Authority adjudication |
| S6 | Mesh transport is loopback-only, test-environment-only; any external/transport exposure or production topology is a new commissioned milestone | F18-5 / successor commission |
| S7 | Registry is a bounded PoC surface: no public-network deployment, no federation policy redesign | F18-5 / successor commission |
| S8 | Conflict resolution beyond the deterministic revision rule (e.g. vector clocks, merge policies) not implemented — quarantined conflicts currently require operator/Authority disposition | Successor registry work |
| S9 | Registry anti-entropy/reconciliation scheduling (periodic resync) not implemented; synchronisation is explicit-initiation only | Successor registry work |
| S10 | Attestation in the mesh uses the F18-2 trust fabric; richer attestation evidence (e.g. signed node manifests) reserved | Successor trust work |

## 5. No-push and STOP evidence (CK-55, CK-60)

- All commits performed locally; `git push` not executed in either lane.
- The F18-4 milestone return (D11) concludes with **STOP at final F18-4 milestone Authority review**.
- No further product implementation is authorised beyond this return.
