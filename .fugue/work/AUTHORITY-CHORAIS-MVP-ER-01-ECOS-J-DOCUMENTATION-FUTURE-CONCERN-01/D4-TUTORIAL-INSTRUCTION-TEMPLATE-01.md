# D4 — Tutorial Instruction Template

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01 (+ ADDENDUM DOC-MATRIX-01)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed · **Date:** 2026-12-14
**Classification:** Documentation planning deliverable — no implementation, no tutorial production
**Owning future concern:** ECOS-J-DEVELOPER-DOCUMENTATION-01 (ESSENTIAL, deferred to ECOS-J commissioning)

This template is the reusable structure every tutorial instruction record (commission §8) and every generated tutorial (commission §5) SHALL follow. It exists so that a future documentation-authoring activity under ECOS-J can produce tutorials without reconstructing the Authority discussions behind this corpus (DOC-14).

---

## 1. Instruction-record structure (commission §8)

Every tutorial instruction record produced from the matrices (or added later under the additive rule, DOC-MATRIX-01 §6) SHALL carry:

| # | Field | Source / rule |
|---|---|---|
| I-1 | Tutorial identifier | Stable DOC-TUT-NNN designator (tutorials-matrix.md); never renumbered |
| I-2 | Target audience | Developer experience level assumed |
| I-3 | Problem scenario | Realistic task; why a Chord composition is appropriate (T1) |
| I-4 | Learning objectives | What the reader can do after completion |
| I-5 | Required Chord concepts | Language/runtime concepts exercised |
| I-6 | Required implementation capabilities | Accepted capabilities with realisation level (R1–R5) |
| I-7 | Relevant .chord fixtures | Canonical fixture paths; traceability per D6 |
| I-8 | Runtime conformance evidence | Test names/ suites actually proving the claims |
| I-9 | Proposed tutorial structure | T1..T10 journey (below) |
| I-10 | Required diagrams or examples | Planned visuals/cross-linked examples (DOC-EX-NNN) |
| I-11 | Expected outputs | Observable successful behaviour (T7) |
| I-12 | Negative-path scenarios | Realistic mistakes and diagnostics (T8) |
| I-13 | Dependencies | Capability, tool, plugin and provider prerequisites |
| I-14 | Current realisation level | R1–R5, with deferred capabilities explicitly labelled |
| I-15 | Review and acceptance requirements | DOC-01..DOC-14 mapping (see D5) |

Fields with unknown values are recorded as UNRECORDED, never fabricated (DOC-MATRIX-01 §4).

## 2. Tutorial journey structure (commission §5, T1–T10)

Every substantive generated tutorial SHALL follow this section order:

| Section | Content requirement | Acceptance hook |
|---|---|---|
| T1. Problem scenario | Realistic task; why a Chord composition is appropriate | DOC-03 |
| T2. Intended outcome | What the completed example accomplishes | DOC-06 |
| T3. Prerequisites | Runtime, plugins, providers, configuration | DOC-05 |
| T4. Design | Actors, stages, capabilities, data flow | DOC-02, DOC-08 |
| T5. Implementation | Complete Chord source, not disconnected fragments | DOC-04, DOC-09 |
| T6. Execution | Applicable commands and configuration | DOC-05 |
| T7. Expected results | Successful execution and observable evidence | DOC-06, DOC-10 |
| T8. Failure cases | Realistic mistakes and their diagnostics | DOC-07 |
| T9. Extension | How the developer extends the composition | DOC-13 |
| T10. Verification | Repeatable tests and expected outcomes | DOC-09, DOC-10 |

Constraint (commission §5): the tutorial must remain understandable independently of the Authority history. Generated tutorials SHALL NOT cite Fugue instrument identifiers in developer-facing body text; authority references live in the matrix designator, not the tutorial prose.

## 3. Realisation-labelling rules (commission §7)

- Every tutorial instruction record states its supported realisation level (R1–R5).
- Only R5 capabilities may appear in complete end-user walkthroughs without an explicit limitation.
- R4 capabilities (e.g. WS3-A reference resolution, WS3-B join results) may be taught, with an explicit note that end-user surface validation remains outstanding where applicable.
- Lower levels appear only in clearly labelled conceptual or design-oriented content.
- A passing Chord parser test SHALL NOT establish runtime or end-user readiness.
- Deferred capabilities (WS3-C interpolators, WS3-D memory, WS-5 personas, WS-6 cluster cognition, MCP, Lattice) are labelled EVIDENCE-PENDING / NOT REALISED and never presented as operational (DOC-11).

## 4. Fixture and example traceability rules (commission §9)

- Each tutorial consumes the canonical fixture corpus identified in D6; accepted Chord syntax only.
- Where a tutorial needs a new Chord example, the example is added to the appropriate fixture or documentation corpus and validated (parse, lower, sanity) before the tutorial is accepted.
- No tutorial may introduce unsupported syntax merely to improve readability.
- Each record identifies the runtime version/state the evidence was accepted against (2026-12-14 baseline: chord-sanity-all 118/118; full unit 10,351/12/0).

## 5. Usage by the future generation activity

1. Select a DOC-TUT-NNN designator from `docs/tutorials-matrix.md`.
2. Confirm Generation status is READY-FOR-GENERATION (EVIDENCE-PENDING designators are not generatable).
3. Instantiate this template: fill I-1..I-15 from the designator, then draft T1..T10.
4. Cross-link consumed DOC-EX-NNN examples and DOC-WT-NNN walkthroughs.
5. Validate against DOC-01..DOC-14 (mapped in D5) and report missing evidence rather than softening claims (DOC-MATRIX-01 §7 restriction).

---

End of D4.
