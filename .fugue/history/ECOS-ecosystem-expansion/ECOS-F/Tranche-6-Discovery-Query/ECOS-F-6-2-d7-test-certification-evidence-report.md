# ECOS-F:6:2 D-7 — Test & Certification Evidence Report

Implementation deliverable, produced under the ECOS-F:6:2 Discovery
Behaviour Implementation commission (Testing Requirements T-1..T-24;
CP-3 evidence generation S-7). Reports the executed test battery and
certification evidence. Submitted for the ECOS-F:6:2 Disposition
Review; no self-acceptance occurs.

---

# 1. Verification Battery

Executed 2026-11-20, uncommitted working tree atop `0e618a9`:

| Gate | Command | Result |
|---|---|---|
| Build | `go build ./...` | PASS |
| Vet | `go vet ./...` | PASS |
| Unit/integration battery | `go test ./... -count=1 -v` | **1108 executions, 1108 pass, 0 fail, 0 skip** (prior tranche posture: 1059) |
| Register gate | `go run ./cmd/registergen -verify` | PASS — empty diff (Register Revision 11 unchanged) |
| Behaviour corpus gate | `go run ./cmd/behaviourgen -verify` | PASS — empty diff, 0 orphans |
| CP-1 | `go run ./cmd/certify` | CERTIFICATION: PASS (full fixture corpus, all providers) |

No floor regression: CP-1 (AC-22), CP-2 (AC-23, behavioural corpus
gate) and the ECOS-F:6:1 enumeration foundation (exercised throughout
by discovery itself and by `enumerate-verify`) remain passing.

# 2. Commission Test Matrix — Outcomes

| Test | Requirement | Outcome |
|---|---|---|
| T-1..T-2 | request parse (valid/malformed), pipeline execution | PASS — `TestRequestParseValid`, `TestRequestParseMalformed` (incl. IA-04-shaped keys → ET-1), `TestDiscoveryEndToEnd` |
| T-3 | runtime invocation | PASS — executor hosted by invocation runtime; INV-1 CLI tests (`TestDiscoveryCommandRealised`, `TestDiscoveryEmptyPayloadFailClosed`) |
| T-4 | discovery retrieval | PASS — end-to-end + provider retrieval of persisted records with digest assertion |
| T-5..T-7 | visibility-gated, denial, boundary | PASS — `TestDiscoveryVisibilityDenialMesh`, `TestDiscoveryGateRefusalDenied`, `TestDiscoveryOutOfScopeContentFreeDenial` |
| T-8 | no-cache verification | PASS — `TestDiscoveryEvaluationAtAccessNoCache` (Mesh record persisted between runs; gate re-evaluates) |
| T-9..T-11 | fs/sqlite/postgres round-trip + equivalence | PASS — `TestDiscoveryProviderEquivalence` (byte-identical outcomes, 5 case shapes × 3 providers) |
| T-12 | cross-provider equivalence | PASS — same test + `TestDiscoveryCrossProviderOrderingEquivalence` |
| T-13..T-15 | canonical ordering, cross-provider ordering, determinism | PASS — `TestOrderingDigestStability`, `TestDiscoveryDeterminism`, `TestDiscoveryEmptyScopeResults` |
| T-16..T-20 | CP-1 / CP-2 / foundation / register / corpus regression | PASS — battery + gates above; T-18/T-20 regression-only in this unit |
| T-21..T-23 | fs/sqlite/postgres restart verification | PASS — `TestDiscoveryRestart{Filesystem,Sqlite,Postgres}` (in-process chain) and the fresh-process CLI chain (D-6) |
| T-24 | restart equivalence | PASS — `TestCompareDiscoveryReportsAgreement` + `discovery-compare` AGREE × 3 |

# 3. CP-3 Evidence Produced

| Certification element | Evidence now in existence |
|---|---|
| CP3-C1 | Discovery round-trip estate: records produced, persisted, retrieved byte-identical and layer-1 valid on all three providers (D-4; restart chain) |
| CP3-C2 | Visibility-gated discovery estate: B-7 consumed at access, denial postures uniform, no cache, no bypass (D-3; T-5..T-8) |
| CP3-C4 | Canonical ordering estate: singular authority, provider-independent digests (D-5; T-13..T-15) |
| CP3-C3 (corpus kind-completeness) | NOT a 6:2 obligation — corpus expansion is deferred to the certification stage per the ratified CP-3 plan; T-18/T-20 in this unit are regression-only posture |

The remaining CP-3 elements (C5..C8) bind at the certification stage
after M-4 execution completes; no certification claim is made beyond
the evidence enumerated above.

# 4. Evidence Artefacts

Restart artefacts (manifests, discovery manifests, per-provider
reports, cross-reports) were produced under `/tmp/ecos-f-6-2-restart/`
and their decisive outputs are quoted in D-6. Test code locations:

| Location | Coverage |
|---|---|
| `internal/discovery/discovery_test.go` | T-1..T-8, T-13..T-15 |
| `internal/discovery/provider_test.go` | T-9..T-12, T-14 |
| `internal/restart/discovery_restart_test.go` | T-21..T-24 (in-process) |
| `cmd/lattice/main_test.go` | INV-1 CLI surface |
| `cmd/restartcheck` | T-21..T-24 (fresh-process) |
