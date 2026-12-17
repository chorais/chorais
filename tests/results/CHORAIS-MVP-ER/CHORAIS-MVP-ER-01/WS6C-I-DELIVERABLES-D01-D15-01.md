# WS6C-I-D01..D15 — Final Implementation Deliverables (Consolidated)

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS6C-CERTIFIED-IMPLEMENTATION-AND-MILESTONE-EXECUTION-COMMISSION-01 §19, as supplemented by AUTHORITY-CHORAIS-MVP-ER-01-WS6C-M7-LIVE-ACCEPTANCE-REGRESSION-AND-PRESERVATION-CHECKLIST-01 §10. Deliverables D02..D15 are consolidated here as sections (established M1..M6 practice); each cites its primary evidence. WS6-C implementation acceptance and closure remain AUTHORITY-RESERVED.

---

## WS6C-I-D01: Pre-Implementation Approval Record

Recorded at `WS6C-I-PRE-IMPLEMENTATION-APPROVAL-RECORD-01.md` (same directory). IMP-C01..IMP-C18: **18/18 PASS** before the first behavioural edit — commission recorded verbatim; HEAD and working tree attributed; XM8 baseline digest `7d4c4093…` / membership 399 independently verified; pinned-file digests independently recomputed; certified-surface schedule reconciled; frozen contracts inventoried; pause #1 narrow exception, pause #2 continuing-use boundary and O-R10 activation authority recorded; consensus engine confirmed unwired; Registry prohibition, alias grammar/validation contract, PPRST stable-ID contract, R-28 Option R contract and EMR identity compatibility confirmed; targeted test baseline recorded; interim drift ledger and milestone evidence/reporting plan established.

## WS6C-I-D02: Milestone M1..M7 Reports

| Milestone | Report | Authority disposition |
|---|---|---|
| M1 alias language | `WS6C-M1-ALIAS-LANGUAGE-IMPLEMENTATION-REPORT-01.md` | GREEN ACCEPTED (13 new alias tests; 1,218 targeted; full suite at M1 10,798 passed / 12 skipped; sanity 174/174) |
| M2 PPRST | `WS6C-M2-PPRST-IMPLEMENTATION-REPORT-01.md` | GREEN ACCEPTED (17 tests; 1,267 targeted) |
| M3 alias binding | `WS6C-M3-ALIAS-BINDING-IMPLEMENTATION-REPORT-01.md` | GREEN ACCEPTED (21 tests; 1,490 targeted) |
| M4 R-28 multiple outputs | `WS6C-M4-R28-MULTIPLE-OUTPUT-IMPLEMENTATION-REPORT-01.md` | GREEN ACCEPTED (28 + 39 WS6-B compat tests; 1,519 targeted) |
| M5 collective EMR/replay | `WS6C-M5-COLLECTIVE-EMR-REPLAY-IMPLEMENTATION-REPORT-01.md` | GREEN ACCEPTED (23 tests; 1,661 combined) |
| M6 governed agreement | `WS6C-M6-GOVERNED-AGREEMENT-IMPLEMENTATION-REPORT-01.md` | GREEN ACCEPTED WITH RECORDED QUALIFICATIONS (34 tests; 1,662 combined) |
| M7 live conformance | `WS6C-M7-LIVE-CONFORMANCE-IMPLEMENTATION-REPORT-01.md` | RETURNED FOR AUTHORITY DETERMINATION — 13/20 gates PASS; R-28 live structural blocker returned with three remediation options |

All seven milestones: zero unexplained XM8 drift at each checkpoint; certified-surface compliance PASS at each checkpoint.

## WS6C-I-D03: Alias Grammar and IR Conformance

- Authorised production `scenaInvocationStmt : (scenaTypeAnchor)? IDENTIFIER scenaInvocationArgs? (AS IDENTIFIER)?` implemented in `chord/grammar/Chord.g4`; `spec/chord.ebnf` replicated; parser regenerated via the mandated toolchain (rebuild reconciliation G1–G7 PASS). Stage-scoped case-sensitive aliases; duplicate aliases fail closed; alias/canonical collisions fail closed; multiple instances of one canonical persona permitted with distinct aliases; uses-block aliases remain lookup sugar (never conflated); legacy unaliased identity compatible; chorus assembly restrictions unchanged.
- Carriage: `InvocationAST.alias` → `InvocationIR.alias` → builder propagation → validator uniqueness/collision checks.
- Evidence: M1 suite 13 new alias tests PASS; existing Chord fixtures parse unchanged; targeted 1,218 passed; chord-sanity 174/174 at M1 (175/175 at completion).

## WS6C-I-D04: PPRST and Stable Identity Conformance

- Schema `ws6c-member-registry:1.0`: per-stage immutable Effective IR resolution contracts carrying authored symbol identity, resolver identity/version, canonical exact-reference query, reserved predicate specification, candidate cardinality, dormant selection-policy reference (`authored_exact_ref@1`), stable logical member ID, selected Registry-object identity, separately attributable execution binding, append-only resolution evidence and future recovery fields.
- Determinations ratified at the M2 checkpoint: programme scope `<scena>@<version>`; stage identity = authored stage name; logical member ID = deterministic SHA-256 over programme scope + stage identity + authored symbol; output identity `{member_id, output_index}`; parallel-action aliases carried for attribution but excluded from collective PPRST membership.
- Evidence: M2 suite 17 tests PASS — stage-scoped aliases resolve uniquely; stable IDs deterministic; member reordering does not change aliased IDs; persona-version change does not change logical IDs; alias/stage rename creates a new identity; one candidate per executable WS6-C symbol; no silent fallback; no general CSP execution; no Registry modification.

## WS6C-I-D05: Alias-Indexed WS-3 Binding

- Additive alias-keyed member view (`members.<alias>.outputs.<index>.<field>` structured; `members.<alias>.outputs.<index>.output` opaque) ratified at M3 with the D06 output-shape clarification; canonical identity provenance and `{member_id, output_index}` `output_identity` preserved per document; zero-based numeric sequence indexing in the existing `_lookup_path` accepted as an authorised additive resolver extension (mapping-key semantics unchanged; strings/bytes never indexable; malformed/out-of-range indices fail explicitly; no second resolver; existing WS-3 joins and bindings compatible).
- Evidence: M3 suite 21 tests PASS — two aliases to one canonical persona remain distinguishable; unknown alias and invalid index fail explicitly; no canonical fallback; existing unaliased keys/shapes unchanged; full WS6-A/B targeted population green. Live: `${stages.Deliberate.members.Scribe.outputs.0.statement}` consumed live in the Consume stage prompt (M7); `outputs.1` traversal undemonstrated live pending the R-28 remediation (see D06/D13).

## WS6C-I-D06: R-28 Materialisation Evidence

- Runtime-local Option R implemented at M4 in `chorais/runtime/stage_executor.py` (certified Group B): authored minimum/maximum cardinality; multiple-document strict parsing; per-document CIET validation; typed ordered zero-based outputs; `{member_id, output_index}` attribution; explicit whole-invocation failure (`runtime.stage.persona_output_cardinality_failed`); single-output behaviour preserved. Default multiple-mode bounds: min 1, max unbounded (determination A); `io_schema.outputs.multiplicity` is the execution contract, isolated `io_multiplicity` declarations remain inventory-only (B); trailing prose after a document set fails (C); primary unaliased entry retains index-zero identity (D); cardinality classification by execution mode (H).
- Evidence: M4 suite 28 tests + 39 WS6-B compatibility tests PASS; targeted 1,519 passed.
- **Live-class qualification:** live ≥2-document materialisation is structurally blocked by the certified WS5-C native wire contract (`persona_executor._io_schema_to_native_format`, excluded surface — per-document single-object schema + single-object prompt instruction; Ollama grammar-enforces `format`). The M7 blocker finding and the three remediation options (amend `persona_executor` for multiple-mode; re-scope evidence class; or min_outputs=1 variant) are returned for Authority determination. R-28 remains OPEN pending final implementation acceptance; runtime fail-closed behaviour at the blocker verified live as correct.

## WS6C-I-D07: Collective Provenance and EMR

- Additive journal/replay contract (M5, Group C surfaces `accepted_output_journal.py`, `replay_contract.py`, `replay_harness.py` + `stage_executor.py` integration): record_version 1 (legacy, no per-document identity) and 2 (aliased single/multiple-output with output-index identity; alias-only parallel-action carriage remains v1); identity dimensions `member_id` + `output_index` with canonical persona identity and authored-alias provenance preserved; collective-result key `(execution_id, stage_id, decision_procedure)` with explicit conflict on a second differing result; resolution attribution via the stable logical member ID (no separate resolution-event identifier required); write-time freezing, isolated handed-out copies, authoritative stored record = return value (determination G).
- Evidence: M5 suite 23 tests PASS; canonical-JSON SHA-256 integrity; idempotent duplicate writes; explicit conflicting-write rejection; deep-copy and execution-scope isolation; tamper rejection; EMJ-W12 test-pin update accepted.

## WS6C-I-D08: Replay and Legacy Compatibility

- Exact per-document replay identity; journal integrity verified before reuse; governance revalidated before reuse; recorded typed output preserved; alias-indexed references preserved; zero provider calls; no Registry rediscovery; explicit failure on missing/mismatched records (`replay.journal.missing_record`, `replay.journal.integrity_mismatch`); legacy record interpretation preserved — historical records never silently reinterpreted or migrated; no provider reinvocation during recorded replay.
- Evidence: M5 suite + M7 live component replay — Scribe output_index-0 record replayed live-journal record with digest match; tampered → explicit FAILED; missing → explicit FAILED; wire 7 → 7 (zero provider calls). Echo legacy record (v1) interpreted unchanged. Whole-scena replay SUCCESS conjunct correctly unavailable while a member is failed (correct fail-closed; see D06/D13).

## WS6C-I-D09: Governed Agreement and Dissent

- Runtime-local deterministic agreement under the recorded O-R10 activation authority (commission §3.3): `first_non_empty` byte-identical default; `unanimous_agreement` (eligible non-abstaining unanimity; abstention excluded from denominators; single-participant unanimity); `majority_agreement` (strictly greater than one-half; ties → explicit `runtime.stage.agreement_not_reached`); fail-closed authoring validation BEFORE dispatch (unknown keys, unsupported procedures, field violations, auxiliaries-with-`first_non_empty`); authoring-surface reconciliation `consensus_behaviour.agreement` + programmatic `config["agreement"]` precedence (ratified at M6); typed deterministic digest-grouped equality; refused/failed members excluded; abstention ≠ dissent ≠ refusal; non-selection never dissent; dissent attributable (participant key, field, value); no silent fallback; no Chairman/Arbiter; no institutional voting/veto; consensus engine UNWIRED; collective result journalled under the ACTUAL decision procedure (M5 §6 integration check; live-verified — the reached unanimous agreement is journalled as `unanimous_agreement`).
- Evidence: M6 suite 34 tests PASS; live: unanimous_agreement REACHED (2/2 eligible, agreed `approve`); majority_agreement REACHED (`strict_majority` threshold kind, 3 eligible, required 2, top group 2) with genuine attributable dissent (`persona:Skeptic#2`, `dissent_value: true`); failed member correctly excluded (2 eligible, not 3).

## WS6C-I-D10: Live LLM Conformance

Basis: batch-5 evidence log `WS6C-M7-LIVE-RUNNER-OUTPUT-01.txt` (473 lines; batch 5 of 5; the four earlier batch logs preserved). LIVE-G0 15/15 PASS before every batch; baseline model `gemma4:12b` on every wire payload; authorised remote Ollama endpoint (redacted); 35 invocations across 5 bounded batches (each batch within [3, 7]); NSO-01/02/03 PASS; M3-compat PASS.

- **M7-A01..A20: 13 PASS / 7 FAIL.** PASS: A01, A02, A09, A10, A11, A12, A13, A14, A15, A16, A17, A19, A20. FAIL: A03, A04, A05, A06, A07, A08, A18 — all cascading from the single R-28 structural blocker (excluded wire contract; see D06).
- LIVE-C01..C10: C05, C05b, C06, C07, C08 (+C08b), C10 PASS; C01, C02, C03, C04, C09 FAIL on the same cascade (C09's replay mechanics all pass; only the whole-scena SUCCESS conjunct fails, correctly).
- Demonstrated live: full identity chain `member:<sha256>` identical across alias view → `output_identity` → journal records → collective `member_references`; canonical persona identity separately attributable (`identity_origin: authored_alias`); genuine disagreement with attributable dissent; correct governance exclusion; refusal scenario with ZERO wire and ZERO journals; 6 member journal records (5× v2 + Echo v1) + 2 collective records; journalled outcome = actual procedure; replay integrity (match/tamper/missing) with zero provider calls.
- Honest qualifications: canonical model resolution literal `"default"` recorded (envelope `provider_metadata.model` carries pre-substitution identity; actual wire/echo model `gemma4:12b`); endpoint tokens redacted; no mock fallback, response repair, silent model substitution or unauthorised provider/model.

## WS6C-I-D11: Full Unit Regression

- Targeted pop 1 (WS6C M1–M6 + WS6A/B + WS5A/B/C + WS3A–D + WS4 + EMR/journal/replay): **556 passed / 14 subtests, 0 failed**.
- Targeted pop 2 (tests/chord + tests/scena + effective-IR + chord-sanity-negative + cluster/chorus governance): **1263 passed / 10 subtests, 0 failed**. Chord sanity **175/175**.
- Targeted pop 3 (tests/mvp/cli + tests/mvp/scena + XM8 lockdown + e2e): 129 passed / 396 subtests; 9 failed — ALL preservation-related (ledger-attributed pinned-surface subfailures; resolved by the re-freeze proposal).
- Complete unit suite (`tests/unit` — IMP-C16-recorded scope), run ONCE at implementation completion: first run 1 failed (`test_every_stage_ir_field_has_disposition` — M2's `StageIR.member_resolution_table` lacked a WS-1 disposition; unobserved since no full suite had run since M1); remediated within authorised scope under checklist §6.2 (register entry `stage_ir.member_resolution_table`, mirror of the WS-4 `aggregate_mode` pattern; targeted confirmation 127 passed); **complete suite rerun: 10,923 passed / 12 skipped / 351 subtests — GREEN**. No rerun thereafter (passing-suite policy; no material behavioural change after the green run).

## WS6C-I-D12: XM8 Interim Drift and Re-freeze Proposal

- Interim ledger `.fugue/preservation/INTERIM-XM8-DRIFT-LEDGER-WS6C-IMPLEMENTATION-01.md` — sections M1..M7 complete; entries M1-1..M1-10, M2-1..M2-3, M3-1/M3-2, M4-1..M4-4, M5-1..M5-6, M6-1..M6-3, M7-1..M7-3; every entry attributed, digest-paired and explained.
- Manifest UNTOUCHED: SHA-256 `7d4c4093…`, membership 399, zero manifest drift throughout. Post-M7 lockdown: exactly 9 pinned-surface discrepancies, all ledger-matched, ZERO unexplained drift.
- Consolidated proposal: `WS6C-XM8-XM7-CONSOLIDATED-PRESERVATION-PROPOSAL-01.md` — complete before/after digest pairs for all 9 changed pinned surfaces, unpinned inventory with classifications, membership 399 proposed unchanged (candidate additions listed for separate determination), and the XM7 single-field golden-fingerprint correction (pinned `172e202d…` → actual `bf5ae096…`, caused solely by the authorised M2/M3 Effective-IR serialisation changes; all other golden fingerprints unchanged). **Both re-pins await separate Authority approval; nothing self-executed.**

## WS6C-I-D13: Residual Concerns and Qualifications

1. **R-28 live-class blocker (primary).** Live ≥2-document materialisation is structurally impossible under the certified WS5-C native wire contract (excluded surface `persona_executor`). Three remediation options returned (D06/M7 report §4.1); Authority determination required. Component-level evidence complete and green.
2. **S-1 durable restart (carried from M5/M6).** The accepted-output journal remains in-memory; recorded replay and integrity are demonstrated, not durable crash recovery after process termination. Recorded in WS6-D successor dependencies (D14).
3. **M6 dissent-truthiness qualification — final confirmation.** The implementation follows the accepted authored-field truthiness contract exactly as reported at M6: `_ws6c_truthy` applies Python truthiness to the authored dissent-field value (`0` and `"false"` are truthy and constitute dissent; absent/empty/None produce no dissent entry; dissent never inferred from non-selection). This confirmation is of implemented-and-accepted behaviour; the Authority did not ratify it as a general semantic interpretation, and no behavioural correction was authorised.
4. **XM7 golden-fingerprint discrepancy.** Single-field, fully attributed (D12); correction proposed, fixture unchanged pending approval.
5. **Model-resolution attribution.** Envelope `provider_metadata.model` carries the pre-substitution canonical literal `"default"`; actual wire model `gemma4:12b` on every call. Recorded honestly; cosmetic post-substitution attribution left to the Authority (D14 dependency).
6. **Whole-scena replay SUCCESS conjunct.** Unavailable while any member fails (no accepted-output record — correct fail-closed); will demonstrate once R-28 remediation enables a fully-successful live population.
7. R-17/R-27/R-29/R-30 unchanged and unaffected.

## WS6C-I-D14: WS6-D Successor Dependencies

Committed but UNOPENED. Recorded successor dependencies arising from WS6-C implementation:

1. **Predicate evaluation** — the reserved predicate-specification field in the PPRST remains dormant; WS6-D owns predicate-filtered discovery and explicit unsupported-predicate replacement.
2. **Multi-candidate CSP execution** — `authored_exact_ref@1` selection policy is dormant and single-candidate; WS6-D owns Registry-stewarded selection-policy references, request-scoped selection parameters, explicit CSP execution, repeatable candidate discovery, resolution-event provenance and governed re-resolution per the final design acceptance §4.
3. **Durable journal** — S-1: durable crash recovery/restart semantics for the accepted-output journal are unestablished and belong to a future WS6-D-adjacent capability.
4. **Multiple-mode native wire contract** — the R-28 live blocker (D06/D13-1): the `persona_executor` native translation requires a multiple-document wire representation (array-tolerant schema or suppressed format) for live-class R-28 conformance; requires a narrow certified-surface amendment instrument regardless of which M7 remediation option the Authority selects.
5. **Provider metadata attribution** — post-substitution model identity in `provider_metadata` (D13-5), if the Authority directs it.
6. **Governed recovery and rebinding interfaces** — per the final design acceptance §4 future-uses list.

## WS6C-I-D15: Final Implementation Acceptance Recommendation

Per checklist §10 permitted recommendations, Zed recommends to the Authority:

- **PASS WITH RECORDED QUALIFICATIONS** on all demonstrated WS6-C capabilities: alias language and carriage; PPRST and stable identity; alias-indexed WS-3 binding; R-28 runtime Option R (component class); collective provenance and EMR; replay integrity and legacy compatibility; governed non-privileged agreement with attributable dissent; governance refusal; live conformance of the identity chain, both agreement procedures, journalling, provenance and replay mechanics (13/20 live gates PASS; LIVE-G0 15/15 × 5 batches; 35 bounded live invocations; full unit regression 10,923 passed / 12 skipped / 351 subtests GREEN; chord-sanity 175/175; zero unexplained XM8 drift).
- **RETURN FOR CORRECTION on the R-28 live gates** (M7-A03..A08, A18 / LIVE-C01..C04, C09): a single structural blocker in an excluded surface requires an Authority determination between the three remediation options (§4.1 of the M7 report); recommendation: option (a), a narrow certified-surface amendment to `persona_executor` for multiple-mode wire representation, with parity re-pin, fresh LIVE-G0 and a bounded live re-run.
- **XM8 re-freeze and XM7 re-pin:** separate Authority approval requested (D12); nothing self-executed.
- **WS6-C closure:** NOT self-certified. Implementation acceptance, R-28 final disposition, preservation authority, qualifications and closure readiness remain AUTHORITY-RESERVED.
