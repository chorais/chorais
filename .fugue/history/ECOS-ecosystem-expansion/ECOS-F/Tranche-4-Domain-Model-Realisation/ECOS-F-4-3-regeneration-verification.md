# ECOS-F:4:3 — D-5 Regeneration Verification Report

## Status

Submitted for Authority Acceptance Review.

## 1. Purpose

Evidence that generation over the 26-class population is deterministic, drift-free and byte-stable, and that the certified artefact posture survived the third cohort realisation — including the two disclosed generator corrections (OBS-4:3-A identity emission; OBS-4:3-B enum-anchor scoping).

## 2. Verification Performed (fresh, 2026-11-19)

| Check | Command | Result |
|-------|---------|--------|
| Empty-diff regeneration | `go run ./cmd/registergen -verify` | `REGENERATION GATE: PASS (empty diff)` |
| Repeat-run determinism | generate → snapshot → generate → byte-diff | `DETERMINISM-PASS` (byte-identical logs and outputs) |
| Certification regeneration leg | `go run ./cmd/certify` | `REGENERATION: PASS — regenerated artefacts diff empty against the repository` |

The repository's committed generated artefacts are exactly what the generator produces from Register Revision 9 — no hand edits, no drift, across a population now 26 classes including the first FABRIC surfaces.

## 3. Regression Against the Certified Baseline

Baseline snapshot at `/tmp/ecos-f-4-3-baseline/` (pre-realisation, Revision 8 state; 237 files). Comparison (full-tree `diff -r`): 237 → 324 files; **0 deleted; 87 added** (78 fixtures + 9 class pages); **166 changed** — 141 fixtures, 19 docs, 3 contracts, 3 internal.

| Artefact | Diff vs baseline |
|----------|------------------|
| All 17 FA/FC struct blocks | Byte-identical |
| All 17 FA/FC registry entries | Differ **only** by added `IdentityField` lines (FA-ASSERTION gains `IdentityField: "Id"`; FA-PERSPECTIVE, FA-LENS, FA-ENGRAM, FA-UNDERSTANDING-EVENT, FA-RELATIONSHIP-AGGREGATE gain `IdentityField: ""`) — OBS-4:3-A, disclosed, behaviour-neutral |
| 141 changed legacy fixtures | 140 differ on the `revision:` line only (8 → 9); the 141st is `index_gen.yaml` (live-derived growth, +225 lines for 78 new entries — expected, not drift) |
| `negative-version-violation.yaml` | Unchanged (revision 99 preserved by design) |
| 8 FA + 9 FC class pages | Revision lines only (8 → 9, ×2 each) |
| FA-ASSERTION struct/fixtures | Byte-identical struct; registry entry gains identity line only |
| `contracts/register.yaml` | Revision 9; `supported_revisions: [1..9]`; revision-9 provenance comment (mandated amendment) |
| `contracts/families/fb-governance-trust-bridge.yaml` | Status/generation promotion only; derivation content untouched; stale header prose untouched |
| `contracts/families/post-ratification-fabric.yaml` | FF-B/FF-C status/generation promotion only; **FF-A byte-untouched (verified by diff)** |
| `internal/registergen/model.go`, `internal/registergen/generate.go` | The two disclosed corrections (OBS-4:3-A, OBS-4:3-B) |
| `internal/contract/gen/latticecontracts_gen.go` | 1150 → 1187 lines; 26 class types; header derivation line `17/25/1` → `26/16/1` (expected) |
| crosswalk.md / manifest.md | Promotion rows only (deferred → active; 94 → 85 lines; 213 → 309 lines) |
| FB/FABRIC artefacts (9 class pages, 78 fixtures, 9 types/entries) | New — expected realisation output |

**All legacy artefact surfaces unchanged** apart from the mandated revision advance and the disclosed identity-line emission. Zero regression into the certified posture, including both cohorts realised in prior work units.

## 4. Determinism Posture

- Generation remains a pure function of the register: two consecutive runs over the 26-class population produce byte-identical output.
- Determinism now corroborated across three structurally different families plus FABRIC (knowledge records; lifecycle/preservation records; governance/trust/bridge records with a five-reference intra-family web and set-form references; qualified FABRIC surfaces with Sequence-of-ClosedEnumValue fields) — no wall-clock timestamps, no map-iteration instability, no family-specific nondeterminism.

## 5. Scratch Evidence Disposition

The baseline snapshot and restart scratch directories were transient working evidence; their material results are transcribed in this report and D-6, and the scratch paths are removed after deliverable production.
