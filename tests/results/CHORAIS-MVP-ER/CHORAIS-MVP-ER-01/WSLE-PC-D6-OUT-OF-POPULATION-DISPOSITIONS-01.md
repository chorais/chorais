# WSLE-PC-D6 — Out-of-Population Test-Estate Dispositions and Closure Relevance (P-05 / PC-D6)

**Principle enforced:** none of the observations below belongs to the LE-M5 `tests/unit` sweep population (11,913/3/12/400); none is treated as a failure of that sweep; none is silently fixed by this commission.

## (i) Roundtrip g26 — 2 failed / 273 passed (estate: `tests/` root, OUTSIDE `tests/unit`)

- **Cause (verified in WS2-D2/D7):** WS-LE dark fixtures `d01_duplicate_let` and `d13_error_stage_body_foreach` lack the `@expect_ir_error` marker convention (0/16 WS-LE dark fixtures marked); the other 14 fail at parse and skip. The **underlying language rejections are correct**.
- **Classification: SEPARATE SUCCESSOR CONCERN** — test-estate marker-convention reconciliation (test files only; no runtime defect).
- **Closure relevance:** NOT a closure blocker; NOT a WS-LE regression failure. The roundtrip estate is outside the unit population and pre-dates/parallels the WS-LE fixture convention.

## (ii) Fastlane diagnostics — 1 failed / 4 passed (estate: `tests/fastlane/`, OUTSIDE `tests/unit`)

- **Cause (digest-inversion proven in WS2-D7):** accepted LE-M3 `foreach_blocks` additive carriage moved the IR and EffectiveIR fingerprint pins. Stripping only `foreach_blocks` reproduces prior pins `946b8a40…`/`e397671b…`; the Scena fingerprint `d40faff6…` is unchanged — attribution exact.
- **Classification: ACCEPTED CARRIED QUALIFICATION** — same sanctioned deferral pattern as WS6-D D2-L3/L4 (additive carriages move fingerprint pins; re-pin is Authority-reserved under AD-10/E3, disposed at programme close).
- **Closure relevance:** NOT a closure blocker; NOT to be repaired or re-pinned by this commission. Carried to programme-close disposition.

## (iii) Historical WS3-C residual — re-rooted 39 failures + 1 error (WS2-D2)

- The historical "33-red" claim is superseded: tracked `chord-test-all-failures.json` records 39+1 from the WS3-C era; the directed triage (2026-12-14) was **never commissioned**; sampled re-checks (63/34/26) all passed; XM8-lockdown 32 subfails = standing attributed DS18.
- **Classification: SEPARATE SUCCESSOR CONCERN** — the unissued post-WS-3 test-estate triage commission (D-REG-3 drafting authorised by the WS-2 Authority review). Must not be disguised as WS-LE regression or closure evidence.
- **Closure relevance:** NOT a closure blocker for WS-LE.

## (iv) The three in-sweep attributed failures (for completeness)

M7 exempt-surface digest pin, persona M7 pin, DS18 stale XM8 constant — inside the unit population, reproduced live this commission (PC-D3/PC-D4). Classification: **ACCEPTED CARRIED QUALIFICATIONS** (LE-M5 acceptance A3). Carried visibly; not blockers under the accepted qualification framework.

## Summary table

| Observation | Estate | Classification | Blocker? | Disposition owner |
|---|---|---|---|---|
| Roundtrip d01/d13 markers | roundtrip (outside unit) | SEPARATE SUCCESSOR CONCERN | No | test-estate reconciliation commission |
| Fastlane ir+eff pins | fastlane (outside unit) | ACCEPTED CARRIED QUALIFICATION | No | programme-close disposition (AD-10/E3) |
| WS3-C 39+1 residual | triage ledger | SEPARATE SUCCESSOR CONCERN | No | unissued triage commission (D-REG-3) |
| M7 ×2 + DS18 | inside unit sweep | ACCEPTED CARRIED QUALIFICATION | No | carried (Authority-reserved re-pin) |

**No fixture rewritten. No pin updated. No test modified. AC-08 satisfied.**

**PC-D6 disposition: GREEN.**
