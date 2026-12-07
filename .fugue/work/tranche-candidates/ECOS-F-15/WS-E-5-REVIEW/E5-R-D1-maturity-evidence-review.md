# E5-R-D1 — Maturity Evidence Review

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-5-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §8, deliverable E5-R-D1; ADDENDUM-01 §2 checklist -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-5 Maturity Advancement Behaviour · **Review area:** Section A — Maturity Evidence Model (WS-E-5-D1)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/maturity.go` (trigger doctrine, evidence model, `maturityViolations`); `WS-E-5-D1` pack

---

## 1. ADDENDUM-01 §2 checklist — question by question

### MA-1 the sole commissioned trigger? — **YES**

`MaturityTrigger()` returns exactly one determination of record; `AuditMaturity`/`VerifyMaturity` carry `Triggers: []MaturityTriggerDetermination{MaturityTrigger()}` — the maturity estate has exactly one trigger (`maturity.go` L211–213, L433, L492). The determination is pinned field-for-field by `TestWSER5EvidenceModel` (PASS): `Trigger == TriggerMA1`, `Stimulus == "Maturity Evidence Observed"`, `SignalType == TypeMaturityEvidenceObserved`, `FamilyID == F-4`, `Status == TriggerPermitted`.

### RE-1..RE-6 excluded? — **YES**

Excluded bidirectionally and structurally:

- A maturity nomination is type-bound to the MA-1 signal type: `maturityViolations` refuses any nomination delivered over a non-maturity type (`WS-E5-M1` type-match limb, `maturity.go` L257–263) — `TestWSER5GuardMaturityTypeExclusivity` (PASS) refuses a maturity nomination over `TypeEvidenceContradicted` even though the contract binds both types.
- Conversely, a re-evaluation nomination over `TypeMaturityEvidenceObserved` remains refused under `WS-E4-T1` — `TestRATE4GuardProposedNotCommissionedRefused` (PASS, unmodified WS-E-4 battery): RE-2 over the maturity signal type produces a loud refusal and zero candidacy.
- At most one commissioned nomination may be carried per proposal (`WS-E5-M1` posture limb) — `TestWSER5GuardSingleNominationPerProposal` (PASS): both-nominations proposals are refused.

### Proposed triggers clearly non-authoritative? — **YES**

The commission §6 permits the implementation to propose additional maturity stimuli but forbids self-authorisation. The implementation **proposed none** — the trigger catalogue of record is exactly `MA-1`, with no proposed-but-uncommissioned maturity stimuli existing anywhere in the estate (source inspection: `maturity.go` declares one trigger constant and one determination). The mechanism that would enforce non-authorisation is in force regardless: the trigger determination is computed from `family.AdoptedRegistry()` at package level (`maturity.go` L40–44, L178–186) and never from a runtime's registry — see VR-4 below.

### No evidence source self-authorising? — **YES**

`maturityViolations` refuses an evidence item whose `Source` equals the producing handler's delivery identity (`WS-E5-M2`, `maturity.go` L294–300). Enforced at all three consumers of the shared determination:

- production — `TestWSER5GuardNoSelfAuthorisingSource` (PASS): source `TypeMaturityEvidenceObserved+"#1"` refused;
- replay — `TestRATE5F5ReplayFabricatesMaturity` self-sourced sub-case (PASS): a fabricated self-citing item is refused at replay;
- audit — the same determination renders the violation as a `KindConformanceDefect` finding (WS-E5-A1 posture).

### ME-1..ME-5 closed? — **YES**

The catalogue is returned verbatim by `MaturityEvidenceKinds()` in commissioned order (`maturity.go` L217–225) and the vocabulary is closed: unknown kinds refused (`WS-E5-M2`) — `TestWSER5GuardUnknownEvidenceKindRefused` (PASS: `ME-9` refused). Evidence: WS-E-5-D1 §2; rule `WS-E5-M2`; `TestWSER5EvidenceModel` additionally pins the catalogue contents and order.

### Evidence polarity recorded, not resolved? — **YES (VR-2)**

`MaturityEvidence.Disconfirming` records handler-observed polarity carried verbatim through production, persistence and replay; nothing in the runtime reads polarity to decide anything — it is only counted for the disclosure finding (`maturity.go` L365–372) and never altered. Both polarities are lawful evidence; a conflicting collection produces a **declared disclosure**, never a resolution (VR-3): `TestRATE5D2ConflictingIndicators` (PASS) — *conflicting maturity indicators (N confirming, M disconfirming) recorded verbatim and unresolved — conflict resolution belongs to governance, never the runtime* (WS-E5-A1 posture; WS-E-5-D1 §4). Evidence: WS-E-5-D1 §3–4; `TestRATE5G3ReplayReproducesCandidate` (PASS — polarity replayed verbatim).

### Candidate identity independent from evidence content? — **YES (VR-5)**

Structurally: `CandidateID = deriveCandidateID(FamilyReview, deriveTriggerDigest(...))` — the derivation inputs are family and trigger digest over signal identity and subjects; the nomination and its evidence are **not inputs** (source inspection, `candidate.go` identity derivation; RC-1 posture, WS-E-5-D2 §4). Behaviourally: `TestRATE5F5ReplayFabricatesMaturity` lawful-expansion sub-case (PASS) — a recorded nomination with modified evidence replays under the unchanged identity; `TestRATE5D4AlreadyUnderReview` (PASS) — de-duplication and suppression (HR-6) are unaffected by evidence content.

## 2. Specific review requirements verified in this section

- **VR-1 (evidence never self-authorising)** — three-layer spine: package-level trigger doctrine (no runtime self-authorisation), external-source rule (`WS-E5-M2`), might-only posture (`WS-E5-M1`). Evidence: WS-E-5-D1 §6; `TestWSER5GuardNoSelfAuthorisingSource`; `TestWSER5DriftRoutingReauthorisationRefused`.
- **VR-2 (polarity recorded, not resolved)** — §1 above.
- **VR-4 (MA-1 not self-authorisable through runtime configuration)** — the determination of record is package-level from `family.AdoptedRegistry()`; a runtime registry cannot re-route the trigger's type without refusal: `TestWSER5DriftRoutingReauthorisationRefused` (PASS — drift registry + re-homed contract; dispatch refused under `WS-E5-M1` routing limb and the drift recorded as a `KindArchitectureDefect` by `maturityDriftFindings`) and `TestWSER5DriftPermissionUndershootRefused` (PASS — permission undershoot refused at registration and recorded). Additionally the WS-E-2 registration conformance layer independently refuses any contract consuming a signal type owned by a family it does not serve — drift cannot even reach production.

## 3. Findings

| # | Finding | Class |
|---|---|---|
| D1-F1 | ADDENDUM-01 §3–§6 section labels reuse WS-E-4 deliverable titles (D3 "Eligibility Determination Rules", D4 "Replay Model", D5 "Audit Report", D6 "Verification Report") while the WS-E-5 commission §7 titles its packs D3 Replay Model, D4 Audit Report, D5 Verification Report, D6 Readiness Report; all six content areas exist in the estate — eligibility rules are realised within D1 §5 (evidence floor) and D2, and are reviewed under this review's D1/D2/D3 packs | DISCLOSED ACCEPTABLE DIFFERENCE |

No MATURITY DEFECT, CONFORMANCE DEFECT or DOCUMENTATION DEFECT identified in Section A. Every checklist item is evidenced by the named tests, all PASS.

*End of E5-R-D1.*
