# ECOS-F-11-6-d4-m11-evaluation.md

Programme: ECOS (ECOS-ecosystem-expansion)
Tranche: ECOS-F:11 — Advanced Repository Capabilities
Work Unit: ECOS-F:11:6 — Repository Capability Independent Validation
Deliverable: D-4 M-11 Milestone Evaluation
Governing Authority: AUTHORITY-ECOS-F-11-6-COMMISSION-01
Date: 2026-12-01

## 1. Purpose

This evaluation discharges VOAL-11-4 and VOAL-11-5: an independent assessment of M11-1..M11-12 against the ratified acceptance model (ECOS-F-11-2-d6, §3), an assessment of whether any carried certification-grade limitation materially prevents achievement of M-11, and preparation of the milestone determination for the review authority. This evaluation does not determine M-11 achievement.

## 2. Assessment Basis

Each condition was challenged independently — through the probe harness (VPC-1..VPC-8, D-1 §3) where executable, and through adversarial review of the accepted estates where documentary. Certification conclusions were treated as propositions requiring proof (RF-V-1 discipline).

## 3. Independent Condition Assessment

| # | Condition | Independent Assessment | Grade |
|---|---|---|---|
| M11-1 | Operative baseline realised | CONFIRMED — OP-1..OP-5, Registry Mode and the Repository Operations Authority posture were exercised end-to-end under challenge on the certified Store seam (VPC-1..VPC-6); no capability outside the baseline was observed (VPC-8 structural absence) | Validation grade |
| M11-2 | Supersession model demonstrated | CONFIRMED — single-current, total-order supersession and history retrievability re-proven under falsification: competing, unbound, cross-class and carrier postures all refused with typed rules and byte-identical estate (VPC-1) | Validation grade |
| M11-3 | Retirement model demonstrated | CONFIRMED — tombstone admission, terminal state (`F11-DEL-TERMINAL` refusal), idempotent-absent re-retirement (ET-2), lineage completeness and no physical purge re-proven (VPC-2) | Validation grade |
| M11-4 | General enumeration demonstrated | CONFIRMED — class-agnostic listing in canonical order, read-only doctrine, retirement disclosure, and exact-population integrity re-proven (VPC-4, VPC-8) | Validation grade |
| M11-5 | Pagination demonstrated | CONFIRMED — canonical-order cursors, determinism (repeat walk identical), page-size bounds and exact single coverage re-proven (VPC-4, VPC-6) | Validation grade |
| M11-6 | Registry-mode conformance | CONFIRMED — revision and class gating before any admission effect, refusal atomicity, posture disclosure, RM-3 construction refusal; no registry-authority expansion observed (VPC-5, VPC-8) | Validation grade |
| M11-7 | Three-provider equivalence | CONFIRMED — identical scripted capability sequence produced identical canonical estate digests across Filesystem, SQLite and PostgreSQL (VPC-6) | Validation grade |
| M11-8 | Dark corpus complete | CONFIRMED — the independent probe corpus (VPC-1, VPC-2, VPC-3, VPC-5 refusals) reproduced the fail-closed, typed-refusal, atomicity-preserving posture across all exercised prohibited behaviours; certification dark corpus (17/17 scenarios, 68/68 atomicity verifications, EV-11-X) was challenged by re-derivation and held | Validation grade |
| M11-9 | Verification gate passed | CONFIRMED (by record) — VT-11-1..VT-11-12 PASS, VO-11-1..VO-11-10 DISCHARGED accepted at AUTHORITY-ECOS-F-11-4-REVIEW-01; gate outcomes were consumed as propositions and were consistent with every independently executed probe | Verification (record) |
| M11-10 | Independent validation | SATISFIED BY THIS EXECUTION — the certified estate survived independent adversarial challenge with zero probe failures across all three provider legs; determination recommended to the review authority below | Validation grade |
| M11-11 | Restart-chain discharged | CONFIRMED (by record, per FL-11-2) — RC-11-1..RC-11-3 discharged at realisation (AD-11-3-R1, Restart Validation PASS, Restart Equivalence PASS); no Store-semantics change occurred during verification, certification or validation, so the re-trigger remained unmet and the chain was correctly not re-executed | Verification (record) |
| M11-12 | Boundary preservation | CONFIRMED — no PB-2..PB-5 violation, no exclusion-boundary violation (OP-6..OP-16 and OP-7..OP-11 absent from the realised estate, VPC-8 structural posture), no CR-5/CR-8 violation, no registry-authority expansion, no new certification family | Validation grade |

## 4. Limitation Materiality Assessment (VOAL-11-4)

| Limitation | Content | Materiality to M-11 |
|---|---|---|
| FL-C-1 | Digest-depth limitation (FCQR-9-01 lineage) | NOT MATERIAL — digest depth constrains detail, not manageability, truth determination, recovery or governance; the capability satisfies the M-11 intent at the ratified acceptance-model grade |
| FL-C-2 | M11-10 NOT VALIDATED | RESOLVED BY THIS EXECUTION — this validation is the sole remaining mechanism, and it executed successfully; conversion to SATISFIED is a review-authority act |
| FL-11-1 | Structural-absence non-assessment posture (AD-11-4-R4) | NOT MATERIAL — the repository estate emits no operational records, so non-assessment is satisfied by structural absence; this posture does not impede any M11-1..M11-12 condition; any future observability capability must adopt SP-4 and is outside F:11 scope |
| FL-11-2 | Restart discharge by recorded reference | NOT MATERIAL — the restart chain was discharged by actual execution at realisation with PASS outcomes (AD-11-3-R1); no Store-semantics change occurred since, so re-execution is not required by RC-11-1; the obligation remains mandatory-on-change, never assumed |
| FL-11-3 | Informational observation set | NOT MATERIAL — informational; no condition affected |

No carried limitation materially prevents achievement of M-11. VOAL-11-4: SATISFIED.

## 5. Validation Questions (VQ-11-8)

VQ-11-8 — Do any carried limitations materially prevent milestone achievement? NO (§4).

## 6. Milestone Determination Preparation

On the basis of §3 and §4:

M11-1..M11-9, M11-11, M11-12 — independently assessed as holding at validation grade.
M11-10 — satisfied by this validation execution, pending review acceptance.

RECOMMENDATION (not a determination): the validator records that every ratified acceptance condition of M-11 "The Repository Is Manageable" is satisfied and that no carried limitation is material. The validator recommends that AUTHORITY-ECOS-F-11-6-REVIEW-01 accept the validation estate, and that AUTHORITY-ECOS-F-11-M11-REVIEW-01 thereafter consider M-11 ACHIEVED.

M-11 achievement is determined by the Authority alone (SD-11-6-R3). Implemented ≠ Validated is discharged only by the review act.

## 7. Disposition

| Item | Disposition |
|---|---|
| VOAL-11-5 Independent M11-1..M11-12 assessment | COMPLETE (§3) |
| VOAL-11-4 Limitation materiality | NO MATERIAL LIMITATION (§4) |
| VQ-11-8 | NO (§5) |
| Milestone recommendation | M-11 ACHIEVEMENT RECOMMENDED, pending AUTHORITY-ECOS-F-11-6-REVIEW-01 |
