# ECOS-F:4:2 — D-5 Regeneration Verification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that generation over the 17-class population is deterministic, drift-free and byte-stable, and that the certified artefact posture survived the second cohort realisation.

## 2. Verification Performed (fresh, 2026-11-19)

| Check | Command | Result |
|-------|---------|--------|
| Empty-diff regeneration | `go run ./cmd/registergen -verify` | `REGENERATION GATE: PASS (empty diff)` |
| Repeat-run determinism | generate → snapshot → generate → byte-diff | `DETERMINISM-PASS` (byte-identical) |
| Certification regeneration leg | `go run ./cmd/certify` | `REGENERATION: PASS — regenerated artefacts diff empty against the repository` |

The repository's committed generated artefacts are exactly what the generator produces from Register Revision 8 — no hand edits, no drift, across a population now double the 4:1 scale.

## 3. Regression Against the Certified Baseline

Baseline snapshot at `/tmp/ecos-f-4-2-baseline/` (pre-realisation, Revision 7 state). Comparison:

| Artefact | Diff vs baseline |
|----------|------------------|
| All 8 FA struct blocks | Byte-identical |
| All 8 FA registry entries | Byte-identical |
| 8 FA class pages | Revision lines only (7 → 8, ×2 each) |
| 10 legacy fixtures (`assertion-*`, `negative-*`) | `revision:` line only (7 → 8) |
| `negative-version-violation.yaml` | Unchanged (revision 99 preserved by design) |
| `index_gen.yaml` | FC entries appended (expected) |
| FC artefacts (9 class pages, 76 fixtures, 9 types/entries) | New — expected realisation output |
| Generator header derivation line | `8 implemented / 34 derived` → `17 implemented / 26 derived` (expected) |
| crosswalk.md / manifest.md | Promotion rows only (deferred → active; implemented list extended) |

**All legacy artefact surfaces unchanged** apart from the mandated revision advance. Zero regression into the certified posture, including the FA cohort realised one work unit ago.

## 4. Determinism Posture

- Generation remains a pure function of the register: two consecutive runs over the 17-class population produce byte-identical output.
- Determinism now corroborated across two structurally different families (knowledge records; lifecycle/preservation records with enums, sequences and cross-family references) — no wall-clock timestamps, no map-iteration instability, no family-specific nondeterminism.

## 5. Scratch Evidence Disposition

The baseline snapshot and restart scratch directories were transient working evidence; their material results are transcribed in this report and D-6, and the scratch paths are removed after deliverable production.
