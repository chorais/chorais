# F14-DS-D6 — Automated Validation Suite

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

## Deliverable form

- **Suite:** `lattice/tests/scenarios_test.go` (package `tests`) — seven scenario tests,
  `TestLS1DelayedProject` … `TestLS7MeaningOfCustomer`.
- **Evidence log:** `lattice/tests/results/ECOS/ECOS-F/Tranche-14-Lattice-1-0-Implementation-Realisation/ECOS-F-14-DS-modeA-tests.log`
- **Corroborating gates:** `…/ECOS-F-14-DS-corroborating-gates.log`

## Suite architecture

The suite drives the **real certified machinery in-process**, matching the Mode B CLI behaviour:

- Estate/session: `operator.Open` over `t.TempDir()` filesystem roots — one fresh estate per test,
  mirroring the per-scenario estates of the Mode B driver.
- Discovery: `addressing.RunChain` — the same DM-1 chain execution the CLI discover operator drives,
  including designation handoff, reference resolution and monotonic-narrowing checks.
- Lifecycle: `operator.Session` Create/Update/Retire/Status/Verify and `CreateDocument` for
  full-fidelity assertions (typed Contradictions, Perspective Confidence Profiles, confidence,
  provenance) — the same envelope shape the Mode B `registry create` transcripts admit.
- Lookup: `Session.Resolver` address enumeration for registration/discoverability assertions.

## Assertion philosophy (Commission §10 — optimise for truth)

Each test asserts the working behaviour **and** the honest gap, so a future implementation that changes
either side fails loudly and the corpus forces a deliberate corpus update rather than silent drift:

| Test | Working-behaviour assertions | Honest-gap assertions |
|---|---|---|
| TestLS1DelayedProject | 2 ACTIVE contradictory assertions; 2 resolved discovery results; engram ACTIVE + verified | Ordering digest identical before/after perspectives (G-1) |
| TestLS2CorporateReorganisation | UPS-2 successor ACTIVE; tombstone exists; retired status RETIRED; pre-retirement chain resolves | Post-retirement RunChain error contains "estate inconsistency" (G-3) |
| TestLS3ProductStrategyConflict | 3 cross-contradicted assertions ACTIVE; 3 resolved results | Digest invariant (G-1) |
| TestLS4FamilyMemory | 2 coexisting memories; Canonical Confidence + PCP strings present in stored documents | (G-5 documented: no confidence-selective retrieval operator exists to assert against) |
| TestLS5KnowledgeEvolution | 3-version chain, predecessor records retained, tip ACTIVE | Perspective update error contains "UPS-9" (G-6) |
| TestLS6UnderstandingFormation | 2 signal-capturing assertions ACTIVE; chain resolves; engram ACTIVE + verified | (G-2/G-4 documented: no Signal class; engram production is operator craft) |
| TestLS7MeaningOfCustomer | 4 definitions ACTIVE; 4 resolved results before and after perspectives | Digest invariant across perspectives (G-1) |

## Gate results

```text
$ go test ./tests/ -run TestLS -v
--- PASS: TestLS1DelayedProject        (0.07s)
--- PASS: TestLS2CorporateReorganisation (0.05s)
--- PASS: TestLS3ProductStrategyConflict (0.05s)
--- PASS: TestLS4FamilyMemory           (0.03s)
--- PASS: TestLS5KnowledgeEvolution     (0.02s)
--- PASS: TestLS6UnderstandingFormation (0.03s)
--- PASS: TestLS7MeaningOfCustomer      (0.06s)
ok  github.com/chorais/lattice/tests
```

Full repository suite: `go test ./...` → 36 packages ok, 0 failures. `go vet ./...` and `go build ./...`
clean. `gofmt -l .` reports only the two pre-existing drift files, untouched. The suite adds
`tests/scenarios_test.go` only — no production behaviour added or changed.
