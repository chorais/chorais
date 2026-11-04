# FM-M5-APPLICATION-01 — Application Assessment (AP-D1)

> Record type: application assessment. Activity: FM-M5-APPLICATION-01
> (Ratification / Application Activity, authorised commission).
> This record applies the adopted FM-M5 lifecycle capability. It creates no
> governance, transitions no programme, and resolves no questions.

Status: COMPLETE
Date: 2026-11-03
Activity: FM-M5-APPLICATION-01
Assessment: AP-D1 (current versus adopted state)

## 1. Purpose

Determine the current state of the Fugue methodology relative to the
capability adopted by M5-D3 (AO-02 PARTIALLY ADOPT) and dispositioned by
M5-T1-CLOSURE-01 (carry-forward CF-A/CF-B, successor recommendation APPLY),
so that application can proceed against a verified baseline.

## 2. Adopted Capability (target state)

Per M5-D3, exactly as dispositioned:

| Element | Status |
|---|---|
| `DORMANT` programme state | ADOPTED |
| `PROGRAMME-DORMANCY-01` record type | ADOPTED |
| `PROGRAMME-RESTART-01` record type | ADOPTED |
| INTER-TRANCHE → DORMANT transition | ADOPTED (authority act + marker + queryability record) |
| DORMANT → INTER-TRANCHE transition | ADOPTED (restart act + record) |
| D-1 Dormancy Prohibition (DORMANT ≠ RETIRED) | ADOPTED |
| DP-2 Combined marker + record | ADOPTED |
| DP-3 Restart destination INTER-TRANCHE (no DORMANT → ACTIVE) | ADOPTED |
| DP-4 Closure-time generation provision | NOT ADOPTED (severed — no skill generates dormancy artefacts) |
| DP-6 Adoption ≠ application | IN FORCE (this activity applies; it does not consume) |

## 3. Baseline Verification (pre-application)

Fresh verification performed at closure assessment (M5-T1-Closure-Assessment.md,
V-1…V-5) and re-confirmed at application start:

- All eight M5-T1 records present and stable; DP-1…DP-6 unchanged.
- Zero DORMANT references in any fugue skill at application start —
  capability genuinely unapplied.
- ADR-GOV state domain unchanged (OPEN · INTER-TRANCHE; no dormancy marker).
- FM-M5 state: OPEN · INTER-TRANCHE; M5-T1 CLOSED.

## 4. Application Direction Recorded

**User direction (recorded authority guidance):** application is applied to
the **project-local skills only**
(`.agents/skills/fugue-governance`, `fugue-startup`, `fugue-tranche-open`,
`fugue-reconcile` in the Chorais repository). Promotion into the global
skill set (`~/.agents/skills/fugue-*`) is a separate later authority act
and is deliberately not performed here.

**Observation — global/project divergence.** The global skill copies are
already behind the project-local set (e.g. global `fugue-governance` v1.0
vs project v1.5→1.6; global `fugue-tranche-open` v1.3 vs project v1.6→1.7).
This divergence predates FM-M5-APPLICATION-01 and widens by one version per
skill as a result of this application. It is recorded here as an
observation for the future promotion act, not as a defect.

## 5. Application Plan (from M5-D4)

Sequencing S-1…S-6 (M5-D4 §7), acceptance criteria AC-1…AC-7 (M5-D4 §8),
amendment discipline A-1…A-5 (M5-D4 §5):

| Step | Target | Disposition |
|---|---|---|
| S-2 | Governance core (`fugue-governance`) | DONE — v1.6, §9 dormancy subsection |
| S-3 | Consuming skills (`fugue-startup`, `fugue-tranche-open`, `fugue-reconcile`) | DONE — v1.2 / v1.7 / v1.1 |
| S-4 | Template canonicalisation | DONE — both templates verbatim in core §9 |
| S-5 | Acceptance checks AC-1…AC-7 | DONE — see acceptance-validation record |
| S-6 | No programme transitioned | VERIFIED |
| — | Architecture record (`.fugue/FUGUE_ARCHITECTURE_V1.md`) | DONE — §4 lifecycle bullet + §8 versions table |

## 6. Application Questions (AQ-01 … AQ-07)

- **AQ-01** Was the adopted capability applied exactly as determined? — YES;
  every applied element maps to an M5-D3 disposition (see AP-D2 file mapping).
- **AQ-02** Does the governance core recognise DORMANT as an adopted lifecycle
  state? — YES (core §9 "Programme Lifecycle States and Dormancy (FM-M5)").
- **AQ-03** Do skills recognise dormancy without consuming dormancy? — YES:
  startup detects and reports; tranche-open STOPs and requires a restart act;
  reconcile treats dormancy as a recognised expected stop cause. None
  generates dormancy artefacts (DP-4 severed).
- **AQ-04** Is DORMANT → ACTIVE absent from the applied methodology? — YES;
  all three occurrences of the phrase in the skill set are negative
  assertions of its absence (AC-1, verified by grep).
- **AQ-05** Are dormancy and retirement still distinct? — YES; D-1 prohibition
  recorded in the core and in the architecture record.
- **AQ-06** Does capability application leave all programmes unchanged? — YES;
  no programme state domain was touched (AC-6, verified).
- **AQ-07** Can a future authority act now legitimately create
  PROGRAMME-DORMANCY-01 for an eligible programme? — YES; canonical
  templates, transition rules and skill behaviour are all in place. Such an
  act remains separate authority work (DP-6).

## 7. Conclusion

The methodology was in the expected pre-application state; application
proceeded per plan and completed without boundary breach. Determination
rendered separately (AP-D4).