# WS-E-4-D5 — Re-Evaluation Audit Report

<!-- CANDIDATE — produced under the pack-first discipline of ECOS-F:15 -->
<!-- Commission: AUTHORITY-ECOS-F-15-WS-E-4-COMMISSION-01 (COMMISSIONED) §7, deliverable D5; golden test G5, integration test I4 §10–11 -->
<!-- Architectural basis: WS-E-ARCHITECTURE-ADOPTION-01; WS-E-3-D5 (candidate audit of record); WS-E4-A1 — every re-evaluation candidate is audited -->
<!-- Implementation executor session; no authority act is created by this pack. -->

- **Authority:** ECOS Authority · **Programme:** ECOS-F:15 · **Workstream:** WS-E Behaviour Realisation · **Milestone:** WS-E-4 Re-Evaluation Behaviour
- **Status:** CANDIDATE — audit evidence attached, awaiting Authority acceptance gate (commission §14)
- **Realisation:** `lattice/internal/stimulus/behaviour/reevaluation.go` — `AuditReEvaluation`, `ReEvaluationAuditReport`, `nominationFindings`, `reEvaluationDriftFindings`
- **Audit posture of record:** the audit is a deterministic reconstruction over persisted estates — it reads, never executes behaviour (REI-3; Gate B)

---

## 1. Report composition

`AuditReEvaluation(rt)` composes findings in deterministic order over the runtime's re-evaluation estate:

```
ReEvaluationAuditReport{
    Candidates: <count of recorded ReviewCandidates>,
    Triggers:   ReEvaluationTriggers(),          // doctrine determinations of record (D1)
    Findings:   candidateAuditFindings(rt)       // WS-E-3 base estate (per-candidate)
              ++ reEvaluationDriftFindings(rt.reg) // doctrine-drift of the runtime registry
}
```

The base `candidateAuditFindings` estate already includes the WS-E-4 per-candidate nomination audit: rule `WS-E4-A1` appends `nominationFindings(c)` for every candidate, so nomination conformance is part of the audit by construction (D4 pack's single determination of record — audit and replay cannot disagree).

## 2. Finding classes

| Class | Source | Rules seen under |
|---|---|---|
| `ARCHITECTURE_DEFECT` | governance-outcome state on a candidate (`RC-3`); runtime-registry doctrine drift (routing re-authorisation `WS-E4-T1`, permission undershoot `WS-E4-P1`) | AC-E4-9 |
| `CONFORMANCE_DEFECT` | lineage floor (`RL-1`); replay non-reproduction (`WS-E3-R1`); dispatch cross-reference (`WS-E3-A1`); duplicate identity (`AC-E3-9`); nomination violations (`WS-E4-T1`, `WS-E4-P1`, `WS-E4-C1`) | WS-E4-A1 |

Findings that block acceptance are returned by `Defects()` (all non-disclosed findings); `Disclosures()` returns declared scope disclosures. A clean runtime reports `Candidates: N`, `Defects() == []`.

## 3. Doctrine-drift audit (AC-E4-9)

`reEvaluationDriftFindings(reg)` compares the runtime registry against the doctrine determinations of record for **every commissioned permitted trigger** (RE-1..RE-4):

- **Routing divergence** — the runtime routes a trigger's signal type to a different family, or to none: `ARCHITECTURE_DEFECT` under `WS-E4-T1` (*"a custom registry cannot re-authorise doctrine routing"*).
- **Permission undershoot** — the runtime family prohibits Candidate outcomes: `ARCHITECTURE_DEFECT` under `WS-E4-P1` (*"doctrine permission of record undershot"*).

Drift is recorded at audit/verification as an architecture defect **in addition to** runtime refusal at production/registration — detection does not depend on a triggering dispatch.

## 4. Test evidence (D5-relevant)

| Test | Audit property | Result |
|---|---|---|
| `TestRATE4G5AuditReconstructsHistory` | post-dispatch audit: `Candidates == 1`, zero defects; a corrupted nomination is surfaced as a `CONFORMANCE_DEFECT` under `WS-E4-A1` | PASS |
| `TestRATE4I4AuditCandidate` | RE-3 candidate with observed confidence audits clean: `Candidates == 1`, `Defects() == []` | PASS |
| `TestRATE4DriftRoutingReauthorisationRefused` | drift registry yields an `ARCHITECTURE_DEFECT` under `WS-E4-T1` at verification/audit | PASS |
| `TestRATE4DriftPermissionUndershootRefused` | undershoot registry yields `ARCHITECTURE_DEFECT` findings under `WS-E4-P1` | PASS |
| `TestRATE4GuardPlainWSER3CandidacyCoexists` | plain candidacy produces no nomination findings — the WS-E-3 estate remains outside the re-evaluation findings surface | PASS |

## 5. What the audit proves

The report demonstrates AC-E4-5 (audit operational) and Gate B (candidate integrity: lineage, attribution and replay preserved — the audit re-runs `ReplayCandidate` per candidate, so any non-reproducing record is a finding). Every re-evaluation candidate is auditable through persisted lineage and deterministic reconstruction, with no behavioural execution and no governance participation.

*End of WS-E-4-D5.*
