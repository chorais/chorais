# ECOS-F:6:V-01 D-1 — M-4 Validation Report

Work unit ECOS-F:6:V-01. Deliverable D-1: adversarial challenge to the
determination that **M-4 Discoverable & Queryable** has been achieved
(VV-1; AC-1). The review sought contrary evidence; it did not re-state
tranche claims. Status: Submitted for Authority Acceptance Determination
(no self-acceptance).

## 1. Checkpoint execution

Each M-4 criterion was challenged independently against fresh, executed
evidence produced during this review (production-CLI probe battery,
fresh third-root SD-1 chain, fresh verification gates). No prior result
was reused without re-verification.

| Criterion | Challenge applied | Fresh contrary-evidence search | Result |
|---|---|---|---|
| M4-1 Discovery exists | Hunt for dead/test-only/unreachable discovery | Production `cmd/lattice` binary imports `internal/invocation` + `internal/discovery`; 7 discovery invocations × 3 providers exit 0 through the production binary in fresh processes; discovery pipeline (7 stages) executed end-to-end; discovery record production, persistence round-trip and collision fail-closed all observed live (D-2) | DEFENSIBLE |
| M4-2 Query exists | Hunt for stub semantics, partial semantics, unreachable operators | Operator census of `internal/query/request.go` `Filter.matches` (L106–137): all 10 IA-04 §6 operators (`=` `!=` `~=` `^=` `$=` `>` `>=` `<` `<=` `in`) carry real evaluation logic plus a fail-closed default; 4 result shapes and 4 filter shapes exercised through the production CLI × 3 providers (D-3) | DEFENSIBLE |
| M4-3 Trust & visibility doctrines hold | Attempt to prove caching / stale decisions | Executor structs hold only register-derived static configuration (no cache-bearing fields); `grep -i cache` over the four runtime packages returns doctrine doc-comments only; live staleness probe: record absent → `enumerated: 0`, record restored → `enumerated: 1 / denied: 1`, byte-identical re-run (D-4) | DEFENSIBLE |
| M4-4 Fail-closed execution exists | Hunt for success-shaped failure paths | 11 distinct contracted fail-closed surfaces exercised through the production CLI: E-UNKNOWN-FIELD (×3 variants), E-BOOLEAN-OPERATOR, E-UNKNOWN-OPERATOR, E-REGISTRY-SURFACE, E-DUPLICATE-KEY, E-MALFORMED-VALUE (×2 variants), E-ENVELOPE, unknown-provider refusal; all exit 1 with contracted error text; error stderr byte-identical across providers (D-3 §3) | DEFENSIBLE |
| M4-5 CP-1 & CP-2 floors hold | Fresh re-execution, no cached results | Fresh gates executed this review: `go build ./...` PASS, `go vet ./...` PASS, `go test ./... -count=1` = 18 packages, 1293/1293 PASS, 0 failures; `go run ./cmd/certify` (CP-1) PASS; `go run ./cmd/registergen -verify` PASS (empty diff); `go run ./cmd/behaviourgen -verify` PASS (empty diff, 0 orphans) | DEFENSIBLE |

## 2. Adversarial dispatch-reachability census

The M4-1/M4-2 claim was challenged at the reachability level, not the
declaration level:

- **Import census**: the production CLI `cmd/lattice/main.go` imports
  the invocation substrate, the discovery executor and the query
  executor — both behaviours are hosted in the shipped binary, not in
  test scaffolding. (Contrast with the ECOS-F:5 posture, where
  production wiring was recorded as a successor-facing observation;
  ECOS-F:6 resolved it through the invocation infrastructure.)
- **Probe reachability**: 21 production-CLI invocations
  (`capabilities`, `enumerate`, 4 query shapes, discovery) × 3
  providers, every one exit 0 in a fresh OS process.
- **Pipeline reality**: the query pipeline was read stage-by-stage
  (bounded enumeration → retrieval + layer-1 revalidation → visibility
  gate → trust consumption at use → filter → sort → limit → AS
  materialisation); every stage executes over the store or the
  behaviour runtime; no stage is a no-op.

**No dead discovery surface and no unreachable query operator was
found.**

## 3. M-4 determination (offered, not self-accepted)

M4-1 through M4-5 are each individually defensible against adversarial
challenge. The determination **M-4 Discoverable & Queryable — ACHIEVED**
survives independent challenge.

Determination VD-1 is carried in D-7/D-8 for the Authority's review.
