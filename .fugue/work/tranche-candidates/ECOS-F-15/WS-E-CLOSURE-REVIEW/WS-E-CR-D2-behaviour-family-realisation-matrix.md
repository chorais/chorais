# WS-E-CR-D2 — Behaviour Family Realisation Matrix

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-CLOSURE-REVIEW-01 (COMMISSIONED) §2 ER-1/ER-2/ER-8, §5 closure criteria, §6 required capability assessment context, §8 remaining behaviour inventory -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 Behaviour Realisation · **Review:** WS-E Closure Review — Evolution Layer Closure
- **Status:** CANDIDATE — closure evidence attached, awaiting Authority disposition
- **Inputs of record:** WS-E-1..WS-E-8 all COMPLETE · ACCEPTED; `lattice/internal/stimulus/family/family.go` `adoptedFamilies` (F-1..F-8 doctrine of record); `lattice/internal/stimulus/behaviour/` realisation surfaces; fresh validation 2026-12-07 (43/43 packages ok, gofmt clean, behaviour battery 212 PASS / 0 FAIL / 0 SKIP)

---

## 1. The family realisation matrix of record

Every adopted family of the doctrine of record is mapped to the WS-E milestones that realised behaviour over it. A family with no candidacy route is not a gap: its doctrine *prohibits* Candidate outcomes, and the prohibition is itself enforced behaviour (WS-E-2 conformance + the closed candidate lifecycles).

| Family | Name | Doctrine of record (permitted / prohibited outcomes; retention; replay guarantee) | Realised behaviour mapping | Realisation status |
|---|---|---|---|---|
| F-1 | Usage | Permitted [Observational] only; prohibits Operational, Candidate, Governed; RET-Aggregated; GuaranteeSummary; signal types KnowledgeAccessed, Utilised | Contracts (WS-E-1-D1..D6); enforcement over conformance, retention and replay declarations (WS-E-2). No candidacy route — F-1 prohibits Candidate outcomes, and the prohibition is enforced structurally | Realised (bounded to doctrine) |
| F-2 | Interpretation | Permitted [Observational, Candidate]; prohibits Operational, Governed; RET-Aggregated; GuaranteeHistorical (lossless FA-UNDERSTANDING-EVENT projection); signal types UnderstandingStarted/Completed/Failed, DissonanceDetected, DerivedAssertionProduced | Contracts (WS-E-1); enforcement (WS-E-2); nomination carriage for candidacy (WS-E-3/4/5/8 — the accepted posture riding F-2/F-4 per the WS-E-8 VR-1 determination); replay observations under WS-E-7 | Realised |
| F-3 | Lifecycle | Permitted/Required [Governed, Candidate, Operational]; prohibits Observational; SCR-9-2 exactly-one resolution; RET-Authoritative (typed failures RET-3); GuaranteeAuthoritative; SIF-9-1..6-typed, no code labels (disclosed) | Contracts (WS-E-1); enforcement (WS-E-2); Governed-outcome consumption via the WS-E-6 decision execution chain (external governance decision → execution); lifecycle records consumed by WS-E-7 replay | Realised |
| F-4 | Review | Permitted [Candidate, Observational], **Required [Candidate]**; prohibits Operational, Governed; ADR-0136 D1 — every review signal resolves to Candidacy or recorded de-duplication; RET-Authoritative (observational RT-2); GuaranteeAuthoritative; signal types MaturityEvidenceObserved, EvidenceContradicted, ConfidenceShifted, RelationshipEstablished/Changed/Decayed, KnowledgeStaleObserved | Contracts (WS-E-1); enforcement (WS-E-2); the primary candidacy route: Review Candidates (WS-E-3), Re-Evaluation (WS-E-4), Maturity (WS-E-5), Discovery nomination carriage (WS-E-8) | Realised |
| F-5 | Runtime | Permitted [Observational, Operational]; prohibits Candidate, Governed; RET-Historical (observational RT-1); GuaranteeHistorical; signal types HandlerDelivered, HandlerFailed, DispatchUnrouted; dispatch ledger + dead-letter | Contracts (WS-E-1); enforcement, dispatch ledger, dead-letter handling and bounded escalation (WS-E-2-D4/D5; HR-8); replay dispatch observer-class behaviour (WS-E-7). CP-2 escalation & dead-letter evolution realised in its bounded posture; evolution *of* that posture is a future programme concern (WS-E-CR-D3) | Realised (bounded posture; remainder future concern) |
| F-6 | Governance | Permitted [Observational, Governed]; prohibits Operational, Candidate; DP-DA-C — promotion governed, never automatic; RET-Authoritative (telemetry RT-2); GuaranteeAuthoritative; signal types GovernanceActObserved, EngramPromotedObserved | Contracts (WS-E-1); enforcement (WS-E-2); governance remains external throughout: the runtime never creates governance (RC-4, DI-6, AC-E6-9/AC-E8-10 posture); decision intake consumes recorded decisions (WS-E-6-D3); promotion classification PP-A/B/C with PP-C default (WS-E6-D8) | Realised (runtime-side boundary realised; governance itself is outside the runtime by design) |
| F-7 | Discovery | Permitted [Observational] only; prohibits Operational, Candidate, Governed; DG-09 chain observation; ADR-0131 — no admissibility feedback; RET-Aggregated; GuaranteeSummary; telemetry formality deferred F12-FC2 (disclosed) | Contracts (WS-E-1); enforcement (WS-E-2); Discovery behaviour over DC-1..DC-6 with doctrine-derived determinations (WS-E-8-D1..D7); candidacy rides F-2/F-4 nomination carriage (VR-1 ACCEPTED); mandatory digest-bound explanation (WS-E8-X1) | Realised |
| F-8 | Replay | Permitted [Observational, Operational]; prohibits Candidate, Governed; source discipline Historical ≠ Replay observation (ADDENDUM-05 §10); order preservation RAT-B4-3-15; RET-Historical (replay requests RT-1); GuaranteeHistorical | Contracts (WS-E-1); enforcement (WS-E-2); Replay as first-class behaviour — request → dispatch → outcome RO-1..RO-5 → lifecycle → audit (WS-E-7-D1..D7); execution replay chain Candidate → Decision → Execution → Outcome (WS-E-6-D5); DC-6 Replay Discovery NotPermitted is doctrine-consistent (F-8 prohibits Candidate outcomes) | Realised |

## 2. Doctrine-consistency of the realisation

Three structural confirmations fall out of the matrix:

1. **No family realised behaviour outside its doctrine.** Every prohibited-outcome class remained prohibited through all eight milestones: F-1/F-7 never produced Candidate or Governed outcomes; F-4/F-8 never produced Governed outcomes; F-5 never produced Candidate or Governed outcomes; F-6 never produced Operational or Candidate outcomes. Where candidacy was required over Observation-only families (F-7), it rode the accepted F-2/F-4 nomination-carriage posture (VR-1, WS-E-8 disposition) — no registry self-amendment occurred.
2. **Every candidacy-producing family terminates at governance intake.** The closed candidate lifecycles (RC-3/RC-4, DI-6, PP-C default, RO-5 record-then-escalate) mean no realised path converts a candidate into knowledge or governance directly — the ER-8 property, evidenced per family above.
3. **Retention and replay guarantees were preserved family-wide.** RET-Aggregated (F-1/F-2/F-7), RET-Authoritative (F-3/F-4/F-6) and RET-Historical (F-5/F-8) enforcement, plus the GuaranteeSummary/GuaranteeHistorical/GuaranteeAuthoritative trio, are enforced conformance surfaces (WS-E-2-D5) and re-verified by the per-family audit and verification estates (notably the WS-E-7 ten-point audit and WS-E-8 discoveryFindings composition).

## 3. Closure criteria restatement

The matrix supports the act §5 criteria directly: Contracts (row set contracted, WS-E-1), Enforcement (row set enforced, WS-E-2), Review (F-4 required-Candidate route realised, WS-E-3/4/5/8), Re-Evaluation (WS-E-4), Maturity (WS-E-5), Decision Execution (WS-E-6), Replay (F-8 behaviour realised, WS-E-7), Discovery (F-7 behaviour realised, WS-E-8). All eight **Realised**; no family-level blocker remains. Family-level bounded postures and their remainders are dispositioned in WS-E-CR-D3 (CP-1..CP-4, remaining behaviour inventory).

*End of WS-E-CR-D2.*
