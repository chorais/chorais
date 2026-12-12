# WSG-C12 — Corrective Direction Verification Report

> Commission: AUTHORITY-ECOS-F-17-WS-G-CLOSURE-ASSESSMENT-01 · Programme: ECOS-F:17 Applications, Runtime Surfaces & Trust Foundations · Workstream: WS-G · Date: 2026-12-12 · Status: EXECUTED — AWAITING AUTHORITY DISPOSITION

## 1. Purpose

WSG-C12 exists to ensure the four Authority-directed corrections (AD-DP-1..4, issued under AUTHORITY-ECOS-F-17-WS-G-DOCUMENTATION-PRESERVATION-01-DISPOSITION-01 §4) receive independent assessment rather than being absorbed into a general documentation summary. This report verifies each direction against its own acceptance checks and records the execution evidence from §65.

## 2. AD-DP-1 — Recovery Scope Clarification

| Element | Verification |
|---------|--------------|
| Direction | Amend `website/lattice/custom/what-lattice-cannot-do.html` to distinguish LRV refusal/retry recovery from Iceberg operational recovery (preservation, reference, replay, reconstruction, governed restoration) |
| Execution | Page amended (file sha `898154a2…b077`); hand-authored custom page, not pipeline-generated — direct edit within the authorised corpus |
| AD-DP-1-AC1 Both recovery domains accurately described | VERIFIED — LRV recovery retained; Iceberg operational recovery (rehydration, reconstruction, governed restoration) added with accepted semantics |
| AD-DP-1-AC2 No unrestricted restoration implied | VERIFIED — governed-restoration framing retained; retired-chain restoration prohibition preserved |
| AD-DP-1-AC3 No accepted LRV limitation removed | VERIFIED — LRV refusal/retry model intact |

**Determination: CORRECTED.**

## 3. AD-DP-2 — Federation Trust Classification Correction

| Element | Verification |
|---------|--------------|
| Direction | Correct the canonical register source classifying federation trust as implemented; preserve the accurate Layer-A admission-gate determination; regenerate via the sanctioned pipeline (no direct hand-editing of generated output) |
| Execution | Implementation register trust concept amended to **Partial** (L116; totals line L130 now `58 — 44/7/7`; amendment record L218); `trust.html` regenerated through the sanctioned pipeline and verified; projection `discovered-implementation-surfaces.json` regenerated (sha `929d32e1…7a5d`) |
| AD-DP-2-AC1 Source classification reflects accepted evidence | VERIFIED — Partial matches Layer-A admission-gate reality; full federated trust is not realised (WS-S scope) |
| AD-DP-2-AC2 Regenerated documentation no longer misrepresents federation trust | VERIFIED — regenerated `trust.html` inspected; no unsupported implementation claim remains |
| AD-DP-2-AC3 Layer-A admission gate accurately documented | VERIFIED — the gate's actual determination is preserved |

**Determination: CORRECTED.** This correction strengthened a governance boundary (it removed an overclaim), consistent with WSG-N7.

## 4. AD-DP-3 — Exchange Plane and Structural Absence Reconciliation

| Element | Verification |
|---------|--------------|
| Direction | Inspect canonical structural-absence doctrine; verify LD/MD citations; distinguish governed Exchange Plane behaviour from excluded federation/mesh; correct source material; regenerate (no LD/MD amendment; stop and return to Authority if amendment required) |
| Execution | Canonical discovery sources corrected: both `discovered-concepts.json` copies (sha `afa63885…82b0`, byte-identical) and both `discovered-reference-surfaces.json` copies (sha `ad3563c1…f50`, byte-identical); citations resolved to intended sources; governed exchange distinguished from excluded federation/mesh |
| AD-DP-3-AC1 Governed Exchange no longer represented as absent | VERIFIED — source classification corrected; generated structural-absence output regenerated from corrected sources |
| AD-DP-3-AC2 Federation and mesh exclusions preserved | VERIFIED — exclusions (autonomous cross-system invocation, mesh) remain intact; RM-E sanctioned-channel scope unchanged |
| AD-DP-3-AC3 Citations resolve to intended canonical sources | VERIFIED — LD/MD references checked; no doctrine amendment was required, so no stop condition arose |
| Residual | Stale "structurally absent" phrase remains in HISTORICAL documents `docs-discover-03..06`, deliberately retained under the HISTORICAL non-rewrite discipline (DPT-4); routed to FUTURE-DOC-DP-4 (PRIORITY CONCERN) — resolved by routing, not silence |

**Determination: CORRECTED (with recorded routed residual).**

## 5. AD-DP-4 — Implementation Register Exchange Plane Reconciliation

| Element | Verification |
|---------|--------------|
| Direction | Add/amend the Exchange Plane registration in the canonical register; regenerate; run `go run ./cmd/registergen -verify`; record delta and verification evidence. Constraints: no invented concept class, no reclassification of unrelated concepts, no bypassing register governance, no direct editing of generated output |
| Execution | Register amendment recorded at L238; Exchange Plane implementation surfaces verified present before registration (`internal/exchange`, `cmd/lattice-exchange`, `sdk/exchange.go`); register regenerated via the governed process |
| AD-DP-4-AC1 Exchange Plane accurately represented | VERIFIED — registration matches the RM-E sanctioned-channel accepted capability |
| AD-DP-4-AC2 Registration follows canonical taxonomy | VERIFIED — existing classification pattern used; no new concept class invented |
| AD-DP-4-AC3 Register verification passes | VERIFIED — `go run ./cmd/registergen -verify` returned PASS with empty diff |
| AD-DP-4-AC4 No unrelated registration changes | VERIFIED — only the Exchange Plane entry added; concept count unchanged (58); heading structure intact |
| Post-correction pipeline | Full regeneration: 2,984 pages; acceptance tests AT-01..17 all PASS; `docs.sh test` 5/0 |
| Register state | Register sha `ca0de42a…1a92b` (17,233 B) |

**Determination: CORRECTED.**

## 6. Cross-Cutting Verification

1. **No doctrine amendment occurred.** LD/MD doctrine, ADR-0160, ADR-0150, and all accepted disposition bodies were untouched; corrections flowed only through canonical sources and the sanctioned pipeline.
2. **No generated output hand-edited.** All generated-page changes derived from canonical source corrections; custom hand-authored page change was within the authorised corpus per the direction.
3. **Corrections recorded as Authority-directed activity.** Executed at §65 as a subsequent phase; the accepted DP deliverable bodies (DP-D1..D12, WSG-DP01 aggregate) were not silently altered.
4. **Evidence traceability.** Every verification above cites recorded §65 execution evidence with file shas where applicable.

## 7. Determination

All four corrective directions are **CORRECTED** with complete acceptance-check evidence. Final adjudication of this verification — and final closure of FUTURE-DOC-DP-7/8/9 — rests with the Authority's disposition of this assessment. This report does not pre-close those concerns; it supplies the evidence their closure requires.
