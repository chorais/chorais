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
| 2 | `chorais/runtime/stage_executor.py` | `d9390b09…` | `5404e9ed4a372a70f2dfbfae87fda02bfe09a584d86d2b04831b911bebecda1e` | Disposition §3.2 surface 2 | Level-I persona-row participant dispatch through the accepted WS5-A persona pathway; persona rows ONLY (memory/cluster/custom rows remain loud) | EDITED 2026-12-15 — AUTHORISED, PENDING CONSOLIDATED WS5-B RE-FREEZE |
| 3 | `chorais/runtime/runtime_loop.py` | `0b4dacd9…` | (recorded at edit time) | Disposition §3.2 surface 3 | Level-S flush-locus join-result recording via the EXISTING `_ws3b_record_join_results` contract | OPEN — pending edit |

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
