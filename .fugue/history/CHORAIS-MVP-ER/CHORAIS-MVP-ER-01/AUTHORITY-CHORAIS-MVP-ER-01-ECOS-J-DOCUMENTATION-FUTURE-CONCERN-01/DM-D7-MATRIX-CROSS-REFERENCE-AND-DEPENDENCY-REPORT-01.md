# DM-D7 — MATRIX CROSS-REFERENCE AND DEPENDENCY REPORT 01

**Addendum:** ADDENDUM DOC-MATRIX-01 (parent AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed · **Date:** 2026-12-14
**Classification:** Documentation planning deliverable DM-D7. Recording and traceability only; no documentation generation.

---

## 1. Purpose

Demonstrates DM-AC-10 ("Cross-matrix dependencies are explicit") by recording the actual dependency edges present in the three matrices, verifying they are declared in-matrix rather than implicit, and identifying the gaps that remain (with recorded treatment).

## 2. Population verified

| Matrix | File | Designators | Readiness |
|---|---|---|---|
| Examples | `docs/examples-matrix.md` | DOC-EX-001..034 (34) | 33 READY-FOR-GENERATION, 1 EVIDENCE-PENDING (DOC-EX-034 MCP placeholder) |
| Walkthroughs | `docs/walkthrough-matrix.md` | DOC-WT-001..006 (6) | 4 READY-FOR-GENERATION, 2 EVIDENCE-PENDING (DOC-WT-005 WS3-D, DOC-WT-006 WS-5) |
| Tutorials | `docs/tutorials-matrix.md` | DOC-TUT-001..010 (10) | 6 READY-FOR-GENERATION, 4 EVIDENCE-PENDING (DOC-TUT-005 WS3-C, DOC-TUT-006 WS3-D, DOC-TUT-009 WS-5, DOC-TUT-010 WS-6/Lattice) |
| **Total** | — | **50** | **43 READY-FOR-GENERATION, 7 EVIDENCE-PENDING** |

## 3. Dependency model

The declared content hierarchy is: **examples → walkthroughs → tutorials**. A tutorial consumes examples and walkthroughs; a walkthrough consumes examples; examples are leaf content units tied to one principal capability. No reverse dependency (example depending on tutorial/walkthrough) is declared anywhere in the matrices.

## 4. Recorded cross-matrix dependency edges

### 4.1 Tutorial → walkthrough/example dependencies (from `tutorials-matrix.md` "Required examples / Required walkthroughs" fields)

| Tutorial | Required examples | Required walkthroughs |
|---|---|---|
| DOC-TUT-001 System-information collection | EX-002, EX-018, EX-021 | WT-001, WT-002 |
| DOC-TUT-002 Personalised greeting | EX-001, EX-002, EX-003, EX-004 | WT-001 |
| DOC-TUT-003 Parallel engineering checks | EX-017, EX-018, EX-020, EX-021, EX-024, EX-026, EX-027, EX-028, EX-031 | WT-002, WT-004 |
| DOC-TUT-004 Release-readiness assessment | EX-008, EX-010, EX-023, EX-027, EX-028, EX-029, EX-030 | WT-003, WT-004 |
| DOC-TUT-005 Data transformation (WS3-C placeholder) | UNRECORDED (pending WS3-C) | — |
| DOC-TUT-006 Memory-backed workflow (WS3-D placeholder) | UNRECORDED (pending WS3-D) | pairs with WT-005 |
| DOC-TUT-007 Governed tool execution | EX-006, EX-014, EX-030, EX-033 | WT-001, WT-004 |
| DOC-TUT-008 Custom plugin development | EX-001, EX-002, EX-003, EX-004 | WT-001 |
| DOC-TUT-009 Multi-persona analysis (WS-5 placeholder) | UNRECORDED (pending WS-5) | pairs with WT-006 |
| DOC-TUT-010 Knowledge-enriched orchestration (WS-6/Lattice placeholder) | UNRECORDED | — |

### 4.2 Walkthrough → example dependencies (from `walkthrough-matrix.md` "Required examples" fields)

| Walkthrough | Required examples |
|---|---|
| DOC-WT-001 | EX-001, EX-002, EX-003, EX-004, EX-006, EX-007 |
| DOC-WT-002 | EX-002, EX-017, EX-021, EX-024, EX-026, EX-028 |
| DOC-WT-003 | EX-002, EX-008, EX-010, EX-011 |
| DOC-WT-004 | EX-020, EX-021, EX-027, EX-028, EX-029, EX-030, EX-031, EX-032 |
| DOC-WT-005 (WS3-D placeholder) | UNRECORDED (pending WS3-D) |
| DOC-WT-006 (WS-5 placeholder) | UNRECORDED (pending WS-5) |

### 4.3 Coverage verification

- Every EVIDENCE-PENDING placeholder (EX-034, WT-005, WT-006, TUT-005/006/009/010) declares its dependencies UNRECORDED or NONE, correctly refusing to cite legacy artefacts (`tests/fixtures/scena/memory.chord`, `docs/examples/chord-example-persona-compatibility.md`, HITL interpolation tests) as capability evidence (D3 warnings carried through).
- All 25 example designators cited by tutorials/walkthroughs resolve to existing DOC-EX entries; no dangling reference.
- No tutorial or walkthrough claims a capability beyond the recorded realisation level of its consumed designators (realisation propagation is enforced at generation time by DM-D9, not assumed here).
- Each tutorial's "suggested next tutorial" edge is declared in-matrix (e.g. TUT-001 → TUT-003), forming the learning-progression chain required by addendum §8.3.

## 5. Gaps and recorded treatment

| Gap | Treatment |
|---|---|
| Pure WS-4 fixture paths UNRECORDED in WS-4-derived designators (fixture evidence terminates at test families) | Carried in matrices as explicit UNRECORDED; identified per addendum §11; resolution due at generation readiness, not blocking DESIGNATED/READY status for non-executable claims |
| Placeholder dependencies (WS3-C/D, WS-5, WS-6, MCP) | EVIDENCE-PENDING; reconsideration trigger = capability acceptance (DOC-MATRIX-01 §15 standing contribution requirement) |
| Documentation-output links (D6: evidence chains terminate at "Runtime test") | Expected at GENERATED/VALIDATED stage per D6; not a current defect |

## 6. Determination

Cross-matrix dependencies are explicit, resolvable and correctly asymmetric (DM-AC-10 satisfied). No designator claims an unsupported capability (DM-AC-08); deferred capabilities remain visibly deferred (DM-AC-06).

---

End of DM-D7.
