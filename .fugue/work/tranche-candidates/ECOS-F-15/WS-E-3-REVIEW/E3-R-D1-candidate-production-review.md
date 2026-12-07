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
