# ECOS-F:8:4 Execution Record

> Work unit: **ECOS-F:8:4** — Provenance Carriage.
> Commission: **AUTHORITY-ECOS-F-8-4-COMMISSION-01** (verbatim at this
> directory: `ECOS-F-8-4-commission-authority-act.md`; EFFECTUAL UPON
> ISSUE — no date placeholder; none added). Tranche: ECOS-F:8 —
> Understanding Services on the Certified Registry Architecture.
> Date of execution: 2026-11-27.

---

## 1. Commission consumed

AUTHORITY-ECOS-F-8-4-COMMISSION-01 received verbatim and filed
unmodified at `ECOS-F-8-4-commission-authority-act.md`. The commission
opens ECOS-F:8:4 as the provenance-carriage work package of the
ECOS-F:8 Consumption Wave (with :8:2 and :8:3, per the tranche
work-package definition and :8:1 D-8/A5), implementing the approved
provenance posture established by AUTHORITY-ECOS-F-8-ARTEFACT-APPROVAL-01,
ECOS-F:8:0 D-3/D-5, ECOS-F:8:1 D-3, ADR-0157 and ECOS-CON-TRUST-01.
Objective: realise PR-1..PR-6 as the mandatory provenance carriage model
for the Understanding Artefact, preserve CR-5 append-only lineage,
establish FF-9 behaviour, maintain trust/provenance separation, and
establish M6-4/M6-8 evidence — under the binding Authority directives
"Trust is evaluated. Trust is not carried." and "Carried provenance ≠
trusted provenance" (commission §5).

## 2. Inputs consumed

- **Authority acts:** AUTHORITY-ECOS-F-8-4-COMMISSION-01 ·
  ADDENDUM-ECOS-F-8-CONSUMPTION-WAVE-01 (binding acceptance criteria;
  common C-1..C-6; ADDENDUM C AC-8-4-1..AC-8-4-9; gate PASS 9/9) ·
  AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 (RC-1 CLOSED; Revision 14
  the governing register baseline; filed one directory up at
  `../../AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01.md`) ·
  ECOS-CON-TRUST-01 (`../POST-7-RESTART/ECOS-CON-TRUST-01.md`; binding
  trust reconciliation record — Layer B confirmed and subsumed; Layer A
  conformant-by-absence; PR-1..PR-6 carriage consumption rule).
- **Tranche records (read-only):** ECOS-F-8-0-d3
  (registry-architecture impact review) · ECOS-F-8-0-d5
  (admission/discovery/trust consumption review) · ECOS-F-8-0-d8
  (approved artefact specification baseline) · ECOS-F-8-1-d1..d8, with
  **d3 (provenance carriage specification — the model realised)** and
  **d6 (invariant catalogue)** load-bearing · ECOS-F-8-1-execution-record
  (routed concerns register) · DECOR.md · session-log.md.
- **Certified corpus (consumed read-only, no reinterpretation):**
  ADR-0157 (D-4/D-5/D-6/D-8/D-10/D-11 — canonical chain, carriage floor,
  read-only evaluation, failure semantics, trust surfaces, format
  deferral) · ADR-0154 (named pipeline; FR-CAN-1) as reached through the
  :8:1 contracts · ADR-0151/ADR-0152 posture as cited · D-CON-1
  (CR-3/CR-5/CR-9).
- **Lattice estate (read-only evidence):**
  `contracts/register.yaml` — Revision 14 baseline (`revision: 14` L29;
  `supported_revisions` L151); `provenance_chain` machinery introduced at
  Revision 13 (changelog L70–91) and carried at Revision 14 (L222–307:
  per-element `must-answer` carriage, answering surfaces, FF-9/FF-3
  posture, `must_not` prohibition) · `internal/registryseam/seam.go` —
  `RegisterRevision = 14` construction pinning with drift refusal
  (L51–60, L187–192); outcomes are conditions, never records (L138–159).

## 3. Deliverables produced

| ID | Deliverable | File |
|---|---|---|
| D-1 | Understanding Artefact Provenance Specification | `ECOS-F-8-4-d1-provenance-specification.md` |
| D-2 | PR-1..PR-6 Carriage Model | `ECOS-F-8-4-d2-pr1-pr6-carriage-model.md` |
| D-3 | Monotonicity Verification (CR-5 compliance) | `ECOS-F-8-4-d3-monotonicity-verification.md` |
| D-4 | FF-9 Failure Model (unanswerable provenance behaviour) | `ECOS-F-8-4-d4-ff9-failure-model.md` |
| D-5 | Trust/Provenance Separation Review (no trust-state persistence) | `ECOS-F-8-4-d5-trust-provenance-separation-review.md` |
| D-6 | Certification Evidence Package (M6-4, M6-8, CP4-C3, CP4-C6) | `ECOS-F-8-4-d6-certification-evidence-package.md` |

Commission §3 mapping: D-1..D-4 realise the objective (PR-1..PR-6 · CR-5
· FF-9); D-5 demonstrates separation; D-6 packages M6-4/M6-8/
CP4-C3/CP4-C6 evidence. Every deliverable carries a certification-contact
(C-5) section and closes with the required footer.

## 4. Evidence verification method

- **Corpus verification:** ADR-0157 determinations D-4/D-5/D-6/D-8/
  D-10/D-11 read and cited at line level
  (`docs/adr/ADR-0157-registry-trust-and-provenance-model.md`
  L287–538); no ADR content altered or reinterpreted.
- **Register evidence:** `register.yaml` read for the Revision 14
  revision field, supported-revisions list, Revision 13/14 changelog
  comments, and the complete `provenance_chain` declaration
  (carriage model + six elements + answering surfaces); cited at line
  level in D-1 §3 and D-3 §4.
- **Seam evidence:** `seam.go` read for revision pinning, construction
  refusal of non-pinned revisions, and conditions-not-records outcomes;
  cited at line level in D-3 §4.
- **Tranche-record verification:** :8:0 D-3/D-5/D-8 and :8:1 d1..d8
  consumed; every invariant, validation obligation and routed concern
  cited by ID (INV-8-x, V-x, RC-x); RC-1 closure verified against
  AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 (§4: RC-1 DISPOSITIONED
  AND CLOSED).
- **Acceptance verification:** AC-8-4-1..AC-8-4-9 and C-1..C-6
  self-assessed per §6 below, each with an evidence pointer into the
  deliverables.
- **Restriction verification:** commission §4 restrictions checked per
  deliverable (see §6 C-4 row and D-1 §6, D-2 §6, D-5 §7).

## 5. Routed concerns

**No new trust-surface approach required a CR-3 route before
proceeding.** The closest-approach review (D-5 §7) examined every
design point against commission §5:

| ID | Concern | Disposition route |
|---|---|---|
| **RC-8-4-1 (recorded, no pause)** | PR-2 Authority Domain and PR-5 Delegation are authority-flavoured provenance elements; reviewed whether realising them approaches a trust surface. Finding: both are certified ADR-0157 D-4 elements over the :8:1 record blocks; a designation references authority and never confers it (ADR-0152 D-C/D-G); direct authority is a valid PR-5 answer (`register.yaml` L290–294). No new field was designed and no new trust semantics introduced — carriage only. | Recorded here for review visibility; **no CR-3 route raised**; if any successor work designs a concrete enrichment or authority-adjacent field, D-CON-1 CR-3 routes **before design proceeds** (obligation stated in D-1 §4 and D-5 §7) |
| **RC-8-4-2 (standing obligation)** | MAY-travel enrichment class (governance-metadata context) — no concrete enrichment field specified by :8:4. | Any future enrichment field approaching a trust surface routes under **D-CON-1 CR-3** before design (commission §5; D-1 §4; D-5 §7) |
| **RC-5 (carried, :8:1 D-8)** | PR-5 Delegation posture — no delegation relationship is created; any future delegation is a separate authority act. | **Remains routed**; not proceeded against in :8:4 |
| **RC-2..RC-4, RC-6 (carried, :8:1 D-8)** | Category value adoption (:8:3, RC-1 gate lifted); serialisation format (RC-3, none adopted — ADR-0157 D-11); AC-08-2/ADR-C11 bar (RC-4, untouched); Arbitrate conformant-by-absence (RC-6). | **Remain routed**; none proceeded against by :8:4 |
| **RC-1** | Register revision baseline | **CLOSED** per AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 §4; Revision 14 confirmed governing baseline (D-4; AN-2). :8:4 realised against Revision 14 throughout (C-3) |

No self-resolution of any routed concern occurred; no commission §4
restriction was approached, let alone crossed.

## 6. Acceptance self-assessment

### ADDENDUM C — ECOS-F:8:4 (gate: PASS 9/9)

| AC | Criterion | Status | Evidence pointer |
|---|---|---|---|
| AC-8-4-1 | PR-1 through PR-6 demonstrated | **PASS** | D-1 §3 (per-element carriage) + D-2 §2 (element-by-element realisation: production, attachment, carriage, extension) |
| AC-8-4-2 | CR-5 monotonicity holds in every tested scenario | **PASS** | D-3 §2 scenarios S-1..S-12 — append-only holds in all; S-9 covers the adversarial rewrite case (typed CR-5 violation, fail closed) |
| AC-8-4-3 | Lineage extension never rewrites prior provenance | **PASS** | D-3 §2 (S-2/S-3/S-4: enrichment appends; versioning creates a new chain and leaves the predecessor untouched; predecessor chain never merged or deleted) + D-2 §3 |
| AC-8-4-4 | FF-9 fail-closed behaviour demonstrated | **PASS** | D-4 §2 (per-element failure conditions) + §3 (lifecycle points) + §4 (nothing persists; no approximation; no partial-lineage exception; provenance never optional) |
| AC-8-4-5 | Trust outputs never travel as provenance | **PASS** | D-5 §3 (MUST-NOT-travel; INV-8-8; V-4; register `must_not`) + D-3 S-10 (prohibited-content extension rejected, typed) |
| AC-8-4-6 | No stored trust state exists | **PASS** | D-5 §4 check table (zero trust fields structurally excluded; no Trust Posture Record; never cached; INV-8-26/8-27/8-29) |
| AC-8-4-7 | No trust propagation path exists | **PASS** | D-5 §5 (Layer-B outcomes never travel with the artefact, in provenance, or across boundaries; read-only consumption; no output channel in the model; INV-8-28) |
| AC-8-4-8 | M6-4 evidence package complete and reviewable | **PASS** | D-6 §1 M6-4 row (evidence realised by this work unit) + §2 EO-1..EO-3 + D-1..D-4 as the reviewable substance |
| AC-8-4-9 | M6-8 evidence package complete and reviewable | **PASS** | D-6 §1 M6-8 row (carriage-side separation by :8:4; use-time evaluation demonstration noted as :8:7 scope) + §2 EO-4..EO-5 + D-5 §§2–5 |

**Result: PASS 9/9.**

### Common criteria (C-1..C-6)

| Criterion | Status | Evidence |
|---|---|---|
| C-1 Traceability to charter / artefact spec / certified doctrine | **PASS** | Every deliverable cites its governing authority at line level (ADR-0157 D-4/D-5/D-6/D-8/D-10/D-11; `register.yaml`; `seam.go`; :8:0 D-3/D-5/D-8; :8:1 d3/d6; ECOS-CON-TRUST-01; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01) — no untraced behaviour |
| C-2 No semantic expansion | **PASS** | Realisation only: the carriage elements, floor, monotonicity and failure behaviour are ADR-0157/:8:1 D-3 semantics consumed unchanged; no new doctrine, semantics, lifecycle states, authority models, trust models or discovery models introduced (D-1 §2; D-2 §6; D-5 §7) |
| C-3 Revision 14 compatibility | **PASS** | D-3 §4: `register.yaml` `revision: 14` (L29), `provenance_chain` machinery from Revision 13 carried at Revision 14 (L70–91, L222–307), `supported_revisions` L151, seam pinning/refusal (`seam.go` L51–60, L187–192), no-provenance-incompatibility finding (AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 F-4) |
| C-4 Fail-closed preservation | **PASS** | D-4 §4: provenance requirements never optional; nothing persists on failure; no ambiguity default open; no bypass; FF-9/FF-3 into FR-CAN-1 with no new classes; no certified fail-closed property weakened |
| C-5 Certification traceability | **PASS** | Affected claims identified in every deliverable (D-1 §5, D-2 §7, D-3 §5, D-4 §5, D-5 §8) and mapped comprehensively in D-6 (M6-4, M6-8, CP4-C3, CP4-C6; evidence obligations EO-1..EO-6) |
| C-6 No constitutional contact | **PASS** | No output reopens settled authority decisions, challenges B-1..B-5, challenges R-1..R-6, or challenges the Understanding Boundary Clause. B-1..B-5 and R-1..R-6 are consumed as invariant traces (:8:1 D-6 groups I-D/I-E); the Boundary Clause is honoured — the record exercises no authority (INV-8-16); no settled determination reopened (SP-1..SP-7 posture preserved; AUTHORITY-ECOS-REGISTER-BASELINE-ALIGNMENT-01 D-5 preserves all prior acts) |

## 7. Success-condition assessment

Commission §6:

| Condition | Status |
|---|---|
| PR-1 through PR-6 realised | ✔ D-1 §3; D-2 §2 |
| CR-5 preserved | ✔ D-3 (12-scenario verification; append-only; no partial-lineage exceptions) |
| FF-9 behaviour established | ✔ D-4 (typed, fail closed, nothing persists, no new classes) |
| Trust/provenance separation maintained | ✔ D-5 (no stored trust state; no propagation path; MUST-NOT-travel enforced; Layer A absent, Layer B at use only) |
| M6-4 and M6-8 evidence established | ✔ D-6 §1/§2 (M6-4 evidence realised by :8:4; M6-8 carriage-side evidence realised by :8:4, use-time evaluation demonstration remaining :8:7 scope per :8:1 D-7 §1 and :8:0 D-5 §3.4) |

All success conditions met. Commission §4 restrictions honoured in full
(§6 C-4 row; per-deliverable restriction-conformance sections). No
session-log, INDEX or tranche-map file was touched; no existing file was
modified; only the seven permitted deliverables were created.

*End of ECOS-F:8:4 execution record.*
