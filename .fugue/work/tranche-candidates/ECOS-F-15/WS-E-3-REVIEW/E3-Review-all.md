# E3-R-D1 — Candidate Production Review (Sections A · B · C)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D1 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** Section A — Review Candidate Production (WS-E-3-D1) · Section B — Candidate Eligibility (WS-E-3-D2) · Section C — Governance Intake Rules (WS-E-3-D3) · Review questions E3-RQ-1, E3-RQ-2, E3-RQ-7
- **Ground truth:** `lattice/internal/stimulus/behaviour/candidate.go` (production, eligibility, intake, ledger), `runtime.go` (Dispatch hook L253–260, `handlerForDelivery`, `WithCandidateLedger`), `ledger.go` (`DispositionCandidateSuppressed`, `DispatchRecord.Detail`), `candidate_test.go` (25 tests)
- **Fresh validation 2026-12-07:** gofmt/vet clean; `go test -count=1 ./internal/stimulus/...` — stimulus, behaviour, family all `ok`; WS-E-3 suite 25/25 PASS (`-run 'RATE3|WSER3' -v`); full `go build ./... && go test -count=1 ./...` — 42 packages ok, zero failures.

---

## 1. E3-RQ-1 — Can lawful Review signals produce lawful Candidates? **YES**

Production is a single runtime-owned path (`Runtime.produceCandidates`, `candidate.go` L448–540), consulted from `Dispatch` (L253–260) for delivered candidate-class records only — after the dispatch-ledger record, before escalation collection. Refusals fail the dispatch loudly as typed ET-1; a silent candidate path does not exist (AC-E3-10). The gating sequence, each step executable:

| Gate | Rule | Mechanism | Executable evidence |
|---|---|---|---|
| Contract declares Candidate class | RC-1, HR-8 | `contract.OutcomeClass != family.OutcomeCandidate` → not consulted | `TestWSER3CandidateEmitterNotConsultedForObservers` |
| Handler carries the emitter capability | WS-E-3-D1 | `handler.(CandidateEmitter)` type assertion | absent capability → lawful no-op |
| Lawful abstention | WS-E-3-D1 | nil proposal → delivered dispatch record remains the outcome of record | `TestWSER3CandidateAbstentionLawful` |
| Signal routes to F-4 Review | WS-E3-E1 (scope) | `FamilyForType` — non-F-4 routes refused by typed ET-1, never dropped | `TestWSER3CandidateScopeF4Only` (`TypeDissonanceDetected` → F-2 → loud refusal) |
| Proposal eligibility | RC-4, HR-5 | `validateProposal` | RAT-E3-F2, F3, F4, F5 PASS |
| RL-1 lineage floor | RL-1 | `validateLineage` defense-in-depth before identity derivation | RAT-E3-F1, G2 PASS |

`TypeEvidenceContradicted` / `TypeConfidenceShifted` route to F-4; the golden path `RAT-E3-G1` and integration path `RAT-E3-I1` produce a valid candidate from a lawful stimulus → signal → handler chain. Every resolution is one of exactly three recorded outcomes — candidate at governance intake (RT-4), recorded `CandidateSuppressed` collapse (F-5 Operational, RET-3), or loud typed refusal — never a silent fourth (AC-E3-10; `TestWSER3CandidateEvidenceDeterministic`).

## 2. E3-RQ-2 — Are candidates attributable? **YES**

Attribution is enforced at all four lifecycle points, with no anonymous candidacy anywhere:

1. **Proposal** — `validateProposal` refuses an empty/blank `Attribution` (HR-5; RAT-E3-F2).
2. **Candidate** — `ReviewCandidate.Attribution` carries the proposal's attribution verbatim (L530).
3. **Ledger** — the durable record preserves attribution through `RecordCandidate`.
4. **Replay** — `ReplayCandidate` refuses an attribution-free candidate ("replay reproduces recorded attribution, never fabricates lineage-free candidacy", HR-5, L589–592).

Attribution is preserved end-to-end: `RAT-E3-G3 CandidateAttributionPreserved` PASS. Handler-supplied fields are confined to kind/attribution/rationale/metadata — lineage, trigger digest and identity are runtime-derived from the delivered envelope (L122–125), so a handler can neither fabricate lineage nor influence identity (RC-1).

## 3. Section B — eligibility rules of record (WS-E-3-D2)

`validateProposal` (L412–428) enforces exactly three eligibility rules, all as typed ET-1 refusals:

| Rule | Refusal | Test |
|---|---|---|
| RC-4 kind allow-list — only `CandidateKindReview` proposed | `"RC-4"` / Kind | `TestRATE3F3ReviewCandidateSelfPromotes`, `TestRATE3F4ReviewCandidateBecomesAssertion` |
| HR-5 attribution required | `"HR-5"` / Attribution | `TestRATE3F2CandidateWithoutAttribution` |
| RC-4 governance-metadata exclusion — the seven reserved keys (`approved`, `promoted`, `adopted`, `asserted`, `governance-decision`, `governance-disposition`, `governance-outcome`) refused | `"RC-4"` / Metadata | `TestRATE3F5GovernanceMetadataInjected` |

The reserved-key set is a closed map (`reservedGovernanceMetadata`, L396–404) — commission §13's "governance metadata accepted" automatic failure condition is executable: an injected key fails the dispatch loudly.

## 4. Section C — governance intake rules of record (WS-E-3-D3)

`GovernanceIntake` is a structural, derived handoff fact — not a governance act:

- **Identity-derived** — `deriveIntakeID(candidateID)` (L364–368); the ledger refuses an intake whose identity does not derive from the candidate's ("intake is a derived handoff fact, never an asserted one", RC-3, L291–294). Replay re-derives it — an intake can never be fabricated (RAT-E3-F6).
- **Disposition closed** — only `IntakeDispositionRecorded` ("Recorded"); the ledger refuses any other disposition (L283–286). The intake carries no decision, no approver and no outcome (RC-3).
- **Self-consistent** — the intake may admit only its own candidate (`GovernanceIntake.CandidateID != candidate.CandidateID` refused, L287–290).
- **Deterministic** — unset timestamps are stamped by the candidate ledger's injected clock (`WithCandidateClock`), keeping intake evidence deterministic under the evidence-clock discipline (AC-E3-10).

`RAT-E3-G4 CandidateGovernanceIntakeProduced` and `RAT-E3-I2 CandidateGovernanceIntake` PASS; the Gate C question (can Governance receive the candidate?) is answered by the recorded intake itself, which is all WS-E-3 produces — the governance decision remains entirely outside the runtime (E3-RQ-7).

## 5. Identity derivation (WS-E-3-D4 basis, verified here for production)

The derivation chain is fully runtime-owned and canonical: `canonicalSubjects` sorts by class then identifier (subject order can never influence a digest, L322–335) → `deriveTriggerDigest` (sha256 over signal type, event, canonical subjects) → `deriveCandidateID("F-4", trigger)` → `deriveIntakeID(candidateID)`. Identity is therefore deterministic, de-duplicating (one candidate per trigger, HR-6/AC-E3-9) and replay-reproducible from recorded lineage alone. `TestWSER3CandidateEvidenceDeterministic` proves identical runs produce identical candidates, intakes and ledgers.

## 6. De-duplication behaviour (§5 specific verification — executable evidence)

Duplicate triggers collapse onto the candidate of record with a **recorded** F-5 Operational `CandidateSuppressed` dispatch-ledger record (RET-3) — never a silent drop (AC-E3-9, AC-E3-10):

- **Same SignalID** → Detail `"duplicate stimulus: candidate <id> … collapsed without re-production (HR-6, AC-E3-9)"` — `TestRATE3D1DuplicateStimulus` PASS.
- **Different SignalID, same trigger** → Detail `"already under review: candidate <id> (intake <id>) …"` — `TestRATE3D4CandidateAlreadyUnderReview` PASS.
- The suppression record carries full RL-1 identifiers (signal, event, source, subjects) — the collapse itself is lineage-bearing.
- The candidacy of record is always the original; no re-production occurs (HR-6).
- Audit check 4 independently flags any duplicate candidate identity in the candidate ledger (AC-E3-9; D3 pack).

## 7. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D1-F1 | Candidate production is F-4 Review-scoped | **DISCLOSED ACCEPTABLE DIFFERENCE** | Commission §4 limitation, faithfully implemented: non-F-4 routes refuse loudly (WS-E3-E1); candidacy for other families is a future WS-E concern. Carried as the scope disclosure in `VerifyCandidates`. No defect. |
| D1-F2 | Foreign-handler fallback carried from WS-E-2 | **DISCLOSED ACCEPTABLE DIFFERENCE** | A delivery with no contract of record resolves no lawful production path (`contractForHandlerName` miss → return nil, L451–455) — the conservative WS-E-2 F-1 posture, unchanged. No candidate can arise outside a registered candidate-class contract. No defect. |
| D1-F3 | De-duplication scan is O(n) over candidate-ledger entries per proposal | **DISCLOSED ACCEPTABLE DIFFERENCE** | Under the serial deterministic posture and in-memory provider this is correct and bit-exact; scaling is a future provider concern behind the same `CandidateLedger` interface (RETENTION-DISPOSITION-01 §8). No conformance, replay, retention or candidate defect. |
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
# E3-R-D3 — Audit Review (Section E)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D3 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** Section E — Audit Report (WS-E-3-D5) · Review question E3-RQ-4 · §5 specific verification: audit reconstruction
- **Ground truth:** `lattice/internal/stimulus/behaviour/candidate.go` (`AuditCandidates`, `VerifyCandidates`, `candidateAuditFindings` L669–717, `findingsExcludingDisclosures`), `candidate_test.go` (RAT-E3-G6, I4, evidence-determinism)

---

## 1. E3-RQ-4 — Are candidates auditable? **YES**

`AuditCandidates(rt)` produces a deterministic audit report composed in candidate-ledger append order, checking every recorded candidate against five independent axes (AC-E3-6; Gate B):

| # | Check | Rule | Defect class if violated |
|---|---|---|---|
| 1 | Lineage completeness — RL-1 identifiers present and well-formed | `RL-1` | Conformance defect |
| 2 | Replay reproduction — `ReplayCandidate` succeeds for every recorded candidate | `WS-E3-R1` | Conformance defect |
| 3 | Cross-ledger traceability — a delivered Candidate-class dispatch record exists with the same SignalID and Handler | `WS-E3-A1` — "lineage would dangle" | Conformance defect |
| 4 | De-duplication integrity — no duplicate candidate identity in the ledger | `AC-E3-9` — "de-duplication is ambiguous" | Conformance defect |
| 5 | RC-3 governance boundary — family/status/disposition/intake-consistency carry no governance outcome state | `RC-3` | **Architecture defect** |

Check 3 closes the loop between the candidate ledger and the dispatch ledger: every candidate must cross-reference its triggering delivered dispatch record, so audit detects a dangling candidate even where RL-1 identifiers happen to be present (RL-1 never dangles — E3-RQ-5 evidence below). Check 5 is classified as an *architecture* defect because a governance outcome state inside the candidate estate is a structural violation, not a record defect — the boundary is the stronger invariant (RC-3; commission §13).

## 2. §5 specific verification — audit reconstruction

`RAT-E3-G6 CandidateAuditReconstructionSucceeds` and `RAT-E3-I4 CandidateAudit` PASS: the audit reconstructs the full behavioural chain from persisted evidence alone — dispatch record (trigger) → candidate (RL-1 identifiers) → governance intake (derived identity) — with no access to runtime memory beyond the two ledgers. `VerifyCandidates` returns the same five checks over a ledger snapshot plus the WS-E-3 scope disclosure; identical runtimes produce identical reports (`TestWSER3CandidateEvidenceDeterministic` — bit-identical findings).

## 3. E3-RQ-5 — Does RL-1 remain satisfied? **YES**

RL-1 (Durable Witness) is enforced at four independent points, all executable:

1. **Envelope floor** — the dispatch-ledger record for the triggering delivery already carries the full RL-1 identifier set (WS-E-2 enforcement, untouched).
2. **Production floor** — `produceCandidates` re-validates lineage before deriving identity (defense-in-depth, L486–488; RAT-E3-F1).
3. **Ledger floor** — `RecordCandidate` refuses a candidate that cannot demonstrate its trigger lineage, never persisting incomplete (L271–274; RAT-E3-F1 ledger variant).
4. **Replay floor** — `ReplayCandidate` refuses lineage-free replay (L555–557).
5. **Audit check 1** continuously re-asserts the floor over the whole estate.

Every `ReviewCandidate` embeds SignalID, EventID, Source, Subjects and SignalType verbatim from the transient triggering envelope (L188–195) — lineage never dangles after transient retention expiry (RETENTION-DISPOSITION-01 §5). The F-5 `CandidateSuppressed` collapse record is likewise lineage-bearing (D1 pack §6). Evidence: RAT-E3-G2, F1, D3 PASS; RL-2 evidence in E3-R-D2 §3.

## 4. Report posture

- Findings carry section, rule, subject and detail; `Defects()` excludes the single declared disclosure (`KindDisclosed`) — the acceptance-blocking set is unambiguous.
- The report is deterministic over ledger append order; no wall-clock, map-iteration or pointer-identity dependence enters any finding.
- Audit operates read-only over the two ledgers — the audit surface itself cannot mutate behaviour (governance boundary preserved; E3-R-D4).

## 5. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D3-F1 | Audit cross-reference (check 3) matches on SignalID + Handler + OutcomeClass, not on the dispatch record's full identity tuple | **DISCLOSED ACCEPTABLE DIFFERENCE** | The narrower match is deliberately conservative (flags more, hides nothing) and is stable under the serial deterministic posture where one delivered candidate-class record per signal is the only producible shape. A stricter tuple match would tighten nothing observable in the current estate. No audit defect. |

No CANDIDATE DEFECT, REPLAY DEFECT, AUDIT DEFECT or GOVERNANCE DEFECT identified in Section E.
# E3-R-D4 — Governance Boundary Review (§5 Specific Verifications)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D4 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** §5 specific verifications — Candidate ≠ Governed Outcome · Candidate ≠ Assertion · No Promotion/Approval/Assertion Path · Duplicate handling · De-duplication · Governance intake replay · Review questions E3-RQ-7, E3-RQ-8
- **Ground truth:** `lattice/internal/stimulus/behaviour/candidate.go` (closed status set L81–102, kind allow-list L76–79, reserved metadata L396–404, ledger boundary refusals L271–307, audit check 5 L708–714), package-wide source inspection, `candidate_test.go` (RAT-E3-F3, F4, F5, F6, I2, I5)

---

## 1. E3-RQ-7 — Has Governance remained outside the runtime? **YES**

The runtime produces a **recorded handoff**, never a governance act. Four structural facts, each executable:

1. **No decision vocabulary exists.** `GovernanceIntake` carries exactly {IntakeID, CandidateID, Disposition, At} with `Disposition` closed to `Recorded` (L158–170). There is no approver field, no decision field, no outcome field — not merely unset, but absent from the type.
2. **No governance state is producible.** The `CandidateStatus` set is closed at exactly two values (L89–97); the only persistable one is `GovernanceIntake`. The ledger refuses any other status by typed ET-1 (RC-3, L279–282) — a candidate cannot be recorded as approved, promoted, adopted or asserted because **no such state exists in the type system**.
3. **No governance metadata passes through.** The seven reserved keys (`approved`, `promoted`, `adopted`, `asserted`, `governance-decision`, `governance-disposition`, `governance-outcome`) are refused at proposal validation (RC-4, L421–426) — commission §13's "governance metadata accepted" automatic failure condition is executable and refuting (`TestRATE3F5GovernanceMetadataInjected` PASS).
4. **No governance code path exists.** Package-wide inspection of `internal/stimulus/behaviour/`: every occurrence of Approve/Promote/Adopt/Assert vocabulary is either (a) a refusal message or comment citing its own prohibition, or (b) the WS-E-2 `governanceContract` fixture — an F-6 Governance *notifier* that observes governance acts, exercises none. No function in the package issues, records or transforms a governance decision.

Gate E (has Governance remained outside the runtime?) is answered structurally: the runtime's only governance-adjacent output is the intake handoff fact, whose identity is *derived* from the candidate — governance cannot even be *reached* by asserting an intake (`deriveIntakeID` mismatch refused at ledger and replay). `TestRATE3I5EvolutionConsumptionBoundary` verifies the downstream boundary: candidates are consumable by future evolution work, but consumption is not performed here.

## 2. Candidate ≠ Governed Outcome — **structurally enforced**

- The candidate path's only durable output is `ReviewCandidate` at `CandidateStatusGovernanceIntake` with disposition `Recorded` — a handoff fact. The `Governed` outcome class is emitted only by Governance-notifier contracts under WS-E-2 classification (F-6), a path the candidate production never touches (production consults only `OutcomeCandidate`-class contracts, RC-1).
- Audit check 5 classifies any governance outcome state in the candidate estate as an **architecture defect** (L708–714) — the boundary is continuously re-verified, not merely asserted once.
- Replay refuses non-intake statuses by name ("a state WS-E-3 cannot produce", L572–575).
- The three-resolution model is closed: RT-4 candidate at intake, F-5 Operational suppression, loud refusal — no fourth path emits a Governed outcome (AC-E3-8, AC-E3-10).

## 3. Candidate ≠ Assertion — **structurally enforced**

- The proposal kind is allow-listed to `CandidateKindReview` (L79, L413–416): any other kind is refused before identity derivation. `TestRATE3F4ReviewCandidateBecomesAssertion` proves the refusal.
- No assertion-producing code exists in the WS-E-3 estate — the derivation chain terminates at candidacy + intake; there is no successor state to assert into.
- The candidate ledger stores only `FamilyReview` candidates (family refusal WS-E3-E1, L275–278); Derived-Assertion production (F-2 territory, WS-D generation) is a different family and a different layer entirely — commission §2's explicit limitation is preserved (`TestWSER3CandidateScopeF4Only` PASS; `TypeDerivedAssertionProduced` routing untouched in the frozen WS-E-1 estate).

## 4. No Promotion Path · No Approval Path · No Assertion Path — **verified**

| Path | Search | Result |
|---|---|---|
| Promotion | Package-wide source inspection (`Approv|Promot|Adopt|Assert`); `CandidateStatus` set; reserved metadata keys | **None.** Vocabulary appears only in prohibition messages/comments and the F-6 fixture contract name. No state transition, function or metadata key can move a candidate (or anything else) toward promotion. |
| Approval | Same | **None.** `IntakeDispositionRecorded` is the sole disposition; no approval disposition, approver field or approval branch exists. |
| Assertion | Same; `CandidateKind` allow-list | **None.** The only lawful kind is Review candidacy; assertion production is not a WS-E-3 concept at any layer of the estate. |

Commission §13's automatic failure conditions — candidate becomes assertion; candidate becomes governance outcome; governance metadata accepted; replay fabricates lineage/attribution — are each executable refusal paths (RAT-E3-F3, F4, F5, F1, F2, F6, I2), all PASS. None can be triggered to success by any test constructed to attempt it.

## 5. Duplicate handling · de-duplication · intake replay (executable evidence)

- **Duplicate handling:** same-signal duplicates collapse with Detail `"duplicate stimulus: candidate <id> …"` (RAT-E3-D1 PASS); a same-trigger different-signal re-proposal collapses with Detail `"already under review: candidate <id> (intake <id>) …"` (RAT-E3-D4 PASS). Both collapses are recorded F-5 Operational RET-3 dispatch-ledger facts with full RL-1 identifiers — no silent drop (AC-E3-9, AC-E3-10).
- **De-duplication behaviour:** identity is `deriveCandidateID("F-4", deriveTriggerDigest(type, event, canonicalSubjects))` — runtime-derived, canonical (subject-order-insensitive), handler-uninfluenced. One candidate per trigger is a property of the identity function, not a policy check (HR-6). Audit check 4 independently re-verifies ledger uniqueness (AC-E3-9).
- **Governance intake replay:** intake identity re-derivation at replay (WS-E3-R1, three distinct intake refusal fields) plus ledger-path derivation enforcement (RC-3) — double-enforced; fabrication refused by name (RAT-E3-F6 PASS). Detail in E3-R-D2 §2.

## 6. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D4-F1 | Governance intake is produced unconditionally at candidacy | **DISCLOSED ACCEPTABLE DIFFERENCE** | Every recorded candidate enters governance intake at production (`Status` has exactly one persistable value). This is the faithful reading of commission §5/§11 Gate C — WS-E-3 produces the *intake handoff*, governance decides later; a candidate "awaiting intake" state would itself be a silent intermediate. The intake records entry, not decision. No governance defect. |

No CANDIDATE DEFECT, REPLAY DEFECT, AUDIT DEFECT or GOVERNANCE DEFECT identified in the governance boundary review.
# E3-R-D5 — Conformance Assessment (Section F · AC-E3-1..12)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D5 -->
<!-- Review executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Scope:** Section F — Conformance Verification (WS-E-3-D6) · Acceptance criteria AC-E3-1..12, individually dispositioned · §4 no criterion skipped
- **Basis:** independent re-execution 2026-12-07 of the full test estate against the D6 verification pack's claims; source inspection of `candidate.go`, `runtime.go`, `ledger.go`

---

## 1. Fresh validation record (2026-12-07)

| Check | Result |
|---|---|
| gofmt (`internal/stimulus`) | clean |
| go vet (`./internal/stimulus/...`) | clean |
| `go test -count=1 ./internal/stimulus/...` | stimulus ok · behaviour ok · family ok |
| WS-E-3 suite (`-run 'RATE3\|WSER3' -v`) | **25/25 PASS** (G1–G6, D1–D4, F1–F6, I1–I5 + 4 guards) |
| WS-E-2 suite (untouched) | 17/17 PASS — behaviour package 42/42 total |
| WS-E-1 family suite (frozen estate) | 15/15 PASS unmodified |
| `go build ./... && go test -count=1 ./...` | 42 packages ok, **zero failures** (non-ok lines all `[no test files]`) |

## 2. Acceptance criteria disposition (AC-E3-1..12)

| Criterion | Status | Independent review evidence |
|---|---|---|
| AC-E3-1 Review Candidate generation operational | **SATISFIED** | `Runtime.produceCandidates` gated path; RAT-E3-G1, I1 PASS fresh (E3-R-D1 §1) |
| AC-E3-2 Candidate eligibility operational | **SATISFIED** | `validateProposal` (RC-4 kind, HR-5 attribution, RC-4 metadata) + F-4 scope gate WS-E3-E1; F2–F5 + scope guards PASS (E3-R-D1 §3) |
| AC-E3-3 Candidate lineage complete | **SATISFIED** | RL-1 identifiers embedded verbatim from envelope; four enforcement points; audit check 1; RAT-E3-G2, F1 PASS (E3-R-D3 §3) |
| AC-E3-4 Candidate attribution complete | **SATISFIED** | HR-5 at proposal, candidate, ledger and replay; RAT-E3-G3, F2 PASS (E3-R-D1 §2) |
| AC-E3-5 Candidate replay complete | **SATISFIED** | `ReplayCandidate` pure re-derivation, nine named refusal fields; RAT-E3-G5, D2, D3, I3, F6 PASS (E3-R-D2 §1) |
| AC-E3-6 Candidate audit complete | **SATISFIED** | Five-axis deterministic audit + cross-ledger traceability (WS-E3-A1); RAT-E3-G6, I4 PASS (E3-R-D3 §1–2) |
| AC-E3-7 Candidate governance intake operational | **SATISFIED** | Structural, identity-derived intake, disposition closed to Recorded; RAT-E3-G4, I2 PASS (E3-R-D1 §4) |
| AC-E3-8 Governance boundary preserved | **SATISFIED** | §5 verifications — no decision vocabulary, no governance state, no metadata path, no code path; audit check 5 as architecture-defect tripwire (E3-R-D4 §1–2) |
| AC-E3-9 No duplicate-candidate ambiguity | **SATISFIED** | Identity-derived de-dup (one candidate per trigger, HR-6); recorded collapses D1/D4; audit check 4; PASS (E3-R-D4 §5) |
| AC-E3-10 No silent candidate loss | **SATISFIED** | Three-resolution closure (candidate / recorded suppression / loud ET-1); dispatch fails loudly on refusal; determinism test (E3-R-D1 §1) |
| AC-E3-11 RL-1 preserved | **SATISFIED** | Envelope + production + ledger + replay + audit floors; suppressed records lineage-bearing; RAT-E3-F1 PASS (E3-R-D3 §3) |
| AC-E3-12 RL-2 preserved | **SATISFIED** | No retention/replay dimension moved; F-4 RET-4 Authoritative unchanged; WS-E-2 floor suite 17/17 unmodified (E3-R-D2 §3) |

No criterion skipped; no criterion NOT SATISFIED. The D6 pack's dispositions are independently confirmed by fresh execution and source inspection.

## 3. Commission test batteries (§8–§11) — all PASS

| Battery | Tests | Result |
|---|---|---|
| Golden RAT-E3-G1..G6 | G1 production · G2 lineage · G3 attribution · G4 intake · G5 replay · G6 audit | 6/6 PASS |
| Dark RAT-E3-D1..D4 | D1 duplicate stimulus · D2 historical replay · D3 minimal lineage · D4 already under review | 4/4 PASS |
| Failure RAT-E3-F1..F6 | F1 no lineage · F2 no attribution · F3 self-promotes · F4 becomes assertion · F5 governance metadata · F6 replay fabricates | 6/6 PASS — all refusals typed ET-1 |
| Integration RAT-E3-I1..I5 | I1 full chain · I2 intake · I3 replay · I4 audit · I5 evolution-consumption boundary | 5/5 PASS |
| Scope guards | F-4-only scope · observer non-consultation · lawful abstention · evidence determinism | 4/4 PASS |

## 4. §13 automatic failure conditions — structural exclusion verified

| Condition | Structural exclusion |
|---|---|
| Candidate becomes Assertion | Kind allow-list (RC-4); no assertion-producing code exists (E3-R-D4 §3) |
| Candidate becomes Governance Outcome | Closed status set; ledger/replay RC-3 refusals; audit check 5 (E3-R-D4 §2) |
| Replay fabricates lineage | Trigger/candidate identity re-derivation, WS-E3-R1 named refusals (E3-R-D2 §1) |
| Replay fabricates attribution | HR-5 replay refusal (E3-R-D2 §1) |
| Governance metadata accepted | Reserved-key refusal at proposal (RC-4); no intake field could carry it (E3-R-D4 §1) |
| RL-1 violated | Four enforcement points + audit check 1 (E3-R-D3 §3) |
| RL-2 violated | No dimension moved; WS-E-2 floor enforcement untouched (E3-R-D2 §3) |

## 5. Cross-artefact conformance

- **Family → Outcome:** F-4 outcome space untouched (frozen WS-E-1 estate, 15/15) — `Candidate` required outcome satisfied by production; suppressions are F-5 Operational, consistent with the family matrix.
- **Family → Retention:** F-4 RET-4 Authoritative unchanged; collapse records F-5 RET-3 — no retention rule altered (addendum §4 boundary: no MUT-1..8 rule touched).
- **Family → Replay:** `GuaranteeAuthoritative`/`MechanismPersisted` satisfaction mechanism strengthened by lineage-derivable candidates — no undershoot possible (RL-2).
- **Handler → Outcome:** production consults only Candidate-class contracts; observer/operational/observational handlers never emit candidates (HR-8 by construction — `TestWSER3CandidateEmitterNotConsultedForObservers`).
- **Boundary validation (addendum §4):** Candidate ≠ Governed and Operational ≠ Candidate and Observational ≠ Candidate all hold structurally; runtime does not govern; candidates only propose; governed outcomes reflect decisions made outside the runtime.

## 6. Findings

| # | Finding | Class | Detail |
|---|---|---|---|
| D5-F1 | In-memory candidate-ledger provider is the only provider of record | **DISCLOSED ACCEPTABLE DIFFERENCE** | `MemoryCandidateLedger` sits behind the fixed `CandidateLedger` interface; store-backed persistence is a later provider implementation (RETENTION-DISPOSITION-01 §8 — providers own storage mechanisms). Consistent with the carried WS-E-2 F-4 disclosure posture. No retention, replay or candidate defect. |
| D5-F2 | Carried WS-E-2 disclosures (F-1 foreign-handler fallback, F-2 serial deterministic posture, F-3 routing disclosure, F-5 escalation metadata posture) | **DISCLOSED ACCEPTABLE DIFFERENCE** | All carried unchanged into the WS-E-3 estate, where they are relied upon rather than altered (D1-F2); the F-3 routing disclosure remains visible per WS-E-1 Condition C-2. No corrective action. |

No CONTRACT DEFECT, CONFORMANCE DEFECT, RETENTION DEFECT or REPLAY DEFECT identified; AC-E3-1..12 ALL SATISFIED.
# E3-R-D6 — Authority Recommendation

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-3-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §6, deliverable E3-R-D6 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-3 Review Candidate Generation
- **Recommendation:** **PASS**
- **Review questions:** E3-RQ-1..8 — all **YES** · **Acceptance criteria:** AC-E3-1..12 — all **SATISFIED** · **§5 specific verifications:** all demonstrated through executable evidence

---

## 1. Review questions — summary of dispositions

| RQ | Question | Disposition | Evidence |
|---|---|---|---|
| E3-RQ-1 | Can lawful Review signals produce lawful Candidates? | **YES** | Gated production path, RC-1 lawful-handler-only, F-4 scope, three recorded resolutions; E3-R-D1 §1 |
| E3-RQ-2 | Are candidates attributable? | **YES** | HR-5 at proposal, candidate, ledger and replay; E3-R-D1 §2 |
| E3-RQ-3 | Are candidates replayable? | **YES** | Pure re-derivation over recorded lineage, fabrication refused by name; E3-R-D2 §1 |
| E3-RQ-4 | Are candidates auditable? | **YES** | Five-axis deterministic audit with cross-ledger traceability; E3-R-D3 §1–2 |
| E3-RQ-5 | Does RL-1 remain satisfied? | **YES** | Four enforcement points + audit tripwire; E3-R-D3 §3 |
| E3-RQ-6 | Does RL-2 remain satisfied? | **YES** | No retention/replay dimension moved; floors untouched; E3-R-D2 §3 |
| E3-RQ-7 | Has Governance remained outside the runtime? | **YES** | No decision vocabulary/state/metadata/code path; intake is a derived handoff fact; E3-R-D4 §1 |
| E3-RQ-8 | Does the candidate branch remain distinct from Assertions and Governed Outcomes? | **YES** | Kind allow-list + closed status set + audit architecture-defect tripwire; E3-R-D4 §2–3 |

## 2. §8 review success criteria — all demonstrated

| Criterion | Demonstrated by |
|---|---|
| Candidates are replayable | `ReplayCandidate` re-derivation; RAT-E3-G5, D2, I3; audit check 2 continuously re-proves it |
| Candidates are attributable | HR-5 enforced at four lifecycle points; RAT-E3-G3, F2 |
| Candidates are auditable | Five-axis audit, deterministic, reconstruction from persisted evidence alone; RAT-E3-G6, I4 |
| Candidates are governance-ready | `GovernanceIntake` — derived identity, disposition Recorded, self-consistent, replay-safe; RAT-E3-G4, I2 |
| No governance authority exists within the runtime | Structural absence of decision vocabulary, state, metadata and code paths; intake identity derived, never asserted (E3-R-D4 §1) |
| No promotion path exists within the runtime | Package-wide inspection + closed status set + kind allow-list + reserved metadata (E3-R-D4 §4) |

And all AC-E3-1..12 remain SATISFIED (E3-R-D5 §2) — the §8 gate is met in full.

## 3. Findings register — complete and classified

| # | Finding | Class |
|---|---|---|
| D1-F1 | F-4-only candidate production scope (commission §4), loud refusal elsewhere | DISCLOSED ACCEPTABLE DIFFERENCE |
| D1-F2 | Foreign-handler fallback carried from WS-E-2 (no contract → no production path) | DISCLOSED ACCEPTABLE DIFFERENCE |
| D1-F3 | O(n) de-duplication scan under serial deterministic posture | DISCLOSED ACCEPTABLE DIFFERENCE |
| D2-F1 | Replay carries timestamps verbatim (identity derivation excludes time) | DISCLOSED ACCEPTABLE DIFFERENCE |
| D3-F1 | Audit cross-reference matches SignalID + Handler + OutcomeClass (conservative) | DISCLOSED ACCEPTABLE DIFFERENCE |
| D4-F1 | Governance intake produced unconditionally at candidacy (handoff, not decision) | DISCLOSED ACCEPTABLE DIFFERENCE |
| D5-F1 | In-memory candidate-ledger provider behind fixed interface | DISCLOSED ACCEPTABLE DIFFERENCE |
| D5-F2 | Carried WS-E-2 disclosures relied upon, unaltered | DISCLOSED ACCEPTABLE DIFFERENCE |

**Zero defects of any commissioned class** — no CANDIDATE DEFECT, REPLAY DEFECT, AUDIT DEFECT or GOVERNANCE DEFECT identified. All eight findings are DISCLOSED ACCEPTABLE DIFFERENCE, each individually reasoned, none requiring corrective action.

## 4. Fresh validation record

2026-12-07: gofmt/vet clean; `go test -count=1 ./internal/stimulus/...` all ok; WS-E-3 suite 25/25 PASS; WS-E-2 17/17 and WS-E-1 family 15/15 pass unmodified; full `go build ./... && go test -count=1 ./...` — 42 packages ok, zero failures. The frozen WS-E-1 estate and untouched `envelope.go`/`dispatch.go` boundaries were verified by suite greenness and diff scope.

## 5. Recommendation

**PASS.** The WS-E-3 estate faithfully realises the specialised branch Stimulus → Signal → Handler → Candidate → Governance → Evolution for the F-4 Review family — and does so **without becoming governance itself**: the runtime produces replayable, attributable, auditable, governance-ready candidates and a recorded intake handoff, while every approval, promotion, adoption, assertion and governance-decision path is structurally absent, not merely policy-blocked. The governing universal law (Stimulus → Signal → Handler → Classified Outcome) remains intact: candidacy is one classified outcome among the four classes, produced only where the family contract requires it.

The commission's §14 Authority Intent is met: the milestone demonstrates **Behaviour → Candidate** without collapsing into **Behaviour → Governance**, and commission §13's automatic failure conditions are each executable refusals that no test could trigger to success.

## 6. Programme position if accepted

With WS-E-1 (contracts), WS-E-2 (enforcement) and WS-E-3 (candidate production) accepted, WS-E will have demonstrated both halves of its architecture per §9 Authority Intent — Behaviour Contracts and Behavioural Candidate Production — and the remaining evolution-oriented milestones (re-evaluation, maturity, discovery, replay execution, governance decisions) proceed on an executable, replayable, auditable foundation whose specialised branch is proven subordinate to governance. This disposition's preservation alignment: the WS-E-3 estate and review join the directed WS-E Preservation Package alongside WS-E-1/WS-E-2.
