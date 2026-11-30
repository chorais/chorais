# ECOS-F:9:3 — D-5: Certification Mapping (M7-1..M7-10 × CP4-C1..CP4-C8)

> Deliverable of ECOS-F:9:3 (commission §5 D-5; specification only, no
> implementation). Executor: Fugue agent · Date: 2026-11-27. Commission
> questions served: Q3, Q4 (AC-9-3-5, AC-9-3-6).
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. Produced
> inside the ratified perimeter; consumes the accepted ECOS-F:8
> certification estate (CP4-C1..CP4-C8; no CP-5) without modification.

## 1. The extension model (Q4) — no new certification family, no CP-5

The F:9 certification estate is an **extension of CP-4 by added
demonstrations, not a new certification family**:

- **CEM-9-1 — Demonstration extension, not component extension.** F:9
  adds new *required demonstrations* against the existing CP4-C1..C8
  component set. It creates **no** new certification component, family
  or floor. **CP-5 DOES NOT EXIST** (reaffirming the accepted F:8
  determination; AUTHORITY-ECOS-F-8-TRANCHE-CLOSURE-REVIEW-01 AD-4).
- **CEM-9-2 — Floor re-demonstration is inherited.** CP4-C5 (CP-1/
  CP-2/CP-3 floor revalidation) and the CP-4 floor obligations
  re-demonstrate unchanged at F:9 certification; no regression
  tolerance (CP3-C5 lineage).
- **CEM-9-3 — Traceability shape follows :8:10.** F:9 certification
  assembly (:9:6) shall produce the same traceability shape accepted
  for F:8: milestone claims (M7-1..M7-10) mapped to specifications,
  implementations, evidence, tests and repository references.
- **CEM-9-4 — Milestone mapping unchanged.** M7-1..M7-10 are consumed
  verbatim from AUTHORITY-M-7-DEFINITION-01 (N-4); this deliverable
  maps them, never modifies them.
- **CEM-9-5 — Certification obligations before M-7 may be certified.**
  M-7 may be certified only when: every M7-n has a completed
  demonstration per §2; CP4-C1..C8 re-demonstrations are complete
  (CEM-9-2); the certification package is assembled and reviewed
  (:9:6 posture); and independent validation confirms (M7-10 →
  :9:V-01).

## 2. Certification mapping table (M7-1..M7-10 × CP4-C1..C8)

| Milestone | Governing specification basis | CP-4 components exercised | Required demonstrations (CD-9) | Acceptance evidence (AE-9) |
|---|---|---|---|---|
| **M7-1** — realised RE-EVALUATE capability exists | REQ-9-01..10; D-1 :9:2 | **CP4-C1** (execution realised — extended to re-evaluation execution); **CP4-C8** (repository truth of the implementation) | **CD-9-1** — live REVAL request→outcome execution on the certified estate | Executable demonstrations; repository references |
| **M7-2** — Understanding consumable as re-evaluation input | UCC-9-1..7; LIC-9; RI-1; A-1..A-7 | **CP4-C1**; **CP4-C7** (certified-artefact consumption — Understanding lineage of M5-2/M6); **CP4-C6** (provider-neutral posture) | **CD-9-2** — admitted `ecos/understanding/<name>@<version>` artefacts consumed in live re-evaluations, provider-neutrally | Consumption demonstrations; M6-9 equivalence posture evidence |
| **M7-3** — deterministic outcomes for equivalent inputs | REQ-9-03; SCH-9-4; TRG-9-4; PRJ-9-3; SCR-9-4 | **CP4-C2** (correctness verified — determinism); **CP4-C5** (replay floor revalidation) | **CD-9-3** — deterministic-reproduction demonstrations: same pinned input set → identical outcome class and content | Reproduction runs incl. pinned schedule/timing (TC-9-2); replay context integrity |
| **M7-4** — provenance-traceable re-evaluation | REQ-9-02/06; NSR-4; A-5; SPR-9-2 | **CP4-C8** (repository truth — lineage inspection); provenance floor obligations | **CD-9-4** — full lineage reconstruction: trigger → stimulus → request → outcome → routing → closure | Lineage inspection demonstrations; monotonicity checks (CR-5) |
| **M7-5** — never persists trust content | REQ-9-07; NSR-3; A-3; PO-3; UCC-9-5 | **CP4-C3** (trust consumption certified — use-time posture extended to lifecycle) | **CD-9-5** — no-verdict-persistence demonstration across all lifecycle surfaces; use-time consumption shown | Persistence scans + use-time demonstrations; separation-doctrine checks |
| **M7-6** — replay doctrine respected | REQ-9-08; TC-9; RP-1..RP-6/FM-1..FM-5 lineage | **CP4-C2**; **CP4-C5** (replay floor) | **CD-9-6** — pinned-input replay, typed fail-closed handling, verdict-free replay reporting; nil/degraded resolver-state exercise | Replay demonstrations incl. fail-closed cases |
| **M7-7** — boundary doctrine respected | NSR-5; BPC-9-1..6; IP/IX/BV posture | **CP4-C4** (governance-boundary verification — extended to lifecycle surfaces) | **CD-9-7** — boundary-conformant Understanding consumption; typed refusal exercises on canonical B-1..B-5; zero prohibited crossings | Boundary evidence on canonical identifiers; refusal-path records |
| **M7-8** — governed, auditable lifecycle progression | SPR-9-1..6; RST-9; RVW-9; LC-6 | **CP4-C4**; **CP4-C8** (audit-truth) | **CD-9-8** — audit demonstration: every progression traceable to records and governance acts; zero authority effect from machinery transitions | Audit-trail reconstruction demonstrations |
| **M7-9** — no distributed execution required | NSR-6; REQ-9-09; A-6; SPR-9-6 | **CP4-C4** (single-node posture under SI-1) | **CD-9-9** — single-node operation posture; governed consumption of distributedly-originating inputs shown | Posture evidence; A-6 consumption demonstrations |
| **M7-10** — independent validation confirms | Adopted baseline: :9:6 assembly → :9:V-01 validation | **All CP4-C1..C8** (whole-floor revalidation through validation) | **CD-9-10** — assembled certification package (:9:6) with complete traceability; disproof-favouring validation (:9:V-01) | Validation determination vs the assembled estate (PASS / PASS WITH OBSERVATIONS posture) |

## 3. CP4-C1..C8 relationships documented (AC-9-3-6)

| CP-4 component | F:9 relationship |
|---|---|
| **CP4-C1** Knowledge execution realised | Extended: re-evaluation execution (M7-1) joins knowledge execution as realised governed execution |
| **CP4-C2** Determination correctness verified | Extended: determinism of re-evaluation outcomes and lifecycle machinery (M7-3, M7-6) |
| **CP4-C3** Trust consumption certified | Extended: use-time trust posture held across lifecycle machinery (M7-5) |
| **CP4-C4** Governance-boundary verification | Extended: zero-grant verification across every lifecycle surface (M7-7, M7-8, M7-9) |
| **CP4-C5** CP-1/CP-2/CP-3 floor revalidation | Re-demonstrated unchanged (CEM-9-2); replay floor re-exercised via M7-3/M7-6 |
| **CP4-C6** Provider and restart certification | Extended: provider-neutral consumption posture (M7-2; FCQR-8-03 answer in D-6) |
| **CP4-C7** Evolution-candidate certification | Extended: certified-artefact (Understanding) consumption lineage (M7-2) |
| **CP4-C8** Repository truth inspection | Extended: lineage/audit truth of re-evaluation and lifecycle records (M7-1, M7-4, M7-8) |

## 4. Explicit non-creation determinations (commission-mandated)

- **No new certification family is created** by the F:9 estate.
- **No CP-5 is created**; the term CP-5 appears in this submission only
  in its negative determinations.
- No CP4-C1..C8 component is redefined, weakened or repurposed; each
  gains at most added demonstrations.
- The mapping modifies no doctrine, no ADR, no D-CON and no accepted
  F:8 certification claim (including the narrowed digest-claim posture,
  UCC-9-6).

## 5. Finding

**F-9-3-D5-1.** The certification model is defined: every M7-n maps to
governing specification clauses, exercised CP-4 components, a required
demonstration (CD-9-1..CD-9-10) and acceptance evidence (AE-9); every
CP4-C1..C8 relationship is documented as extension-by-demonstration.
The estate creates no new certification family and no CP-5, and
certification of M-7 is conditioned on complete demonstrations, floor
re-demonstration, assembly (:9:6) and independent validation (:9:V-01)
(CEM-9-5). AC-9-3-5 and AC-9-3-6 are served at candidate grade.

*End of D-5.*
