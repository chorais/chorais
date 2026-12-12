# P3-D9 — Evidence Corpus

> Commission: AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-11 · Status: EXECUTED — COMPLETE · ACCEPTED (AUTHORITY-ECOS-F-17-WS-G-OPERATOR-SURFACES-SERVICES-REALISATION-01-DISPOSITION-01)

## 1. Question of record

What execution evidence supports the P3 acceptance battery (P3-D10)?

## 2. Evidence inventory

| ID | Evidence item | Location of record | Result |
|---|---|---|---|
| EV-1 | Implementation corpus: `sdk/synaptic.go`, `sdk/pathfinder.go` (read-plane SDK closures) | `lattice/sdk/` (implementation repository) | Realised, compiles clean |
| EV-2 | Acceptance corpus: `sdk/synaptic_test.go`, `sdk/pathfinder_test.go` (CLI-parity suites) | `lattice/sdk/` | 8 new parity test cases, all passing |
| EV-3 | Build verification: `go build ./...` | implementation repository | Clean (BUILD-OK) |
| EV-4 | Static verification: `go vet ./sdk/` | implementation repository | Clean (VET-OK) |
| EV-5 | Full SDK acceptance suite: `go test ./sdk/` | implementation repository | `ok github.com/chorais/lattice/sdk` — 52/52 test cases passing |

## 3. New parity evidence — execution of record

All eight new parity tests execute against the real built `cmd/lattice` binary over shared estates (AT-1: equivalence demonstrated, never assumed).

```
=== RUN   TestSDKRelationshipExplainCLIParity
--- PASS: TestSDKRelationshipExplainCLIParity (0.35s)
=== RUN   TestSDKRelationshipTraceCLIParity
--- PASS: TestSDKRelationshipTraceCLIParity (0.35s)
=== RUN   TestSDKRelationshipContradictionsCLIParity
--- PASS: TestSDKRelationshipContradictionsCLIParity (0.68s)
=== RUN   TestSDKPathfinderCollectionsCLIParity
--- PASS: TestSDKPathfinderCollectionsCLIParity (0.37s)
=== RUN   TestSDKPathfinderTraverseCLIParity
--- PASS: TestSDKPathfinderTraverseCLIParity (0.44s)
=== RUN   TestSDKPathfinderExploreCLIParity
--- PASS: TestSDKPathfinderExploreCLIParity (0.37s)
=== RUN   TestSDKPathfinderSurveyCLIParity
--- PASS: TestSDKPathfinderSurveyCLIParity (0.45s)
=== RUN   TestSDKPathfinderExplainCLIParity
--- PASS: TestSDKPathfinderExplainCLIParity (0.45s)
ok  	github.com/chorais/lattice/sdk	19.791s
```

## 4. Dark-case evidence

Fail-closed behaviour is asserted on both surfaces for every closed surface family:

- Relationship explain/trace of an unknown identity: SDK error + CLI exit non-zero.
- Pathfinder traverse of an unknown start node: SDK error + CLI exit non-zero.
- Pathfinder traverse without a declared depth bound (unbounded traversal refused by design): SDK error + CLI exit non-zero.
- Pathfinder relationships survey with an undeclared (outside-vocabulary) filter value: SDK error + CLI exit non-zero.
- Pathfinder explain of an unknown discovery session: SDK error + CLI exit non-zero.
- Synaptic contradictions over an empty estate: declared none-posture on both surfaces (`contradiction entities: none` / zero entities with an empty impact set) — an empty result is a disclosure, never a silent no-op.

## 5. Regression evidence

The pre-existing SDK acceptance corpus (registry read family, knowledge plane, understand, executors, exchange, write) continues to pass unmodified within the same suite run (EV-5, 52/52), evidencing that the closures introduced no regression across the realised read plane.

## 6. Determination

The evidence corpus is complete for the acceptance battery of record (P3-D10).
