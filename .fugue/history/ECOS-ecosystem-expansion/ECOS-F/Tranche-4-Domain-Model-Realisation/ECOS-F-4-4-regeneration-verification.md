# ECOS-F:4:4 — D-5 Regeneration Verification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that generation over the 35-class population is deterministic, drift-free and byte-stable, and that the certified artefact posture survived the fourth cohort realisation — executed with zero generator source change (OBS-4:4-A).

## 2. Verification Performed (fresh, 2026-11-19)

| Check | Command | Result |
|-------|---------|--------|
| Empty-diff regeneration | `go run ./cmd/registergen -verify` | `REGENERATION GATE: PASS (empty diff)` |
| Repeat-run determinism | generate → snapshot → generate → byte-diff (gen file, crosswalk, logs) | `DETERMINISM-PASS` (byte-identical) |
| Certification regeneration leg | `go run ./cmd/certify` | `REGENERATION: PASS — regenerated artefacts diff empty against the repository` |

The repository's committed generated artefacts are exactly what the generator produces from Register Revision 10 — no hand edits, no drift, across a population now 35 classes including the first self-referential surfaces and recorded-not-enumerated reference bindings.

## 3. Regression Against the Certified Baseline

Baseline snapshot at `/tmp/ecos-f-4-4-baseline/` (pre-realisation, Revision 9 state; 355 files including a shallow `.git` copy — 327 working-tree files). Comparison (full-tree `diff -rq`): **0 deleted; 107 added** (98 fixtures + 9 class pages); **242 changed** — 209 fixtures + index (210 paths under `tests/fixtures/generated/`), 28 docs, 3 contracts, 1 generated-output file.

| Artefact | Diff vs baseline |
|----------|------------------|
| All 26 prior struct blocks (FA/FB/FC/FABRIC) | Byte-identical |
| Gen file | 1187 → 1549 lines; diff removes exactly 3 header lines (revision, derivation counts `26/16/1` → `35/7/1`, `supportedRevisions` envelope) — everything else additive; header derivation line now `35 implemented / 7 derived / 1 determined` (expected) |
| 209 changed legacy fixtures | Revision line only (9 → 10); `index_gen.yaml` live-derived growth (+98 entries, expected, not drift) |
| 26 `version-violation` negatives | Byte-unchanged (invalid revision payload preserved by design) |
| 28 pre-existing class pages | Revision lines only (9 → 10) |
| `contracts/register.yaml` | Revision 10; `supported_revisions: [1..10]`; revision-10 provenance comment (mandated amendment) |
| `contracts/families/fd-discovery-exchange.yaml` | 12-line diff — six status/generation pairs only; derivation content untouched; stale header prose untouched |
| `contracts/families/fe-observation.yaml` | 6-line diff — three status/generation pairs only; derivation content untouched; stale header prose untouched |
| `internal/registergen/` (generator source) | **Byte-identical — zero corrections** (OBS-4:4-A) |
| `internal/` other than generated output | Byte-identical — no engine, store, harness, restart or certify source change |
| crosswalk.md / manifest.md | Promotion rows only (deferred → active; 85 → 76 lines; 309 → 425 lines) |
| FD/FE artefacts (9 class pages, 98 fixtures, 9 types/entries) | New — expected realisation output |

**All legacy artefact surfaces unchanged** apart from the mandated revision advance. Zero regression into the certified posture, including all three cohorts realised in prior work units and the certified FA-ASSERTION baseline.

## 4. Determinism Posture

- Generation remains a pure function of the register: two consecutive runs over the 35-class population produce byte-identical output (gen file, crosswalk and run logs compared byte-for-byte).
- Determinism now corroborated across five structurally different surfaces: knowledge records (FA); governance/trust/bridge records with an intra-family reference web (FB); lifecycle/preservation records (FC); qualified FABRIC surfaces (FABRIC); and now discovery/exchange/observation records featuring the first self-referential class (12 self-references in FD-DISCOVERY-CONTEXT-RECORDS), the widest multi-family target set (FE-HEALTH, 9 targets), recorded-not-enumerated bindings and an 82-of-126 optional-field posture — no wall-clock timestamps, no map-iteration instability, no family-specific nondeterminism.

## 5. Scratch Evidence Disposition

The baseline snapshot and restart scratch directories were transient working evidence; their material results are transcribed in this report and D-6, and the scratch paths are removed after deliverable production.
