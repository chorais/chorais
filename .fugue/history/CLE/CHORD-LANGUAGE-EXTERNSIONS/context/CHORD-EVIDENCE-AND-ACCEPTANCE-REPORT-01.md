# CHORD-EVIDENCE-AND-ACCEPTANCE-REPORT-01

Commission: AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01 (D8)
Authority: figurativelycthulhu — Executor: Zed (FM-M7 Fugue-Fast)
Classification: Evidence and acceptance report — **NOT RATIFIED, NOT IMPLEMENTED**
Baseline: HEAD `38945003` (prior assessment commit) atop verified baseline `1a8216b6`; **no tracked-source change made by this commission**; working-tree delta = this package + the transcript (both being committed as commission records)
Date: 2026-12-22

---

## 1. Source locations

| Source | Location | Status at time of use |
|---|---|---|
| S-1 Prior assessment report | `tests/results/CHORAIS-CHORD/CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-REPORT-01.md` | Committed `38945003`; report commit `38945003`, baseline `1a8216b6` as reported — **independently re-verified against current HEAD: no drift** |
| S-2 Prior assessment commission | `tests/results/CHORAIS-CHORD/AUTHORITY-CHORAIS-CHORD-POST-MVP-LANGUAGE-ARCHITECTURE-AND-PORTABILITY-ASSESSMENT-01.md` | Committed `38945003` |
| S-3 Discussion transcript | `tests/results/CHORAIS-CHORD/Language-evolution-discussion-transcript.md` | Untracked at session start; 4,086 lines; read in full; **committed with this package as binding source material** |
| S-4 This commission | `tests/results/CHORAIS-CHORD/AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-COMMISSION-01.md` | Recorded verbatim this session |
| S-5 WS-LE / WS-7 instruments | `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/` (WS7-M1..M7, WSLE-M0..M5 series incl. `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md`) | Read-only; governance state cross-checked (D7 §1) |
| S-6 Current production tree | `chord/`, `chorais/`, `sutarti/` | Read-only at HEAD `38945003` |

## 2. Code, grammar and schema references (as-built, current HEAD)

| Reference | Fact used |
|---|---|
| `chord/grammar/Chord.g4:1045`; `chord/parser/ast.py:2481` | No arithmetic operators — Phase 1 first-class item |
| `chord/parser/ast.py:2644` | `parse_chord_text` single-source parser |
| `chord/parser/ast.py:1309`; `Chord.g4:1310` | Imports = persona-composition, not file import — module system is new |
| `chord/ir/types.py:157-165` | `LEXICAL_SCOPE_KINDS` — 6 closed kinds; any scope extension is a ratification question |
| `chord/ir/builder.py:1701-1714`, `:4605-4617` | Loop publication / branch rejection guards — publication discipline precedent |
| `chord/bootstrap/chord_to_scena.py:70`, `:294` | Bootstrap pathway + stdlib registry load |
| `chorais/scena/canonical.py:54-93` | `__ir_type`-tagged JSON — persisted-Scena compilation-authority candidate (D3 §2) |
| `chorais/runtime/parallel_coordinator.py:42,71-130` | ThreadPoolExecutor-per-join-scope; `quorum_<n>` strategies — existing concurrency semantics |
| `chorais/execution/sutarti_bridge.py`; `sutarti/engine/communication/transport.py:8-17` | In-process bridge; in-memory transport — no multi-node execution |
| `chorais/natos/natos_envelope.py:192`; `natos_envelope_v2.py`; `envelope_converters.py`; `hardening.py`; `determinism_hardening.py` | v1 "1.0.0" / v2 "2.0" split; one-way →v1 converter only; duplicated serialiser logic — P0-1 |
| `accepted_output_journal.py` | In-memory, execution-scoped journal; durable S-2 RESERVED — I-2 gap |
| Parser pins | `8602cb31…` / `ab94d675…` / `f1bf628f…`; reserved words 118 — grammar-epoch discipline |
| XM8 | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` / 405 members / X.M.8 / LOCKED — untouched |

**Test baseline:** LE-M5 full-unit sweep 11,913 passed / 3 failed (M7 exempt-surface digest, persona M7 pin, DS18 stale-manifest — the standing attributed preservation qualifications) / 12 skipped / 400 subtests. No test was executed or modified by this commission; design/evidence only.

**Evidence gaps identified:** (a) no typed expression IR exists — every expression-semantics claim about the future is proposal, not measurement; (b) no durable journal — restart/resume claims in D4 are design targets with explicit GAP markers (I-2, I-5, I-6, I-7, I-8); (c) no multi-node transport — all Phase 5 content is contingent; (d) transcript positions are design opinion, verified here for internal consistency but not falsifiable against a running system beyond the as-built facts cited above; (e) no LE-M5 acceptance instrument exists (D7 §1) — future-concern handover cites verification state, not acceptance state.

## 3. Contradictions surfaced (AC-01)

| # | Contradiction | Resolution carried into the package |
|---|---|---|
| C-1 | **Commission §3.3-3.5 describes transcript content that is not in the transcript.** `callback`, `event`, `signal` (external control), `hook`, the capability-manifest three-gate mechanism, and the accepted-outputs-as-durable-facts invariant appear **nowhere** in the transcript. The transcript's ONLY "signals" usage is the nonfatal-diagnostics channel (L3631-3652, "kept distinct from Lattice's domain-level Signals" L3652) — and it never flags the two-meanings collision the commission describes. | **RESOLVED BY AUTHORITY CLARIFICATION** (`AUTHORITY-CHORD-FUTURE-LANGUAGE-EVOLUTION-C1-PROVENANCE-AND-COMMUNICATION-SEMANTICS-CLARIFICATION-01`): the discrepancy is one of **provenance, not contradiction** — three successive architectural stages (transcript = original exploration; assessment = feasibility; subsequent Authority discussion = the communication/durability architecture), with the later concepts SHALL NOT be attributed to the transcript. Full resolution text recorded in `CHORD-C1-RESOLUTION-AND-COMMUNICATION-SEMANTICS-ADDENDUM-01.md` §2 and in the D6 register; ND-3 terminology ACCEPTED. The reconciliation treatment below stands as recorded at execution time; no historical text has been rewritten. |
| C-2 | **Transcript factual drift (L2878-2885):** claims WS-LE foundations include "`let mut`", "Numeric types and comparisons", "Conditionals and loops" — none accurate as built: no `let mut` exists, arithmetic is absent (`Chord.g4:1045`), iteration is bounded `for each` only. | Recorded as transcript drift; D2 classifies the drift claims as NOT-PROPOSED/NOT-BUILT; D6 Part 3 revalidates against the tree. |
| C-3 | **Transcript L698-705 "That's already distributed execution"** — unsupported: the Sutarti transport is in-memory/in-process; no multi-node execution exists. | Recorded as drift; Phase 5 remains only-if-demonstrated (AD-10). |
| C-4 | **Transcript assumes durable replay persistence** throughout its restart/replay sections (e.g. checkpoint sketch L3019-3029), while the journal is in-memory and checkpoint/resume is prohibited (Pause #12). | D4 marks every durability invariant with its as-built gap status; the checkpoint sketch is treated as a proposal walked back by the transcript itself (L3032-3041) and prohibited regardless (Pause #12). |
| C-5 | **Transcript never mentions** NATOS v1/v2 fragmentation, WS-7, or blueprint staleness — the three hardest current-state facts. | The reconciliation (D3 §2, D6 Part 3) supplies them; transcript-only claims were never allowed to stand as current-state evidence. |
| C-6 | **DX meaning changed mid-transcript** (L834: "DX is Developer Experience, not Distributed Execution" — superseding L686, L730-740). | Followed the corrected meaning throughout; sequencing knock-ons applied (D1 §3; D5 layering). |
| C-7 | **Internal cross-source tension:** transcript prefers compiler-generated checkpoints at boundaries (L3032-3041) while also saying restart/replay should be language-level properties without runtime checkpoint machinery (L3266-3275). | D4 §6bis allocates it: language-level *properties* (compiler guarantees) + runtime *enforcement* (journal/admission evidence), with checkpoints prohibited pending Pause #12 disposition — both transcript positions honoured without contradiction. |

## 4. Acceptance gates AC-01..AC-16

| Gate | Verdict | Evidence |
|---|---|---|
| AC-01 All three source bodies reconciled, contradictions surfaced | **GREEN** | S-1/S-2/S-3 all read and cross-checked; §3 contradictions C-1..C-7 explicit; drift revalidated against tree |
| AC-02 AD-01..AD-12 individually dispositioned | **GREEN** | D6 Part 1 — 12/12 dispositioned with evidence, consequences, decision needed |
| AC-03 Twelve candidate primitive names evaluated without implementation claims | **GREEN** | D2 full matrix — every name statused EXISTING / RESERVED-CONCEPT / DESIGN-REFERENCE / NOT-PROPOSED; zero implementation claims |
| AC-04 Internal callback vs external hook boundary unambiguous | **GREEN** | D4 §4 boundary rules 1-3; D2 §2 semantics; ND-5 distinction rule; failure rows H-6/H-7 |
| AC-05 Host event nondeterminism separated from accepted execution durability | **GREEN** | D4 §4 emission/delivery/admission table; determinism-frontier rule 5; H-5 |
| AC-06 Recorded replay, restart, uncertain external effects distinguished | **GREEN** | D4 §2 four-lifecycle table with as-built status; D4 §5 OutcomeUnknown vs Timeout, U-1..U-4, no-blind-repeat rule |
| AC-07 Capability manifests + three admission gates defined | **GREEN** | D3 §5-§7 — ordered, independent gates; manifest = requirements never permission; fail-closed + explicit fallback |
| AC-08 Pure/effectful + typed-error semantics map to existing runtime evidence | **GREEN** | D3 §4 mapping table (six classes → stage kinds); §8.2 WS-7 mapping mandatory; H-9 mis-declaration failure |
| AC-09 Canonical IR portability gaps + backend conformance obligations explicit | **GREEN** | D3 §2 conditions C-1/C-2; §9 serialisation + conformance vectors (golden/dark/serialisation/replay parity) |
| AC-10 NATOS v1/v2, Registry/Sutarti, foreign adapter boundaries accurate | **GREEN** | D6 Part 3 revalidation (no bridge, one-way converter, duplicated serialisers); layering per transcript L4013-4043; adapter weaker-guarantee disclosure (D3 §7 rule 4) |
| AC-11 Mesh quorum/decision authority + replication variants separate | **GREEN** | D5 Phase 5 discipline (execution vs decision quorum; five replication types separate; snapshot membership; P5 local-realisation) |
| AC-12 RC first slice bounded, testable, no multi-node infrastructure required | **GREEN** | D5 Phase 1 — Python-only, single evaluator, blast radius estimated, FM-M9 test obligations, grammar-epoch rollback |
| AC-13 WS-LE closure dependencies and future-concern recording separated | **GREEN** | D7 §2 exact three-step sequence; §5 dependency statement; no closure declared; CHORD-level placement with no `.fugue/` change |
| AC-14 Reserved pauses, certified surfaces, governance restrictions preserved | **GREEN** | Pause #12 binding throughout (D4/D5); no certified-surface change; XM8/M7/13 pauses/FCQR statuses unchanged; no second evaluator/resolver/scheduler anywhere |
| AC-15 Deliverables include evidence, exclusions, open decisions, honest feasibility judgment | **GREEN** | §2 gaps; every deliverable's non-actions section; D6 open sub-questions (ND-8 arithmetic split); §5 verdict below |
| AC-16 No implementation or ratification inferred from design acceptance | **GREEN** | Every document carries NOT RATIFIED/NOT IMPLEMENTED framing; D2 ratification boundary; D5 phase gates; STOP directives throughout |

**16/16 GREEN.** No gate required an AMBER downgrade: where future capability claims could not be evidenced (durability, distributed), the gates are satisfied by *honest gap-marking* rather than optimistic assertion — which is what the gates demand.

## 5. Feasibility verdict (honest, not assumed)

**Overall: AMBER — with a GREEN-bounded RC entry.**

- **GREEN for the bounded Python-first computational slice (Phase 1) as the RC entry candidate.** Evidence: the grammar→AST→FileIR→EffectiveIR→lowering→evaluator→Canonical Scena pipeline has been driven end-to-end four times under authority discipline (LE-M1..M4) and verified across the full corpus (LE-M5, 28/28, 11,913-test sweep, zero unexplained drift); parser regeneration and pin discipline are proven tooling; FM-M9 fixture methodology is established. Phase 1 is more of the same discipline applied to new grammar space — the highest-confidence large increment available.
- **AMBER for the full direction.** The durability substrate (durable journal, restart), communication primitives (event/signal/hook), and distributed substrate (multi-node transport, mesh) all depend on infrastructure that does not exist today: in-memory journal (S-2 RESERVED), in-process Sutarti transport, no v1/v2 NATOS bridge, Pause #12 prohibition, zero multi-node code. These are design targets, honestly marked (D4 GAP column; D5 phases 3-5), and their feasibility cannot be claimed — only their design coherence, which this package establishes.
- **Structural caveat (known, carried):** string-carried predicates are the one place where the existing IR cannot yet carry the future; the typed-ExpressionIR freeze (F-1) is the gate that clears it.

## 6. Recommended first RC implementation commission

**Commission candidate: "CHORD-RC-PHASE-1-COMPUTATIONAL-CORE IMPLEMENTATION COMMISSION"** — the Phase 1 slice of D5, with these properties:

1. **Scope:** arithmetic + string ops, expression-position collections, functions with declared effects, modules import/export, multiple named returns + WS-7-mapped typed errors, structs/interfaces, declaration-before-execution static resolution (D5 Phase 1 table).
2. **Preconditions:** P0-2 blueprint regeneration and P0-3 sequencing decision ratified first (or explicitly waived by Authority); WS-LE closure state per D7 §2 acknowledged in the commission preamble.
3. **Open sub-decision for the Authority:** arithmetic as a preliminary standalone milestone or bundled with the core (ND-8).
4. **Methodology:** FM-M9; golden/dark/integration populations per capability; corpus-module addition; one full-unit sweep per milestone with attribution; grammar-epoch pins + preservation anchor before first commit; XM8 graduation only per established process.
5. **Explicit exclusions:** everything in D5 "NOT in Phase 1"; no durability, communication, distributed, or NATOS runtime work; Pause #12 untouched.

## 7. Refinement incorporation (R1 amendment record, 2026-12-22)

The Authority's consolidated review of this corpus returned GREEN for architectural direction / AMBER for conditional ratification with five required refinements (AR-01..AR-05), operationalised by `AUTHORITY-CHORD-FUTURE-LANGUAGE-REFINEMENT-AND-OPEN-PROGRAMME-DIRECTION-01`. The amendments are applied additively to D1-D5 and this report — no historical text rewritten; exact changed clauses recorded in `CHORD-AR01-AR05-REFINEMENT-AMENDMENT-01.md`:

| Refinement | Where applied | Effect on this report's findings |
|---|---|---|
| AR-01 | D3 §1.4 (two-stage carriage plan); D5 Revision 01 (P1-M0 before/alongside P1-M1); D1 §12 | **Improves §5's structural caveat**: the string-carriage debt risk is reduced by gating the minimal typed ExpressionIR design ahead of any new expression emission; the Phase 2 freeze (F-1) is unchanged as the authority gate |
| AR-02 | D1 §8 rule R-7; D2 §2.2 trigger row rewritten; D2 §2.5 boundary clause; D4 §4.1 rule 7 | Strengthens AC-04: the callback trigger list's "declared event within the execution's scope" is withdrawn — internal-condition triggers only |
| AR-03 | D4 §4 emission-row determinism cell; D2 §2.3 note | Corrects an overpromise: recorded causal ordering, not universal deterministic emission order |
| AR-04 | D1 §8 R-6 annotation; D2 §2.5 Resumption row; D4 §4.1 rule 3 annotation; D6 ND-4 note | Resumption is an optional candidate future GOV model; default is new independently identified executions |
| AR-05 | D5 Revision 01 Phase 0 split (P0-A/P0-B) | Removes the implementation-classification inconsistency: design work separated from separately commissioned remediation |

**Gate verdicts AC-01..AC-16: unchanged (16/16 GREEN)** — the refinements tighten existing gates rather than reopening them. The §5 feasibility verdict remains **AMBER with GREEN-bounded RC entry**, now with the added note that the proposed first RC commission, if issued, should follow the revised slice portfolio (P1-M0/P1-M1 first) rather than the original monolithic Phase 1 block.

**STOP at Authority review.** No phase, keyword, contract or commission in this package is released by its acceptance of evidence; every release is a separate Authority act.

---

End of D8.

CHORD-EVIDENCE-AND-ACCEPTANCE-REPORT-01
