# W2-M2-D6 — Milestone Acceptance Report and W2-M3 Recommendation (NOT RELEASED)

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` · **Milestone:** `W2-M2`
**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01` (ISSUED, recorded `fae9bdb0`)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22 · **Baseline HEAD at entry:** `fae9bdb0`
**Acceptance rule (commission §5):** W2-M2 may be accepted GREEN only when all 12 gates have evidenced PASS dispositions and no unexplained regression or unauthorised protected-surface change remains.

---

## 1. Acceptance-criteria disposition (AC-01..AC-12)

| AC | Requirement | Disposition | Evidence |
|---|---|---|---|
| AC-01 | Existing WS-4 `ParallelCoordinator` reused; no new scheduler/executor; fan-out bounded with explicit over-limit disposition | **GREEN** | D2 §2 — single `join(participants, strategy="all", deterministic=True)` invocation, identical to canonical WS-4 loci; `parallel_coordinator.py` 0-line diff; pool bound = one worker per routed member; D01/D02 evidence the accepted WS6-A ceiling contract (typed refusal above `max_cluster_fanout` before dispatch, boundary exactly-equal executes) |
| AC-02 | W2-M1 cognition/config, member identity, version, Registry binding, provenance preserved through concurrent execution | **GREEN** | D2 §5 — identity/IR prepared pre-dispatch in the parent thread; `_route_personas` W2-M1 code unchanged; G05 + I05 + C04 evidence |
| AC-03 | Worker contexts isolated; no unsafe shared mutation; deterministic identity allocation | **GREEN** | D2 §1.2 (`_isolate_context`, `_share_memory_backend`, `_fork_persona_executor`, `_apply_member_state`); hazards H1–H6 resolved (D1 §2.6); C03, C04, D07(b) evidence; parent mutation single-threaded post-join |
| AC-04 | Stable post-join member-key ordering; `first_non_empty` preserved; no first-completed-wins; no implicit consensus | **GREEN** | D2 §4 — projection in sorted/authored order; `_arbitrate` remains sole selector; G02/G03/G04, C01, C02, C08, I04 evidence |
| AC-05 | Sequential-vs-parallel semantic equivalence; byte-equal stable fields; explicit variable-metadata classification | **GREEN** | D3 §3 — sequential oracle comparisons G01–G06/C01/C02/C08; complete non-silent allowlist (error-snapshot logs, backend call order, completion order); I01 barrier proof of actual overlap |
| AC-06 | Deadline/timeout/partial/cancellation/bounded-drain per existing coordinator contracts; no blind retry of uncertain effects | **GREEN** | D4 §1–§5 — no deadlines invented on the managed path; C05 (both drain contracts), C06 (bounded drain), C07 (late effect reported, not retried), D07(a) loud invalid-option refusal; outcome-unknown typed projection |
| AC-07 | WS-7 canonical errors, governance refusal precedence, accepted-output attribution, zero-call replay preserved | **GREEN** | D4 §6 — WS-7 M1–M4 178 passed; D05/D06 refusal/failure attribution; I03 journal integrity + zero reinvocation; no retry path added |
| AC-08 | Real managed-path integration + dark concurrency/limit/failure cases; no fake ClusterExecutor in flagship test | **GREEN** | D3 §1 I01–I05 (real Scena→Cluster→Persona→Registry→provider; I01 barrier proves actual overlap); D01–D07 dark cases; no fake executor substitution anywhere in the route |
| AC-09 | x140/x141, XM8/M7/parser pins, reserved-word 118, certified surfaces, pauses, FCQR preserved; no plugin/tool or CLE creep | **GREEN** | D5 §4 ledger — all unchanged; freeze suites pass; CLE NOT STARTED; Pause #12 binding |
| AC-10 | Complete regression ledger; exact totals; standing vs new failures; full-suite run/deferral justified; no unexplained drift | **GREEN** | D5 §1–§5 — 1,326 passed + 76 subtests; 3 failed = exactly C-1/C-2/C-3; zero new failures/skips; full-unit deferral with programme-close trigger; two honest reconciliation notes recorded (D5 §3) |
| AC-11 | Local-only commits; exact per-path staging; scratch preserved; no remote push; rollback evidence | **GREEN** | D7 §3–§5 — explicit per-path `git add`, never `-A`; 17 scratch entries preserved; no push; single-file product rollback |
| AC-12 | Milestone return GREEN/AMBER/RED; W2-M3/M4 and WS-2 closure NOT RELEASED; STOP at Authority review | **GREEN** | This report §1/§3; D7 §6 stop boundary |

**Milestone disposition: W2-M2 GREEN.** All 12 gates evidenced PASS; no unexplained regression; no unauthorised protected-surface change. No undisclosed behaviour change exists: the disclosed concurrent-abort adjudication (D2 §3, D4 §7) is an honest recorded difference, not a hidden one.

## 2. Known limitations (carried, honest)

1. **Managed path is deadline-free.** No participant deadlines are handed to the coordinator on the managed cluster path (none existed sequentially; inventing them would be semantics creep). Timeout/drain behaviour is inherited from the coordinator's accepted contracts and exercised there (C05–C07), not through managed-path config.
2. **No numeric fan-out ceiling exists on the managed cluster path.** The accepted ceiling contract lives at the WS6-A stage boundary (`RuntimeCeilings.max_cluster_fanout` → `runtime_ceilings.cluster_fanout_exceeded` refusal before dispatch); the coordinator pool bound (one worker per member) is the W2-M2 disposition of record (D1 §2.4). No ceiling number was invented into config.
3. **Concurrent-abort attribution difference (adjudicated, D2 §3/D4 §7):** on an unexpected-exception abort, concurrently dispatched later members may have executed before the post-join re-raise; their effects are real and not attributed — identical raise semantics to sequential, honest dispatch difference, surfaced rather than hidden.
4. **Error `context_snapshot.logs` divergence under concurrency** is the recorded isolation consequence (AC-05 allowlist item 1); error identity/type/member attribution remain byte-stable.
5. **Regression posture:** targeted sweep with full-unit deferral; the WS-2 programme-close reconciliation must determine and execute the required full-suite run (D5 §1 trigger). W2-M1's D5 "225" WS6-A/B/C aggregate appears over-counted (today's authoritative per-file count 210 + 2 standing); correction recorded in D5 §3 without rewriting history.
6. **Cluster communication, strategy/weight metadata, final integration** remain out of scope (W2-M3/M4, INC-5 behind CLE AR-02/AR-03).

## 3. W2-M3 recommendation (NOT RELEASED)

**Recommendation:** W2-M3 (strategy/weight metadata on the managed cluster path) is technically unblocked by W2-M2 but **release remains a separate Authority act**. If released, recommended sequencing: (1) Authority accepts the W2-M2 return; (2) confirm no interplay with pending post-WS-3 test-estate triage; (3) issue a bounded W2-M3 commission with the same four-stage structure and explicit strategy/weight vocabulary sourced from existing authored declarations (no invented semantics). **Nothing in this report releases W2-M3/M4, INC-5, CLE, ECOS-J, RC work or WS-2 closure.**

## 4. Programme posture after W2-M2

- WS-2: IN EXECUTION (W2-M1 ACCEPTED `86d19028`; W2-M2 complete, pending Authority acceptance); W2-M3/M4 NOT RELEASED.
- WS-LE: CLOSED / GREEN WITH CARRIED QUALIFICATIONS (unchanged; C-1..C-9 carried).
- CLE: OPEN / DESIGNED / RATIFIED / NOT STARTED (unchanged, not activated).
- MVP-ER-01: open; WS-8..WS-11 not started; WS-2 closure and programme acceptance remain reserved to Authority.

— W2-M2-D6 END —
