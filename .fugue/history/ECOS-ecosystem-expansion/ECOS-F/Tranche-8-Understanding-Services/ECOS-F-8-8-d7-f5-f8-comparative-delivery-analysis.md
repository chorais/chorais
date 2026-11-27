# ECOS-F:8:8 — D-7 F:5–F:8 Comparative Delivery Analysis

> Work unit: **ECOS-F:8:8** — Specification Sufficiency & Realisation
> Readiness Review (review commission). Commission:
> **AUTHORITY-ECOS-F-8-8-COMMISSION-01** (verbatim at this directory:
> `ECOS-F-8-8-commission-authority-act.md`). Date: 2026-11-27.
>
> **REVIEW COMMISSION — REVIEW ONLY.** This deliverable performs
> assessment only: it implements no runtime machinery and no
> Understanding capability; it alters no replay, trust or provenance
> doctrine, no Registry Architecture, no accepted ECOS-F:8 output, no
> ADR and no D-CON register (commission §6). Settled authority
> positions are consumed by citation, never reinterpreted. Any
> constitutional ambiguity encountered is routed, not resolved.
> This analysis compares tranches ECOS-F:5, F:6, F:7 and F:8 on
> specification completion, implementation completion, validation
> completion and tranche closure readiness (commission §5 D-7). It
> determines no closure pathway and renders no closure act.

---

## 1. Sources consumed

- ECOS-F:5 closure: `Tranche-5-Behaviour-Invariants/ECOS-F-5-tranche-closure-determination.md` (recorded verbatim 2026-11-20); inter-tranche state `state/prior-tranche-ECOS-F-5-superseded.md`.
- ECOS-F:6 closure: `Tranche-6-Discovery-Query/ECOS-F-6-tranche-closure-determination.md` (recorded verbatim 2026-11-20); inter-tranche state `state/prior-tranche-ECOS-F-6-superseded.md`.
- ECOS-F:7 closure: `Tranche-7-Knowledge-Execution-Determinations/ECOS-F-7-tranche-closure-determination.md` (recorded verbatim 2026-11-22); inter-tranche state `state/prior-tranche-ECOS-F-7-superseded.md`.
- ECOS-F:8 current state: the accepted work-unit chain :8:0..:8:7 with authority reviews filed in this directory (CONSUMPTION-WAVE-REVIEW-01; :8:5/:8:6/:8:7 REVIEW-01), and the Lattice repository at certified commit `68f3ae6` (read-only verification, D-3 of this review).
- F:5/F:6 implementation traces in lattice (read-only grep): the certified estate's behaviour, discovery, query, assessment, determination and certification machinery (`internal/behaviour/`, `internal/discovery/`, `internal/query/`, `internal/assessment/`, `internal/determination/`, `internal/semantic/`, `internal/certify/`, `cmd/semantic-matrix`, `cmd/lattice`, `cmd/certify`, `cmd/restartcheck`) constitutes the executable record of F:5/F:6/F:7 delivery, consistent with those tranches' repository-truth findings.

## 2. Comparative matrix

| Dimension | ECOS-F:5 — Behaviour & Invariants | ECOS-F:6 — Discovery & Query | ECOS-F:7 — Knowledge Execution & Determinations | ECOS-F:8 — Understanding Services |
|---|---|---|---|---|
| **Specification completion** | Complete (charter-executed; C-1 charter obligations fulfilled) | Complete (charter-executed; C6-1 no commissioned work unit open) | Complete (APPROVED CHARTER EXECUTED; complete work-unit chain :7:0..:7:5) | Complete at specification grade (D-1 of this review: all seven Q1 families plus cross-cutting estates complete; :8:0..:8:7 COMPLETE·ACCEPTED) |
| **Implementation completion** | Implemented: B-1 semantic-invariant engine, B-2..B-7, B-12, X-12 runtime code; production invocation surfaces NOT wired (OBS-V01-A, non-blocking) | Implemented: B-8 discovery seven-stage pipeline, B-9 query IA-04 §1–§18, invocation infrastructure in production `cmd/lattice` binary | Implemented: B-11 assessment runtime, determination runtime, FF-EVOLUTION-CANDIDATE / FB-GOVERNANCE-RECORDS persistence via certified Store seam, 42 fixtures / 22 seeds / 3 corpus runners, SD-1 chain extended to 11 phases | **Zero code files amended** (CONSUMPTION-WAVE-REVIEW-01 RF-8; :8:6 review §5); lattice remains at certified commit 68f3ae6; specifications designate realised certified substrate but instantiate nothing |
| **Validation completion** | ECOS-F:5:V-01 Independent Validation **PASSED** (semantic execution, behaviour reality, governance boundaries, provider equivalence, restart equivalence, repository truth survived adversarial review; no shadow implementations, no documentation-as-implementation) | ECOS-F:6:V-01 Independent Validation **PASSED** (adversarial validation; certification and validation both concluded Specification → Code; no documentation-only implementation claim) | ECOS-F:7:V-01 **VALIDATED WITH OBSERVATIONS** — ACCEPTED & CLOSED (0 blockers, 0 material findings, 0 sustained challenges; observations V-F-1..V-F-5 tranche-history only, non-blocking) | **Not applicable yet** — ECOS-F:8:V-01 not opened; behavioural demonstration expressly reserved as future work (:8:5 REVIEW AB-3; :8:6 REVIEW AB-2/AB-3) |
| **Tranche closure readiness** | CLOSED 2026-11-20 (CP-2 ACHIEVED; M-3 ACHIEVED; effective immediately upon recording) | CLOSED 2026-11-20 (CP-3 ACHIEVED; M-4 ACHIEVED) | CLOSED 2026-11-22 (CP-4 ACHIEVED AND VALIDATED; M-5 ACHIEVED AND VALIDATED; programme entered DORMANT; ECOS-F:8 later reactivated by authority) | OPEN · ACTIVE-TRANCHE; :8:0..:8:7 COMPLETE·ACCEPTED; :8:8 (this review) in execution; :8:V-01 not opened; M6-10 both evidence halves DEFINED, final certification reserved to :8:8/:8:V-01 stages and beyond (:8:6 REVIEW AD-9); all thirteen standing pauses UNLIFTED |

## 3. Headline delivery grades

| Tranche | Delivery grade (one line) |
|---|---|
| ECOS-F:5 | **Realised, certified, validated, closed** — specification → implementation → certification (CP-2/M-3) → independent validation PASSED, with recorded residual wiring debt (OBS-V01-A) |
| ECOS-F:6 | **Realised, certified, validated, closed** — specification → implementation → certification (CP-3/M-4) → adversarial independent validation PASSED, production-binary invocation included |
| ECOS-F:7 | **Realised, certified, validated, closed** — specification → implementation → certification (CP-4/M-5) → independent validation with 0 blockers/0 material findings; programme then dormant |
| ECOS-F:8 | **Specified, not realised; validation and closure pending** — specification-grade estate complete and accepted (:8:0..:8:7) over a certified realised substrate, zero code amended, M6-10 evidence defined but uncertified, :8:V-01 not opened |

## 4. The structural difference, stated precisely

F:5, F:6 and F:7 were **realisation tranches**: each transformed its
charter into executable repository artefacts, certified that
behaviour (CP-2/CP-3/CP-4), and survived independent validation
against the code. Their closure determinations each verified
repository truth (no shadow implementations, no
documentation-as-implementation).

ECOS-F:8 is the programme's first **specification-grade delivery
tranche** in this comparison: its accepted outputs are specifications,
classifications, mappings, contracts, evidence models and verification
records that *consume* the certified REGISTRY-ARCHITECTURE estate —
Register Revision 14, the Registry Seam, admission, provenance and
trust machinery — without amending it. The Authority has expressly
accepted this posture: "ECOS-F:8 amended zero code files … consistent
with the tranche's integration-first and specification-first posture"
(CONSUMPTION-WAVE-REVIEW-01 RF-8) and "No code implementation has been
authorised or accepted under ECOS-F:8" (:8:6 review §5). The closure
doctrine applied to F:5–F:7 (repository truth against behaviour) has
therefore not yet been applied to F:8, because F:8 has no behaviour of
its own to validate — the full M6-1..M6-10 aggregate and the CP4
extension remain at preparatory-evidence grade (CONSUMPTION-WAVE-REVIEW-01
AD-5; :8:6 REVIEW RF-9/AD-9).

## 5. Closure readiness implication (recorded, not determined)

Relative to the F:5–F:7 precedent, ECOS-F:8 cannot close on the same
evidence pattern until the behavioural-demonstration, validation and
final-certification stages defined by its own accepted estate have
been executed: the M6-10 replay half (E-1..E-5, :8:5) and Engram half
(EB-1..EB-8, :8:6) are defined; final certification is reserved to the
:8:8/:8:V-01 stages and beyond (:8:6 REVIEW AD-9); and :8:V-01 is not
opened. What the F:5–F:7 precedent does establish is the shape of the
remaining path (certification assembly → independent validation →
closure act) — a pathway question reserved to the Authority under
commission §9, informed by but not determined by this analysis.

Routed items carried into any subsequent stage, cited not resolved:
the replay-input carriage-shape ambiguity (D-CON-1 CR-3; demonstration-stage
evaluation) and RC-8-6-1 boundary-claim labelling divergence (D-CON-1
CR-3; disposition recommended before/during :8:8).

## 6. Acceptance-criteria mapping

| Criterion | Status | Evidence |
|---|---|---|
| AC-8-8-7 — F:5–F:8 comparison completed | COMPLETED | §2 four-tranche matrix across all four commission dimensions; §3 headline grades; §4 structural analysis |
| C-3 (support) — all closure pathways evaluated | SUPPORTED (partial) | §5 records the F:5–F:7 closure precedent and F:8's outstanding stages; full pathway evaluation belongs to D-6 of the commission (outside this review's four-file mandate) |
| C-2 — No accepted determination altered | SATISFIED | All tranche states cited from recorded closure acts, prior-tranche state files and accepted :8 authority reviews; nothing reinterpreted |

*End of D-7.*
