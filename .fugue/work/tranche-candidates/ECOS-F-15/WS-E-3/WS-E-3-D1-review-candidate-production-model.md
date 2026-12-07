# WS-E-3-D1 — Review Candidate Production Model

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01 (COMMISSIONED) §5, deliverable D1 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-RETENTION-DISPOSITION-01; WS-E-1-REVIEW-DISPOSITION-01; WS-E-2-REVIEW-DISPOSITION-01 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-3 Review Candidate Generation
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour` (module `github.com/chorais/lattice`) — `candidate.go` (`CandidateProposal`, `CandidateEmitter`, `ReviewCandidate`, `GovernanceIntake`, `CandidateLedger`, `MemoryCandidateLedger`, `Runtime.produceCandidates`), additive runtime wiring in `runtime.go`/`ledger.go`
- **Architectural basis:** the adopted behavioural law Stimulus → Signal → Handler → Classified Outcome (universal), with Candidate → Governance → Evolution realised here for the first time as its **specialised branch** — exclusively for **F-4 Review** (commission §2, §4)

---

## 1. Position in the behavioural architecture

WS-E-1 defined behaviour contracts; WS-E-2 made them enforceable; WS-E-3 is the first milestone that **produces Candidate outcomes**. The universal chain is untouched — every dispatch still resolves to exactly one classified, recorded outcome — and the specialised branch is realised on top of it:

| Chain stage | Realisation |
|---|---|
| Stimulus | the emitter's observed occurrence (unchanged WS-B estate) |
| Signal | `stimulus.SignalEnvelope` delivered on the Stimulus Surface (unchanged) |
| Handler | a registered handler whose contract of record declares the **Candidate** class |
| Outcome | the delivered dispatch record (F-4, RET-4) — unchanged WS-E-2 classification |
| **Candidate** | **`ReviewCandidate`, produced by `Runtime.produceCandidates` from a lawful `CandidateProposal`** |
| Governance | `GovernanceIntake` — the recorded handoff (D3 pack); decisions remain external |
| Evolution | **not implemented** (commission §3) — consumed only at the I5 boundary |

## 2. Lawful production (RC-1)

A candidate may originate only from a lawful stimulus, a lawful signal and a lawful handler. The runtime enforces each link structurally:

1. **Lawful handler** — production is consulted only for delivered outcomes whose resolved contract declares `OutcomeClass = Candidate`. An Observer/Router/Notifier handler carrying the `CandidateEmitter` capability is **never consulted**: outcome-class self-elevation (HR-8) is impossible by construction, not merely refused. Evidence: `TestWSER3CandidateEmitterNotConsultedForObservers` (PASS).
2. **Lawful signal** — the delivered envelope's signal type must route to **F-4** through the family registry (`reg.FamilyForType`); otherwise the proposal is refused by typed ET-1 rule `WS-E3-E1` (D2 pack; commission §4 scope).
3. **Lawful proposal** — `validateProposal` enforces the kind allow-list, attribution and governance-metadata exclusion (D2 pack).

A handler that implements `CandidateEmitter` but returns a nil proposal **abstains lawfully**: the delivered dispatch record remains its classified outcome of record. Evidence: `TestWSER3CandidateAbstentionLawful` (PASS).

## 3. The production path

`Dispatch` → for each delivered outcome → `produceCandidates(ctx, outcome)`. Exactly one of three **recorded** resolutions occurs — never a silent one (AC-E3-10):

| Resolution | Recorded as | Ledger |
|---|---|---|
| Candidacy recorded | `ReviewCandidate` at `GovernanceIntake` status, intake disposition `Recorded` | Candidate Ledger (RT-4 Authoritative) |
| Trigger already carries a candidate | `DispatchRecord` disposition **`CandidateSuppressed`** (new, F-5 Operational RET-3 runtime fact) with `Detail` naming the candidate/intake of record | Dispatch Ledger |
| Eligibility failure | typed ET-1 refusal — the dispatch fails **loudly** | Dispatch Ledger retains the delivered record |

The suppression record is an F-5 runtime fact at RET-3 (consistent with every other runtime disposition); the **candidacy of record is the original candidate**. The collapse itself is never silent: `Detail` distinguishes *duplicate stimulus* (same SignalID re-delivered, RAT-E3-D1) from *already under review* (different SignalID over the same trigger, RAT-E3-D4) — the contract-declared idempotency "one candidate per (Subject, trigger-digest)" (HR-6, REEVAL-CANDIDATE semantics).

## 4. Producer surface: `CandidateEmitter`

```go
type CandidateEmitter interface {
    ProposeCandidate(signal stimulus.SignalEnvelope) *CandidateProposal
}
```

The proposal carries only what a handler may lawfully contribute:

| Field | Rule |
|---|---|
| `Kind` | allow-listed to `CandidateKindReview` (RC-4) |
| `Attribution` | required (HR-5 — no anonymous candidacy) |
| `Rationale` | optional, carried verbatim |
| `Metadata` | non-governance keys carried verbatim; governance-reserved keys refused (RC-4) |

Everything else is **runtime-derived, never handler-supplied**: lineage (from the delivered envelope), `TriggerDigest`, `CandidateID` and `IntakeID` (digests, D4 pack). A handler can neither fabricate lineage nor influence identity.

## 5. The candidate artefact

`ReviewCandidate` (RT-4 Authoritative):

- **Identity** — `CandidateID` = digest(family, TriggerDigest); `TriggerDigest` = digest(SignalType, EventID, canonical Subjects). One candidate per trigger (HR-6, AC-E3-9).
- **RL-1 durable witness** — `SignalID`, `EventID`, `Source`, `Subjects` embedded verbatim from the transient triggering signal; lineage never dangles (RL-1).
- **Attribution** — from the lawful proposal (HR-5); `Rationale`, `Metadata` carried verbatim.
- **Status** — closed set of exactly two values (`Candidate` pre-intake, `GovernanceIntake` persistable). **No approved, promoted, adopted or asserted state exists anywhere in the type** — "candidate becomes governance outcome" is structurally impossible (commission §13 automatic failure conditions; RC-3).
- **GovernanceIntake** — the recorded handoff (D3 pack).
- **Producer** — `Handler` delivery identity (`type#n`), traceable to its delivered dispatch record (audit, D5 pack).

## 6. Candidate Ledger provider

`CandidateLedger` interface (`RecordCandidate`/`Entries`) with the deterministic in-memory `MemoryCandidateLedger` (clock-injectable, mirroring `MemoryLedger`). RecordCandidate enforces, in order: RL-1 lineage floor; F-4-only family; RC-3 governance boundary (status, intake disposition, intake identity derivation, intake-candidate consistency). Store-backed persistence is a later provider behind the same interface.

Runtime wiring (strictly additive to the accepted WS-E-2 estate): `WithCandidateLedger` option, `Candidates()` accessor, the `typeHandlers` mirror (handler-side twin of `typeContracts` resolving `type#n` identities), the new `Detail` field on `DispatchRecord`, and the new `DispositionCandidateSuppressed` constant. No existing WS-E-2 behaviour changed; the 17-test WS-E-2 suite passes unmodified.

## 7. Test evidence (D1-relevant)

RAT-E3-G1 (stimulus produces Review Candidate), G2 (lineage), G3 (attribution), I1 (full chain), D1/D4 (idempotent collapse), `TestWSER3CandidateScopeF4Only`, `TestWSER3CandidateEmitterNotConsultedForObservers`, `TestWSER3CandidateAbstentionLawful`, `TestWSER3CandidateEvidenceDeterministic` — all PASS.

*End of WS-E-3-D1.*
