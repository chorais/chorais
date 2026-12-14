# DM-D9 — FUTURE DOCS-EXAMPLES SKILL CONSUMPTION SPECIFICATION 01

**Addendum:** ADDENDUM DOC-MATRIX-01 (parent AUTHORITY-CHORAIS-MVP-ER-01-ECOS-J-DOCUMENTATION-FUTURE-CONCERN-01)
**Programme:** Chorais MVP Execution Realisation · **Tranche:** CHORAIS-MVP-ER-01
**Executor:** Zed · **Date:** 2026-12-14
**Classification:** Documentation planning deliverable DM-D9. Records a future capability requirement (DOC-MATRIX-01 §7). **The docs-examples skill does not exist and is not implemented or commissioned by this deliverable (DM-AC-15).**

---

## 1. Status statement

This specification records the contract under which a **future** docs-examples skill (when commissioned by the Authority, presumably under ECOS-J) SHALL consume the three designator matrices. It is a requirement record only. No skill, tooling or documentation generation exists as a result of this deliverable.

## 2. Consumption contract (per DOC-MATRIX-01 §7)

The future skill SHALL be able to:

1. **Select** a designator by stable identifier (DOC-EX-NNN / DOC-WT-NNN / DOC-TUT-NNN) from `docs/examples-matrix.md`, `docs/walkthrough-matrix.md` or `docs/tutorials-matrix.md`.
2. **Identify its content type** (example, walkthrough or tutorial) and therefore its required structural shape (addendum §8.1/§8.2/§8.3 acceptance profiles).
3. **Retrieve the relevant capability requirements** — the "Capabilities" and "Learning objective" fields.
4. **Locate Chord fixtures** — "Fixture references" field, consumed against the canonical fixture corpus (`tests/fixtures/scena/*.chord`, `tests/fixtures/runtime/ws3a/`, `tests/fixtures/runtime/ws3b/`, `tests/fixtures/runtime/plugins/`).
5. **Locate execution evidence** — "Runtime evidence" field, consumed against recorded test families and sanity baselines.
6. **Determine prerequisites** — "Dependencies" field plus cross-matrix edges recorded in DM-D7 (tutorials consume examples/walkthroughs; walkthroughs consume examples; no reverse dependencies).
7. **Generate the appropriate documentation structure** — T1–T10 journey for tutorials (parent §5); problem→construction→execution→troubleshooting→extension for walkthroughs; single-principle minimal source for examples.
8. **Produce complete examples** — complete Chord source, never disconnected fragments (DOC-04).
9. **Include expected outputs** (DOC-06) and **negative-path guidance** (DOC-07).
10. **Validate technical claims** — generated executable content must pass `chord-sanity-all` and the applicable conformance tests (DOC-09/DOC-10); validation failures SHALL be reported, not suppressed.
11. **Report missing evidence** — where required runtime evidence is UNRECORDED or the designator is EVIDENCE-PENDING, the skill SHALL report the gap rather than generate unsupported content.
12. **Return generated documentation for review** — output enters the authorised documentation process (GENERATED → VALIDATED → PUBLISHED); the skill does not self-publish.

## 3. Mandatory restrictions (binding on the future skill)

- **The skill SHALL NOT infer implementation completion from a designator's existence.** It SHALL consume only the recorded realisation level (R1–R5) and the supporting evidence fields. A DESIGNATED or READY-FOR-GENERATION label is a workflow state, not a capability claim (DOC-MATRIX-01 §5, §7).
- R5-only presentation: only R5 content may be rendered as a complete end-user walkthrough without an explicit limitation; lower levels appear as clearly labelled conceptual/design content (parent §7).
- EVIDENCE-PENDING designators are not generatable as executable end-user content, full stop.
- Deferred-capability labelling must survive generation (DOC-11); no unsupported syntax may be introduced for readability (parent §9).
- Existing designator identifiers SHALL NOT be renumbered; updates are additive and attributable (DOC-MATRIX-01 §6, DM-AC-14).
- The skill consumes the matrices as **catalogues and generation instructions**; it does not modify Fugue records, the MVP residual register, or any Authority history.

## 4. Inputs the skill consumes

| Input | Source |
|---|---|
| Designator catalogue (50 designators, 43 READY / 7 EVIDENCE-PENDING) | The three `docs/*-matrix.md` files |
| Content-type structural profiles | DOC-MATRIX-01 §8.1–§8.3 |
| Tutorial journey template | D4 (fields I-1..I-15; T1–T10) |
| Handover/acceptance rules | D5 (DOC-01..DOC-14 mapping and handover specification) |
| Cross-matrix dependency edges | DM-D7 report |
| Fixture-to-evidence chains | D6 traceability matrix |
| Scenario provenance and warnings against legacy artefacts | D3 catalogue |
| Realisation-level discipline | Parent §7; addendum §5 |

## 5. Outputs and boundaries

The skill's terminal outputs are generated example/walkthrough/tutorial documents destined for the existing documentation structure (`docs/examples/chord-example-*.md`, `docs/examples/walkthroughs/`, and `docs/examples/tutorials/` for tutorials — that directory is reserved and was intentionally **not** created by this commission). Outputs remain review-gated; the skill never claims PUBLISHED status itself.

## 6. Commissioning trigger

The skill itself requires a future Authority commission under ECOS-J (see `.fugue/future/ecos/FUTURE-DOC-ECOS-J-DEVELOPER-DOCUMENTATION-01.md`, reconsideration trigger: ECOS-J commissioning). Until then this specification is inert planning material.

---

End of DM-D9.
