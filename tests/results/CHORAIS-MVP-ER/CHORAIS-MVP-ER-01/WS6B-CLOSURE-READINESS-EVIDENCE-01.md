# WS6-B Closure-Readiness Evidence 01 (WS6B-CL-D1..D12)

**Tranche:** CHORAIS-MVP-ER-01
**Workstream:** WS-6, Cluster and Collective Cognition
**Phase:** WS6-B, Collective Results and Bounded Decision Semantics
**Governing instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS6B-IMPLEMENTATION-ACCEPTANCE-PRESERVATION-AND-CLOSURE-READINESS-01` (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/` before the preservation edit — §8.3 precondition 1)
**Completion evidence (predecessor):** `tests/results/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/WS6B-IMPLEMENTATION-EVIDENCE-01.md` (WS6B-I-D1..D15, ACCEPTED per instrument D-1)
**Repository HEAD:** `6217047b1753cb224bf1e887cace9e41903f4dbe` (unchanged; no commits, no remote push)
**Evidence date:** 2026-12-17
**Status:** WS6-B closure-readiness ASSESSED; **closure remains AUTHORITY-RESERVED**

---

## WS6B-CL-D1 — Implementation Acceptance Reconciliation

Instrument §2 acceptance is reconciled against the recorded evidence, gate by gate:

| Population | Instrument-accepted result | Evidence locator | Reconciled |
|------------|---------------------------|------------------|------------|
| IMP-B01..IMP-B16 | 16/16 PASS | WS6B-I-D1; interim ledger §2 | YES |
| B-G01..B-G18 | 18/18 PASS | WS6B-I-D9 matrix | YES |
| COL-B01..B12 | 12/12 PASS | WS6B-I-D10 matrix | YES |
| B-CS01..CS04 | 4/4 PASS | WS6B-I-D11 matrix | YES |
| LIVE-B01..B08 | 8/8 PASS | WS6B-I-D8; live runner log run 3 | YES |
| WS6-B battery | 38/38 PASS | `tests/unit/test_ws6b_collective_results.py` | YES |
| Targeted integration | 761 passed / 0 failed | WS6B-I-D7/D12 | YES |
| Full unit regression | 11,033/12/0 | WS6B-I-D12 with exact reconciliation | YES |
| Unexplained XM8 drift | Zero | Interim ledger rows 1–5, all attributed | YES |

**WS6-B IMPLEMENTATION: ACCEPTED (D-2), PRESERVATION NOW EXECUTED (D4 below).**

---

## WS6B-CL-D2 — Live Conformance Acceptance Record

LIVE-B01..LIVE-B08 **ACCEPTED AS PASS** (instrument D-3). Evidence: `WS6B-LIVE-RUNNER-OUTPUT-01.txt` (run 3 governed live batch; remote Ollama; mandatory baseline `gemma4:12b` exclusively invoked; 4 invocations ∈ planned bounds [3,4]; FINAL VERDICT PASS; LIVE-G0 G0-01..13 PASS).

Accepted downstream reference: `${stages.Deliberate.selected.value.statement}` — consumption of the selected typed value through the existing WS-3 contract (LIVE-B06).

**The three Authority qualifications (§4) are carried forward verbatim and remain visible in this evidence:**

- **Q1 — Model attribution:** `provider_metadata.model` remains `"default"` on the assessed pathway; actual model attribution available through the recorded provider substitution and wire evidence. **R-29 and R-30 remain OPEN.**
- **Q2 — Refusal coverage:** the canonical pathway does not currently provide independent targeted refusal of an individual cluster member; LIVE-B07 accepted through the all-refused live scenario and COL-B04 deterministic conformance. This does **not** establish per-member targeted refusal capability.
- **Q3 — Live environment:** the LAN-access blocker was resolved through Zed's process relaunch; no runtime or provider transport modification was required.

---

## WS6B-CL-D3 — Retrospective Rename Attribution (§5.2 verification: ALL PASS)

Determination D-4 executed under exact verification. The change verified is precisely the interim drift-ledger rows 2–5 population:

| Condition | Verification | Result |
|-----------|--------------|--------|
| Original and resulting identifiers | `WS5A_AUTHORED_PERSONA_ARGUMENT_KEY` → `AUTHORED_PERSONA_ARGUMENT_KEY`; zero old-identifier occurrences in Python code | PASS |
| Exact runtime marker change | `"__ws5a_authored_persona__"` → `"__authored_persona__"`; single definition site `chord/ir/effective_builder.py:149` (`AUTHORED_PERSONA_ARGUMENT_KEY = "__authored_persona__"`); the literal occurs exactly once in code | PASS |
| All affected files | `chord/ir/effective_builder.py` (rows 2, 4); `chorais/runtime/stage_executor.py` (rows 3, 5); test import/usage lines in `test_ws4_runtime_loop_parallel.py`, `test_ws5a_persona_dispatch.py`, `test_ws6a_cluster_dispatch.py` (unpinned mechanical consequences) plus the new WS6-B battery | PASS |
| Complete before-and-after digests | Ledger rows 2–5 chain: `c0f33e9c…`→`42d115a3…`→`30c55efe…` and `205132ef…`→`b47638be…`→`43cd2788…`→`905321e1…` | PASS |
| Authored persona carriage preserved | WS5-A dispatch suite green post-change (targeted population below) | PASS |
| WS5-A/B/C execution preserved | WS5-A/B/C populations green in the targeted integration battery (761/0) and post-refreeze targeted run | PASS |
| No unrelated behavioural change | Rendered error messages carry the marker VALUE (byte-identical output for row 3); row 5 docstrings non-executable; battery/integration/full-suite green | PASS |
| No new frozen public API contract | `api_freeze_manifest.json`: zero `AUTHORED_PERSONA` entries | PASS |
| No grammar or parser modification | `git status` empty for grammar/parser paths | PASS |
| Passing targeted regression | See D5 | PASS |

Old marker literal `__ws5a_authored_persona__` remains only in the two §11-recognised stale prose surfaces (`assembly_lowering.py` docstring; `dispositions.py` ×2) — descriptive only, no behavioural claim. **Scope is exactly the attributed rename; no excess diff exists. No further persona-marker refactoring is authorised.**

---

## WS6B-CL-D4 — XM8 Re-freeze Execution Record (XM8-6B01..XM8-6B12)

### §8.3 pre-execution verification: ALL PASS

Instrument recorded verbatim; HEAD `6217047b…` and working-tree state recorded; starting manifest `d7cfbe58…`/398 recomputed exact-match; both original pins verified exact-match; both resulting digests independently recomputed; complete assembly-lowering digest verified; ledger rows 1–5 reconciled; rename verified limited to §5; no intervening behavioural changes; no additional unexplained drift; recoverable pre-edit copy at `.fugue/preservation/manifest-snapshots/lockdown_manifest.pre-WS6B-REFREEZE-01.json`; all thirteen standing pauses respected.

### Surgical execution

Exactly **3 diff hunks** (difflib-verified against the pre-edit copy), full complete values, no abbreviated digests:

1. **Re-pin** line 176: `chorais/runtime/stage_executor.py` `205132ef2b52f7de4836d98ee981311f40eec2f94d7793da09a1587c1462a0b2` → `905321e178ba7891c64b5bf5b7057507df9987f9f6059f0921f2264efea4d844`
2. **New pin** inserted after line 256 (alphabetical position between `chord/bootstrap/__init__.py` and `chord/bootstrap/chord_to_scena.py`): `chord/bootstrap/assembly_lowering.py` → `26187b5d7e313e80669b9a0f8d6325280a6285915c36da83c27d5594e217169d`
3. **Re-pin** line 268: `chord/ir/effective_builder.py` `c0f33e9c949b85a1f3d8afbd650ab6ab1ce3b1a89f569d7ee11a61b8c3601ae4` → `30c55efed51c56656092f14058e3c4f7d4e8b316e2eb5fe9334ae535a6f48209`

Historical `rebaseline` records untouched (proven by the 3-hunk diff). Three in-memory draft attempts were self-aborted before the write on flawed diff-assertion logic in the verification script itself — the on-disk manifest was unchanged until the verified execution (raw `diff` empty at each abort); disclosure of record.

### Result

**FINAL MANIFEST SHA-256: `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081`**
Membership: **399** (398 + 1), status `locked`, version `X.M.8`.
Preservation chain: WS-3 `0cb17142…` → WS5-A `761abb80…` → WS5-B `73988a1d…` → WS5-C `d04887dd…` → EMR-I `7c3451c5…` → EMR-II-A `e900b649…` → WS6-A `d7cfbe58…` → **WS6-B `7d4c4093…`**.

### Gate matrix

| Gate | Outcome | Evidence |
|------|---------|----------|
| XM8-6B01 — exactly two authorised re-pins | PASS | 2 replace hunks (L176, L268) |
| XM8-6B02 — exactly one authorised new member | PASS | 1 insert hunk (after L256) |
| XM8-6B03 — membership 399 | PASS | `len(files) == 399` post-write |
| XM8-6B04 — no unrelated manifest changes | PASS | difflib: exactly 3 hunks; raw `diff` = 3 lines |
| XM8-6B05 — all resulting digests match | PASS | All three entries match independently recomputed file digests |
| XM8-6B06 — lockdown fully green | PASS | 3 passed / 405 subtests / 0 failed, zero SUBFAILs |
| XM8-6B07 — zero unexplained drift | PASS | Lockdown green; ledger rows 1–5 discharged |
| XM8-6B08 — chord sanity green | PASS | All files passed |
| XM8-6B09 — targeted regression green | PASS | 265 passed / 8 subtests / 0 failed (D5) |
| XM8-6B10 — final manifest SHA-256 recorded | PASS | `7d4c4093…` above and in the session log |
| XM8-6B11 — interim ledger rows reconciled | PASS | Ledger §6 appended: rows 1–5 DISCHARGED, ledger closed |
| XM8-6B12 — historical evidence unchanged | PASS | `rebaseline` records untouched; prior evidence files not modified |

**12/12 PASS.**

---

## WS6B-CL-D5 — Regression and Chord Sanity Reconciliation

- **Full unit regression (accepted, D-9):** 11,033 passed / 12 skipped / 0 failed, exact reconciliation 10,760 (WS6-A baseline) + 235 (`tests/mvp`) + 38 (WS6-B battery). **Not rerun** — per instrument §10, the suite is not rerun for XM8 manifest preservation, additive recording, evidence consolidation, documentation or Authority review. No behavioural change has occurred since the accepted run (the preservation edit touched only the manifest fixture).
- **Post-refreeze targeted regression (XM8-6B09): 265 passed / 8 subtests / 0 failed**
  - WS6-A dispatch + WS6-B battery + WS5-A dispatch + WS-4 parallel + WS-3a/b binding: 201 passed / 8 subtests
  - EMR accepted-output journal + EMR replay reuse + chord sanity negative conformance: 64 passed
- **XM8 lockdown:** 3 passed / 405 subtests / 0 failed — fully green (previously 404 subtests over 398 members; +1 = the new member).
- **Chord sanity:** all files passed, zero errors.

No unexplained regression. Closure-readiness not blocked by §10's exception clause.

---

## WS6B-CL-D6 — R-28 Limitation and Remaining Scope

**Accepted fail-closed behaviour (instrument D-5):** a cluster stage encountering an unsupported authored multiple-output declaration fails before dispatch with `runtime.stage.authored_cluster_output_multiplicity_unsupported`. Battery: `test_col_b09_*`; live: B-R28-single. Unsupported multiplicity cannot silently become successful single-output execution; no synthetic multiple-output population exists; existing single-output materialisation remains accepted; existing CIET validation remains authoritative; no new multiple-output engine was implemented.

**R-28 REMAINS OPEN.** Remaining scope (WS6-C or a separately commissioned successor):

- Full multiple-output materialisation (DivergentExplorer 2–7, OutcomeReviewer 1–12 declared outputs).
- CIET-bridge enforcement of authored cluster multiplicity (the `io_multiplicity` inventory key remains unwired into CIET by design).
- R-28 closure criteria evidence and separate Authority closure.

WS6-B's explicit limitation does not constitute R-28 closure.

---

## WS6B-CL-D7 — Certified-Surface Compliance

Per instrument §7 and the WS6B-I-D2 report:

- **Behaviourally modified:** `chorais/runtime/stage_executor.py` only (S1, additive; final digest `905321e1…`, now pinned).
- **Verified unchanged:** `chorais/runtime/runtime_loop.py` (`703f1307…` pinned, byte-identical; S2 permission not exercised).
- **Retrospective attribution (§5)** is the sole additional certified-surface determination: `chord/ir/effective_builder.py` (`30c55efe…`, now pinned) under ledger rows 2–5, now formally attributed by D-4.
- **Protected and untouched:** WS-4 coordinator, PersonaExecutor, CIET validator, consensus engine (unwired), EMR journal/replay, chord grammar/parser, provider adapters/transports.
- **`assembly_lowering.py`** (`26187b5d…`): behaviourally unchanged under WS6-B; now an XM8 member per D-6/D-7.
- **No general certified-surface exception is created** by this acceptance.

---

## WS6B-CL-D8 — Governance and Standing-Pause Verification

- Governance admission before member execution: preserved (live SECTION 1 all-refused scenario, zero wire calls; battery COL-B04).
- Cluster ceilings: preserved (`test_cluster_ceiling_enforced_before_fanout`; Q5 seam unchanged).
- Refusal ≠ dissent ≠ failure: preserved and attributed; dissent never fabricated; refused/failed never selected; all-empty fails explicitly.
- `first_non_empty` remains `deterministic_minimal_arbitration` — never represented as cognitive consensus; no second materialiser/resolver/coordinator/collective runtime accepted or introduced.
- **Standing pauses:** #1 narrow WS6-B exception remains operative and **expires upon formal WS6-B closure**; #2 retained under its continuing-use determination; #5 and O-R10 binding (consensus engine unwired — zero imports in `chorais/**`); all thirteen standing pauses in force outside applicable narrow exceptions.
- No remote push; no publication; no commits (HEAD unchanged).

---

## WS6B-CL-D9 — Residual Concerns and Qualifications

**Open concerns (unchanged):** R-17 (Level-S tool-work obligation), R-27 (persona/tool co-execution), R-28 (cluster multiplicity — fail-closed limitation accepted, concern OPEN), R-29 (stage-level model provenance), R-30 (provider-identity representation — Q1 qualification is R-30-adjacent).

**Live-conformance qualifications carried (instrument §4):** Q1 model attribution (`"default"` presentation; R-29/R-30 OPEN), Q2 refusal coverage (no independent per-member targeted refusal capability established), Q3 live environment (resolved via process relaunch, no runtime modification).

**Seven WS6-A qualifications:** all preserved and attributable (Q1..Q7 of the WS6-A closure record; Q6 extended descriptively by the rename-staleness matter).

**§11 documentation matter (optional):** stale `__ws5a_authored_persona__` prose in `chord/bootstrap/assembly_lowering.py` (docstring) and `chord/conformance/dispositions.py` (×2). Per §11 an additive correction proposal MAY be prepared; no behavioural modification; the correction is **not a prerequisite for WS6-B closure** — it does not materially misstate the accepted execution contract (the strings are historical prose about the formerly-prefixed marker name; the operative marker value is recorded correctly in code and evidence). Held as a proposed candidate for the next preservation consolidation, consistent with the Q6 precedent.

---

## WS6B-CL-D10 — WS6-C Successor Dependency Summary (handover only — NOT OPENED)

WS6-C is confirmed as the next mandatory WS-6 MVP phase (D-12); **it is NOT opened by this disposition** and awaits a separate Authority opening commission. The accepted WS6-B estate hands over:

1. **Collective governance** — the WS6-B envelope records governance outcomes (refusal/failure attribution, admission precedence); WS6-C extends to full collective governance conformance.
2. **Collective-result provenance** — member-level provenance and decision evidence are carried in the envelope; a future collective-output journal has sufficient decision evidence identified (WS6B-I-D14) but journalling/replay remain reserved to a separate EMR commission.
3. **R-28 multiplicity reconciliation** — fail-closed gate shipped; full multiple-output materialisation (DivergentExplorer 2–7, OutcomeReviewer 1–12), CIET-bridge enforcement and R-28 closure evidence remain.
4. **Collective-output EMR journalling and replay** — no journal/replay contract was touched; the envelope is deliberately not journalled.
5. **Full live collective conformance** — LIVE-B01..B08 establish the acceptance pattern; WS6-C will define its own live population (LIVE-C01..C15 were reserved to WS6-C at the WS6-B commission).
6. **Final WS-6 MVP acceptance** — after WS6-C, the post-WS6-C standing-pause review (all thirteen pauses) and the WS6-D0 optional-stretch decision gate remain.

Boundary conditions handed over: O-R10 binding (consensus before arbitration), pause #5 binding, WS6-D optional stretch unopened, WS-7 unopened, no consensus wiring carried forward.

---

## WS6B-CL-D11 — CL-B01..CL-B14 Gate Matrix

| Gate | Requirement | Result | Evidence |
|------|-------------|--------|----------|
| CL-B01 | WS6-B implementation accepted | PASS | Instrument D-2; D1 above |
| CL-B02 | B-G01..G18 accepted | PASS | Instrument §2; WS6B-I-D9 |
| CL-B03 | COL-B01..B12 accepted | PASS | Instrument §2; WS6B-I-D10 |
| CL-B04 | LIVE-B01..B08 accepted | PASS | Instrument D-3; D2 above (with Q1–Q3) |
| CL-B05 | B-CS01..CS04 accepted | PASS | Instrument §2; WS6B-I-D11 |
| CL-B06 | R-28 fail-closed limitation preserved | PASS | D6 above |
| CL-B07 | Certified-surface attribution reconciled | PASS | D3/D7 above; D-4 executed |
| CL-B08 | XM8 re-freeze fully green | PASS | D4 above — 12/12 gates, lockdown fully green |
| CL-B09 | Full unit regression accepted | PASS | Instrument D-9; D5 reconciliation |
| CL-B10 | Chord sanity and targeted regression green | PASS | D5 above |
| CL-B11 | Governance and standing pauses preserved | PASS | D8 above |
| CL-B12 | Residual concerns and qualifications recorded | PASS | D9 above |
| CL-B13 | WS6-C successor dependencies identified | PASS | D10 above (handover only, not opened) |
| CL-B14 | Final Authority closure recommendation returned | PASS | D12 below |

**14/14 PASS.**

---

## WS6B-CL-D12 — Final Authority Closure Recommendation

**Recommendation: PASS WITH RECORDED QUALIFICATIONS.**

Basis:

1. All fourteen closure-readiness gates PASS; all twelve XM8-6B gates PASS; the accepted implementation and live conformance populations reconcile exactly with the instrument's acceptance.
2. The authorised preservation is executed and fully green: final manifest `7d4c409327b9f62510cc255f6521e4549ea442e0cfd6836d1489250c31791081`, membership 399, zero unexplained drift, historical records untouched.
3. The retrospective rename is verified as exactly the attributed population (D3); no excess diff exists.
4. The accepted full-unit regression (11,033/12/0) remains valid; targeted post-preservation regression is green; chord sanity green.

**Recorded qualifications attached to the recommendation** (they do not reduce the recommendation below PASS WITH QUALIFICATIONS, but they remain visible in any formal closure instrument):

- Live-conformance Q1 (model attribution presentation; R-29/R-30 OPEN), Q2 (no per-member targeted refusal capability established), Q3 (environment resolution via process relaunch).
- R-28 remains OPEN with the fail-closed limitation; full materialisation is a WS6-C/successor obligation.
- The seven WS6-A qualifications remain preserved.
- The §11 stale-prose correction remains an optional, separately attributable documentation matter (proposed for the next consolidation; not a closure prerequisite).

**WS6-B SHALL NOT be self-certified as closed.** The Executor returns this package for formal Authority closure; the narrow pause #1 exception expires upon that closure. WS6-C is prepared as handover material only and is NOT opened; WS6-D and WS-7 remain unopened. No remote push; no commits; no new `.fugue/work/` population.

---

**Final verification (2026-12-17):** manifest `7d4c4093…`/399 recomputed post-write; the three protected-surface digests (`905321e1…`, `30c55efe…`, `26187b5d…`), S2 unchanged `703f1307…`, and HEAD `6217047b…` all independently re-verified at evidence-write time.

**End of WS6B-CLOSURE-READINESS-EVIDENCE-01.md.**
