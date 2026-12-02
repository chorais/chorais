# F14-DS-D2 — Test Matrix

**Commission:** AUTHORITY-ECOS-F-14-D-SCENARIOS-COMMISSION-01 · Tranche ECOS-F:14
**Status:** REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-14-D-SCENARIOS-REVIEW-01

## 1. Mode Coverage Matrix

Every scenario is executable in Mode A (automated testing), Mode B (CLI scripting) and Mode C (human
walkthrough). All three modes execute the same behavioural sequence (Commission §8).

| Scenario | Mode A (automated) | Mode B (CLI transcript) | Mode C (human walkthrough) |
|---|---|---|---|
| LS-1 Delayed Project | `TestLS1DelayedProject` PASS | 19 commands, `ECOS-F-14-DS-scenarios.log` | D3 runbook R-1; D10 walkthrough W-1 |
| LS-2 Corporate Reorganisation | `TestLS2CorporateReorganisation` PASS | 15 commands | R-2; W-2 |
| LS-3 Product Strategy Conflict | `TestLS3ProductStrategyConflict` PASS | 11 commands | R-3; W-3 |
| LS-4 Family Memory | `TestLS4FamilyMemory` PASS | 9 commands | R-4; W-4 |
| LS-5 Knowledge Evolution | `TestLS5KnowledgeEvolution` PASS | 10 commands | R-5; W-5 |
| LS-6 Understanding Formation | `TestLS6UnderstandingFormation` PASS | 14 commands (incl. understanding demonstrator) | R-6; W-6 |
| LS-7 Meaning of Customer | `TestLS7MeaningOfCustomer` PASS | 19 commands | R-7; W-7 |

Totals: Mode B = 97 commands; 94 exit 0; 3 intended honest non-zero exits (LS-2 post-retirement
discovery fail-closed; LS-5 UPS-9 refusal; LS-6 IR-1 Signal refusal). Mode A = 7/7 PASS.

## 2. Scenario Validation Matrix (Commission §6)

Legend: ● demonstrated · ◐ partial (gap recorded, per Commission §9) · — not exercised in that scenario.

| Scenario | Signals | Assertions | Perspectives | Lenses | Discovery Queries | Understanding | Engrams | Explanation Chain | CLI Demo | Automated Test |
|---|---|---|---|---|---|---|---|---|---|---|
| LS-1 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-2 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● / ◐ G-3 post-retire | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-3 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-4 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-5 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | — | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-6 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |
| LS-7 | ◐ G-4 | ● | ◐ G-7 | ◐ G-7 | ● | ◐ G-2 | ◐ G-2 | ● | ● | ● |

## 3. Behavioural Assertions Asserted in Mode A

| Scenario | Working behaviour asserted | Honest-gap asserted |
|---|---|---|
| LS-1 | Both contradictory assertions ACTIVE; 2 discovery results; engram ACTIVE/verifiable | Ordering digest invariant across perspectives (G-1) |
| LS-2 | UPS-2 successor ACTIVE; tombstone exists; retired status RETIRED | Post-retirement chain refuses with "estate inconsistency" (G-3) |
| LS-3 | Three cross-contradicted assertions ACTIVE; 3 discovery results | Digest invariant (G-1) |
| LS-4 | Two memories coexist; Canonical Confidence + PCP recorded in stored documents | Confidence does not select retrieval ordering (G-5) |
| LS-5 | Three-version chain with retained predecessors | Perspective update refused with UPS-9 (G-6) |
| LS-6 | Signal-capture assertions ACTIVE; discovery resolves; engram ACTIVE/verifiable | No Signal class; engram production is operator craft (G-2/G-4) |
| LS-7 | Four definitions ACTIVE; 4 discovery results before and after perspectives | Digest invariant (G-1) |

## 4. Gate Results

- `go test ./tests/ -run TestLS -v` → 7/7 PASS (`ECOS-F-14-DS-modeA-tests.log`)
- `go test ./...` → 36 packages ok, 0 failures (`ECOS-F-14-DS-corroborating-gates.log`)
- `go vet ./...`, `go build ./...` → clean; `gofmt -l .` → only the two pre-existing drift files
  (`internal/contract/gen/latticecontracts_gen.go`, `internal/harness/harness.go`), untouched per
  disclosure discipline.
- No production code changed; no commits made (no preservation grant for this unit).
