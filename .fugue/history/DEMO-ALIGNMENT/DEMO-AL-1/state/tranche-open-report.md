# DEMO-ALIGNMENT — Tranche Open Report — DEMO-AL:1

**Generated:** 2026-11-24 (fugue-tranche-open v1.9)
**Transition:** OPEN · INTER-TRANCHE → OPEN · ACTIVE-TRANCHE (`DEMO-AL:1` Surface Alignment)

## Summary

DEMO-AL:1 (Surface Alignment), the first operational tranche of DEMO-ALIGNMENT, was opened
lawfully on 2026-11-24 under complete verbatim authority grants. The opening followed the
recorded A2 directive (2026-11-23, post-quality-review), with the former CAND-0146 execution
precondition satisfied by AD-DA-01. Charter provenance is TIER-2 (programme artefacts; no
successor charter exists — first tranche of a new programme). Governance rulings DA-R1 (AD-DA-02
admission rule mandatory) and DA-R2 (add → validate → burn-in → retire) were recorded at
activation and confirmed verbatim by authority. One state contradiction was surfaced and
remediated by explicit authority direction before activation (stale FM-M6 marker — see below).
The active tranche is now evidenced by the working-state marker and promoted opening records.

## Evidence Sources Examined (priority-ordered)

1. `.fugue/state/DEMO-ALIGNMENT/startup-report.md` + `initial-decor.md` (startup state,
   generated 2026-11-23/24, HIGH ~85)
2. `.fugue/history/DEMO-ALIGNMENT/` — programme-charter.md · programme-completion-model.md ·
   programme-map.md · programme-debt-register.md · AUTHORITY-AD-DA-01/02/03 ·
   AUTHORITY-PROGRAMME-OPEN-DEMO-ALIGNMENT.md
3. `.fugue/state/DEMO-ALIGNMENT/tranche-map.md` (pre-open state: DEMO-AL:1 NOT OPENED)
4. `.fugue/work/adr-candidates/` — CAND-0146 revision D1 + quality-review sidecar (PASS,
   45/50, DR-01 PASS, zero anti-patterns) + analysis package
5. `.fugue/state/fm-m6/active-tranche.md` + `.fugue/history/governance/FM-M6/FM-M6-T1/
   FM-M6-T1-CLOSURE-01.md` (contradiction investigation)
6. `.fugue/programmes/INDEX.md` (registry consult — no DEMO-ALIGNMENT row; derived-state
   discrepancy recorded, refresh proposed)
7. Absence checks: no `programme-dormancy.md`; no pre-existing DEMO-ALIGNMENT tranche records;
   no live `ACTIVE` marker in any working-state domain after remediation
8. Opening interview authority responses (2026-11-24, verbatim — A1/A2/A3, §1–§11)

## Charter Provenance

**TIER-2** — programme-charter.md (mandate, scope admission rule, principles) ·
programme-map.md (expected topology) · tranche-map.md (operational mandate/exit conditions) ·
AD-DA-03 (canonical tranche identifiers). No `SUCCESSOR_TRANCHE_CHARTER.md` exists; none is
expected — DEMO-AL:1 is the first tranche of a newly opened programme. No TIER-3 gap: mandate,
scope, non-goals, and preconditions all have documentary sources.

## Preconditions Disposition (five-state)

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| 1 | CAND-0146 quality review complete | MET | Quality-review sidecar — PASS, 45/50, DR-01 PASS, zero anti-patterns |
| 2 | CAND-0146 disposition before DEMO-AL:1 (former precondition) | MET (with authority act) | AD-DA-01 pre-promotion execution authority (`AUTHORITY-AD-DA-01-PRE-PROMOTION-EXECUTION.md`); confirmed by A2 grant |
| 3 | Opening authorisation captured verbatim | MET | A2 grant (interview §2, verbatim) |

No PENDING-DECISION / PAUSED / UNMET / UNKNOWN items remained at the end of Phase 3.

## Authority Grants (verbatim)

**A1** — "No additional pause authority required. Register Section B standing pauses remain in
force and are carried forward unmodified. ADR-RX-01 remains active. No standing pause currently
blocks DEMO-AL:1 opening."

**A2** — "FOLLOWING QUALITY REVIEW: OPEN DEMO-AL:1 WITHOUT FURTHER ARCHITECTURAL PREREQUISITES."
(2026-11-23) — with "Associated governing authority: AD-DA-01 Controlled Pre-Promotion
Execution Authority. This authority satisfies the former CAND-0146 execution prerequisite."

**A3** — "All currently known opening preconditions are satisfied. No further non-MET opening
conditions are identified."

Plus the Opening Authority Determination (verbatim, in session log §5): STATUS: AUTHORISED TO
OPEN · QUALITY REVIEW: PASS · CAND-0146: EXECUTION AUTHORISED · PROMOTION: DEFERRED ·
PRECONDITIONS: SATISFIED · TRANCHE ACTIVATION: APPROVED.

## Contradictions Surfaced

**One contradiction detected and resolved by authority direction:**

- **Stale FM-M6 active marker.** `.fugue/state/fm-m6/active-tranche.md` carried
  `Status: ACTIVE (2026-11-19)` while its own body recorded "Reconciliation: COMPLETE /
  Closure: EXECUTED" and `.fugue/history/governance/FM-M6/FM-M6-T1/FM-M6-T1-CLOSURE-01.md`
  §D-1 records FM-M6-T1 CLOSED · SUCCESSFUL (2026-11-19). Classified: stale working-state
  marker, not a live active tranche. Surfaced at the opening interview; authority ruled
  (§11): "The FM-M6 active marker is recognised as stale state. Closure evidence supersedes
  the active status line." Remediation executed 2026-11-24 per the preferred action — marker
  amended to CLOSED with reconciliation provenance. Provenance preserved; no live conflict
  remains.

**Registry discrepancy (reported, not self-healed):** `.fugue/programmes/INDEX.md` has no
DEMO-ALIGNMENT row. Registry is derived discovery state; observed state (complete
programme-open artefact set + active tranche) is correct. Refresh proposed at the next
registry-touching act (recorded as a non-mandatory DECOR Opportunity).

## Confidence Score

**50 (MEDIUM)** — governance-core banding; decoupling rule applies: lawfulness is fully
satisfied independent of score, and no hard-stop condition fires.

Basis (tranche-opening signal table): verbatim authority grants complete (+10); all entry
preconditions MET with evidence (+15); consistent lineage — programme charter ↔ authority
determinations ↔ tranche map ↔ opening records (+10); startup state agrees with repository
signals (+10); TIER-2 documentary substitute, no TIER-1 charter (−10). The predecessor-closure
signal is not applicable — DEMO-AL:1 is the first tranche of a new programme (evidenced
absence, documented as N/A with lineage evidence; not scored as missing evidence). The FM-M6
conflict was resolved before activation and is not carried as an open conflict.

Uncertainty classification: programme state KNOWN (programme-open artefacts + working state);
tranche identity KNOWN (user-confirmed, verbatim); charter provenance KNOWN (TIER-2, artefacts
cited); preconditions KNOWN (all MET with locators); authority KNOWN (verbatim grants);
DECOR routing INFERRED from documentary sources (debt register §C + CAND-0146 phase mapping,
confirmed by authority at interview §5–§7).

## Artefacts Created

**Working state:**
- `.fugue/state/DEMO-ALIGNMENT/active-tranche.md` (authoritative Priority-1 marker)
- `.fugue/state/DEMO-ALIGNMENT/tranche-decor.md` (staging copy)
- `.fugue/state/DEMO-ALIGNMENT/tranche-open-report.md` (this file)

**Promoted programme records (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-1/`):**
- `session-log.md` (authoritative opening record; verbatim grants; charter-of-record not
  required — TIER-2)
- `DECOR.md` (five-section tranche DECOR, Status: ACTIVE)
- `TRANCHE_OPEN_SUMMARY.md` (executive summary — informational, non-authoritative, FM-M1)

**Updated:**
- `.fugue/state/DEMO-ALIGNMENT/tranche-map.md` (DEMO-AL:1 → `[>]` OPENED 2026-11-24)

**Results directory:**
- `tests/results/DEMO-ALIGNMENT/DEMO-AL-1/` (created; empty — fixtures belong to work units)

**Remediated (authority-directed, separate user-directed operation):**
- `.fugue/state/fm-m6/active-tranche.md` (stale ACTIVE → CLOSED with provenance)

No other tranche's records were touched. No protected-area writes were performed.

---

*End of tranche-open report. Working-state artefact.*
