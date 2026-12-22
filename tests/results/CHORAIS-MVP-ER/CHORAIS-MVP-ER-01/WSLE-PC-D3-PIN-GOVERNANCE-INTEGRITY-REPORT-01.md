# WSLE-PC-D3 — Parser / M7 / XM8 / FCQR / Pause Integrity Report (P-02 / PC-D3)

**Verification HEAD:** `ebbde6d9` · All checks executed live 2026-12-22, read-only.

## 1. XM8 / X.M.8 — VERIFIED INTACT (exact standing pin)

| Check | Required | Verified |
|---|---|---|
| Manifest SHA-256 | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` — **MATCH** (`tests/fixtures/mvp/lockdown_manifest.json`) |
| Version / status | X.M.8 / locked | X.M.8 / locked — **MATCH** |
| Membership | 405 | **405** — **MATCH** |
| Manifest mutation | none | none (byte-identical to accepted pin) |
| Drift ledger | zero unexplained | standing attributed ledger incl. DS18 stale-constant qualification (§4); zero new unexplained drift |
| Re-freeze / re-pin | forbidden | NOT performed |

## 2. Parser / generated-source pins — VERIFIED (exact match)

| Surface | Standing pin | Live SHA-256 prefix | Result |
|---|---|---|---|
| `chord/parser/generated/ChordParser.py` | `8602cb31` | `8602cb31` | MATCH |
| `chord/parser/generated/ChordLexer.py` | `ab94d675` | `ab94d675` | MATCH |
| `chord/parser/generated/ChordVisitor.py` | `f1bf628f` | `f1bf628f` | MATCH |

Grammar reconciliation: `python3 scripts/reconcile_grammar.py --check` → **RESULT: PASS — all guards green** (incl. G7 heredoc-parity). No regeneration performed.

Reserved-word pin: live file SHA-256 = `7b54775cde5f7543…`, `pin["words"] == 118` per `test_g3_reserved_words_pin_digest` — **standing pin intact** (evolution attributed, PC-D2 §2).

## 3. M7 pins — VALUES UNCHANGED; two carried attributed failures reproduce

Live re-run of `tests/unit/test_ws6c_m7_fix_native_format_correction.py`: **2 failed / 21 passed** — identical to the LE-M5 sweep attribution:

1. `test_exempt_surfaces_byte_identical_to_post_m7_baseline` — pin expects `f07bb2e6aa91…`, live exempt surface is `12490bbe2b26…` → the standing **"M7 exempt-surface digest pin"** attributed qualification.
2. `test_persona_executor_amendment_recorded` — the standing **"persona M7 pin"** attributed qualification.

These are the accepted carried qualifications from the LE-M5 acceptance (A3): carried visibly as failures, **not waived, not repaired, not re-pinned**. Zero pin mutation by this commission.

## 4. DS18 — XM8 stale manifest constant — reproduces, attributed

`tests/unit/test_ws6d_d5_multiround_deliberation.py:94` asserts `_XM8_MANIFEST_SHA256 = "88747390…"` and 399 members (WS6-D-era constants) against the actual accepted manifest `43060214…`/405. The **actual manifest matches the authoritative standing pin exactly** (§1); the test constant is the recorded stale-value qualification. Carried, not repaired.

## 5. FCQR posture — AS STANDING, zero mutation

- **R-31** (`RC-WSLE-BRANCH-GOTO-01`, Stream G row 19): LINKED as related sub-concern — NOT merged, closed, narrowed or re-routed. OPEN.
- **R-32** (`RC-CHORD-BLOCK-PRIMITIVE-ADMISSIBILITY-AND-SCOPE-CONSISTENCY`, Stream G row 20): registered; assessment complete, **Authority acceptance pending**. OPEN/DEFERRED posture unchanged.
- All other FCQR statuses as governed. No mutation performed.

## 6. Standing pauses — AS STANDING

All thirteen standing pauses including **Pause #12** (no checkpoint/restart or durable-journal work) remain binding; posture recorded in `.fugue/state/CHORAIS-MVP-ER/active-tranche.md` and verified unchanged; zero mutation by this commission. No durable-journal or checkpoint/restart promotion performed or implied.

**PC-D3 disposition: GREEN.**
