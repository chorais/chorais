# EG-13-G — Residual Risk Register

Act: SD-13-2-2 ECOS-F:13 Certification Assembly (recommendation-only)
Status: REVIEW-READY — RECOMMENDATION ONLY · INEFFECTIVE UNTIL AUTHORITY DISPOSITION
Date: 2026-12-02
COND-2 requirement: this register gives the Authority complete visibility of residual risks so the certification decision can be made on an informed basis.

## 1. Residual Risks

| # | Risk | Likelihood | Impact | Non-blocking justification | Monitoring guidance |
|---|---|---|---|---|---|
| RR-A | Architecture drift: future implementation diverges from ADR-0145..0150 (F13-R-1) | Low | High | Realised estate currently shows zero divergence; convergence ADRs govern per standing constraint | Re-run absencecheck + behavioural gate on every implementation change; route any divergence to Authority, never absorb it |
| RR-B | Hidden re-determination: implementation quietly reopens architectural questions (F13-R-2) | Low | High | Posture notes (a)–(d) were routed, not fixed — discipline demonstrated under pressure | Any future "improvement" touching doctrine-shaped posture requires explicit Authority act |
| RR-C | Deferred-concern leakage: D-3 candidates become implementation scope without authority (F13-R-3) | Low | Medium | D-3 preserved and unactivated; OC-5 tracks the estate | Every D-3 activation requires separate Authority act; audit against deferred-concern registry at CP-F |
| RR-D | Certification-continuation obligations (HR-2, HR-6, HR-7, HR-8) incomplete at CP-F entry | Certain (open) | Medium | Evidentiary/assembly obligations; zero conformance defects; explicit routing (OC-2) | Discharge via Authority-authorised certification-continuation activity before or during CP-F preparation |
| RR-E | Pre-F:13 gate-log evidentiary gap (GAP-9) | Low | Low | Gates re-runnable; fresh F:11-grade logs exist (2026-12-02); historical completeness only | CP-F evidence assembly may collect fresh logs for pre-F:13 tranches |
| RR-F | Doctrine retrieval ambiguity outside convergence corpus | Low | Medium | Convergence ADRs ratified as preferred doctrine layer (AD-CONV-2/AD-CONV-3); discovery-stable corpus | Discovery tooling must prefer ADR-0145..0150 for governing doctrine retrieval |
| RR-G | Honest posture notes misread as defects by future tooling/reviewers | Low | Low | Dispositions recorded with doctrine rationale (EG-13-D); review report + d2 §5 preserve context | EG-13-D artefact is the canonical citation for (a)–(d) |
| RR-H | Uncommitted governance propagation (disposition receipt, refresh-154, assembly estate) | Certain (open) | Low | Content is records/state propagation only; no accepted determination depends on it | Commit on next Authority grant; verify clean tree thereafter |

## 2. Risk Posture Summary

No Critical or Major residual risk exists. Every identified risk is either (i) an already-routed evidentiary obligation (RR-D, RR-E), (ii) a standing governance discipline already in force (RR-A, RR-B, RR-C, RR-F), (iii) a documentation-posture clarity item (RR-G), or (iv) a mechanical commit-pending state (RR-H). None undermines the demonstrated conformance of the realised estate.

## 3. Informed-Decision Support

The Authority, in deciding on the certification recommendation, has before it: complete gate results (EG-13-A..H), condition dispositions (EG-13-D), concern tracking (EG-13-B), evidence integrity (EG-13-C), conformance validity (EG-13-E), governance compliance (EG-13-F) and this risk register — with nothing material unrecorded.

## 4. Gate Disposition

**EG-13-G — Residual Risk Visibility: PASS.** Residual risks documented with likelihood/impact, non-blocking justification and monitoring guidance; COND-2 visibility obligation satisfied.

## 5. Authority-Axis Statement

- **Where authority does not live:** in this register. Risk classification is advisory.
- **Where authority does live:** in the Programme Authority, who owns the accept/monitor/route decision for every residual.
- **What authority is exercised:** read-only risk identification with routing guidance.
- **What authority is prohibited:** risk absorption (silent acceptance without record); reclassification of D-3; pause lifting as a "risk response".
