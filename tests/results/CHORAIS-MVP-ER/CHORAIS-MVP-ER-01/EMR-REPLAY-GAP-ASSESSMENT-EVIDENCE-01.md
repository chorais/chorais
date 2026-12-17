# EMR-REPLAY-GAP-ASSESSMENT-EVIDENCE-01

**Commission:** AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT-01 (recorded verbatim at `.fugue/history/CHORAIS-MVP-ER/programme-history/AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT-01.md`)
**Programme:** CHORAIS-MVP-ER · **Tranche:** CHORAIS-MVP-ER-01 · **Executor:** Zed
**Date:** 2026-12-16 · **Classification:** READ-ONLY architecture, lifecycle and implementation-gap assessment
**Implementation authority:** NONE · **Originating obligation:** EMD-04 / EMD-06 (WS5-C Qualification Q3, CARRIED FOR SEPARATE GOVERNANCE)
**Relevant architecture:** ADR-0113 Execution Memory; ADR-0162 Runtime Resilience
**Central question (commission §1):** once an LLM has produced a successfully validated and accepted execution result, how should Chorais preserve that result so subsequent replay can reuse it without invoking the LLM again?
**HEAD at assessment:** `6217047b1753cb224bf1e887cace9e41903f4dbe` · no commits, no remote push.

---

## 0. Method

Read-only inspection of runtime, replay, provider, memory and provenance surfaces; historical acceptance evidence (WS5-A/B/C closure records, PMR and closure-readiness packages); ADR-0113 and ADR-0162. Every load-bearing locator was re-verified against the working tree at HEAD `6217047b…` before citation. No file in `chorais/`, `tests/`, `.fugue/` or `docs/` was modified by this assessment. No provider invocation was performed.

---

## EMR-D1 · Execution Memory and Replay Architecture Inventory

### D1.1 No ExecutionMemory class exists

There is **no execution-memory facility in the active runtime**. An Execution Memory — a governed record of accepted execution values — does not exist as an active class, module, backend or record schema anywhere under `chorais/`.

- `chorais/memory/` is **provider conversation memory only**: `chorais/memory/backends/sqlite_memory.py:15-22` (`SQLiteMemoryBackend`, `self._init_schema()`) persists **conversation scopes** for `memory.` binding resolution, and `chorais/runtime/sqlite_scope_backend.py:47-103` implements the scope key backend (`raise KeyError(key)` at :103). This is not execution-output persistence; the distinction the commission requires (§3, "actual execution-memory persistence versus provider conversation memory") is: conversation memory stores what the *model* said across turns for prompt construction; it does not store accepted *stage execution results* keyed by execution identity.
- The closest historical shape is the **retired** `InvocationExecutionRecordV2` (`archive/retired/chorais/runtime/invocation_executor_v2.py:31-37`, dataclass carrying an `attestation: Mapping[str, Any]` at :37). No active successor record class exists; the retired record is not wired to any live surface.

### D1.2 Existing replay machinery

- `chorais/runtime/replay_harness.py` (781 lines) is the authoritative replay surface.
  - `ReplayArtifactRegistry` (:61-124): **in-memory only**; unknown-hash lookup raises `KeyError` (:124 `return self._rge_by_hash[hash_value]` raises on miss). Nothing in the registry is persisted or seeded from any durable store.
  - `ReplayOrchestrator.run` (:166-503, returns `tuple[ReplayResult, ProvenanceBundle, ReplayEquivalenceReport]` at :166): **deterministic re-execution by selection**. The orchestrator re-derives every stage result from the recorded artefact registry (deterministic stubs), never touching live providers.
  - Provider simulation is **outcome-only**: :335-439 consumes pre-recorded outcomes (`attempt = 1` at :335, `simulated = provider_sim.next_outcome(attempt)` at :339); unknown attempt → `ProviderSimulationMissingAttemptError` (:339-352 block, `break` at :352).
  - Replay execution identity is **synthesised, not linked to the original run**: `_reconstruct_identity` (:565-637) constructs the identity ending at :637 from `{scena_id}` + IR hash (form `replay:{scena_id}:{ir_hash[:8]}`); it is a new identity for a new replay run, not a reference to the original generation.
- `chorais/runtime/replay_contract.py`: `ProviderSimulationEvent` (:172-175, `details: str | None = None` at :175) carries **outcome classification only** — no accepted output payload; `ReplayContext` (:192-199) has **no accepted-output field** (terminates in `schema_version: str = REPLAY_SCHEMA_VERSION` at :199).

### D1.3 Persistence posture of the accepted runtime path

- `RuntimeState` is **in-memory only** (`chorais/runtime/runtime_classes.py:468-480`, slots dataclass; reset in `chorais/runtime/runtime_loop.py:274-277`). WS-3 result bindings, WS-4 participant/join evidence and WS5-A persona provenance all live inside this in-memory state.
- The **only durable execution artefact in the repository is the CLI cognition trace**: `chorais/cli/cognition_integration.py:364-485` (`persist_run_trace_artefact` at :364, returns destination at :485) writes `outputs/traces/<execution_id>.json` — **1,948 files** verified in `outputs/traces/`. This is a cognition-path diagnostic trace, **not** the Chord canonical runtime path, and is not consumed by the replay harness.

### D1.4 Governing architecture

- **ADR-0113** (`docs/adr/ADR-0113-memory-lifecycle-persistence-recovery-model.md`): RATIFIED. P2: persistent execution memory is distinct from provider conversation memory. **P3: replay = deterministic reconstruction by selection** — checkpoint resurrection is forbidden as a replay mechanism. P9: no runtime surface is currently classified Replay-Survivable. Design-not-implementation: no P2 implementation was commissioned by ADR-0113 itself.
- **ADR-0162** (`docs/adr/ADR-0162-execution-suspension-checkpointing-rehydration-recovery.md`): ACCEPTED, implementation pending. D-1..D-7 (stage-boundary checkpointing, execution-private durable Provider-Memory-backed persistence, invocation journal, ExecutionIdentity wiring, side-effect protection, governance reauthorisation, cumulative-budget reconciliation). REC-P2: replay ≠ recovery. Destination: Chorais Runtime Resilience successor tranche — **NOT opened** (register R-24 · RC-WS3D-1).

### D1.5 Gap statement (EMR-D1 conclusion)

The accepted runtime has: generation machinery (WS5-A/B/C accepted), in-memory accepted-result carriage (WS-3 binding, WS-4 join evidence, WS5-A provenance), and a deterministic re-execution replay harness. It has **no accepted-output record, no durable execution journal on the canonical path, and no replay lookup**. Provider conversation memory and CLI cognition traces are the only durable stores on adjacent paths; neither satisfies the commission's Execution Memory definition.

---

## EMR-D2 · Accepted Persona Output Lifecycle

Trace: **provider invocation → raw response → parsing → CIET validation → accepted persona result → execution record → downstream binding → replay**.

- The precise acceptance moment in the canonical runtime: `chorais/runtime/stage_executor.py:869` sets `provenance["status"] = "executed"` — this is where a validated persona result becomes an executed stage record. WS5-A materialisation follows at `_ws5a_materialise_persona_result` (`chorais/runtime/stage_executor.py:1112`), producing the accepted materialisation dict at :1260-1266: `{persona, status, content, schema, trailing_prose}`.
- `PersonaResult` (`chorais/runtime/persona_executor.py:76-82`) carries **no digest, no execution identity and no acceptance field** (fields terminate in `logs: list[str]` at :82). `provider_metadata` (:176-180) = `{provider, model, **response.metadata}` — observational, not an acceptance attestation.
- Lifecycle distinctions confirmed (commission §4):
  - Raw provider responses are **not** automatically accepted — they pass through parsing and CIET `IOValidator` enforcement before materialisation.
  - Malformed responses (parse failure) are not successful execution values — live evidence: `WS5C-LIVE-RUNNER-01.log:337` records `materialisation: "parse_failed"` provenance.
  - Schema-invalid responses are not eligible for downstream binding.
  - Governance-refused executions cannot produce accepted successful outputs (fail-closed governance, WS5-A accepted).
  - Accepted structured values preserve their types (WS5-C accepted: floats, lists, objects through `${stages.<StageName>.structured.content.<FieldName>}`).
- **Persistence of the accepted value: none beyond process lifetime.** The accepted materialisation dict enters in-memory `RuntimeState`; the process ends; the value is gone. There is no write-side journaling of the accepted value anywhere on the canonical path.

**EMR-D2 conclusion:** the lifecycle is complete up to and including acceptance and downstream binding; it terminates at the boundary of durability. The acceptance moment is precisely locatable (`stage_executor.py:869` / `:1112`/`:1260-1266`), which is the natural write-side hook for any future journal.

---

## EMR-D3 · Output and Invocation Identity Assessment

Commission §6 identity dimensions, current state (each dimension verified against source):

| Identity dimension | Exists today | Evidence |
|---|---|---|
| Execution identifier | **Fragmented, unwired** | `ExecutionIdentity` exists but is unwired into the canonical execution path (`chorais/natos/execution_identity.py:24-38`, frozen dataclass; `play_id: Optional[str] = None  # Unique per replay (UUID)` at :38). Only `compute_delegation_identity` is imported on the live path (`chorais/runtime/persona_executor.py:12`). Replay synthesises its own identity (`replay_harness.py:565-637`); CLI cognition path uses a run uuid; provenance carries `trace_id`. Four disjoint identity families. |
| Work-unit / stage identifier | Yes | Stage IDs are carried through provenance and binding keys (`stage:<id>` accumulator keys). |
| Authored persona identity and version | Yes | WS5-A accepted: provenance carries persona `{name, version}` (verified live: `WS5C-LIVE-RUNNER-01.log:337` persona block). |
| Provider and model identity | **Partial** | Provider identity attributable (`provider: "ollama"` in provenance, `WS5C-NSO-LIVE-RUNNER-01.log:67,136,215`); **stage-provenance `model` field is null on the assessed live path** (`WS5C-LIVE-RUNNER-01.log:337,349`; NSO log :67,136,215) — WS5-C Qualification Q3. |
| Input identity / digest | **Partial** | `compute_delegation_identity` wired (`persona_executor.py:12`); stage-level input hashing (`compute_input_hash`) exists but is not wired into the accepted-result identity. |
| Accepted schema identity | **No per-result schema identity** | Materialisation dict carries a `schema` key (`stage_executor.py:1260-1266`) but no schema-identity digest for reuse-compatibility checking. |
| Execution-plan identity | **No** | No plan digest exists anywhere in the accepted runtime. |
| Governance decision | Yes (at runtime) | Governance attribution carried in provenance (`governance: "governed"/"ungoverned"`, NSO log :67). |
| Output digest | **No** | `PersonaResult` has no digest field (`persona_executor.py:76-82`). |
| Acceptance status | Yes (at runtime) | `provenance["status"] = "executed"` (`stage_executor.py:869`); materialisation statuses distinguish `parse_failed` etc. |

**EMR-D3 conclusion:** the identity substrate exists in fragments but no composed accepted-output identity exists. This is the single largest design input for any future implementation (EMR-D4).

---

## EMR-D4 · Replay Lookup and Reuse Contract

The commission's EMR-01..EMR-12 requirements, classified per §5 (SATISFIED / PARTIALLY SATISFIED / ABSENT / GOVERNANCE-BLOCKED). No proposed requirement is represented as implemented.

| ID | Requirement | Classification | Evidence |
|---|---|---|---|
| EMR-01 | Accepted output has a stable identity | **ABSENT** | No composed output identity exists (EMR-D3); replay identity is synthesised per-run (`replay_harness.py:565-637`), unlinked to the original. |
| EMR-02 | Typed output is preserved | **PARTIALLY SATISFIED** | Types are preserved in-memory through WS5-C materialisation (floats/lists/objects, accepted) — but only for the process lifetime; no durable typed preservation exists. |
| EMR-03 | Originating invocation is attributable | **PARTIALLY SATISFIED** | Provider attributable; model attributable at request/wire level (harness wire logs, NSO log :141,220,316) but `model: null` at stage provenance (Q3); invocation-level request digest not carried on the accepted result. |
| EMR-04 | Replay retrieves the accepted output | **ABSENT** | `ReplayOrchestrator.run` (:166-503) contains no accepted-output lookup anywhere; `ReplayContext` has no accepted-output field (`replay_contract.py:192-199`). |
| EMR-05 | Provider reinvocation is avoided | **SATISFIED (structural)** | Replay never invokes providers — it re-derives results through deterministic re-execution with outcome-only provider simulation (:335-439). This satisfies the letter of the requirement (no provider reinvocation during replay) while **not** satisfying its spirit: the derived values are simulated outcomes, not the *accepted* recorded outputs. Recorded explicitly so no overstatement occurs. |
| EMR-06 | Missing recorded output fails explicitly | **ABSENT** | No recorded-output semantics exist at all. The nearest machinery is `ProviderSimulationMissingAttemptError` (:339-352) — explicit failure for a missing *simulated* attempt, which demonstrates the fail-explicit pattern exists but in the wrong domain. |
| EMR-07 | Incompatible schema or execution plan is detected | **PARTIALLY SATISFIED** | IR-hash linkage exists inside replay identity synthesis (`ir_hash[:8]`), giving a partial plan-fingerprint basis; no schema-compatibility or plan-compatibility check against accepted outputs exists. |
| EMR-08 | Governance requirements remain effective | **SATISFIED** | Governance admission and refusal are enforced before acceptance on the generation path and remain fail-closed; replay executes against recorded artefacts under existing governance; nothing in this assessment weakens governance. |
| EMR-09 | Provenance distinguishes replay from generation | **PARTIALLY SATISFIED** | Replay provenance is produced separately (`ProvenanceBundle` returned at :166) and replay identity embeds the `replay:` prefix (:565-637), but provenance does not distinguish *reused accepted output* from *regenerated equivalent* — the distinction cannot exist while EMR-04 is ABSENT. |
| EMR-10 | Failed outputs are excluded from reuse | **SATISFIED (structural)** | Governance-refused, parse-failed and schema-invalid results never reach accepted status (`stage_executor.py:869`; `materialisation: "parse_failed"` live-confirmed), so no failed value could enter a future reuse pool; the exclusion principle is already enforced at the acceptance boundary. |
| EMR-11 | Restart and recovery remain separately governed | **SATISFIED** | ADR-0162 REC-P2 (replay ≠ recovery) is binding; checkpointing/rehydration/recovery is owned by the Runtime Resilience successor (R-24 · RC-WS3D-1, NOT opened). Nothing here conflates them. |
| EMR-12 | Existing replay tests remain compatible | **SATISFIED** | All replay tests assert deterministic re-execution behaviour which is untouched by this assessment (EMR-D7); no test asserts reuse (the capability is absent), so no test is invalidated. |

**EMR-D4 conclusion:** the reuse contract is structurally absent (EMR-01, EMR-04, EMR-06), partially present (types, invocation attribution, schema/plan fingerprints), and structurally sound around it (governance, failed-output exclusion, replay/recovery separation). **Five requirements would need implementation to reach SATISFIED; three are PARTIAL; four are already SATISFIED.**

---

## EMR-D5 · Failure, Governance and Provenance Assessment

Commission §7 failure semantics — expected treatment specified (as *proposed future contract semantics*, none implemented):

| Case | Required future treatment (proposed) |
|---|---|
| Missing accepted output | Explicit failure naming the missing execution identity — **never silent regeneration** (commission §7 mandatory principle). The existing `ProviderSimulationMissingAttemptError` (:339-352) is the in-repo precedent for the error shape. |
| Corrupted execution record | Explicit failure; corruption detection requires an output digest (EMR-01/EMR-03 gap). |
| Output-digest mismatch | Explicit failure — digest mismatch proves the recorded value is not the accepted value. |
| Schema incompatibility | Explicit failure citing accepted-schema identity vs current schema. |
| Changed persona version | Explicit failure — persona identity/version is already carried (WS5-A accepted) and is part of the required identity composite. |
| Changed execution plan | Explicit failure citing plan-identity mismatch (plan identity currently absent, EMR-D3). |
| Governance incompatibility | Explicit failure — governance decision is part of the identity composite (EMR-08). |
| Previously failed provider invocation | Excluded from reuse by construction (EMR-10); a failed invocation has no accepted value to record. |
| Partial execution evidence | Explicit failure — replay of a partially evidenced run must not present partial results as the original execution. |
| Duplicate or conflicting records | Explicit failure or deterministic last-accepted-wins **only if** separately authorised; conflicts must never be silently resolved. |

Governance assessment: generation-path governance (admission, refusal, fail-closed) is unaffected; any future journal must record the governance decision in the identity composite so replay reuse inherits governance validity rather than bypassing it.

Provenance assessment: EMD-06 generation-settings fidelity — generation settings appear only in harness wire logs (`WS5C-NSO-LIVE-RUNNER-01.log:141` `payload.options: {"num_predict": 1024, "temperature": 0.0}`, :220, :316 `recorded provider_request[0] parameters keys: ["format", "max_tokens", "temperature"]`); `COMPLETION_METADATA_FIELDS` (`chorais/providers/completion_handoff.py:74-82`) is observational. Stage-provenance `model: null` remains live-confirmed (WS5C-LIVE-RUNNER-01.log:337,349) — this is the FC-3 candidate's subject, separately dispositioned (see FC evidence, R-29). Replay provenance distinguishes replay runs (`replay:` identity prefix) but not reused values (EMR-09 PARTIAL).

---

## EMR-D6 · ADR-0113 / ADR-0162 Compatibility Matrix

| Dimension | ADR-0113 (Execution Memory) | ADR-0162 (Runtime Resilience) |
|---|---|---|
| Current status | RATIFIED | ACCEPTED, implementation pending |
| Execution-memory persistence | P2: persistent execution memory, distinct from provider conversation memory — **the proposed journal is the P2 design surface, never implemented** | D-2/D-3: execution-private durable Provider-Memory-backed persistence + invocation journal — **a different mechanism, commissioned for recovery, not replay** |
| Replay definition | **P3: replay = deterministic reconstruction by selection; checkpoint resurrection forbidden** | REC-P2: replay ≠ recovery |
| Replay-Survivable surfaces | P9: none currently classified | n/a |
| Compatibility of accepted-output reuse with P3 | **TENSION — flagged for Authority adjudication.** Reading P3 narrowly ("deterministic reconstruction by selection"), reuse of a recorded accepted output is selection of recorded execution evidence, not resurrection of a checkpoint. Reading P3 broadly ("reconstruction"), replay must re-derive, not retrieve. **The EMR contract's central question cannot be adjudicated by the Executor; ADR-0113's P3 interpretation requires an explicit Authority determination** — potentially via a narrow ADR-0113 amendment note or a successor-ADR linkage. | No tension: journal-hosted accepted outputs (D-3 invocation journal) would be a *write-side* record; reuse for replay is a *read-side* consumer distinct from recovery. EMR reuse SHALL NOT be routed through ADR-0162 recovery implementation (commission §8). |
| Boundary ruling | Replay reuse and crash recovery remain separately classified (commission §2/§8; EMR-11 SATISFIED). | Unmodified; no checkpointing, recovery or ADR-0162 text change authorised or proposed. |

**Binding restrictions honoured (commission §8):** no checkpointing implemented; no recovery implemented; ADR-0162 unmodified; WS-5 unopened; no new memory backend; no frozen execution-memory contract modified (none exists); **existing replay behaviour unchanged**.

---

## EMR-D7 · Existing Test and Conformance Gap Matrix

Existing replay/population tests (all green at the accepted WS5-C baseline, 10,692/12/0/351):

| Test family | Asserts | Reuse coverage |
|---|---|---|
| Replay determinism tests x593 / x595 / x596 / x597 | Deterministic re-execution, outcome equivalence | None — re-execution is the asserted mechanism |
| Replay threshold test x5912 | Equivalence threshold 0.85 | None |
| Replay test x5919 / x5910 | Replay outcome classification, identity stability within a replay run | None |
| Replay goldens x599 | Byte-equality golden digests across 10 fixture directories | None |
| WS5-C live/e2e populations (LIVE-G0 17/17, E2E-M1 7/7) | Generation → acceptance → consumption on the live path | None — single-run lifecycles, no replay leg |

**Gap matrix:** no test asserts recorded-output retrieval, provider-reinvocation avoidance *by reuse* (as opposed to simulation), missing-output explicit failure, or provenance distinction of reuse. The capability is absent (EMR-01/04/06), so the gap is complete rather than partial. Existing tests are **compatible** with a future reuse implementation only if that implementation preserves deterministic re-execution semantics where no recorded output exists — this compatibility constraint is carried into EMR-D8 options and EMR-D11.

---

## EMR-D8 · Implementation Options Comparison

At least four options per commission §9. **No option is preselected** (commission §1); complexity/governance characterisations below are Executor assessment, not determinations.

### Option A — Extend an existing execution-memory record
There is **no existing execution-memory record to extend** (EMR-D1.1). The nearest analogue is the retired `InvocationExecutionRecordV2` (`archive/retired/.../invocation_executor_v2.py:31-37`) — reviving a retired record class is a new record-class decision (commission stop condition §12: "a new record class becomes necessary" → return to Authority).
- Governance compatibility: LOW — requires Authority decision to resurrect/replace a retired class.
- Surfaces: new record class + write-side hook at `stage_executor.py:869`/`:1112` + read-side in `replay_harness.py`.
- Frozen API implications: none identified (no frozen contract covers execution records).
- Provenance integrity: good if record carries full identity composite.
- Complexity: MEDIUM (design a record from the retired shape).
- Authority dependencies: record-class authorisation; ADR-0113 P3 interpretation (EMR-D6).

### Option B — Accepted-output journalling through an existing governed record mechanism
Persist accepted outputs through an existing durable governed store. Candidates: provider conversation memory backends (`chorais/memory/backends/sqlite_memory.py`) — **rejected as a mechanism** because it is provider-conversation scoped, and conflating execution outputs with conversation memory would violate ADR-0113 P2's explicit distinction; CLI cognition traces (`cognition_integration.py:364-485`) — rejected as the canonical-path mechanism because they are cognition-path diagnostics, not the Chord runtime path.
- Governance compatibility: MEDIUM — existing durable stores exist but none is contractually correct.
- Surfaces: backend selection + write/read sides as in Option A.
- Frozen API implications: provider-memory backend schemas are governed; extension would need governance review.
- Complexity: MEDIUM-HIGH (wrong-shaped stores need adaptation).
- Authority dependencies: P2-surface designation; P3 interpretation.

### Option C — Extend the existing replay harness to consume previously recorded values
Keep generation-path persistence minimal and make the replay harness the reuse consumer: a write-side journal (smallest viable record: identity composite + typed value + governance decision + digest) plus a read-side lookup in `ReplayOrchestrator.run` (:166-503) with explicit `ProviderSimulationMissingAttemptError`-style failure on miss, falling back to the existing deterministic re-execution when no record exists (preserving EMR-12 compatibility and all existing tests).
- Governance compatibility: HIGH — additive; existing replay contract (`replay_contract.py`) gains an optional accepted-output field on `ReplayContext` (:192-199) without altering existing fields.
- Surfaces: `stage_executor.py` write hook; `replay_harness.py` read hook; `replay_contract.py` optional field.
- Frozen API implications: none identified.
- Provenance integrity: strong — reuse can be recorded as a distinct provenance class (addresses EMR-09).
- Complexity: LOWEST of the three implementable options; write-side-first / read-side-second sequencing is separately commissionable.
- Authority dependencies: record-surface authorisation (avoiding the "new record class" stop condition by using an additive, explicitly authorised record); ADR-0113 P3 interpretation.

### Option D — Defer implementation to an established successor
Route the obligation to the Runtime Resilience successor tranche (R-24 · RC-WS3D-1 destination, NOT opened) or to WS-6.
- Governance compatibility: HIGH (no new act needed now).
- Surfaces: none now.
- Complexity: zero now; risk of scope-conflation later — Runtime Resilience is recovery-governed (REC-P2 replay ≠ recovery), and WS-6 is cluster-oriented; routing replay-reuse there risks exactly the conflation the commission forbids (§8).
- Authority dependencies: successor commissioning.

**Comparison summary:** Options A and C are architecturally sound; C is the smallest and most additive; B uses wrong-shaped stores; D defers but into destinations whose contracts don't own replay reuse. The ADR-0113 P3 interpretation (EMR-D6) is a **shared dependency of A, B and C** and must be adjudicated by the Authority before any of them is commissioned. Options are recorded for Authority selection only.

---

## EMR-D9 · Future-Concern Ownership and Destination Assessment

- **Originating obligation:** EMD-04/EMD-06 (WS5-C GR evidence §11; preserved through WS5-C closure Q3, WS-5 overall closure D-8, and the WS5-OVERALL-CLOSURE-RECONCILIATION-EVIDENCE-01.md D6 routing to "proposed-but-unissued EXECUTION-MEMORY-REPLAY-GAP-ASSESSMENT instrument" — this document completes that routing).
- **Existing ownership candidates inspected:** ADR-0162 recovery ownership = Runtime Resilience successor tranche (R-24 · RC-WS3D-1, destination ADOPTED, NOT opened). Replay governance = existing replay machinery under CHORAIS-MVP-ER-01 (replay harness accepted surfaces, XM8-pinned). Execution Memory design = ADR-0113 (RATIFIED, design-not-implementation).
- **Determination:** replay reuse is **neither recovery (ADR-0162) nor cluster execution (WS-6)**. The recommended destination is a **separately commissioned execution-output journal implementation within the CHORAIS-MVP-ER-01 programme family** (Option C shape), governed by a fresh Authority instrument whose draft is supplied at EMR-D12 as a **proposal only, unissued**. ADR-0162 recovery ownership remains with the Runtime Resilience successor; no obligation transfers to it by this assessment. No new future-concern identifier is allocated by this read-only assessment (registration authority lies with the FC commission, executed separately — the replay gap itself already has its originating obligations EMD-04/EMD-06 and requires no new identifier).
- **Reconsideration trigger:** Authority adjudication of the ADR-0113 P3 interpretation, or commissioning of the journal implementation.

---

## EMR-D10 · Authority Decision Briefing

| # | Finding | Authority decision required |
|---|---|---|
| 1 | No Execution Memory exists; replay re-derives via deterministic re-execution; accepted outputs are in-memory only | Acknowledge the gap as verified (EMR-D1/D2) |
| 2 | EMR-01, EMR-04, EMR-06 ABSENT; EMR-02, 03, 07, 09 PARTIAL; EMR-05, 08, 10, 11, 12 SATISFIED | Accept the classification matrix (EMR-D4) |
| 3 | **ADR-0113 P3 interpretation tension** — accepted-output reuse is arguably compatible with "reconstruction by selection" but must be explicitly adjudicated | **Adjudicate P3** (amendment note or successor-ADR linkage) — this is the gating decision for any implementation |
| 4 | Option C is the smallest additive implementable shape (write-side journal first, read-side reuse second); Options A/B/D recorded | Select an option, or defer |
| 5 | Silent provider regeneration during replay is NOT acceptable as a future contract (commission §2/§7) — confirmed structurally impossible today (simulation-only) and preserved as a design invariant | Confirm the invariant as binding for any successor |
| 6 | Replay reuse and ADR-0162 recovery remain separately classified | Confirm the boundary |

---

## EMR-D11 · Proposed Implementation Acceptance Matrix

Proposed target state for a future journal implementation (**PROPOSAL ONLY — nothing authorised, nothing implemented**):

| ID | Requirement | Current | Proposed target after a commissioned implementation |
|---|---|---|---|
| EMR-01 | Stable accepted-output identity | ABSENT | SATISFIED — identity composite (execution, stage, persona/version, provider/model, input digest, schema identity, plan identity, governance decision, output digest, acceptance status) recorded at the acceptance moment |
| EMR-02 | Typed output preserved | PARTIAL | SATISFIED — typed values durably journaled without type erosion |
| EMR-03 | Invocation attributable | PARTIAL | SATISFIED — invocation request digest + provider/model attribution recorded (resolves the Q3 provenance gap at the journal layer) |
| EMR-04 | Replay retrieves accepted output | ABSENT | SATISFIED — read-side lookup precedes deterministic re-execution |
| EMR-05 | Provider reinvocation avoided | SATISFIED (structural) | SATISFIED — now in spirit: reuse of accepted values, not simulation |
| EMR-06 | Missing record fails explicitly | ABSENT | SATISFIED — explicit failure naming the missing identity; optional explicitly-labelled regeneration mode, never presented as replay |
| EMR-07 | Incompatibility detected | PARTIAL | SATISFIED — schema/plan/persona-version compatibility checks against the identity composite |
| EMR-08 | Governance effective | SATISFIED | SATISFIED — governance decision carried in the record; replay reuse inherits governance validity |
| EMR-09 | Provenance distinguishes reuse | PARTIAL | SATISFIED — reuse recorded as a distinct provenance class (never presented as generation) |
| EMR-10 | Failed outputs excluded | SATISFIED | SATISFIED — unchanged (acceptance-boundary exclusion) |
| EMR-11 | Recovery separation | SATISFIED | SATISFIED — unchanged (REC-P2 binding) |
| EMR-12 | Existing tests compatible | SATISFIED | SATISFIED — fallback to deterministic re-execution when no record exists preserves all existing replay/golden tests |

---

## EMR-D12 · Completion Recommendation and Draft Successor Commission

### Recommendation

**RECOMMENDATION: SEPARATELY COMMISSIONABLE — EXECUTION-OUTPUT JOURNAL (write-side first, replay-consumption read-side second), OPTION C SHAPE, GOVERNED BY A FRESH AUTHORITY INSTRUMENT, GATED BY AN ADR-0113 P3 ADJUDICATION.**

- Nothing was implemented. No runtime, XM8, manifest, frozen-contract or replay-behaviour change was made or authorised.
- The replay-reuse gap (EMD-04/EMD-06) is now precisely characterised: three ABSENT requirements, four PARTIAL, five SATISFIED; a single gating architectural question (ADR-0113 P3) owned by the Authority; and a smallest-implementable option identified.
- Generation nondeterminism remains permitted (commission §2); temperature-0/seed determinism is NOT a substitute for accepted-output preservation (EMR-D5 evidence: generation settings are wire-log observational only, `WS5C-NSO-LIVE-RUNNER-01.log:141,220,316`).
- Silent provider regeneration during replay remains structurally absent today and is preserved as a binding invariant for any future contract.

### Draft successor commission (PROPOSAL ONLY — UNISSUED)

**Proposed identifier:** AUTHORITY-CHORAIS-MVP-ER-01-EXECUTION-OUTPUT-JOURNAL-IMPLEMENTATION-01

**Proposed shape:** (1) Authority adjudicates the ADR-0113 P3 interpretation (amendment note or successor linkage); (2) Phase J1 — write-side: journal the accepted output and its identity composite at the acceptance moment (`stage_executor.py:869` / `:1112`), additive record surface explicitly authorised, no frozen contract touched; (3) Phase J2 — read-side: replay lookup with explicit missing-record failure, reuse-provenance class, fallback to deterministic re-execution preserving EMR-12; (4) acceptance gates EMR-01..EMR-12 promoted from the EMR-D11 proposed targets; (5) boundaries: ADR-0162 recovery excluded (REC-P2), WS-6 unopened, cluster work untouched, no silent regeneration, tiered regression discipline, no remote push.

The draft is supplied for Authority convenience only. It carries **no authority until issued**.

---

## Gate matrix — EMR-G01..G12

| Gate | Requirement | Result | Evidence |
|---|---|---|---|
| EMR-G01 | Current replay behaviour verified | **PASS** | `replay_harness.py` :61-124, :166-503, :335-439, :565-637; `replay_contract.py` :172-199 — deterministic re-execution, outcome-only simulation, synthesised identity (EMR-D1.2) |
| EMR-G02 | Execution-memory ownership established | **PASS** | No active ExecutionMemory exists; conversation memory ≠ execution memory (ADR-0113 P2); retired record identified (`invocation_executor_v2.py:31-37`); ownership routed at EMR-D9 |
| EMR-G03 | Accepted-output lifecycle traced | **PASS** | Acceptance moment `stage_executor.py:869`, materialisation :1112/:1260-1266; lifecycle distinctions live-confirmed (EMR-D2) |
| EMR-G04 | Stable output identity assessed | **PASS** | Identity dimension table with per-dimension evidence (EMR-D3) |
| EMR-G05 | Provider reinvocation behaviour established | **PASS** | Replay never invokes providers; simulation outcome-only :335-439; spirit-vs-letter distinction recorded (EMR-05) |
| EMR-G06 | Replay failure semantics specified | **PASS** | Ten-case proposed failure table (EMR-D5); `ProviderSimulationMissingAttemptError` precedent :339-352 |
| EMR-G07 | Governance and provenance preserved | **PASS** | EMR-08 SATISFIED; EMR-09 PARTIAL with evidence; EMD-06 settings observational (`completion_handoff.py:74-82`); Q3 gap separately dispositioned (R-29, FC evidence) |
| EMR-G08 | ADR-0162 boundary protected | **PASS** | No ADR-0162 text, checkpointing or recovery change; REC-P2 honoured; compatibility matrix EMR-D6 |
| EMR-G09 | Existing tests inventoried | **PASS** | x593/x595/x596/x597/x5912/x5919/x5910/x599 + goldens (10 fixture dirs) — all deterministic-re-execution assertions; zero reuse tests (EMR-D7) |
| EMR-G10 | Implementation options compared | **PASS** | Options A-D compared across all commission §9 dimensions (EMR-D8); none preselected |
| EMR-G11 | Future owner and destination recommended | **PASS** | EMR-D9 — separately commissionable journal, distinct from Runtime Resilience and WS-6 |
| EMR-G12 | Decision-ready implementation proposal returned | **PASS** | EMR-D10 briefing + EMR-D11 proposed matrix + EMR-D12 draft commission (unissued) |

**Gates: 12/12 PASS.**

---

## Stop-condition check (commission §12)

No runtime modification required or performed; no frozen contract changed; no historical record rewritten; replay/recovery ownership distinguished (EMR-D6); no new record class created (the record-class question is *returned*, not resolved); no standing pause implicated; no provider invocation performed; no concern reassigned.

## Recording posture

This document is the EMR-D1..D12 deliverable, returned for Authority review. WS-5 remains CLOSED; WS-6 NOT OPENED; ADR-0162 boundary protected; thirteen standing pauses in force; HEAD `6217047b…`; no commits; no remote push.

**End of EMR-REPLAY-GAP-ASSESSMENT-EVIDENCE-01.**
