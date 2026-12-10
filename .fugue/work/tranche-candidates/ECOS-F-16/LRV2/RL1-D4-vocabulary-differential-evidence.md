# RL1-D4 — Vocabulary Differential Evidence

**Programme:** ECOS-F:16 — Operationalisation, Applications & Successor Validation (Tranche-16)
**Workstream:** T16-W2 — LRV2, Operational Understanding Validation
**Commission of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-RL1 (§7 RL1-D4; §9 Differential Validation Requirement; §10 Acceptance Criteria)
**Addendum of record:** AUTHORITY-ECOS-F-16-LRV2-LENS-REALISATION-01-ADDENDUM-01 (§7 Non-LRV Validation Requirement; §10 Coverage Expansion)
**Status: CANDIDATE — awaiting Authority disposition. Executor deliverable; never self-ACCEPTED.**
**Date:** 2026-12-10
**Execution posture:** four-arm descriptor-driven differential, deterministic echo provider. Lattice HEAD: `c071e980`.

---

## 1. Purpose

Commission §9 requires: for the same evidence, perspective and question set, execute
**No Lens / Governance Lens / Operational Lens / Preservation Lens** and demonstrate whether
**Understanding, Proposal, Candidate, Governance Intake** change materially.

## 2. Design Of Record

- **Single operative delta:** verified by programmatic diff — across the four descriptors the
  only operative difference is the `lenses:` chain (arm-specific id/title/purpose aside).
- **Shared corpus:** 7 declared FA-ASSERTION references with vocabulary-term-bearing ids
  (`AUTHORITY-APPROVAL-01`, `STEWARDSHIP-LINEAGE-01`, `RESTART-FAILURE-01`,
  `AVAILABILITY-OBSERVABILITY-01`, `ARCHIVE-SNAPSHOT-01`, `RETENTION-CONTINUITY-01`,
  `NEUTRAL-POSTURE-01` — the last bears no vocabulary terms and demonstrates absence disclosure).
  Declared-reference posture: ids consumed verbatim, records not persisted (same posture as all
  descriptor-driven runs).
- **Held constant:** single perspective `lens-observer` (neutral binding explanation), single
  reasoning question, full PI-4 order, confidence families Professional-Consensus / Observed /
  Measured / Modelled / Testimonial, expected {false, 0, true}, governance classification.
- **Provider:** generation-echo v1 (deterministic; BS-5 live-LLM capture-and-pin posture
  unchanged — echo arm is sufficient for AC-RL-1..5 determinism).

## 3. Runs Of Record

Evidence root: `lattice/tests/results/ECOS/ECOS-F/Tranche-16-Operationalisation-Validation/LRV2-RL1/run-01/lv1-d4-differential/`
(fresh sibling of the byte-frozen `LRV2/` evidence root). Full digests and sha256 in
`differential-analysis.yaml` in the same directory.

| Arm | Descriptor | Journal sha256 | Journal digest (harness) |
|---|---|---|---|
| NOLENS | `EX-LV1-NOLENS.yaml` (`lenses: []`) | `68ccf652…3e12e09b1` | `1acd72be…853145a` |
| GOV | `EX-LV1-GOV.yaml` | `4959281c…16524dbb` | `5773ce30…4fdb4` |
| OP | `EX-LV1-OP.yaml` | `e7bcf889…bc8b25100d` | `2bb31631…d38c66e` |
| PRES | `EX-LV1-PRES.yaml` | `c761e768…33af845` | `88807edb…37f1857` |

Every arm: 11 replay entries, **all Original == Replay**; 7 proposals · 7 candidates · 0 raised citations.

## 4. Stage-Digest Differential (full values in `differential-analysis.yaml`)

| Stage | Differs across arms? |
|---|---|
| Descriptor | Yes (by construction — lens chain) |
| Perspective | Yes — **naming artefact, see §5** |
| Working Set | Yes — **naming artefact, see §5** |
| Weighted Evaluation | Yes — **naming artefact, see §5** |
| Lens | **Yes — lens-attributable** |
| Interpretive Eligibility Set | **Yes — lens-attributable** |
| Interpretive Synthesis | **Yes — lens-attributable** |
| Reasoning Goal | **Yes — lens-attributable** |
| Understanding Strategy | **Yes — lens-attributable** |
| Result | **Yes — vocabulary-carriage-attributable** |
| Proposal | **Yes — vocabulary-carriage-attributable** |
| Candidate | **Yes — vocabulary-carriage-attributable** |
| Governance | **Yes — vocabulary-carriage-attributable** |
| Engram / Event | Yes |

## 5. Honest Attribution (disclosed, not hidden)

- **Working Set / Weighted Evaluation cross-arm deltas are NOT lens semantics.**
  `workingSetDigest` includes `w.PerspectiveID` (`internal/perspective/workingset.go:463–474`);
  descriptor-driven runs name the internal perspective
  `fa-perspective-lrv-<descriptor-id>-lens-observer`, so the descriptor-id naming alone changes
  those digests. Item composition (references, dispositions, order) is **identical** across arms.
- **Lens-attributable divergence begins at the Lens Digest** and persists through every
  subsequent stage.
- **Vocabulary-carriage-attributable divergence** is visible from **Result → Proposal →
  Candidate → Governance** — the understanding, its proposals, its candidates and the
  governance intake all change when the lens changes.
- **AC-RL-2 by construction:** perspective conditioning inputs are byte-identical across arms;
  only the lens chain differs.
- **Artefact eliminated on the operational surface:** the RL1-O1 run (companion candidate)
  holds the perspective record byte-identical across all four arms; there the Working Set
  digest is identical and **every** delta is purely lens-attributable.

## 6. Statement-Level Companion

Journals do not embed finding/proposal statements (stage digests + J-4 input artefacts only).
Statement-level evidence is provided by **RL1-O1** (`understand-*.txt` captures): matched items
carry `through lens vocabulary notice <lens>:<term>|<term>`; unmatched items carry explicit
absence disclosure; the no-lens arm shows no carriage at all.

## 7. Realisation Boundary (RB-2 gate provenance)

- **D-L3 amendment** (`internal/generation/echo.go` — LV-1 notice basis extended to
  `key + " " + quote`, compound reference `class/identifier` + selection explanation, both
  already disclosed verbatim in each statement): made **BEFORE** the evidence runs of record.
  The executed arms reflect the amended code — the RB-2 gate is lawful. Re-verified after
  amendment: `go vet ./...` clean, `go test ./...` 48 packages ok, 0 failures. Amendment
  provenance and rationale recorded in RL1-D3 and `TestLV1_VocabularyNoticeMatchesDeclaredReference`.
- **No Go implementation was created or modified during the evidence runs.** Changed-file
  mtimes (all pre-run, 2026-12-10T11:36–11:45+0000): `internal/generation/echo.go`,
  `internal/generation/provider.go`, `internal/lens/vocabulary.go`,
  `internal/lens/vocabulary_test.go`, `internal/generation/lens_vocab_test.go`,
  `cmd/lrv/main.go`, `cmd/lattice/understand.go`, `tests/descriptors/EX-LV1-*.yaml`.
  HEAD unchanged: `c071e980`.
- Architecture protection: replay, recovery, governance and evidence-lineage doctrine
  untouched; all replay entries Original == Replay in all four arms.

## 8. Findings

| # | Finding | AC |
|---|---|---|
| LV1-D4-F1 | All ten post-Lens stages differ across all four arms with the lens chain as the only operative delta — lens vocabulary carriage materially changes the understanding pipeline. | AC-RL-1 |
| LV1-D4-F2 | Vocabulary-carriage divergence visible Result → Proposal → Candidate → Governance: understanding, proposals, candidates and governance intake all change with the lens. | AC-RL-1, AC-RL-3 |
| LV1-D4-F3 | Lens influence distinguishable from perspective influence by construction (perspective inputs byte-identical across arms). | AC-RL-2 |
| LV1-D4-F4 | All replay entries in all arms reproduce Original == Replay — lens-conditioned runs are fully replayable and auditable. | AC-RL-4, AC-RL-5 |
| LV1-D4-F5 | The Working Set / Weighted Evaluation cross-arm deltas are a perspective-naming artefact of the descriptor harness, disclosed and corrected for on the operational surface. | disclosure of record |

## 9. Traceability

Companions: RL1-D3 (realisation), RL1-O1 (operational-surface validation + statement-level
differential), RL1-D1/D2/P1/L1 (investigation set), RL1-D6 (AC assessment), RL1-D5 (RTM/CEM/
LRV2-D9 crosswalk rows).
