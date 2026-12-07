# WS-E-3-D3 — Candidate Governance Intake Rules

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01 (COMMISSIONED) §5, deliverable D3; production rule RC-3 §6 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-3 Review Candidate Generation
- **Status:** CANDIDATE — intake evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` — `GovernanceIntake`, `deriveIntakeID`, `MemoryCandidateLedger.RecordCandidate` intake floors
- **Boundary of record:** **Governance remains outside the runtime** (commission Gate E): intake records a handoff, never a decision

---

## 1. The intake model

Every recorded `ReviewCandidate` carries an embedded `GovernanceIntake`, produced **structurally at candidate production** — the intake exists the moment candidacy is recorded, and records exactly one fact:

> *this candidate has entered governance intake* — disposition `Recorded`.

The intake carries **no decision, no approver, no outcome, no disposition beyond `Recorded`** (RC-3: candidacy is Governance-Eligible, never Governance-Approved). Governance decision-making remains an external authority act; the runtime contains no code path that could record one.

| Field | Rule |
|---|---|
| `IntakeID` | **derived** — digest over the candidate identity (`deriveIntakeID`); an intake is a derived handoff fact, never an asserted one |
| `CandidateID` | always equal to the carrying candidate's identity — an intake may admit only its own candidate |
| `Disposition` | the closed value `Recorded`; nothing else is recordable or replayable |
| `At` | clock-stamped by the candidate ledger when unset (deterministic under the evidence clock) |

## 2. Governance boundary (RC-3) — enforced structurally

1. **Status closure** — the candidate status set is exactly {`Candidate`, `GovernanceIntake`}. No approved, promoted, adopted or asserted constant exists anywhere in the package; the ledger refuses any other status with typed ET-1 rule `RC-3`.
2. **Intake closure** — disposition must be `Recorded`; intake identity must derive from the candidate identity; intake-candidate references must be self-consistent. Each violation is a typed ET-1 rule `RC-3` at the ledger and an `ARCHITECTURE_DEFECT` finding (rule `RC-3`) at audit/verification (D5/D6 packs).
3. **Replay closure** — `ReplayCandidate` re-derives the intake and refuses any recorded intake that does not reproduce (rule `WS-E3-R1`): replay cannot fabricate a governance state.
4. **Automatic failure conditions (commission §13)** — "candidate becomes Governance Outcome" and "governance metadata accepted" are both structurally impossible: the first because no such state exists (D6 §6), the second because governance-reserved metadata keys are refused at eligibility (D2 pack, RAT-E3-F5).

Evidence: `TestRATE3G4` (intake produced, identity-derived, disposition `Recorded`, clock-stamped); `TestRATE3I2` (intake at candidacy + ledger refusal of a status-`"Approved"` record with ET-1 `RC-3`); `TestRATE3F6` (replay refuses a fabricated governance-outcome state).

## 3. Intake vs governance decision

| | Intake (WS-E-3) | Governance decision (external) |
|---|---|---|
| Actor | the runtime, structurally | the ECOS Authority / governance estate |
| Effect | records eligibility-for-review | approves/promotes/adopts/asserts |
| Persisted as | embedded `GovernanceIntake` on the candidate | external governance records (unchanged estates) |
| Replayable | yes — re-derived, never re-executed | n/a — replay re-observes acts (F-6 semantics, unchanged) |

The intake is Gate C's answer: **governance can receive the candidate** — the handoff is durable, identity-consistent and replayable — while governance has remained outside the runtime (Gate E).

## 4. Test evidence (D3-relevant)

RAT-E3-G4, RAT-E3-I2, RAT-E3-I3 (replay preserves disposition `Recorded`), RAT-E3-F6 — all PASS; `AuditCandidates` reports no `RC-3` finding over the production estate.

*End of WS-E-3-D3.*
