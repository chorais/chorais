# F18-5-D10 — Acceptance Gates, Checklist and Test-Matrix Crosswalk

Programme: ECOS, Ecosystem Expansion
Tranche: ECOS-F:18
Milestone: F18-5
Deliverable: F18-5-D10 of 12
Status: COMPLETE

Crosswalk of the full binding population: 38 acceptance gates (30 + 8 risk-register gates), 74 checklist items (62 + 12 register items), 84 test-matrix cases (76 + 8 governance-verification), plus the 12 corrective gates (DUP-COR-01..12) and 12 corrective tests (DUPX-01..12) under AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01.

## 1. Acceptance gates — 38/38 PASS

| Gate | Requirement | Disposition | Evidence |
|---|---|---|---|
| F18-5-AC-01 | Accepted F18-0..F18-4 baselines verified | PASS | D1 §1 |
| F18-5-AC-02 | All twelve integrated invariants mapped to executed evidence | PASS | D1 §5 |
| F18-5-AC-03 | Real authentication boundary exercised | PASS | IA5-01..05, E2E5-01 |
| F18-5-AC-04 | Service-principal execution correctly authorised | PASS | IA5-01, IA5-06 |
| F18-5-AC-05 | Delegated execution correctly authorised | PASS | IA5-06 |
| F18-5-AC-06 | Credential expiry/revocation enforced | PASS | IA5-03, IA5-04 |
| F18-5-AC-07 | Principal suspension enforced | PASS | IA5-05 |
| F18-5-AC-08 | Delegation expiry/revocation enforced | PASS | IA5-08, IA5-09 |
| F18-5-AC-09 | Trust expiry/revocation enforced | PASS | MR5-08, RISK5-05, IA5 (trust side) |
| F18-5-AC-10 | Effective-authority intersection preserved | PASS | IA5-11, RISK5-03 |
| F18-5-AC-11 | WS-B-3 governance refusal precedence preserved | PASS | IA5-12, E2E5-09 |
| F18-5-AC-12 | CLI profile isolation preserved | PASS | E2E5-01..03 |
| F18-5-AC-13 | CLI-to-service-to-Mesh positive integration demonstrated | PASS | E2E5-04, E2E5-05 (real boundaries) |
| F18-5-AC-14 | CLI-to-service-to-Mesh negative integration demonstrated | PASS | E2E5-06 (real boundaries) |
| F18-5-AC-15 | Registry publication and discovery remain governed | PASS | RI5-01, RI5-02, RI5-12 |
| F18-5-AC-16 | Registry integrity distinguished from publisher authentication | PASS | RI5-03 (mandatory negative) |
| F18-5-AC-17 | Stale, duplicate and conflicting updates safely handled | PASS | RI5-07 (corrected), RI5-08, RI5-09, MR5-11/12/13, DUPX-01..12 |
| F18-5-AC-18 | Revocation propagation and anti-rollback preserved | PASS | RI5-08, RI5-10, MR5-07, MR5-12, DUPX-09/10/11 |
| F18-5-AC-19 | Three-node Mesh isolation preserved | PASS | MR5-01, MR5-02 |
| F18-5-AC-20 | Partition and recovery fail closed | PASS | MR5-05, MR5-06, MR5-09/10/14 |
| F18-5-AC-21 | Cross-node attribution complete | PASS | E2E5-10, PS5-07, PS5-08 |
| F18-5-AC-22 | ADR-0157 provenance requirements reconciled | PASS | PS5-09, D6 |
| F18-5-AC-23 | TM4-08 reassessed | PASS | RISK5-01/02/03/06, D7 §2 — MEDIUM / CARRIED |
| F18-5-AC-24 | TM4-10 reassessed | PASS | MR5-07/08, RISK5-04/05/06, D7 §3 — MEDIUM / CARRIED |
| F18-5-AC-25 | Secrets excluded from all integrated evidence | PASS | PS5-10, PS5-11, PS5-12 |
| F18-5-AC-26 | Security-negative and threat-model tests pass | PASS | D1 §3 (TM5-01..20 with executed negative tests); IA5/RI5/MR5 negatives |
| F18-5-AC-27 | Existing F18-1..F18-4 regression preserved | PASS | D9 (REG5-01..06) |
| F18-5-AC-28 | Production-readiness exclusions explicitly recorded | PASS | D8 |
| F18-5-AC-29 | Protected surfaces, pauses and scratch preserved | PASS | D11 |
| F18-5-AC-30 | Complete evidence return and Authority STOP | PASS | D12 |
| F18-5-RISK-AC-01 | Risk register created at the exact required path | PASS | `.fugue/future/risks/LATTICE-F-18-SECURITY.md` |
| F18-5-RISK-AC-02 | All identified deferred security concerns inventoried | PASS | 13 risks incl. SEC-011/012/013 evidence-derived |
| F18-5-RISK-AC-03 | Every risk has a stable ID and source evidence | PASS | RREG-02/03 |
| F18-5-RISK-AC-04 | Every carried risk has a destination or explicit pending determination | PASS | Destinations recorded or `DESTINATION UNASSIGNED / AUTHORITY DETERMINATION REQUIRED` |
| F18-5-RISK-AC-05 | Bidirectional references verified for existing future concerns | PASS | ED-29 cross-references (SEC-001/002/006/007) |
| F18-5-RISK-AC-06 | Missing successor backlinks explicitly dispositioned | PASS | Unestablished holding notes; backlink conditions OPEN |
| F18-5-RISK-AC-07 | Future-commission obligations mapped to Risk IDs | PASS | D8 §2 |
| F18-5-RISK-AC-08 | No risk closed without mitigation evidence and Authority acceptance | PASS | No risk CLOSED; SEC-013 MITIGATED / PENDING AUTHORITY ACCEPTANCE |

GREEN rule component: 38/38 PASS.

## 2. Implementation checklist — 74/74 PASS

Entry and design: CK-01 F18-0 acceptance PASS (D1 §1) · CK-02 F18-1 PASS · CK-03 CLI/CI-1 PASS · CK-04 F18-2 PASS · CK-05 F18-3 + CLI/CI-2 PASS · CK-06 F18-4 PASS · CK-07 baseline `f6c1663` verified PASS · CK-08 MSS-01..10 / WS-B-3 / ADR-0151..0159 reconciled PASS (D1 §2, D6) · CK-09 protected-surface and scratch baseline recorded PASS (D11) · CK-10 integration threat model produced PASS (D1 §3).

Integrated execution: CK-11 harness constructed PASS (`internal/f18integration/harness_test.go`, isolated three-node harness, real service fixtures, real CLI binary legs) · CK-12 service-principal authentication PASS (IA5-01) · CK-13 delegated user execution PASS (IA5-06) · CK-14 credential expiry/revocation PASS (IA5-03/04) · CK-15 principal suspension PASS (IA5-05) · CK-16 delegation expiry/revocation PASS (IA5-08/09) · CK-17 trust expiry/revocation PASS (MR5-08, RISK5-05) · CK-18 authority intersection PASS (IA5-11) · CK-19 governance refusal precedence PASS (IA5-12) · CK-20 request attribution PASS (E2E5-10).

CLI and Mesh: CK-21 explicit profile PASS (E2E5-01) · CK-22 real CLI-to-service authentication PASS (E2E5-01, real binary) · CK-23 service-to-Mesh exchange PASS (E2E5-04) · CK-24 complete positive integration PASS (E2E5-05) · CK-25 complete negative integration PASS (E2E5-06) · CK-26 secret-free CLI and service output PASS (PS5-12).

Registry and distribution: CK-27 governed publication PASS (RI5-01) · CK-28 discovery creates no authority PASS (RI5-11) · CK-29 publisher authenticity independent of digest PASS (RI5-03) · CK-30 duplicate suppression PASS (RI5-07, MR5-11, DUPX-01/02/12) · CK-31 stale-revision rejection PASS (RI5-08, DUPX-09) · CK-32 conflict quarantine PASS (RI5-09, MR5-13, DUPX-08) · CK-33 revocation propagation PASS (MR5-07, RI5-06/10) · CK-34 terminal revocation and anti-rollback PASS (RI5-10, DUPX-10/11, MR5-12).

Failure and recovery: CK-35 three-node partition PASS (MR5-05) · CK-36 interrupted exchange PASS (MR5-06) · CK-37 revocation during partition PASS (MR5-07, RISK5-04) · CK-38 trust expiry during partition PASS (MR5-08) · CK-39 recovery reauthentication PASS (MR5-09) · CK-40 recovery trust reevaluation PASS (MR5-10, RISK5-05) · CK-41 no authority escalation during recovery PASS (MR5-14) · CK-42 no duplicate side effects PASS (MR5-11, DUPX-06/07).

Provenance and risk: CK-43 positive provenance PASS (PS5-01) · CK-44 refusal provenance PASS (PS5-02) · CK-45 ADR-0157 PR-1..PR-6 reconciled PASS-with-recorded-gaps (PS5-09, D6) · CK-46 TM4-08 reassessed PASS (D7 §2, MEDIUM/CARRIED) · CK-47 TM4-10 reassessed PASS (D7 §3, MEDIUM/CARRIED) · CK-48 no secret leakage PASS (PS5-10/11/12) · CK-49 production-readiness exclusion ledger PASS (D8) · CK-50 successor-risk ledger PASS (D8 §2).

Regression and preservation: CK-51 F18-1 identity regression PASS · CK-52 F18-2 regression PASS · CK-53 F18-3 + CLI regression PASS · CK-54 F18-4 regression PASS · CK-55 full regression PASS (D9) · CK-56 failures/skips attributed PASS (D9) · CK-57 protected surfaces and thirteen pauses PASS (D11) · CK-58 scratch and commit integrity PASS (D11) · CK-59 acceptance crosswalk PASS (this document) · CK-60 final milestone return PASS (D12) · CK-61 evidence committed locally only PASS (D11) · CK-62 STOP at Authority review PASS (D12).

Register items: CK-63 register created PASS · CK-64 concerns inventoried from F18-1..F18-4 PASS · CK-65 stable Risk IDs assigned PASS · CK-66 residual severity and mitigation recorded PASS · CK-67 successor destinations recorded PASS · CK-68 forward references added PASS · CK-69 reciprocal references added where destinations exist PASS · CK-70 pending destination determinations recorded without invention PASS · CK-71 future-commission risk obligations verified PASS (D8 §2) · CK-72 AB-3 cross-referenced PASS (SEC-012, cross-reference only) · CK-73 no concern silently waived or closed PASS · CK-74 register reconciliation in the return PASS (D7 §6, D12).

GREEN rule component: 74/74 PASS.

## 3. Test matrix — 84/84 cases dispositioned

- IA5-01..12: 12/12 PASS (D2) — 12 executed tests 1:1.
- E2E5-01..10: 10/10 PASS (D3) — 10 executed tests 1:1, real boundaries.
- RI5-01..12: 12/12 PASS (D4) — 12 executed tests 1:1.
- MR5-01..14: 14/14 PASS (D5) — 14 executed tests 1:1.
- PS5-01..12: 12/12 PASS (D6) — 12 executed tests 1:1.
- RISK5-01..06: 6/6 PASS (D7) — 6 executed tests 1:1.
- REG5-01..10: 10/10 PASS (D9) — discharged through the full regression of record.
- RREG-01..08: 8/8 PASS (register verification: register exists at required path; unique stable IDs; metadata populated; all deferred concerns represented; forward references resolve where available; reciprocal Risk IDs present in ED-29 and holding notes; missing destinations/backlinks explicitly flagged; no CLOSED risk lacks Authority acceptance and evidence).

All 84 cases have explicit evidence and disposition. Executable tests exceed the case count where supplementary tests substantiate cases (e.g. DUPX population for AC-17). No mandatory security-negative case is marked PASS on design evidence alone — every negative has an executed test.

## 4. Corrective population (AUTHORITY-ECOS-F-18-F18-5-REGISTRY-DUPLICATE-CORRECTIVE-RELEASE-01)

- DUP-COR-01..12: 12/12 PASS (D4 §Bounded corrective reconciliation; DUP-COR-12 = register reconciliation at chorais `5e73ce48`).
- DUPX-01..12: 12/12 PASS (D4).

## 5. GREEN rule evaluation

| GREEN requirement | Status |
|---|---|
| 30/30 acceptance gates PASS (base) | PASS — 30/30 |
| 8/8 risk-register gates PASS | PASS — 8/8 (combined 38/38) |
| All mandatory security-negative tests PASS | PASS |
| All twelve invariants evidenced | PASS (D1 §5) |
| All seven implementation stages completed | PASS (D1 §6 checkpoints) |
| No unexplained regression | PASS (D9) |
| No unmitigated HIGH/CRITICAL risk on implemented surfaces | PASS (D1 §4: zero HIGH/CRITICAL; MEDIUM × 5 carried with successor dispositions) |
| No unauthorised predecessor product modification | PASS — one authorised bounded correction (`e41f5ad` under the corrective instrument); all other accepted surfaces untouched |
| Complete readiness and successor-obligation ledger | PASS (D8) |
| Complete preservation evidence | PASS (D11) |

*End of F18-5-D10.*
