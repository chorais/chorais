# WS-2 READINESS ASSESSMENT — 01

**Commission:** `AUTHORITY-CHORAIS-MVP-ER-01-PROGRAMME-RECORDS-RECONCILIATION-AND-REMEDIATION-COMMISSION-02` (§3)
**Executor:** Zed (FM-M7 Fugue-Fast)
**Date:** 2026-12-22
**Recording baseline:** HEAD `2fd56e79` (chain: `b088ad28` CLE ratification recording → `a2f3b7f4` CLE rename → `3b0873f3` LE-M5 acceptance → `2fd56e79` CLE-SR-01)
**Classification:** EVIDENCE-ONLY readiness assessment. **No WS-2 activation, staffing, schedule or implementation is granted by this document.**
**Verdict: REQUIRES SCOPE REBASE**

---

## 1. Commission question

Commission-02 §3: WS-2 was reported as **never commissioned**. Before recommending it as the next workstream, locate its authoritative original scope, intended deliverables, entry criteria, dependency map, status and any subsequent supersession; assess whether work delivered by WS-3..WS-7, WS-LE or successor programmes changes its need or placement; return one of `READY FOR SEPARATE COMMISSION` / `REQUIRES SCOPE REBASE` / `BLOCKED BY SPECIFIC DEPENDENCY` / `NO LONGER JUSTIFIED`, with evidence and a bounded next-Authority-decision proposal.

## 2. Commission status finding

WS-2 is confirmed **never commissioned**:

- No workstream directory exists: `workstreams/` contains only WS-1, WS-3 and WS-4 material (checked under `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/workstreams/`).
- No `AUTHORITY-…-WS2-…` instrument exists anywhere in the repository (checked by filename search across `.fugue/` and `tests/results/`).
- The programme charter (`.fugue/history/CHORAIS-MVP-ER/programme-charter.md`) contains **zero** WS-2 references; its commissioning model is anchored on WS-1 under the R-17-4 serial-commissioning model.
- The MVP registry row as refreshed under Commission-02 REC-02 records WS-2 as "never commissioned".

## 3. Original scope — authoritative source

**Source:** `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/assessment/ASSESSMENT-PACKAGE.md` (the accepted tranche-proposal assessment), **§D3 — "Cognitive Orchestration Assessment (WS-2/WS-3)"** and **§0 reconciliation note**.

### 3.1 Original remit

WS-2's original subject is **multi-persona / cluster cognitive orchestration**: whether multiple personas produce one collective cognitive result, whether different strategies produce materially different behaviour, and the realisation level of cluster semantics (arbitration, consensus, aggregation, signals, named hooks, parallel fan-out).

### 3.2 §0 reconciliation finding (central technical problem)

The assessment reconciled the apparent contradiction between WS-1 ("personas never execute from Chord source") and WS-2 ("multi-persona execution REALISED"): both are correct because the ecosystem contains **two disconnected execution stacks** — the Chord-reachable bootstrap loop (`chord/bootstrap/run_chord.py` → `chorais/chorais/scena/ast.py` → `DefaultRuntimeLoop`) executes routing skeletons and unparameterised tool calls only, while the persona/cluster/consensus machinery (`cognition/engine/orchestrator.py`, `chorais/runtime/cluster_executor.py`, sutarti delegation bridge, Presence UI) is reachable only programmatically. The MVP's central technical problem was framed as **wiring stack A to stack B through the Chord seam**.

### 3.3 Recorded findings at assessment time

| Finding | Assessment status | Key evidence |
|---|---|---|
| First-success arbitration | STILL TRUE, honestly relabelled `"first_non_empty"` (O-R10 forbids consensus→arbitration wiring) | `cluster_executor.py:83–98` |
| Deterministic fan-out fabricates confidence=0.5 payloads | PARTIALLY TRUE (provider-backed override exists on the delegated route) | cluster fan-out path |
| Persona cognition loss (`cognition={}` on host/assembly rebuild routes) | PARTIALLY TRUE | `cluster_executor.py:159`, `assembly_executor.py:474` (line numbers at assessment time) |
| Unexecuted cluster semantics | STILL TRUE: stdlib behaviour-mode actions, aggregation_modes, signals, named hooks all record-only; `clusters/alpha-personas.json` zero consumers; no `listens_to` consumers | record-only paths |
| Missing in-cluster deliberation communication | STILL TRUE; only assembly-level value propagation exists (`assembly_executor.py:_propagate`) | — |
| Parallelism | Sequential only (sorted for-loop; no ThreadPool/asyncio in the cognitive path); Chord `> parallel` constructs contract-only at runtime | scheduling loop |
| Cancellation / stage-level timeout | ABSENT | — |

**Smallest coherent cluster enhancement** (assessment-proposed): (a) stop rebuilding personas with `cognition={}` on host/assembly routes; (b) emit declared strategy + per-strategy weight deltas into arbitration/consensus metadata; (c) bounded parallel fan-out (`ThreadPoolExecutor` ≤ `RuntimeCeilings.max_cluster_fanout`, deep-copied per-worker context, deterministic post-join merge, fan-out-time delegation-counter allocation). Cluster behaviour-mode/signal/named-hook execution explicitly deferred.

**Assessment confidence:** 85/100, with WS-2 residual on the 33 red tests' root cause (reported, not diagnosed).

## 4. Subsequent supersession and competing remit

**Materially: two authoritative records now assign different remits to the never-commissioned WS-2.**

1. **Original remit (assessment package §D3):** cognitive orchestration (§3 above).
2. **Competing remit (accepted Authority dispositions):**
   - `WS3-C-D11-RESIDUAL-CONCERNS-01.md` (§ triage routing): "**WS-2 (Plugin and Tool Execution Realisation, uncommissioned)** is the natural tranche home for the implementation-side of the triage."
   - `AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01.md` (triage matrix): "Current tool execution failures → **WS-2** — Identify genuine implementation defects" (routing into the narrowly scoped post-WS-3 triage of a 39-failures + 1-error population).

These are different subject domains (cognitive orchestration vs plugin/tool execution). The WS3-C disposition is an **accepted Authority instrument**; the assessment package is the **accepted original scope source**. The conflict has never been adjudicated. Numerical ordering is not authorisation, and no instrument has ever resolved which remit WS-2 carries.

**Post-assessment delivery that touches the domain:**

- **WS-3 (A/B/C)** delivered interpolator realisation and typed transformation (10,398 passed / 12 skipped / 0 failures at WS3-C). It did not touch the cluster cognition path.
- **WS-4/WS-5** delivered plugin/MCP/tool integration realisation. The WS3-C tool-failure triage routing arises from this domain.
- **WS-6/WS-7** delivered cluster/decision governance and the WS-7 error/accepted-output/provenance/replay contracts (including stage-kind semantics later preserved by AD-11).
- **WS-LE (LE-M0..M5)** delivered language evolution; LE-M5 is ACCEPTED GREEN WITH ATTRIBUTED QUALIFICATIONS at `3b0873f3`.
- **CLE** (`CHORD-LANGUAGE-EXTENSIONS`, RATIFIED / NOT STARTED) governs future cluster-adjacent semantics: AR-02 (callbacks respond to internal execution conditions only), AR-03 (recorded causal ordering for emissions), ND-5 (dedicated callback semantics). Any future cluster signal/hook/named-hook execution semantics fall under CLE's architectural authority and must not introduce an independent model.

## 5. Current-source verification (executed this session, read-only)

The assessment's `cognition={}` config-loss finding was **independently re-verified against current HEAD `2fd56e79`** — the strongest single indicator that the original WS-2 subject matter remains live and unremediated:

| Location | Current state |
|---|---|
| `chorais/runtime/cluster_executor.py:159` | Registry-routed persona rebuild still constructs `PersonaIR(..., cognition={}, ...)` — declared cognition dropped on the registry route |
| `chorais/runtime/assembly_executor.py:463` | Node-route persona construction still passes `cognition={}` |
| `chorais/runtime/assembly_executor.py:486` | `_build_cluster_ir` still constructs `ClusterIR(..., cognition={}, ...)` |

The `fields.update(cluster_ir.cognition)` at `cluster_executor.py:172` is ref-extraction logic, not remediation. **No WS-3/WS-4/WS-LE delivery remediated the config-loss items.** The remaining assessment findings (first_non_empty arbitration, record-only cluster semantics, sequential-only fan-out, absent cancellation/timeout) are recorded assessment-time findings; this assessment did not re-execute a full cognitive-path re-audit and does not assert them re-verified beyond the config-loss check above.

## 6. Option analysis

| Option | Disposition | Reasoning |
|---|---|---|
| READY FOR SEPARATE COMMISSION | Rejected | Scope cannot be issued as-is: the remit conflict (§4) means any commission would inherit an ambiguous mandate, and the 85/100 assessment predates WS-3/WS-4/WS-LE delivery, so its line-number and residual-test figures are stale even where the substance holds. |
| BLOCKED BY SPECIFIC DEPENDENCY | Rejected | The smallest coherent enhancement (config-loss fix, arbitration metadata, bounded fan-out) has no hard prerequisite: it is runtime-internal, does not require grammar changes, and CLE callbacks/events (AR-02/AR-03) govern future signal/hook *execution semantics*, not the existing internal orchestration defects. No specific dependency blocks commencement. |
| NO LONGER JUSTIFIED | Rejected | The core defects are live and independently re-verified (§5); the two-disconnected-stacks wiring problem remains the MVP's central unresolved technical problem per §0. |
| **REQUIRES SCOPE REBASE** | **Selected** | The remit must be adjudicated and the scope rebased against current reality before any commission can be bounded and issued. |

## 7. Proposed bounded next Authority decision

**Determine the WS-2 remit and rebase its scope — recommendation:**

1. **Adjudicate the remit conflict.** Recommended split, consistent with the accepted WS3-C disposition:
   - **WS-2 retains its original remit: cognitive orchestration realisation** (config-loss remediation, arbitration/consensus metadata emission, bounded parallel fan-out, and a separately determined disposition of record-only cluster semantics — the latter gated on CLE AR-02/AR-03 for any future signal/hook execution semantics).
   - **Tool-execution triage rides under the already-directed post-WS-3 triage commission / ECOS-J concerns** (plugin identity substance is already owned by RC-I11-1 / RC-P4-1 routed to ECOS-J), exactly as the WS3-C acceptance disposition records. Do not route it through WS-2, which would double-own the domain.
2. **Require a fresh bounded re-assessment** of the current cluster/assembly execution path (the assessment's 85/100 confidence predates WS-3/WS-4/WS-LE; line numbers have shifted; the 33-red-test residual must be re-rooted or formally retired) before an implementation commission is drafted.
3. **Sequence:** WS-2 rebased commission may be drafted at any time, but it is **not** prioritised ahead of the outstanding WS-LE gates (pre-closure preservation against `46c7172a…`, then closure) per the Authority's established priority ordering. The two are independent.

**No activation, staffing, schedule or implementation is granted by this assessment.**

## 8. Evidence inventory

- `assessment/ASSESSMENT-PACKAGE.md` §0 (reconciliation note), §D3 (WS-2/WS-3 cognitive orchestration), §D4 (WS-4/WS-5 plugin/MCP/tool boundary) — `.fugue/history/CHORAIS-MVP-ER/CHORAIS-MVP-ER-01/assessment/`
- `workstreams/WS-3/AUTHORITY-…-WS3-C-INTERPOLATOR-REALISATION-01/WS3-C-D11-RESIDUAL-CONCERNS-01.md` (WS-2 as "Plugin and Tool Execution Realisation" triage home)
- `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-WS3-C-ACCEPTANCE-AND-RESIDUAL-DISPOSITION-01.md` (triage matrix routing tool failures → WS-2)
- `.fugue/history/CHORAIS-MVP-ER/programme-charter.md` (no WS-2 entry; R-17-4 serial-commissioning model anchored on WS-1)
- Current source: `chorais/runtime/cluster_executor.py` (lines 159, 172), `chorais/runtime/assembly_executor.py` (lines 463, 486) — read-only inspection at HEAD `2fd56e79`
- `.fugue/state/CHORAIS-MVP-ER/registry-mvp-row-refresh-458-preservation.md` and refreshed MVP registry row (Commission-02 REC-02) recording WS-2 as never commissioned

---

**Return disposition:** WS-2 readiness = **REQUIRES SCOPE REBASE** (§6). Recorded as evidence only under Commission-02 §3; STOP for Authority review.
