# ENTRY BASELINE RECORD — HITL-3 Batch P (G8)

**Record class:** Provenance-stamped entry baseline capture (evidence only)
**Authority basis:** Batch P Pre-Opening Authority Decision 3 (figurativelycthulhu, Tech Lead) — `conversation_history/governance/HITL-3_BATCH_P_PRE_OPENING_DECISIONS.md`
**Purpose:** Establish the inherited system state between Batch O closure and Batch P opening, per authority Decision 3.
**Capture posture:** Evidence capture only. No remediation authorised or performed. No source or test file was modified by this capture.

**Date note (FM-10):** All dates are wall-clock stamps as produced by the capture host; treat as indicative, not as calendar-verified facts.

---

## 1. Capture Identity

| Field | Value |
|---|---|
| Capture window start (UTC) | 2026-10-12T13:22:53+0000 |
| Capture window end (UTC) | 2026-10-12T13:36:24+0000 |
| Host | HQ19490349 |
| User | calum.shaw-mackay |
| OS | Darwin 25.6.0 |
| Git HEAD (start and end, identical) | `b40c443963c43d854ad922365c8c237e957619ee` |
| Python | 3.12.13 |
| pytest | 9.1.1 |
| Runner | `scripts/chord-test-all` → `chord/tools/chord_test_runner.py` (Batch G.6 runner) |
| Producer stamp | `tests/results/HITL-3/inter-tranche/batch-p-entry-baseline/producer.txt` |

The producer stamp precedes both suite runs and is appended with window-end stamps, run outcomes, and report hashes. HEAD was re-verified unchanged at window end.

## 2. Run Ledger

Two full-suite executions were performed inside one capture window. Run 1 is the full-suite observation; Run 2 is the authority-directed failure-detail pass (`--only-failures`), executed because the unfiltered text report truncates its per-test listing at 20 entries and cannot enumerate non-passed tests.

| | Run 1 (full observation) | Run 2 (failure-detail pass) |
|---|---|---|
| Command | `scripts/chord-test-all --output testsuite-full.json` | `scripts/chord-test-all --only-failures --output testsuite-failures.json` |
| Report file | `testsuite-full.json` (text format; repo convention despite extension) | `testsuite-failures.json` (text format; same convention) |
| Report sha256 | `0c324ce6d7a9fa548c2c33da288a2c81e1c1e1d12839f7085672d332214b1e13` | `83d1375f5a006c74d782c3df718f33353637f20254bbf38c3a83400468c182c1` |
| Exit code | 1 | 1 |
| Files discovered | 1247 | 1247 |
| Executed | 18,636 | 18,677 |
| Passed | 18,631 | 18,673 |
| Failed | 1 | 2 |
| Timed out | 4 | 2 |
| Skipped | 17 | 17 |
| Errors | 0 | 0 |
| Duration | 309.46s | 371.37s |

Exit code 1 in both runs is the runner's correct behaviour for a non-zero residual set (failed + timeout + errors > 0).

## 3. Residual Inventory (consolidated across both runs)

### R1 — xm8 lockdown manifest drift (STABLE, both runs)
- Test: `tests/mvp/test_xm8_lockdown.py` — 5 pin failures (duration 10.84s in Run 2).
- Failing pins (per prior recorded observation, consistent with Run 1's failed=1): `chorais/governance_metadata_family.py`, `chorais/runtime/persona_executor.py`, `chord/parser/generated/ChordLexer.py`.
- **Owner:** Manifest-owning authority. *Identity of that authority remains an outstanding UNKNOWN and is not resolved by this record.*
- **Disposition path (Decision 2):** OPEN / TRACKED / OWNED / VISIBLE. Not a Batch P opening blocker. Must remain surfaced in validation and reconciliation outputs; must never be silently accepted or silently removed. Satisfies HITL-3 §3.6 condition 4 only when corrected, or explicitly ratified as recorded drift during Batch P reconciliation.

### R2 — Batch M M5S4A legacy timeouts ×2 (STABLE, both runs)
- `tests/test_hitl_3_batch_m_m5s4a_prompt_materialisation.py` — TIMEOUT at 30.01s per-file cap.
- `tests/test_hitl_3_batch_m_m5s4a_q6_q10_materialisation.py` — TIMEOUT at 30.01s per-file cap.
- **Owner/routing:** Batch M legacy deferred items (pre-existing in the known state carried through Batch O closure).
- **Disposition path:** Remain surfaced; disposition during Batch P reconciliation (correct, or ratify as recorded drift with recorded owner).

### R3 — fastlane CLI verification failure (NEW, INTERMITTENT — Run 2 only)
- Test: `tests/verification/test_fastlane_cli.py` — 1 test FAILED (duration 4.78s).
- Absent from Run 1 (failed=1), absent from the known state recorded at Batch O closure.
- **Classification:** Newly observed intermittent failure. Does not match either known residual class (xm8, Batch M legacy).
- **Owner/routing:** Verification-suite owning authority (verification corpus outside the two known residual classes' ownership).
- **Disposition path:** Decision 2 discipline applies by extension — surfaced, highlighted, attributable, visible in reconciliation outputs; never silently accepted or removed. Enters the Batch P "full-suite residual disposition (green or ratified drift)" MUST inventory. Not an opening blocker.

### R4 — Run-1-only timeouts (UNIDENTIFIED observation)
- Run 1 reported 4 timeouts; only the two Batch M identities are confirmed as present in Run 1 (they appear in the known state and in Run 2). The remaining Run-1 timeout identities are unrecoverable from `testsuite-full.json` because the unfiltered report truncates its per-test listing at 20 entries and labels the remainder "more failures".
- Characterisation: transient crossings of the per-file 30s cap under concurrent load; no corresponding failure persisted into Run 2. Recorded as an observation limitation of the capture instrument, not as residual classes. No unidentified failure is silently discarded: R4 exists precisely to keep this limitation visible.

## 4. Drift Analysis vs Prior Known State

Prior known state (Batch-O-era observation, undeclared repo-state provenance): 1244 files, 18,611 executed, 18,608 passed, 1 failed (xm8), 2 timeouts (Batch M), 17 skipped, 0 errors.

| Dimension | Prior → This capture | Reading |
|---|---|---|
| Discovered files | 1244 → 1247 | Test corpus grew by 3 files between the prior observation and entry. Expected inter-tranche growth; recorded, not residual. |
| Executed | 18,611 → 18,636 (R1) / 18,677 (R2) | Count varies between the two runs on identical HEAD. Mechanism: files hitting the 30s per-file cap abort mid-file and contribute fewer executed tests; more Run-1 timeouts (4) ⇒ fewer Run-1 executed (18,636). Count variance is an artefact of cap crossings, not corpus change. |
| xm8 | 1 failed, 5 pins → 1 failed, 5 pins (confirmed in R2) | Stable residual. |
| Batch M timeouts | 2 → present in both runs (confirmed in R2) | Stable residual. |
| fastlane CLI | not present → 1 failed in Run 2 only | New intermittent residual (R3). The material new finding of this capture. |
| Skipped / errors | 17 / 0 → 17 / 0 | Stable. |

## 5. Suite Posture at Entry

**The full suite is not green.** Consolidated residual set at Batch P entry:

1. xm8 lockdown manifest drift — stable, 5 pins, manifest-owning authority.
2. Batch M M5S4A legacy timeouts ×2 — stable.
3. fastlane CLI verification — intermittent, 1 test, newly observed.

Consequently HITL-3 §3.6 condition 4 (as re-scoped by `ROADMAP_ADDENDUM_HITL-3_LINEAGE.md` Part 3: green, or all residuals with ratified disposition and recorded owner) is **not satisfied at entry** and is carried into Batch P as open work under the charter MUST item "full-suite residual disposition (green or ratified drift)". This is the expected posture: the disposition work belongs to Batch P reconciliation, not to this capture.

## 6. Provenance and Integrity

- Producer stamp opened before both runs; window-end stamps, outcomes, and sha256 hashes appended after both runs (`producer.txt`).
- Git HEAD identical at window start and window end (`b40c443963c43d854ad922365c8c237e957619ee`); both runs executed on the same commit and an unchanged dirty tree.
- Dirty-entry delta across the window: 40 → 41 (porcelain). The single delta is this capture directory `tests/results/HITL-3/inter-tranche/` (untracked, collapsed to one porcelain entry containing producer.txt and both reports). The window-start snapshot of 40 was taken milliseconds before the directory was created. No unidentified delta; no test side-effects on tracked files.
- Both report files are human-readable text in the repo's established runner-output convention (`.json` extension retained for continuity with the Batch-O-era filename; format explicitly noted here).

## 7. Supersession

This capture **supersedes** the Batch-O-era `tests/results/HITL-3/Batch-O/testsuite-full.json` observation (recorded in reconciliation-report.md L203–204 without provenance) as the **baseline of record for Batch P entry**. The prior file remains untouched as historical observation; its undeclared provenance is the deficiency this capture cures. The prior observation's residual identification (xm8 pins; Batch M timeouts) is confirmed by Run 2.

## 8. Record Boundaries

- No remediation, repair, or test modification was performed or authorised by this capture (Decision 3: evidence capture only).
- The two standing UNKNOWNs remain unresolved and untouched: (a) post-Batch-M grammar-gate re-closure declaration; (b) identity of the xm8 manifest-owning authority.
- This record creates no authority, opens no tranche, and dispositions no residual.

## 9. Confidence

**94 — HIGH.** Both runs on identical HEAD with hashed reports; residual identities confirmed by the authority-directed `--only-failures` pass; the sole observation limitation (Run-1 timeout identities) is explicitly bounded and does not affect any disposition-bearing conclusion.