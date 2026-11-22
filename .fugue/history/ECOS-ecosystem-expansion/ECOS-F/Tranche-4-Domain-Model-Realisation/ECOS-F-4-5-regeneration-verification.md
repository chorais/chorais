# ECOS-F:4:5 — D-5 Regeneration Verification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Regeneration Gate

`go run ./cmd/registergen -verify` — **`REGENERATION GATE: PASS (empty diff)`**

Regeneration against the Register at revision 11 reproduces the complete generated surface with zero diff against the repository.

## 2. Determinism Verification (repeat-run corroboration)

Two independent generator executions in separate processes, outputs captured and byte-compared:

| Artefact | Result |
|----------|--------|
| `internal/contract/gen/latticecontracts_gen.go` | **BYTE-IDENTICAL — PASS** (`cmp -s`) |
| `docs/contracts/generated/crosswalk.md` | **BYTE-IDENTICAL — PASS** (`cmp -s`) |
| Generator run logs (both runs) | **BYTE-IDENTICAL — PASS** (`cmp -s`) |

No wall-clock timestamp is emitted anywhere in the generated surface (WP-02 §4 determinism decision); generation is byte-stable.

## 3. Determinism Scope at the Expanded Population

The byte-identical result holds across the full generated surface:

- 46 struct types and 43 registry entries (42 implemented + 1 determined);
- 401-fixture corpus and fixture index;
- 42 class documentation pages, crosswalk, manifest;
- the corrected validator engine (including the TemporalInterval admission of OBS-4:5-A).

## 4. Drift Position

- No regeneration drift exists: the `-verify` gate is empty-diff and repeat runs are byte-identical.
- The only engine change in this work unit (OBS-4:5-A) was made once, in generator source, before the passing gates; the emitted engine is reproducible from the current generator source plus the Register alone.

## 5. Boundary

Regeneration evidence covers contract-surface reproducibility. Behaviour surfaces (evolution, maturity evaluation, dissonance processing) remain excluded by charter scope and standing pauses; none exists to regenerate.
