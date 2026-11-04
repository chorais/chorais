# ADR-SKILLS Tranche Map

## ADR Capability Suite Design and Implementation

---

# Document Metadata

| Field | Value |
|---------|---------|
| Programme | ADR-SKILLS |
| Document Type | Working State — Tranche Map (operational artefact) |
| Status | EXPECTATION — NOT A BINDING PLAN |
| Derived From | `.fugue/history/governance/ADR-SKILLS/programme-map.md` |
| Stage | Programme Inter-Tranche — AS-T2 CLOSED (2026-11-04, AS-T2-CLOSE-01); AS-T1 CLOSED; no active tranche |
| Classification | Operational |
| Discipline | Governance |
| Date | 2026-11-04 |

---

# 1. Map Status

This map is an operational expectation of ADR-SKILLS tranche topology. It is not a completion artefact and not an authorisation. It may evolve during programme execution through recorded authority.

At programme open, no tranche was opened or authorised and both expected tranches were UNOPENED. AS-T1 opened under its own authorised opening commission and **closed 2026-11-04** under AS-T1-CLOSE-01 (closure record: `.fugue/history/governance/ADR-SKILLS/AS-T1/AS-T1-CLOSE-01-closure-record.md`; reconciliation/ratification: `AS-T1-RC1-reconciliation-and-closure.md`). AS-T2 opened 2026-11-04 under its own authorised opening commission (Status: AUTHORISED — "Proceed with AS-T2"), DECOR-ADR-SKILLS.T2, and **closed 2026-11-04** under AS-T2-CLOSE-01 following AS-T2-RC1 reconciliation (DETERMINATION = CLOSE AS-T2, accepted by the Programme Authority).

# 2. Expected Topology

```text
ADR-SKILLS
  ├── [x] AS-T1   Design & Specification — OPENED 2026-11-04 (DECOR-ADR-SKILLS.T1); CLOSED 2026-11-04 (AS-T1-CLOSE-01)
  │               expected deliverables:
  │                 ADR-SKILLS-D1    ADR Skill Architecture
  │                 ADR-SKILLS-D2    ADR Capability Specification (8 capabilities)
  │                 ADR-SKILLS-D3    ADR Quality and DECOR Methodology (Q-01…Q-10)
  │                 ADR-SKILLS-D3A   DECOR Evaluation Framework (Q-11)
  │                 ADR-SKILLS-D4    File and Skill Mapping
  │                 ADR-SKILLS-D5    Implementation Plan
  └── [x] AS-T2   Implementation — execute the D5 plan; deliver the project-local
                  skill suite; demonstrate SC-01…SC-07 and AC-1…AC-7
                  (OPENED 2026-11-04, DECOR-ADR-SKILLS.T2; CLOSED 2026-11-04, AS-T2-CLOSE-01)
```

Opening records: AS-T1 opened 2026-11-04 under the AS-T1 Opening Commission (Status:
AUTHORISED) and CLOSED 2026-11-04 (AS-T1-CLOSE-01) — authoritative records:
`.fugue/history/governance/ADR-SKILLS/AS-T1/`. AS-T2 opened 2026-11-04 under the
AS-T2 Opening Commission (Status: AUTHORISED) — authoritative records:
`.fugue/history/governance/ADR-SKILLS/AS-T2/` (session-log.md, DECOR.md,
TRANCHE_OPEN_SUMMARY.md). Working-state marker:
`.fugue/state/adr-skills/active-tranche.md` (Status: **CLOSED**, AS-T2, per AS-T2-CLOSE-01 CA-1).
Open report:
`.fugue/state/adr-skills/tranche-open-report.md` (now the AS-T2 report; the AS-T1
working-state copy it superseded is by-reference legible through the AS-T1 records).

Closure records: AS-T1 closed 2026-11-04 under AS-T1-CLOSE-01 following
AS-T1-RC1 (reconciliation clean; all ratification items dispositioned;
AS-T2 readiness YES; D4 RATIFIED AS AMENDED). FM-M6 recorded as a future
concern (`.fugue/future/FM-M6-CANDIDATE-project-scope-future-concern.md`).
AS-T2 closed 2026-11-04 under AS-T2-CLOSE-01 following AS-T2-RC1
(`.fugue/history/governance/ADR-SKILLS/AS-T2/AS-T2-RC1-reconciliation-and-closure.md`):
8/8 capabilities implemented, SC-01…SC-07 validation PASS, authority/repository
boundaries verified held, RQ-08 dispositioned (CAND-0107/0108 archived as
validation evidence under `…/AS-T2/validation/`), pipeline readiness YES.
Closure record: `.fugue/history/governance/ADR-SKILLS/AS-T2/AS-T2-CLOSE-01-closure-record.md`.
No active tranche remains; the next ADR-SKILLS tranche opens only under its
own authorised commission. Next authorised direction: Return to ECOS.

# 3. Topology Notes

| Tranche | Conditionality |
|---|---|
| AS-T1 | Expected first tranche. Opens only under its own authorised opening commission (TIER-3 charter expected, per the FM-M5/ADR-GOV commission-driven pattern) |
| AS-T2 | Conditional at programme open. Resolved: AS-T1 was design-only by its own constraint IC-5, so implementation was necessarily not performed within AS-T1; the condition therefore holds and AS-T2 was opened under its own authorised commission (2026-11-04) |

# 4. Constraints Binding Any Tranche Execution

Charter constraints IC-1 … IC-7 apply in full to any ADR-SKILLS tranche. In particular:

- Working state remains exclusively `.fugue/state/adr-skills/` (IC-1)
- ADR-GOV is dependency only — OPEN · DORMANT, never transitioned, never mutated, never evaluated for 0106; no PROGRAMME-RESTART-01; no ADR-GOV-T5 (IC-2)
- ADR-SKILLS is not a sub-programme or tranche of ADR-GOV (IC-3)
- No governance frameworks created; ADR-GOV and FM-M5 not modified (IC-4)
- Accepted governance consumed by reference only (IC-5)
- Project-local skills only; global promotion is a separate authority act (IC-6)
- Protected areas respected; `docs/adr/` is approval-required (IC-7)

---

End of ADR-SKILLS Tranche Map