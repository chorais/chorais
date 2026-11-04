# M5-T1 Tranche DECOR

> Authoritative programme record — promoted from `.fugue/state/fm-m5/tranche-decor.md`
> (working-state staging copy) at opening, 2026-11-03.

Status: ACTIVE
DECOR anchor: DECOR-FM-M5.T1 (M5-T1 Tranche Activation) — activated 2026-11-03 by the programme authority (user) under the FM-M5-T1 Opening Commission (Status: Authorised)
Charter provenance: TIER-3 (user-supplied FM-M5-T1 Opening Commission; session-log.md serves as charter-of-record)

## Governance Rulings (recorded at activation, binding)

| # | Ruling | Content |
|---|---|---|
| R1 | ADR-GOV evidence-only | ADR-GOV shall not be transitioned, reclassified or altered in any way; no authority is derived from it; no ADR-GOV-0106 evaluation; no ADR-GOV successor scope (commission Inputs §Per IC-2; Charter §6 IC-2) |
| R2 | No programme governance | M5-T1 evaluates lifecycle capability only; no programme governance, portfolio governance, funding models or ownership models are created; existing governance is not modified (commission Explicit Non-Goals; Charter §6 IC-3, §4.2) |
| R3 | State-domain exclusivity | M5-T1 working state resides exclusively in `.fugue/state/fm-m5/`; no mutation of `.fugue/state/` root files, `.fugue/state/adr-gov/`, `.fugue/state/ecos-readiness/` or `.fugue/state/fm-29-validation/` (commission; Charter §6 IC-1) |
| R4 | Three-outcome discipline | At M5-D3 exactly one of ADOPT / PARTIALLY ADOPT / REJECT shall be rendered; no outcome is assumed; all three outcomes constitute successful tranche completion; M5-D2 and M5-D4 expected-absence under REJECT is valid (commission Decision Outcomes AO-01…03; Deliverables; Completion Model §2 PO-2/PO-4) |
| R5 | Evidence discipline for lifecycle claims | No lifecycle transition, state or artefact shall be adopted without evidence; observed/inferred/analytical/not-observed classifications maintained; the smallest sufficient extension is preferred (commission Objectives TO-06, EA-07; Charter §10 "Lifecycle Extension, not Governance Expansion"; IC-5 ratification pattern) |

## Mandate and Scope

Mandate (commission Action Type: Lifecycle Extension Evaluation): determine whether Fugue requires a lifecycle extension supporting DORMANT, REACTIVATED and RETIRED programme states and associated lifecycle artefacts, remaining capable of concluding ADOPT, PARTIALLY ADOPT or REJECT based upon evidence.

Scope (commission Objectives TO-01…TO-07): dormancy evidence assessment (TO-01, attention: ADR-GOV, Programme Close, Inter-Tranche, State Preservation); reactivation assessment — state vs transition vs authority act vs lifecycle record (TO-02); retirement distinctness from DORMANT and PROGRAMME CLOSED (TO-03); queryability — minimum information answering where-are-we / why-stopped / can-restart / what-remains / what-governs / last-decision without replay (TO-04); lifecycle artefact assessment — PROGRAMME-DORMANCY-01, PROGRAMME-RESTART-01, minimum content only (TO-05); state transition assessment across ACTIVE / INTER-TRANCHE / DORMANT / REACTIVATED / RETIRED if evidence-supported (TO-06); agent query support without historical reconstruction (TO-07).

Core assessment questions EA-01…EA-07 (commission) govern the evaluation; EA-07 requires the smallest lifecycle extension capable of solving the observed problem.

## Programme Alignment

Supported Programme Outcomes

- PO-1 (evidence assessment) → M5-D1
- PO-2 (lifecycle extension draft, conditional) → M5-D2
- PO-3 (authority determination) → M5-D3
- PO-4 (implementation guidance, conditional) → M5-D4

Programme Acceptance Criteria Supported

- AC-1…AC-7 (Completion Model §3) — including AC-5 (ADR-GOV consumed only as evidence), AC-6 (single-tranche completion), AC-7 (no governance expansion)

Inherited Programme Obligations

- None inherited (Debt Register §1–2: INHERITED DEBT: NONE; Inputs Report §2) — carry-in populations are consumed by reference, not owned (Debt Register §3)

Relevant Programme Constraints

- IC-1 state-domain exclusivity; IC-2 ADR-GOV evidence-only; IC-3 no programme governance; IC-4 protected areas (fugue-config.yaml §protected L106–122); IC-5 ratification pattern for methodology changes (Charter §6)

### Non-Goals

- Do not modify or transition ADR-GOV
- Do not evaluate ADR-GOV-0106
- Do not create programme governance, portfolio governance, funding models or ownership models
- Do not modify existing governance
- Do not resolve any ADR-GOV open question or alter any IC-A…IC-E status

## Routed DECOR Items

| Source (predecessor ref + locator) | Item | Destination | Disposition |
|---|---|---|---|
| — | None — M5-T1 is FM-M5's first tranche; no predecessor DECOR exists | — | — |

Carry-in populations (Debt Register §3) are consumed by reference as evidence, not routed work: 39 ACTIVE ADR-GOV questions; IC-A…IC-E (IC-D Expanded But Thin); ADR-GOV-0106 deferred territory (REQUIRE ADDITIONAL EVIDENCE, DG-04); accepted governance corpus 0101–0105.

## Inherited Constraints and Standing Pauses

- IC-1…IC-5 (Charter §6; restated as rulings R1–R3 where binding on this tranche)
- ADR-RX-01 standing pause — in force, does not name M5-T1, not lifted, carried (`.fugue/state/programme-close-report.md` L50)
- Post-closure cluster execution/activation authority — ungranted, carried (`.fugue/state/prior-tranche.md` §Standing Pauses)
- Protected areas: `archive/` always protected; `docs/architecture/`, `docs/design/`, `docs/adr/` approval-gated (IC-4) — M5-T1 does not expect to modify them

## Exit Expectations

Closure/ratification will require:

- M5-D1 evidence assessment complete, every claim classified and cited against the evidence population (PC-1)
- Exactly one authority outcome rendered at M5-D3: ADOPT / PARTIALLY ADOPT / REJECT (PC-3; SC-07)
- Conditional deliverables either present or recorded as expected-absent with rationale (PC-2, PC-4)
- SC-01…SC-07 satisfied: dormancy, reactivation, retirement and queryability assessed; no programme governance created; single-tranche execution viable; exactly one authority outcome
- Boundary verification: no ADR-GOV mutation, no out-of-domain state mutation, no §4.2 territory entered (PC-5)
- Carry-forward integrity: any deferred territory, open design question or lesson recorded with ownership and destination at reconciliation/closure

---

End of Tranche DECOR — DECOR-FM-M5.T1