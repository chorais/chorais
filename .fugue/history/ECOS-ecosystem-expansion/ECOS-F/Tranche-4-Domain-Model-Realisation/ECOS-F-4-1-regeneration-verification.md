# ECOS-F:4:1 — D-5 Regeneration Verification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that generation over the extended (multi-class) population is deterministic, drift-free and byte-stable, and that the certified artefact posture survived cohort realisation.

## 2. Verification Performed (fresh, 2026-11-19)

| Check | Command | Result |
|-------|---------|--------|
| Empty-diff regeneration | `go run ./cmd/registergen -verify` | `REGENERATION GATE: PASS (empty diff)` |
| Repeat-run determinism | generate → snapshot → generate → byte-diff | `DETERMINISM-PASS` (byte-identical) |
| Certification regeneration leg | `go run ./cmd/certify` | `REGENERATION: PASS — regenerated artefacts diff empty against the repository` |

The empty-diff check demonstrates the repository's committed generated artefacts are exactly what the generator produces from Register Revision 7 — no hand edits, no drift. The double-run demonstrates two consecutive generator executions produce byte-identical output.

## 3. Regression Against the Certified Baseline

Baseline snapshot retained at `/tmp/ecos-f-4-1-baseline/` (pre-realisation state of generated artefacts). Comparison results:

| Artefact | Diff vs baseline |
|----------|------------------|
| FA-ASSERTION struct block | Byte-identical |
| FA-ASSERTION registry entry | Byte-identical |
| `FA-ASSERTION.md` class page | Revision lines only (6 → 7, ×2) |
| 11 legacy fixtures (`assertion-*`, `negative-*`) | `revision:` line only (6 → 7) |
| `negative-version-violation.yaml` | Unchanged (revision 99 preserved by design for version-violation coverage) |
| `index_gen.yaml` | Cohort entries appended (expected) |
| Cohort artefacts (7 class pages, 70 cohort fixtures, new types/entries) | New — expected realisation output |
| Generator header derivation line | `1 implemented / 41 derived` → `8 implemented / 34 derived` (expected) |

**16/16 legacy artefact surfaces unchanged** apart from the mandated revision advance. This is the strongest available proof that cohort realisation introduced no regression into the certified posture.

## 4. Determinism Posture

- Generation is a pure function of the register: identical register input produces identical artefact bytes across runs.
- Determinism was corroborated under the *extended* multi-class population, not merely the legacy single-class population — the 4:0 hardening claim is now proven under real cohort conditions.
- Certification independently re-executes regeneration (`REGENERATION: PASS`) so the posture is verified twice per battery.

## 5. Scratch Evidence Disposition

The baseline snapshot and restart scratch directories were transient working evidence retained only until deliverable production; their material results are transcribed above and in D-6/D-7. Scratch paths are removed after this report's production.
