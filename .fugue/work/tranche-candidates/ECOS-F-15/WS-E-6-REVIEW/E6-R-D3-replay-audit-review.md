# E6-R-D3 — Replay & Audit Review (Sections E, F)

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Act: AUTHORITY-ECOS-F-15-WS-E-6-REVIEW-01 (REVIEW EXECUTION AUTHORISED) §3 Sections E/F, §4 checklists D5/D6 -->
<!-- Review executor session; no authority act is created by this pack. The disposition remains the Authority's alone. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Review:** WS-E-6 Governance Decision Execution · **Review areas:** Section E — Execution Replay Model (WS-E-6-D5); Section F — Execution Audit Report (WS-E-6-D6)
- **Status:** CANDIDATE — review evidence attached, awaiting Authority disposition
- **Realisation reviewed:** `lattice/internal/stimulus/behaviour/execution.go` (`ReplayDecision`, `ReplayExecution`, `ExecutionChain`, `ReplayExecutionChain`, `AuditExecutions`, `executionAuditFindings`); packs WS-E-6-D5, WS-E-6-D6

---

## 1. Section E — Execution Replay Model (WS-E-6-D5): checklist

- **RSQ-1 preserved? — YES.** `ReplayExecutionChain` reconstructs in order — Step 1 Candidate (must exist and replay), Step 2 Decision (must exist, cite the chain's candidate intake, reproduce), Step 3 Execution (must reproduce, provenance must equal the decision of record), Step 4 Outcome (compensation candidates discovered by `compensation-of == ExecutionID`, each replayed). Every broken link is a named fabrication refusal. Evidence: G6, I1, D4 (PASS).
- **RSQ-2 enforced? — YES.** `ReplayExecution` refuses a record missing its candidate, intake or decision reference: replay may not begin from Execution Only (RAT-E6-F1 posture; `TestRATE6F1ExecutionWithoutDecision`, PASS). The chain function additionally refuses a dangling candidate or decision — replay never begins from Outcome Only or Execution Only.
- **RSQ-3 enforced? — YES.** Zero `DecidedAt` or empty `DecidedBy` refuses at replay (fabricated authority — `TestRATE6F5ExecutionFabricatesAuthority`, PASS); the chain additionally requires the execution's provenance to equal the decision of record's (`DecidedBy`, `DecidedAt` divergence refuses as a fabricated execution link).
- **Replay re-derives execution? — YES.** `ReplayExecution` re-derives the identity from (`DecisionID`, `ConsequenceClass`), validates the closed vocabularies, the GD-1-only rule and the promotion-class-vs-doctrine floor; `ReplayDecision` re-derives from (`IntakeID`, `Class`, `DecidedBy`). Replay is a derivation over records — it never re-executes and never re-decides; the returned copy is an equivalent reconstruction (`reflect.DeepEqual` against the ledger record — G4/G9/G12/D4, PASS).
- **Replay fabrications refused? — YES.** Named fabrication refusals exercised: fabricated execution outcome (F6, PASS), fabricated identity (F10, PASS), divergent execution identity (F11, PASS), fabricated authority (F5, PASS), fabricated decision reference (chain Step 2 — RAT-E6-F6 posture).

**VR-2 determination (lawfulness vs collection equality):** replay validates **lawfulness**, not collection equality — see E6-R-D5 §2.2.

## 2. Section F — Execution Audit Report (WS-E-6-D6): checklist

- **Decision audit operational? — YES.** Every recorded decision is replayed (non-reproducing records defect); every decision must cite a candidate of record with a consistent intake (Candidate ≠ Decision — AC-E6-10 posture). Evidence: `AuditExecutions` decision section; G5/I3 (PASS).
- **Execution audit operational? — YES.** Every execution is replayed (any `ReplayExecution` floor failure defects); decision-of-record checks (missing decision, non-accepted class — F1/F3 posture); candidate-of-record checks (dangling chain — RL-1, WS-E6-A1 posture, F2 PASS).
- **Duplicate audits operational? — YES.** Duplicate decision identities defect (ambiguous intake); duplicate execution identities defect (RAT-E6-F7 posture); concurrency counts defect any CM-2/CM-3/CM-1 class carrying more than one execution of record. Evidence: G10/D6/F7 (PASS — estate stays defect-free under duplicates).
- **Compensation audits operational? — YES.** Every execution of a durable consequence class must carry its governance-bound compensation candidate of record (`compensation-of` citing the execution identity); a bypassed compensation defects (RAT-E6-F9 posture — F9, PASS).
- **Defect classification complete? — YES.** `ExecutionAuditReport.Defects()` returns conformance defects that block acceptance; `Disclosures()` returns `KindDisclosed` scope disclosures for DISCLOSED ACCEPTABLE DIFFERENCE classification — the split is deterministic and non-ambiguous (WS-E-5 finding-class hygiene posture carried forward).

## 3. Additional review observations

- **Determinism:** all audit inputs are ledger records; timestamps are clock-injected (never `time.Now` in reproducible paths); identical runtimes produce identical reports. The conformance model remains replayable and auditable (WS-E-1 AC-E1-10 posture preserved).
- **Audit independence:** the audit recomputes its verdicts from the ledgers of record rather than trusting `DecisionOutcome` results — a bypass that somehow reached the ledgers is still surfaced by the audit's own replay and cross-reference floors (`TestWSER6ReadinessGates` forged-execution sub-case, PASS).

## 4. Findings

| # | Finding | Class |
|---|---|---|
| — | No new findings in Sections E, F | — |

No REPLAY DEFECT, AUDIT DEFECT or DOCUMENTATION DEFECT identified in Sections E, F. Every checklist item is evidenced by the named tests, all PASS.

*End of E6-R-D3.*
