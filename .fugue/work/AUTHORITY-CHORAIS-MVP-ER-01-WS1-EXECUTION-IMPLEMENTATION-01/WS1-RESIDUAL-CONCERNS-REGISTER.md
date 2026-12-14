# WS1-RESIDUAL-CONCERNS-REGISTER

Parent commission: AUTHORITY-CHORAIS-MVP-ER-01-WS1-EXECUTION-IMPLEMENTATION-01 (ISSUED AND RECORDED)
Acceptance disposition: AUTHORITY-CHORAIS-MVP-ER-01-WS1-I11-ACCEPTANCE-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/`)
Phase-4 acceptance disposition: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/` — RC-I11-2 CLOSED WITH QUALIFICATIONS; RC-I11-1 and RC-P4-1 remain OPEN)
Authority: figurativelycthulhu
Executor: Zed
Classification: Executor register — residual concerns, destinations and acceptance gates
Date: 12 December 2026

Purpose: record the OPEN residual concerns arising from the I-11 loader disposition with their Authority-assigned destinations and acceptance gates, per acceptance disposition §4.3/§5 and §13 (recording direction item 4). The register is a living record; new residual concerns identified in later phases are appended. No concern is closed without Authority determination.

## RC-I11-1 · DG-I11-1 — Admitted identity collision (last-wins overwrite)

- **Finding:** two *admitted* entry points with the same name silently overwrite (last-wins; `_providers[ep.name] = obj`, `chorais/execution/admission.py` provider map). Pre-existing behaviour, identical on the strict pathway; established empirically and recorded in `WS1-I11-LOADER-DISPOSITION-REPORT.md` (I11-D3 §7, I11-17).
- **Authority determination:** RC-I11-1 **OPEN, PRESERVED AND ROUTED** (disposition §4.2). Explicit collision refusal is the Authority's preferred future behaviour; collision handling is NOT authorised under I-11 scope; **WONT-FIX-WITH-RECORD is not adopted**.
- **Destination:** ECOS-J Plugin Formalisation for architectural consideration, or a separately authorised corrective commission.
- **Executor obligations (disposition §4.3):** preserve existing evidence; ensure System Probe uses collision-free identities; make no claim that duplicate admitted identities are safely arbitrated; preserve existing registry precedence contracts until a separate determination is issued.
- **Acceptance impact:** does not block Phase 3, provided no collision occurs in the authorised System Probe execution path. **Any observed collision affecting System Probe SHALL trigger an implementation stop and Authority referral** (disposition §4.4; commission stop-condition ST-12 adjacency).

## RC-I11-2 — Invocation refusal evidence (I11-15 / I11-23 gated on SP-08)

- **Finding:** I11-15 (eligible plugin admitted but invocation prohibited → no subprocess started) and I11-23 (unauthorised capability invocation → SP-08 process-non-start evidence) are structurally dependent on SP-08 and have not yet been exercised through the complete canonical execution pathway.
- **Authority determination:** RC-I11-2 **OPEN, MANDATORY PHASE 4 ACCEPTANCE GATE** (disposition §5.2).
- **Acceptance gate (Phase 4 / SP-08):** demonstrate that an admitted plugin capability is requested; runtime governance refuses the invocation; the prohibited shell subprocess does not start; the refusal is attributable; the refusal evidence is retained; and the execution outcome accurately represents the refusal.
- **Security distinction (binding, disposition §5.3):** the acceptance report SHALL explicitly state — SP-08 proves refusal before the shell subprocess starts; it does not prove that Python plugin import was prevented. These are separate security properties; post-load admission SHALL NOT be represented as equivalent to pre-load verification.
- **Closure condition:** RC-I11-2 may be recommended for closure only after SP-08 and the associated I11-15/I11-23 tests pass through the authorised runtime pathway (disposition §5.4).
- **Destination:** Phase 4 System Probe implementation; closure evidence lands in the System Probe conformance report (commission deliverable D6) and governance/provenance evidence (D7).

## Phase-4 evidence updates (2026-12-12)

### RC-I11-2 — Phase-4 closure evidence recorded (recommendation only; NOT closed)

Evidence package: `tests/unit/test_ws1_phase4_canonical_execution.py` (23 passing tests; full suite 9988 passed / 12 skipped / 0 failed) and `WS1-PHASE4-RECORD.md` (§RC-I11-2 closure assessment, RC2-01..RC2-10 individually assessed).

- **RC2-01..RC2-10: all mandatory criteria satisfied through the canonical `run_chord_source` pathway** — refusal originates from an actual Chord composition (RC2-01), the admitted System Probe distribution under the authorised local-development posture (RC2-02), a valid `greet` capability that executes in the authorised control (RC2-03), explicit governance denial `runtime.policy.tool_disallowed` from `DefaultToolGovernanceEnforcer` via `DefaultToolInvoker` (RC2-04), governance-before-execution ordering observed (RC2-05), independent process-non-start proof via a Popen-boundary observer installed before any Chorais import in the isolated child process (RC2-06), no fallback execution (RC2-07), full attribution (RC2-08), authorised control executes (RC2-09), regression suite green (RC2-10).
- **Executor classification: CLOSURE RECOMMENDED WITH QUALIFICATIONS.** Final closure remains reserved to the Authority.
- **Qualification RC-I11-2-Q1 (bounded):** the policy-level refusal reason is fully attributable in the returned canonical error, but for admission-level refusals (e.g. SP-09D version mismatch) the hub's refusal reason is not carried into the canonical runtime error — the canonical error surfaces `runtime.tool.unsupported_capability` and the admission-level fail-closure is demonstrated at the canonical admission boundary (component-observed), not echoed into the Chord-visible error. No bridge change made (factory drop of empty-provider diagnostics predates Phase 4 and alteration was not required for any mandatory criterion).
- **Mandatory security distinction (recorded verbatim):** SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented. Observed separately: during the refused canonical run the plugin module WAS imported (loading precedes governance — `plugin_imported: true`, zero subprocess starts); during unauthorised-posture runs (SP-09B/E, SP-09D) the plugin was NOT imported at all (`plugin_imported: false`). Post-load admission is NOT represented as equivalent to pre-load verification.
- **I11-15 / I11-23: now exercised through the canonical pathway** (`TestI11GatedCanonicalRefusal`, passing).

### RC-I11-1 — Phase-4 posture evidence (concern remains OPEN, routed to ECOS-J)

- System Probe's admitted identity `probe@0.1.0` is the **sole admitted provider** in the authorised execution path (canonical admission child-check, `test_rc2_admission_state_is_collision_free`) — collision-free as required. No collision observed; no stop triggered. No claim is made that duplicate admitted identities are safely arbitrated. Registry precedence contracts untouched.

### NEW · RC-P4-1 — Admission-refusal reason not echoed to canonical error (OPEN, recorded)

- **Origin:** Phase-4 SP-09D evidence (version-mismatch policy): admission fail-closes (no provider admitted, verified at the canonical admission boundary), the plugin module is never imported, no subprocess starts and the invocation fails loudly — but the Chord-visible error is the generic `runtime.tool.unsupported_capability` rather than a version-mismatch-attributed admission code.
- **Class:** attribution fidelity, not fail-closure integrity (fail-closed behaviour itself is verified).
- **Destination:** ECOS-J Plugin Formalisation or a separately authorised bridge-diagnostic commission. Not corrected under Phase-4 scope (factory returns the inner adapter unchanged when nothing is admitted; carrying diagnostics would alter the pre-bridge byte-identical return contract).

## Phase-4 acceptance disposition update (2026-12-12)

Authority instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE4-ACCEPTANCE-DISPOSITION-01.md`).

### RC-I11-2 — CLOSED WITH QUALIFICATIONS (Authority determination, §5)

- **Disposition D-3:** the Authority CLOSES RC-I11-2 WITH QUALIFICATIONS. The original concern — whether an admitted System Probe capability can be refused by canonical runtime governance before its shell subprocess starts, with independently attributable evidence — is resolved. The Executor's RC2-01..RC2-10 assessment is accepted.
- **Mandatory qualification (§5.4, preserved verbatim):** SP-08 proves refusal before the shell subprocess starts. It does not prove that Python plugin import was prevented. Post-load admission is not equivalent to pre-load security verification.
- **Qualification RC-I11-2-Q1 (§5.5):** admission-level refusal reasons, including version mismatch, are not always carried into the final Chord-visible error. Preserved through RC-P4-1 below.
- No reopening is implied. The closure evidence above (Phase-4 §RC-I11-2) is preserved without alteration.

### RC-I11-1 — remains OPEN (Authority determination, §6)

- Disposition D-4: RC-I11-1 REMAINS OPEN. Preserved: existing collision evidence; ECOS-J Plugin Formalisation as proposed destination; explicit collision refusal as preferred future resolution; the prohibition on claiming safe arbitration of duplicate admitted identities. No collision-handling implementation authorised.

### RC-P4-1 — remains OPEN (Authority determination, §7)

- Disposition D-5: RC-P4-1 REMAINS OPEN, PRESERVED AND ROUTED. The concern affects diagnostic attribution fidelity; the existing fail-closed admission behaviour remains valid; the concern does not block Phase 5; it SHALL remain visible in subsequent realisation and acceptance reports. Correction requires a separately authorised implementation activity. Proposed destination: ECOS-J Plugin Formalisation or a narrowly commissioned bridge-diagnostic correction. No change to the existing bridge's empty-provider behaviour is authorised.
- The RC-I11-2-Q1 qualification is carried here: admission-refusal attribution limitation and its destination remain as recorded.

### Phase-4 defect correction (Authority determination, §8)

- The authored tool_denylist carriage correction is ACCEPTED WITH FREEZE OBLIGATIONS OUTSTANDING (D-6). It remains separately attributable within the consolidated XM8 re-freeze request; recorded in `WS1-FREEZE-DIGEST-LEDGER.md` I-4.

## Phase-5 addition (2026-12-12)

### NEW · RC-P5-1 — X710 contract-wiring golden predates the A-1 version carrier (OPEN, PRESERVED AND ROUTED)

- **Identifier:** RC-P5-1.
- **Evidence:** `tests/golden/governance/test_x710_contract_wiring_golden.py::test_contract_wiring_snapshot_matches_expected` fails at the Phase-5 evidence tree — actual `admission_ingestion.admitted_names=[]`, `shim_codes=[]`; expected `["demo-provider"]` / `["X8701"]`. Root cause verified: the fixture generator `tests/golden/x69_asset_generators.py:460` feeds a synthetic `_FakeEntryPoint("demo-provider", "demo.module:Adapter")` — a name lacking the A-1 `Name@Version` carrier form — into the A-1-modified `_load_entry_point` (`chorais/execution/admission.py:762–770` → `_resolve_entry_point_identity_version` fail-closed). The fail-closure is the authorised I-3 behaviour operating as specified; the golden snapshot predates A-1 and was never re-baselined. Invisible to Phases 1–4 because their "full unit suite" scope was `tests/unit` only; surfaced by the Phase-5 golden run (337 passed / 1 failed).
- **Attribution:** WS-1-attributed via the authorised I-3 contract change; no WS-1 record referenced X710 before this register entry.
- **Impact:** diagnostic/attribution fidelity of the conformance suite only — no production behaviour claim is affected (fail-closed admission is correct and verified); the failing golden currently misreports an authorised contract change as a regression.
- **Destination:** separately authorised I-13-style fixture re-baseline act (per-leaf attribution before overwrite, ST-11 discipline). No silent rewrite performed (Phase-5 commission §8.3; no authority instrument covers the X710 fixture).
- **Acceptance consequence:** does not block SP-15 or Phase-5 completion; SHALL remain visible in WS-1 acceptance materials and any R5 determination; is a bounded outstanding item for WS-1 closure readiness (see `WS1-PHASE5-RECORD.md` D8/D10).

## Phase-5 acceptance disposition update (2026-12-12)

Authority instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-ACCEPTANCE-DISPOSITION-01 (recorded at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-PHASE5-ACCEPTANCE-DISPOSITION-01.md`).

- **D-1 Phase 5 ACCEPTED** (PASS WITH RESIDUAL CONCERNS); **D-2 System Probe R5 END-USER-REALISED WITH QUALIFICATIONS**; **D-3 RC-I11-2 remains CLOSED WITH QUALIFICATIONS** (§4 confirms; the mandatory security distinction remains binding: SP-08 proves refusal before the shell subprocess starts — it does not prove that Python plugin import was prevented).
- **D-4 RC-I11-1 remains OPEN** (§5): destination ECOS-J Plugin Formalisation or a separately authorised collision-handling commission; explicit collision refusal remains the preferred future resolution; no implementation authorised.
- **D-5 RC-P4-1 remains OPEN** (§6): admission-level refusal reasons not always surfaced through the final Chord-visible error; current fail-closed behaviour valid; destination ECOS-J or a narrowly scoped bridge-diagnostic commission; no corrective implementation authorised.
- **D-6 RC-P5-1 is OPEN and routed** (§7): the X710 contract-wiring golden predates the ratified A-1 fail-closed version-carriage behaviour; attributed to authorised WS-1 contract evolution; a separately authorised re-baseline activity is required; no fixture update authorised by that disposition.
- **D-7..D-9 follow-on commissions OPENED:** AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01, AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-REFREEZE-ASSESSMENT-01, AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-ASSESSMENT-01.
- **D-10:** final WS-1 closure remains reserved to the Authority; WS-1 substantively complete, not closed.

### Follow-on commission outcomes recorded (2026-12-13)

- **X710 re-baseline commission EXECUTED** — `WS1-X710-REBASELINE-RECORD-01.md` (all four deliverables). Recommendation: **REBASELINE AUTHORISED** (attribution probe `probe_x710_attribution.py` green; decisive full-render proof: with only the A-1 carrier corrected on the generator's fake entry point, the entire golden render equals the historical expected snapshot with a two-line diff). **No fixture modification was performed** — the commission authorises recommendation only; execution awaits a separate Authority act. RC-P5-1 destination updated accordingly: separately authorised re-baseline act per this record.
- **XM8 re-freeze assessment commission EXECUTED** — `WS1-XM8-REFREEZE-VALIDATION-REPORT-01.md` (per-pin determination A1–A11 + B1–B4, all VALID; lockdown 15-subtest 1:1 completeness proof; determination **READY FOR REFREEZE** with 4 conditions); freeze ledger updated (§3.5 Phase-5 reconciliation — current lockdown measurement is **15** subtest failures, superseding the stale point-in-time "13" figure without altering the historical entry); Authority re-freeze draft `WS1-XM8-REFREEZE-AUTHORITY-DRAFT-01.md` prepared (DRAFT — NOT ISSUED, NOT EXECUTED).
- **Closure assessment commission EXECUTED** — `WS1-CLOSURE-ASSESSMENT-RECORD-01.md` (WS1-A..WS1-E matrix; final R-level recommendation R5 WITH QUALIFICATIONS; executive recommendation **ACCEPT WITH CARRIED CONCERNS**; WS-1 closure NOT executed by the Executor).

## Issued closing acts executed (2026-12-13)

Two Authority acts were issued and recorded in the programme history, then executed by the Executor:

- **AUTHORITY-CHORAIS-MVP-ER-01-WS1-XM8-CONSOLIDATED-REFREEZE-01 — EXECUTED.** The 15 prepared pins (A1–A11 + B1–B4) were re-frozen exactly as requested; `tests/mvp/test_xm8_lockdown.py` fully green post-execution (3 passed, 403 subtests, 0 failed). Per act §6 the WS-1 preservation population is reconciled and the corresponding freeze concerns may be closed (Authority act recorded; individual concern closure reserved). Execution record: `WS1-XM8-REFREEZE-EXECUTION-RECORD-01.md`; freeze ledger §3.6.
- **AUTHORITY-CHORAIS-MVP-ER-01-WS1-X710-REBASELINE-01 — EXECUTED.** The X710 golden fixture population was re-baselined to the ratified A-1 fail-closed version-carriage behaviour (2 files; digests, attribution and validation in `WS1-X710-REBASELINE-EXECUTION-RECORD-01.md`; freeze ledger §3.7). Validation: X710 golden 2 passed; full `tests/golden/` 326 passed; golden ingestion/runtime 6 passed + 48 subtests; lockdown exactly the 2 new Act-attributed subtest failures.
- **RC-P5-1: ELIGIBLE FOR CLOSURE** per Act §5 — the re-baseline is complete and evidence-recorded. The Executor does not self-close; closure remains reserved to the Authority. The two re-baselined files' XM8 manifest pins are now stale-by-authorisation and require a narrow follow-up Authority re-pin act (recorded in freeze ledger §3.7; not self-executed).
- **Standing blockers unchanged:** M-1 maintenance disposition remains OUTSTANDING (WS-1 closure blocker per AC-P5-14); RC-I11-1 and RC-P4-1 remain OPEN (ECOS-J routed); consolidated XM8 re-pin follow-up pending; WS-1 closure remains reserved to the Authority.

## Closing-act closures and M-1 disposition (2026-12-13)

Three further Authority instruments were issued and recorded in the programme history:

- **AUTHORITY-CHORAIS-MVP-ER-01-X710-REPIN-01 — EXECUTED.** The narrow re-pin act (exactly the two X710 rows, digests taken from `WS1-X710-REBASELINE-EXECUTION-RECORD-01.md` §5) completed with all preconditions held and zero deviations. Final lockdown-manifest digest `6e132f69a06802e425c009abf1d2366de8413d448c89576305c82de7b8e7e63e`; `tests/mvp/test_xm8_lockdown.py` fully green (3 passed, 403 subtests, 0 failed). Execution record: `WS1-X710-REPIN-EXECUTION-RECORD-01.md`; freeze ledger §3.8. The WS-1 preservation population is fully reconciled.
- **AUTHORITY-CHORAIS-MVP-ER-01-RC-P5-1-CLOSURE-01 — RC-P5-1 CLOSED** (Authority disposition §3). No successor concern required. Residual obligations preserved: A-1 model, plugin admission, runtime execution, fail-closed semantics unchanged; RC-I11-1 and RC-P4-1 unaffected.
- **AUTHORITY-CHORAIS-MVP-ER-01-M1-DISPOSITION-01 — M-1 REQUIREMENT SATISFIED** (§5). Closure requirement was attribution, disposition and ownership (not universal remediation); satisfied via routing M1-A..M1-E (registry identity → runtime maintenance/registry ownership; persona resolution → runtime/cognition owners; batch+integration → existing maintenance ownership; documentation freshness → documentation maintenance/ECOS-J; environment/tooling → dev environment maintenance). M-1 items remain active but **no longer constitute a WS-1 closure blocker** (supersedes the AC-P5-14 blocker status previously recorded here).
- **Remaining outstanding for WS-1 closure:** RC-I11-1 (OPEN, ECOS-J routed), RC-P4-1 (OPEN, ECOS-J routed), consolidated freeze-concern closures per re-freeze act §6, and the final Authority closure determination. WS-1 closure remains reserved to the Authority.

## WS-1 closure disposition (2026-12-13)

Authority instrument: AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-DISPOSITION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS1-CLOSURE-DISPOSITION-01.md`).

- **WS-1 ACCEPTED AND CLOSED.** WS1-A..WS1-E all SATISFIED; System Probe R5 END-USER-REALISED WITH QUALIFICATIONS; the fundamental WS-1 proposition (faithful Chord-to-Chorais execution boundary with governed, end-user-realised plugin execution) PROVEN.
- **RC-I11-1: CARRIED FORWARD** (§5). Status OPEN; destination ECOS-J Plugin Formalisation; duplicate admitted plugin identity handling remains architecturally unresolved; explicit collision refusal remains the Authority's preferred future resolution; WS-1 neither created nor concealed this concern.
- **RC-P4-1: CARRIED FORWARD** (§5). Status OPEN; destination ECOS-J Plugin Formalisation or a separately authorised bridge-diagnostic activity; admission-level refusal reasons not always surfaced through the final Chord-visible error; fail-closure proven and accepted; WS-1 neither created nor concealed this concern.
- Closed within WS-1 (for the register's completeness): RC-I11-2 CLOSED WITH QUALIFICATIONS (Phase-4 disposition, confirmed §2.3); RC-P5-1 CLOSED (AUTHORITY-CHORAIS-MVP-ER-01-RC-P5-1-CLOSURE-01).
- Workstream integrity determinations accepted (§6): no scope violation, no parallel governance, no competing registry, no standing-pause violation, R-17-6 ownership preserved, no silent record rewriting, fail-closed behaviour maintained.
- Successor work of record (§7, NOT opened by the disposition): WS-3, WS-4, WS-5, WS-6, ECOS-J, plus carried RC-I11-1/RC-P4-1. Successor activities remain gated per the R-17-4 serial-commissioning model.
- This register is preserved as the WS-1 carried-concern record of truth; no concern is absorbed, reopened or silently closed.

## Register governance

- Origins: RC-I11-1 and RC-I11-2 arise from the I-11 loader disposition and were accepted as residual concerns by the Authority.
- Additions: any further residual concern identified during Phases 3–6 is recorded here with origin, destination and gate, and reported to the Authority; nothing is silently absorbed into another work item.
- Closures: only on explicit Authority determination; the Executor does not self-close concerns.
- Related preserved records: DG-I11-1 investigation evidence remains in `WS1-I11-LOADER-DISPOSITION-REPORT.md` I11-D3 §7 (referenced, not altered — the accepted report's evidence is preserved per disposition §13).
