# WS-E-8-D6 — Discovery Verification Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-8-COMMISSION-01 (COMMISSIONED) §9 acceptance criteria AC-E8-1..15; §10 golden; §11 dark; §12 failure; §13 integration; §15 automatic failure conditions; §16 acceptance gate -->
<!-- Architectural basis: WS-E-5 verification/readiness precedent (accepted by disposition); five-gate posture of the WS-E estate -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-8 Discovery Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority review and disposition
- **Realisation:** `lattice/internal/stimulus/behaviour/discovery.go` (`VerifyDiscovery`, `ReadinessDiscovery`, `DiscoveryVerification`, `DiscoveryReadiness`, `DiscoveryGate`)
- **Architectural basis:** commission §16 — every discovery remains replayable, attributable, auditable, explainable, governance-bound

---

## 1. The verification of record

`VerifyDiscovery(rt)` composes deterministically: the candidate-estate audit findings (including `discoveryFindings`), the doctrine-drift findings, and three scope disclosures:

1. **Nomination Carriage** (`WS-E-1`) — the adopted F-7 Discovery Family prohibits Candidate outcomes (doctrine of record); discovery candidacy rides the candidacy-permitting families via nomination carriage — the WS-E-4/WS-E-5 precedent, both accepted by disposition; the registry amendment remains the Authority's act alone.
2. **DC-5 / DC-6 Determinations** (`WS-E8-P1`) — the categories of record determined NotPermitted, observed and recorded, never self-candidated.
3. **Category Closure** (`WS-E8-T1`) — the category vocabulary is closed over DC-1..DC-6 (commission §5); the implementation proposes no additional categories and self-authorises none.

Identical runtimes produce identical reports.

## 2. Acceptance-gate readiness (commission §16, executable form)

`ReadinessDiscovery(rt)` derives the five gates from the verification findings; a gate is NOT-READY only when a blocking defect finding bears on its rules of record. Gate D includes `WS-E8-R1` so replay-identity forgery is a readiness blocker, mirroring the maturity gate-D design.

| Gate | Name | Rules of record |
| --- | --- | --- |
| A | Discovery Evidence | `WS-E8-E1` (+ explanation floor) |
| B | Discovery Candidate Production | `WS-E8-T1`, `WS-E8-P1` |
| C | Governance Intake | `RC-3` |
| D | Replay | `WS-E3-R1`, `RL-1`, `WS-E8-T1`, `WS-E8-R1`, `WS-E8-E1` |
| E | Governance Separation | `RC-3`, `RC-4`, `WS-E8-T1`, `WS-E8-P1` |

## 3. Acceptance-criteria traceability (AC-E8-1..15)

Every criterion maps to its executable test and implementation surface. Full battery result: **35/35 PASS** (26 RAT + 9 guards), zero failures, zero skips.

| Criterion | Evidence (test → surface) | Result |
| --- | --- | --- |
| AC-E8-1 Discovery classification operational | `TestWSER8DiscoveryModel` → `discoveryDeterminations`, `DiscoveryCatalogue` | SATISFIED |
| AC-E8-2 Discovery candidate generation operational | `TestRATE8G1`–`G4`, `TestWSER8GuardSingleNominationPerProposal` → `produceCandidates`, `validateDiscoveryNomination` | SATISFIED |
| AC-E8-3 Discovery lineage complete | `TestRATE8G1` (RL-1 witness), `TestRATE8F2`, `TestRATE8I1` (dispatch trace) → `ReviewCandidate` RL-1 fields | SATISFIED |
| AC-E8-4 Discovery attribution complete | `TestRATE8I1` (SignalID/Handler match), `TestRATE8F5` (governance metadata refused RC-4) → HR-5 carriage | SATISFIED |
| AC-E8-5 Discovery replay complete | `TestRATE8G5`, `TestRATE8D3`, `TestRATE8I3`, `TestWSER8GuardDigestStamping` → `ReplayCandidate` | SATISFIED |
| AC-E8-6 Discovery audit complete | `TestRATE8G6`, `TestRATE8I4`, `TestRATE8D1`, `TestRATE8D2` → `AuditDiscovery`, `discoveryFindings` | SATISFIED |
| AC-E8-7 Discovery explanation operational | `TestRATE8G7`, `TestRATE8I5`, `TestWSER8GuardExplanationRequired` → `WS-E8-X1` floor | SATISFIED |
| AC-E8-8 Discovery categories complete | `TestWSER8DiscoveryModel`, `TestRATE8I7` (DC-6 NotPermitted) → `discoveryCategorySpecs` | SATISFIED |
| AC-E8-9 No knowledge creation exists | `TestRATE8F3` (self-promotion RC-4), `TestRATE8F4` (assertion RC-4 / ledger RC-3), `TestRATE8I6` (Promoted/Adopted refused) → closed `CandidateStatus` set, Review-only kind allow-list | SATISFIED |
| AC-E8-10 No governance bypass exists | `TestRATE8F5` (governance metadata RC-4), `TestWSER8GuardUnknownCategoryRefused`, `TestWSER8DriftRoutingReauthorisationRefused` → production/refusal gates | SATISFIED |
| AC-E8-11 RL-1 preserved | `TestRATE8F2` (ledger refuses lineage-free record), `TestRATE8G1` | SATISFIED |
| AC-E8-12 RL-2 preserved | `TestRATE8I1` (RET-4 Authoritative for F-4 candidacy), suppression records at RET-3 Historical (`TestRATE8D5`); no retention dimension weakened (177 pre-existing behaviour tests still PASS) | SATISFIED |
| AC-E8-13 Discovery candidates governance-bound | `TestRATE8I2` (intake `Recorded`), `TestRATE8I6`, `TestWSER8DriftPermissionUndershootRefused` → RC-3 intake model | SATISFIED |
| AC-E8-14 Replay reconstructs rationale | `TestRATE8G7`, `TestRATE8I5`, `TestRATE8F6` (stripped explanation refused) → digest-bound explanation | SATISFIED |
| AC-E8-15 Discovery subordinate to governance | `TestRATE8I6`/`I7`, `TestWSER8DriftRoutingReauthorisationRefused`, `TestWSER8ReadinessGates` (Gate E READY) → RC-3/RC-4, doctrine-derived determinations | SATISFIED |

## 4. Automatic failure posture (commission §15)

Each commissioned automatic failure condition is structurally excluded, evidenced:

- **Knowledge created / assertions created** — the proposal kind allow-list admits `Review` only (RC-4; `TestRATE8F3`, `TestRATE8F4`); the candidate ledger refuses every state beyond GovernanceIntake/Recorded (RC-3; `TestRATE8F5`, `TestRATE8I6`).
- **Governance decisions created** — the intake records the handoff with disposition `Recorded` and no decision (`TestRATE8G8`, `TestRATE8I2`).
- **Lineage lost / evidence lost** — RL-1 enforced at dispatch, at production and at the ledger (`TestRATE8F2`); evidence floors enforced at production and replay (`TestRATE8F1`, `TestRATE8F6`).
- **Discovery without rationale** — `WS-E8-X1` floor at production and replay (`TestWSER8GuardExplanationRequired`, `TestRATE8F6`).
- **Replay fabrication** — full battery of digest/lineage/evidence/category refusals (`TestRATE8F6`, `TestWSER8GuardDigestStamping`).

## 5. Capability-map treatment (WS-E-5-D6 inputs)

The WS-E-5 capability-map observations were consumed without scope inflation: CP-1 (Retention & Replay Conformance Surveillance) and CP-2 (Escalation & Dead-Letter) remain served by the existing F-5/F-8 estate and are **not** re-implemented here; CP-3/CP-4 (Family & Contract / Suppression lifecycles) remain future workstream scope. Discovery adds only its commissioned observation surface. This treatment is recorded for the Authority's review determination.

*End of WS-E-8-D6.*
