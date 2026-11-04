# FM-M5 Programme Summary

## Programme Dormancy, Reactivation and State Queryability

---

# Identity

| Field | Value |
|---------|---------|
| Programme | FM-M5 |
| Name | Programme Dormancy, Reactivation and State Queryability |
| Type | Framework Lifecycle Extension |
| Execution Model | Single Tranche (M5-T1, CLOSED 2026-11-03) |
| Duration | 2026-11-03 → 2026-11-03 (single-day, single-tranche programme) |
| Final Status | **CLOSED · RETIRED** (FM-M5-PROGRAMME-CLOSE-01, 2026-11-03) |
| Working-State Domain (retired, held in place) | `.fugue/state/fm-m5/` |
| Historical Record | `.fugue/history/governance/FM-M5/` |

---

# Purpose

Determine whether Fugue required a first-class programme dormancy capability capable of preserving state, queryability, restartability and evidence continuity — without introducing programme governance — and, if supported, establish the minimum artefacts and lifecycle transitions required. Motivating evidence: ADR-GOV's post-T4 position (valid, restartable, governance/questions/concerns/territory retained, no authorised work), consumed strictly as evidence.

---

# Final Determination

**COMPLETE**

Rendered by FM-M5-PROGRAMME-CLOSE-01 (Programme Closure Act, Status: Authorised), consuming the determination record FM-M5-EVIDENCE-REVIEW-01 (determination **CAPABILITY VALIDATED**; §8: evidence-supported across discovery → design → adoption → application → consumption).

---

# Notable Outcomes

1. **Genuine lifecycle gap identified** (M5-D1; evidence register E1–E14) between OPEN · INTER-TRANCHE and programme retirement.
2. **Minimal capability designed** (M5-D2): one state, two transitions, two records; DP-1…DP-6.
3. **AO-02 PARTIALLY ADOPT** (M5-D3): DORMANT adopted; PROGRAMME-DORMANCY-01 and PROGRAMME-RESTART-01 adopted; restart destination INTER-TRANCHE (no DORMANT → ACTIVE edge, DP-3); D-1 dormancy prohibition adopted (DORMANT ≠ RETIRED); closure-time generation provision (DP-4) explicitly NOT adopted.
4. **Capability applied** to the project-local skill set (FM-M5-APPLICATION-01, AC-1…AC-7 PASS; fugue-governance v1.7, fugue-startup v1.3, fugue-tranche-open v1.8, fugue-reconcile v1.2; governance core §9 canonical templates) and extended with the programme registry discovery surface (FM-M5-APPLICATION-02, AC-1…AC-7 PASS; `.fugue/programmes/INDEX.md`).
5. **Capability consumed** live for the first time by ADR-GOV-DORMANCY-01 — ADR-GOV transitioned OPEN · INTER-TRANCHE → OPEN · DORMANT with C1–C4 + D-1 verified, additive-only state mutation, zero population change.
6. **Capability validated** (FM-M5-EVIDENCE-REVIEW-01): single-read queryability met exactly (zero template drift); registry solves programme discovery; all amended skills wired consistently; boundary discipline held without exception.
7. **Queryability objective resolved** (PF-02): a dormant programme answers "What were we doing? Why did we stop? Can it restart? What remains unresolved? What governance applies? What was the last decision?" from one file, by reference, without replaying programme history.

---

# Successor

**None Required.**

- CF-01 — ADR-GOV remains OPEN · DORMANT and continues under ADR-GOV authority.
- CF-02 — Global skill promotion remains a separate authority decision (project-local application stands).
- CF-03 — Future dormancy/restart consumers act through programme-specific authority acts; the capability exists independently of FM-M5.

Informational carry-forwards UF-1…UF-5 are dispositioned in the closure record (§6); none routes work to a successor programme.

---

# Archive Contents

Frozen operational state (byte-copies of `.fugue/state/fm-m5/` as of closure): `active-tranche.md`, `programme-inputs.md`, `programme-open-report.md`, `tranche-decor.md`, `tranche-map.md`, `tranche-open-report.md`, `tranche-reconcile-report.md`.

Programme definition (canonically located in the History Root since programme open; referenced, not duplicated): `programme-charter.md`, `programme-completion-model.md`, `programme-debt-register.md`, `programme-map.md`.

Programme history: `.fugue/history/governance/FM-M5/programme-history/programme-closure-record.md`; determination record `FM-M5-EVIDENCE-REVIEW-01.md`; tranche record set `M5-T1/`; application record sets `APPLICATION-01/`, `APPLICATION-02/`.

---

End of FM-M5 Programme Summary