# RR-D6 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-REGISTRY-RESOLVE-IMPLEMENTATION-01-DISPOSITION-01)

## 1. Corpus of record

30 leg files under `/tmp/rr-ev/`, produced by `scripts-rr/build-estate.sh` and `scripts-rr/exercise.sh` against the lattice binary at `/tmp/rr-lattice`. Every registry admission in every estate ran through the governed CLI write plane.

## 2. Estates

| Estate | Contents |
|---|---|
| `/tmp/rr-estate` | rep chain A1: `asrt-rep-base-001` → (update) `asrt-rep-succ-001` → (removal) `asrt-rep-tomb-001`; standalone `rr-active-001` (Derived From `asrt-evidence-000`); shared pair `rr-shared-001` in FA-ASSERTION **and** FA-PERSPECTIVE |
| `/tmp/rr-estate-superseded` | same rep chain without the removal tombstone (interior superseded posture) |
| `/tmp/rr-estate-flat` | no chains (discovery comparison legs) |

Sources were crafted by identity substitution from byte-stable fixtures of record (generated fixture Supersedes stripped; perspective admitted Draft→Active with re-identification; envelope JSON via python3). No fixture of record was modified. Build log: `00-estate-build.txt`.

## 3. Leg inventory — RRV mapping

**RRV-1 Resolved definition**

| Leg | Capture |
|---|---|
| rrv1-01 | qualified active: `FA-ASSERTION/rr-active-001` FOUND, ACTIVE, lineage, derived-from, 698-byte document, exit 0 |
| rrv1-02 | bare active: `rr-active-001` FOUND (identical posture) |
| rrv1-03 | resolved tombstone: `asrt-rep-tomb-001` FOUND, RETIRED, `tombstone for: asrt-rep-base-001`, tombstone document served |
| rrv1-04 | retired-chain tip: `asrt-rep-succ-001` FOUND, RETIRED, `retired by: asrt-rep-tomb-001`, two-element spine, no document |

**RRV-2 Failure legs (incl. invalid family)**

| Leg | Capture |
|---|---|
| rrv2-01 | qualified absent: `FA-ASSERTION/rr-no-such-001` NOT_FOUND, exit 1 |
| rrv2-02 | bare absent: `rr-no-such-001` NOT_FOUND, exit 1 |
| rrv2-03 | multi-slash `A/B/C` → ET-1 `F14-1-RESOLVE-IDENTIFIER`, exit 1 |
| rrv2-04 | undeclared class `FA-NOSUCH/…` → ET-1 `F14-1-CLASS`, exit 1 |
| rrv2-05 | empty class segment `/rr-active-001` → ET-1 `F14-1-RESOLVE-IDENTIFIER`, exit 1 |
| rrv2-06 | missing CLI argument → usage failure, exit 2 |

**RRV-3 Ambiguous resolution**

| Leg | Capture |
|---|---|
| rrv3-01 | bare `rr-shared-001` AMBIGUOUS: 2 competing targets, sorted, no silent winner, exit 1 |
| rrv3-02 | qualified `FA-ASSERTION/rr-shared-001` FOUND (disambiguation) |
| rrv3-03 | qualified `FA-PERSPECTIVE/rr-shared-001` FOUND (disambiguation) |

**RRV-4 Revision-disclosed resolution**

| Leg | Capture |
|---|---|
| rrv4-01 | interior superseded: `asrt-rep-base-001` FOUND, `superseded: true`, current = tip, root→tip spine, tip document 858 bytes |
| rrv4-02 | retired chain: `asrt-rep-base-001` FOUND, RETIRED, retired-by + superseded + spine, no document |
| rrv4-03 | derived-from disclosure: `derived from: FA-ASSERTION/asrt-evidence-000` |

**RRV-5 Replay consistency** — rrv5-01: full battery re-run over `-replay` estate copies; byte-identical after estate-label normalisation; `identity-exit=0`.

**RRV-6 Read-only verification** — rrv6-01/02: digest manifests before/after resolve legs, identical; rrv6-03: diff exit 0.

**RRV-7 Discovery separation** — rrv7-01..08 (assessed in RR-D4): flat-surface pair, scope-boundary pair (discovery excludes FA-PERSPECTIVE → 1 ranked candidate vs resolve AMBIGUOUS over 2), absent-goal pair (ranked set vs NOT_FOUND), chain-estate pair (discovery fail-closed "resolution did not deliver content" vs resolve FOUND with retired posture).

**RRV-8 SDK verification** — rrv8-01: `go test -count=1` for `TestSDKRegistryResolve`, `TestSDKRegistryResolveRevisionLineage`, `TestSDKRegistryResolveCLIParity` — 3/3 PASS (timing normalised).

## 4. In-repo test battery (supporting evidence)

| Package | Resolve tests |
|---|---|
| `internal/registry/resolve_test.go` | 11 tests: qualified/bare found, superseded lineage, retired chain + tombstone, NOT_FOUND as definitive verdict, ambiguous sorted candidates, invalid identifiers fail typed, derived-from disclosure, determinism across executions, family scope constrains — plus estate-unchanged assertions |
| `sdk/registry_test.go` | 3 resolve tests (above) |
| `cmd/lattice/registry_test.go` | 2 tests: golden FOUND/interior-superseded/tombstone/exit-code matrix with read-plane audit, and AMBIGUOUS command behaviour |

Full suite `go vet` + `go test -count=1` over `./internal/registry/ ./sdk/ ./cmd/lattice/` green at execution time.

## 5. Corpus integrity

- All evidence is captured output, not transcribed.
- Estates were rebuilt from scratch (`rm -rf` at build start) — no leg reuses a mutated estate state.
- Replay copies were derived by `cp -R` from primary estates; the comparison sweep normalised only the estate-root path labels.
- No fixture of record (FX-A..F, EX-CONF, EX-EXCH, EX-LENS-101, EX-SUN) was regenerated or modified.

## 6. Traceability

```text
Finding:      Every RRV evidence family has captured legs, not assertions.
Evidence:     /tmp/rr-ev 30 files; mapping above.
Determination: Evidence corpus complete for RRV-1..8.
Implication:  RR-G8 acceptance battery is dischargeable from captured evidence alone.
```
