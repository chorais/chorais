# ECOS-F:9:2 — D-5: Constraint Model (BX-9 and SR in Normative Specification Language)

> Deliverable of ECOS-F:9:2 (commission §5 D-5; specification only).
> Executor: Fugue agent · Date: 2026-11-27. Commission questions served:
> AC-9-2-5, AC-9-2-7.
>
> **Status: SPECIFICATION CANDIDATE** — PROPOSED, not ratified. This
> deliverable maps the ratified constraints into normative specification
> language ("SHALL" clauses, NSR-1..NSR-7) and verifies the ECOS-F:9:2
> specification estate against them. It modifies nothing: BX-9-1..BX-9-9
> and SR-1..SR-7 are consumed verbatim as ratified by
> AUTHORITY-ECOS-F-9-1-REVIEW-01 AD-3..AD-5.

## 1. Namespace note

The ratified boundary exclusions are recorded as **BX-9-1..BX-9-9**
(AD-9 renaming; historical labels EX-9-1..EX-9-9 preserved for
traceability). Historical documents in this directory retain EX-9
labels; all future F:9 work — including this specification estate —
uses BX-9 labels. No semantic change is authorised by the renaming
(AD-9).

## 2. Normative restatements of the separation requirements (NSR-1..NSR-7)

- **NSR-1 (from SR-1, Re-evaluation never grants).** Every RE-EVALUATE
  outcome and every lifecycle record SHALL be a proposal, record,
  finding or typed failure. No lifecycle surface SHALL contain any path
  by which an elevation, status change, determination, artefact
  construction or lifecycle state transition is effected. Zero grant
  paths SHALL exist (REQ-9-05; PO-1/PO-5; LC-6).
- **NSR-2 (from SR-2, certified path only).** All lifecycle surfaces —
  stimulus handling, scheduling, projection, review, re-evaluation —
  SHALL consume the demonstrated governed execution path (certified
  Store seam, determination runtime, admission pathway, Registry Seam).
  No lifecycle surface SHALL rebuild persistence, admission or
  determination machinery (REQ-9-01; A-1/A-2; RI-4 admissibility).
- **NSR-3 (from SR-3, trust use-time only).** Trust SHALL be consumed at
  use time only. No lifecycle mechanism SHALL cache, persist, propagate
  or convert a trust verdict into provenance (REQ-9-07; A-3; PO-3).
- **NSR-4 (from SR-4, provenance monotonicity).** Every lifecycle-produced
  record SHALL append CR-5 AppendOnlyLineage provenance. No lifecycle
  mechanism SHALL rewrite, delete or truncate existing lineage
  (REQ-9-02/REQ-9-06; PO-4).
- **NSR-5 (from SR-5, canonical boundary identifiers).** Any
  Engram-adjacent interaction in F:9 specification, implementation,
  evidence or validation SHALL reference canonical B-1..B-5 identifiers;
  DP-6-5 rows remain source mapping only (AUTHORITY-RC-8-6-1-DISPOSITION-01
  CD-2). Re-evaluation SHALL consume Understanding artefacts and SHALL
  NOT construct or govern them (BX-9-8; PO-2).
- **NSR-6 (from SR-6, single-node posture).** No F:9 surface SHALL
  assume, create or require distributed execution machinery. Governed
  consumption of distributedly-originating artefacts SHALL remain
  permitted (BX-9-1 clarification AD-4; REQ-9-09; PO-6; M7-9).
- **NSR-7 (from SR-7, doctrine contact discipline).** Any specification
  or implementation proposal that approaches a BX-9 exclusion or a
  governing constraint SHALL route to the Authority under D-CON-1 CR-3
  and pause affected work; no automatic resolution SHALL occur.

## 3. BX-9 exclusion mapping into the specification

| BX-9 | Exclusion (ratified content) | Specification consequence | Enforced by |
|---|---|---|---|
| BX-9-1 | Distributed runtime machinery; distributed discovery execution; federation runtime; mesh propagation — excluded. Governed consumption of distributedly-originating artefacts — permitted. Distributed discovery and distributed execution distinct, never conflated (AD-4 clarification) | The input model admits distributedly-originating inputs (A-6); no output, surface or machinery assumes distribution | REQ-9-09; NSR-6; PO-6; A-6 |
| BX-9-2 | Platform surfaces (auth, secrets, operational exposure) → ECOS-F:10 | No REVAL field, outcome class or lifecycle record touches platform configuration or exposure surfaces | PO-10; NSR-2 |
| BX-9-3 | Advanced repository operations → ECOS-F:11 | Lifecycle machinery consumes the Store seam; it performs no advanced repository operations | PO-10; NSR-2 |
| BX-9-4 | Provider onboarding → ECOS-G | Provider contact limited to consuming provider-neutral capability (M6-9); FCQR-8-03 remains a forward question | PO-9 |
| BX-9-5 | Registry Architecture / ADR / D-CON modification — prohibited (Authority-only) | The specification estate is itself candidate-grade; no clause modifies doctrine; REVAL outcomes cannot carry doctrine effects | PO-7; NSR-7 |
| BX-9-6 | Paused-capability opening — prohibited (A1-gated) | Pause-gated lifecycle elements (e.g. "as pause permits" scheduling) remain UNLIFTED; A-7 makes pause-gated content inadmissible | PO-8; A-7; LC-4 |
| BX-9-7 | Trust persistence/propagation/scheduler-driven trust decisions/runtime trust caching — prohibited | The entire lifecycle model is use-time-trust | PO-3; NSR-3; REQ-9-07 |
| BX-9-8 | Understanding redefinition; Engram construction or governance by re-evaluation — prohibited | RI-1 is read-only consumption through S-3 contracts; outcome space contains no construction class | PO-2; NSR-5; A-4 |
| BX-9-9 | FCQR-8-03 as scope — prohibited (forward question only) | Provider-variance evidence question is dispositioned at certification mapping (:9:3 recommendation, D-7); no scope absorbed | D-7 §2; PO-9 posture |

## 4. Specification-estate conformance check (AC-9-2-7)

| Deliverable | BX-9 conflicts | SR conflicts |
|---|---|---|
| D-1 Concept Model | None — namespace proposal is implementation-stage, candidate-grade | None — REQ-9-01..REQ-9-10 are direct NSR carriers |
| D-2 Input Model | None — A-6 implements the BX-9-1 consumption/execution distinction | None — A-1..A-7 operationalise NSR-2/3/4/5/6 |
| D-3 Outcome Model | None — PO-1..PO-10 mirror the exclusion set | None — RO space closes every grant route |
| D-4 Lifecycle Model | None — LC-1..LC-6 terminate only in records/outcomes/governance acts | None — every LC clause reduces to an NSR |
| This deliverable | n/a (mapping itself) | n/a |

**Check result: zero conflicts.** The specification estate is
constraint-conformant at candidate grade; the Authority's AD-13
evaluation frame (S-1..S-4, BX-9-1..BX-9-9, SR-1..SR-7, M7-1..M7-10) is
satisfiable by the estate as written.

## 5. Finding

**F-9-2-D5-1.** BX-9-1..BX-9-9 and SR-1..SR-7 are fully expressed in
normative specification language: NSR-1..NSR-7 (SHALL-form separation
requirements) plus the BX-9 mapping table binding each exclusion to its
specification consequence and enforcing clauses. The estate exhibits no
conflict with any ratified constraint. AC-9-2-5 and AC-9-2-7 are served
at candidate grade.

*End of D-5.*
