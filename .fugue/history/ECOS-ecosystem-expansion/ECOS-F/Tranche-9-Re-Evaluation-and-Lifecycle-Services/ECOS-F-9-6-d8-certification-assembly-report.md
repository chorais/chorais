# ECOS-F:9:6 — D-8: Certification Assembly Report

> Work unit: ECOS-F:9:6 — Certification Assembly. Commission:
> AUTHORITY-ECOS-F-9-6-COMMISSION-01, deliverable D-8. Executor: Fugue
> agent · 2026-11-27. ASSEMBLY grade — this report assembles, traces,
> verifies, cross-references and packages accepted evidence. It creates
> no capability (R-1), performs no validation (R-6) and opens no
> closure review (R-7).

## 1. Certification conclusions

1. **The M-7 certification estate exists as a complete reviewable
   estate** (AC-9-6-12): D-1 traceability matrix, D-2 CP-4 extension
   review, D-3 RE-EVALUATE package, D-4 lifecycle package, D-5
   Understanding integration package, D-6 achievement assessment, D-7
   validation package.
2. **M7-1..M7-9 are IMPLEMENTED** with complete evidence and traceable
   claims; **M7-10 is NOT VALIDATED** and cannot be satisfied by this
   work unit. **M-7 as a whole remains unachieved** — the estate is
   **certification-ready pending independent validation** (D-6; F-9-6-D6-1).
3. **CP-4 extension posture holds:** no new certification family was
   created and **CP-5 DOES NOT EXIST** (D-2; consistent with :9:3 AD-5
   and :9:4/:9:5 reviews).
4. **No certification gaps remain unidentified** (AC-9-6-7): the sole
   outstanding obligation is M7-10 independent validation, which is
   identified, planned and prepared (D-7, VT-1..VT-7).
5. **Validation recommendation:** the Authority may consider
   commissioning **AUTHORITY-ECOS-F-9-V-01-COMMISSION-01** (Independent
   Validation). This report does not open it.

## 2. EV-9 evidence inventory (complete)

| Item | Content | Produced | Status |
|---|---|---|---|
| EV-9-B-1 | Live re-evaluation executions | :9:4 | Accepted |
| EV-9-B-2 | Understanding consumption executions | :9:4 | Accepted |
| EV-9-B-3 | Deterministic reproductions (incl. replay digest `89362f070e4c0936…`) | :9:4 | Accepted |
| EV-9-B-4 | Lifecycle machinery executions | :9:5 | Accepted |
| EV-9-B-5 | Understanding-integration evidence (builder: `UnderstandingIntegrationEvidenceEV9B5`) | :9:5 | Accepted — see §3 divergence note |
| EV-9-X-1 | Canonical-identifier conformity | :9:5 | Accepted |
| EV-9-X-2 | Refusal-path exercises | :9:5 | Accepted |
| EV-9-X-3 | Zero-prohibited-crossing demonstrations | :9:5 | Accepted |
| EV-9-X-4 | Zero-grant-path verification | :9:4 | Accepted |
| EV-9-C-1 | CP4-C1..C8 re-demonstrations | :9:6 D-2 | **Assembled by this work unit** |
| EV-9-C-2 | Trust-separation verification | :9:4 partial → :9:5 completed | Accepted |
| EV-9-C-3 | Audit-truth demonstrations | :9:5 | Accepted |
| EV-9-C-4 | Provider-neutrality verification | :9:3 AD-7 disposition | **Dedicated variance evidence not required** (FCQR-8-03: provider variance evidence is not required for M-7 achievement; provider governance remains outside F:9 scope) |
| EV-9-V-1 | Validation-package inputs | :9:6 D-1..D-7 | **Prepared by this work unit** |
| EV-9-V-2/3 | Disproof-favouring targets; challenge-log readiness | :9:6 D-7 → :9:V-01 | Prepared; produced/consumed at :9:V-01 |

## 3. Divergences and honest-record notes

1. **EV-9-B-5 naming divergence:** the :9:3 evidence outline (D-7 §1)
   named EV-9-B-5 "fail-closed executions", but the :9:5 implemented
   builder is `UnderstandingIntegrationEvidenceEV9B5` (Understanding
   integration evidence); the fail-closed evidential role is carried by
   EV-9-X-1 (refusal-path exercises) and the T-DARK corpora. Recorded
   honestly as a naming divergence between the specification outline
   and the realised evidence architecture; **no routed concern is
   raised** — the evidential substance required by the outline exists
   (as EV-9-X-1 and the Dark corpora) and all required evidence classes
   are materially covered. Available for Authority clarification at
   review if desired.
2. **14-vs-15 test-count discrepancy:** closed as a Documentation
   Observation (:9:5 review AD-8); carried forward in D-3 of this
   assembly. All commission-required tests exist and pass.
3. **RI-4/RI-5 family-YAML note:** corrected administratively at :9:5
   (D-9); the governing specification estate remains authoritative
   (:9:4 CR-9-1).

## 4. Risk register (carried; no new routed concerns)

Carried from :9:2 and :9:3 reviews without modification:

| Risk | Character | Relevance to validation |
|---|---|---|
| R-9-2-1 Determinism Exposure | determinism claims are byte-grade and highly falsifiable | VT-2/VT-4 challenges |
| R-9-2-2 Governance Vocabulary Gravity | lifecycle vocabulary may attract governance-authority drift | VT-1/VT-4/VT-5 challenges |
| R-9-2-3 ecos/reeval Namespace Exposure | registered namespace invites external coupling | none (registration complete; out of validation scope) |
| R-9-2-4 Half-Estate Ambiguity | specification estate was half-complete at :9:2 | **retired by :9:3** — recorded as resolved |
| R-9-3-1..R-9-3-4 | :9:3-stage specification risks (as accepted) | unchanged posture |

**Validation-grade risks (noted, not accepted as new register entries):**

- **Digest-verification depth (FCQR-8-02 lineage, ownership unchanged
  in `future/fcqr`):** replay-verification claims must be reported at
  their actual verification depth (VL-10 narrowed digest-claim posture);
  validators are constrained accordingly (D-7 §5, constraint 3).
- **Tautological-evidence risk (FCQR-8-06 lineage, design guidance
  only):** evidence should observe executed behaviour, not restate
  claims; the challenge list is constructed to counter self-confirming
  evidence (D-7 §3).

## 5. Open observations

1. EV-9-B-5 naming divergence (§3.1) — recorded, no routed concern.
2. RI-5 stimulus events remain fail-closed (unrepresentable in the
   closed typed target estate) — accepted posture (:9:4 RF-5, :9:5
   RF-7); surfaced to validators as VT-3, not a gap.
3. CEM-9-5 obligation 4 (independent validation) outstanding — sole
   remaining certification obligation.

## 6. Assembly compliance summary

- Restrictions R-1..R-8 honoured: no new behaviour, no M-7/M7-n
  modification, no SR/BX-9 modification, no CP-5, no namespace
  modification, no validation, no closure review, no pause lift.
- **Repository truth:** no code changes were made in :9:6; `lattice`
  is untouched; go build / go vet / REGENERATION GATE results cited in
  this estate are the :9:5 measured results (17/17 lifecycle, 14/14
  reeval) under an unchanged-repository posture — they are not re-run
  or re-claimed as new measurements.
- Thirteen standing pauses remain **UNLIFTED**.
- Register remains at **Revision 14** (no registry action in :9:6).

## 7. Finding

**F-9-6-D8-1.** The M-7 certification estate is assembled, traceable
and reviewable: 13 accepted/assembled evidence items across EV-9-B/X/C,
validation inputs EV-9-V-1..3 prepared, CP-4 extension posture
confirmed with no CP-5, divergences recorded honestly (EV-9-B-5 naming;
test-count documentation observation), and the sole remaining
certification obligation (M7-10 independent validation) identified and
prepared. AC-9-6-1..AC-9-6-12 are served. The Authority is positioned
to review this assembly (AUTHORITY-ECOS-F-9-6-REVIEW-01) and, if
accepted, to consider commissioning ECOS-F:9:V-01.

*End of D-8.*
