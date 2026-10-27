# ECOS-D:6 — XM8 S7 Stale-Pin Handling

```text
Work unit:      ECOS-D:6 (canonical identifier, FM-M2)
Friendly name:  XM8 S7 Stale-Pin Handling
Tranche:        ECOS-D — Plugin Formalisation & Architecture — 1st Pass (DECOR-ECOS.4, ACTIVE)
Branch:         ECOS (programme: ECOS-ecosystem-expansion)
Date:           2026-10-21
Session:        ECOS-D-OPEN-01 (session-log.md)
Mode:           ECOS Evidence-First Governance, Plugin Formalisation
Executor:       Current Fugue Executor
Tech Lead:      figurativelycthulhu
Status:         COMPLETE
```

**Constraints honored:** **handling only** — the unit frame's scope is the S7 stale test pin, nothing else (DECOR-ECOS.4 row ECOS-D:6); **XM8 freeze discipline unchanged** — the manifest, its frozen digest, and the ledger were not touched; **no tranche-level refreeze** — none performed, none proposed; XM8 ledger/manifest reconciliation remains **programme-close owned** (§E3; WU-3E R-1); authority routing per ECOS-A WU-3E §4.8 option (a) — this is the ECOS-D-routed application of the exact remediation candidate recorded there (recommended route, realised); **P-S4** residual-aware suite discipline (the S7 red was a recorded known-red entry, not a regression; removing it reduces the baseline by exactly one); **P-S6** no commits; the amended file is **not XM8-pinned** (verified, §4.2) so no pin breaks loudly or silently.

---

## 0. Governance Links (five-link chain, `fugue-governance/work-model.md` §4)

| Link | Reference |
|---|---|
| **Charter** | `ECOS-C/SUCCESSOR_TRANCHE_CHARTER.md` §6 item 7 (XM8 S7 stale pin — handling only), §12 row 7 (commissioned route from reconciliation); approved under AD-ECOS-D-CHARTER-01. |
| **DECOR** | `DECOR.md` — anchor DECOR-ECOS.4; unit frame row ECOS-D:6 ("XM8 S7 stale-pin handling — handling only; XM8 freeze discipline unchanged; no tranche-level refreeze; XM8 ledger/manifest programme-close owned (§E3)"); inherited constraint xm8 freeze discipline (frozen digest `72586f2b…8c6`; pinned-file changes break loudly; membership never expanded). |
| **Work unit** | This record. Remediation spec: `ECOS-A/WU3E-POST-CONVERGENCE-VALIDATION.md` §4.8 (L153–161) — three-part amendment, option (a) routing. FM-M2 canonical ID `ECOS-D:6`. |
| **Evidence** | §4 (before/after runs), §5 (amendment applied). Evidence files: `tests/results/ECOS/ECOS-D/ECOS-D-6-s7-{before,after}.{log,xml}`, `ECOS-D-6-xm8-after.{log,xml}`, `ECOS-D-6-xm8-s7-after.{log,xml}`. |
| **Reconciliation** | **PENDING.** |

## 1. Purpose of This Work Unit

The Batch-M S7 freeze pin `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py::TestFabricatedSurfacesRemoved::test_cognition_integration_has_no_fabricated_handlers` asserts the absence of four symbols on `chorais.cli.cognition_integration`; one of them (`handle_cognition_trace`) is a **Legitimate Surface** — Batch-P-authorised (P-R6 D3 + Additional Constraint; accepted P-R7; installed reachability evidenced P4, P-R9), implemented and wired at `cli/cognition_integration.py` L807–808. ECOS-A WU-3E §4.7 classified the failing assertion as a **Test Defect** (stale Batch-M freeze assumption) and recorded the exact three-part remediation, routed to ECOS-D. This unit applies it and evidences the before/after posture. The three sibling symbols are genuinely absent and **remain pinned absent**.

## 2. Method

1. Read the remediation spec: `ECOS-A/WU3E-POST-CONVERGENCE-VALIDATION.md` §4.8 (verbatim three-part amendment; dated supersession note text; Batch-O precedent).
2. Verify pin-safety: `grep -c 'test_hitl_3_batch_m_s7' tests/fixtures/mvp/lockdown_manifest.json` → **0** (the S7 file is not XM8-pinned).
3. Capture before-state: S7 suite run + the recorded programme baseline for the combined lockdown+S7 run.
4. Apply the three-part amendment to `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` (§5).
5. Capture after-state: S7 suite run; XM8 lockdown run; combined lockdown+S7 run.
6. Read-only pytest hygiene throughout (`PYTHONDONTWRITEBYTECODE=1 python -B -m pytest … -p no:cacheprovider`); no commits (P-S6).

## 3. Recorded Baseline Expectations (verbatim basis)

> §4.8 (ECOS-A WU-3E, L157–161): "1. In `test_cognition_integration_has_no_fabricated_handlers` (:493–500): remove `\"handle_cognition_trace\"` from the asserted-absent tuple; retain the other three (they are genuinely absent and should stay pinned). 2. Update the file docstring (:6–8) to drop `trace` from the fabricated list and record the supersession. 3. Attach a **dated supersession note** at the test (mirroring the Batch-O precedent): 'handle_cognition_trace superseded as a fabricated-surface pin on 2026-10-16 — the surface was authorised and accepted by Batch P (P-R6 D3 + Additional Constraint; accepted P-R7; installed reachability evidenced P4, P-R9); the remaining three symbols remain pinned absent.'"

> WU-3E §9 disposition row 2: "Apply the §4.8 three-part amendment via option (a) ECOS-D routing (recommended) …; dated supersession note mandatory per the Batch-O precedent."

> DECOR inherited constraint: xm8 freeze discipline IN FORCE — "frozen digest `72586f2b…8c6`; pinned-file changes break loudly; authority-owned re-freeze; membership never expanded; programme-close owned."

## 4. Evidence — Before/After

### 4.1 Pin-safety (KNOWN)

`tests/fixtures/mvp/lockdown_manifest.json` contains **zero** references to `test_hitl_3_batch_m_s7` — the amended file is not XM8-pinned; the amendment breaks no pins and alters no frozen digest inputs.

### 4.2 Before-state (KNOWN)

- S7 suite (`tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py`): **1 failed, 24 passed** — the failure is exactly `test_cognition_integration_has_no_fabricated_handlers` (stale `handle_cognition_trace` pin). Evidence: `ECOS-D-6-s7-before.{log,xml}`.
- Recorded programme baseline (opening-session live run): combined lockdown+S7 = **78 failed, 27 passed** (77 XM8 Expected-Freeze-Event subtest failures + 1 S7 failure; 24 S7 passes + 3 lockdown passes).

### 4.3 After-state (KNOWN)

| Run | Result | Evidence |
|---|---|---|
| S7 suite | **25 passed, 0 failed** | `ECOS-D-6-s7-after.{log,xml}` |
| XM8 lockdown alone | **77 failed, 3 passed** — unchanged from the pure Expected-Freeze-Event baseline; zero new failures; frozen-digest checks still pass; **zero references to the S7 file in the run** | `ECOS-D-6-xm8-after.{log,xml}` |
| Combined lockdown + S7 | **77 failed, 28 passed** — exact baseline delta: 78F/27P → 77F/28P; the S7 red is gone; nothing else moved | `ECOS-D-6-xm8-s7-after.{log,xml}` |

The 77 remaining lockdown failures are the **Expected Freeze Event** (ECOS-A §E3 / WU-3E §9 row 1: six WU-3E-authorised files + later-tranche accumulation, incl. 2 deleted RET-1 files pinned) — programme-close owned; untouched by this unit.

### 4.4 Companion pin intact (KNOWN)

`test_cognition_commands_has_no_stale_pipeline_surface` (L481–491) — which additionally pins `handle_cognition_trace` absent on the **commands** module — still passes: the trace surface is legitimately absent there; only the integration module carries it.

## 5. Amendment Applied (three parts, per WU-3E §4.8)

File: `tests/unit/test_hitl_3_batch_m_s7_cli_mode_b_unit.py` (not XM8-pinned).

1. **Tuple:** `handle_cognition_trace` removed from the asserted-absent tuple in `test_cognition_integration_has_no_fabricated_handlers` (was L493–500); the other three symbols (`handle_cognition_explain`, `handle_cognition_replay`, `_get_cognition_engine`) retained and still pinned absent.
2. **Docstring (L6–8):** the fabricated list corrected to `(explain/replay, --cluster)` with the supersession recorded and a pointer to the dated note.
3. **Dated supersession note** attached at the test (Batch-O precedent), verbatim per spec: *"`handle_cognition_trace` superseded as a fabricated-surface pin on 2026-10-16 — the surface was authorised and accepted by Batch P (P-R6 D3 + Additional Constraint; accepted P-R7; installed reachability evidenced P4, P-R9); the remaining three symbols remain pinned absent."* + application annotation (ECOS-D:6, 2026-10-21, per ECOS-A WU-3E §4.8).

## 6. Boundaries Held (explicit non-actions)

- XM8 manifest: **untouched** (403 pinned files; frozen digest unchanged and re-verified passing within the lockdown run's passing checks).
- XM8 ledger/manifest reconciliation: **programme-close owned** (§E3) — no refreeze performed or proposed at tranche level.
- No other test, no runtime code, no documentation touched (working-tree check: the only test change in this unit is the S7 amendment).
- The programme debt register §E row E1 (S7 stale pin, Known-Red Test Debt) is **not edited** by this unit — the remediation is applied and evidenced here; the row's disposition to RESOLVED occurs through normal programme-record governance at reconciliation.

## 7. Exit-Expectation Contribution

- AC3 posture: "xm8 pin breaks stay loud" maintained — nothing was silenced; a stale known-red was corrected against recorded authority, with the supersession documented in-place and dated.
- Suite-green concern (§A5): the recorded known-red baseline drops by exactly one (the S7 item); the remaining 77 lockdown failures remain the recorded Expected Freeze Event under programme-close ownership.
- WU-3E R-2 risk row: remediation route realised as recommended (option (a)).

## 8. Reconciliation

**PENDING** — to be dispositioned at ECOS-D tranche reconciliation with the evidence listed in §0/§4.

---

*Filed: ECOS-D:6 (ECOS-D — Plugin Formalisation & Architecture — 1st Pass), 2026-10-21. Status COMPLETE. Amendment per ECOS-A WU-3E §4.8; XM8 freeze discipline unchanged; programme-close owns the ledger/manifest.*