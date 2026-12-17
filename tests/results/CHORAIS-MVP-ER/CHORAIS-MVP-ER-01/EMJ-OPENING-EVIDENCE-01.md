# EMJ-OPENING-EVIDENCE-01

Execution-Memory Accepted-Output Journal — Opening and Certified-Surface Assessment (EMR-O01..O10)

Programme: CHORAIS-MVP-ER · Tranche: CHORAIS-MVP-ER-01 · Date: 2026-12-16
Governing instrument: AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EMR-ACCEPTED-OUTPUT-JOURNAL-IMPLEMENTATION-01.md`)
Executor: Zed · Authority: figurativelycthulhu
Classification: OPENING GATES ONLY — no behavioural implementation performed; write-side (EMR-I) NOT commenced

Predecessor evidence:
- `EMR-REPLAY-GAP-ASSESSMENT-EVIDENCE-01.md` (EMR-D1..D12; gap characterisation; option C shape)
- `AR-EMR-FC-REVIEW-EVIDENCE-01.md` (AR-D2 ADR-0113 compatibility C-1..C-4; AR-D3 J-D1..J-D8)

---

## EMR-O01 · Current repository HEAD recorded

`6217047b` (HEAD -> main) "Add docs-import skill (DOCS-IMPORT-SKILL-01)". Recorded 2026-12-16 14:52 before any opening act; unchanged throughout this opening.

**PASS**

## EMR-O02 · Working-tree changes attributed

`git status --porcelain` = 115 entries, fully attributed — **all pre-date this commission and none were created by it**:

| Population | Entries | Attribution |
|---|---|---|
| `chorais/runtime/` (persona_executor.py, runtime_loop.py, stage_executor.py modified) | 3 | **Accepted WS5-A/B/C implementation baselines** — uncommitted since HEAD but XM8-pinned at working-tree state (manifest entries `ad752a54…`, `f6aabb15…`, `64f047e6…`); zero drift verified (O04) |
| `tests/fixtures/mvp/lockdown_manifest.json` | 1 | Accepted W5C-2 re-freeze state (digest `d04887dd…`, membership 398) |
| `tests/unit/` + `tests/fixtures/persona/` (WS5-B/WS5-C test estates) | 19 | Accepted WS5-B/WS5-C test populations (PP-16, NSO, PMR suites) |
| `.fugue/` (history, state, fcqr, preservation) | ~56 | Additive Fugue recording — instruments, evidence, register addenda (incl. this session's R-30 registration) |
| `docs/`, `chorais/web/static/` build artefacts, misc root files | remainder | Pre-existing uncommitted estate, predating WS-5; untouched by this commission |

No runtime source modification occurred during the opening. **PASS**

## EMR-O03 · Current XM8 manifest verified

Recomputed SHA-256 of `tests/fixtures/mvp/lockdown_manifest.json`:

```
d04887ddef148c7ae61730e3651115361233331dbcf213e9caa89826eec72641
```

Membership: **398** (top-level `files` map; `locked_surfaces` versions X.M.8 / HITL-3-BATCH-M / X.M.3 / X.M.4 unchanged). Matches the accepted WS-5 baseline exactly. **No manifest modification performed or authorised.**

**PASS**

## EMR-O04 · Protected-file digests verified

XM8 lockdown suite executed against the current tree:

```
python3 -m pytest tests/mvp/test_xm8_lockdown.py -q
3 passed, 404 subtests passed in 3.49s
```

Zero failures, zero unexplained drift. Per-file pin verification of the candidate surfaces (recomputed against manifest entries):

| Candidate surface | Pin status | Manifest digest |
|---|---|---|
| `chorais/runtime/stage_executor.py` | **PINNED** | `64f047e6…` |
| `chorais/runtime/replay_harness.py` | **PINNED** | `c9d33b09…` |
| `chorais/runtime/replay_contract.py` | **PINNED** | `0903ab46…` |
| `chorais/runtime/runtime_classes.py` (`RuntimeState`) | **PINNED** | (in manifest) |
| `chorais/runtime/runtime_loop.py` | **PINNED** | `f6aabb15…` |
| `chorais/natos/execution_identity.py` | **UNPINNED** | — |
| `chorais/natos/provider_binding_v1.py` | **UNPINNED** | — |

**NEW FINDING (extends AR J-D6):** pinning is **directory-wide** — every module under `chorais/runtime/` (55 files) is pinned, including `runtime_classes.py`. Consequence: the journal facility cannot add a `RuntimeState` field or modify **any** runtime module without certified-surface authority; a new journal module placed under `chorais/runtime/` would enter the locked family at birth. See O10.

**PASS**

## EMR-O05 · Exact functions and modification sites identified

Commission §5 locators **reverified against current source** — all three confirmed:

| Locator | Line | Verified content | Enclosing function |
|---|---|---|---|
| `stage_executor.py:869` | 869 | `provenance["status"] = "executed"` — governance/validation acceptance moment; fork to opaque-text (:874–:880) vs structured path | `_execute_persona_stage` (def :588) |
| `stage_executor.py:1112` | 1112 | `def _ws5a_materialise_persona_result(...)` — typed materialisation entry | — |
| `stage_executor.py:1260–1266` | 1260–1266 | accepted structured result return dict (`"status": "success"`, `"content": doc`, `"schema": schema_section`, `"persona": {name, version}`) — the structured acceptance boundary | `_ws5a_materialise_persona_result` (:1112) |

Supporting acceptance-region facts: opaque-text success return at :880; structured success return at :910; provenance written to `state.stage_locals[WS5A_PERSONA_PROVENANCE_KEY]` at :874/:899/:903. Failed/refused executions exit earlier via `self._result_from_error(...)` (:864) — the journal write point must be downstream of that exit to satisfy EMJ-W10/W11 structurally.

Write-side modification sites (EMR-I): a single journal call at the two success-return regions of `_execute_persona_stage` (:869–:910 opaque-text branch, structured branch via the `_ws5a_materialise_persona_result` return at :1260–1266), plus a new journal module. Read-side (EMR-II): `replay_harness.py` / `replay_contract.py` — **deferred behind EMR-I acceptance per commission §3**.

**PASS**

## EMR-O06 · Existing replay tests inventoried

Primary replay unit population (all green at the accepted baseline):

- `tests/unit/test_runtime_replay_engine_x8133.py`
- `tests/unit/test_orchestrator_deterministic_replay_x48f.py`
- `tests/unit/test_chorus_deterministic_replay_semantics_x55c13.py`
- `tests/unit/test_chorus_replay_governance_semantics_x55c201.py`
- `tests/unit/test_replay_sealing_evaluator_x82h.py`
- `tests/unit/test_runtime_replay_semantics_x838.py`
- `tests/unit/test_security_replay_enforcement_x849.py`
- plus replay-touching support: `test_chorus_retry_semantics_x55c202.py`, `test_identity_state_isolation_x4112.py`, `test_registry_provenance_contract_x61.py`

These constitute the EMJ-R12 compatibility population; the deterministic-simulation pathway they assert (EMR evidence: `replay_harness.py` outcome-only simulation :335–439) must remain available and distinguishable (EMJ-R11) from journal-backed reuse.

**PASS**

## EMR-O07 · Frozen API compatibility assessed

- **Identity:** `chorais/natos/execution_identity.py` (UNPINNED) already provides the frozen-in-practice identity model: `ExecutionIdentity` (frozen dataclass, `is_replay`, `create`, `from_existing`), `ExecutionIdentityResolver`, `compute_input_hash`, `compute_stable_values_hash`. **The journal identity tuple SHALL reuse this model as-is — no new frozen identity model and no modification required** (commission §6). `provider_binding_v1.py` unpinned and untouched.
- **WS-3 binding contract:** the journal records accepted execution evidence only; it MUST NOT become a second binding resolver (EMJ-W12, commission §5). Downstream `${stages...}` resolution remains WS-3's exclusive contract.
- **Replay contract:** `replay_contract.py`'s deterministic-replay semantics are pinned; read-side changes must be additive lookup hooks that leave existing simulation semantics byte-identical when no journal record applies.
- **Governance:** admission/refusal contract untouched; journal re-entry (C-4) revalidates through the existing governance pathway rather than bypassing it (EMJ-R08).
- **XM8:** all `chorais/runtime/` surfaces pinned (O04) — every behavioural edit requires certified-surface authority + drift-ledger entry + separate consolidated re-freeze (commission §12).

**PASS**

## EMR-O08 · ADR-0113 conditions reconciled

AR-D2 (`AR-EMR-FC-REVIEW-EVIDENCE-01.md`) verified the governing text verbatim (P2 :147, P3 :154, P4 :159, P9 :191, P10 :198) — **no binding conflict**. The four binding conditions reconcile to the journal design:

| Condition | Reconciliation at opening |
|---|---|
| C-1 deterministic identity-based selection | lookup key = `ExecutionIdentity`-derived deterministic tuple (O07); no regenerative lookup |
| C-2 execution-private facility under P2 | journal scoped to a single execution (see storage decision S-1); not a shared/global memory service |
| C-3 not a recovery or checkpoint source | journal consumed by replay lookup only; no recovery, rehydration or checkpoint reader; ADR-0162 boundary (O09) |
| C-4 governance revalidation on re-entry | replay reuse re-enters through the existing admission/governance contract (EMJ-R08) |

P3's private-state-resume prohibition remains binding: the journal provides accepted-output **selection**, never private-state **resumption**. No ADR-0113 amendment performed or required.

**PASS**

## EMR-O09 · ADR-0162 boundary verified

- ADR-0162 (`docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md`) governs suspension/checkpointing/rehydration/recovery via execution-private durable Provider-Memory-backed persistence; recovery is the separately governed concern **R-24 / RC-WS3D-1** (register; FCQR row) with the Runtime Resilience successor tranche NOT opened.
- REC-P2 boundary honoured: the accepted-output journal is **not** a checkpoint, recovery snapshot or rehydration source; it shares no reader with recovery machinery. Commission §14 stop condition ("replay and recovery become conflated") remains armed.
- No ADR-0162 modification, no recovery implementation, no Runtime Resilience tranche activity.

**PASS**

## EMR-O10 · Narrow certified-surface request (returned — NOT self-granted)

Per commission §4/D-5, the following protected-surface modifications are **requested for separate Authority determination** before EMR-I editing:

### Request: certified-surface opening for EMR-I (write-side only)

| Surface | Change | Justification |
|---|---|---|
| `chorais/runtime/stage_executor.py` (**pinned**) | Additive journal-write call at the two accepted-success regions of `_execute_persona_stage` (opaque-text :869–:880; structured via `_ws5a_materialise_persona_result` return :1260–1266); no behavioural change to existing returns | Write boundary is inside pinned code; acceptance moment verified at O05 |
| NEW `chorais/runtime/accepted_output_journal.py` (new file — enters the locked `chorais/runtime/` family) | Journal facility: record schema, identity-keyed map, digest integrity, explicit missing/corrupt failure, exclusion of failed/refused outputs | New module keeps the facility out of `runtime_classes.py`; per commission §7 the facility must live in the runtime family to be execution-private (C-2) |
| `chorais/natos/execution_identity.py` (unpinned) | **No change** — imported as-is | O07 |

Explicitly **not requested**: `runtime_classes.py` (no `RuntimeState` field added), `runtime_loop.py`, `replay_harness.py`, `replay_contract.py` (read-side EMR-II will be requested separately after EMR-I acceptance, per §3), any grammar/provider/transport surface.

Any granted change carries a drift-ledger entry per §12; consolidated re-freeze remains a separate Authority act.

## Journal-storage decision inputs (commission §7 — decision REQUIRED, not preselected)

| Option | Shape | Fits C-2 (execution-private)? | Durability | Constraints |
|---|---|---|---|---|
| **S-1 (recommended minimum)** | Execution-scoped in-memory journal owned by the new runtime module, keyed by `ExecutionIdentity`; lifecycle = execution lifetime; digest integrity per record; explicit missing-record failure | Yes — per-execution, execution-private, no cross-execution sharing | In-process only; not durable across processes | Satisfies EMJ-W/R gates and E2E-J1..J6 with the existing replay harness; no new persistence backend (§7 default); durable reuse of *prior executions* remains an explicit follow-up decision |
| **S-2** | Durable file-backed journal under an execution-evidence directory | Yes, per-execution | Durable across processes | Requires a §7 bounded storage decision (location, retention, cleanup, access controls) and likely XM8-relevant new-file governance; NOT proposed for EMR-I minimum |
| **S-3** | Reuse `chorais/memory/` backend framework | No — the framework is provider conversation memory with its own boundary/governance semantics | varies | Rejected as mis-scoped per EMR evidence (memory path ≠ runtime execution path); would blur the C-2/C-3 boundaries |

Executor recommendation: **EMR-I proceeds on S-1**; S-2 remains separately commissionable when durable cross-process reuse is authorised. No backend is authorised by this opening.

## Identity tuple proposal (commission §6 — fixed before implementation, no new frozen model)

Proposed lookup key, composed from the existing `ExecutionIdentity` machinery (O07):

`execution_id` + `stage_id` + `invocation_index` + persona `name@version` + `input_hash` (via `compute_input_hash`) + `schema_identity` (declared io_schema digest) — with the record additionally carrying provider/model attribution (where available, per the R-29 boundary), governance/validation acceptance, output digest (integrity) and typed value. Collision policy: write refuses silent overwrite (explicit error); lookup returns a single deterministic match or fails explicitly (EMJ-R04/R05).

## Opening-gate matrix

| Gate | Result |
|---|---|
| EMR-O01 | PASS |
| EMR-O02 | PASS |
| EMR-O03 | PASS |
| EMR-O04 | PASS |
| EMR-O05 | PASS |
| EMR-O06 | PASS |
| EMR-O07 | PASS |
| EMR-O08 | PASS |
| EMR-O09 | PASS |
| EMR-O10 | PASS (request returned, not self-granted) |

**EMR-O01..O10: 10/10 PASS.** No behavioural implementation performed. EMR-I is authorised to commence **only after** the certified-surface determination (O10 request) is separately granted.

## Stop-condition check

No stop condition triggered: surfaces identified and authority request returned before editing; ADR-0113 conditions satisfiable; no unauthorised backend needed for S-1; no frozen identity change; no second binding resolver; no replay/recovery conflation; no unexplained XM8 drift (lockdown green); no standing pause prohibits opening-gate verification or read-only evidence (pauses #1/#2 concern cluster activation — untouched).

End of opening evidence package.
