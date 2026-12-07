# WS-E-6-D2 — Promotion Policy Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-6-COMMISSION-01 (COMMISSIONED) §7–§9, §11 deliverable D2; ADDENDUM-01 §5–§6 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-5-REVIEW-DISPOSITION-01 (default-safety posture inherited); ADDENDUM-01 §6 default rule -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-6 Governance Decision Execution
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/execution.go` (`PromotionClassificationMatrix`, `PromotionRow`, `checkPromotionGate`, `preDeclaredExecutionPolicies`, `PromotionClasses`)
- **Architectural basis:** commission §7 Promotion Policy Review (PP-1..PP-3), §9 Default Safety Rule; ADDENDUM-01 §5–§6

---

## 1. The three commissioned pathways evaluated (commission §7)

| Pathway | Commission question | Determination of record |
|---|---|---|
| **PP-A Automatic** (PP-1) | can any candidate type be safely promoted automatically? | **No.** No candidate type of record satisfies the APS-1..5 safeguards evidence today (no reversible-consequence evidence exists for any durable class), so no automatic pathway is justified. The classification is refused structurally even if a future matrix edit attempted it (`checkPromotionGate` → ET-1, `RAT-E6-F4`). |
| **PP-B Managed** (PP-2) | which outcomes may execute under a pre-declared operator policy? | **None today.** The mechanism is implemented — a managed classification proceeds only when a pre-declared execution policy of record exists for the candidate type — and `preDeclaredExecutionPolicies()` returns the empty map: WS-E-6 declares no managed policies (ADDENDUM-01 §5 posture; `TestRATE6D5PolicyManagedExecutionUnavailable`, PASS — decision retained, execution absent). |
| **PP-C Human Review** (PP-3) | which outcomes require deliberate governance review? | **Every candidate type of record.** The recorded accepted decision with provenance *is* the governance review and approval; the runtime realises it, never promotes by itself. |

## 2. The default safety rule, made executable

Commission §9: *Human Review Required is the default classification; automatic pathways must be justified — never assumed.* The implementation makes the default structural, not conventional:

- `PromotionClassificationMatrix()` derives every row from the D1 doctrine matrix; every row is **PP-C** with a justification that cites the default safety rule (`TestWSER6PromotionDefaultSafetyRule`, PASS).
- `promotionClassificationFor` is the sole classification source — the runtime cannot self-authorise a pathway (`TestRATE6G7`, PASS — classification of record derives from the matrix).
- `checkPromotionGate(classification, candidateType)` refuses PP-A by name (ET-1, rule `WS-E6-E1`, citing RAT-E6-F4 and APS-1..5) and lawfully withholds PP-B when no policy exists (`TestRATE6F4AutomaticPromotionWithoutSafeguards`, `TestRATE6D5`, PASS).

## 3. Promoted-outcome classification (ADDENDUM-01 §7 — no row may be left blank)

Every candidate type → **PP-C Human Review Required**; see the D8 pack for the full row-by-row matrix with justifications. The promotion class is carried on every execution record (`ExecutionRecord.PromotionClass`) and re-derived at replay — a replayed execution claiming a promotion class other than the classification of record is refused as fabrication (`ReplayExecution` promotion-class floor; `RAT-E6-F6` posture).

## 4. Acceptance criteria evidenced

- **AC-E6-6** (classifications complete) — `TestRATE6G7`, `TestWSER6PromotionDefaultSafetyRule` (PASS).
- **AC-E6-7** (automatic safeguards verified) — `TestRATE6F4`, `TestRATE6D5` (PASS).
- **AC-E6-12** (runtime non-governative) — the PP-C default is the governance boundary in miniature: the runtime executes a decision governance already made; it never manufactures the authority to execute (`TestWSER6ReadinessGates`, PASS — Gate E READY).

*End of WS-E-6-D2.*
