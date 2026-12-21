# WS-LE Pre-LE-M4 Documentation Matrix Reconciliation Report — Examples, Walkthroughs and Tutorials

**Programme:** Chorais MVP Execution Realisation
**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-LE, Language Evolution
**Checkpoint:** Pre-LE-M4
**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-WSLE-PRE-M4-DOCUMENTATION-MATRIX-RECONCILIATION-COMMISSION-01
**Executor:** Zed (FM-M7 Fugue-Fast)
**Authority:** figurativelycthulhu
**Date of record:** 2026-12-21
**HEAD at reconciliation:** `f006f22b` (branch `main`)
**Disposition:** GREEN / REQUEST: ACCEPT — STOP before LE-M4

---

## DOC-D01 — Opening Baseline and Matrix Inventory

Live-verified at reconciliation open (HEAD `f006f22b`, branch `main`, tracked tree clean; untracked scratch excluded and untouched):

| Matrix | Path | Digest at open (SHA-256, first 8) | Pre-edit digest (full) |
| --- | --- | --- | --- |
| Examples | `docs/examples-matrix.md` | — | `dbfd1bbe2f7832694544d222a4ffe0b925238e786c3d11b7a180f072d6a638ef` |
| Walkthroughs | `docs/walkthrough-matrix.md` | — | `9e20b2bb838e62ff50d3479a244742549ae48729cb05df3d2f7dea2288b00c18` |
| Tutorials | `docs/tutorials-matrix.md` | — | `e0c0122066d4cd6c707dfe8137070a003a88cb22bd6a4272b5a4ae842b442c93` |

Pre-edit sizes: examples 1,411 lines / walkthrough 461 lines / tutorials 434 lines. All three matrices share the DOC-EX/DOC-WT/DOC-TUT designator schema established by ECOS-J DOC-MATRIX-01 (2026-12-14) with the field contract of addendum §4 (`UNRECORDED` never fabricated) and the additive recording rule of addendum §6.

**Certified-surface posture:** the only substantive edits made in this reconciliation are to the three matrix files, exactly as commissioned (§13). The reconciliation report, the verbatim instrument record and the governance appends are the additionally permitted additive artefacts. No product source, grammar/parser, test, fixture, XM8, M7, FCQR or standing-pause surface was touched.

## DOC-D02 — Historical Last-Update Attribution

Established independently from repository history (`git log --follow` per file, full commit list inspected):

Full shared commit history (oldest → newest): `042feed5` (2026-12-14, ECOS-J-DOC — matrices CREATED, 50 designators) → `1b96148c` (WS3-C) → `12e9ceee` (WS3-D D5) → `052dce63` + `5fbb080a` (WS3-D hardening) → `dea7795f` (2026-12-15, WS5-A SF-3(b) corrective — DOC-EX-051..055, DOC-WT-011, tutorials additive note) → `1919440b` (2026-12-17, preservation anchor edit — **note-only**: added the dated WS5-B parallel-persona note paragraph, +2 lines each, no new designators) → `6489fb99` (2026-12-18, WS6-D D2-L1 — **LAST SUBSTANTIVE capability update for all three**).

| Matrix | Last edit (of any kind) | Last substantive capability update | Responsible workstream | Governing instrument |
| --- | --- | --- | --- | --- |
| Examples | `6489fb99` 2026-12-18 | `6489fb99` 2026-12-18 | WS6-D D2-L1 | WS6D-D2 COMMISSION-02 |
| Walkthroughs | `6489fb99` 2026-12-18 | `6489fb99` 2026-12-18 | WS6-D D2-L1 | WS6D-D2 COMMISSION-02 |
| Tutorials | `6489fb99` 2026-12-18 | `6489fb99` 2026-12-18 | WS6-D D2-L1 | WS6D-D2 COMMISSION-02 |

Per commission §2, where last edit and last capability reconciliation coincide, both are recorded as `6489fb99`; the preceding `1919440b` edit is recorded as a formatting/note-only change that does NOT count as a substantive capability update. The three matrices were last updated together — the "different starting points" hypothesis in §3 was tested and rejected on evidence.

`6489fb99` content (verified by diff): examples +154 lines — dated WS6-D note + DOC-EX-056..062, all EVIDENCE-PENDING with parse-level-only realisation statements; walkthroughs +64 lines — DOC-WT-012/013, both EVIDENCE-PENDING; tutorials +37/−3 — DOC-TUT-012 placeholder + dated note.

**HIST08 obligations found:** (1) the WS5-B note in all three matrices declares DOC-EX-051..055/DOC-WT-011 "superseded upon WS5-B acceptance… to be updated additively at that acceptance" — WS5-B was realised and the sibling rows' realisation was consumed by later acceptances; the supersession is recorded in this reconciliation's notes. (2) WS-7 MVP-R2 corrected ten existing example documents under WS-7 (content repair only); the matrix rows were not updated at that time — recorded here as historical coverage evidence, not repaired now (commission §13 prohibits example-content modification). (3) DOC-TUT-012's "L2–L5 runtime contracts pending" statement is stale against the accepted D2-L2..L5 milestones.

## DOC-D03 — Intervening Workstream/Milestone Register

Reconciliation window: `6489fb99` (2026-12-18) → HEAD `f006f22b`. All attributions from git history; none invented.

| Workstream / milestone | Evidence of acceptance | Relevance to the matrices |
| --- | --- | --- |
| WS6-D D2-L2..L5 (predicate filtering, expressions/`let`, conditionals, indexing) | COMMISSION-02 staged implementation, accepted | Supersedes "runtime D2-L2..L5 pending" statements in DOC-EX-057..061, DOC-WT-012, DOC-TUT-012 |
| WS6-D D3..D7 + WS6-D/WS-6 formal closure `2d243862` (2026-12-19) | CLOSE-C01..C16 16/16 | D4b retired the interim `runtime.stage.collective_decision_not_active` gate; three-mode dispatch live; supersedes "D4b dispatch pending" in DOC-EX-056/062, DOC-WT-013 |
| WS-7 D0..M7 (governance/evidence, error taxonomy, propagation/journal integrity, ON_ERROR reconciliation, AD-5, MVP-PROD audit, PB-2/FM-M9, MVP-R1 CLI recorded-replay remediation, W7-M5 provenance, MVP-R2 example-content correction, W7-M6 evidence-integrity replay, W7-M7 regression) | Final closure `defcf06c` CLOSED WITH SUCCESSOR OBLIGATIONS | New coverage obligations: canonical error taxonomy, journal/replay evidence, CLI replay boundaries (→ DOC-WT-018/019, DOC-TUT-014) |
| RC-WS5A Option C provider-identity binding | `deb80d8d` | Provider-attribution coverage already represented by DOC-EX-053; no new row required (COVERED) |
| WS-LE LE-M0 acceptance; pre-M1 preservation anchor `46c7172a` | Acceptance instruments | Baseline for the WS-LE window |
| WS-LE LE-M1 computed indexing | ACCEPTED GREEN | NEW coverage (→ DOC-EX-063/064, DOC-WT-014, DOC-TUT-013 T5) |
| WS-LE LE-M2 immutable `define` | ACCEPTED GREEN | NEW coverage (→ DOC-EX-065/066, DOC-WT-015, DOC-TUT-013 T6) |
| WS-LE LE-M3 bounded `for each` + persona-scoped `with` | `98595d68` impl / `f006f22b` recording | NEW coverage (→ DOC-EX-067..070, DOC-WT-016/017, DOC-TUT-013 T7/T8) |

## DOC-D04 — Existing Documentation Coverage Assessment

Classification per commission §4 (COVERED / PARTIAL / MISSING / STALE / DEFERRED / INTERNAL-ONLY / GOVERNED/RESTRICTED):

| Capability | Classification | Disposition |
| --- | --- | --- |
| Basic execution, stage outputs, parallelism, tool hand-off (WS-1..WS-4 era) | COVERED | DOC-EX-001..033, DOC-WT-001..004, DOC-TUT-001..008 adequate |
| Memory/persistence/composition outputs (WS3-D) | COVERED | DOC-EX-041..050, DOC-WT-005/008..010, DOC-TUT-006/011 |
| WS5-A single-persona execution | COVERED (with recorded WS5-B supersession) | DOC-EX-051..055, DOC-WT-011 |
| WS5-B parallel persona | COVERED by realised fixtures; matrix rows carry the recorded WS5-B note | Existing note suffices |
| WS6-D D2 language subset (`let`, expressions, `if`/`else`, literal indexing, predicate `uses`, strategy key) | STALE → superseded additively | DOC-EX-056..062, DOC-WT-012/013, DOC-TUT-012 rows preserved verbatim; dated reconciliation note is the authoritative realisation record |
| WS6-D three-mode collective decisions | STALE → superseded additively (D4b gate retired) | Same treatment |
| WS-7 canonical governance/evidence + error taxonomy | PARTIAL | DOC-TUT-007/DOC-EX-006/014 cover governed invocation at R4 depth; taxonomy/evidence depth MISSING → DOC-WT-018, DOC-TUT-014 |
| WS-7 MVP-R1 CLI recorded replay | MISSING (tutorial/walkthrough level) | → DOC-WT-019, DOC-TUT-014 |
| LE-M1 computed indexing | MISSING | → DOC-EX-063/064, DOC-WT-014, DOC-TUT-013 |
| LE-M2 immutable `define` publication | MISSING | → DOC-EX-065/066, DOC-WT-015, DOC-TUT-013 |
| LE-M3 bounded `for each` | MISSING | → DOC-EX-067/068, DOC-WT-016, DOC-TUT-013 |
| LE-M3 persona-scoped `with` | MISSING | → DOC-EX-069/070, DOC-WT-017, DOC-TUT-013 |
| LE-M4 `on error` Model A′; LE-M5 final integration | DEFERRED (NOT RELEASED) | Recorded as future placeholders only, marked NOT IMPLEMENTED |
| General arithmetic; block-scoped handlers; try/catch/finally; recovery/restart | DEFERRED / permanent exclusions | Must never be documented as authorable |
| Provider/model defaults; Minor-Chord EffectiveIR materialisation; GOV profile/posture; model-level authorisation; tool-stage journalling/replay completion | DEFERRED (other deferred architecture) | Recorded in DOC-D09 |
| MCP integration | DEFERRED (DOC-EX-034 placeholder unchanged) | Preserved |
| CCE engine internals, second-resolver prohibition | INTERNAL-ONLY | Not for direct end-user documentation; single-evaluator/resolver/scheduler boundary documented in designator capabilities where user-visible |

## DOC-D05/D06/D07 — Updated Examples / Walkthroughs / Tutorials Matrices

All three matrices updated additively (dated reconciliation note paragraph in each header-note block; new index rows; new designator entries; new cross-reference rows; reconciled summary counts). Historical row identifiers, cells and evidence preserved verbatim; no rows deleted, renumbered or destructively restructured; each matrix's established schema, sorting and grouping conventions maintained. The reconciliation baseline and date are recorded in each note.

**Examples matrix** (`docs/examples-matrix.md`): new WS-LE section with DOC-EX-063..070 — computed indexing (positive/negative), immutable publication (positive/negative), bounded iteration (positive/negative), persona-scoped `with` (positive/negative) — covering the commission §5 mandatory LE-M1/LE-M2/LE-M3 example-coverage lists in full. Counts: 54 READY-FOR-GENERATION / 16 EVIDENCE-PENDING / 70 total.

**Walkthrough matrix** (`docs/walkthrough-matrix.md`): DOC-WT-014..019 mapping WALK-01..06 (typed collection processing; immutable publication; bounded collection iteration; persona-scoped fan-out; governance and failure handling; recorded evidence and replay with limitations identified). Counts: 10 / 9 / 19 total.

**Tutorials matrix** (`docs/tutorials-matrix.md`): T1..T10 progression reconciled against existing coverage in the dated note (T1/T2 COVERED; T3/T4 previously pending via DOC-TUT-012, now runtime-realised; T5..T8 MISSING → DOC-TUT-013; T9/T10 PARTIAL → DOC-TUT-014). No duplicate tutorials created for already-covered levels. Counts: 9 / 5 / 14 total.

**Every new row carries the mandatory metadata** (§4): capability, originating workstream/milestone, governing acceptance reference, audience, documentation type, status, production interface (via runtime-evidence field incl. production CLI evidence where accepted), required test/evidence, review owner (successor owner ECOS-J-DEVELOPER-DOCUMENTATION-01), priority (implicit in the DOC-D12 backlog). No row claims implementation beyond accepted evidence; all new Generation statuses are EVIDENCE-PENDING because **no documentation generation is authorised (§9/D-9)**.

## DOC-D08 — LE-M1..M3 Coverage Register

| Milestone | Required coverage (commission §5/§6/§7) | Matrix dispositions |
| --- | --- | --- |
| LE-M1 computed indexing | Literal vs computed; non-negative integers; nested; conditions; tool arguments; typed invalid-index failures | DOC-EX-063 (+064 negative); DOC-WT-014; DOC-TUT-013 T5; DOC-TUT-012 progression note |
| LE-M2 immutable define | let vs define; execution-scoped publication; `${definitions.name}` consumption; duplicate rejection; forward-reference rejection; no mutable globals | DOC-EX-065 (+066); DOC-WT-015; DOC-TUT-013 T6 |
| LE-M3 for each | Single/multi/empty; current-item refs; ordinal; ordering; ceiling; nested; invalid collection | DOC-EX-067 (+068); DOC-WT-016; DOC-TUT-013 T7 |
| LE-M3 with | Explicit target; `with all`; persona identity; authored ordering; unknown-persona rejection; supported vs unsupported kinds | DOC-EX-069 (+070); DOC-WT-017; DOC-TUT-013 T8 |

Runtime evidence cited in every row: `tests/unit/test_wsle_m1_computed_indexing.py`, `tests/unit/test_wsle_m2_define_publication.py`, `tests/unit/test_wsle_m3_iteration_and_with.py` (83-test LE-M3 family: BOUND 12/12, GOLD 20/20, DARK 20/20, INT 18/18, EVID 12/12), production CLI INT14 (LE-M1) / INT16 (LE-M2) / INT18 (LE-M3 per construct).

## DOC-D09 — Deferred and Restricted Feature Register

Not implemented under WS-LE (recorded as future placeholders, marked NOT IMPLEMENTED, never presented as authorable):

- **LE-M4** authored `on error` Model A′ (NOT RELEASED; reserved).
- **LE-M5** final integration (NOT RELEASED; reserved).
- Block-scoped handlers; try/catch/finally; automatic recovery/restart.
- General arithmetic.
- General provider/model defaults; Minor Chord → EffectiveIR default materialisation; GOV profile/posture enforcement; model-level authorisation; general tool-stage journalling/replay completion (other deferred architecture).
- **Permanent language exclusions:** mutable variables; unbounded loops — documented as exclusions, never as planned features.
- Pre-existing placeholders preserved unchanged: DOC-EX-034 (MCP), DOC-WT-006/DOC-TUT-009 (WS-5), DOC-TUT-010 (WS-6/Lattice).

## DOC-D10 — FM-M9 Documentation-Conformance Register

Per commission §9, each new executable documentation requirement is classified:

| Class | Designators |
| --- | --- |
| Production-executable (authorable through the accepted production Chord pathway once generated) | DOC-EX-063/065/067/069, DOC-WT-014..017, DOC-TUT-013 — backed by FM-M9 production CLI evidence (INT14/INT16/INT18) |
| Governance-refusal (negative-path, production-observable) | DOC-EX-064/066/068/070, DOC-WT-018 |
| Internal/test-only (evidence audit) | DOC-WT-019, DOC-TUT-014 (replay/evidence surfaces are production interfaces; fixture sources are test-only and labelled as such) |
| Deferred syntax | LE-M4/LE-M5 constructs, general arithmetic, permanent exclusions — placeholders only, marked NOT IMPLEMENTED |
| Historical | DOC-EX-056..062, DOC-WT-012/013, DOC-TUT-012 — WS6-D family, rows preserved verbatim with supersession recorded in dated notes |

A test fixture passing internally does not establish end-user reachability; the designators record the production interface (CLI/bootstrap pathway) where FM-M9 evidence exists and label test-only surfaces accordingly.

## DOC-D11 — DOC-AC01..AC20 Acceptance Matrix

| Gate | Result | Evidence |
| --- | --- | --- |
| AC01 All three matrix files located | **PASS** | DOC-D01 |
| AC02 Current digests and HEAD recorded | **PASS** | DOC-D01 (pre-edit SHA-256 ×3; HEAD `f006f22b`) |
| AC03 Last substantive update identified for each | **PASS** | DOC-D02 (`6489fb99` ×3) |
| AC04 Last responsible workstream/tranche established | **PASS** | DOC-D02 (WS6-D D2-L1) |
| AC05 Intervening accepted work inventoried | **PASS** | DOC-D03 |
| AC06 Existing coverage assessed | **PASS** | DOC-D04 |
| AC07 Missing requirements identified | **PASS** | DOC-D04/D05/D06/D07 |
| AC08 Stale requirements identified | **PASS** | DOC-D02 HIST08 + DOC-D04 (additive supersession, no destructive edits) |
| AC09 Examples matrix reconciled | **PASS** | DOC-EX-063..070 + note |
| AC10 Walkthrough matrix reconciled | **PASS** | DOC-WT-014..019 + note |
| AC11 Tutorials matrix reconciled | **PASS** | DOC-TUT-013/014 + note |
| AC12 LE-M1 coverage complete | **PASS** | DOC-D08 |
| AC13 LE-M2 coverage complete | **PASS** | DOC-D08 |
| AC14 LE-M3 for-each coverage complete | **PASS** | DOC-D08 |
| AC15 LE-M3 with coverage complete | **PASS** | DOC-D08 |
| AC16 Deferred features correctly classified | **PASS** | DOC-D09 |
| AC17 FM-M9 production classifications preserved | **PASS** | DOC-D10 |
| AC18 Historical rows and identifiers preserved | **PASS** | Additive-only edits; identifiers stable; summary counts reconciled; no renumbering |
| AC19 No unauthorised documentation implementation | **PASS** | No example/walkthrough/tutorial content generated; no product/test/fixture changes (working-tree diff confined to the three matrices + additive records) |
| AC20 Documentation backlog and recommendation returned | **PASS** | DOC-D12 |

**20/20 PASS.** A gate PASSes where the requirement was already adequately covered (recorded in DOC-D04), per §11.

## DOC-D12 — Prioritised Documentation Implementation Backlog

For a future documentation-generation commission (NOT authorised by this reconciliation):

1. **P1 — WS-LE language progression tutorial (DOC-TUT-013)** with its constituent examples DOC-EX-063..070: the largest new-surface gap (computed indexing, define, for each, with).
2. **P1 — Walkthroughs DOC-WT-014..017**: executable user journeys for the same four constructs.
3. **P2 — Governance/failure walkthrough DOC-WT-018 + tutorial DOC-TUT-014**: canonical error taxonomy, evidence audit, MVP-R1 CLI replay boundaries.
4. **P2 — DOC-TUT-012 promotion**: the WS6-D D2 journey placeholder can now be realised against accepted D2-L1..L5 evidence (its blocking conditions have lapsed).
5. **P3 — Stale-status cell graduation at next matrix-touching gate**: consider flipping the DOC-EX-056..062/DOC-WT-012/013/DOC-TUT-012 index cells at the next authorised edit, following the note-first precedent.
6. **P3 — WS5-B supersession completion** for DOC-EX-051..055/DOC-WT-011 rows (recorded in notes; row-cell updates deferred).

---

## Preservation posture

- **XM8:** manifest SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, membership 405, version X.M.8, status LOCKED — untouched, no re-freeze. Accepted drift ledger stands at **31 attributed members, zero unexplained**; this reconciliation adds no members (the three matrices are not XM8 members; their digests are recorded in DOC-D01).
- **M7 pins:** unchanged, no re-pin. DS18 and the M7 exempt-surface/persona-pin qualifications remain the accepted preservation failures.
- **FCQR:** R-17 OPEN, R-27 OPEN, R-28 CLOSED, R-29 OPEN, R-30 OPEN — unchanged.
- **Standing pauses:** all thirteen remain binding.
- **Pre-M1 preservation anchor `46c7172a`** and the mandatory pre-closure preservation commission (RESERVED) remain binding; this documentation-only reconciliation does not affect the final preservation comparison contract.
- **No remote push.** Local commits only.

## Recommendation

**GREEN / REQUEST: ACCEPT.** All commissioned gates DOC-AC01..AC20 PASS 20/20; the three matrices are reconciled through accepted WS-LE LE-M3 additively with full historical attribution; no documentation generation, product-source, test, XM8, M7, FCQR or standing-pause change was made. STOP before LE-M4 — **LE-M4 is NOT RELEASED** and requires a separate commission.

*End of report.*
