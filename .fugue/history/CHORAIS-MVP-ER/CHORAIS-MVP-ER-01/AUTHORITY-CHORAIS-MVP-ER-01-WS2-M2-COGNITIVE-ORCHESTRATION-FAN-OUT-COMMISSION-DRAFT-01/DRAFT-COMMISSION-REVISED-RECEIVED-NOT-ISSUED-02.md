# W2-M2 IMPLEMENTATION COMMISSION — REVISED DRAFT RECEIVED FROM AUTHORITY — NOT ISSUED

**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2` (Cognitive Orchestration Realisation, D-REG-1 adjudicated) · **Milestone:** `W2-M2` (bounded managed-path fan-out)
**Authority:** `figurativelycthulhu` · **Executor for recording:** Zed (FM-M7 Fugue-Fast) · **Date recorded:** 2026-12-22
**Status:** **REVISED DRAFT — DRAFT FOR AUTHORITY ISSUANCE / NOT ISSUED / NOT EXECUTED**

Recording basis: this is the Authority's revised and expanded draft delivery, superseding (by dated record, not by rewriting) the first draft recorded at `DRAFT-COMMISSION-RECEIVED-NOT-ISSUED-01.md` in this directory. Unlike the first draft, this delivery carries the **official instrument ID `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01`** and the full acceptance-gate text (AC-01..AC-12) plus a companion test matrix. However, the instrument text is **self-labelled "Status: DRAFT FOR AUTHORITY ISSUANCE"** with a "**Proposed** disposition", and the test matrix is signed "for **proposed** test-matrix direction"; the commission's own §7 states "**Record this commission verbatim only after issuance**". Under the binding discipline (Zed does not self-issue; W2-M1-A8 released no milestone; the preceding draft is recorded NOT ISSUED), this delivery is recorded as a **REVISED DRAFT**, the official instrument ID is treated as **reserved pending issuance**, and **no W2-M2 work (including W2-M2.0 entry/design work) is performed under this record**. On formal issuance, the instrument will be recorded verbatim at its own history directory `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01/` and execution will begin under its entry gate.

---

## Revised draft text (verbatim as delivered)

# AUTHORITY COMMISSION — WS-2 W2-M2 BOUNDED MANAGED-PATH FAN-OUT

**Instrument:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01`  
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** `WS-2 Cognitive Orchestration Realisation`  
**Authority:** `figurativelycthulhu` · **Executor:** Zed (FM-M7 Fugue-Fast)  
**Status:** DRAFT FOR AUTHORITY ISSUANCE  
**Proposed disposition:** **AUTHORISE W2-M2 ONLY, SUBJECT TO VERIFIED W2-M1 ACCEPTANCE AND ENTRY BASELINE; STOP AT MILESTONE RETURN**

## 1. Entry authority and purpose

W2-M1 implemented managed-path cognition/config preservation and real cluster-stage execution (implementation commit `7464cc1a`, D7 evidence `eb30fe4c`). The W2-M1 return reported AC-01..AC-10 GREEN, targeted regression **1,128 passed + 62 subtests, 3 attributed failures**, no new failures or unexplained drift. The three failures remain M7 exempt-surface digest, persona M7 pin and DS18 stale XM8 constant. Its disclosed `AssemblyNodeError(node_id, reason)` correction is accepted as on-path fail-closed typed-error remediation, not a new error policy.

**Entry gate:** Verify that a separate signed/recorded W2-M1 Authority acceptance exists before any W2-M2 product edit. The preceding review recommended acceptance but must not be mistaken for a recorded instrument unless verified. If missing, prepare/record the W2-M1 acceptance disposition under the governing Fugue procedure **only if separately authorised**; otherwise STOP and return the missing gate. Verify current HEAD, branch, W2-M1 implementation/evidence ancestry, current x140/x141 API freeze, protected surfaces, standing pauses and scratch.

**Purpose:** Replace sequential managed-cluster member fan-out with **bounded parallel execution through the already accepted WS-4 `ParallelCoordinator`**, while retaining deterministic, attributable post-join results and existing `first_non_empty` arbitration. This is managed-path cognitive orchestration, not a new language, consensus engine, scheduler or distributed Mesh capability.

## 2. Bounded implementation contract

### M2-A — Existing coordinator reuse

- Trace the current `chorais/runtime/cluster_executor.py` member loop, `ParallelCoordinator` public API, runtime ceilings and canonical-path join usage. Use existing coordinator and cancellation/deadline contracts, not a parallel executor of our own.
- Bound submitted work by the **actual accepted runtime fan-out ceiling**; reject or explicitly disposition unsupported/over-limit requests under existing typed errors. Never silently launch unbounded work or increase the ceiling.
- Preserve selected persona/member identity, Registry binding, W2-M1 declared cognition/config, provider selection, invocation identity and per-member provenance. Allocate invocation/delegation identities deterministically **before dispatch** where the accepted contract requires it.
- Establish worker context isolation using existing sanctioned context-copy semantics. No concurrent mutation of a shared result map, mutable global state or execution journal without an already authorised synchronisation contract.

### M2-B — Deterministic result projection

- Member execution completion order may be nondeterministic. Collect and project results in **stable member-key order**, preserving the pre-W2-M2 result schema, successful/failed member identities and attribution.
- Preserve `first_non_empty` selection semantics and the distinction between deterministic arbitration and WS6-C/D governed consensus. Do not silently substitute first-completed-wins or quorum-based authority.
- If exact byte equality of all metadata is not possible because concurrency legitimately changes operational timestamps/diagnostics, identify each permitted difference explicitly and freeze a **semantic equivalence projection**; never claim byte identity for fields that vary. Existing stable fields must remain byte-equal on fixed fixtures.
- Preserve accepted output and zero-call recorded replay semantics. Replay must not redispatch completed external effects.

### M2-C — Timeout, cancellation and partial completion

- Inherit the coordinator's existing deadline, `runtime.join.participant_timeout`, partial-timeout and deferred-cancellation-with-bounded-drain contracts. No newly invented cancellation semantics.
- Distinguish timeout (wait expired), cancellation request, accepted completion and outcome-unknown external effects. A timed-out provider invocation must not be blindly retried or reported as definitely unexecuted.
- Report per-member failure/timeout/partial completion through the existing canonical error/provenance channels, preserving WS-7 taxonomy and governance refusal precedence. Do not promote partial results to successful collective agreement.
- Explicitly document whether pending work continues during bounded drain and which accepted outputs remain valid. No new checkpoint/restart implementation (Pause #12).

## 3. Exclusions

- No W2-M3 strategy/weight metadata enhancement, W2-M4 final integration/closure, or INC-5 member-to-member communication.
- No plugin/tool/provider binding remediation, post-WS-3 triage, ECOS-J opening, RC-I11-1, RC-P4-1 or RC-WS5A-TOOL-BINDING-01 changes.
- No CLE `function`/`callback`/`event`/`signal`/`hook` or Mesh grammar, no new language semantics, NATOS migration, blueprint regeneration or distributed transport.
- No new executor/coordinator/scheduler/resolver/evaluator, no change to WS6-C/D agreement/quorum/arbitration authority, no unrestricted shared mutation, no speculative retries.
- No unapproved change to x140/x141 public signatures, XM8/M7/parser pins, reserved-word pin 118, certified surfaces or FCQR statuses. If a protected-surface change is required, **STOP before edit** and seek explicit Authority disposition.
- Pause #12 and all thirteen standing pauses remain binding. CLE `CHORD-LANGUAGE-EXTENSIONS` remains `OPEN / DESIGNED / RATIFIED / NOT STARTED`.

## 4. Execution sequence and checkpoints

**W2-M2.0 — Entry and design gate:** Inspect current HEAD, accepted W2-M1, coordinator/ceiling contracts and baseline tests. Produce a short concurrency design showing fan-out ceiling, context isolation, identity allocation, ordering, failure/timeout and rollback. STOP on any material contract mismatch before edits.

**W2-M2.1 — Bounded implementation:** Modify only existing managed-path runtime code necessary to invoke `ParallelCoordinator`; keep current public interfaces and output schema. Add focused golden/dark tests for fixed members, limit refusal, deterministic projection and identity preservation.

**W2-M2.2 — Failure and concurrency tests:** Exercise completion-order inversion, one slow member, timeout, cancellation/drain, mixed success/failure, empty results, duplicate/ambiguous members and governed refusal. Use controlled barriers/fakes for scheduling tests but at least one real managed Scena→Cluster→Persona→Registry→provider integration path; do not use a fake ClusterExecutor to mask the route.

**W2-M2.3 — Regression/preservation:** Run targeted touched-path and consumer suites (W2-M1, managed Scena, WS-4 coordinator, WS5, WS6-C/D, WS-7, x140/x141, Registry, chord-sanity/WS3 conformance as relevant). Determine the full-unit sweep obligation from the actual governing regression policy; if required, run it. Otherwise provide a written, evidence-based deferral with programme-close trigger. Attribute every failure and skip, including standing C-1..C-3, and do not re-pin tests to obtain GREEN.

At each checkpoint record exact scope, changed paths, tests and unexpected findings. Any unanticipated protected-surface, governance, duplicate-effect or replay conflict requires STOP and Authority review. No automatic W2-M3 progression.

## 5. W2-M2 acceptance gates

| Gate | Required evidence |
|---|---|
| **AC-01** | Existing WS-4 `ParallelCoordinator` reused; no new scheduler/executor; fan-out bounded by accepted runtime ceiling with explicit over-limit disposition. |
| **AC-02** | W2-M1 cognition/config, member identity, version, Registry binding and provenance preserved through concurrent execution. |
| **AC-03** | Worker contexts isolated; no unsafe shared mutation; deterministic invocation/member identity allocation evidenced. |
| **AC-04** | Stable post-join member-key ordering and existing `first_non_empty` selection preserved; no first-completed-wins or implicit consensus. |
| **AC-05** | Sequential-vs-parallel fixed-fixture outputs semantically equivalent, with byte-equal stable fields and explicitly classified nondeterministic operational metadata. |
| **AC-06** | Deadline, timeout, partial completion, cancellation and bounded drain follow existing coordinator contracts; no blind retry of uncertain effects. |
| **AC-07** | WS-7 canonical errors, governance refusal precedence, accepted-output attribution and zero-call replay preserved. |
| **AC-08** | Real managed-path integration plus dark concurrency/limit/failure cases pass; no fake ClusterExecutor substitution in flagship test. |
| **AC-09** | x140/x141, XM8/M7/parser pins, reserved-word 118, certified surfaces, pauses and FCQR statuses preserved; no plugin/tool/CLE scope creep. |
| **AC-10** | Complete regression ledger with exact totals, standing vs new failures, skips, drift attribution and justified full-suite run/deferral. |
| **AC-11** | Local-only commits, exact per-path staging, scratch preserved, no remote push; implementation diff and rollback evidence. |
| **AC-12** | Milestone return GREEN/AMBER/RED; W2-M3/M4 and WS-2 closure remain NOT RELEASED; explicit STOP at Authority review. |

## 6. Required deliverables

**W2-M2-D1:** Entry/contract inventory, concurrency design, baseline and blast-radius estimate.  
**W2-M2-D2:** Implementation diff, coordinator reuse, context/identity and deterministic merge trace.  
**W2-M2-D3:** Golden/dark/real-route integration evidence, including completion-order inversion and ceiling tests.  
**W2-M2-D4:** Timeout/cancellation/partial-failure/uncertain-outcome and WS-7 provenance/replay evidence.  
**W2-M2-D5:** Regression, full-sweep decision, protected-surface and drift ledger.  
**W2-M2-D6:** AC-01..AC-12 acceptance report, known limitations, W2-M3 recommendation **NOT RELEASED**.  
**W2-M2-D7:** Fugue recording, exact paths/commits, rollback, scratch and no-push evidence.

## 7. Recording and STOP

Use governing Fugue agent skills and repository records, not a presumed CLI. Record this commission verbatim only after issuance; preserve historical W2-M1 evidence. Commit locally with explicit per-path staging; do not push. Return D1..D7 and AC-01..AC-12 with exact evidence. **STOP at Authority review** before any W2-M3 implementation, new communication primitive, or WS-2/MVP closure.

**Signed for proposed Authority commission:** `figurativelycthulhu`

---

W2-M2 Acceptance Gates: AC-01 through AC-12

The following gates are part of the bounded W2-M2 implementation commission and are mandatory for milestone acceptance.

AC-01: Coordinator Reuse and Bounded Fan-Out
Reuse the existing WS-4 ParallelCoordinator.
Introduce no new scheduler or executor.
Enforce the accepted runtime fan-out ceiling.
Reject or explicitly disposition over-limit requests.
AC-02: Cognition and Identity Preservation
Preserve W2-M1 cognition and configuration carriage.
Preserve member identity, version and Registry binding.
Maintain provenance through concurrent execution.
AC-03: Worker Isolation and Deterministic Identity
Isolate worker execution contexts.
Prevent unsafe shared-state mutation.
Demonstrate deterministic member and invocation identity allocation.
AC-04: Deterministic Result Aggregation
Preserve stable member-key ordering after joining.
Retain existing first_non_empty arbitration semantics.
Prohibit first-completed-wins behaviour.
Do not introduce implicit consensus.
AC-05: Sequential and Parallel Equivalence
Demonstrate semantic equivalence using fixed fixtures.
Require byte-identical stable output fields.
Explicitly identify permissible nondeterministic operational metadata.
AC-06: Timeout, Cancellation and Partial Completion
Preserve existing deadline and timeout contracts.
Maintain deferred cancellation and bounded drain.
Distinguish timeout from uncertain external outcomes.
Prohibit blind retries of uncertain effects.
AC-07: WS-7 Governance, Provenance and Replay
Preserve canonical error taxonomy and identity.
Preserve governance refusal precedence.
Maintain accepted-output attribution.
Verify zero-call recorded replay.
AC-08: Real-Route Integration and Negative Testing
Demonstrate actual managed-path execution.
Include concurrency, ceiling and failure tests.
Verify completion-order inversion.
Do not substitute a fake ClusterExecutor in the flagship integration test.
AC-09: Protected-Surface and Scope Preservation
Preserve x140/x141 API surfaces.
Preserve XM8, M7 and parser pins.
Preserve reserved-word pin 118.
Preserve all standing pauses and FCQR statuses.
Introduce no plugin/tool or CLE scope expansion.
AC-10: Regression and Drift Evidence
Produce a complete regression ledger.
Report exact pass, failure, skip and subtest totals.
Distinguish standing attributed failures from new failures.
Justify execution or deferral of the full-unit regression.
Permit no unexplained drift.
AC-11: Repository and Recording Integrity
Record exact changed files and commits.
Use explicit per-path staging.
Preserve pre-existing scratch.
Make local commits only.
Perform no remote push.
Provide rollback evidence.
AC-12: Milestone Return and Authority STOP
Return an evidence-backed GREEN, AMBER or RED verdict.
Identify unresolved issues and carried qualifications.
Keep W2-M3, W2-M4 and WS-2 closure NOT RELEASED.
Stop at Authority review before further implementation.
Acceptance rule

W2-M2 may be accepted GREEN only when all 12 gates have evidenced PASS dispositions and no unexplained regression or unauthorised protected-surface change remains.

Any material conflict requires an explicit Authority disposition.

Authority: figurativelycthulhu

---

# WS-2 W2-M2 TEST MATRIX — BOUNDED MANAGED-PATH FAN-OUT

**Instrument companion:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01`  
**Authority:** `figurativelycthulhu` · **Executor:** Zed (FM-M7 Fugue-Fast)  
**Status:** DESIGN / ACCEPTANCE SPECIFICATION ONLY; NO TEST EXECUTION CLAIMED  
**Scope:** W2-M2 bounded parallel fan-out through existing WS-4 `ParallelCoordinator`; W2-M3/M4, CLE, tool/provider remediation excluded.

## 1. Method and fixtures

Use FM-M9 golden/dark/integration discipline with **deterministic controlled scheduling**, not sleep-based timing assertions. Preserve the pre-W2-M2 sequential implementation as an oracle via fixture outputs or an isolated baseline checkout, not by retaining a second production executor. Compare stable fields byte-for-byte and operational fields by explicitly declared semantic equivalence. Never normalize away member identity, outcome, error code, governance disposition, accepted-output identity or ordering required by the contract.

**Fixture groups:**
- **G** golden deterministic members: A/B/C with stable distinct keys, versioned registry declarations, declared cognition/config, distinct outputs; one empty output; one declared failure.
- **D** dark limits and invalid conditions: fan-out ceiling exceeded, duplicate/ambiguous members, missing binding, unsupported coordinator option, timeout, cancellation, provider failure and governance refusal.
- **I** real-route integration: managed `ScenaExecutor → ClusterExecutor → PersonaExecutor → Registry → provider`, no fake ClusterExecutor; mixed outcomes and replay.
- **C** concurrency schedules: barrier-controlled completion permutations, context-isolation probes, bounded-drain and in-flight effect uncertainty.
- **R** regression/preservation: W2-M1, WS-4, WS5, WS6-C/D, WS-7, x140/x141, Registry, chord-sanity/WS3.

Use the actual accepted ceiling and coordinator API discovered at entry; no invented fixed numeric ceiling. For deadline tests use an injectable clock/coordinator-approved control seam where available. If no deterministic time-control seam exists, record the gap and obtain approval for the smallest test-only approach rather than relying on flaky wall-clock sleeps.

## 2. Test case matrix

| ID | Class | Scenario and setup | Expected outcome / evidence | Gates |
|---|---|---|---|---|
| **G01** | Golden | One member, below ceiling | Same successful result/schema and identity as sequential baseline | AC-01,02,05 |
| **G02** | Golden | Three members A/B/C, distinct nonempty outputs | All members represented; stable key order; first_non_empty selects same member as sequential baseline | AC-02,04,05 |
| **G03** | Golden | First sorted member empty, second nonempty | Selection follows sorted-member semantics, not first completion | AC-04,05 |
| **G04** | Golden | All outputs empty | Same defined empty/no-selection disposition as baseline; no invented consensus | AC-04,05 |
| **G05** | Golden | Declared cognition/config and node override | W2-M1 fields preserved; precedence and version unchanged | AC-02,05 |
| **G06** | Golden | Member metadata and attribution | Stable fields byte-equal; declared variable fields documented and semantically compared | AC-02,05,07 |
| **D01** | Dark | Requested fan-out > actual runtime ceiling | Explicit typed over-limit disposition; no work launched beyond ceiling | AC-01,08 |
| **D02** | Dark | Ceiling boundary exactly equal to limit | Eligible work executes; no off-by-one rejection | AC-01,08 |
| **D03** | Dark | Duplicate member keys or ambiguous refs | Existing explicit rejection/identity rule preserved; no silent overwrite | AC-02,03,08 |
| **D04** | Dark | Missing/unresolvable registry target | Canonical typed failure, no fabricated member/result | AC-02,07,08 |
| **D05** | Dark | Governance denies one member before dispatch | Refusal precedence preserved; denied effect not invoked | AC-07,08 |
| **D06** | Dark | One member raises typed provider/persona failure | Failure attributable to correct member; no successful collective agreement fabricated | AC-06,07,08 |
| **D07** | Dark | Unsupported coordinator policy/invalid deadline | Loud canonical disposition; no silent fallback to unbounded execution | AC-01,06,08 |
| **C01** | Concurrency | B completes before A; A sorts first | Post-join output order and arbitration equal sequential oracle | AC-04,05,08 |
| **C02** | Concurrency | All 3! completion permutations for A/B/C | Stable fields invariant; only allowed operational metadata varies | AC-03,04,05 |
| **C03** | Concurrency | Workers attempt to mutate local context | Isolated worker state; no cross-member leakage | AC-03,08 |
| **C04** | Concurrency | Invocation/delegation IDs allocated under reversed completion | IDs stable per declared member independent of completion order | AC-02,03,07 |
| **C05** | Concurrency | Slow member reaches deadline; fast member completes | Existing timeout/partial classification and attributable accepted fast output | AC-06,07 |
| **C06** | Concurrency | Cancellation requested while member in flight | Existing deferred cancellation and bounded drain observed; no unbounded hang | AC-06,08 |
| **C07** | Concurrency | Provider effect may complete after timeout | Outcome not falsely labelled unexecuted; no blind retry; uncertainty surfaced | AC-06,07 |
| **C08** | Concurrency | Two members fail and one succeeds | Deterministic result projection, per-member failure metadata, existing arbitration policy | AC-04,06,07 |
| **I01** | Integration | Real managed Scena with declared versioned cluster and providers | Real route invokes all eligible members through Registry/provider, no fake ClusterExecutor | AC-02,08 |
| **I02** | Integration | Real route with one slow provider and one normal | Deadline/partial semantics and member attribution preserved | AC-06,07,08 |
| **I03** | Integration | Accepted-output journal + recorded replay | Recorded replay performs zero external reinvocations and reproduces accepted evidence | AC-07,08 |
| **I04** | Integration | WS6-C/D authored agreement route unaffected | No quorum/decision-authority or consensus regression | AC-04,07,09 |
| **I05** | Integration | Versioned declaration, node overrides and identity | W2-M1 cognition/config and binding precedence preserved end-to-end | AC-02,08 |
| **R01** | Regression | W2-M1 18-test suite and touched-path consumers | No new failures, all prior W2-M1 behaviour preserved | AC-02,08,10 |
| **R02** | Regression | WS-4 ParallelCoordinator tests | Existing deadline/cancellation/ceiling contract unchanged | AC-01,06,10 |
| **R03** | Regression | WS5/WS6-C/D/WS-7 targeted populations | Canonical error, agreement, journal, replay and provenance preserved | AC-07,09,10 |
| **R04** | Regression | x140/x141 freeze and protected-surface diff | No API/pin/certified-surface drift | AC-09,10 |
| **R05** | Regression | Registry, managed Scena and chord-sanity/WS3 corpora | No resolution, execution or language regression | AC-02,08,09,10 |
| **R06** | Regression | Full-unit suite obligation decision | Execute if required; otherwise documented valid deferral with programme-close trigger | AC-10 |
| **P01** | Preservation | Local commit, diff and scratch inventory | Exact paths and rollback; no push, no unrelated changes | AC-11 |
| **P02** | Preservation | Milestone evidence/STOP | AC-01..12 statused; W2-M3/M4 NOT RELEASED | AC-12 |

## 3. Required assertions and comparison contract

**Stable comparison fields:** member keys and sorted ordering; selected member under first_non_empty; output values for fixed deterministic providers; typed error code/type and originating member; declared identity/version/cognition/config; governance decision and accepted-output references where present. Compare byte-identically when their canonical serialisation is defined.

**Potentially variable fields:** wall-clock timestamps, duration, actual completion order, worker scheduling traces. Record an explicit allowlist with rationale and compare by semantics, not by deleting fields indiscriminately. An unexpected changed field is a test failure until adjudicated.

**Timeout and uncertainty:** Timeout means a wait elapsed, not that an external effect never happened. Verify no duplicate invocation caused by retry. A cancelled worker that completes during bounded drain must be reported according to the existing coordinator acceptance rule; never invent exactly-once guarantees.

**Concurrency proof:** Demonstrate actual overlap (controlled barrier or equivalent) while keeping tests bounded and repeatable. A serial implementation passing output-equivalence tests alone is insufficient for W2-M2 acceptance.

## 4. Gate-to-evidence coverage

| Gate | Minimum evidence |
|---|---|
| AC-01 | G01, D01, D02, D07, R02 |
| AC-02 | G02, G05, G06, C04, I01, I05, R01 |
| AC-03 | C02, C03, C04, controlled overlap proof |
| AC-04 | G02–G04, C01, C02, C08, I04 |
| AC-05 | G01–G06, C01, C02, sequential oracle and variable-field allowlist |
| AC-06 | D06, D07, C05–C08, I02, R02 |
| AC-07 | D05, D06, C04, C07, I03, I04, R03 |
| AC-08 | D01–D07, C01–C08, I01–I05, R01/R05 |
| AC-09 | I04, R03–R05, protected-surface ledger |
| AC-10 | R01–R06, exact test totals and attributed drift |
| AC-11 | P01, source/diff/rollback/scratch/no-push record |
| AC-12 | P02, complete acceptance report and STOP |

## 5. Regression population and standing qualifications

Baseline candidate populations from W2-M1: new 18-test suite; core touched-path 70; managed Scena 106; WS6-A/B/C 225; WS6-D 417 plus 14 subtests; WS-7 M1–M4 178; chord-sanity 23; WS3 FA–FD 42 plus 44 subtests; persona/cluster consumers 29; WS5 consumers 120 plus 4 subtests; x140/x141 freeze. W2-M1 targeted total was **1,128 passed + 62 subtests, 3 attributed failures**. These are *historical baselines*, not W2-M2 results. Actual W2-M2 populations and counts must be recorded at execution.

Standing attributed failures: C-1 M7 exempt-surface digest pin; C-2 persona M7 pin; C-3 DS18 stale XM8 manifest constant. No re-pin, skip or weakening to obtain GREEN. The LE-M5 full-unit baseline (11,913 passed / 3 failed / 12 skipped / 400 subtests) is not a substitute for W2-M2 evidence. Full-unit run/deferral must follow the governing regression policy, with an explicit future trigger if deferred.

## 6. Preservation and stop

No implementation beyond W2-M2, no new scheduler/coordinator/evaluator/resolver, no CLE language syntax or plugin/tool remediation. Preserve Pause #12 and all thirteen pauses; XM8 405/LOCKED digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; M7/parser pins `8602cb31`, `ab94d675`, `f1bf628f`, reserved-word pin 118; FCQR statuses; CLE `CHORD-LANGUAGE-EXTENSIONS` NOT STARTED. Local commits only, exact per-path staging, scratch preserved, no remote push.

**Return:** Per-case PASS/FAIL/SKIP, evidence location, gate coverage, exact regression ledger and GREEN/AMBER/RED recommendation. **STOP at Authority review.**

**Signed for proposed test-matrix direction:** `figurativelycthulhu`

---

## Recording notes

1. **Why this is a draft record, not an issuance record:** the instrument header reads "Status: DRAFT FOR AUTHORITY ISSUANCE", its disposition is "Proposed", the test matrix is signed "for proposed test-matrix direction", and §7 requires verbatim recording "only after issuance". The presence of the official instrument ID and the full gate/test-matrix text makes this the **finalised draft text**, but issuance (a signed, operative disposition releasing W2-M2 execution) remains a separate Authority act.
2. **No execution:** no W2-M2.0 entry/design work, no product edit, no test authoring and no regression run is performed under this record. Read-only verification performed at recording: HEAD `86d19028` on `main` (W2-M1 acceptance + first draft recorded); 16 pre-existing untracked scratch entries intact; `ParallelCoordinator` confirmed present at `chorais/runtime/parallel_coordinator.py:436` (existence check only — no API/ceiling analysis, which belongs to W2-M2.0 under the issued commission).
3. **Entry condition status:** verified recorded W2-M1 acceptance exists (`86d19028`) — satisfied. The commission's §1 entry-gate instruction (verify W2-M1 acceptance "only if separately authorised" otherwise STOP) is therefore not triggered; the outstanding gate is issuance itself.
4. **Supersession:** this record supersedes the *content currency* of `DRAFT-COMMISSION-RECEIVED-NOT-ISSUED-01.md` (which remains preserved verbatim as the first draft). Neither draft authorises W2-M2 work.
5. On formal issuance: record the instrument verbatim at `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01/`, update WS-2 current state (W2-M2 RELEASED / IN EXECUTION) by dated supersession, then execute W2-M2.0 onward under AC-01..AC-12 with deliverables W2-M2-D1..D7.

— W2-M2 REVISED DRAFT RECORD END —
