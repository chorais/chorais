# P-D4 — Proposed Lift / Narrow / Retain Determinations (SP-05)

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-STANDING-PAUSES-REVIEW-01
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Authority:** figurativelycthulhu · **Executor:** Zed (delegated sub-agent)
**Date:** 2026-12-15 · **Implementation authority:** NONE

> **Determination posture.** The Executor proposes **RETAIN for all thirteen pauses**. No lift is proposed; no narrowing is proposed. Consistent with the prior programme-open posture — all pauses RETAIN; lift only by explicit Authority act — and with commission §7: "ALL THIRTEEN PAUSES REMAIN IN FORCE PENDING SEPARATE AUTHORITY DETERMINATION. The Executor SHALL not infer release from the accepted WS3-D implementation." These are *proposed* determinations; final determination remains reserved to the Authority.

---

## Determinations

| # | Pause ID | Proposed determination | Basis (see P-D2 matrix row for full assessment) |
|---|---|---|---|
| 1 | ADR-RX-01 implementation pause | **RETAIN** | Release gate Unsatisfied — WS-5/WS-6 never commissioned; the preserved lift decision point never matured. Lift decision preserved for WS-5/WS-6 commissioning |
| 2 | Post-closure cluster execution/activation/unfencing authority ungranted | **RETAIN** | Release gate Unsatisfied — the separate recorded authority was never granted; P-S1/P-S2 expiry conferred nothing. Lift decision preserved for WS-5/WS-6 |
| 3 | XM8 freeze discipline | **RETAIN** | Partial — discipline honoured flawlessly throughout (five authority-owned re-freezes; interim ledger 18 rows attributed, zero unexplained), but the pause is a standing discipline: the consolidated re-freeze preparation (`AUTHORITY-CHORAIS-MVP-ER-01-WS3-XM8-CONSOLIDATED-REFREEZE-PREPARATION-01`) is commissioned-not-executed, and **executing that request does not lift this pause** |
| 4 | HITL-3 five-fixture reference-corpus sentinel | **RETAIN** | Satisfied-as-discipline — no sentinel break ever recorded, never patched around; the sentinel is a standing tripwire, not a gate that opens |
| 5 | O-R10 consensus-before-arbitration | **RETAIN** | Unsatisfied — no arbitration authority act ever recorded; ordering-gate satisfaction (2026-10-09) explicitly not an activation authority (preserved verbatim by the G-14 ratification) |
| 6 | Certified-surface authority requirement (AD-ECOS-D-5-CS-01 pattern) | **RETAIN** | Partial — the CS-B ratification (`AUTHORITY-CHORAIS-MVP-ER-01-WS1-CERTIFIED-SURFACE-RATIFICATION-01`) satisfied the gate for the one bounded surface it named; the instrument states "NO IMPLEMENTATION AUTHORISED. NO PAUSE LIFTED." — a bounded exercise, NOT a lift |
| 7 | Deterministic-path byte-identity expectation | **RETAIN** | Satisfied-as-discipline — byte-identity maintained across all implementations; the WS-4 double-execution regression was corrected to exactly-once; P4-10/P4-12 replay stability pass |
| 8 | Federated six-peer-root shape and frozen API surface | **RETAIN** | Satisfied-as-discipline — surface untouched by every tranche workstream |
| 9 | Protected-area rules (`docs/adr/`, `docs/design/`, `docs/architecture/`) | **RETAIN** | Satisfied-as-discipline — only authority-approved ADR writes have occurred (ADR-0162 promotion under the established lifecycle); the ADR-0151 erratum correctly held for approval |
| 10 | SD-1 PostgreSQL standing regression directive (ECOS-F:2:3 D-11) | **RETAIN** | Satisfied-as-discipline — a directive, obeyed not lifted; no store-semantics change ever triggered it |
| 11 | TA-01 D-7 sharding/relationships pause | **RETAIN** | Satisfied-as-discipline — no tranche workstream ever scoped a D-7 exclusion surface; conditionality never activated |
| 12 | ADR-0137 snapshot/preservation pause | **RETAIN** | Unsatisfied — ADR-0162 compatibility is **architecture only** (ACCEPTED / ARCHITECTURALLY RATIFIED — IMPLEMENTATION PENDING); "no recovery implementation performed or authorised"; Runtime Resilience tranche adopted but NOT opened. The pause remains intact |
| 13 | IA-01 optimistic-concurrency deferral | **RETAIN** | Unsatisfied — no optimistic-concurrency repository work or authorisation anywhere in the tranche record |

**Determination totals:** 13 RETAIN · 0 LIFT · 0 NARROW.

---

## Eligibility observations for FUTURE separate Authority acts (explicitly not recommendations)

These observations record where workstream evidence has satisfied *part* of a pause's original rationale. They are eligibility notes only; none changes the proposed determination, and each would require its own separate recorded Authority act to act upon.

1. **Pause #1 / #2 (cluster family):** the WS-4 accepted scheduling substrate (R4) is the proven coordination model the Authority identified as a WS-5 precondition, and WS3-D's accepted result-binding contract is a mandatory WS-5 consumer per the sequencing determination. The WS-5/WS-6 lift review points recorded in the D5 ledger and the WS-1 charter remain the correct future adjudication locus.
2. **Pause #6 (certified surface):** CS-B demonstrated a working narrow, per-surface authorisation pattern (AD-ECOS-D-5-CS-01 pattern) that a future Authority act could apply to further provider-path surfaces — bounded, one surface at a time, never as a general lift.
3. **Pause #12 (preservation):** ADR-0162 provides the ratified architecture, D-1..D-7 determinations, REC-P1..P8 safety principles and REC-01..REC-14 / REC-G1..G12 acceptance baseline that a future Runtime Resilience commission could consume — all currently "specified, not demonstrated".
4. **Pause #3 (XM8):** the commissioned consolidated re-freeze preparation, when executed, will close the interim drift ledger under the discipline — an administrative completion event under the pause, not a release event.

---

## SP-05 / SP-08 satisfaction

- **SP-05 (no unsupported release recommendation):** satisfied — the Executor makes no release recommendation of any kind. Every eligibility observation above is labelled as an observation for a future Authority act and none is a recommendation.
- **SP-08 (any proposed lift has a separate draft Authority act):** satisfied **vacuously** — no lift is proposed by this commission, so no draft lift act is required. Should the Authority subsequently choose to lift any pause, that lift must be effected by its own separate recorded Authority act; this commission produces none.

## SP-06 / SP-07 satisfaction

- **SP-06 (R-17-6 concern preservation respected):** satisfied — the R-17-6 sixteen-concern ruling (CF-LRV2-1..3, CF-WSG-1..5, CF-WSS-1..2, DP-1..6; "no item may silently disappear") is preserved by reference (tranche record L38, L56; full ledger at DECISION-PACKAGE §7 D7). This review neither transfers, reopens, reassigns nor silently closes any R-17-6 concern. **R-17-6 is distinct from register row R-17** ("Level-S participant work" in `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` L302) — the two identifiers are preserved separately throughout.
- **SP-07 (R-17-4 serial commissioning respected):** satisfied — nothing in these determinations proposes parallel commissioning; all successor work (WS-5, WS-6, Runtime Resilience, consolidated re-freeze execution) remains subject to the R-17-4 serial-commissioning model.
