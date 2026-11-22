# D-V3 — Provider Equivalence Validation Report (ECOS-F:7:V-01)

**Date:** 2026-11-22 · **Scope:** VS-3 · **Posture:** disproof-seeking

## Challenge design

The certification claim — filesystem / sqlite / postgres behavioural equivalence across the ECOS-F:7 estate — was challenged along the five divergence axes required by the commission, using fresh evidence from four independent SD-1 runs (fs-a, fs-b, sqlite, postgres), two shuffle-ordered test runs, and live CLI probes.

## Divergence axes

| Axis | Probe | Result |
|---|---|---|
| Ordering divergence | `go test ./... -count=1 -shuffle=on` ×2 | 21 packages ok both runs; no FAIL/panic — **no ordering divergence** |
| Persistence divergence | Four-run SD-1 chains + five compare phases; live foundation smoke FD record SHA | enumerate/discovery/determination/foundation/query compares **all AGREE/PASS across 4 runs**; FD record SHA `5dd532bee931…` byte-identical across filesystem and sqlite live smokes — **no persistence divergence** |
| Restart divergence | 11-phase chains ×4 runs in separate OS processes; compare estate | all phases exit 0; all compares PASS — **no restart divergence** |
| Trust divergence | Live smoke trust fields (fs + sqlite); tri-phase no-cache tests in battery | `trust: consumed: true, resolved: None, matched: 0` identical both providers; tri-phase green — **no trust divergence** |
| Visibility divergence | Live smoke visibility fields; visibility-denied corpus fixtures (provider legs in battery) | `gated: true, denied: false` both providers; corpus provider legs green — **no visibility divergence** |

## Foundation SHA determinism (cross-provider, cross-run)

`record_sha256` byte-identical across fs-a, fs-b, sqlite, postgres and identical to the :7:3/:7:5 recorded values:

- det-001 `faf4b4633ea3da161c28d833333575a00860180f54af3da29a78ffd38c356a82` (Governance Initiation, linkage 2)
- det-002 `01986c4cde0d61d9b58af9b3c7c68cde4cfad2df870a35ae16ec783bea925d49` (Explicit Submission, linkage 0)

## Scope limits honestly recorded

- The postgres store is disposed by its final chain `verify` phase (by design), so a live third-provider CLI smoke was not re-executable post-chain. Postgres equivalence rests on the corpus provider-conformance tests (battery green) plus the four-run compare estate — not on a live smoke.
- **Observation (non-blocking):** sqlite `persist` requires a pre-existing storage root; filesystem `persist` creates its own. A bootstrap/operator nuance, not a behavioural equivalence claim (no equivalence assertion covers root auto-creation). Reproduced once during validation, resolved with `mkdir -p`, recorded in D-V1.

## Verdict

**NO MATERIAL PROVIDER DIVERGENCE FOUND.** Provider equivalence claim REPRODUCED under independent challenge.
