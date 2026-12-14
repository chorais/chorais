# INTERIM-XM8-DRIFT-LEDGER-WS3-TRANSITION-01

Interim XM8 preservation ledger established under §6 of
AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01 (recorded verbatim at
`.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-TRANSITION-AND-XM8-DEFERRAL-01.md`).

Date: 2026-12-14. Executor: Zed. Programme: Chorais MVP Execution Realisation. Tranche: CHORAIS-MVP-ER-01.

## Ledger authority and status semantics

- The consolidated XM8 re-freeze is **DEFERRED UNTIL WS-3 COMPLETION** (disposition §5.1). The six-entry
  preservation act (AUTHORITY-CHORAIS-MVP-ER-01-AGGREGATE-XM8-SIX-ENTRY-PRESERVATION-01) **REMAINS SUSPENDED**.
- Deferral is **not a waiver** (disposition §5.3): lockdown tests remain active, the manifest remains unmodified,
  and every digest mismatch below is classified **AUTHORISED, PENDING CONSOLIDATED RE-FREEZE** only because an
  existing Authority instrument explicitly permits the underlying modification (§6.1).
- A mismatch without a row in this ledger is **unexplained drift** and a blocking integrity failure (§6.2):
  the Executor stops and returns to the Authority.
- This ledger is an evidence label, not a new canonical XM8 state.

## Frozen manifest reference

- Manifest: `tests/fixtures/mvp/lockdown_manifest.json`
- Manifest digest (pre-edit, unchanged): `c29c6aebd0158d61f069e45f0f0faae811dee7a0e6a959158dad7ab7587894ad`
- Membership: **397 entries** (unchanged; verified this session)
- The manifest SHALL NOT be modified during WS-3. The new file
  `tests/golden/errors/scena_validation_error.chord` is **NOT a manifest member** and will require
  membership **397 → 398** at the consolidated post-WS-3 re-freeze.

## Interim drift population (9 rows)

Every row: Status = **AUTHORISED, PENDING CONSOLIDATED RE-FREEZE**.
Current digests independently recomputed via `shasum -a 256` on 2026-12-14 and cross-checked against the
XM8 lockdown run of this session (direction verified: `actual != manifest`).

### Row 1 — `chorais/runtime/runtime_loop.py`

| Field | Value |
|---|---|
| File | `chorais/runtime/runtime_loop.py` |
| Frozen baseline | `c8af6cd127bcf978b30fcf3447c55e771177753d5bc06144f903bb3c4e0e49b9` |
| Current digest | `0b4dacd9c5dfb838912c0a93983b388ef34ebaf863510b0147970870ada10ea7` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) + C-7a corrective commission; C-7a D9 digest supersedes the earlier aggregate-strategy digest (C-7a closure disposition §7) |
| Change | Empty-scope aggregate refusal (`runtime.join.aggregate_without_participants`) and NAMED-aggregate REJECTED-LOUD correction |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D1–D16; C-7a D1–D11 (15/15 C7A tests, 123 targeted, 10,262 unit); six-entry act §2 population A1 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 2 — `chord/ir/builder.py`

| Field | Value |
|---|---|
| File | `chord/ir/builder.py` |
| Frozen baseline | `0a0dc79b8de3557fab12e4e0f58739afbe1530d303237de3183577796b3e7c25` |
| Current digest | `2bf83b4210f45335731dac98451161b9e82422cf28269f35b67d9077dc146c2e` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) |
| Change | Aggregate-strategy IR carriage (`StageIR.parallel_strategy`) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D3–D6, D9, D14/D15; six-entry act §2 population A2 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 3 — `chord/parser/ast.py`

| Field | Value |
|---|---|
| File | `chord/parser/ast.py` |
| Frozen baseline | `d466f393ad5f10e91aa3a5a5f7d4797ee78f2dfe0e53986aecb0254957ada768` |
| Current digest | `5dab9f084915dd1e1945544a814a3e9ac4bda44ab759ee12369d522dd526a5e8` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) |
| Change | 13-line additive AST diff (aggregate qualifier strategy carriage) via canonical rebuild |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D5 (parser regeneration and AST preservation report); six-entry act §2 population A3 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 4 — `chord/parser/generated/ChordParser.py`

| Field | Value |
|---|---|
| File | `chord/parser/generated/ChordParser.py` |
| Frozen baseline | `6345a1020332dcc887a128b3a462f7a411e5758895c366ab192979af8529e825` |
| Current digest | `9d5ba6c27bd777b5cd37cfdfe6f242fe4ec99a980692b831952bdc77d35a2c29` |
| Origin | Aggregate-strategy realisation commission (RC-FCP-1A) |
| Change | Generated parser from canonical `scripts/rebuild_chord_parser.sh` (`scenaAggregateQualifier` extension only) |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Aggregate-strategy D3–D5; six-entry act §2 population A4 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 5 — `tests/fixtures/mvp/golden_artifact_fingerprints.json`

| Field | Value |
|---|---|
| File | `tests/fixtures/mvp/golden_artifact_fingerprints.json` |
| Frozen baseline | `b87107dc707aa2b0e8fe41984bbeed68de10c391692cf153294c47d87484a417` |
| Current digest | `9f26bc989de675b174dc9923eb875bac1746627ec87f20caf4092a130f078e1f` |
| Origin | Earlier authorised fingerprint-producing changes (ECOS-F-8; WS-4 fingerprint re-pin) plus the three-value re-pin authorised by this disposition §4 (D5: RE-PIN JUSTIFIED) |
| Change | Exactly three stale fingerprint values corrected (admission_conformance_report, admission_replay_log, runtime_result); surgical 3-line edit, JSON schema preserved, original fingerprint evidence and attribution preserved |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Blocker-evidence commission D4/D5; recomputed values from `_project_artifacts()` matched D4 observation records exactly; this session's targeted golden-fingerprint tests pass |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 6 — `tests/golden/errors/ir_error.chord`

| Field | Value |
|---|---|
| File | `tests/golden/errors/ir_error.chord` |
| Frozen baseline | `15f1e03b6f347a0bfbbd259a7bbca3bca9a9e467ce6a4aab96cde117e6b3605e` |
| Current digest | `89c15117bd5e87b419fafe9333321a6d279c4dde09d2fa60a2d6fb27780cacba` |
| Origin | Fixture-corpus corrective commission (D-REQ-1 population B1) |
| Change | Authorised golden-fixture re-authoring |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Fixture-limitations commission records; six-entry act §2 population B1 |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 7 — `tests/golden/errors/ir_error.json`

| Field | Value |
|---|---|
| File | `tests/golden/errors/ir_error.json` |
| Frozen baseline | `62ba34b33ebeaf5e667ea26abf95b23331fef491c6cc0bfb559bc65b2b4c4314` |
| Current digest | `d87032f0e0d00c697cdb6ef720370601306e31fd8b7b6e1e46d2ddc7b776fd42` |
| Origin | This disposition §3 C1 (Option C additive split) |
| Change | IR-error companion re-baseline: regenerated from the live exception (`ChordIRError`, "Duplicate scena stage name: transition"), `json.dumps(indent=2, sort_keys=True)` + trailing newline |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Blocker-evidence commission D1–D3 (Option C); this session's targeted golden tests pass |
| Destination | Consolidated post-WS-3 re-freeze |

### Row 8 — `tests/golden/errors/validation_error.chord`

| Field | Value |
|---|---|
| File | `tests/golden/errors/validation_error.chord` |
| Frozen baseline | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` |
| Current digest | `583ab00952dbcdc38b0c89ce91134efb1adaec916619192b4d2a94a0862d9333` |
| Origin | Fixture-corpus corrective commission (D-REQ-1 population B2) |
| Change | Authorised golden-fixture re-authoring |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Fixture-limitations commission records; six-entry act §2 population B2 |
| Destination | Consolidated post-WS-3 re-freeze |

Note: the frozen baseline (`ac96e0bf…`) is byte-identical to the new C3 fixture
`tests/golden/errors/scena_validation_error.chord`, confirming the manifest still pins the
original reserved-name fixture bytes under the `validation_error.chord` path while the
re-authored file drifts.

### Row 9 — `tests/golden/errors/validation_error.json`

| Field | Value |
|---|---|
| File | `tests/golden/errors/validation_error.json` |
| Frozen baseline | `7b38ca108c0e1632957f62d32d509f47a077e8aa0ff8b565a339ef0f3f342735` |
| Current digest | `1fb006164381ff98ae7da26799f8571296e6c710d9d128ce846bec6c9c6e9386` |
| Origin | This disposition §3 C2 (Option C additive split) |
| Change | Validation-error companion re-baseline: regenerated from the live exception (`ChordIRError`, missing-assembly reference), `json.dumps(indent=2, sort_keys=True)` + trailing newline |
| Status | AUTHORISED, PENDING CONSOLIDATED RE-FREEZE |
| Evidence | Blocker-evidence commission D1–D3 (Option C); this session's targeted golden tests pass |
| Destination | Consolidated post-WS-3 re-freeze |

## Changed but unpinned surfaces (no lockdown impact, recorded for traceability)

| File | Current digest | Origin | Change |
|---|---|---|---|
| `tests/golden/errors/scena_validation_error.chord` | `ac96e0bf3b6151a093c3c9ed5deb4616a5fdf68692c5439935f15d61a6591127` | This disposition §3 C3 | New fixture, byte-identical to the historically verified reserved-name fixture (`git show 187dcde0:tests/golden/errors/validation_error.chord`); unmarked → sanity-positive. NOT in manifest — membership 397→398 required at consolidation |
| `tests/mvp/test_xm7_full_system_validation.py` | `01f0c909528486869117cdbf7d886b999dc15ec7d4048fd877e35bd94decee91` | This disposition §3 C4 | Dark-pipeline cases repointed: `("scena_validation_error.chord", ChordScenaValidationError)` + `("validation_error.chord", ChordIRError)` |
| `tests/test_golden_errors.py` | `5c07dc27aa26f4647639a6df9000ea71a9c5d260d67b2768a1de30487c98611d` | Golden-test alignment (D3-analysis correction) | `test_validation_error_matches_golden` `assertRaises` corrected `ChordScenaValidationError` → `ChordIRError`. **D3's C5 claim that the companion JSON drove this assertion was WRONG** — the assertion is code-level; the edit was necessary and is disclosed in the transition-readiness report |

## Validation posture at ledger establishment (2026-12-14)

- XM8 lockdown (`pytest tests/mvp/test_xm8_lockdown.py -q`): **9 failed, 3 passed, 394 subtests passed** —
  all 9 failing subtests reconcile one-to-one with Rows 1–9 above (exact path-and-digest reconciliation,
  not count-based). Zero unexplained failures.
- Chord sanity: `scripts/chord-sanity-all` all green; canonical invocation **106/106** (105 prior + new
  unmarked C3 fixture), repeat-stable across both invocations.
- Full unit regression (`pytest tests/unit -q`): **10,262 passed, 12 skipped, 0 failed** (accepted baseline).
- Targeted: golden + dark-pipeline + fingerprint tests **8 passed**; C-7a / aggregate-strategy / WS-4
  conformance family **123 passed**.

## §6.3 gate checklist (to be executed at each WS-3 implementation gate)

1. Run the XM8 lockdown suite (`pytest tests/mvp/test_xm8_lockdown.py -q`).
2. Recompute affected digests (`shasum -a 256` per row).
3. Compare every failure against this ledger (exact path + digest, never subtest counts).
4. Confirm no unexplained failures; any mismatch without a ledger row stops the work and returns to the Authority.
5. Record the current drift population in the WS-3 session evidence.
6. Preserve the original manifest unchanged (digest must remain `c29c6aeb…`).

## Destination

Consolidated post-WS-3 re-freeze (disposition §9): one preservation package including aggregate-strategy
modifications, C-7a correction, D-REQ-1 fixture changes, C1–C2 companion corrections, C3 membership
addition, the three authorised fingerprint values, WS-3 modifications to protected surfaces, and any
additional independently authorised changes — every population retaining its original attribution —
returned for a separate Authority re-freeze act. No automatic re-freeze authority.
