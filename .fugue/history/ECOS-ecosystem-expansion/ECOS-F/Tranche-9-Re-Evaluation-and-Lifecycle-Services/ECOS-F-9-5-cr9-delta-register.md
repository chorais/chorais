# ECOS-F:9:5 — CR-9 Delta Register

> Work unit: ECOS-F:9:5 — Lifecycle Machinery and Integration
> Realisation. Commission: AUTHORITY-ECOS-F-9-5-COMMISSION-01.
> Executor: Fugue agent · 2026-11-27. CR-9 CANDIDATE grade — deltas
> classified for Authority review; none ratified until
> AUTHORITY-ECOS-F-9-5-REVIEW-01 accepts them. Consumes the accepted
> :9:3 values (ST/SA/SIF/SCR-9, SCH/TRG/TC/RIC-9, RVW/RST-9, PRJ-9,
> SPR-9, UCC/LIC/BPC/UIO-9, CEM-9/CD-9/AE-9, EV-9-B/X/C) — none
> invented.

## 1. Register deltas

| ΔR | Classification | Delta | Authority disposition sought |
|---|---|---|---|
| ΔR-1 | Register / namespace | **ECOS-LIFECYCLE admitted as the 46th class in-14**, additive inside the existing family contract **F-ECOS-R** (`contracts/families/f-ecos-reeval.yaml`) — **no new family file**. Namespace identity fixed tuple `ecos/lifecycle` carries a **PROPOSED registration posture**. **Registration RECOMMENDATION** included in the submission; actual approval is an Authority act (mirrors the :9:4 `ecos/reeval` flow). | Accept class admission (additive in-14) + decide namespace registration. |
| ΔR-2 | Generated surface | Class document, manifest/crosswalk, derivation status 45; **14 new generated fixtures** (`tests/fixtures/generated/ecos-lifecycle-*.yaml`) + 14 index rows. | Accept as generator-produced estate. |
| ΔR-3 | Corpus constants | Corpus-constant test maintenance: **46/45/1 classes, 305 invariants**. | Accept. |
| ΔR-4 | New package + CLI | `lattice/internal/lifecycle/` (14 files) + `cmd/lifecycle/main.go` — the machinery implementation of D-1..D-5. | Accept as commission-mandated realisation. |
| ΔR-5 | Reeval input-set completion | `ClassLifecycleRef = "ECOS-LIFECYCLE"` added to the closed input-class set; `classifyInput` RI-4 mapping — **RI-4 lifecycle events now representable**; family typed_targets extended to ECOS-LIFECYCLE. Completes the RI-4 posture noted at :9:4 (CR-9-1 divergence source). | Accept as specification-conformant completion. |
| ΔR-6 | Posture documentation | RI-5 stimulus events remain **unrepresentable** — typed fail-closed, documented honest posture (consistent with :9:4 review RF-5). | Accept unchanged posture. |
| ΔR-7 | Scan vocabulary adaptation | **machineryMarkers adaptation**: scheduler / stimulus-engine / projection-engine tokens are excluded from machinery carriage marker sets — those scans live in the reeval engine scope scans, kept clean by construction (machine-built scopes use safe keys e.g. `stimulus-class`, `handling`). | Accept adaptation (mirrors :9:4 ΔR-9 posture). |
| ΔR-8 | Administrative correction | **D-9 CR-9-1 correction executed**: family YAML note aligned to the governing specification estate (authorised by AUTHORITY-ECOS-F-9-4-REVIEW-01 §4; see D-9 record). Divergence no longer exists. | Acknowledge executed correction. |
| ΔR-9 | Identity carriage decision | **Wire-form SubjectReference**: machinery records carry SubjectReference in deterministic internal string form; the wire form is the RecordReference mapping the contract validates. | Accept as implementation adaptation (mirrors :9:4 trigger-origin decision posture). |
| ΔR-10 | Derivation scoping | **E1 scoping**: successor detection operates over the pinned input estate (deterministic, estate-bounded — no open-ended discovery). | Accept. |
| ΔR-11 | Evidence posture | **Digest-absence posture carried forward from VL-10** (FCQR-8-02 ownership unchanged): digest presence + recomputation match demonstrated (CLI `match=true`); verification depth remains future assurance scope; partial assurance grade noted in EV-9-C-2. | Accept honest posture. |
| ΔR-12 | Provenance decision | **Review-instance origin-stitching**: the review instance derives from the lifecycle origin (`DerivedFrom`) when `origin.Class == ECOS-LIFECYCLE`, giving the stimulus→review chain a single CR-5-appendable lineage. | Accept. |
| ΔR-13 | Trust posture | **FF-10 pre-use-lineage posture**: REVIEW-INSTANCE + INPUTS-ASSEMBLED persist **before** the engine trust gate; on trust refusal the review remains **open**, nothing persists at the engine, no closure transition follows. | Accept (auditability requires pre-use records; grant-path absence unaffected). |
| ΔR-14 | Monotonicity mapping | **Non-decreasing monotonicity**: the closed kind-consistency mapping puts ROUTING-RESULT records and their routed transitions both in `StateRouted`, so strict advance would fail on a legitimate chain; SPR-9-4 is realised as non-decreasing order (states + sequences). No specification text modified. | Accept interpretation. |
| ΔR-15 | Honest observation (no code delta) | **Reeval test-count divergence**: 14 test functions measured at :9:5 (13 commission-corpus tests + `TestEvidenceBuildersAreConditional` = exactly the :9:4 commission-specified inventory, all passing) versus the "15/15 tests" recorded at :9:4 acceptance (RF-8). Flagged for authority attention; the :9:4 record is **not altered** by the executor. | Note for review; decide whether :9:4 RF-8 wording warrants an authority-side annotation. |

## 2. Aggregate compliance

- No BX-9 violation: no distributed execution machinery, no runtime
  expansion beyond the ratified perimeter, no paused capability
  opened, no CP-5, no certification or validation performed, SI-1
  unmodified.
- No M-7 / M7-1..M7-10 / BX-9-1..BX-9-9 / SR-1..SR-7 text modified.
- Register: **Revision 14, additive in-14** (46th class); REGENERATION
  GATE PASS (empty diff).
- New identifier families: DEF-SA-9-3-TRUST and sibling typed-failure
  codes, F-9-5-D1-1..F-9-5-D8-1 findings, ΔR-1..ΔR-15 — all verified
  distinct from accepted corpus families.

*End of CR-9 delta register.*
