# Programme Dormancy — ADR-GOV

> Authoritative Fugue working-state marker (Priority 1 evidence).
> Record type: PROGRAMME-DORMANCY-01. Live dormancy marker for ADR-GOV.
> Promoted copy: .fugue/history/governance/ADR-GOV/PROGRAMME-DORMANCY-01.md
> Created by dormancy act ADR-GOV-DORMANCY-01 (2026-11-03). This marker is a recording act:
> it creates no governance, resolves no questions, transfers no ownership,
> and mutates no programme population.

Status: DORMANT
State: OPEN · DORMANT
Programme: ADR-GOV
Dormancy act: ADR-GOV-DORMANCY-01
Date: 2026-11-03
Authority: ADR-GOV-DORMANCY-01 Programme Dormancy Authority Act (Status: Authorised; granted by the programme authority / Tech Lead, 2026-11-03)

## Reason for dormancy

ADR-GOV has completed four tranches of governance evaluation (ADR-GOV-T1…T4, all CLOSED). The accepted governance corpus (0101…0105) is sufficient for operational use, and the programme's remaining territory — ADR-GOV-0106 programme governance — stands at REQUIRE ADDITIONAL EVIDENCE (DG-04, rendered in T4-D4): the recorded evidence population supports no evaluation readiness, and no authorised or planned successor tranche exists. The programme is parked rather than closed because its governance, questions, concerns and deferred territory all remain live, owned and unresolved; dormancy preserves them unchanged by reference while removing the programme from the active discovery surface.

## Last tranche and last decision

Last tranche: ADR-GOV-T4 (closed 2026-11-03) — closure record: .fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md
Last decision: ADR-GOV-T4-CLOSURE-01 ENACTED (tranche closure; no successor tranche opened, chartered or implied) — with DG-04 rendered in T4-D4: ADR-GOV-0106 REQUIRE ADDITIONAL EVIDENCE — .fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-CLOSURE-01.md; .fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-Programme-Governance-Evidence-Assessment.md

## Governance position

Accepted governance in force: ADR-GOV-0101, ADR-GOV-0102, ADR-GOV-0103, ADR-GOV-0104, ADR-GOV-0105 (all STATUS = ACCEPTED GOVERNANCE) — consumed by reference:
.fugue/history/governance/ADR-GOV/ADR-GOV-T1/ADR-GOV-0101-AUTHORITY-01.md
.fugue/history/governance/ADR-GOV/ADR-GOV-T1/ADR-GOV-0102-AUTHORITY-01.md
.fugue/history/governance/ADR-GOV/ADR-GOV-T1/ADR-GOV-0103-AUTHORITY-01.md
.fugue/history/governance/ADR-GOV/ADR-GOV-T2/ADR-GOV-0105-AUTHORITY-01.md
.fugue/history/governance/ADR-GOV/ADR-GOV-T3/ADR-GOV-0104-AUTHORITY-01.md
Unchanged by this act.

## Unresolved populations (consumed by reference — unchanged by this act)

Active questions: 39 ACTIVE — 0101×9, 0102×9, 0103×8, 0104×5, 0105×8 (registers attached to the five authority acts above); OQ-T3-01…03 on the T3-D4 register — register references: ADR-GOV-T4-CLOSURE-01 §CF-A
Active concerns: IC-A (Carried), IC-B (Carried, zero instances), IC-C (Carried), IC-D (Expanded But Thin), IC-E (Carried) — ADR-GOV-T4-CLOSURE-01 §CF-B
Deferred territory: ADR-GOV-0106 — Status REQUIRE ADDITIONAL EVIDENCE (DG-04); D11 conditional-approval conditions undischarged — ADR-GOV-T4-CLOSURE-01 §CF-C
Residual risks / irregularities: six ADR-GOV-0104 residual risks (structural singularity exposure; reflexive population; condition-lifecycle gap OQ-0104-01; boundary pressure toward 0106 OQ-0104-02; continuity asymmetry IC-A; register growth) — ADR-GOV-0104-AUTHORITY-01 §6; irregularities IR-6, IR-T4-1 (informational) — ADR-GOV-T4-CLOSURE-01 §CF-D/§CF-E

## Restart conditions (all checkable against recorded state)

R1  Materially new programme-governance evidence relative to the T4-D4 evidence position — observed behaviour in any deficit class recorded by .fugue/history/governance/ADR-GOV/ADR-GOV-T4/ADR-GOV-T4-Programme-Governance-Evidence-Assessment.md (variation/exception in the cycle shape, authority contention, a governance act acting upon between-cycle state, a living-programme closure instance) or a changed readiness determination for ADR-GOV-0106 — checkable against subsequent Fugue programme closure/inter-tranche records
R2  Authority-directed reopening — a recorded Tech Lead authority act directing ADR-GOV restart (for example to commission an ADR-GOV-0106 evaluation or successor governance work), which itself cites this dormancy record and the restart condition(s) it satisfies

## Restart pathway

Restart requires an authority act consuming this record, citing which
restart condition(s) hold with evidence. The restart act restores
OPEN · INTER-TRANCHE (recorded as PROGRAMME-RESTART-<NN>); the existing
tranche-open machinery then operates unchanged. No direct
DORMANT → ACTIVE-TRANCHE transition exists.