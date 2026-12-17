# WS6C-R28-CONCERN-RECONCILIATION-EVIDENCE-01 — R-28 (RC-WS5C-CLUSTER-MULTIPLICITY-01) Concern-Specific Reconciliation Evidence

**Authority:** figurativelycthulhu. **Executor:** Zed.
**Programme:** Chorais MVP Execution Realisation. **Tranche:** CHORAIS-MVP-ER-01.
**Phase:** WS6-C, Governed Collective Agreement (post M7-FIX corrective cycle).
**Date:** 2026-12-17. **Repository HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (working tree intentionally dirty; no commit, no push).

**Classification:** read-only concern reconciliation evidence. **No runtime, test, fixture, manifest, golden-fixture, register or FCQR change was made by this document.** R-28 is **NOT self-closed** by this document; register mutation and closure are Authority acts. The register entry and FCQR row below are quoted verbatim and remain preserved unchanged.

**Governing instrument:** AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-FIX-AUTHORITY-REVIEW-AND-RECOMMENDED-DISPOSITION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-FIX-AUTHORITY-REVIEW-AND-RECOMMENDED-DISPOSITION-01.md`), §3:

> "My recommendation is to close R-28 for its defined WS6-C scope. … The remaining qualification is that cardinality enforcement occurs after materialisation, rather than being guaranteed by the provider's native format. That is not necessarily a defect. The important acceptance property is that invalid cardinality cannot produce a successful accepted result. I would therefore recommend: **R-28: CLOSED, SUBJECT TO FINAL CONCERN-SPECIFIC RECONCILIATION. If R-28's original governing definition explicitly requires provider-side cardinality enforcement, that requirement must be assessed before closure.**"

This document performs that final concern-specific reconciliation: it maps R-28's original governing definition against the PMR origin evidence and the accepted WS6-C M1..M7-FIX evidence, and resolves the Authority's conditional.

---

## 1. R-28 original governing definition (verbatim)

Register entry R-28, `MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (`/Users/calum.shaw-mackay/dev/chorais/.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md`, entry recorded 2026-12-16):

| Field | Verbatim record |
|---|---|
| Identifier | RC-WS5C-CLUSTER-MULTIPLICITY-01 |
| Title | Cluster Persona `multiplicity: multiple` Materialisation and Downstream Consumption Conformance |
| Origin | WS5-C persona-materialisation assessment — five cluster personas (Arbiter, DivergentExplorer, Mediator, OutcomeReviewer, Synthesiser) inventoried with `object`-typed fields and `multiplicity: multiple`, materialisation **not exercised at any point** (`tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-EVIDENCE-01.md` :87-96, :100; M4 static classifications :420-423); preserved unallocated through WS5-C closure (Qualification Q4) and WS-5 overall closure (D-9 candidate 1); registration AUTHORISED conditionally by AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 §5 (conditions verified, E-3) |
| Current status (at registration) | OPEN, DEFERRED — NO CLUSTER IMPLEMENTATION, ACTIVATION OR UNFENCING AUTHORISED |
| Observed limitation | `multiplicity: multiple` materialisation for cluster personas has not been demonstrated end to end: the five cluster personas' object-typed output fields are statically declared (M4) and their multiplicity semantics — whether multiple object outputs materialise as collections, and how `${stages.<StageName>.structured.content.<FieldName>}` references them downstream through the existing WS-3 resolver — are undemonstrated. No cluster execution or consensus capability may be inferred from WS5-C acceptance |
| Closure requirement | **"Demonstrate end-to-end `multiplicity: multiple` materialisation for the cluster personas and downstream consumption through the accepted field-reference contract, without cluster activation/unfencing or consensus implementation outside separate Authority"** |
| Priority | MEDIUM (deferred; does not affect WS5-C acceptance; standing pauses #1/#2 remain binding on any future implementation — this registration is catalogue-only and does not constitute cluster implementation, activation or unfencing) |
| Destination / reconsideration trigger | WS-6 cluster execution and cognition — prospective, NOT OPENED; trigger: WS-6 commissioning or a separate cluster-conformance commission |
| Last determination | AUTHORITY-CHORAIS-MVP-ER-01-FUTURE-CONCERN-OWNERSHIP-AND-REGISTRATION-01 §5/§6.1 (2026-12-16) |

The FCQR Stream G row (row 16, `RC-WS5C-CLUSTER-MULTIPLICITY-01`, `.fugue/future/fcqr/INDEX.md`) carries the same substance by reference and is preserved unchanged.

---

## 2. Origin evidence (verbatim, PMR)

`WS5C-PMR-EVIDENCE-01.md` §PMR-D1 table B (:87-96) — the five cluster personas, all declared-only at the time:

> | 17 | Arbiter | `decision_matrix: object`, `candidate_scores: object`, `adjudication_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
> | 18 | DivergentExplorer | `branch_map: object`, `provenance_table: object`, `exploration_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
> | 19 | Mediator | `conflict_matrix: object`, `compatibility_table: object`, `mediation_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
> | 20 | OutcomeReviewer | `quality_matrix: object`, `relevance_table: object`, `review_notes: string` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |
> | 21 | Synthesiser | `compatibility_map: object`, `synthesis_notes: string`, `source_trace: object` | **multiple** | Declared only (static) | not exercised | §D2 static enumeration |

`WS5C-PMR-EVIDENCE-01.md` :95-102 (cluster-persona notes):

> "Cluster-persona notes (recorded, not resolved): all five declare `multiplicity: multiple` and `object`-typed fields. The certified native translator (`PersonaExecutor._io_schema_to_native_format`, via the accepted `WS5A_IO_SCHEMA_TYPE_TOKENS` map in `stage_executor.py`) represents `object` natively (`object` → `object`), so the field tokens are translatable; however **`multiplicity: multiple` materialisation has not been exercised at any execution class** in this assessment."

`WS5C-PMR-EVIDENCE-01.md` §PMR-D9 :420-424 (classification rows):

> "| Arbiter | … path grammar demonstrated; **`multiplicity: multiple` materialisation unexercised** | **M4** (with multiplicity qualification) | static |
> | DivergentExplorer | … same | **M4** (multiplicity qualification) | static |
> | Mediator | … same | **M4** (multiplicity qualification) | static |
> | OutcomeReviewer | … same | **M4** (multiplicity qualification) | static |
> | Synthesiser | … same | **M4** (multiplicity qualification) | static |"

**Scope of the observed limitation at registration:** two undemonstrated properties — (i) whether multiple object outputs materialise as collections; (ii) how field references consume them downstream. Both are exactly what the closure requirement targets.

---

## 3. The Authority's conditional resolved: provider-side cardinality enforcement is NOT in the original definition

The Authority's recommendation made R-28 closure conditional on one assessment: *"If R-28's original governing definition explicitly requires provider-side cardinality enforcement, that requirement must be assessed before closure."*

**Determination: the original governing definition does NOT require provider-side cardinality enforcement.** Verified against all three authoritative records of the concern:

1. **Register entry (§1 above):** the closure requirement names exactly four elements — end-to-end `multiplicity: multiple` materialisation, downstream consumption through the accepted field-reference contract, no cluster activation/unfencing, no consensus implementation outside separate Authority. No provider-side, native-format or schema-level cardinality guarantee is mentioned anywhere in the entry's 13 fields.
2. **Origin evidence (§2 above):** PMR :87-102/:420-424 record only that materialisation was *unexercised*. The PMR notes explicitly observed the opposite polarity of the provider question — that field tokens *are* natively translatable — and flagged no provider-side multiplicity expectation. The PMR live section (§PMR-D6) demonstrates the accepted WS5-C materialisation philosophy: the provider-native format constrains generation; **CIET remains "the sole authority"** post-hoc ("native format carriage improves fidelity but CIET remains the sole authority"). Post-hoc validation as the enforcement authority is the accepted architecture, not a deviation from it.
3. **FCQR Stream G row 16:** same substance by reference; no provider-side cardinality language.

**Q3 compatibility (Authority recommendation §4):** the recommendation itself states the acceptance property: *"the important acceptance property is that invalid cardinality cannot produce a successful accepted result."* This property is demonstrated: authored minimum/maximum cardinality is enforced over the materialised document set with `runtime.stage.persona_output_cardinality_failed` (whole-invocation failure, never partial acceptance — M4 report §1/§2; FIX-C04 PASS), and every document must pass strict parsing and CIET validation before acceptance (FIX-C05 PASS; invalid documents fail closed — FIX-C06 PASS). Invalid cardinality therefore cannot reach an accepted result, journal record or downstream binding. The deliberate design boundary — no `minItems`/`maxItems` in the array native format — is disclosed in the M7-FIX package D07 (qualification 3/4) and recorded as such; under the resolved conditional it is not a closure blocker for R-28's defined scope.

---

## 4. Closure-requirement clause-by-clause evidence mapping

### 4.1 Clause 1 — "end-to-end `multiplicity: multiple` materialisation"

| Evidence item | Class | Record |
|---|---|---|
| Multiple-document materialisation engine (runtime-local Option R, `_ws5a_materialise_multiple_documents`) | UNIT | M4 report §1: array form + concatenated-object form; deterministic document-set parsing; strict per-document parse; per-document CIET validation with `output_index`/`output_count` attribution; ordered `content` list with zero-based stable ordering |
| M4 acceptance suite | UNIT | `tests/unit/test_ws6c_r28_multiple_outputs.py` — 28 passed (M4 report §2); targeted battery 1,519 passed / 42 subtests / 0 failed |
| DivergentExplorer multiple outputs (array form) | UNIT | M4 checklist gate 1 PASS |
| OutcomeReviewer multiple outputs (concatenated form) | UNIT | M4 checklist gate 2 PASS |
| Minimum cardinality enforced / maximum cardinality enforced | UNIT | M4 checklist gates 3–4 PASS; `min 2 / max 3 / actual 1 → runtime.stage.persona_output_cardinality_failed` (FIX-C04) |
| **Live multiple-output materialisation** | **LIVE** | M7-FIX batch 2 (`WS6C-M7-FIX-LIVE-RUNNER-OUTPUT-01.txt`, 20/20 PASS): Branches (Explorer) materialised **2 strictly-parsed, CIET-validated documents** from actual `gemma4:12b` execution, with per-document `{member_id, output_index}` identity — M7-A06 PASS; cardinality min 2 / max 3 enforced — M7-A07 PASS |
| Provider compatibility of the multiple-output representation | LIVE (probe) | `WS6C-M7-FIX-PROBE-OUTPUT-01.txt`: array native format returned 2 conforming documents from `gemma4:12b` under strict post-hoc verification — **PROVIDER-COMPATIBLE** |
| Single-output behaviour unchanged | UNIT | FIX-C02 PASS — single-mode prompt text and native schema byte-compatible with the accepted WS5-C contract; M4 §1 "the single path remains byte-identical" |

The WS6-B fail-closed pre-dispatch gate (`authored_cluster_output_multiplicity_unsupported`, evidence B-G13) was removed by explicit M3-checkpoint direction and superseded by the M4 implementation (M4 report §1, determination (f)); the historical B-G13 record is preserved unchanged.

### 4.2 Clause 2 — "downstream consumption through the accepted field-reference contract"

**Contract-evolution note (honest reconciliation, no silent reinterpretation).** R-28's register text cites the WS5-C-era reference contract `${stages.<StageName>.structured.content.<FieldName>}` — the accepted field-reference contract *as of registration* (2026-12-16). During WS6-C, the Authority ratified the collective alias-view contract at the M3 checkpoint (D06 determination, "ACCEPTED AND FORMALLY RATIFIED"): for structured outputs, `members.<alias>.outputs.<index>.<field>`; for opaque outputs, `members.<alias>.outputs.<index>.output`; each output document preserving `output_identity: {member_id, output_index}`. This evolution was **Authority-ratified, not silently reinterpreted** (M3 checkpoint disposition §2; historical design evidence preserved). The reconciliation therefore assesses downstream consumption against both:

- **WS5-C-era single-output contract:** unchanged and preserved — `${stages.<S>.structured.content.<F>}` remains authoritative for unaliased single-output personas (PMR-D4; FIX-C02 byte-compatibility). Under WS6-C multiple mode the unaliased primary entry retains index-zero identity and the full ordered set is exposed through the ratified alias view (M4 determination (d)).
- **WS6-C ratified alias-indexed contract:** downstream consumption of a multiple-output member through `${stages.<Stage>.members.<alias>.outputs.<index>.<field>}` is demonstrated **LIVE**: `${stages.Deliberate.members.Branches.outputs.1.branch_id}` resolved against a live-materialised document — M7-A08 PASS (M7-FIX package D03). Component/UNIT evidence at the dispatch boundary (`outputs.1.argument`) was demonstrated in M4 (M4 report §2).
- **Indexed binding negatives:** unknown aliases and invalid indices fail explicitly; no silent canonical fallback (M3 checkpoint acceptance; M3/M4 negative paths; zero-based numeric indexing accepted globally as an authorised additive resolver extension with strings/bytes non-indexable and malformed/out-of-range indices failing explicitly — M3 disposition §3).
- **Journalling and replay close the loop end-to-end:** per-document `{member_id, output_index}` journal identity — M7-A17 PASS (LIVE); collective-result journalling under the `(execution_id, stage_id, decision_procedure)` identity — M7-A16 PASS (LIVE); recorded replay of the per-document record under recorded identity with digest verification, governance revalidation and **zero additional provider calls** — M7-A18 PASS (over live journal records; batch 2 corrected the batch-1 evidence-runner projection defect; wire length asserted unchanged 7→7).

### 4.3 Clause 3 — "without cluster activation/unfencing"

- WS6-C execution proceeded exclusively through the accepted WS6-A/B canonical cluster execution pathway (pause #2 continuing-use permission, commission §3.2); no new cluster activation route, no general unfencing, no mesh rediscovery or rebinding (commission §2.2 exclusions; M4/M7-FIX certified-surface compliance tables).
- XM8 position at M7-FIX: starting manifest `7d4c4093…`, membership 399, **ten pinned-surface discrepancies all ledger-attributed, zero unexplained drift** (M7-FIX package D05; preservation proposal §3). No Registry modification (Registry surfaces behaviourally unchanged throughout M1..M7-FIX). Full unit suite green at the corrected baseline: **10,946 passed / 12 skipped / 0 failed**; chord sanity 175/175.

### 4.4 Clause 4 — "or consensus implementation outside separate Authority"

- `cognition/consensus/engine.py` remains **UNWIRED** (digest `e0ce4ec9…` unchanged throughout; FIX-C08 digest assertions).
- The only agreement capability activated is the O-R10-bounded runtime-local deterministic set: `first_non_empty`, `unanimous_agreement`, `majority_agreement` (commission §3.3; M6 accepted). No Chairman, privileged Arbiter, weighted voting, veto, institutional deliberation or WS6-D functionality (commission §2.2; all confirmed unchanged at M7-FIX).
- Live agreement evidence: `unanimous_agreement` reached (3/3 eligible approve) and `majority_agreement` reached with attributable Review dissent — M7-A12/A13 PASS; no silent `first_non_empty` fallback (LIVE-C05b / M7-A11 PASS).

---

## 5. Persona-coverage matrix (honest enumeration)

The register's Origin names five cluster personas. Coverage per persona, per the closure requirement's own terms (materialisation + downstream consumption demonstrated; the materialisation engine is **io-schema-driven and persona-agnostic** — it operates on the authored `io_schema.outputs.multiplicity` declaration, not persona identity, per M4 §1 and the WS5-A schema-normalisation architecture):

| Persona (register #) | Evidence class for `multiplicity: multiple` | Record |
|---|---|---|
| DivergentExplorer (18) | **UNIT + LIVE** | M4 array-form suite; LIVE: Branches (Explorer) 2 documents, strict parse + CIET, cardinality min2/max3, alias-indexed downstream binding `outputs.1.branch_id` (M7-A06/A07/A08) |
| OutcomeReviewer (20) | **UNIT** | M4 concatenated-form suite |
| Arbiter (17) | Shared-engine coverage only | Not individually executed. Same single materialisation code path; field tokens object-typed and natively translatable (PMR :96-99). Its prior M4-static qualification ("multiplicity unexercised") is superseded at the engine level but not at the per-persona execution level |
| Mediator (19) | Shared-engine coverage only | Not individually executed. Same basis |
| Synthesiser (21) | Shared-engine coverage only | Not individually executed. Same basis |

**Honest statement:** per-persona end-to-end execution is demonstrated for two of the five personas (DivergentExplorer at UNIT+LIVE, OutcomeReviewer at UNIT), covering both accepted document-set parse forms (array and concatenated) and the live path. The remaining three personas are covered by the same schema-driven engine but were not individually executed. Whether the closure requirement's phrase "for the cluster personas" requires per-persona execution enumeration or accepts schema-driven engine coverage with representative persona execution is an Authority weighing; this document does not decide it. Nothing in the register entry, PMR evidence or FCQR row names a per-persona execution-count criterion; the entry's mechanism language ("whether multiple object outputs materialise as collections, and how … references them downstream") targets the two undemonstrated *mechanism* properties, both of which are now demonstrated at UNIT and LIVE classes.

---

## 6. Conclusion

1. **The Authority's conditional resolves favourably:** R-28's original governing definition does **not** require provider-side cardinality enforcement. Post-materialisation runtime enforcement with fail-closed whole-invocation semantics — under which invalid cardinality cannot produce a successful accepted result — satisfies the acceptance property the Authority identified, and is consistent with the accepted WS5-C/WS6-C architecture in which CIET is the sole validation authority.
2. **The closure requirement's four clauses are evidenced:** end-to-end multiple-output materialisation (UNIT + LIVE, both parse forms, provider-compatible representation); downstream consumption through the field-reference contract (WS5-C contract preserved for single-output; WS6-C alias-indexed contract Authority-ratified at M3/D06 and demonstrated LIVE at `outputs.1.branch_id`, with explicit negatives and zero-provider replay); no cluster activation/unfencing (canonical WS6-A/B pathway only; XM8 ten-attributed/zero-unexplained; Registry unchanged); no consensus implementation outside separate Authority (engine unwired; O-R10-bounded procedures only).
3. **Per-persona breadth** is honestly enumerated (§5): two personas executed end-to-end (one at LIVE), three covered by the shared schema-driven engine without individual execution. The Authority weighs whether this satisfies "for the cluster personas".
4. **R-28 is CLOSABLE under the Authority's recommended disposition** ("CLOSED, SUBJECT TO FINAL CONCERN-SPECIFIC RECONCILIATION"), with this document as the required reconciliation. **R-28 is NOT closed by this document.** Register and FCQR mutation remain Authority acts; the register entry and FCQR Stream G row 16 remain preserved unchanged.
5. **Carried qualifications (unchanged, preserved):** Q1 durable restart (in-memory journal; same-process replay only); Q2 `"default"` → `gemma4:12b` attribution (R-29/R-30 remain OPEN); Q3 runtime post-materialisation cardinality enforcement (resolved non-blocking per §3 above); Q4 truthiness-based dissent classification (not ratified as general semantics); Q5 XM8/XM7 preservation proposed, not executed. R-17/R-27/R-29/R-30 remain OPEN and untouched by this document.

---

## 7. Evidence-class declaration

Per the M7 checklist §4 discipline, the evidence classes used in §4 are: **LIVE** (actual `gemma4:12b` invocations against the authorised remote Ollama endpoint, LIVE-G0 gated: M7-FIX batch 2 log, probe output), **UNIT** (pytest suites: M4 28-test suite, FIX corrective suite 23/23, targeted regression 768 passed / 50 subtests, full unit suite 10,946/12/351), **STATIC** (XM8 lockdown digests, manifest digest, FCQR/register quotation). No mock or component evidence is represented as satisfying a live-class clause; the single genuinely live-class clause (end-to-end materialisation and downstream consumption) is satisfied by live evidence.

**Files read (all read-only):** `.fugue/state/CHORAIS-MVP-ER/MVP-RESIDUAL-CONCERNS-REGISTER-01.md` (R-28 entry), `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS5C-PMR-EVIDENCE-01.md` (:87-102, :420-424), `.fugue/future/fcqr/INDEX.md` (Stream G row 16), `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-M4-R28-MULTIPLE-OUTPUT-IMPLEMENTATION-REPORT-01.md`, `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6C-M7-FIX-PACKAGE-D01-D07-01.md`.

**No source, test, fixture, manifest, golden-fixture, register or FCQR file was modified.** No commit, no push, no `.fugue/work/` population.

End of WS6C-R28-CONCERN-RECONCILIATION-EVIDENCE-01.
