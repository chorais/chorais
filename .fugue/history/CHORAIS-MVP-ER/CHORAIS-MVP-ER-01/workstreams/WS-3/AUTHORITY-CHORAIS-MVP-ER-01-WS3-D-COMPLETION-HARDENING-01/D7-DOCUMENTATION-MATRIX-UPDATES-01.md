# D7 — Documentation Matrix Updates

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01 (Work Unit C, §4)
**Executor:** Zed
**Date of record:** 2026-12-15
**Classification:** Additive documentation-designator recording. No generated documentation produced.

## 1. Scope

This record covers the Work Unit C deliverable D7 (Documentation Matrix Updates). Addendum-specific equivalents: H1-D6 (recovery future-concern record), H2-D2 (integrated fixtures), H3-D6 (help-text alignment plan). No complete tutorial, walkthrough or example generation is authorised or performed; the future `docs-examples` skill remains unimplemented (ECOS-J owner).

## 2. Gap analysis (§C.1 coverage assessment)

The WS3-D D14 recording (DOC-EX-041..049, DOC-WT-005/008/009, DOC-TUT-006/011) already covers most of §C.1:

| §C.1 requirement | Prior coverage |
|---|---|
| Composition outputs versus memory persistence | DOC-EX-041/046, DOC-WT-008/009 (D-2/D-3) |
| Slot-paired output and memory-write behaviour | DOC-EX-041, DOC-WT-009 |
| In-memory versus SQLite storage | DOC-EX-042, DOC-WT-009 |
| Cross-execution retrieval | DOC-EX-042, DOC-WT-009 |
| Missing, null and empty values | DOC-EX-043, DOC-WT-009 |
| `default` and `exists` | DOC-EX-044/045, DOC-WT-009 |
| Governance refusal versus absence | DOC-EX-049, DOC-WT-009 |
| Human-readable and structured CLI output | DOC-EX-048, DOC-WT-008 |
| Result provenance | DOC-EX-005 (WS-1), family-level provenance fields |
| **Recovery limitations** | **GAP — no designator stated REC-P1/P2/P3** |
| §C.2 integrated journey walkthrough | **GAP — WT-009 predated the fd15–fd17 journey** |

## 3. Updates applied (all additive; identifiers stable; no renumbering)

### 3.1 docs/walkthrough-matrix.md

1. **DOC-WT-010 — Integrated memory-output journey across executions** (new designator).
   - Index row after DOC-WT-009; full designator section after DOC-WT-009; cross-reference row added.
   - Full field contract per addendum §8.2 (Scenario, Audience, Learning objective, Capabilities, Origin, Realisation R4, Dependencies, Required examples, Fixture references fd15–fd17, Ordered implementation stages, Intermediate verification points, Initial state, Desired final state, Final execution evidence, Troubleshooting scenarios, Suggested extensions, Expected outcome, Negative cases, Generation status READY-FOR-GENERATION, Destination `docs/examples/walkthroughs/chord-walkthrough-integrated-memory-output-journey.md`, Review owner ECOS-J-DEVELOPER-DOCUMENTATION-01, Authority reference = hardening commission §4/§C.2 + ADDENDUM WS3-D-H2 §3–§6, §8).
   - **Closes the §C.1 recovery-limitations gap:** the Learning objective and Suggested extensions explicitly state REC-P1 (persistence is not checkpointing), REC-P2 (replay is not recovery), REC-P3 (restart is not automatically idempotent), citing CAND-0162 (PROPOSED) and RC-WS3D-1 — recovery is not realised, not authorised for presentation as realised.
   - Cites `tests/unit/test_ws3d_integrated_journey_h2.py` IE-01..16, H2-D4/H2-D6, sanity 141/141, unit regression 10,525/12/0.
2. **Attributable correction to DOC-WT-007** (Suggested extensions): the line "Interpolator filters on memory values (WS3-D, not realised — EVIDENCE-PENDING)" was stale — WS3-D realised memory-value transformation (RC-WS3C-1 closed via WS3-D). Corrected to point at DOC-EX-042/DOC-WT-005, with the historical record-date note preserved in-line. No identifier or other field altered.
3. **Additive pointer** in DOC-WT-009 Suggested extensions → DOC-WT-010.

### 3.2 docs/examples-matrix.md

1. **DOC-EX-050 — Integrated memory-output execution journey** (new designator): index row, full section after DOC-EX-049, WS3-D cross-reference family row extended (`050 integrates 041–049`), walkthroughs-consuming row updated (WT-010 (041–049)).
2. **Attributable correction to DOC-EX-049** (Fixture references): the record-date note "UNRECORDED: no dedicated refusal fixture exists in the fd corpus" is superseded — `fd17_journey_refusal.chord` is now a dedicated refusal fixture. Corrected with the historical note preserved; Runtime evidence extended with the journey test's Execution C (IE-10/IE-11).
3. Summary counts: READY-FOR-GENERATION 48 → 49; total designators 49 → 50.
4. Footer: new hardening-gate corpus-status line added (sanity 141/141; unit 10,525/12/0); the WS3-D-gate line (138/138, 10,499/12/0) preserved unchanged as a historical record.

### 3.3 docs/tutorials-matrix.md

1. DOC-TUT-006 cross-reference row: requires … DOC-WT-010 added.
2. DOC-TUT-011 cross-reference row: requires … DOC-WT-010 added; Required examples extended DOC-EX-041–049 → DOC-EX-041–050; Required walkthroughs extended with DOC-WT-010; Fixture references extended with fd15–fd17 (attributed to the hardening gate); Runtime evidence extended with `test_ws3d_integrated_journey_h2.py` and both sanity figures (WS3-D gate 138/138, hardening gate 141/141 — historical figures preserved); Negative cases extended with fd17.
3. Placeholder-coverage (DM-D6) row: WS3-D destination list extended with DOC-WT-010 (additive, attributed).

### 3.4 Designator totals after update

| Matrix | Total designators | New this commission |
|---|---|---|
| examples | 50 | DOC-EX-050 |
| walkthroughs | 10 | DOC-WT-010 |
| tutorials | 11 | none (additive updates to TUT-006/011 only) |

## 4. §C.2 developer-experience requirement — satisfied

"At least one future walkthrough designator SHALL describe: build a Chord composition that collects information, persists a result and retrieves it in a later execution" with prerequisites, complete Chord fixtures, expected results and failure cases → **DOC-WT-010** satisfies this: prerequisites (Initial state: install, probe plugin, SQLite backend configuration, completion of DOC-WT-009); complete fixtures (fd15/fd16/fd17); ordered implementation stages with intermediate verification points; expected results (Final execution evidence); failure cases (Troubleshooting scenarios + Negative cases).

## 5. Non-authorised items

- No generated walkthrough/example/tutorial content was produced.
- No designator identifier was renumbered, replaced or removed.
- No EVIDENCE-PENDING placeholder was promoted beyond its authorised state.
- Help-text changes remain PLAN ONLY (H3-D6; `chord/cli.py` is XM8-pinned).

End of D7 record.
