# Tranche Open Report — DEMO-AL:2 Narrative Alignment

**Programme:** DEMO-ALIGNMENT
**Executed:** 2026-11-24 via `fugue-tranche-open` v1.9
**Opening authority:** AD-DEMO-AL1-CLOSURE-01 §7 (FM-M7 compression — verbatim: "DEMO-AL:2 IS HEREBY OPENED upon closure of DEMO-AL:1… No additional opening determination is required")

---

## 1. Summary of the Transition

DEMO-ALIGNMENT transitioned from inter-tranche state (DEMO-AL:1 CLOSED) to
active-tranche state (DEMO-AL:2 Narrative Alignment ACTIVE). Authoritative
working state, five-section tranche DECOR, and promoted opening records were
created. No product implementation was authorised or performed — this is a
governance operation only.

## 2. Evidence Sources Examined (priority-ordered, with locators)

| # | Source | Locator | Use |
|---|---|---|---|
| 1 | `AUTHORITY-DEMO-AL1-CLOSURE-01.md` | §5 (closure), §6 (successor authority), §7 (opening grant) | A2 verbatim; predecessor closure |
| 2 | `DEMO-AL-1/closure-record.md`, `closure-authority-record.md`, `TRANCHE_CLOSURE_REPORT.md` | full records | Predecessor closure evidence (2.3) |
| 3 | `DEMO-AL-1/SUCCESSOR_TRANCHE_CHARTER.md` | §1–§6 (DRAFT / NOT APPROVED) | TIER-1 charter consumption (2.4) |
| 4 | `DEMO-AL-1/SUCCESSOR_INPUTS.md` | SI-1…SI-12 | Routed items, obligations, constraints |
| 5 | `DEMO-AL-1/preserved state/active-tranche.md` (at `DEMO-AL-1/state/`) | §Authority Grants, §Authority Context, §Personnel | A1 precedent; FM-M3 context; personnel/mode carry |
| 6 | `.fugue/state/DEMO-ALIGNMENT/tranche-map.md` | AL:1 `[x] CLOSED`, AL:2 `[>] OPENED` rows | Inter-tranche state (2.1); topology |
| 7 | `.fugue/state/DEMO-ALIGNMENT/prior-tranche.md` | full record | Inter-tranche continuity; B1–B9; deferred items |
| 8 | `../history/DEMO-ALIGNMENT/programme-charter.md` | Programme Intent; O-1…O-6; DA-P1–P4; §Major Constraints | Mandate validation against programme purpose (2.4) |
| 9 | `../history/DEMO-ALIGNMENT/programme-map.md` | §Expected Tranche Topology AL:2 row; §Recorded Progression | Topology agreement (2.1); variance (see §6) |
| 10 | `../history/DEMO-ALIGNMENT/programme-debt-register.md` | §B (B1–B9); §C C11 | Standing pauses (2.6); entry debt (R-4) |
| 11 | `.fugue/state/DEMO-ALIGNMENT/programme-inputs.md` | §Inherited Successor Inputs | Narrative artefact scope (E-4) |
| 12 | `.fugue/programmes/INDEX.md` | OPEN · ACTIVE-TRANCHE row | Registry consult (2.0 note) — agrees with observed state |
| 13 | `fugue-governance/SKILL.md` + `fugue-governance/decor-model.md` | v1.0 §3/§9 | Five-section DECOR conformance |
| 14 | `fugue-config.yaml` | `protected:`, conventions | Protected areas; record locations |

## 3. Charter Provenance Tier

**TIER-1** — `DEMO-AL-1/SUCCESSOR_TRANCHE_CHARTER.md`, produced by the
predecessor's closure (Phase 9), Status: DRAFT, Authority: NOT APPROVED
(verified — no contradiction; charter itself states it never substitutes for
the recorded opening authority). Opening records govern where they differ; no
differences of substance were found between charter mandate and the opening
authority act's purpose statement.

## 4. Preconditions Disposition (five-state)

| # | Precondition | State | Evidence / Resolution |
|---|---|---|---|
| 1 | Predecessor DEMO-AL:1 closed under recorded authority | MET | determination §5; closure-record.md; TRANCHE_CLOSURE_REPORT.md |
| 2 | Opening authorisation captured verbatim | MET | A2 (determination §7, verbatim) |
| 3 | Tranche identity documented in programme topology | MET | programme-map AL:2 row; tranche-map AL:2 row |
| 4 | No active-tranche conflict | MET | no `active-tranche.md` existed prior to opening |

**Charter §6 open questions** — classified as in-tranche authority questions,
not entry preconditions (documentary basis: charter position note "Where this
draft charter and the opening records differ, the opening records govern";
determination §7 defines the mandate without preconditions). Recorded and
queued: Q1 beat-inventory methodology (first work item, ratification-gated);
Q2 C11 twin remove/archive/rewrite (audit presents recommendation; authority
decides); Q3 C9 destination confirmation (DEMO-AL:4 intake per SI-7; flagged
for authority confirmation).

## 5. Authority Grants (verbatim)

**A1 — Standing-pause lift(s):** None required. No standing pause names
DEMO-AL:2 or tranche-opening; B1–B9 carried forward unlifted (prior-tranche.md
§Standing pauses; debt register §B).

**A2 — Opening authorisation:** verbatim determination §7 (recorded in full in
`active-tranche.md`, `session-log.md` §5).

**A3 — Per-precondition decisions:** None required; no binding entry
precondition is non-MET. Charter §6 items dispositioned as in-tranche authority
questions (see §4).

## 6. Contradictions and Variances Surfaced

1. **`startup-report.md` absent** from `.fugue/state/` — session-scoped
   artefact retired during DEMO-AL:1 closure Phases 2–15. Not treated as a
   contradiction: the inter-tranche evidence base is fresh and complete
   (closure record set + tranche-map + prior-tranche, all dated 2026-11-24).
   Recorded as a variance; startup-state confidence signal not applied.
2. **`programme-map.md` §Recorded Progression stale** — still reads "No
   tranches opened yet" while `tranche-map.md` and the closure record set show
   AL:1 CLOSED / AL:2 OPENED. Observed state wins (derived-state rule);
   programme-map refresh proposed to authority, not self-healed.
3. No tranche, programme, architectural, or historical contradictions detected
   otherwise. Registry row (INDEX.md) agrees with observed state.

## 7. Confidence Score

**65 (MEDIUM).** Arithmetic: TIER-1 charter +15; explicit predecessor closure +
ratification evidence +15; verbatim grants complete (A2 verbatim, A1/A3
none-required with documentary basis) +10; precondition queue fully resolved
with evidence +15; consistent lineage (charter ↔ determination ↔ map) +10.
Startup-state agreement signal not applied (variance §6.1). Decoupling rule:
lawfulness fully satisfied independent of score; no hard-stop condition fired.

## 8. Artefacts Created

**Working state (`.fugue/state/DEMO-ALIGNMENT/`):**
- `active-tranche.md` — authoritative Priority-1 marker (created)
- `tranche-decor.md` — five-section DECOR staging copy (created)
- `tranche-open-report.md` — this report (created)
- `tranche-map.md` — AL:2 row updated with DECOR anchor + completion (edited)

**Programme records (`.fugue/history/DEMO-ALIGNMENT/DEMO-AL-2/`):**
- `session-log.md` — §1–§5 opening record (created)
- `DECOR.md` — promoted DECOR, Status: ACTIVE (created)
- `TRANCHE_OPEN_SUMMARY.md` — executive summary, non-authoritative (created)

**Results:**
- `tests/results/DEMO-ALIGNMENT/DEMO-AL-2/` (created, empty)

**Untouched:** all DEMO-AL:1 records (post-closure protected); `archive/`;
`docs/adr|design|architecture/`; `chorais/web/static`; `presence/`; all source
code and tests.

## 9. Open Items Carried Into the Tranche

- Q1 beat-inventory methodology — first work item, ratification-gated.
- Q2 C11 twin disposition — audit recommendation → authority decision.
- Q3 C9 destination confirmation — DEMO-AL:4 intake; authority confirmation
  flagged (reconciliation-report §7).
- Programme-map refresh proposal (variance §6.2).
