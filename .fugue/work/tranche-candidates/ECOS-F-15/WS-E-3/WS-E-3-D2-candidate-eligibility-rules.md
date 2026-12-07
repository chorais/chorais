# WS-E-3-D2 — Candidate Eligibility Rules

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-3-COMMISSION-01 (COMMISSIONED) §5, deliverable D2; production rules RC-1..RC-4 §6 -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-3 Review Candidate Generation
- **Status:** CANDIDATE — eligibility evidence attached, awaiting Authority acceptance gate (commission §12)
- **Realisation:** `lattice/internal/stimulus/behaviour/candidate.go` — `validateProposal`, reserved-governance key set, `Runtime.produceCandidates` scope gate, `MemoryCandidateLedger.RecordCandidate` floors
- **Fail-closed doctrine:** every eligibility failure is a typed ET-1 that fails the dispatch **loudly** — a refusal is never a silent candidate loss (AC-E3-10)

---

## 1. Rule table of record

| Rule | Statement | Enforcement point | Refusal |
|---|---|---|---|
| **WS-E3-E1** | Candidate production is F-4 Review-scoped (commission §4); the delivered signal must route to F-4 through the family registry | `produceCandidates` scope gate (before proposal validation) | ET-1 `WS-E3-E1` — dispatch fails loudly |
| **RC-1 (lawful handler)** | Only Candidate-class contracts propose; only emitter-capable handlers are consulted | `produceCandidates` consultation gate | structural (never consulted) — HR-8 non-elevation by construction |
| **RC-1 (abstention)** | nil proposal is lawful abstention | `produceCandidates` | none — delivered record remains the outcome of record |
| **RC-4 (kind)** | Proposal kinds allow-listed to `Review`; Promote/Adopt/Approve/Assert/Evolve and all others refused | `validateProposal` | ET-1 `RC-4` |
| **HR-5 (attribution)** | Proposal attribution required; whitespace-only refused | `validateProposal`; re-checked at replay | ET-1 `HR-5` |
| **RC-4 (metadata)** | Governance-reserved metadata keys refused: `approved`, `promoted`, `adopted`, `asserted`, `governance-decision`, `governance-disposition`, `governance-outcome` | `validateProposal` | ET-1 `RC-4` |
| **RL-1 (defense)** | The delivered envelope must carry SignalID, EventID, Source, ≥1 Subject before identity derivation | `produceCandidates` (the dispatch ledger already enforces the same floor on every record — the candidate path re-checks) | ET-1 `RL-1` |
| **RL-1 (ledger)** | No candidate persists without complete trigger lineage | `MemoryCandidateLedger.RecordCandidate` | ET-1 `RL-1` |
| **WS-E3-E1 (ledger)** | Only F-4 Review-family candidacy is recordable | `MemoryCandidateLedger.RecordCandidate` | ET-1 `WS-E3-E1` |

Order of evaluation in `produceCandidates`: contract class → emitter capability → nil-proposal abstention → **F-4 scope (WS-E3-E1)** → proposal validity (RC-4 kind, HR-5, RC-4 metadata) → RL-1 lineage → identity derivation → dedup/collapse or record.

## 2. Refusal disposition

All refusals surface as the `Dispatch` return error (fail-closed, house doctrine): the delivered dispatch record is already durably recorded before the eligibility gate runs, so the runtime fact of delivery is never lost, and the refusal is loud — never a silent candidate loss (AC-E3-10). The candidate ledger records nothing for a refused proposal.

## 3. Eligibility vs de-duplication

Eligibility (this pack) precedes identity derivation and is **independent of ledger state**. De-duplication (D4 pack §3) acts **after** identity derivation: an eligible proposal over an already-covered trigger collapses onto the recorded candidate (`CandidateSuppressed`) rather than being refused — collapse is a lawful idempotency outcome, not an eligibility failure.

## 4. Test evidence (D2-relevant)

| Commission test | Scenario | Result |
|---|---|---|
| RAT-E3-F1 | candidate without lineage | PASS — refused ET-1 `RL-1` (ledger path + replay path) |
| RAT-E3-F2 | candidate without attribution | PASS — refused ET-1 `HR-5` |
| RAT-E3-F3 | review candidate self-promotes (`Kind: "Promote"`) | PASS — refused ET-1 `RC-4` |
| RAT-E3-F4 | review candidate becomes assertion (`Kind: "Assert"`) | PASS — refused ET-1 `RC-4` |
| RAT-E3-F5 | governance metadata injected (`governance-decision`) | PASS — refused ET-1 `RC-4` |
| scope test | proposal over F-2-routed `DissonanceDetected` | PASS — refused ET-1 `WS-E3-E1`; F-4-routed `EvidenceContradicted` of the same contract produces lawfully |
| scope test | Observer-class handler carrying the emitter capability | PASS — never consulted (HR-8 by construction) |

No unlawful path produced a candidate in any test; no refusal was silent.

*End of WS-E-3-D2.*
