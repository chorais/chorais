# ECOS-F-13 — Certification Assembly Report

Act: SD-13-2-2 ECOS-F:13 Certification Assembly
Status: REVIEW-READY — RECOMMENDATION ONLY · INEFFECTIVE UNTIL AUTHORITY DISPOSITION
Date: 2026-12-02
Evidence baseline: lattice HEAD `605e6fe` (clean); chorais review baseline `491f182a`; Register Revision 14; thirteen standing pauses UNLIFTED.
Governing principle: **F:12 Determines. F:13 Conforms.**

## 1. Executive Summary

The Certification Assembly consolidated the complete ECOS-F:13 evidence estate (:13:1 conformance assessment; :13:2 remediation and hardening; review report; preserved commits; state propagation), re-executed every discipline gate fresh on 2026-12-02 with identical green outcomes, evaluated certification exit gates EG-13-A through EG-13-H per the SD-13-2-2 commission, recorded the dispositions of review conditions COND-1 and COND-2, and assembled the certification recommendation package.

**Result: all eight gates PASS. Highest open finding severity: Moderate. Recommendation: CERTIFY WITH CONDITIONS.**

The realised estate demonstrates zero architectural divergence against the ratified convergence doctrine (ADR-0145..ADR-0150), durable and reproducible conformance, and clean governance discipline. The conditions carried are: Authority ratification of the recorded RV-1..RV-4 dispositions (COND-1), and tracked certification-continuation obligations plus COND-2 gate tracking (COND-2). Certification itself is **not granted** by this report.

## 2. Assembly Scope

- **Included:** the :13:1 certification evidence estate, the :13:2 remediation and hardening estate, the review report and its preserved record, preservation commits (`605e6fe`, `a8969613`, `a3c3f14e`, `491f182a`), state propagation records, gate evaluation, conditions tracking.
- **Excluded:** new implementation, architecture changes, registry redesign, F:12 reopening, pause review, D-3 activation, future-tranche preparation. All exclusions honoured (EG-13-F).
- **Inputs consumed:** all four :13:1 deliverable families (d1..d6 × 2 work units + execution records), AUTHORITY-ECOS-F-13-1-REVIEW-01, AUTHORITY-ECOS-F-13-2-REVIEW-01 + report, AUTHORITY-ECOS-F-13-2-REVIEW-DISPOSITION-01 (COND-1/COND-2), F:13 Opening Act + Addendum exit-gate framework, the deferred-concern estate, and fresh 2026-12-02 gate logs.

## 3. Condition Handling

### COND-1 — Review condition resolution (EG-13-D)

RV-1..RV-4 (honest posture notes (a)–(d)) are formally dispositioned in `EG-13-D-CONDITION-DISPOSITIONS.md`, each as **ACCEPTED AS DOCTRINE-CONSISTENT POSTURE** with doctrine rationale grounded in ADR-0145/0146/0149 and evidence citations (ACA-5; d4 V-4/INV-8-8). No code change authorised or required. Alternative routing (future consideration) evaluated and not recommended. **These dispositions are recommendations under COND-1's permitted option set and require Authority ratification within the certification disposition to take effect.**

### COND-2 — Outstanding-concern and gate tracking (EG-13-B, EG-13-G)

Tracking established: OC-1 (RV-1..RV-4 pending ratification), OC-2 (certification-continuation obligations HR-2/HR-6/HR-7/HR-8), OC-3 (GAP-9 historical log completeness), OC-6 (open exit gates). The naming collision between the Opening-Act Addendum's EG-13-B/D/G and the commission's EG-13-B..H is reconciled by an explicit mapping (EG-13-B §2): whole-register conformance sweep, certification-estate completeness and the formal CP-F Entry Assessment remain open, tracked, and CP-F-track. Both conditions remain explicitly open until closure or authorised routing.

## 4. Gate Results

| Gate | Subject | Disposition | Artefact |
|---|---|---|---|
| EG-13-A | Scope completion | **PASS** | EG-13-A-CERTIFICATION-SCOPE.md |
| EG-13-B | Outstanding concern tracking (COND-2) | **PASS** | EG-13-B-CONCERN-TRACKING.md |
| EG-13-C | Evidence integrity | **PASS** | EG-13-C-EVIDENCE-INTEGRITY.md |
| EG-13-D | Review condition resolution (COND-1) | **PASS** | EG-13-D-CONDITION-DISPOSITIONS.md |
| EG-13-E | Conformance validity | **PASS** | EG-13-E-CONFORMANCE-ASSESSMENT.md |
| EG-13-F | Governance compliance | **PASS** | EG-13-F-GOVERNANCE-ASSESSMENT.md |
| EG-13-G | Residual risk visibility (COND-2) | **PASS** | EG-13-G-RESIDUAL-RISK-REGISTER.md |
| EG-13-H | Certification recommendation readiness | **PASS** | EG-13-H-CERTIFICATION-READINESS.md |

Fresh gate re-runs (2026-12-02, logs at `tests/results/.../ECOS-F-13-certassembly-*.log`): regen PASS (empty diff) · behaviourgen PASS (empty diff, 0 orphans) · full corpus ok · targeted suites **26/26 PASS, 0 FAIL** · vet/build/gofmt clean · **ABSENCE: PASS** (AB-1..AB-7) · **FIDELITY: PASS** (golden chain).

## 5. Findings Register

| ID | Description | Evidence | Severity | Required action | Closure criteria |
|---|---|---|---|---|---|
| F-1 | Certification-continuation obligations outstanding: HR-2 (node-test demonstration), HR-6 (REG-17 demonstration), HR-7 (capability→convergence-ADR coverage map), HR-8 (M8 acceptance-model reconciliation incl. FL-1..FL-5) | :13:1 d4 routes; EG-13-B OC-2 | **Moderate** | Authority-authorised certification-continuation activity before or during CP-F preparation | Obligations produced, reviewed and accepted; certification estate complete per Opening-Addendum EG-13-D |
| F-2 | Gate-alphabet collision: Opening-Addendum EG-13-B/D/G vs commission EG-13-B..H define different gates | EG-13-B §2 mapping | Minor | Mapping recorded (done); CP-F inheritance noted | Resolved by mapping; no further action |
| F-3 | GAP-9: pre-F:13 tranche gate logs not machine-checkable under `tests/results/` | EG-13-B OC-3; EG-13-G RR-E | Minor | Optional collection during CP-F evidence assembly | Fresh logs collected or gap explicitly dispositioned at CP-F |
| F-4 | Chorais working tree holds authorised-but-uncommitted propagation (disposition receipt + refresh-154; assembly estate) | git status; EG-13-C §4 | Informational | Commit on next Authority grant (commit offer outstanding) | Clean tree after preservation commit |
| F-5 | RV-5/RV-6 (review Informational): FID-2 informational-only designation counting; open exit gates owned by assembly | Review report §5 | Informational | None (design record / executed by this assembly) | Carried as design record; RV-6 gate ownership now discharged or tracked per OC-6 |

No Critical findings. No Major findings. No blocking findings.

## 6. Certification Recommendation

**CERTIFY WITH CONDITIONS.**

Basis (per commission §7 rules): highest open severity **Moderate** (F-1) → maximum recommendation CERTIFY WITH CONDITIONS. All eight gates PASS; conformance is operational, durable and reproducible; governance discipline is intact; remaining obligations are evidentiary and routed, not architectural.

### Recommended conditions (for the Authority's disposition act)

- **CC-1 (COND-1 closure):** ratify the recorded dispositions of RV-1..RV-4 as accepted-as-doctrine-consistent posture (EG-13-D). No implementation change.
- **CC-2 (certification continuation):** require the certification-continuation obligations HR-2, HR-6, HR-7, HR-8 to be discharged via an Authority-authorised activity before or during CP-F preparation, closing Opening-Addendum EG-13-D (certification estate complete) as part of F:13 exit.
- **CC-3 (COND-2 continuity):** keep OC-1/OC-6 tracking (whole-register conformance sweep; CP-F Entry Assessment) open in the certification artefact set until closure or authorised routing.

### Alternatives considered and rejected

- **CERTIFY (unconditional):** rejected — F-1 is Moderate, not Informational; conditions are real and tracked.
- **DEFER:** rejected — no conformance, hardening, governance or integrity defect exists; deferral would imply remediation is required when only assembly-grade paperwork remains, and COND-2 anticipated tracked continuation.

## 7. Risks and Conditions

Complete residual-risk register at `EG-13-G-RESIDUAL-RISK-REGISTER.md` (RR-A..RR-H, none Critical/Major). Conditions CC-1..CC-3 above; standing COND-1/COND-2 from the :13:2 disposition remain in force until closed by the certification disposition or authorised routing.

## 8. Proposed Authority Disposition (for Authority drafting — not self-effective)

The Assembly proposes, for the Authority's consideration, a certification disposition along the following lines:

> Certification of ECOS-F:13 is granted **WITH CONDITIONS**: CC-1 ratification of RV-1..RV-4 dispositions; CC-2 certification-continuation obligations (HR-2, HR-6, HR-7, HR-8) authorised for discharge before or during CP-F preparation; CC-3 COND-2 tracking continuity. Certification of the realised estate against ADR-0145..ADR-0150 is affirmed on the assembled evidence. This disposition does not complete ECOS-F:13, lift any standing pause, activate D-3, alter Register Revision 14, or open CP-F; tranche exit remains governed by the EG-13-A..H addendum framework and CP-F entry remains subject to its own Authority review.

The exact form, scope and effect of any disposition is reserved entirely to the Programme Authority.

## 9. Assembly Checklist Disposition (commission §5)

- **Section A — Estate Verification:** A-1 ✅ :13:1 evidence present · A-2 ✅ :13:2 evidence present · A-3 ✅ review records present · A-4 ✅ dispositions preserved · A-5 ✅ audit chain traceable · A-6 ✅ evidence internally consistent — **PASS**
- **Section B — Preservation Verification:** B-1 ✅ `605e6fe` · B-2 ✅ `a8969613` · B-3 ✅ `a3c3f14e` · B-4 ✅ `491f182a` · B-5 ✅ disposition filed (commit pending — F-4) · B-6 ✅ trees clean at baseline — **PASS**
- **Section C — Gate Review:** C-1..C-8 ✅ all eight gates evaluated — **PASS**
- **Section D — Condition Handling:** D-1 ✅ COND-1 addressed · D-2..D-5 ✅ RV-1..RV-4 dispositions recorded · D-6 ✅ COND-2 tracking established · D-7..D-9 ✅ gate tracking complete per mapping — **PASS**
- **Section E — Recommendation Integrity:** E-1 ✅ evidence-based · E-2 ✅ no unsupported claims (every claim cites a gate, commit or artefact) · E-3 ✅ findings correctly classified · E-4 ✅ residual risks visible · E-5 ✅ recommendation justified — **PASS**

## 10. Authority-Axis Statement

- **Where authority does not live:** in this report or any EG-13 artefact. Gate verdicts, dispositions, risk classifications and the recommendation are evidence and advice.
- **Where authority does live:** in the Programme Authority's certification disposition — the sole act able to grant ECOS-F:13 certification, ratify COND-1 dispositions, authorise certification continuation, or return the package.
- **What authority was exercised:** assembly and verification only — evidence consolidation, fresh gate re-execution, gate evaluation, condition recording within pre-authorised option sets.
- **What authority is prohibited:** self-certification; self-ratification of RV dispositions; authorisation of certification-continuation work; tranche closure; CP-F entry.
