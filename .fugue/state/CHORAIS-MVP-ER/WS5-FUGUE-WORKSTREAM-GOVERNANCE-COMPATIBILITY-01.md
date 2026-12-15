# WS5-FUGUE-WORKSTREAM-GOVERNANCE-COMPATIBILITY-01.md

Governance compatibility report required by AUTHORITY-CHORAIS-MVP-ER-01-D-ACT-1-ACCEPTANCE-AND-WORKSTREAM-GOVERNANCE-DETERMINATION-01 §10
Authority: figurativelycthulhu · Executor: Zed · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01
Date: 2026-12-15 · Status: REPORT ONLY — DOES NOT OPEN WS-5 (disposition §10)
Record class: Working State (`.fugue/state/CHORAIS-MVP-ER/`) — staging artefact awaiting Authority disposition. This report deliberately avoids creating any new `.fugue/work/` population, per disposition §5.

---

## 0. Required Determination (disposition §6)

**B. SUPPORTED WITH CONDITIONS.**

Existing Fugue governance provides a compliant workstream-recording pathway outside `.fugue/work/` — the tranche session log, the Working-State tranche record, and repository conventions — but three bounded conditions apply (§8 below), each requiring confirmation or bounded clarification, and none of which is a governance veto (no rule forces `.fugue/work/`; no proposed alternative is prohibited).

---

## 1. Mandatory Inspection Record (disposition §6, WG-04)

| Inspected source | Location | Relevant finding |
|---|---|---|
| Fugue Governance Core | `.agents/skills/fugue-governance/SKILL.md` | §7 History Root (resolution rule: config canonical path → `.fugue/history/`); §8 Record-Class Model — five classes; **Working State is defined as `.fugue/state/`**; Promotion is the one-way Working State → Programme Records act |
| Fugue Work Model | `.agents/skills/fugue-governance/work-model.md` | **Binding**: "Implementation narrative belongs to the tranche session log"; "Work Unit creation, state transitions, authority changes, reconciliation outcomes, and material governance observations must be recorded in the owning tranche session log" (L77–80) |
| Execution model | `.agents/skills/fugue-governance/execution-model.md` | Session logs are reconstruction artefacts of evidence discipline, not implementation journals (L354, L364) |
| Tranche lifecycle | `.agents/skills/fugue-tranche-open/SKILL.md` | Record locations: Programme records `history root/<BRANCH_NAME>/<TRANCHE_ID>/`; opening session log `<above>/session-log.md`; binding session-log placement/anti-bleed rule (L574–586) |
| Fugue config | `.fugue/fugue-config.yaml` | `tranche_based_execution: true`; `session_logging: true`; `test_results_path: tests/results/<BRANCH_NAME>/<TRANCHE_ID>`; `design_directory: docs/design` (approval-required); **history exception**: "Items that are recorded outputs of an open tranche (session logs, DECOR files, etc.) are mutable while that tranche is open" |
| PWA surface rules | `.fugue/work/README.md` (established by ADR-SKILLS AS-T2-D1, 2026-11-04, implementing ratified AS-T1 D5-4 rules PWA-1..PWA-8) | `.fugue/work/` is the transient stratum between Project Artefacts and Programme Working State: "in-flight, project-scoped work products awaiting disposition by an external authority"; project-owned (PWA-2), not programme state (PWA-3), discovered by direct read (PWA-5), dispositioned only by explicit external authority (PWA-6/CR-05), no record-class amendment (PWA-8) |
| Workstream commissioning process | Programme history instruments + Governance Core authority rules | Workstream commissioning occurs via Authority instruments recorded in programme history; implementation proceeds only under an open, active tranche (R-17-4 serial commissioning) |
| Record-class conventions in practice | `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` | Tranche node contains commission-named children incl. `workstreams/{WS-1,WS-3,WS-4}/` (D-ACT-1 tranche-grouped layout), `assessment/`, `audit/`, `preimplementation/`; **no session-log.md exists for this tranche** |
| Tranche state mechanism | `.fugue/state/CHORAIS-MVP-ER/active-tranche.md`, `tranche-map.md`, `programme-open-record.md` | Active-tranche record is the live Working-State position marker, updated additively |
| FCQR / future concerns | `.fugue/future/fcqr/` | Established future-concern process location |
| ADR lifecycle | `docs/adr/` (corpus) + `.fugue/work/adr-candidates/` (candidates, CM-1..CM-5) | Both pre-established; untouched by this report |
| Historical-preservation rules | D-ACT-1 execution record + Governance Core §8 | Preserve → Verify → Map → Assess Retirement → Retire Only When Eligible (accepted bounded precedent) |

## 2. The Authoritative Workstream Lifecycle

Per the Work Model (binding) and tranche lifecycle:

1. **Commissioning**: Authority instrument issued and recorded in programme history.
2. **Implementation**: under the open tranche; implementation belongs to the codebase; narrative belongs to the tranche session log.
3. **Evidence**: work-unit creation, state transitions, authority changes, reconciliation outcomes and material governance observations recorded in the session log; evidence artefacts referenced by `path + locator`.
4. **Reconciliation**: `fugue-reconcile` consumes the tranche's recorded outputs (session log, DECOR, evidence).
5. **Closure**: tranche closure converts the tranche's programme records to protected (Ratified Records).

## 3. Permitted Working-Record Location

For WS-5, without any default `.fugue/work/` population:

- **Tranche session log** (primary): `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/session-log.md` — a recorded output of the open tranche, mutable while CHORAIS-MVP-ER-01 remains open (fugue-config history exception). This is the Work Model's designated location for implementation narrative and governance observations.
- **Active tranche state** (position marker): `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` — additive sections, as practised throughout this tranche.
- **Repository conventions**: code changes in the codebase; test results under `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/`; design material under `docs/design/` (approval-required per config).
- **Working-State staging**: `.fugue/state/CHORAIS-MVP-ER/` for governance working documents awaiting disposition (this report demonstrates the pattern).

## 4. Permitted Evidence-Record Location

- Session log narrative + `path + locator` citations to evidence artefacts (Work Model anti-bleed rule: cite, never duplicate).
- Test results: `tests/results/<BRANCH_NAME>/<TRANCHE_ID>` (config convention).
- Large evidence packages: see condition C-2 — either a repo convention location or an Authority-named working surface.

## 5. Applicable Tranche-State Update Mechanism

`.fugue/state/CHORAIS-MVP-ER/active-tranche.md` — additive, attributable sections per WS-5 milestone; `tranche-map.md` unchanged unless lifecycle events require it. Programme history records every Authority instrument verbatim as issued.

## 6. Historical-Preservation Pathway

The accepted D-ACT-1 pattern (Preserve → Verify → Map → Assess Retirement → Retire Only When Eligible) applies to WS-5 completion evidence, executed under a future Authority act per disposition §5.1 (no automatic archival). Evidence produced in tranche-record locations (session log, tranche-node children) is already in Programme Records and requires no later relocation; this is the principal advantage of the non-`work/` pathway: **evidence is born in its historical location while the tranche is open.**

## 7. ADR, FCQR and XM8 Treatment

- **ADR**: unchanged — corpus `docs/adr/` (approval-gated); candidates `.fugue/work/adr-candidates/` (pre-established PWA occupant; CM-1..CM-5; permitted as an express existing surface, not a new population).
- **FCQR**: unchanged — `.fugue/future/fcqr/` process; no concern closed or reassigned by workstream completion.
- **XM8**: unchanged — existing preservation lifecycle; freeze/re-freeze requires its own Authority act.

## 8. Conditions Returned for Bounded Clarification (C determination)

**C-1 — Session-log adoption for an already-open tranche.** The Work Model bindingly assigns implementation narrative to the tranche session log, but CHORAIS-MVP-ER-01 has no session log: MVP practice to date has used additive `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` sections (Working State) plus `.fugue/work/` commission dirs (now dispositioned). Starting `session-log.md` inside the existing open tranche node is permitted (config history exception; anti-bleed rule satisfied) but is a recording-practice change for this tranche mid-flight. **Requested clarification**: Authority to confirm whether WS-5 recording adopts the session-log pathway (governance-preferred) or continues the active-tranche.md pattern (established practice). Either is compliant; the session-log pathway is the Work Model's authoritative mechanism and the historical-preservation-optimal choice.

**C-2 — Substantial in-flight commission artefacts.** Where WS-5 produces evidence packages exceeding session-log narrative (design documents, execution records, digests), the compliant homes are repo convention locations (`docs/design/` approval-gated, `tests/results/…`) or — where the artefact is genuinely a project-scoped in-flight product awaiting disposition — the pre-established PWA surface semantics. Under disposition §5, creating a WS-5 commission directory in `.fugue/work/` is permitted only where the Authority-issued WS-5 commission expressly names the working surface (§5.1 exception d/e). **No WS-5 working surface is assumed by this report.**

**C-3 — Evidence-location consistency with reconciliation.** `fugue-reconcile` consumes tranche recorded outputs; any WS-5 evidence placed outside tranche-record locations must be discoverable via the session log's `path + locator` citations so reconciliation and later preservation remain traceable (WG-08). This is a control requirement, not a conflict.

## 9. Governance Veto (disposition §7)

**No veto triggered.** No Fugue rule requires `.fugue/work/` for workstream recording (the PWA surface is a permissive stratum, not a lifecycle requirement — PWA-3 explicitly keeps the tranche lifecycle unaffected by that surface), and no rule prohibits the session-log/tranche-state pathway. No new record class, directory hierarchy or lifecycle has been invented (WG-07): every location cited above is pre-existing and governance-established.

## 10. Acceptance Criteria Disposition

| ID | Status | Note |
|---|---|---|
| WG-01 | PASS | D-ACT-1 accepted per disposition §2 (recorded in active-tranche record) |
| WG-02 | PASS | 25 held populations untouched |
| WG-03 | PASS | No additional retirement performed |
| WG-04 | PASS | Inspection table §1 |
| WG-05 | PASS | Pathway identified: session log + tranche state + repo conventions (§3–4) |
| WG-06 | PASS | No `.fugue/work/` population created by this report; use conditions recorded (§8 C-2) |
| WG-07 | PASS | Five Governance Core classes + pre-established PWA surface only |
| WG-08 | PASS | Preservation pathway §6; citation controls §8 C-3 |
| WG-09 | PASS | ADR/FCQR/XM8 treatment §7 |
| WG-10 | PASS | All thirteen standing pauses respected; no pause touched |
| WG-11 | PASS | No ECOS-F state touched |
| WG-12 | PASS | No veto; three bounded conditions returned (§8) |

## 11. Boundary

This report does not open WS-5, grant implementation authority, or modify any programme record. WS-5 remains NOT OPENED pending its separate commission. The three §8 conditions are returned as the smallest corrective decision inputs for the Authority.
