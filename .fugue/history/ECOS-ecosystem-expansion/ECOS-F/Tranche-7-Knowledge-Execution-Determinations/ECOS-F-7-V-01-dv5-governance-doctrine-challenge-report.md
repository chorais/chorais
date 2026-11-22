# D-V5 — Governance Doctrine Challenge Report (ECOS-F:7:V-01)

**Date:** 2026-11-22 · **Scope:** VS-5 · **Posture:** active counterexample search

Each doctrine was attacked with independent searches and live probes. No counterexample sustained any challenge.

## D-7 / Assessment Never Grants

- **Search:** `Persist|WriteRecord` across `internal/assessment` production — **0 hits**.
- **Live probe:** `lattice assess` executed twice against `/tmp/lattice-v01-fs-a` — both exit 0, byte-identical output, **no record-identity collision**. If assessment persisted anything, the re-run would have collided exactly as the foundation re-run did (which did, fail-closed). Assessment demonstrably persists nothing — zero grant paths proven live, not merely by grep.
- **Behavioural:** `TestDeterminismAndZeroGrantPaths` + zero-delta population invariants green in battery.

## D-3 / Trust Never Cached

- **Search:** cache/memo sweep across `internal/{assessment,determination,evolution,invocation}` production — **32 hits, every one a `//`-comment doctrine assertion** ("never cached", "consumed at use"). Zero executable memoisation constructs (no stored trust fields across executions, no maps, no sync caches).
- **Behavioural:** `TestTrustNoCacheTriPhase` present and green in both `internal/assessment` (assessment_test.go:552) and `internal/determination` (determination_test.go:1097).
- **Live:** smoke outcome `trust: consumed: true, evaluations: 0, resolved: None, ambiguous: false` — per-execution consumption with fail-open-to-None in the absence of a trust estate (never to Strong).

## D-4 / Visibility Evaluated At Access

- **Live:** smoke outcome `visibility: discipline: VIS-EVAL-AT-ACCESS (ADR-0133 D-3), gated: true, denied: false` — evaluation bound to the access event, evidenced in the outcome.
- **Behavioural:** visibility-denied corpus fixtures (`ass-denial-visibility-denied`, `fnd-denial-visibility-denied`) green in battery across provider legs.

## D-1 / Schema ≠ Governance

- **Live:** the foundation smoke outcome proposes `transition: to: Authorised` while `stored: Evidenced` — the schema-visible stored status does not advance on proposal; governance outcome is separated from schema state.
- **Behavioural:** layer-1 validator + ET-1 enforcement with 9-rule negative corpus coverage green in battery.

## D-2 / Engines Propose, Governance Decides

- **Live:** assessment smoke `governance_proposals: 1, proposals: []` — proposals counted as governance-facing proposals, assessment's own proposal sequence empty; foundation smoke emits the FD trigger-event record (a proposal artefact), not a governance outcome.
- **Persist posture (fresh):** determination runtime persists `FF-EVOLUTION-CANDIDATE` (propose.go:249) and `FB-GOVERNANCE-RECORDS` (determine.go:159); evolution persists FD records only (execute.go:414); assessment persists nothing. Governance records arise only through the determine path.
- **Re-execution probe:** foundation re-run failed closed (`ET-1 persist: record already exists`, exit 1) — proposals cannot silently mutate persisted state.

## Verdict

**NO MATERIAL DOCTRINE VIOLATION FOUND.** All five doctrine claims REPRODUCED under active counterexample search, including two live probes (assessment idempotence; proposal-without-advancement) that go beyond the certification evidence.
