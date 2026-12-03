# WS-B-1-D3 — Confidence Threshold Model

<!-- PROMOTION METADATA (ADDENDUM-02 §4 — additive only, content unaltered) -->
<!-- Ratified By: ECOS Authority -->
<!-- Authority Act: AUTHORITY-ECOS-F-15-WS-B-1-REVIEW-DISPOSITION-01 (PASS WITH CONDITIONS; WS-B-1 COMPLETE · ACCEPTED) -->
<!-- Ratification Date: 2026-12-03 -->
<!-- Role: Authoritative Confidence Foundation deliverable (WS-B-1-D3) -->
<!-- Conditions: COND-B1-A (RA-C1..C5 active obligations), COND-B1-B (confidence class-owned), COND-B1-C (DP-UE-D sole Understanding Confidence path), COND-B1-D (F-1..F-11 traceable until dispositioned) -->
<!-- Promoted from: .fugue/work/tranche-candidates/ECOS-F-15/WS-B/WS-B-1/ (candidate original preserved) -->

**Parent Act:** AUTHORITY-ECOS-F-15-WS-B-COMMISSION-01 (§WS-B-1, AUTHORISED IMMEDIATELY)
**Gate:** DG-01 Confidence Behaviour Gate — **CLOSED** (AUTHORITY-ECOS-F-15-D13-DISPOSITION-01)
**Status:** ACTIVE-CANDIDATE — Authority review pending
**Date:** 2026-12-03
**Evidence classification:** Citations file + locator; SILENT stated as SILENT; analyst proposals labelled RECOMMENDED.

---

## 1. The governing rule

> "Thresholds select; they never modify" — ADR-0121 D3.

Every threshold in F:15 is a **selection mechanism over candidates, ordering and routes**. A threshold crossing never writes a confidence value, never changes a record's governance state, and never executes an action by itself. Where an outcome follows a threshold crossing, the outcome is produced by the owning governance or lifecycle process acting on the selected candidate (D2 §2 channels; DP-G candidates-only).

## 2. Threshold carriers that already exist in the corpus

| Carrier | Form | Function | Source |
|---|---|---|---|
| **Lens Confidence Thresholds** | Lens constraint field, examples 0.50 / 0.75 / 0.95 | "Controls uncertainty tolerance"; part of Constraint Accumulation; conflict between lenses resolved by Least Privilege (most restrictive wins) | perspective-model F:4.2 L128; F:4.12 L1632, L1795–1807; F:4.10 L1073–1083, L1186–1195, L1227 |
| **Lens Confidence Interpretation** | Lens output | How a lens interprets confidence during interpretation | perspective-model F:4.2 L128 |
| **IA-08-O3 maturity-transition thresholds** | Named as one possible threshold type | Confidence thresholds as maturity-transition gates | IA-08-O3 — **OPEN, Authority question**, and bounded by DP-4=B (confidence one factor, never maturity) |
| **DP-3=B re-evaluation candidate thresholds** | Governed thresholds (policy-owned) | Confidence change beyond threshold creates a Re-Evaluation **Candidate** | D13 §5 (DP-3=B) |

## 3. RECOMMENDED threshold taxonomy for F:15

Five threshold classes. Each is a policy-owned parameter; none is a code constant; each inherits the D1 DP-7 behaviour-category parameter sets.

**T-1. Selection thresholds (lens-executed).** Lens Confidence Thresholds filtering/selecting within the Interpretive Eligibility Set. Executed during WS-C lens execution; most-restrictive-wins on conflict (F:4.12). They shape which inputs reach understanding — they do not touch stored values.

**T-2. Ordering thresholds (retrieval/distribution).** Confidence-aware retrieval ordering (WS-E). Under DP-2=A, confidence is ranking/selection/ordering/prioritisation **and never a mandatory discovery admission stage**; canonical discovery remains Governance Filter → Collection Filter → Discovery (D13 §4). T-2 thresholds may re-order and may gate presentation of items below a floor, but must never become a fourth discovery filter stage.

**T-3. Candidate-creation thresholds (re-evaluation coupling).** The DP-3=B thresholds: a confidence change beyond a governed threshold creates a Re-Evaluation Candidate. Creation is automatic at the candidate level only; execution remains governance-required (DP-G).

**T-4. Escalation thresholds.** Confidence below a governed floor escalates a candidate for review (D13 §10 permits "escalate"). Escalation routes a candidate to review; it never changes state by itself.

**T-5. Behaviour-category parameter thresholds.** The internal threshold sets of the DP-7=B categories (Conservative/Balanced/Exploratory/Evidence Weighted/Governance Weighted). These are configuration of T-1..T-4 positions, not a sixth behaviour.

## 4. Prohibitions (binding, restated from D13)

- No threshold acts as a discovery admission stage (DP-2=A).
- No threshold modifies a confidence value, a Fact Status, a maturity state, a trust posture or a visibility classification (D13 §10; ADR-0121 D3; D13 pack D13-D1 §D1.3).
- No threshold directly triggers re-evaluation execution (DP-3=B; DP-G).
- No threshold decides candidate promotion — promotion decisions belong to owning-system governance (candidate discipline; IA-05/ADR-0123 D-2).

## 5. IA-08-O3 disposition input

IA-08-O3 (confidence thresholds as maturity-transition gates) remains an open Authority question. RECOMMENDED posture for the D13-consistent reading: confidence thresholds may **nominate** maturity-transition candidates; maturity evidence remains mandatory and decisive (DP-4=B: confidence may participate as one maturity factor; it may not become, replace or directly determine maturity). If the Authority adopts this, IA-08-O3 closes as "thresholds nominate, evidence decides."

## 6. SILENT areas (recorded, not invented)

- No corpus text defines numeric positions for T-2/T-3/T-4 thresholds (SILENT). The only numeric examples anywhere are the lens examples 0.50/0.75/0.95 (perspective-model F:4.2 L128), which are illustrative, not ratified defaults.
- No corpus text defines per-class threshold ownership beyond lenses (SILENT). RECOMMENDED: thresholds are policy artefacts owned by the behaviour category, registered and reviewable like policies, never embedded in code.

*End of WS-B-1-D3.*
