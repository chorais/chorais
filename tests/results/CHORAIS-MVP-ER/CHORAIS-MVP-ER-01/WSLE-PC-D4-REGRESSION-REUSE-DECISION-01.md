# WSLE-PC-D4 — Full-Unit Regression: Reuse Decision and Evidence (P-03 / PC-D4)

**Decision: REUSE the LE-M5 full-unit sweep. All five P-03 conditions (a)–(e) independently verified. No duplicate sweep run — per the suite-once discipline (pre-M1 §8 D-10/D-11).**

## 1. The reused evidence population

From `WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md` (line 156, raw pytest tail):

```
3 failed, 11913 passed, 12 skipped, 400 subtests passed in 524.85s (0:08:44)
```

- Population-exact math: accepted LE-M4 baseline **11,869** passed + **44** language-feature corpus tests = **11,913** passed.
- Sweep baseline commit: `6ca145a5` (LE-M4); sweep executed with the corpus test file committed at `15d0a2ce` (LE-M5 execution commit).
- **3 failures — all attributed, carried as failures (never waived):**
  1. M7 exempt-surface digest pin (`f07bb2e6…` expected vs `12490bbe…` live) — attributed.
  2. Persona M7 pin — attributed.
  3. DS18 stale XM8 manifest constant (`88747390…`/399 test constants vs accepted `43060214…`/405 manifest) — attributed.

## 2. Five-condition verification (P-03)

| # | Condition | Verification | Result |
|---|---|---|---|
| a | Relevant product-source baseline unchanged since `6ca145a5` | `git diff --name-only 6ca145a5..HEAD -- chorais/ chord/ spec/ scripts/` → **EMPTY** | PROVEN |
| b | Fixture/test population identical or demonstrably equivalent | `git diff --name-only 15d0a2ce..HEAD` contains **no `tests/` path** — test corpus byte-identical to sweep population | PROVEN (identical) |
| c | Intervening changes cannot affect results | `15d0a2ce..HEAD` delta is exclusively `.fugue/` governance/history, `tests/results/` records and `tests/results/CLE/` — no product, test, fixture or config input to the suite | PROVEN |
| d | Complete raw evidence and attribution remain valid | Raw pytest totals, timing, per-failure attributions and population math recorded in the LE-M5 report and accepted at `3b0873f3`; re-verified live this commission (§3) | PROVEN |
| e | Controlling requirement permits reuse | Pre-M1 §8 D-10/D-11 ("If the LE-M5 full-unit sweep already satisfies the final preservation requirement on the same verified source baseline, its evidence MAY be reused… A second sweep requires a material source change or identified evidentiary deficiency") + Commission-02 P-03(e) | PERMITTED |

**No material source change and no evidentiary deficiency exists → no second sweep.**

## 3. Post-sweep recheck — no new failures or unexplained drift (P-03 tail requirement)

Because conditions (a)–(c) prove the suite inputs are byte-identical, the sweep result remains deterministically valid at HEAD. Additionally verified live:

- M7 file re-run: `2 failed / 21 passed` — reproduces attributed failures #1 and #2 exactly.
- DS18 constant comparison (no run needed): test constant `88747390…`/399 vs accepted manifest `43060214…`/405 — reproduces attributed failure #3 exactly.
- `reconcile_grammar.py --check` → PASS (PC-D3).
- Product diff `15d0a2ce..HEAD` → empty; tracked tree clean.

**No additional failures; no unexplained drift since the sweep.**

## 4. Reported standing result (carried forward verbatim)

> **Full-unit regression: 11,913 passed / 3 failed / 12 skipped / 400 subtests.**
> The three failures are carried as explicit preservation observations — not silently waived as passing tests, not repaired, not converted to unexplained drift. **No clean-sweep claim is made from qualified evidence.**

**PC-D4 disposition: GREEN (qualified population carried accurately).**
