# ECOS-F:4:6 — D-3 Byte-Stability & Determinism Report

## Status

Submitted for Authority Acceptance Review.

## 1. Regeneration Gate (E-6)

`go run ./cmd/registergen -verify` (fresh, 2026-11-19):

```
REGENERATION GATE: PASS (empty diff)   — exit 0
```

Regeneration against the Register at revision 11 reproduces the complete generated surface with zero diff against the repository.

## 2. Determinism Verification — Repeat-Run Corroboration (E-7)

Two independent generator executions in separate processes. Pre-run copies of the emitted surfaces were taken before any run; post-run artefacts were captured after each run and byte-compared:

| Comparison | Result |
|---|---|
| Run A vs Run B — `internal/contract/gen/latticecontracts_gen.go` | **BYTE-IDENTICAL — PASS** (`cmp -s`) |
| Run A vs Run B — `docs/contracts/generated/crosswalk.md` | **BYTE-IDENTICAL — PASS** (`cmp -s`) |
| Run A vs Run B — generator run logs (both runs) | **BYTE-IDENTICAL — PASS** (`cmp -s`) |
| Post-run vs pre-run — gen file | **BYTE-IDENTICAL — PASS** |
| Post-run vs pre-run — crosswalk | **BYTE-IDENTICAL — PASS** |

The repeated executions therefore (a) agree with each other and (b) agree with the repository state entering this work unit. No wall-clock timestamp is emitted anywhere in the generated surface (WP-02 §4 determinism decision, recorded WP-04 deviation). No regeneration drift exists.

## 3. Determinism Scope

The byte-identical result holds across the complete generated surface:

- 46 struct types and 42 registry entries (the realised population) plus `supportedRevisions` envelope data;
- the 401-fixture corpus and fixture index (exercised empty-diff by the certification REGENERATION gate);
- 42 class documentation pages, crosswalk and manifest (44 generated `.md` files);
- the validator engine including the OBS-4:5-A TemporalInterval admission, itself reproducible from generator source plus Register.

## 4. Revision-Envelope Integrity (E-8)

- Register `supported_revisions: [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]`; generated `supportedRevisions` identical; `revisionSupported()` enforces the envelope in the generated contract data.
- Out-of-envelope rejection: **42 version-violation negatives — exactly one per implemented class, each at revision 99** — all rejected with the expected version rule, 42/42 PASS in the certification battery.
- All accepted surfaces remain conformant within [1..11]; persisted revision 1–10 records remain conformant (restart validation re-admits and re-validates the full corpus).

**C-2 Byte-Stability — PASS. C-3 Revision Envelope Integrity — PASS.**
