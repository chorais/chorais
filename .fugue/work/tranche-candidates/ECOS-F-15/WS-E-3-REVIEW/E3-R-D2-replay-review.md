# E3-R-D2 — Replay Review (Section D)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D2 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** Section D — Replay Model (WS-E-3-D4) · Review questions E3-RQ-3, E3-RQ-6 · §5 specific verification: governance intake replay
- **Ground truth:** `lattice/internal/stimulus/behaviour/candidate.go` (`ReplayCandidate` L554–600, derivation chain L317–368), `candidate_test.go` (RAT-E3-G5, D2, D3, F6, I3)

---

## 1. E3-RQ-3 — Are candidates replayable? **YES**

`ReplayCandidate` is a **pure re-derivation over recorded lineage** — it consults no runtime, no clock, no mutable state. It reproduces the candidate identity, trigger digest and intake identity from the recorded RL-1 identifiers alone, and returns an equivalent reconstruction: identical fields with independently owned slices (`Subjects`, `Metadata` cloned — RAT-E3-D2 "equivalent reconstruction").

The reproduction chain, each link executable:

| Step | Refusal if it fails | Rule | Test |
|---|---|---|---|
| Recorded lineage complete | lineage floor refusal | RL-1 | RAT-E3-F1, D3 |
| Family is F-4 Review | WS-E3-R1 / Family | RAT-E3-F6 family variant | G5, I3 |
| Trigger digest re-derives from lineage | WS-E3-R1 / TriggerDigest — "replay would fabricate the trigger" | RAT-E3-F6 |
| Candidate identity re-derives from family + trigger | WS-E3-R1 / CandidateID — "replay would fabricate the candidate" | RAT-E3-F6 |
| Status is GovernanceIntake | WS-E3-R1 / Status — "a state WS-E-3 cannot produce" (RC-3) | F6 |
| Intake identity re-derives from candidate identity | WS-E3-R1 / IntakeID — "replay would fabricate the intake" | RAT-E3-F6 |
| Intake disposition is Recorded | WS-E3-R1 / Intake Disposition | F6 |
| Intake admits its own candidate | WS-E3-R1 / Intake CandidateID | F6 |
| Attribution present | HR-5 — "replay reproduces recorded attribution, never fabricates lineage-free candidacy" | F2 |

`RAT-E3-G5 CandidateReplayReproducesOutcome`, `RAT-E3-D2 HistoricalCandidateReplay`, `RAT-E3-D3 MinimalLawfulLineage` and `RAT-E3-I3 CandidateReplay` all PASS. Replay is a proof obligation, not a display: every fabricated field is refused by name (RuleWSER3R1), never silently "fixed" (AC-E3-5).

## 2. §5 specific verification — governance intake replay

The governance intake is replay-safe **by construction**: `IntakeID = deriveIntakeID(CandidateID)` — a pure function of the candidate identity. Consequently:

- A replayed candidate re-derives its intake identity; an intake whose identity does not match the derivation is refused (WS-E3-R1 / IntakeID, L577–580).
- An intake fabricated with a foreign `CandidateID` is refused (WS-E3-R1 / Intake CandidateID, L585–588).
- An intake carrying any disposition other than `Recorded` is refused — replay can never manufacture a governance decision (WS-E3-R1 / Intake Disposition, L581–584).
- The ledger path independently refuses a recorded intake that does not derive (RC-3, L291–294) — double-enforced at persistence and at replay.

Evidence: `TestRATE3F6ReplayFabricatesCandidate` (intake-fabrication variants), `TestRATE3I2CandidateGovernanceIntake`, `TestRATE3I3CandidateReplay` — all PASS.

## 3. E3-RQ-6 — Does RL-2 remain satisfied? **YES**

WS-E-3 touches no retention or replay-floor dimension: F-4 remains RET-4 Authoritative with `GuaranteeAuthoritative`/`MechanismPersisted` under the unchanged WS-E-1 family estate (frozen — no WS-E-1 file modified; family suite 15/15 PASS unmodified). The WS-E-2 enforcement layer (construction/registration/verification floor checks, `family.CheckFloor`) is untouched and its 17-test suite passes unmodified — including `RAT-E2-G5 ReplayFloorEnforcement`. The candidate path adds a *stronger* replay artefact (RT-4 candidates re-derivable from lineage alone); it cannot undershoot any floor because it introduces no new retention class, no new replay class and no new outcome class (E1-RQ posture: dimensions are orthogonal, and this milestone moves none of them).

## 4. Determinism and evidence discipline

- Candidate evidence is deterministic under injected clocks: `WithCandidateClock` stamps `CreatedAt`/intake `At` only when unset; `TestWSER3CandidateEvidenceDeterministic` proves identical runs produce identical candidates and ledgers.
- Audit and verification re-run replay as a check (`candidateAuditFindings` invokes `ReplayCandidate` per candidate, L681–686) — a candidate that cannot replay today is a conformance defect in the current report, not a historical claim.

## 5. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D2-F1 | Replay reproduces timestamps verbatim rather than re-stamping them | **DISCLOSED ACCEPTABLE DIFFERENCE** | `ReplayCandidate` carries `CreatedAt`/`At` through unchanged; re-derivation covers identity and lineage fields, and time is not part of any digest. This matches the adopted doctrine (replay re-derives identity from lineage, not wall-clock) and the determinism evidence discipline. No replay defect. |

No CANDIDATE DEFECT, REPLAY DEFECT, AUDIT DEFECT or GOVERNANCE DEFECT identified in Section D.
