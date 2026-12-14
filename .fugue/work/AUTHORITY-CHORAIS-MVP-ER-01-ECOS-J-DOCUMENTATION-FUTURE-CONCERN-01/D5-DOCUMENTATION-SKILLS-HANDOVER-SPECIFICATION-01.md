# D5 — Documentation Skills Handover Specification

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 (+ ADDENDUM DOC-MATRIX-01)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed · **Date:** 2026-12-14
**Classification:** Documentation planning deliverable — no implementation, no skill construction
**Owning future concern:** ECOS-J-DEVELOPER-DOCUMENTATION-01 (ESSENTIAL, deferred to ECOS-J commissioning)

This specification defines how the instruction corpus hands over to future documentation-authoring skills (the parent commission §1: "consumed by the appropriate documentation skills as the remaining ECOS capabilities mature") and how the corpus is maintained under DOC-01..DOC-14. It is the parent-commission counterpart to DM-D9 (the DOC-MATRIX-01 skill-consumption specification); the two are cross-referenced and consistent.

---

## 1. Handover inputs

A future documentation skill receives, without needing Fugue governance history:

| Input | Location | Role |
|---|---|---|
| Designator catalogues | `docs/examples-matrix.md`, `docs/walkthrough-matrix.md`, `docs/tutorials-matrix.md` | What to generate, with readiness and evidence links |
| Tutorial journey template | D4 (this work dir) | Section structure T1–T10 and instruction-record fields I-1..I-15 |
| Fixture traceability | D6 (this work dir) | Fixture → test → family mapping and known gaps |
| Coverage map | D2 (this work dir) | Which of the 12 families are EXISTING / PARTIAL / MISSING |
| Scenario catalogue | D3 (this work dir) | Problem scenarios and feasibility per tutorial |
| Acceptance criteria | Parent §10 (DOC-01..14), mapped in §2 below | How generated output is judged |

## 2. Acceptance-criteria mapping (parent §10, DOC-01..DOC-14)

| Criterion | Enforced by |
|---|---|
| DOC-01 language families inventoried | D1 + D2 inventories; maintained additively |
| DOC-02 coverage mapped to accepted capabilities | D2 matrix realisation column; matrices' Realisation field |
| DOC-03 tutorial begins with a real-world problem | D4 T1; D3 problem scenarios |
| DOC-04 complete Chord source | D4 T5 (complete source, not fragments) |
| DOC-05 prerequisites and execution verified | D4 T3/T6; D6 fixture/test linkage |
| DOC-06 expected results demonstrated | D4 T7; matrices' Expected-outcome field |
| DOC-07 negative-path behaviour documented | D4 T8; matrices' Negative-cases field |
| DOC-08 governance and provenance explained | D2 governance family; WS-1/WS3-A governance evidence |
| DOC-09 examples pass chord-sanity-all | D6 links every executable designator to fixtures in the 118/118 corpus |
| DOC-10 runtime claims supported by execution evidence | Matrices' Runtime-evidence field; DOC-MATRIX-01 §7 restriction |
| DOC-11 deferred capabilities labelled accurately | EVIDENCE-PENDING populations (DM-D6); D3 warning notes |
| DOC-12 terminology consistent | Glossary alignment (docs/glossary.md) + review step |
| DOC-13 maintainable as contracts evolve | Additive-recording rule (DOC-MATRIX-01 §6); stable identifiers |
| DOC-14 skills consume corpus without Authority history | This specification + DM-D9; matrix self-containment |

## 3. Handover rules

1. **No reconstruction.** Skills consume the recorded matrices and templates; they do not re-derive requirements from `.fugue/` governance records (DOC-MATRIX-01 §7).
2. **No readiness inference.** A designator's existence never implies implementation; the recorded realisation level and evidence fields govern (DOC-MATRIX-01 §7 Important restriction).
3. **Evidence gates.** An executable example is generated only when its designator is READY-FOR-GENERATION and its fixtures/tests exist per D6; missing evidence is reported, not worked around.
4. **Additive maintenance.** New designators are added; existing identifiers are never renumbered, removed or silently replaced; every change records its originating commission (DOC-MATRIX-01 §6, DM-AC-14).
5. **Standing contribution.** Every subsequent MVP workstream (WS3-C, WS3-D, WS-5, WS-6, ECOS successor work) assesses the matrices as part of acceptance/closure evidence (DOC-MATRIX-01 §15).
6. **Destination discipline.** Generated examples follow `docs/examples/chord-example-*.md` conventions; walkthroughs `docs/examples/walkthroughs/`; tutorials `docs/examples/tutorials/` (new directory, created only by the future generation commission — not created by this corpus).
7. **Authority boundary.** Full documentation production and publication remain deferred to ECOS-J commissioning (parent §15); this corpus confers no such authority.

## 4. Known corpus limitations handed over

Recorded honestly so the future skill inherits accurate expectations (details in D1/D2/D6/D8):

- Zero existing user-facing coverage for System Probe, parallel execution, QUORUM/aggregates, qualified MVP-era references, interpolators, memory (D2: 0 EXISTING / 7 PARTIAL / 5 MISSING families).
- WS-4 realisation level is UNRECORDED in the programme record; treated conservatively as ≤R4 for generation-readiness purposes.
- Some legacy artefacts (e.g. `tests/fixtures/scena/memory.chord`, `docs/examples/chord-example-persona-compatibility.md`, HITL-era interpolation tests) predate the deferred workstreams and must NOT be cited as capability evidence (D3 warnings).
- `.fugue/future/` routing gaps flagged in D8 (e.g. RC-I11-1/RC-P4-1 routed to ECOS-J without a `.fugue/future/` record) are Authority-flagged items, not Executor-actionable.

---

End of D5.
