# H2-D2 — Integrated Chord Fixtures

Commission: AUTHORITY-CHORAIS-MVP-ER-01-WS3-D-COMPLETION-HARDENING-01
Addendum: WS3-D-H2 §3, §5 (accepted Chord syntax; no System Probe extension)
Executor: Zed
Date: 2026-12-15
Status: RECORDED

## 1. Fixtures created

All under `tests/fixtures/runtime/ws3d/` (fd style: `profile chorais@1.0`,
`assembly Main@1.0`, `chorus > FDxxSuite@1.0`, no persona/cluster blocks):

| Fixture | Scena | Declares | Journey phase | IE mapping |
|---|---|---|---|---|
| `fd15_journey_write.chord` | FD15JourneyWrite@1.0 | memory slot `note` (scope session); tool stage `greet(value: "Calum", provider_id: "probe@0.1.0")`; outputs `note: ${stages.stage_Greet.greet.output_text}` | A — produce and persist | IE-01, IE-02, IE-03 |
| `fd16_journey_read.chord` | FD16JourneyRead@1.0 | memory slot `note` (scope session); `stage End {}`; outputs `restored: ${memory.session.note \| upper}` | B — retrieve and publish | IE-04, IE-05, IE-06, IE-07 |
| `fd17_journey_refusal.chord` | FD17JourneyRefusal@1.0 | memory slot `note` (scope session); `stage End {}`; outputs `leaked: ${memory.private.stored_secret \| default('fallback')}` | C — negative governance control | IE-10, IE-11 |

Design notes:

- fd15 uses a **literal greet argument** — the CLI execution surface exposes
  no query mechanism, so `inputs.*` is not reachable from the journey.
- fd16's output is deliberately **not** named `note`: an unpaired output
  publishes without persisting, so retrieval provably causes no write
  (MEM-13, OB-19).
- fd17 declares scope `session` but references `memory.private.stored_secret`
  — the authorised declared-slot-vs-referenced-scope mismatch vehicle. The
  declared `default('fallback')` is the WS3-D4 safety-rule witness: a
  governance refusal must never become a successful default value.
- Only accepted Chord syntax; no grammar, tool or System Probe changes.

## 2. Fixture-corpus conformance updates

`tests/unit/test_ws3d_fixture_corpus_fd.py` updated additively:

- FD-AC-03 output names: fd15 `("note",)`, fd16 `("restored",)`, fd17
  `("leaked",)`.
- Slot-pairing set: fd15 added alongside fd06; fd16/fd17 asserted write-free.
- FD memory-reference carriage: fd16 `("memory","session","note")` with chain
  `("upper",)`; fd17 `("memory","private","stored_secret")` with chain
  `("default",)` — governance refusals happen at runtime, so lowering must
  still carry refused references faithfully.
- Exact file-set assertion (FD-AC-05) now covers 17 fixtures; no silent skips.

## 3. Verification

- `python scripts/chord-sanity-all`: **141/141 passed** (fd15–fd17 discovered,
  parse and lower).
- `tests/unit/test_ws3d_fixture_corpus_fd.py`: green (FD-AC-01..08) including
  the updated exact-set and slot-pairing assertions.
