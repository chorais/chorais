# INTERIM-XM8-DRIFT-LEDGER-WS5B-PARALLEL-PERSONA-01

Interim XM8 preservation ledger established under §12 of
AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CERTIFIED-SURFACE-AND-IMPLEMENTATION-DIRECTION-01.md`).

Date: 2026-12-15. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Phase: WS5-B Parallel Persona Participation.

## Ledger authority and status semantics

- The narrow parallel-persona certified-surface exception is AUTHORISED (disposition §3.1, D-2).
  Bounded implementation surfaces: `chord/ir/effective_builder.py` (Level-I persona-row carriage),
  `chorais/runtime/stage_executor.py` (Level-I persona-row dispatch through the accepted WS5-A
  persona pathway), `chorais/runtime/runtime_loop.py` (Level-S flush-locus join-result recording
  through the existing WS3-B contract). The permission is purpose-limited (§3.2 conditions);
  unrelated modifications within the listed files are NOT authorised.
- `chorais/scena/ast.py` and `chord/ir/builder.py` are VERIFICATION-ONLY (§3.3). A behavioural
  correction in either requires a stop-and-return Authority decision input.
- Protected unchanged (§3.4): `chorais/runtime/parallel_coordinator.py`, `chord/bootstrap/run_chord.py`,
  `chorais/runtime/persona_executor.py`, `chorais/runtime/context_builder.py`, the Chord grammar and
  generated parser, frozen provider and tool contracts.
- The XM8 manifest (`tests/fixtures/mvp/lockdown_manifest.json`) SHALL NOT be modified during
  WS5-B (disposition §12, D-10). No manifest membership change and no automatic re-pin is authorised.
- A digest mismatch against the manifest is classified **AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE**
  only when an exact row exists in this ledger citing the authorising provision (§3.2).
- A mismatch without a row in this ledger is **unexplained drift** and a blocking integrity failure
  (§16): the Executor stops and returns to the Authority.
- This ledger is an evidence label, not a new canonical XM8 state. The accepted WS5-A re-freeze
  (`761abb80…`, membership 398) is the preservation baseline.
- Precedent: `INTERIM-XM8-DRIFT-LEDGER-WS5A-PERSONA-DISPATCH-01.md` (same format and status semantics;
  that ledger's interim drift population is fully discharged).

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (WS5-A accepted baseline, unchanged): `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab`
- Membership: **398 entries** (verified this session, 2026-12-15)
- Zero-drift lockdown verified pre-implementation (2026-12-15): lockdown 3 passed / 404 subtests / 0 failed.

## Pre-modification baseline of permitted pinned surfaces (§3.2 schedule)

Digests independently recomputed via `shasum -a 256` on 2026-12-15 and cross-checked against the
manifest: all three pinned permitted surfaces currently MATCH the manifest (pre-edit drift = none).

| File | Pinned (manifest) digest | Current digest | Will drift on edit |
|---|---|---|---|
| `chord/ir/effective_builder.py` | `81ea7c10a27daf804c620b8eeec12969c263c861c2ed979d1c823286fd8c1700` | MATCH | YES |
| `chorais/runtime/stage_executor.py` | `d9390b09b800cff43a8c59a77a20edeb47659011e10eba454cc7228417da73eb` | MATCH | YES |
| `chorais/runtime/runtime_loop.py` | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` | MATCH | YES |

## Verification-only and protected surfaces (read-only confirmation, 2026-12-15)

| File | Pinned (manifest) digest | Current digest | Status |
|---|---|---|---|
| `chorais/scena/ast.py` | `3363393ab7cf421f7e437513acaabb4132d0dfd94bf093348d99b3e4a46f104b` | MATCH | VERIFICATION-ONLY, no edit authorised |
| `chord/ir/builder.py` | `ec025cb090c2f321860916997fa0a7f310c9b85dd607de1c3c2ef8bb4cbf4927` | MATCH | VERIFICATION-ONLY, no edit authorised |
| `chord/bootstrap/run_chord.py` | `1280925bce7d5a9b1a60fb3b716cd5d67474cf239f3cdf638f74b404a7446555` | MATCH | PROTECTED, no edit authorised |
| `chorais/runtime/persona_executor.py` | `f0588c9193326b9155fc6c532bd86e4524574c215e3109fc61609bb666562b66` | MATCH | PROTECTED, no edit authorised |
| `chorais/runtime/context_builder.py` | `ca1725124b239ae77cf7134affc2356e5b41badcef46b79b7b1c0f684549f068` | MATCH | PROTECTED, no edit authorised |
| `chorais/runtime/parallel_coordinator.py` | NOT PINNED | `59cb23b7ad3465ef74910b4a477862881f558b5f45355a8667a81991c2ea650f` | PROTECTED, no edit authorised |

## Interim drift rows

| Row | File | Original (pinned) digest | Resulting digest (after edit) | Authorising provision | Purpose | Status |
|---|---|---|---|---|---|---|
| 1 | `chord/ir/effective_builder.py` | `81ea7c10…` | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` | Disposition §3.2 surface 1 | Level-I persona-row carriage (PA-21 exclusion removal; loudness retained for unsupported kinds and zero/multi matches) | EDITED 2026-12-15 — AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE |
| 2 | `chorais/runtime/stage_executor.py` | `d9390b09…` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` (supersedes `5404e9ed…`, Addendum 3) | Disposition §3.2 surface 2 | Level-I persona-row participant dispatch through the accepted WS5-A persona pathway; persona rows ONLY (memory/cluster/custom rows remain loud). Addendum 3: PP-16 Outcome B field-level projection in `_ws3b_resolve_join_reference` | EDITED 2026-12-15 — AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE |
| 3 | `chorais/runtime/runtime_loop.py` | `0b4dacd9…` | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` (supersedes `c124c343…`, Addendum 3; earlier `6cc836c4…`, Addendum 2) | Disposition §3.2 surface 3 | Level-S flush-locus join-result recording via the EXISTING `_ws3b_record_join_results` contract (delegation-aware recorder resolution; Addendum 2). Addendum 3: Level-S refusal classification (disposition §4.2/§4.3) | EDITED 2026-12-15 — AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE |

Rows are closed (EXECUTED / RE-PINNED) only when the resulting digest is recorded here and the
consolidated WS5-B re-freeze is executed under separate Authority. Until then each edited surface is
**AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE**.

## Addendum 1 (2026-12-15): resulting-digest correction and post-edit verification

**Digest correction (row 2).** The row-2 resulting digest was recorded prematurely during the edit
session. A docstring-only correction within `_execute_persona_stage` (stale PA-21 sentence replaced
with the WS5-B reuse statement; same permitted surface 2, same authorising provision) was applied
after the initial recording. The corrected resulting digest is
`5404e9ed4a372a70f2dfbfae87fda02bfe09a584d86d2b04831b911bebecda1e`, independently recomputed via
`shasum -a 256` on 2026-12-15 and now recorded in row 2. The earlier `aaa04bd8…` value was never a
manifest or ledger-final state and is superseded by this addendum. Row 2's status is unchanged.

**Post-edit verification (2026-12-15).**

| Check | Command / population | Result |
|---|---|---|
| XM8 lockdown | `python3 -m pytest tests/mvp/test_xm8_lockdown.py -q` | 2 failed (subtest-level), 3 passed, 402 subtests passed. The ONLY subtest failures are `chord/ir/effective_builder.py` (pinned `81ea7c10…` vs current `67c8a4d7…`) and `chorais/runtime/stage_executor.py` (pinned `d9390b09…` vs current `5404e9ed…`) — exactly ledger rows 1 and 2. Zero unexplained drift. |
| Chord sanity | `python3 chord/tools/chord_sanity.py tests --summary` | 149 scanned, 149 passed, 0 failed. |
| Targeted dispatch battery | `python3 -m pytest tests/unit/test_ws5a_persona_dispatch.py -q` | 34 passed, 4 subtests passed, 0 failed. |
| Tier 1 broad battery | `python3 -m pytest tests/unit -q -k "parallel or ws3b or ws3_join or join_result or coordinator or persona"` | 1000 passed, 9607 deselected, 8 subtests passed, 0 failed. |

Row-3 surface (`chorais/runtime/runtime_loop.py`) remains at its pinned digest `0b4dacd9…`; no edit
has yet occurred. All protected and verification-only surfaces remain at their pinned digests
(re-verified 2026-12-15 alongside the row-2 recomputation).

## Addendum 2 (2026-12-15): row-3 edit, seam-mismatch correction and superseding digest

**Row-3 edit performed.** The Level-S flush-locus join-result recording was implemented in
`chorais/runtime/runtime_loop.py` inside `_flush_deferred_participants` (after the coordinator
join, parent state, before the flush return), recording the eligible population through the
EXISTING `DefaultStageExecutor._ws3b_record_join_results` contract with participant keys
`stage:<deferred sid>` and author-facing pids derived via the RC-WS3A-1 plan-prefix convention
(`stage_<AuthoredName>` → authored name). No second store, resolver or eligibility algorithm;
eligibility derives exclusively from the coordinator's join evidence.

**Seam mismatch discovered and corrected (design reversal, evidence-driven).** The initial
implementation called the recorder through a typed cast to `DefaultStageExecutor`, on the
assumption that the loop's `stage_executor` seam holds the concrete executor. Canonical and
harness evidence falsified this: the canonical bootstrap wires
`_GovernedBootstrapStageExecutor(governor_runtime=…, stage_executor=default_stage_executor)`
(run_chord.py, PROTECTED, wiring untouchable) and accepted WS-4 test harnesses place minimal
execution doubles at the seam — producing 15 accepted-test failures
(`AttributeError: '_GovernedBootstrapStageExecutor' object has no attribute
'_ws3b_record_join_results'` and stub equivalents). The cast call was replaced with a
DELEGATION-AWARE recorder resolution: `getattr(self.stage_executor, "_ws3b_record_join_results",
None)`, falling back once — only through the documented public `stage_executor` delegation
attribute — to the concrete executor; skip when unreachable. This mirrors the accepted Level-B
semantics (non-Default seam executors never record at Level-B either); absence is NOT a silent
governance no-op because a downstream `joins.` reference against a missing record fails loudly
(`binding.reference.unknown_join`, existing C-8a posture), and canonical WS5-B execution
evidence (PP-16, E2E-B1..B6) supplies the SF-2 consumer-level demonstration that recording
actually occurs. The full resolution rationale, evidence and safety argument are recorded in
the tranche session log and will be returned as an explicit Authority decision input in B-D4 /
B-AD1. Rejected alternatives (unbound-method call; loud raise; duplicated recorder body) and
their grounds are recorded in the session-log entry — not re-adopted without new evidence.

**Superseding digest (row 3).** Addendum-1-era row-3 state: none existed (row 3 was unedited at
Addendum 1). Two post-edit states existed transiently this session: the cast-call state
(`6cc836c4cebab77553b7bf010cfb91bd455f7d61fe2d7f68545551ec1091a9be`) and, after the
delegation-aware correction, the CURRENT resulting digest
`c124c343aaddabd9cbe5d0d62f5383d5e48e770f631ee380c68adce7128365bf`, independently recomputed
via `shasum -a 256` on 2026-12-15 and now recorded in row 3. The `6cc836c4…` value is superseded
by this addendum and was never a manifest or ledger-final state. Row-3 status is unchanged:
EDITED 2026-12-15 — AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE.

**Post-correction verification (2026-12-15).** See the WS5-B P2 session-log entry for the full
battery; summary: diagnostics on `runtime_loop.py` show exactly the 8 pre-existing baseline
items (zero new); XM8 lockdown expected to show exactly 3 attributed subtest failures (ledger
rows 1–3) with zero unexplained drift; targeted WS-4/WS3-B/WS5-B populations re-run after the
redesign per §13.2.

## Addendum 3 (2026-12-15): Phase P3 corrections — PP-16 Outcome B projection and Level-S refusal classification

**Row-2 superseding edit (PP-16 Outcome B, P3 disposition §7).**
`chorais/runtime/stage_executor.py`, `_ws3b_resolve_join_reference` participants category: when the
direct `_lookup_path(participant_value, path)` misses AND the path is non-empty AND
`participant_value` is a single-entry `Mapping` whose sole value is itself a `Mapping`, the resolver
retries `self._lookup_path(sole_value, path)` — projecting through the single-entry wrapper's sole
payload. This is the SAME existing WS3-B resolver (no second namespace, no new syntax, no
grammar/parser change); multi-entry wrappers and empty paths stay loud. Comment cites disposition
§7 Outcome B. Authorising provision unchanged: disposition §3.2 surface 2.

**Row-3 superseding edit (Level-S refusal classification, P3 disposition §4.2/§4.3).**
`chorais/runtime/runtime_loop.py`, `_flush_deferred_participants` work-callable status mapping: the
REFUSED trigger is extended with `or (isinstance(error.get("metadata"), Mapping) and
bool(error["metadata"].get("admission_code")))` so a persona admission refusal surfacing as
`runtime.stage.persona_execution_failed` carrying `metadata.admission_code` (X9.E002) maps to
`STATUS_REFUSED` instead of `STATUS_FAILED`. Uses the EXISTING accepted classification
(`STATUS_REFUSED` ∈ coordinator `FAILURE_STATUSES`, so refused participants are excluded from every
strategy's selected population); coordinator selection, error taxonomy and refusal evidence are
unchanged. Comment cites disposition §4.2/§4.3. Authorising provision unchanged: disposition §3.2
surface 3.

**Superseding digests (rows 2–3), independently recomputed via `shasum -a 256` on 2026-12-15:**

| Row | File | Superseded digest | Current resulting digest |
|---|---|---|---|
| 2 | `chorais/runtime/stage_executor.py` | `5404e9ed4a372a70f2dfbfae87fda02bfe09a584d86d2b04831b911bebecda1e` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` |
| 3 | `chorais/runtime/runtime_loop.py` | `c124c343aaddabd9cbe5d0d62f5383d5e48e770f631ee380c68adce7128365bf` | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` |

Row 1 (`chord/ir/effective_builder.py`) is UNCHANGED at `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0`
(no P3 edit on surface 1). The superseded `5404e9ed…` and `c124c343…` values were interim ledger
states, never manifest states. Row statuses unchanged: EDITED 2026-12-15 — AUTHORISED, PENDING
CONSOLIDATED WS5-B RE-FREEZE. Protected surfaces re-verified: `chord/bootstrap/run_chord.py`
`1280925b…` and `chorais/runtime/persona_executor.py` `f0588c91…` remain at their accepted pins.

**Post-P3-correction verification (2026-12-15).**

| Check | Command / population | Result |
|---|---|---|
| P3 acceptance population | `python3 -m pytest tests/unit/test_ws4_runtime_loop_parallel.py::TestWS5BLevelSParticipantConformance -q` | 14 passed, 0 failed (PP-01..04, PP-10..15, PP-19, PP16-F02/F05). |
| P2 regression | `TestWS5BLevelSPersonaJoinStrategies` (same file run) | All pass (PP-05..09, PP-16 whole-participant + negatives). |
| File + compatibility batteries | `test_ws4_runtime_loop_parallel.py` + `test_ws3b_join_result_binding.py` + `test_ws5a_persona_dispatch.py` | 99 passed, 4 subtests passed, 0 failed. |
| Governance/refusal battery | `python3 -m pytest tests/unit -q -k "governance or admission or refusal"` | 1006 passed, 15 subtests passed, 0 failed. |
| Tier 1 broad battery | `python3 -m pytest tests/unit -q -k "parallel or ws3b or ws3_join or join_result or coordinator or persona"` | 1022 passed, 8 subtests passed, 0 failed. |
| XM8 lockdown | `python3 -m pytest tests/mvp/test_xm8_lockdown.py -q` | 3 failed (subtest-level), 3 passed, 401 subtests passed. The ONLY subtest failures are ledger rows 1–3 with the digests recorded above (`67c8a4d7…`, `64f047e6…`, `f6aabb15…`) — zero unexplained drift. |
| Chord sanity | `python3 chord/tools/chord_sanity.py tests --summary` | 149 scanned, 149 passed, 0 failed. |

## Addendum 4 (2026-12-16): rows 1–3 RE-PINNED — consolidated WS5-B re-freeze EXECUTED

The consolidated WS5-B re-freeze was executed under AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CONSOLIDATED-REFREEZE-01
(recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CONSOLIDATED-REFREEZE-01.md`),
following the Authority's WS5-B Closure Review acceptance (recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS5B-CLOSURE-ACCEPTANCE-AND-CONCERN-DISPOSITION-01.md`).
Execution evidence: `.fugue/state/CHORAIS-MVP-ER/WS5B-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md`.

| Row | File | Status transition | Recorded resulting digest |
|---|---|---|---|
| 1 | `chord/ir/effective_builder.py` | RE-PINNED 2026-12-16 — EXECUTED under the act | `67c8a4d7da09e4211d3c55a0e2684d2bbbc070ed165e492f13b525ccb80ec1f0` (unchanged) |
| 2 | `chorais/runtime/stage_executor.py` | RE-PINNED 2026-12-16 — EXECUTED under the act | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` (unchanged) |
| 3 | `chorais/runtime/runtime_loop.py` | RE-PINNED 2026-12-16 — EXECUTED under the act | `f6aabb158a31a77d70dcaa85f81b6e2059d2b524d11594027b8a4f4e4bfc4ccc` (unchanged) |

Manifest transition: `761abb8090bcfed734571e0f330ea66ea13defb49c42d8e336e8fad973720eab` →
`73988a1d900d65d918e2f1342a68ba97e49d11c8d01a5a69624966b29c3e5255` (three `files` replacements only;
membership 398 unchanged; `rebaseline` history, `locked_surfaces`, `status`, `version` untouched — the
historical `consolidated_ws3_refreeze` `to` value `0b4dacd9…` is preserved as immutable history).
Pre-edit manifest copy: `.fugue/state/CHORAIS-MVP-ER/WS5B-XM8-REFREEZE-PRE-EDIT-MANIFEST-COPY-01.json`.

Post-execution verification (2026-12-16):

| Check | Result |
|---|---|
| XM8 lockdown | 3 passed, 404 subtests passed, 0 failed — fully green, zero drift of any kind |
| Chord sanity | 155 scanned, 155 passed, 0 failed, 0 errors |
| Structural diff vs pre-edit copy | Exactly three `files` values changed; all other sections deep-identical |
| Regression baseline | Preserved by correspondence — the accepted closure-review full unit regression (10,630 passed / 12 skipped / 0 failed / 351 subtests) remains the validated baseline (no code change at or after the re-freeze) |

The interim drift population of this ledger is **fully discharged**: zero unexplained drift, zero
outstanding discrepancies. Historical rows 1–3 and Addenda 1–3 are preserved unmodified (supersession
chains cited, never rewritten). This ledger remains an evidence record only; the authoritative
preservation state is the re-frozen manifest `73988a1d…`.
