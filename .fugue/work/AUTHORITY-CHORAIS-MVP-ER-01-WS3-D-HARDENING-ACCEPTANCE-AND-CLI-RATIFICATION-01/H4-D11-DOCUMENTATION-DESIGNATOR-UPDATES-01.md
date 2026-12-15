# H4-D11 — Documentation Designator Updates

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-HARDENING-ACCEPTANCE-AND-CLI-RATIFICATION-01
**Addendum:** WS3-D-H4 (Gate H4-6 documentation portion; H4-D11 deliverable)
**Authority:** figurativelycthulhu — **Executor:** Zed
**Date:** 2026-12-15
**Classification:** Additive documentation-matrix record
**Status:** COMPLETE

---

## 1. Purpose

Records the additive documentation-matrix updates performed at the H4 CLI-alignment gate. Per the binding rules: designator identifiers are preserved (never renumbered), updates are additive only, historical figures are preserved with "at record date" attribution, and no complete tutorial generation is authorised.

## 2. Files updated

| File | Designators touched | Nature of update |
|---|---|---|
| `docs/examples-matrix.md` | DOC-EX-048 | Dated gate-note paragraph added to the WS3-D section header; DOC-EX-048 Capabilities, Runtime evidence and Authority reference lines updated additively |
| `docs/walkthrough-matrix.md` | DOC-WT-008 | Capabilities, Runtime evidence and Authority reference lines updated additively |
| `docs/tutorials-matrix.md` | DOC-TUT-011 | Dated gate-note paragraph added under the DM-D6 header note; Capabilities, Runtime evidence and Common mistakes lines updated additively |

## 3. Designator-level changes

### 3.1 DOC-EX-048 — CLI OUTPUTS block (`docs/examples-matrix.md`)

- **Capabilities** now records the ratified Q1/Q2/Q4 vocabulary: `chorais run --output text|json|yaml` (T2 text presentation — expanded OUTPUTS block plus concise execution-envelope summary), per-command `--output` precedence over global `--output-format`, and fail-explicit unsupported-format handling. Previously the designator recorded only `chorais run` JSON.
- **Runtime evidence** now links the H4 parity and probe-evidence modules: `tests/unit/test_cli_output_parity_h3.py` (CP-01..CP-12) and `tests/unit/test_ws3d_h4_probe_output_evidence.py` (SP-H4-01..05).
- **Authority reference** now links the ratification instrument (§3 Q1–Q7, §5 CLI-A01..A18) and ADDENDUM WS3-D-H4 (§5–§9).
- A dated gate-note paragraph in the WS3-D section header records that the update occurred at the H4 CLI-alignment gate (2026-12-15) and that no identifier was renumbered.

### 3.2 DOC-WT-008 — Publishing declared composition outputs (`docs/walkthrough-matrix.md`)

- **Capabilities** updated from `chorais run` JSON to the full ratified `--output text|json|yaml` vocabulary on both canonical commands, with precedence and fail-explicit notes.
- **Runtime evidence** now links the H4 parity and SP-H4 modules; sanity figures preserved historically (138/138 at the WS3-D gate; 141/141 at the hardening and H4 gates).
- **Authority reference** extended with the ratification instrument and H4 addendum.

### 3.3 DOC-TUT-011 — Memory, persistence and composition output developer journey (`docs/tutorials-matrix.md`)

- **Capabilities** extended with the CLI output-option vocabulary (Q1/Q2/Q3/Q4).
- **Runtime evidence** extended with the H4 parity and SP-H4 modules; sanity figures preserved with gate attribution.
- **Common mistakes** (expected-mistake list, still UNRECORDED as a field) extended with two H4-derived items:
  - Treating a zero exit code as proof that every declared output resolved (Q7 qualification: output-resolution failures remain attributable in the result payload even when the process exits 0).
  - Assuming `CHORAIS_OUTPUT_FORMAT` environment-variable precedence that the implementation does not provide (Q5 correction: no env-var behaviour is authorised).
- A dated gate-note paragraph was added beneath the DM-D6 header note, matching the established per-gate additive-note convention.

## 4. Work Unit C mandatory-coverage verification (§C.1)

The hardening package (accepted, Document 1 §7) established the C.1 coverage. H4 verifies it remains represented and extends it where H4 changed behaviour:

| C.1 topic | Representative designators | H4 status |
|---|---|---|
| Composition outputs versus memory persistence | DOC-EX-041, DOC-EX-046, DOC-WT-008, DOC-TUT-011 | Unchanged (D-2/D-3 preserved) |
| Slot-paired output and memory-write behaviour | DOC-EX-041 | Unchanged |
| In-memory versus SQLite storage | DOC-EX-042/043, DOC-WT-005/009 | Unchanged |
| Cross-execution retrieval | DOC-EX-050, DOC-WT-010, DOC-TUT-011 | Unchanged |
| Missing, null and empty values | DOC-EX-044, DOC-EX-048 (fd10) | Unchanged |
| `default` and `exists` | DOC-EX-044/045, DOC-WT-005 | Unchanged |
| Governance refusal versus absence | DOC-EX-049, DOC-EX-048 (OUT-BLOCK-6), DOC-TUT-011 | Unchanged |
| Human-readable and structured CLI output | DOC-EX-048, DOC-WT-008, DOC-TUT-011 | **Extended at H4**: full `--output text|json|yaml` vocabulary, T2 presentation, precedence, fail-explicit |
| Result provenance | DOC-EX-047/050, DOC-TUT-011 | Unchanged |
| Recovery limitations | DOC-WT-010 / hardening documentation updates; CAND-0162 remains PROPOSED | Unchanged (recovery limitations documented at hardening gate; no recovery implementation) |

## 5. Help-text corrections (Gate H4-6) — cross-reference

The behavioural help-text corrections are recorded in **H4-D6** (help-text record): `chord run --help` and `chorais run --help` now accurately describe `--output`, supported formats, alias behaviour and precedence. Residual inaccurate env-var claims (R1 in `chorais/cli/argparse_utils.py` L60–70; R2 in `chord/cli.py` L51) were **not** corrected — both surfaces are outside the permitted schedule or require separate Authority direction, and are recorded only (H4-D6 §residuals; Q6 Sutarti ownership pointer for R1's broader family).

## 6. Compliance statement

- No designator identifier was renumbered or removed.
- No placeholder was promoted beyond its realisation level.
- No complete tutorial was generated; ECOS-J remains the future documentation owner; the docs-examples skill remains unimplemented.
- Historical figures are preserved with "at record date" attribution.
- All updates are additive and traceable to the ratified Q1–Q7 decisions and CLI-A01..A18 matrix.

---

**Posture:** WS3-D closure RESERVED (Authority acceptance pending). WS-5 NOT OPENED. Thirteen standing pauses in force. XM8 re-freeze deferred. No remote push performed.
