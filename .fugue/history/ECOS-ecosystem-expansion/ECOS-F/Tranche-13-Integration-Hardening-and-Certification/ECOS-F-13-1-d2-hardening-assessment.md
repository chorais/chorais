# ECOS-F-13-1-d2-hardening-assessment

## Hardening Assessment · ECOS-F:13:1

Tranche: ECOS-F:13 — Integration, Hardening and Certification

Commission: AUTHORITY-ECOS-F-13-1-COMMISSION-01

Status: **REVIEW-READY — INEFFECTIVE UNTIL AUTHORITY-ECOS-F-13-1-REVIEW-01.**

Scope per commission §9: operational robustness, failure posture, boundary
preservation, conformance durability, certification readiness. **No
implementation changes were made during assessment.** Lattice HEAD `56e0536`
was executed read-only for verification only.

---

## 1. Operational Robustness

| Surface | Evidence | Robustness finding |
|---|---|---|
| Store seam, 3 providers (fs / sqlite / postgres) | F:11 acceptance: 17 dark scenarios × 3 providers = 68/68 PASS; cross-provider equivalence PASS | Robust across provider variation; equivalence discipline established |
| Admission pipeline (Construct→Ingest→Validate→Arbitrate→Coerce) | Dark-corpus violation pairs (fixtures, 748 files) exercise refusal paths | Failure posture is refusal-first, conformant with REG-15 fail-closed admission (ADR-0147) |
| Restart chain | `cmd/restartcheck` 18 phases; 28 chain functions; RC-11-1..RC-11-3 discharged in F:11; Regeneration Gate PASS (empty diff) on 2026-12-02 | Whole-system regeneration is byte-stable; operational recovery from zero state is demonstrated |
| Behavioural corpus | Behavioural Corpus Gate PASS (empty diff, 0 orphans) on 2026-12-02 | Regression stability of behaviour corpus is machine-verified |
| Test corpus | `go test ./tests/ -count=1` → ok on 2026-12-02 | Green at assessment time |

## 2. Failure Posture

1. **Fail-closed is realised, not merely declared.** Layer A admission
   (`internal/authoritytrust`) refuses constructs crossing the authority
   boundary without recorded attribution; unadmitted constructs cannot reach
   visibility or discovery. This is the REG-15 (ADR-0147) and FP-2 (ADR-0148)
   posture realised in code.
2. **Determined exclusions fail closed.** PKG-9 (no federation), the
   mesh-propagation ban in lifecycle admission, and the mesh-classified
   refusal in discovery tests mean each LD-2 exclusion (ADR-0150) fails
   closed when exercised.
3. **Known failure-posture limitations carried from prior certification:**
   FL-1..FL-5 (F:10 :10:V-01 — digest depth, M8-10 observation, harness,
   HN identification-only, DP-1) remain recorded limitations, not defects.
   They route into certification-estate assembly (d3), not remediation.

## 3. Boundary Preservation

| Boundary | Preservation mechanism | Finding |
|---|---|---|
| Authority boundary | Layer A admission gate; instrument-attribution-or-VOID posture (AD-12-5-R1) respected structurally | Preserved; no crossing construct exists |
| Trust boundary | `internal/authoritytrust` never grants capability, federation or trust; Engram Boundary bans engram-keyed trust fields; trust-object mapping M-1..M-4 (ADR-0148) holds by construction | Preserved |
| Mesh seam (MF-1..MF-4, ADR-0149) | No authority boundary exists within the estate; mesh plane exercises no authority; mesh-classified content refused | Preserved vacuously and by negative guard |
| Registry authority posture (AD-12-4-R3, ADR-0147) | Register is Exercise Point; arbitration lives in the pipeline | Preserved |
| Addressability ≠ Authority (AA-1..AA-6, ADR-0146) | Designation resolution grants nothing | Preserved |

## 4. Conformance Durability

Durability = the property that conformance survives change. Findings:

1. **Generator-canonical register** (`contracts/register.yaml` Rev 14 +
   registergen) means register drift is machine-detectable (Regeneration
   Gate). Durable.
2. **Behavioural corpus gate** means behavioural drift is machine-detectable.
   Durable.
3. **Dark-scenario corpus** (17 scenarios × 3 providers) means failure-posture
   drift is machine-detectable. Durable.
4. **Post-F:12 doctrine conformance is not yet machine-guarded.** The
   discovery chain (ADR-0146 DM-1..DM-10), visibility-first sequencing, DM-9
   access-control alignment and REG-17 (ADR-0147) enumeration have no
   conformance verification artefact. Durable only after HR-3/HR-4/HR-6
   artefacts exist.
5. **Structural absence is not yet observable** (LD-3.1, ADR-0150). Absence of
   collaboration/federation constructs is verified today by survey, not by a
   repeatable instrument. Durable only after HR-1.

## 5. Certification Readiness (hardening view)

The hardening layer required by EG-13-C (failure analysis, boundary analysis,
recovery analysis, operational review, per accepted implementation surface)
can be assembled from existing evidence for the certified store surface and
the admission/restart estate. It cannot yet be assembled for:

- the post-F:12 discovery doctrine surfaces (verification pending),
- structural-absence observability (instrument pending),
- the C-12 evidence-chain fidelity contract (specification pending).

These are certification dependencies, recorded in d3 and routed in d4.

## 6. Hardening Requirements Register (HR-1..HR-8)

| ID | Requirement | Origin | Type | Route |
|---|---|---|---|---|
| HR-1 | Structural-absence observability demonstrations for collaboration, federation and crossing constructs (LD-3.1, ADR-0150; SP-4) | ADR-0150 LD-3.1; F:13 entry estate FE-2 | Demonstration artefact + instrument | ECOS-F:13:2 or certification work unit |
| HR-2 | Node-test and single-authority-domain demonstration artefact (DT-2/N-2, ADR-0145) — posture is vacuously satisfied but unrecorded | d1 §1.1 gap | Demonstration artefact | ECOS-F:13:2 or certification work unit |
| HR-3 | Six-step discovery-chain conformance verification against ADR-0146 DM-1..DM-10, including visibility-first sequencing (VG-1..VG-5) | d1 §1.2 gap; F:12 explicit F:13 route | Verification exercise + conformance record | ECOS-F:13:2 |
| HR-4 | DM-9 access-control alignment verification (ADR-0146) | F:12 explicit F:13 route | Verification exercise | ECOS-F:13:2 |
| HR-5 | C-12 evidence-chain fidelity contract specification at realisation grade (LD-3.3, ADR-0150) — stimulus delivery (IA-06) ↔ evidence-derived maturity (IA-08) | C-12 reclassification (AD-12-8-R2); F:13 entry estate FE-2 | Specification + conformance criterion | ECOS-F:13:2, then certification |
| HR-6 | REG-17 scheme-enumeration conformance demonstration (ADR-0147) | d1 §1.3 gap | Verification exercise | ECOS-F:13:2 or certification work unit |
| HR-7 | Convergence-ADR-level certification assembly: EG-13-A capability→ADR-0145..0150 coverage map, superseding tranche-level certification granularity | EG-13-A; opening act addendum | Certification artefact | F:13 certification work unit |
| HR-8 | U-3 acceptance-model dependency reconciliation: F:13 certification must reconcile with the M8 acceptance model (F:10) and FL-1..FL-5 limitations | F:13 entry estate FE-2 (U-3) | Reconciliation record | F:13 certification work unit |

## 7. Hardening Posture Statement

The realised estate is operationally robust and boundary-preserving at
HEAD `56e0536`, with machine-guarded durability for the register, behaviour
and failure-posture estates. Hardening work remaining is concentrated in
four areas: observability of determined absence, post-F:12 discovery-doctrine
verification, the C-12 fidelity contract, and convergence-grade certification
assembly. No hardening finding requires reopening architecture; every HR item
is executable within the F:12 Determines / F:13 Conforms discipline.
