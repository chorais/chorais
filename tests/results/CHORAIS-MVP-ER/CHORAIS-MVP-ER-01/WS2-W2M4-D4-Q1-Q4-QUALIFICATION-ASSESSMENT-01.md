# W2-M4-D4 — Q1–Q4 Qualification Assessment and Disposition

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01` (ISSUED, operative) · Part I
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** WS-2 · **Milestone:** W2-M4
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Baseline:** HEAD `490a3cbf` · zero product edits in W2-M4 (D2 §3)

---

No qualification is silently discharged. Each receives an explicit disposition: DISCHARGED, CARRIED (successor-owned), or BLOCKER.

## Q1 — Standing regression failures C-1 / C-2 / C-3

**Status: CARRIED / ATTRIBUTED / NOT WAIVED — successor-owned; does not block closure-readiness.**

**Reproduction in the cumulative regression (M4-E full-unit run, D5 §1).** All three failures reproduce, with the same test identities of record (WSLE-M5 D13) and unchanged assertion signatures:

| ID | Test identity of record | Signature observed 2026-12-22 | Corrective destination |
|---|---|---|---|
| C-1 | `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_exempt_surfaces_byte_identical_to_post_m7_baseline` | `AssertionError: '4bc5e5d6b080fb8973583fcabd26cdd9dc6c34dd882b4c1cd703165a28a24971' != 'a283bce4b10d60fca1bb880bb95942efde4b052b285508e7590b3c674fb57d65'` (line 559) | Existing M7 / protected-surface reconciliation (WSLE closure handover C-1..C-4 carried-qualification ownership) |
| C-2 | `tests/unit/test_ws6c_m7_fix_native_format_correction.py::TestFixC08NoTransportOrGovernanceModification::test_persona_executor_amendment_recorded` | `AssertionError: 'f07bb2e6aa91bfff14f9bd7994c142aa75db56cadf3ffb986d08a8c984c034d8' != '12490bbe2b26517602e197556e3032fcd964138551715b94de3e9205f74be5c7'` (line 573; `persona_executor.py` digest vs pre-correction M7-FIX baseline) | Existing M7 / protected-surface reconciliation |
| C-3 | `tests/unit/test_ws6d_d5_multiround_deliberation.py::TestWs6dD5MultiroundDeliberation::test_ds18_xm8_manifest_unchanged` | `AssertionError: '43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b' != '88747390c108686517767b9acb4dd7ebb275208d5199b2fd05ed7e522e83d922'` (line 1045) — the **pinned LOCKED XM8 digest is the expected side**; the stale manifest constant remains the actual | Existing DS18 / XM8 reconciliation |

**Obligations met (Part I §1):** failures reproduced and attributed; signatures confirmed unchanged (same node IDs and assertion shapes as the WSLE-M5 records of record); standing pins and XM8 lock `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` preserved; no pin updated, no assertion weakened, no test repinned or skipped to obtain GREEN (zero test-file edits in W2-M4); both corrective destinations are existing recorded reconciliation tracks, named in the successor register (D6). Carriage conditions of Part I §1 are satisfied: demonstrably unchanged, fully attributed, explicitly successor-owned.

## Q2 — Deadline-free managed execution (M4-C assessment)

**Status: CARRIED to a designated runtime-policy successor concern — no correction implemented; does not block closure-readiness.**

**Assessment facts:**

- Managed-path participants are dispatched with `deadline_s=None` (`cluster_executor.py` L375; recorded design decision: "No deadlines are handed to the coordinator on the managed path (no invented cancellation vocabulary); every participant is terminal at the join barrier" — L352 comment, W2-M2-D1/D2).
- The WS-4 `ParallelCoordinator.join` contract accepts optional `timeout_mode` / `scope_deadline_s` / `participant_deadline_s` (`parallel_coordinator.py` L458) — the timeout and bounded-drain contracts **exist but are optional and unused on the managed path**; the coordinator file is 0-line across the cumulative diff.
- The accepted runtime ceiling (`admissibility.py` L61 `max_cluster_fanout: int = 50`) bounds fan-out **size**, not **time** — it is not a deadline source.

**Determination (M4-C):** **no existing accepted deadline source exists on the managed path.** The M4-C minimal-correction branch ("where an existing accepted deadline source can be propagated without creating new policy") is therefore unavailable — supplying a deadline would require inventing a timeout value and effective cancellation policy, which Part I §2 and §9 forbid ("Do not invent timeout values or silently impose new cancellation policy").

**Disposition:** carry to an explicitly designated **runtime-policy successor concern** (register entry D6-SR-2). Closure-readiness impact: **does not block** — the deadline-free behaviour is accurately represented (matrix C06), the bounded-drain contracts remain available through the unchanged coordinator, dispatch size is bounded by the accepted ceiling, and outcome-unknown projection covers the wait-expiry seam should a future deadline policy be adopted. Recorded limitation, not a defect.

## Q3 — Deferred full-unit regression (M4-E)

**Status: DISCHARGED by execution.**

The mandatory cumulative full-unit regression was executed per Part I §3 (no further targeted-only deferral; populations not treated as interchangeable):

- **Command of record:** `.venv/bin/python -m pytest tests/unit -q -p no:warnings` (governing command per WSLE-M5 D12)
- **Environment:** Python 3.12.13 (`.venv/bin/python`), pytest 9.2.0, macOS, branch `main`, HEAD `490a3cbf`
- **Execution window:** started 2026-12-22 13:51:01 +0000, completed 13:59:55 +0000 (duration 534.39s)
- **Result: 11,981 passed / 3 failed / 12 skipped / 412 subtests passed**
- **Reconciliation vs the LE-M5 full-unit baseline (11,913 / 3 / 12 / 400):** +68 passed = exactly the three new WS-2 suites (+18 W2-M1, +26 W2-M2, +24 W2-M3); +12 subtests = exactly the new WS-2 subtests (+6 W2-M2, +6 W2-M3); the 3 failures are exactly the standing attributed C-1/C-2/C-3 with unchanged signatures (Q1 above); 12 skipped = the unchanged standing skip population (the three new suites contribute zero skips; collection differs from LE-M5 by exactly the three new suites). **Zero new failures; zero unexplained drift; zero collection drift.** No test was weakened, excluded or repinned.

Full ledger with raw-output preservation: D5 §1 (`WS2-W2M4-FIXTURES/full-unit-run-01.txt`). Q3 is discharged **by evidence**, not by waiver.

## Q4 — Concurrent-abort attribution (M4-D assessment)

**Status: CARRIED as an explicit execution-attribution limitation → designated successor concern (D6-SR-1) — no correction implemented; does not block closure-readiness, and must remain visible through any WS-2 closure.**

**Reproduced scenario and characterisation.** Under concurrent managed fan-out, the post-join abort path is real and exercised: the join collects all participants; the sorted-first `unexpected`/`coordinator_aborted` member triggers the abort re-raise (`cluster_executor.py` L392–401) **after** members that completed before it in sorted order have had their fork state, logs and results merged through the cutoff. Effect-state classes are truthfully distinguished by the existing contracts:

| State | Existing contract behaviour |
|---|---|
| Member completed successfully | Result projected in sorted member order; merged state/logs applied (C08 mixed-failure projection) |
| Member typed-failed | Attributed to the correct member (`failed_personas`); no fabricated collective agreement (D06) |
| Coordinator-converted abort | Loud `ClusterExecutionError` reconstruction via `_coordinator_abort_error` — never swallowed |
| Outcome-unknown (`timeout`/`abandoned`/`refused`) | Typed `PersonaExecutionError "no accepted outcome … (outcome-unknown, not retried)"` (L422–430) — never labelled definitely-unexecuted, never retried, never fabricated as success (C08/C09) |

**Verification against the Part I §4 obligations:**

- Completed or potentially completed effects are **never represented as unexecuted** — the outcome-unknown classification exists precisely so a wait expiry is never mistaken for a non-effect (C08).
- Uncertain effects are **never blindly retried** — the projection is terminal; C07 asserts exactly one invocation (C09).
- WS-7 attribution, journal and replay guarantees are **compatible** — per-invocation journal writes and replay reads are 0-line across the cumulative diff; no result of W2-M4 integration contradicts them (D2 §2, I04/I05).

**Determination:** truthful attribution within the existing contracts is preserved; **no accepted contract is violated**, so the M4-D minimal-correction branch does not trigger. The residual gap is an inherent property of effect-completion-vs-abort ordering in the absence of an effect journal: fail-closed propagation is **not proof that no external effects occurred** — a participant effect may have completed, or be completing under bounded drain, before an abort surfaces in post-join processing. Remediation of that gap (effect-journal architecture, automatic retries, new cancellation policy, durable state or new replay vocabulary) is explicitly excluded by Part I §4 and requires separate Authority approval.

**Disposition:** CARRIED, explicitly documented here and in D7; successor register entry **D6-SR-1 "managed-runtime execution-attribution corrective concern"** (separately governed, NOT activated by naming). The concern was introduced by the accepted W2-M2 concurrency design and remains unchanged by W2-M3 (pre-dispatch rejections add no new uncertain-outcome channel) and W2-M4 (zero product edits).

## Disposition summary

| Qualification | Disposition | Blocks WS-2 closure-readiness? |
|---|---|---|
| Q1 (C-1/C-2/C-3) | CARRIED / ATTRIBUTED / NOT WAIVED — existing successor destinations | No — carried qualifications with explicit ownership (Part I §1 treatment satisfied) |
| Q2 (deadline-free) | CARRIED — runtime-policy successor (D6-SR-2) | No — recorded limitation, accurately represented, no fabricated policy |
| Q3 (full-unit deferral) | **DISCHARGED** by mandatory execution (D5 §1) | — (obligation met) |
| Q4 (concurrent-abort attribution) | CARRIED — managed-runtime execution-attribution successor (D6-SR-1) | No — documented limitation, no contract violated, remediation separately governed |

— W2-M4-D4 END —
