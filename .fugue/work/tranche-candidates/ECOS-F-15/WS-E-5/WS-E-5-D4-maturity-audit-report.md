# WS-E-5-D4 — Maturity Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-5-COMMISSION-01 (COMMISSIONED) §7, deliverable D4 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-4-REVIEW-DISPOSITION-01; WS-E-3-D5 pack (candidate-estate audit machinery of record); WS-E-4-D5 pack (audit pattern) -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-5 Maturity Advancement Behaviour
- **Status:** CANDIDATE — implementation evidence attached, awaiting Authority acceptance gate (commission §15)
- **Realisation:** `lattice/internal/stimulus/behaviour/maturity.go` (`AuditMaturity`, `MaturityAuditReport`, `maturityFindings`, `maturityDriftFindings`)
- **Architectural basis:** AC-E5-4 (candidate audit operational); AC-E5-5/6 (attribution and lineage complete); REI-3 (outcomes auditable); WS-E5-A1 (every maturity nomination audited against the evidence model of record)

---

## 1. Composition

`AuditMaturity(rt)` produces the deterministic `MaturityAuditReport` over the runtime's maturity estate:

| Component | Source |
|---|---|
| `Candidates` | count of recorded candidates (candidate-estate audit machinery of record, WS-E-3-D5) |
| `Triggers` | the doctrine maturity trigger determination of record (`MA-1`) |
| `Findings` | candidate-estate audit findings (base) **then** doctrine-drift findings of the runtime registry (`maturityDriftFindings`) |

Findings compose in deterministic order; identical runtimes produce identical reports. The runtime lock is held for the duration of the audit, so the report is a consistent snapshot.

## 2. Per-candidate maturity findings (WS-E5-A1)

`maturityFindings` renders one candidate's maturity estate:

- **Doctrine violations** — the shared determination (`maturityViolations`) rendered as `KindConformanceDefect` findings, subject = `CandidateID`, rule `WS-E5-M1`/`WS-E5-M2`. Nil nominations produce no findings — plain WS-E-3 candidacy remains outside the maturity estate.
- **Sparse evidence (disclosure)** — a single-item collection is lawful but disclosed: *sparse maturity evidence (single item) — candidacy is recorded; the corroboration posture is governance's to weigh* (RAT-E5-D1; `TestRATE5D1SparseEvidence`, PASS).
- **Conflicting indicators (disclosure)** — mixed confirming/disconfirming collections are recorded verbatim and unresolved: *conflicting maturity indicators (N confirming, M disconfirming) recorded verbatim and unresolved — conflict resolution belongs to governance, never the runtime* (RAT-E5-D2; `TestRATE5D2ConflictingIndicators`, PASS).

The runtime records both disclosures and resolves neither — polarity and corroboration weight are governance's to weigh, never the runtime's.

## 3. Doctrine-drift findings

`maturityDriftFindings(reg)` compares the runtime registry against the doctrine determination of record for `MA-1`:

- routing divergence (type re-routed or unroutable) → `KindArchitectureDefect`, rule `WS-E5-M1`, subject `MA-1`, detail *…authority leakage*;
- permission undershoot (runtime family prohibits Candidate) → `KindArchitectureDefect`, rule `WS-E5-M3`, subject `MA-1`.

Evidence: `TestWSER5DriftRoutingReauthorisationRefused` (PASS — drift registry + re-homed contract; production refused at dispatch and the audit-bearing verification records the architecture defect); `TestWSER5DriftPermissionUndershootRefused` (PASS — registration refused and the architecture defect recorded).

## 4. Finding classes

| Class | Meaning | Blocking |
|---|---|---|
| `KindConformanceDefect` | a recorded nomination violates the evidence model of record | yes (`Defects()`) |
| `KindArchitectureDefect` | the runtime registry diverges from doctrine routing/permission | yes (`Defects()`) |
| `KindDisclosed` | declared scope disclosures (posture, evidence model, sparse evidence, conflicting indicators) | no (`Disclosures()`) |

`Defects()` excludes disclosures; `Disclosures()` returns only declared disclosures — the classification is closed, never ambiguous.

## 5. Audit evidence (G4 / I4)

- **RAT-E5-G4** `TestRATE5G4AuditReconstructsCandidate` (PASS): the audit report over a runtime holding one maturity candidate reconstructs the candidate's estate — attribution, lineage, evidence of record — with no defects and only the declared disclosures.
- **RAT-E5-I4** `TestRATE5I4AuditCandidate` (PASS): the integration path Stimulus → Signal → Handler → Candidate → Audit; the audit report carries the candidate and the trigger determination of record.
- **AC-E5-5/AC-E5-6**: attribution and lineage are audited through the WS-E-3 candidate-estate machinery (unchanged), with the maturity nomination carried verbatim — `TestRATE5G2CorroborationProducesCandidate` (PASS).

*End of WS-E-5-D4.*
