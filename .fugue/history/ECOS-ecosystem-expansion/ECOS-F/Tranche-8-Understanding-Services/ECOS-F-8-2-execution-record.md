# ECOS-F:8:2 Execution Record

> Work unit: **ECOS-F:8:2** — Discovery Candidate-Set Consumption.
> Commission: **AUTHORITY-ECOS-F-8-2-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-2-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE — no date placeholder; none added). Tranche: ECOS-F:8 —
> Understanding Services on the Certified Registry Architecture.
> Date of execution: 2026-11-27.

---

## 1. Commission consumed

AUTHORITY-ECOS-F-8-2-COMMISSION-01 received verbatim and filed
unmodified at `ECOS-F-8-2-commission-authority-act.md`. The commission
opens ECOS-F:8:2 as the discovery-consumption work package of the
ECOS-F:8 Consumption Wave, implementing the discovery-consumption
obligations established by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01,
:8:0 D-5, :8:1 D-2..D-7, ADR-0156 and ECOS-CON-DIS-01. Objective:
realise **Discovery Candidate Set → Understanding Event** consumption
behaviour — candidate sets remain candidate sets; no discovery output
acquires authority, trust, interpretation, governance standing or
admission standing (commission §2). Acceptance gates per
ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01 (common C-1..C-6; AC-8-2-1..8;
PASS 8/8).

## 2. Inputs consumed

- **Primary authority inputs:** AUTHORITY-ECOS-F-8-2-COMMISSION-01 ·
  ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01 (both verbatim at this
  directory).
- **Mandatory consumption inputs (all consumed):** ECOS-F:8:0 D-5
  (approved discovery-consumption posture — §2 load-bearing) · :8:0 D-8
  (approved artefact specification) · :8:1 D-1..D-8, with D-2 (typed
  reference model) and D-6 (invariant catalogue, I-D/I-F) load-bearing ·
  :8:1 execution record (routed-concerns register RC-1..RC-6) ·
  session-log.md §1–§17 and DECOR.md (tranche context; read-only,
  untouched) · **ECOS-CON-DIS-01** at `../POST-7-RESTART/` (§4 D2
  classification discipline — binding for D-2).
- **Certified corpus (consumed read-only, no reinterpretation):**
  ADR-0156 (`docs/adr/ADR-0156-registry-discovery-model.md`; D-1..D-10
  verbatim-cited) · ADR-0157 (`docs/adr/ADR-0157-…md`; D-5/D-6/D-7/D-11)
  · Lattice estate: `lattice/contracts/register.yaml` (Revision 14
  baseline, L29; revision changelog L43–69) and
  `lattice/internal/registryseam/seam.go` (pinned-revision construction,
  exactness, grant-free outcomes) · AUTHORITY-ECOS-REGISTER-BASELINE-
  ALIGNMENT-01 (RC-1 disposition; Revision 14 governing baseline).

## 3. Deliverables produced

| ID | Deliverable | File |
|---|---|---|
| D-1 | Discovery Candidate-Set Consumption Specification | `ECOS-F-8-2-d1-discovery-candidate-set-consumption-specification.md` |
| D-2 | Discovery Surface Classification Report (ECOS-CON-DIS-01 D2 vocabulary) | `ECOS-F-8-2-d2-discovery-surface-classification-report.md` |
| D-3 | Candidate Consumption Contract (CCC-8-2) | `ECOS-F-8-2-d3-candidate-consumption-contract.md` |
| D-4 | Discovery-Prohibition Verification | `ECOS-F-8-2-d4-discovery-prohibition-verification.md` |
| D-5 | Certification Evidence Package (M6-6 · CP4-C4 · E-4) | `ECOS-F-8-2-d5-certification-evidence-package.md` |
| — | Execution record (this file) | `ECOS-F-8-2-execution-record.md` |

Commission §3 deliverables realised: consumption realisation → D-1 ·
surface classification → D-2 · consumption contract → D-3 · prohibition
verification → D-4 · certification evidence mapping → D-5.

## 4. Governing outcomes

- Consumption realised as specification: **six realised paths**
  (P-1 Acquisition, P-2 Pinning, P-3 Derivation, P-4 Admission linkage,
  P-5 Use-time resolution, P-6 Replay), **ten consumption rules**
  (CS-1..CS-10) and the **CCC-8-2** contract (producer assumptions
  PA-1..PA-7 consumed unchanged; consumer obligations S-1..S-8; typed
  violation classes) — all semantic-only, no format adopted
  (ADR-0157 D-11; RC-3 remains routed).
- Candidate sets remain candidate sets through every realised path;
  promotion occurs only through admission; resolution only through the
  Registry Seam at use; nothing discovery-shaped is persisted
  (INV-8-19/8-20).
- Realised-Empty is first-class and never defaults to success; zero
  derived sources → inadmissible (nothing describes nothing); all
  ambiguity defaults closed (C-4).
- Zero new semantics, zero new lifecycle states, zero new failure
  classes (FR-CAN-1 reused exclusively), zero new surface classes, zero
  grammar — C-2 held throughout.

## 5. Evidence verification method

- **Direct inspection:** every authority, corpus and estate file cited
  in D-1..D-5 was read verbatim; load-bearing claims carry file +
  section/line references (e.g. ADR-0156 D-1 L212–231; ADR-0157 D-11
  L515–534; register.yaml L29/L43–69; seam.go L52–58/L139–143/L177–192/
  L367–373).
- **Prohibition-by-prohibition verification** (D-4): eleven prohibitions
  verified with fail-closed default — an evidential gap flags, never
  passes. Verdict: all PRESERVED, zero violations.
- **Surface classification before use** (D-2): seven surfaces classified
  under ECOS-CON-DIS-01 §4 D2 vocabulary with confidence and basis; no
  extension into ADR-0156 layer semantics; the fresh-commission trigger
  was not activated.
- **Estate evidence:** Lattice register and seam inspected read-only;
  Revision 14 compatibility demonstrated (C-3) against the
  authority-confirmed baseline (RC-1 CLOSED per AUTHORITY-ECOS-REGISTER-
  BASELINE-ALIGNMENT-01).

## 6. Routed concerns

- **RC-1 — CLOSED.** Register revision baseline reconciliation was
  dispositioned by AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01
  (Disposition D-B; Revision 14 confirmed governing baseline; session-log
  §17). Recorded here as consumed fact; not reopened.
- **RC-2..RC-6 — remain routed, unchanged.** RC-2 (category value
  `understanding` adoption — :8:3 register act) · RC-3 (serialisation
  format — none adopted) · RC-4 (AC-08-2/ADR-C11 bar) · RC-5 (PR-5
  delegation posture) · RC-6 (Arbitrate conformant-by-absence). No :8:2
  work proceeds against any of them.
- **No new routed concern required.** The commission §4 thread-stop
  condition (any deliverable needing AC-08-2/ADR-C11 territory → STOP,
  record under D-CON-1 CR-3) was monitored across all five deliverable
  threads and **never triggered** — no thread entered restricted
  territory. One classification boundary question (whether the
  Understanding Event constitutes an ADR-0156 discovery surface) was
  resolved from corpus evidence (ADR-0156 D-9: surface = execution scope
  of the discovery pipeline; the Event owns no stage) and is recorded at
  D-2 §3 item 3 — resolved, not routed.

## 7. Restriction conformance (commission §4)

| Restriction | Conformance evidence |
|---|---|
| No discovery grammar | D-1 §7; D-4 V-5 (ADR-0156 D-5 routing untouched) |
| No discovery runtime | D-2 §2 (no surface extended); D-4 V-11 (estate posture verified) |
| No visibility policy | D-2 §4; D-4 V-2/V-9 (NOT-ENGAGED, preserved) |
| No discovery ranking | D-1 §7 (frozen ordering consumed as replay input only) |
| No candidate materialisation | D-1 CS-2; INV-8-18 (reference-not-copy) |
| No retrieval optimisation | No retrieval behaviour specified anywhere in D-1..D-5 |
| Nothing against AC-08-2 / ADR-C11 | D-2 §4; D-4 §2; §6 above (CR-3 never triggered) |

## 8. Acceptance self-assessment

### ADDENDUM A — ECOS-F:8:2 acceptance criteria

| AC | Criterion | Result | Evidence pointer |
|---|---|---|---|
| AC-8-2-1 | Discovery candidate sets remain Candidate Sets Only through every realised path | **PASS** | D-1 §3 (paths P-1..P-6) + §4 (CS-1..CS-10); D-3 §3; EI-1 |
| AC-8-2-2 | Evidence demonstrates Discovery never grants | **PASS** | D-4 V-1/V-4; ADR-0156 D-1 L220–222; seam.go L139–143; INV-8-16; EI-2 |
| AC-8-2-3 | Evidence demonstrates Discovery never resolves | **PASS** | D-4 V-3; D-1 CS-10; seam.go L28–32/L367–373; INV-8-20; EI-3 |
| AC-8-2-4 | Evidence demonstrates Discovery never interprets | **PASS** | D-4 V-1/V-4; D-1 CS-5; INV-8-8/8-16; ADR-0157 D-5 L339–343; EI-4 |
| AC-8-2-5 | No persisted discovery expression exists on the artefact | **PASS** | INV-8-19/8-20 (:8:1 D-6 I-D); :8:1 D-2 §1; D-1 CS-7; D-3 S-5; EI-5 |
| AC-8-2-6 | All touched surfaces classified under ECOS-CON-DIS-01 D2 before use | **PASS** | D-2 §2 (S-1..S-7) + §3 findings; EI-6 |
| AC-8-2-7 | No work product enters AC-08-2 / ADR-C11 restricted territory | **PASS** | D-2 §4; D-4 §2; §7 above; EI-7 |
| AC-8-2-8 | M6-6 evidence package is complete and reviewable | **PASS** | D-5 (EI-1..EI-9, claims mapped with method and grade); EI-8 |

**Acceptance gate: PASS 8/8.**

### Common acceptance criteria

| Criterion | Result | Evidence pointer |
|---|---|---|
| C-1 Traceability — every claimed behaviour traces to charter/artefact spec/certified doctrine | **PASS** | Per-rule and per-obligation trace columns: D-1 §4, D-3 §§2–4, D-2 §2, D-4 §2, D-5 §2 — all traces resolve to ADR-0156/0157, :8:0 D-5/D-8, or ratified :8:1 deliverables |
| C-2 No semantic expansion | **PASS** | D-1 §8; D-4 §2 (zero new failure/surface classes); zero new doctrine, lifecycle states, authority/trust/discovery models |
| C-3 Revision 14 compliance | **PASS** | register.yaml L29 + changelog L43–69; seam.go L52–58/L177–192; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01; EI-9 |
| C-4 Fail-closed preservation | **PASS** | D-1 §5; D-3 §4 (all violations typed, closed); Realised-Empty ≠ success; nothing defaults success; provenance non-optional (FF-9, INV-8-9) |
| C-5 Certification traceability | **PASS** | D-5 §1/§3 (M6-6, CP4-C4, Understanding Capability Extension E-4 identified; evidence obligations stated) |
| C-6 No constitutional contact | **PASS** | B-1..B-5, R-1..R-6, the Understanding Boundary Clause and all settled determinations consumed unchanged (D-1 §1; D-3 §2; no challenge, no reopening; RC-1 closed status recorded, not relitigated) |

## 9. Success-condition assessment (commission §5)

| Success condition | Result |
|---|---|
| Candidate sets consumed only as candidate sets | **Achieved** — D-1 §3/§4; AC-8-2-1 PASS |
| ADR-0156 prohibitions preserved | **Achieved** — D-4 verdict: all PRESERVED, zero violations |
| M6-6 evidence established | **Achieved** — D-5 package complete and reviewable (AC-8-2-8 PASS) |
| No discovery semantics altered | **Achieved** — C-2 PASS; zero new semantics/grammar/runtime/surface classes |

## 10. Explicit non-objectives honoured

No implementation code; no production artefact; no discovery runtime or
grammar; no visibility policy; no ranking; no candidate materialisation;
no retrieval optimisation; no register declaration or CR-9 delta records
(:8:3 scope); no admission machinery (:8:3); no provenance-carriage
demonstrations (:8:4); no trust surfaces (:8:7); no replay machinery
(:8:5); no session-log, INDEX or tranche-map modification; no corpus,
ADR or D-CON amendment; no opening of any successor work package. All
thirteen standing pauses remain UNLIFTED; programme remains OPEN ·
ACTIVE-TRANCHE.

*End of ECOS-F:8:2 execution record.*
