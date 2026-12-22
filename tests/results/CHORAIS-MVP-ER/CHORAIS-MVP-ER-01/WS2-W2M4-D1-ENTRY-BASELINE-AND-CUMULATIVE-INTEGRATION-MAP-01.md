# W2-M4-D1 — Entry Baseline and Cumulative Integration Map

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M4-FINAL-INTEGRATION-REGRESSION-AND-CLOSURE-READINESS-COMMISSION-01` (ISSUED, operative)
**Programme:** `CHORAIS-MVP-ER-01` · **Workstream:** WS-2 (Cognitive Orchestration Realisation) · **Milestone:** W2-M4 (Final Integration, Cumulative Regression and Closure Readiness)
**Executor:** Zed (FM-M7 Fugue-Fast) · **Date:** 2026-12-22
**Entry HEAD:** `490a3cbf` on `main` (recording commit; W2-M3 evidence `da1d3e68` and implementation `def055ba` in direct ancestry) — LOCAL commit only, NO remote push

---

## 1. Entry verification (commission §1.1)

| Entry condition | Verified |
|---|---|
| W2-M1 accepted | YES — Authority acceptance recorded at `86d19028` (acceptance record `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M1-COGNITIVE-ORCHESTRATION-IMPLEMENTATION-COMMISSION-01/W2-M1-AUTHORITY-ACCEPTANCE-RECORDED-01.md`); GREEN with attributed qualifications |
| W2-M2 accepted with Q1..Q4 | YES — recorded at `110d67bc` (`AUTHORITY-CHORAIS-MVP-ER-01-WS2-M2-BOUNDED-MANAGED-FANOUT-IMPLEMENTATION-COMMISSION-01/W2-M2-AUTHORITY-ACCEPTANCE-RECORDED-01.md`); GREEN WITH RECORDED QUALIFICATIONS; references `fae9bdb0`/`e9df591b`/`dc93d325` |
| W2-M3 accepted | YES — disposition "GREEN / ACCEPT W2-M3 WITH CARRIED QUALIFICATIONS / AUTHORISE W2-M4 COMMISSION PREPARATION" recorded verbatim at `AUTHORITY-CHORAIS-MVP-ER-01-WS2-M3-STRATEGY-AND-WEIGHT-METADATA-IMPLEMENTATION-COMMISSION-01/W2-M3-AUTHORITY-ACCEPTANCE-RECORDED-01.md`; AC-01..AC-14 14/14 GREEN; 28/28 matrix dispositioned; regression 1,350 passed + 82 subtests, exactly C-1/C-2/C-3 |
| W2-M3 implementation commit `def055ba` | YES — in direct ancestry; 14 files +1262/−1; product delta exactly 3 runtime files +107/−0 |
| W2-M3 evidence commit `da1d3e68` | YES — in direct ancestry (D7 recording evidence committed alone) |
| Current HEAD / branch / tracked tree | `490a3cbf` on `main`; tracked tree CLEAN (0 modified); 17 pre-existing untracked scratch entries preserved untouched |
| Protected-surface membership | XM8 LOCKED 405 members digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b`; parser pins `8602cb31`/`ab94d675`/`f1bf628f`; reserved-word pin 118; M7 pins; x140/x141 frozen API contracts; FCQR R-31/R-32 OPEN/DEFERRED; thirteen standing pauses incl. Pause #12; WS6-C/D semantics; WS-7 canonical identity/attribution/journal/replay; CLE `CHORD-LANGUAGE-EXTENSIONS` OPEN / DESIGNED / RATIFIED / NOT STARTED — ALL unchanged |
| Regression baselines | Predecessor targeted baseline 1,350 passed + 82 subtests, 3 standing attributed failures C-1/C-2/C-3, zero new/drift (W2-M3 D5). LE-M5 full-unit baseline 11,913 passed / 3 failed / 12 skipped / 400 subtests (`WSLE-M5-FINAL-INTEGRATION-AND-CLOSURE-READINESS-REPORT-01.md`, D12) — DIFFERENT population, recorded for reconciliation not substitution |
| Scratch entries | 17 pre-existing untracked scratch entries verified present at W2-M4.0 entry (BLOCK-FIXTURES/, WSLE-M2/M3/M4/M5-FIXTURES/, sky_blue.chord.txt, MVP-R2-FIXTURES/work/, WS2-ALL/W2M1/W2M2-ALL-EVIDENCE-DELIVERABLES.md, WS7-M6-FIXTURES/ files+verify/+work/) |

**Entry gate: PASSED — no binding entry condition materially conflicts with the recorded evidence. Proceeding per the operative commission.**

## 2. Cumulative product-diff inventory (W2-M1 + W2-M2 + W2-M3)

Cumulative runtime delta from the W2-M1 entry baseline `4a4ff049` to the W2-M3 implementation commit `def055ba`:

```
git diff --stat 4a4ff049..def055ba -- chorais/
 chorais/runtime/assembly_executor.py | 101 ++++++++-
 chorais/runtime/cluster_executor.py  | 640 +++++++++++++++++++++++++++++++++++++++++++++++++++++--
 chorais/runtime/scena_executor.py    | 196 ++++++++++++++--
 3 files changed, 889 insertions(+), 48 deletions(-)
```

| File | W2-M1 | W2-M2 | W2-M3 | Cumulative role |
|---|---|---|---|---|
| `chorais/runtime/cluster_executor.py` | cognition carriage in `_route_personas` (Registry-route PersonaIR cognition; additive `persona_ids` harvest) | sequential loop → `_execute_members` via existing WS-4 `ParallelCoordinator` (`join(participants, strategy="all", deterministic=True)`, `deadline_s=None`), private helpers only, post-join sorted-order projection, `_arbitrate` sole selector | `_declared_metadata_disposition` PRE-DISPATCH admission gate + `_value_ir_to_plain` renderer + `declared_weights` in arbitration metadata (+81) | Managed-path cognitive orchestration core |
| `chorais/runtime/assembly_executor.py` | `_build_persona_ir`/`_build_cluster_ir` declared cognition carriage with accepted precedence | none | `_build_cluster_ir` carries declared `strategy`/`weights` into `ClusterIR.cognition` via `setdefault` (+11) | Declaration → IR carriage |
| `chorais/runtime/scena_executor.py` | stage dispatch resolves declared targets (`Name@Version` exact; bare name via exactly one version; ambiguous/unresolvable → typed failures) | none | same strategy/weights carriage in the stage-cluster resolver (+15) | Managed Scena dispatch |

**NO CHANGE REQUIRED surfaces (verified 0-line across the cumulative diff):** `chorais/runtime/parallel_coordinator.py` (WS-4 coordinator reused unchanged — confirmed 0-line in `4a4ff049..def055ba`); `_arbitrate` / first_non_empty selection path; WS6-C governed agreement; WS6-D consensus; accepted-output journal + WS-7 M6 replay machinery. No new module, scheduler, executor, engine, evaluator, resolver, grammar or IR schema anywhere in the cumulative diff. No fixture/manifest/pin change. Public signatures unchanged.

## 3. Contract and dependency map (cumulative integration topology)

```
managed Scena dispatch (scena_executor.py)
  └─ stage-cluster resolver: declared targets Name@Version / bare-name-unique
       · declared strategy/weights carriage into ClusterIR.cognition (W2-M3, setdefault;
         declared cognition wins collision; absence fabricates nothing)
  └─ cluster stage → AssemblyExecutor._build_cluster_ir
       · declared cognition carriage with precedence node config > payload top-level
         binding > payload config block (W2-M1)
       · declared strategy/weights carriage (W2-M3)
  └─ ClusterExecutor.execute
       · PRE-DISPATCH admission disposition (W2-M3): unsupported declared strategy →
         typed ClusterRoutingError; malformed weights → typed failure; ZERO effects
       · _route_personas: Registry resolution → PersonaIR cognition carriage (W2-M1);
         declared cognition/config precedence preserved
       · member fan-out: existing WS-4 ParallelCoordinator
         join(participants, strategy="all", deterministic=True), deadline_s=None (W2-M2)
         − worker context isolation (sanctioned context-copy fork, loud unsafe-context refusal)
         − deterministic pre-dispatch member identity (authored_order)
         − outcome mapping: accepted / typed member failure / timeout / outcome-unknown
           (never labelled unexecuted, never retried, never fabricated)
       · post-join: deterministic sorted-member-order projection; _arbitrate sole
         first_non_empty selector; declared_weights preserved in arbitration metadata (W2-M3);
         sequential abort reproduced by post-join re-raise
  └─ PersonaExecutor → Registry binding → provider invocation
       · WS-7 canonical typed failures, identity, attribution, accepted-output journal,
         zero-call recorded replay (unchanged, 0-line)
```

Dependencies exercised unchanged: Registry version resolution; `merge_cognition_and_config` precedence semantics; WS6-A `runtime_ceilings.cluster_fanout_exceeded` ceiling contract upstream at the stage boundary; WS6-C/D authority; WS-7 journal/replay.

## 4. Qualification register (carried into W2-M4)

| ID | Qualification | Status at entry | W2-M4 treatment per Part I |
|---|---|---|---|
| W2-M2-Q1 | C-1 (M7 exempt-surface digest pin), C-2 (persona M7 pin), C-3 (DS18 stale XM8 manifest constant) — digest-mismatch signatures vs the LOCKED XM8 digest `43060214c39924d6334d220b506eba4db6db2ffcbcfc95a60b4f770c521daa1b` | OPEN / ATTRIBUTED / NOT WAIVED | Reproduce and attribute in the cumulative regression; confirm unchanged signatures; preserve pins/XM8 lock; route to existing destinations (M7 reconciliation; DS18/XM8 reconciliation). Never update pins or weaken assertions |
| W2-M2-Q2 | Deadline-free managed execution — participants carry `deadline_s=None`; coordinator timeout/bounded-drain contracts exist but the managed path supplies no execution deadline | OPEN / ACCEPTED M2 LIMITATION | Assessment and disposition only (M4-C): determine whether an existing accepted deadline source can be supplied without new policy; default carry to a designated runtime-policy successor; no fabricated timeouts |
| W2-M2-Q3 | Deferred full-unit regression | OPEN / MANDATORY W2-M4 OBLIGATION | Mandatory cumulative full-unit regression this milestone (M4-E, AC-12); no further targeted-only deferral |
| W2-M2-Q4 | Concurrent-abort attribution — a participant may complete an external effect before another participant's failure surfaces in post-join processing; fail-closed propagation ≠ proof that no effects occurred | OPEN / EXECUTION-ATTRIBUTION CONCERN | Assessment and closure-readiness determination (M4-D, AC-10); truthful attribution within existing contracts; default successor = managed-runtime execution-attribution corrective concern; minimal in-contract correction only |

W2-M3's pre-dispatch rejection paths introduce no new uncertain-outcome channel (all rejection paths assert zero provider invocations). No qualification is silently discharged by W2-M4.

## 5. Protected-surface impact assessment

Planned W2-M4 footprint: **verification and disposition only; zero product edits expected** (binding principle: close the evidence gaps before expanding the implementation; record NO CHANGE REQUIRED where the accepted implementation already satisfies a requirement).

| Surface | Impact planned |
|---|---|
| XM8 manifest / 405 members / LOCKED digest | NONE — read-only verification via standing C-3 signature reproduction |
| Parser pins 8602cb31/ab94d675/f1bf628f; reserved-word 118; M7 pins | NONE — signatures verified unchanged via C-1/C-2 reproduction |
| x140/x141 frozen API contracts | NONE — freeze suites executed, no signature change |
| `parallel_coordinator.py`, `_arbitrate`, WS6-C/D | NONE — 0-line diff target maintained; any necessary change = STOP per §9 |
| WS-7 canonical errors / journal / replay | NONE — regression + replay evidence only |
| Thirteen standing pauses incl. Pause #12 | NONE — binding, no new checkpoint/restart implementation |
| FCQR R-31/R-32 | NONE — standing OPEN/DEFERRED dispositions preserved |
| CLE | NONE — OPEN / DESIGNED / RATIFIED / NOT STARTED |

If any verification reveals a defect requiring a product change, M4-B's eight conditions gate it; a protected-surface change or new policy → STOP before edit per §9.

## 6. Test execution plan (for M4.1–M4.3, AC-01..AC-16 and the 36-case matrix)

**Evidence-reuse basis:** the accepted W2-M1, W2-M2 and W2-M3 suites already directly evidence the large majority of the 36 mandatory cases (substitution permitted where equivalent existing evidence directly establishes the requirement). Genuinely missing or substitution-requiring cases are dispositioned explicitly in D2–D4.

| Population | Command (targeted) | Prior result (predecessor baseline) | Matrix cases served |
|---|---|---|---|
| W2-M1 suite | `pytest tests/unit/test_ws2_w2m1_cognition_carriage.py -q` | 18 passed | G01/G03 cognition, D01/D02, I01/I05 analogues |
| W2-M2 suite | `pytest tests/unit/test_ws2_w2m2_fanout.py -q` | 26 passed + 6 subtests | C01–C05/C08/C09-style overlap, ceiling D01/D02, drain, journal I05 |
| W2-M3 suite | `pytest tests/unit/test_ws2_w2m3_metadata.py -q` | 24 passed + 6 subtests | G04/G05 weights, D03/D04/D05/D06/D07, C01–C04, I02/I03 |
| Touched-path consumers | cluster_executor, ws4_parallel_coordinator, ws6a + assembly/execution/runtime-context/x4112/ir-builder populations | 126+6 and 82 | R01/R02 support, AC-02/AC-03 |
| WS6-B/C/D + WS5 + WS-7 | ws6b; test_ws6c_{alias_binding, emr_collective_replay, governed_agreement, m7_fix_native_format_correction, member_resolution_table, r28_multiple_outputs}; 11× test_ws6d_*; ws5a/ws5b + test_ws5c_*; ws7 m1–m4 | 183+2 standing; 451+22+1 standing; 120+4; 178 | R04, AC-05, AC-08, I04 support |
| Frozen APIs + language | x140, x141, chord-sanity, ws3a–ws3d corpora | 38; 42+44 | R05, AC-13 |
| Managed Scena | tests/mvp/scena | 106 | I01/I02 support |
| **Mandatory full-unit** | `.venv/bin/python -m pytest tests/unit -q -p no:warnings` (command of record per WSLE-M5 D12) | LE-M5: 11,913 passed / 3 failed / 12 skipped / 400 subtests in 524.85s | **R06, AC-12 — cannot be substituted** |

**Collection-change accounting baseline:** zero `chorais/` changes and zero test-code changes between the LE-M5 commit `15d0a2ce` and the W2-M1 entry baseline `4a4ff049` (verified by `git diff --name-status 15d0a2ce..4a4ff049 -- chorais/ tests/` — only `tests/results/` evidence documents). Therefore the expected W2-M4 full-unit collection delta vs LE-M5 = exactly the three new WS-2 suites: +18 (W2-M1) +26 (W2-M2) +24 (W2-M3) = **+68 tests, +12 subtests** → expected totals 11,981 passed + 412 subtests, 3 failed (exactly C-1/C-2/C-3), 12 skipped, ± any explicitly recorded W2-M4 additions. Any deviation from this arithmetic must be attributed before acceptance.

Environment of record: Python 3.12.13 (`.venv/bin/python`), pytest 9.2.0, macOS, branch `main`.

## 7. Integration-map checkpoint

The accepted W2-M1..M3 scope and surfaces are consistent with the recorded evidence; no material contract mismatch found at entry. **Checkpoint: PROCEED to W2-M4.1 real-route integration under the operative commission.**

— W2-M4-D1 END —
