# INTERIM-XM8-DRIFT-LEDGER-EMR-I-JOURNAL-01

Interim XM8 preservation ledger established under §16 of
`AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01`
(recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-CERTIFIED-SURFACE-AND-STORAGE-DETERMINATION-01.md`).

Date: 2026-12-16. Executor: Zed. Programme: Chorais MVP Execution Realisation.
Tranche: CHORAIS-MVP-ER-01. Work unit: EMR-I, Accepted-Output Journal Write-Side.

## Ledger authority and status semantics

- The narrow EMR-I certified-surface exception is AUTHORISED (determination §5.1/§5.2):
  exactly two behavioural implementation surfaces — additive accepted-output
  journal-write integration in `chorais/runtime/stage_executor.py` (restricted to the
  existing persona acceptance pathway) and the new execution-scoped journal module
  `chorais/runtime/accepted_output_journal.py` (S-1 contract only). Unrelated
  modifications within `stage_executor.py` are NOT authorised.
- Protected unchanged (determination §6): `chorais/runtime/replay_harness.py` and
  `chorais/runtime/replay_contract.py` (EMR-II reserved), `chorais/runtime/runtime_loop.py`,
  `chorais/runtime/runtime_classes.py`, `chorais/natos/execution_identity.py`
  (consumed, not modified), `chorais/runtime/persona_executor.py`, all provider adapters,
  all CIET validation surfaces, the Chord grammar and generated parser, and the XM8 manifest.
- The XM8 manifest (`tests/fixtures/mvp/lockdown_manifest.json`) SHALL NOT be modified
  during EMR-I (determination §16). No manifest membership change and no automatic re-pin
  is authorised. A consolidated re-freeze requires SEPARATE Authority (determination D-13).
- A digest mismatch against the manifest is classified **AUTHORISED, PENDING CONSOLIDATED
  EMR-I RE-FREEZE** only when an exact row exists in this ledger citing the authorising
  provision (§5.2). A mismatch without a row in this ledger is **unexplained drift** and a
  blocking integrity failure (determination §18): the Executor stops and returns to the
  Authority.
- This ledger is an evidence label, not a new canonical XM8 state. The accepted WS-5
  baseline (`d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`,
  membership 398) is the preservation baseline.

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (WS-5 accepted baseline, unchanged): `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`
- Membership: **398 entries** (re-verified this session, 2026-12-16)

## Pre-modification baseline of the permitted pinned surface (§5.2 schedule)

Per `EMJ-OPENING-EVIDENCE-01.md` (EMR-O04): before the EMR-I edit,
`chorais/runtime/stage_executor.py` matched the manifest pin exactly (pre-edit drift = none).

| File | Pinned (manifest) digest | Pre-edit digest | Will drift on edit |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` | MATCH | YES |

## Interim drift rows (ledgered on edit)

| Row | File | Authorising provision | Status | Recorded current digest |
|---|---|---|---|---|
| EMRI-1 | `chorais/runtime/stage_executor.py` | Determination §5.2 (additive accepted-output journal-write integration: import of `accepted_output_journal` symbols at :32; `_emr_journal_accepted_output(...)` calls at :900 and :947 at the two verified acceptance regions; `_emr_journal_accepted_output` helper method at :961) | AUTHORISED, PENDING CONSOLIDATED EMR-I RE-FREEZE | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` (recomputed 2026-12-16 post-edit, FINAL) |

## New module — manifest membership impact assessment (determination §16)

| Row | File | Pin status | Digest | Status |
|---|---|---|---|---|
| EMRI-2 | `chorais/runtime/accepted_output_journal.py` | UNPINNED — NEW module, NOT present in the manifest | `7ec23744359226ca5b63dc183259ca4c936b2289f5f5f1b6d3ba25499d0b221a` | Out-of-manifest new surface — attributed, NO manifest action required |

Membership finding (determination §16 requirement): the XM8 lockdown machinery
(`tests/mvp/test_xm8_lockdown.py`) iterates the manifest's `files` mapping and verifies each
**entry's** digest; it does not assert a directory-population invariant for `chorais/runtime/`.
Adding `chorais/runtime/accepted_output_journal.py` therefore changes neither the manifest
digest (`d04887dd…` recomputed and verified UNCHANGED this session) nor the membership count
(**398**, re-verified this session). No membership expansion was required and none was
requested; the consolidated re-freeze remains a SEPARATE Authority act.

## Protected surfaces (read-only confirmation, 2026-12-16)

| File | Status | Evidence |
|---|---|---|
| `chorais/runtime/replay_harness.py` | PROTECTED, no edit authorised or performed | zero `accepted_output` references verified by grep this session |
| `chorais/runtime/replay_contract.py` | PROTECTED, no edit authorised or performed | zero `accepted_output` references verified by grep this session |
| `chorais/runtime/runtime_loop.py` | PROTECTED, no edit authorised or performed | zero `accepted_output` references verified by grep this session |
| `chorais/runtime/runtime_classes.py` | PROTECTED, no edit authorised or performed | zero `accepted_output` references verified by grep this session |
| `chorais/natos/execution_identity.py` | PROTECTED — consumed via import (`compute_input_hash`), not modified | no working-tree change |
| `chorais/runtime/persona_executor.py` | PROTECTED, no edit authorised or performed | no working-tree change |
| Provider adapters, CIET validation, Chord grammar/parser | PROTECTED, no edit authorised or performed | no working-tree change |
| `tests/fixtures/mvp/lockdown_manifest.json` | PROTECTED — digest recomputed `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`, membership 398 | UNCHANGED, no re-freeze performed |

## Lockdown verification (integration gate, 2026-12-16)

`pytest tests/mvp/test_xm8_lockdown.py`: **3 passed / 1 SUBFAIL / 403 subtests passed**.
The single SUBFAIL is `stage_executor.py` (`3d98ec99…` vs pinned `64f047e6…`) — exactly the
EMRI-1 ledgered drift, with both digest strings matching this ledger. Zero unexplained drift.
This profile is the expected EMR-I interim state; it is resolved only by a separately
authorised consolidated re-freeze.

---

# EMR-I CONSOLIDATED RE-FREEZE EXECUTED (AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01 §5, 2026-12-16)

Authority: `AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01` §5/§6 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-XM8-AND-EMR-II-OPENING-01.md`), superseding the earlier recommendation memo `AUTHORITY-CHORAIS-MVP-ER-01-EMR-I-ACCEPTANCE-AND-XM8-ISSUE-01`.

Single re-pin executed against `tests/fixtures/mvp/lockdown_manifest.json`, exactly per §5.1:

| Entry | Old manifest digest | New manifest digest | Ledger authority |
|---|---|---|---|
| `chorais/runtime/stage_executor.py` | `64f047e62865aea51a45a2893e8ede42516aca97e725776c486ec4f4bcd54655` | `3d98ec99b005a32a01ed160ab18cfff18ea684566bd82c947baa55da97d427cd` | EMRI-1 |

Pre-execution verification (§5.2, all PASS): commission verified formally recorded in programme history; HEAD `6217047b1753cb224bf1e887cace9e41903f4dbe` unchanged; starting manifest digest recomputed `d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641`; membership 398 verified; original manifest pin verified `64f047e6…`; resulting file digest independently recomputed `3d98ec99…` (exact match to the authorised value, not an abbreviation); ledger rows EMRI-1/EMRI-2 verified; no intervening behavioural change (`accepted_output_journal.py` `7ec23744…` and the test suite `0f5fab58…` match the EMRI evidence digests exactly); no additional pinned drift (lockdown profile = the single known EMRI-1 SUBFAIL); recoverable pre-edit copy preserved at `/tmp/lockdown_manifest.pre-EMRI-refreeze-d04887dd.json` (digest verified `d04887dd…`); all thirteen standing pauses respected.

Post-execution controls (all PASS): exactly one digest entry changed (programmatic diff of pre/post manifests: `stage_executor.py` only; key sets identical, no additions/removals); membership remains **398**; resulting manifest JSON validated; resulting manifest digest recomputed **`7c3451c53d6fbb05bf636b3771d91e98583a2e229f374693022241393ec65035`**; XM8 lockdown re-run: **3 passed, 404 subtests passed — ZERO failures** (the EMRI-1 SUBFAIL observed pre-re-freeze is resolved; previously 1 SUBFAIL/3 passed/403 subtests); Chord sanity **163/163, 0 errors**; targeted regression (journal suite + WS5-A battery) **80 passed + 4 subtests**. Execution evidence recorded in `EMRI-XM8-CONSOLIDATED-REFREEZE-EXECUTION-RECORD-01.md`.

Ledger reconciliation: **EMRI-1 is re-pinned and RECONCILED into the frozen baseline** (its interim drift is discharged by this re-freeze). **EMRI-2 attribution is PRESERVED unchanged** (`accepted_output_journal.py` remains UNPINNED and out-of-manifest by verified contract — no manifest action required, no membership change). No other entry was touched. With this re-freeze the interim ledger's drift population is fully reconciled; this ledger is retained as the historical attribution record.
