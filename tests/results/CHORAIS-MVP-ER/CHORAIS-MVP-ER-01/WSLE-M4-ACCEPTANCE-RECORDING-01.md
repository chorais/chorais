# WSLE-M4-ACCEPTANCE-RECORDING-01

LE-M4 Model A′ Final Acceptance Recording Evidence — AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01

Executor: Zed (FM-M7 Fugue-Fast) · Programme: Chorais MVP Execution Realisation · Tranche: CHORAIS-MVP-ER-01 · Workstream: WS-LE
Date: 2026-12-21 · HEAD at recording: 6ca145a5 (LE-M4 implementation commit; parent 5cfd7f6e)

## R-1. Instruments Recorded Verbatim

Four instruments recorded verbatim (headings, tables, gate lists, determinations and sign-off blocks transcribed without amendment):

1. `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M4-FINAL-ACCEPTANCE-AND-M5-PROGRESSION-DISPOSITION-01.md` — LE-M4 final acceptance, Disposition GREEN / ACCEPT, with the Authority's §10 SHA-256 correction note appended as issued (authoritative XM8 SHA-256 remains `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`).
2. `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01.md` — LE-M5 commission (§1–21 + determinations D-1..D-15 + sign-off + drafting rationale marked additive).
3. `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-LANGUAGE-FEATURE-CHORD-FIXTURE-CORPUS-ADDENDUM-01.md` — fixture corpus addendum (§1–14 + determinations D-1..D-12 + sign-off + drafting rationale marked additive).
4. `AUTHORITY-CHORAIS-MVP-ER-01-WSLE-M5-CHORD-FIXTURE-MANIFEST-ADDENDUM-01.md` — fixture manifest addendum (§1–9 + determinations D-1..D-8 + sign-off + drafting rationale marked additive).

## R-2. LE-M4 Acceptance Populations Verified Against Recorded Evidence

| Accepted population (Instrument §2) | Recorded evidence | Match |
|---|---|---|
| ENTRY01..ENTRY16 16/16 PASS | `WSLE-M4-ENTRY-VERIFICATION-REPORT-01.md` | ✓ |
| AC01..AC26 26/26 PASS | `WSLE-M4-BOUNDED-ERROR-STAGE-AND-ON-ERROR-REALISATION-IMPLEMENTATION-REPORT-01.md` | ✓ |
| GOLD01..GOLD16 16/16 PASS | same report | ✓ |
| DARK01..DARK20 20/20 PASS | same report | ✓ |
| INT01..INT18 18/18 PASS | same report | ✓ |
| EH01..EH12 12/12 PASS | same report | ✓ |
| NORM01..NORM16 16/16 PASS | same report | ✓ |
| NF01..NF12 12/12 PASS | same report | ✓ |
| New fixture module 94 passed | `tests/unit/test_wsle_m4_error_stage.py` 94-test family | ✓ |
| Full-unit regression 11,869 passed / 3 attributed / 12 skipped / 400 subtests / 0 errors | same report regression artifact (single post-regeneration sweep) | ✓ |
| Unexplained XM8 drift: Zero | same report drift ledger — 31 prior + 1 new (`stage_validation.py`) = 32 attributed, zero unexplained | ✓ |

Determination recorded: **LE-M4 ACCEPTED GREEN** (Instrument D-1, D-2). Model A′ accepted within commissioned scope (D-3); normative on_error/terminal-failure contract accepted (D-4).

## R-3. LE-M4 Qualifications Accepted (Instrument §3–§7)

- Certified-surface addendum `chorais/scena/validation/passes/stage_validation.py` (`_ALLOWED_STAGE_CATEGORIES` gains `"error"`) — ACCEPTED as a narrow addendum, limited to the exact recorded modification; loudness contracts remain binding (§5, D-5).
- Parser regeneration and graduations (three-source reconciliation, ANTLR 4.13.2, reserved words 117 → 118, FA/FB/FC/FD pins, parser digest `8602cb31…`) — ACCEPTED; no historical behavioural golden rewrite implied (§6, D-6).
- Closed recovery-strategy vocabulary (`runtime.stage.recovery_strategy_unsupported`) — ACCEPTED; Pause #12 remains binding and unmodified (§7, D-8).
- FM-M9 production CLI evidence (INT18, real SP-A wheel, ordinary production bootstrap) — ACCEPTED as production-conformant within Model A′; does not establish block-scoped handlers or try/catch/finally (§8, D-7).

## R-4. FCQR R-31 Registration Accepted (Instrument §9, D-9)

R-31 (branch-body goto/when/on_error exclusion; LANG-D07 fail-closed grammar) ACCEPTED as an OPEN/DEFERRED catalogue entry. The concern retains its exact originating language restriction, accepted fail-closed behaviour, successor ownership and future Authority adjudication requirement. R-17/R-27/R-29/R-30 OPEN and R-28 CLOSED are unchanged. No implementation is authorised.

## R-5. Preservation Posture Verified at Recording

- XM8: SHA-256 `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`, 405 members, X.M.8, LOCKED — unchanged; the instrument's §10 transcription error is superseded by the Authority's correction note (authoritative value confirmed unchanged at recording).
- Drift ledger: 31 → 32 attributed members (new: `chorais/scena/validation/passes/stage_validation.py`), zero unexplained — recorded additively; no re-freeze, no membership change.
- M7 pins unchanged (no re-pin); DS18 qualifications preserved; the three full-unit failures remain the accepted M7/DS18 preservation qualifications.
- FCQR: R-31 now ACCEPTED OPEN/DEFERRED; R-17/R-27/R-29/R-30 OPEN, R-28 CLOSED — unchanged.
- Thirteen standing pauses binding, including Pause #12 (recovery/restart prohibition).
- Pre-M1 rollback anchor 46c7172a and RESERVED pre-closure preservation commission unaffected.
- Tracked working tree clean at 6ca145a5; untracked scratch excluded.

## R-6. LE-M5 Entry Direction Accepted

LE-M5 (final integration, full regression and WS-LE closure-readiness assessment) is COMMISSIONED under the recorded commission, EXTENDED by the two recorded addenda (fixture corpus — G18/D16/I10 = 44 scenarios, mandatory runner, documentation mapping; fixture manifest — canonical `tests/fixtures/chord-fixtures-manifest.json` + human-readable index). LE-M5 proceeds ONLY under ENTRY01..ENTRY16 (16/16 PASS required before the final regression sweep). No new language or runtime behaviour is authorised (D-10); LE-M5 does not itself close WS-LE (D-12); the pre-closure preservation commission remains mandatory (D-11).

## R-7. Governance Appends

Session log and active tranche appended additively in a new dated section after the WS-LE LE-M4 IMPLEMENTED section; prior sections unchanged. Additive recording rule respected; no historical rewrite.

## R-8. Boundary

LE-M4 acceptance RECORDING act plus LE-M5 commissioning record only. Zero product-source, parser, runtime, grammar or test modification in this recording commit. LE-M5 execution follows under the recorded commission and addenda; the fixture corpus and manifest are additive test-fixture/catalogue work explicitly authorised by those addenda. STOPPED before WS-LE closure; STOPPED before LE-M5 behavioural scope (none authorised). Scratch excluded from commits. LOCAL commits only; **NO remote push** (D-14).

**RETURN: LE-M4 ACCEPTED GREEN. LE-M5 COMMISSIONED (WITH CORPUS AND MANIFEST ADDENDA). PROCEEDING TO LE-M5 ENTRY VERIFICATION.**
